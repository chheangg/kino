# speaks MCP over stdio to the built kino, as an agent does
# KINO is the command to run (default: kino). For a try-out set KINO='kino --data-dir /some/empty/folder'.
import json,subprocess,sys,time,base64,os,shlex
S=os.path.dirname(os.path.abspath(__file__))
class M:
    def __init__(s):
        s.p=subprocess.Popen(shlex.split(os.environ.get('KINO','kino'))+['mcp'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=open(S+'/mcp.err','w'),text=True,cwd=S); s.n=0
        s.ask('initialize',{'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'test','version':'1'}})
        s.p.stdin.write(json.dumps({'jsonrpc':'2.0','method':'notifications/initialized'})+'\n'); s.p.stdin.flush()
    def ask(s,m,p):
        s.n+=1; s.p.stdin.write(json.dumps({'jsonrpc':'2.0','id':s.n,'method':m,'params':p})+'\n'); s.p.stdin.flush()
        while True:
            r=json.loads(s.p.stdout.readline())
            if r.get('id')==s.n: return r.get('result',r)
    def call(s,tool,args,save=None):
        t=time.time(); r=s.ask('tools/call',{'name':tool,'arguments':args}); text=''; k=0
        for c in r.get('content',[]):
            if c['type']=='text': text+=c['text']
            elif c['type']=='image' and save: open(save.replace('.png',f'{k or str()}.png'),'wb').write(base64.b64decode(c['data'])); k+=1
        print(f'## {tool} {time.time()-t:.1f}s error={r.get("isError")}'); return text
    def end(s): s.p.stdin.close(); s.p.wait(10)
