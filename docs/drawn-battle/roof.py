import shot as s, json,re,os,sys,subprocess
from shot import *
LEG=dict(leftUpperLeg=[-10,8,9],leftLowerLeg=[14,0,0],leftFoot=[-4,0,-6],rightUpperLeg=[4,-10,-11],rightLowerLeg=[10,0,0],rightFoot=[-6,0,8])
STAND={'hips':[0,-10,0],'spine':[2,-3,0],'chest':[0,-2,0],'neck':[-10,8,0],'head':[-16,8,0],'rightUpperArm':[0,-8,66],'rightLowerArm':[0,16,0],'leftUpperArm':[0,10,-66],'leftLowerArm':[0,-14,0],**LEG,**fist('right'),**fist('left'),'face':{},'at':[0,0,-.5]}
SQUEEZE={**STAND,**fist('right'),**fist('left')}
EYES={**STAND,'neck':[-4,8,0],'head':[-4,10,-3],'face':{'Angry':.75}}; GRIN={**EYES,'face':{'Angry':.9,'Fun':.55}}
COIL={'hips':[20,-58,0],'spine':[14,-18,4],'chest':[8,-20,4],'neck':[-10,46,0],'head':[-14,44,8],'rightShoulder':[0,-20,0],'rightUpperArm':[0,-46,8],'rightLowerArm':[0,112,0],'leftShoulder':[0,-10,0],'leftUpperArm':[0,-22,-20],'leftLowerArm':[0,-62,0],
 'leftUpperLeg':[-70,44,16],'leftLowerLeg':[74,0,0],'leftFoot':[-4,0,0],'rightUpperLeg':[2,-18,-26],'rightLowerLeg':[34,0,0],'rightFoot':[-20,0,14],**fist('right'),**claw('left'),'face':{'Angry':1},'at':[0,0,-.5]}
DEEP={**COIL,'hips':[25,-66,0],'chest':[10,-24,5],'rightUpperArm':[0,-54,2],'leftLowerLeg':[84,0,0],'rightLowerLeg':[36,0,0],'at':[0,0,-.56]}
BLOW={'hips':[20,34,0],'spine':[13,12,0],'chest':[8,14,0],'neck':[-16,-22,0],'head':[-16,-26,6],'rightShoulder':[0,24,6],'rightUpperArm':[0,14,-22],'rightLowerArm':[0,3,0],'leftShoulder':[0,14,0],'leftUpperArm':[0,48,-40],'leftLowerArm':[0,-112,0],
 'leftUpperLeg':[-94,-22,8],'leftLowerLeg':[92,0,0],'leftFoot':[-16,0,0],'rightUpperLeg':[24,-20,-12],'rightLowerLeg':[10,0,0],'rightFoot':[34,0,0],'rightToes':[-34,0,0],**fist('right'),**fist('left'),'face':{'Angry':1,'A':.8,'E':.4},'at':[0,0,.55],'grow':{'rightHand':1.25}}
PUSH={**BLOW,'hips':[25,40,0],'spine':[16,14,0],'at':[0,0,.72],'grow':{'rightHand':1.15}}
EASE={**STAND,'hips':[2,14,0],'neck':[4,-6,0],'head':[8,-10,0],'rightUpperArm':[0,6,58],'rightLowerArm':[0,40,0],**fist('right'),'face':{'Fun':.5},'at':[0,0,.6],'grow':{'rightHand':1}}
SUN={'key':[-.50,.62,.30],'keyColor':'#fff0dc','shade':'#b3aac6','skinShade':'#dfa596','placeShade':'#aaa0bb','folds':.62,'wind':.03,'ink':0}
R=lambda t,at,size=1.9,turn=0,**k:{'t':t,'v':{'at':at,'size':size,'turn':turn},**k}
C=lambda at,to,fov,roll=0,**k:{'at':at,'to':to,'fov':fov,'roll':roll,**k}
# Every pose is held still; `n` in-between drawings, `hold` frames each, bring in the next one.
def turn(p,y,**k): return {**p,'neck':[p['neck'][0],y*.45,0],'head':[p['head'][0],y*.55,k.pop('tilt',0)],**k}
WAIT=turn({**STAND,'hips':[0,-38,0]},14); LOOK=turn({**WAIT,'neck':[-10,0,0],'head':[-14,0,0]},18,face={'Angry':.5})
TIGHT=turn({**WAIT,**fist('right'),**fist('left'),'neck':[-2,0,0],'head':[-2,0,0],'spine':[4,-3,0]},12,face={'Angry':.95})
COIL=turn({**COIL,'neck':[-22,0,0],'head':[-24,0,0]},66,face={'Angry':1}); DEEP=turn({**DEEP,'neck':[-22,0,0],'head':[-26,0,0]},72,tilt=4,face={'Angry':1,'E':.35})
BLOW=turn(BLOW,-78,tilt=4,face={'Angry':1,'A':.95}); BLOW['rightUpperArm']=[0,14,-42]
SMEAR={**BLOW,'at':[0,0,.28],'long':.75,'rightUpperArm':[0,4,-30]}
PUSH=turn(PUSH,-84,tilt=6,face={'Angry':1,'A':.7,'E':.4}); PUSH['rightUpperArm']=[0,14,-42]; DRIFT={**PUSH,'at':[0,0,.76],'chest':[10,16,0]}
REST=turn({**EASE,'hips':[2,-34,0],'neck':[2,0,0],'head':[2,0,0]},8,face={'Fun':.5}); H=[0,1.95,2.95]
# Six shots, each one locked still. Action shots drop the place for painted strokes.
STARE=turn({**TIGHT,'hips':[0,-20,0]},10,fury=.5,face={'BRW_Angry':1,'EYE_Angry':.5,'MTH_Down':.5}); GLARE={**STARE,'fury':1,'face':{'BRW_Angry':1,'EYE_Angry':1,'MTH_Down':1}}
CL0={**TIGHT,'rightUpperArm':[-20,40,40],'rightLowerArm':[0,75,0],**fist('right',.25)}; CL1={**CL0,**fist('right')}
END=turn({**EASE,'hips':[0,-150,0],'spine':[0,-6,0],'neck':[0,0,0],'head':[-6,0,0]},-20,face={'Angry':.3,'Fun':.3}); END['at']=[0,0,.4]
GOLD={**SUN,'keyColor':'#efe9e2','shade':'#8f8ea0','skinShade':'#c08a84','placeShade':'#83828f','rich':.80,'washA':[.80,.83,.88],'washB':[.86,.83,.80],'spread':.12}
DUSK={**GOLD,'washA':[.72,.77,.84],'washB':[.84,.80,.76]}
HOT={**GOLD,'place':0,'washA':[.86,.84,.88],'washB':[.90,.85,.82]}
s.SHOT={'flat':3,'draw':24,'burst':3.75,'burstAt':H,
 'pose':[{'t':0,'v':WAIT},{'t':.9,'v':LOOK,'n':14,'chain':.3},
  {'t':1.25,'cut':1,'v':STARE},{'t':1.75,'v':GLARE,'n':4},
  {'t':2.083,'cut':1,'v':CL0},{'t':2.333,'v':CL1,'n':4,'ease':'snap'},
  {'t':2.542,'cut':1,'v':TIGHT},{'t':2.875,'v':COIL,'n':7,'chain':.4},{'t':3.208,'v':DEEP,'n':7,'ease':'snap'},{'t':3.292,'v':SMEAR,'n':1,'chain':.5,'ease':'fall'},{'t':3.333,'v':BLOW,'n':0},
  {'t':4.0,'v':PUSH,'n':6,'ease':'snap'},{'t':4.6,'v':DRIFT,'n':14,'ease':'snap'},
  {'t':4.667,'cut':1,'v':END}],
 'rock':[R(0,[2.6,13,46],3.4,-1.2),R(1.25,[1.4,8.8,27],3.4,-1.2,ease='line'),R(2.542,[0,9,12],1.7,-.6,cut=1),{'t':3.333,'cut':1,'v':{'at':H,'size':1.7,'turn':0,'broken':1}}],
 'camera':[{'t':0,'v':C([1.5,.42,-4.3],[.25,2.05,2],46,-3)},
  {'t':1.25,'cut':1,'v':C([-1.25,-.62,2.8],[0,.03,.03],4.5,-5,on='head',flat=1)},
  {'t':2.083,'cut':1,'v':C([-2.6,.1,1.6],[0,-.01,.03],3.4,8,on='rightHand',flat=1)},
  {'t':2.542,'cut':1,'v':C([-3.6,.95,1.9],[0,1.12,-.42],16,8)},{'t':3.29,'cut':1,'v':C([-4.6,1.05,1.3],[0,1.24,1.12],18,6)},
  {'t':3.75,'cut':1,'v':C([-3.4,.5,-1.6],[.1,1.75,2.3],42,-6)},
  {'t':4.667,'cut':1,'v':C([-1.3,1.0,-3.4],[.12,1.42,.45],17,3)}],
 'light':[{'t':0,'v':DUSK},{'t':1.25,'cut':1,'v':{**GOLD,'wind':0,'washA':[.90,.91,.95],'washB':[.95,.92,.89]}},{'t':2.083,'cut':1,'v':HOT},{'t':3.333,'cut':1,'v':{**HOT,'ink':1}},{'t':3.417,'cut':1,'v':{**HOT,'ink':2}},{'t':3.5,'cut':1,'v':HOT},{'t':3.75,'cut':1,'v':DUSK},{'t':4.667,'cut':1,'v':{**DUSK}}]}
RAYS=s.BACK[s.BACK.index('fn rays'):s.BACK.index('fn paint')]+'''fn v2(p: vec2f) -> f32 { let i = floor(p); var f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(hash3(i).x, hash3(i + vec2f(1.0, 0.0)).x, f.x), mix(hash3(i + vec2f(0.0, 1.0)).x, hash3(i + 1.0).x, f.x), f.y); }
// Big dry brush strokes rushing past, redrawn 12 times a second.
fn strokes(uv: vec2f, t: f32, tilt: f32) -> f32 { let p = uv * vec2f(1.778, 1.0); let q = vec2f(p.x * cos(tilt) + p.y * sin(tilt), p.y * cos(tilt) - p.x * sin(tilt)); let n = floor(t * 12.0);
  let a = v2(vec2f(q.x * 0.9 - n * 1.7, q.y * 9.0)) * 0.55 + v2(vec2f(q.x * 2.0 - n * 2.9, q.y * 34.0)) * 0.30 + v2(vec2f(q.x * 5.0 - n * 4.0, q.y * 110.0)) * 0.15; return a; }
fn four(x: f32, a: vec3f, b: vec3f, c: vec3f, d: vec3f) -> vec3f { if (x < 0.36) { return a; } if (x < 0.52) { return b; } if (x < 0.66) { return c; } return d; }
'''
s.BACK=RAYS+'''fn paint(uv: vec2f) -> vec4f { let t = floor(time * 24.0 + 0.001) / 24.0; let m = vec2f(0.46, 0.50);
  if (t >= 3.333 - 0.01 && t < 3.41) { return vec4f(mix(vec3f(1.0), vec3f(0.0), rays(uv, m, t, 170.0, 0.26)), 1.0); }
  if (t >= 3.41 && t < 3.49) { return vec4f(mix(vec3f(0.0), vec3f(1.0), rays(uv, m, t, 150.0, 0.28)), 1.0); }
  if (t < 2.53) { return vec4f(four(strokes(uv, floor(t * 3.0) / 12.0, 0.5), vec3f(0.10, 0.11, 0.15), vec3f(0.15, 0.17, 0.22), vec3f(0.24, 0.26, 0.31), vec3f(0.42, 0.42, 0.44)), 1.0); }
  if (t < 3.285) { return vec4f(four(strokes(uv, t, 0.12), vec3f(0.09, 0.10, 0.14), vec3f(0.15, 0.18, 0.23), vec3f(0.27, 0.31, 0.36), vec3f(0.58, 0.57, 0.54)), 1.0); }
  return vec4f(four(strokes(uv, t, 0.05), vec3f(0.23, 0.07, 0.08), vec3f(0.44, 0.13, 0.11), vec3f(0.64, 0.27, 0.17), vec3f(0.84, 0.68, 0.50)), 1.0); }'''
FRONT=RAYS+'''// Focus lines over the picture, only as the boulder bursts.
fn paint(uv: vec2f) -> vec4f { let t = floor(time * 24.0 + 0.001) / 24.0; var a = 0.0; let c = vec3f(1.0, 0.95, 0.86);
  if (t >= 3.74 && t < 4.0) { a = rays(uv, vec2f(0.56, 0.42), t, 130.0, 0.52) * (1.0 - smoothstep(3.88, 4.0, t)); }
  return vec4f(c, a); }'''
PLACE='temple.js'; PROJ,NAME,LEN='rooftop8','roof8',6.25
def delta(shot):
    # each key keeps only what changed since the key before it (null: gone)
    r=lambda x: round(x,3) if isinstance(x,float) else [r(y) for y in x] if isinstance(x,(list,tuple)) else {a:r(b) for a,b in x.items()} if isinstance(x,dict) else x
    out={}
    for name,tr in shot.items():
        if not isinstance(tr,list) or not tr or not isinstance(tr[0],dict) or 'v' not in tr[0]: out[name]=tr; continue
        prev={}; new=[]
        for k in tr:
            v=r(k['v']); new.append({**k,'v':{**{a:b for a,b in v.items() if prev.get(a)!=b or a not in prev},**{a:None for a in prev if a not in v}}}); prev=v
        out[name]=new
    return out
def lean(o):
    if isinstance(o,dict): return {k:lean(v) for k,v in o.items() if not (isinstance(v,(list,tuple)) and len(v)==3 and all(x==0 for x in v) and k[0:4] in ('left','righ','hips','spin','ches','neck','head'))}
    if isinstance(o,(list,tuple)): return [lean(x) for x in o]
    return round(o,4) if isinstance(o,float) else o
def build():
    m=M(); P=PROJ; D=LEN
    if not os.path.exists(A+NAME+'.proj'): m.call('project',{'action':'create','name':P,'width':1920,'height':1080,'duration':D}); open(A+NAME+'.proj','w').close()
    else: m.call('project',{'action':'open','id':P})
    mt=str(os.path.getmtime(A+'hero.glb')); sf=A+NAME+'.src'
    if not os.path.exists(sf) or json.load(open(sf))[1]!=mt: x=m.call('project',{'action':'import','path':A+'hero.glb'}); json.dump([re.search(r'/api/media/[\w-]+\.glb',x).group(0),mt],open(sf,'w'))
    js=open(A+'stage.js').read().replace('/*PLACE*/',open(A+PLACE).read()).replace('/*FOE*/',open(A+'foe.js').read()).replace('/*KIT*/',open(A+'kit.js').read()); js=re.sub(r'/\*SHOT\*/.*?/\*END\*/',lambda _:'/*SHOT*/'+json.dumps(delta(lean(s.SHOT)),separators=(',',':'))+'/*END*/',js,flags=re.S); js='\n'.join(l.strip() for l in js.split('\n') if not l.strip().startswith('//')); js=re.sub(r'`[^`]*`',lambda m:'\n'.join(l if l.lstrip().startswith('#') else re.sub(r' *([-+*/=<>?:;,{}()|&]) *',r'\1',re.sub(r'//.*','',l)) for l in m.group(0).split('\n')) if 'void main' in m.group(0) or 'gl_Pos' in m.group(0) else m.group(0),js); js=subprocess.run([os.environ.get('ESBUILD','esbuild'),'--minify','--format=esm','--charset=utf8'],input=js,capture_output=True,text=True,check=True).stdout; print('script',len(js))
    v={'model':json.load(open(sf))[0],'pose':'{}','camera':'{}','light':'{}','fps':24}; box={'x':0,'y':0,'width':1920,'height':1080}
    if not os.path.exists(A+NAME+'.made'): ops=[{'op':'add_layer','layerType':'rectangle','name':'air','properties':{**box,'fill':'#8fa0a8'}},{'op':'add_animation','layer':'air','effect':'program','name':'hit','start':0,'duration':D,'code':s.BACK},{'op':'add_layer','layerType':'script','name':'hero','properties':{**box,'script':js,'inputs':[{'key':'model','type':'model'},{'key':'pose','type':'text'},{'key':'camera','type':'text'},{'key':'light','type':'text'},{'key':'fps','type':'number','min':1,'max':60}],'values':v}},{'op':'add_layer','layerType':'rectangle','name':'focus','properties':{**box,'fill':'#ffffff'}},{'op':'add_animation','layer':'focus','effect':'program','name':'focus lines','start':0,'duration':D,'code':FRONT}]
    else: ops=[{'op':'update_animation','layer':'air','animation':'hit','properties':{'code':s.BACK}},{'op':'update_layer','layer':'hero','properties':{'script':js,'values':v}},{'op':'update_animation','layer':'focus','animation':'focus lines','properties':{'code':FRONT}}]
    x=m.call('edit',{'project':P,'ops':ops}); print(x[:900]); 'rev ' in x[:60] and open(A+NAME+'.made','w').close(); return m
def look(m,times,out='r'):
    for i,t in enumerate(times):
        x=m.call('look',{'project':PROJ,'mode':'frame','t':t,'width':int(os.environ.get('WIDTH','960'))},f'{A}{out}{i}.png')
        for _ in range(3):
          if 'Not drawn' in x: x=m.call('look',{'project':PROJ,'mode':'frame','t':t,'width':int(os.environ.get('WIDTH','960'))},f'{A}{out}{i}.png')
        if 'Not drawn' in x: raise SystemExit(f'{t} {x[:500]}')
    n=len(times)
    if n<2: return
    a=['ffmpeg','-v','error','-y']
    for i in range(n): a+=['-i',f'{A}{out}{i}.png']
    subprocess.run(a+['-filter_complex',''.join(f'[{i}]' for i in range(n))+f'xstack=inputs={n}:layout='+'|'.join(f"{'+'.join(['w0']*(i%3)) or 0}_{'+'.join(['h0']*(i//3)) or 0}" for i in range(n))+',scale=1920:-1',f'{A}{out}.png'])
if __name__=='__main__': m=build(); look(m,[float(x) for x in sys.argv[1].split(',')]); m.p.stdin.close()
