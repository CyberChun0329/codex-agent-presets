"""MCP Apps picker. Only explicit app tools apply a preset or update the plugin."""
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

from preset import PresetError, marked_block
import preset
import update
from update import BASE, VERSION, HOME

URI = 'ui://agent-presets/panel-'+VERSION+'.html'
MIME = 'text/html;profile=mcp-app'
INFO = {'name':'agent-presets','title':'Codex Agent Presets','version':VERSION}
CAPS = {'tools':{}, 'resources':{}}
RES = {'uri':URI, 'name':'Codex Agent Presets', 'mimeType':MIME}
EMPTY = {'type':'object', 'properties':{}, 'additionalProperties':False}
def app_tool(name, title, properties=None, *, optional=None, write=False, network=False):
    schema = EMPTY if not properties else dict(EMPTY, properties={**properties, **(optional or {})}, required=list(properties))
    return dict(name=name, title=title, description=title, inputSchema=schema,
                annotations=dict(readOnlyHint=not write, destructiveHint=write, openWorldHint=network),
                _meta={'ui': {'visibility': ['app']}})


CURRENT = {'type': 'string', 'enum': [VERSION]}
SELECTION = dict(version=CURRENT, tier={'type':'string', 'enum':list(preset.TIERS)},
                 scope={'type':'string','enum':['global','project']},
                 project={'type':'string', 'description':'An exact trusted directory, or empty for global.'})
CAP = {'concurrency': {'type':'string','enum':['preserve','tier']}}
TOOLS = [
    dict(name='show_presets',title='Agent Presets',
         description='Open the four-tier picker and task tree on request. Does not change settings.',
         inputSchema=EMPTY,annotations=dict(readOnlyHint=True,openWorldHint=False),
         _meta={'ui':{'resourceUri':URI},'openai/ui':{'entrypoints':[{'type':'thread'},{'type':'global'}]}}),
    app_tool('list_preset_projects', 'List trusted Codex projects'),
    app_tool('preview_preset', 'Preview changes to the selected preset', SELECTION, optional=CAP),
    app_tool('apply_preset', 'Apply the selected preset, roles and default primary model', SELECTION,
             optional={**CAP, 'preview':{'type':'string'}}, write=True),
    app_tool('check_presets_update', 'Check the marketplace and latest release', network=True),
    app_tool('install_presets_update', 'Update only this plugin to the specified version',
             dict(version=CURRENT, target={'type':'string'}, origin={'type':'string'}),
             write=True, network=True),
]


def projects():
    path = HOME/'config.toml'
    trusted = preset.parse(preset.read(path)[0], path).get('projects', {})
    return sorted(k for k,v in trusted.items() if isinstance(v,dict) and v.get('trust_level')=='trusted'
                  and Path(k).is_absolute() and Path(k).parent != Path(k)
                  and Path(k) != HOME.parent and not Path(k).is_relative_to(HOME))


def call(name, args):
    schema = next((t['inputSchema'] for t in TOOLS if t['name']==name), None)
    if not schema or not isinstance(args,dict) or not (
        set(schema.get('required',())) <= args.keys() <= schema['properties'].keys()
    ):
        raise PresetError('Invalid arguments. Reopen the panel.')
    for key,value in args.items():
        field = schema['properties'][key]
        if not isinstance(value,str) or ('enum' in field and value not in field['enum']):
            raise PresetError('Invalid choice or outdated panel. Reopen the panel.')
    if name == 'show_presets':
        return {'version':VERSION, 'global':global_marker()}
    if HOME is None:
        raise PresetError('Open the installed plugin in Codex.')
    if name == 'list_preset_projects':
        return {'projects':projects()}
    if name == 'check_presets_update':
        return update.check()
    if name == 'install_presets_update':
        result = update.apply(args['target'], expected_origin=args['origin'])
        return {'version':result['version'], 'presetsChanged':False}

    project = args['project']
    if args['scope']=='project':
        if project not in projects() or str(Path(project).resolve())!=project:
            raise PresetError('Select an existing trusted project directory.')
    elif project:
        raise PresetError('Global scope cannot include a project.')
    if 'preview' in args and not args['preview']:
        raise PresetError('Invalid preview. Preview again.')
    write = name=='apply_preset'
    update.installation()
    options = SimpleNamespace(command='apply', home=HOME, project=project or None,
                              tier=args['tier'], keep_limit=False, write=write, trusted_only=True,
                              preview=args.get('preview'), replace_limit=args.get('concurrency')=='tier')
    return preset.action(options, emit=lambda *_:None)


def global_marker():
    # Report the stored global marker only. A project or live session may override it.
    if HOME is None:
        return {'unknown': True}
    path = HOME/'AGENTS.md'
    try:
        block = marked_block(path.read_text(encoding='utf-8'),path)
        if block:
            tier, version = block[2]
            return {'tier':tier, 'version':version}
        return {}
    except FileNotFoundError:
        return {}
    except (OSError, UnicodeError, PresetError):
        return {'unknown':True}


def handle(method,p):
    if method=='initialize':
        return dict(protocolVersion='2025-11-25',
                    capabilities=CAPS,serverInfo=INFO)
    if method=='ping':return {}
    if method=='tools/list':return {'tools':TOOLS}
    if method=='resources/list':return {'resources':[RES]}
    if method=='resources/templates/list':return {'resourceTemplates':[]}
    if method=='resources/read' and p.get('uri')==URI:
        return {'contents':[dict(RES,text=(BASE/'ui/app.html').read_text(encoding='utf-8'),
                           _meta={'ui':{'prefersBorder':False,'csp':{'connectDomains':[],'resourceDomains':[]}}})]}
    if method=='tools/call':
        try:
            result = call(p.get('name'), p.get('arguments', {}))
        except (PresetError, ValueError, RuntimeError) as e:
            msg = str(e) if type(e) in (PresetError, ValueError, RuntimeError) else 'Invalid plugin or configuration data.'
            return {'isError':True, 'content':[{'type':'text', 'text':msg}]}
        except (OSError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
            return {'isError':True, 'content':[{'type':'text','text':'Check Codex CLI access, files and the installed version before retrying.'}]}
        text = 'Codex Agent Presets '+VERSION if p['name']=='show_presets' else json.dumps(result)
        return {'structuredContent':result, 'content':[{'type':'text','text':text}]}
    raise LookupError(method)


if __name__=='__main__':
    for line in sys.stdin:
        req={}
        try:
            try:
                req=json.loads(line)
            except ValueError:
                print(json.dumps({'jsonrpc':'2.0','id':None,'error':{'code':-32700,'message':'Parse error'}}),flush=True)
                continue
            if not isinstance(req,dict) or 'id' not in req:continue
            params=req.get('params') or {}
            result=handle(req['method'],params)
            reply={'result':result}
        except LookupError:
            reply={'error':{'code':-32601,'message':'Unknown method or resource'}}
        except (TypeError,ValueError,AttributeError):
            reply={'error':{'code':-32602,'message':'Invalid request'}}
        except OSError:
            reply={'error':{'code':-32603,'message':'Panel unavailable'}}
        print(json.dumps({'jsonrpc':'2.0','id':req.get('id'),**reply}),flush=True)
