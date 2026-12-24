# python3 render.py battle final battle.mp4   (use a new file name each time: kino never replaces a file without a click)
import sys,os
from mcp import *
O=S+'/video'; os.makedirs(O,exist_ok=True); m=M(); m.call('project',{'action':'open','id':sys.argv[1]})
print(m.call('edit',{'project':sys.argv[1],'ops':[{'op':'waive_check','code':'reference','target':'*','reason':'small look test'}]})[:200])
x=m.call('render',{'action':'start','project':sys.argv[1],'format':'mp4','quality':sys.argv[2],'fps':24,'options':{'scale':1},'out':(O+'/'+sys.argv[3]) if len(sys.argv)>3 else O,'wait':True}); print(x[:1500])
import re
# a long scene outlives one wait: stay connected and keep waiting on the same job
j=re.search(r'job (R-[0-9a-f]+)',x)
for _ in range(20):
    if not (j and 'still running' in x): break
    x=m.call('render',{'action':'wait','job':j.group(1)}); print(x[:900],flush=True)
m.p.stdin.close()
