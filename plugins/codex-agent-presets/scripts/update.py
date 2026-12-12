"""Inspect the named marketplace. Refresh only a user-selected version, never preset files."""
import argparse
import os
import hashlib
from preset import VERSION as SEMVER
import json
from pathlib import Path
import re
import subprocess
import urllib.request

NAME = 'codex-agent-presets'
KEY = NAME + '@' + NAME
REPO = 'CyberChun0329/' + NAME
BASE = Path(__file__).resolve().parents[1]
RELEASES = 'https://github.com/' + REPO + '/releases'
VERSION = json.loads((BASE/'plugin.json').read_text(encoding='utf-8'))['version']


# Resolve the Codex home from the installed copy, including when MCP omits CODEX_HOME.
HOME = next((p for p in BASE.parents if p/'plugins/cache'/NAME/NAME/VERSION == BASE), None)


def newer(target, current=VERSION):
    def number(v):
        if not re.fullmatch(SEMVER,v):
            raise ValueError('Unrecognized version')
        number, _, suffix = v.split('+')[0].partition('-')
        ids = tuple((0,int(x)) if x.isdigit() else (1,x) for x in suffix.split('.'))
        return tuple(map(int,number.split('.'))), not suffix, ids
    return number(target) > number(current)


def cli(*args):
    if HOME is None or Path(os.environ.get('CODEX_HOME', HOME)).resolve()!=HOME:
        raise ValueError('Open the installed copy in its own Codex home.')
    p = subprocess.run(['codex', 'plugin', *args, '--json'], text=True, encoding='utf-8',
                       cwd=HOME, env={**os.environ,'CODEX_HOME':str(HOME)}, capture_output=True, timeout=90)
    if p.returncode:
        raise RuntimeError('Codex plugin command failed. Check the configured marketplace.')
    return json.loads(p.stdout)


def installation(version=VERSION):
    installed = [r for r in cli('list','-m',NAME)['installed'] if r.get('pluginId') == KEY]
    if len(installed) != 1 or not installed[0].get('enabled'):
        raise ValueError('Select one enabled installation in Codex.')
    if installed[0]['version'] != version:
        raise ValueError('The installed version changed. Reopen the panel.')
    return installed[0]


def source():
    entry = installation()
    sources = cli('marketplace', 'list')['marketplaces']
    entries = [s for s in sources if s.get('name') == NAME]
    if len(entries) != 1:
        raise ValueError('Expected one registered marketplace.')
    origin = entries[0]['marketplaceSource']
    root = Path(entries[0]['root'])
    if entry.get('marketplaceSource') != origin or entry.get('source',{}).get('source') != 'local' or Path(entry['source']['path']).resolve() != (root/'plugins'/NAME).resolve():
        raise ValueError('Installed source and registered marketplace differ.')
    kind = origin['sourceType']
    if kind == 'local':
        if Path(origin['source']).resolve() != root.resolve():
            raise ValueError('The marketplace path changed.')
    elif kind == 'git':
        url = origin['source'].removesuffix('/').removesuffix('.git')
        if url.lower() not in {s.lower()+REPO.lower() for s in ('https://github.com/', 'git@github.com:', 'ssh://git@github.com/','')}:
            raise ValueError('Check the configured Git marketplace origin.')
    else:
        raise ValueError('Unsupported marketplace source.')
    return kind, root


def candidate(root):
    index = json.loads((root/'.agents/plugins/marketplace.json').read_text(encoding='utf-8'))
    item, = [p for p in index['plugins'] if p['name']==NAME]
    rel = Path('plugins')/NAME
    if index['name']!=NAME or item['source'].get('source')!='local' or Path(item['source']['path']) != rel:
        raise ValueError('Marketplace entry changed.')
    if (root/rel).resolve() != root.resolve()/rel:
        raise ValueError('Unexpected package location.')
    f = root/rel/'plugin.json'
    manifest = json.loads(f.read_text(encoding='utf-8'))
    if manifest['name']!=NAME:
        raise ValueError('Unexpected plugin name.')
    return manifest['version']


def latest():
    request = urllib.request.Request('https://api.github.com/repos/'+REPO+'/releases/latest',
                                     headers={'User-Agent': NAME, 'Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(request,timeout=10) as reply:
        v = json.load(reply)['tag_name'].removeprefix('v')
    if not re.fullmatch(r'\d+\.\d+\.\d+',v):
        raise ValueError('No stable release tag')
    return v


def origin_id(kind, root):
    # Bind a panel action to the registered marketplace, including local staged files.
    digest = hashlib.sha256((kind+' '+str(root.resolve())).encode())
    if kind == 'local':
        for name, value in sorted(fingerprint(root/'plugins'/NAME).items()):
            digest.update(str(name).encode())
            digest.update(value)
    return digest.hexdigest()


def check():
    kind, root = source()
    local = candidate(root)
    try:
        public = latest()
    except (OSError, KeyError, ValueError):
        public = None
    version = public if kind=='git' else local
    target = version if version and newer(version) else None
    return dict(version=VERSION,kind=kind,origin=origin_id(kind,root),available=target,market=local,latest=public,link=RELEASES)


def fingerprint(package):
    return {p.relative_to(package):hashlib.sha256(p.read_bytes()).digest()
            for p in package.rglob('*') if p.is_file() and '__pycache__' not in p.parts}


def verify_git(root, target):
    # A marketplace branch can be ahead of the selected release.
    tag = 'refs/tags/v'+target
    def git(*args):
        return subprocess.run(['git',*args],cwd=root,check=True,text=True,capture_output=True,
                              timeout=30,env={**os.environ,'GIT_TERMINAL_PROMPT':'0'}).stdout.strip()
    refs = {ref:sha for sha,ref in (line.split() for line in
            git('ls-remote','https://github.com/'+REPO+'.git',tag,tag+'^{}').splitlines())}
    if refs.get(tag+'^{}',refs.get(tag)) != git('rev-parse','HEAD') or git('status','--porcelain','--','.agents/plugins/marketplace.json','plugins/'+NAME):
        raise ValueError('Git marketplace does not match the published tag. No plugin added.')


def apply(target, *, expected_origin=None):
    if not newer(target):
        raise ValueError('Refusing same-version or older replacement.')
    kind,root=source()
    if expected_origin is not None and expected_origin != origin_id(kind,root):
        raise ValueError('Marketplace or staged package changed. Check again.')
    if kind=='git':
        if target!=latest():
            raise ValueError('Stable release changed. Check again.')
        if cli('marketplace','upgrade',NAME).get('errors'):
            raise RuntimeError('The marketplace did not refresh.')
        if source()!=(kind,root):
            raise ValueError('Marketplace changed. Check the current plugin before retrying.')
        verify_git(root,target)
    if candidate(root)!=target:
        raise ValueError('Expected release not staged at the registered marketplace. Check the path or Git ref.')
    expected = fingerprint(root/'plugins'/NAME)
    result=cli('add',KEY)
    if result.get('pluginId')!=KEY or result.get('version')!=target:
        raise RuntimeError('Check installed version before applying presets.')
    path=Path(result['installedPath'])
    if path.resolve()!=BASE.parent/target or fingerprint(path)!=expected:
        raise RuntimeError('Installation content mismatch. Check the cache before applying presets.')
    actual=json.loads((path/'plugin.json').read_text(encoding='utf-8'))
    if actual['version']!=target or actual['name']!=NAME:
        raise RuntimeError('Installed manifest mismatch.')
    installation(target)
    return dict(version=target, installedPath=str(path), presetsChanged=False)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',metavar='VERSION')
    args=parser.parse_args()
    try:
        print(json.dumps(apply(args.apply) if args.apply else check()))
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as e:
        parser.exit(1, f'Update stopped. {e}\n')
