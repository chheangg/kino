import sys,re,os
from mcp import *
from poses import *
A=os.path.dirname(os.path.abspath(__file__))+'/'
LEGS=dict(leftUpperLeg=[-34,12,14],leftLowerLeg=[46,0,0],leftFoot=[-14,0,-8],rightUpperLeg=[14,-14,-16],rightLowerLeg=[24,0,0],rightFoot=[-6,0,10])
READY={'hips':[6,-24,0],'spine':[12,-8,0],'chest':[8,-6,0],'neck':[12,12,0],'head':[8,16,0],'rightUpperArm':[0,-14,58],'rightLowerArm':[0,30,0],'leftUpperArm':[0,16,-58],'leftLowerArm':[0,-26,0],**LEGS,**fist('right'),**fist('left'),'face':{'Blink':1}}
LOOK={**READY,'neck':[4,12,0],'head':[-2,16,-4],'face':{'Angry':1}}
WIND={'hips':[8,-42,0],'spine':[4,-16,0],'chest':[2,-14,0],'neck':[-2,34,0],'head':[-2,34,6],'rightShoulder':[0,-14,0],'rightUpperArm':[0,-30,-6],'rightLowerArm':[0,118,0],'leftUpperArm':[0,-34,-26],'leftLowerArm':[0,-22,0],'leftUpperLeg':[-46,24,10],'leftLowerLeg':[50,0,0],'rightUpperLeg':[10,-10,-18],'rightLowerLeg':[42,0,0],**fist('right'),**claw('left'),'face':{'Angry':1,'E':.5}}
HIT={**PUNCH,'face':{'Angry':1,'A':.75,'E':.4}}
DAYL={'key':[-.35,.8,.65],'keyColor':'#fffaf2','shade':'#a79fa8','skinShade':'#d9a79c','folds':.62,'wind':.4}
SHOT={'pose':[{'t':0,'v':READY},{'t':1.0,'v':LOOK,'over':.25},{'t':1.62,'v':LOOK},{'t':1.95,'v':WIND,'over':.3},{'t':2.21,'v':WIND},{'t':2.29,'v':HIT,'over':.09,'ease':'line'},{'t':3.6,'v':{**HIT,'hips':[17,31,0],'spine':[13,10,0]},'ease':'snap'}],
 'camera':[{'t':0,'v':{'at':[-1.3,.35,4.4],'to':[.0,.93,0],'fov':25,'roll':3}},{'t':.98,'v':{'at':[-1.15,.35,4.0],'to':[0,.96,0],'fov':25,'roll':2},'ease':'line'},
  {'t':1.0,'cut':1,'v':{'on':'head','at':[-.5,-.12,3.2],'to':[.0,.075,.04],'fov':5.4,'roll':-7}},{'t':1.6,'v':{'on':'head','at':[-.5,-.12,3.2],'to':[.0,.075,.04],'fov':4.6,'roll':-9},'ease':'ease'},
  {'t':1.625,'cut':1,'v':{'at':[-.95,.35,2.1],'to':[-.06,.98,0],'fov':44,'roll':-10}},{'t':2.2,'v':{'at':[-.9,.35,1.95],'to':[-.06,.98,0],'fov':42,'roll':-12}},
  {'t':2.21,'cut':1,'v':{'on':'rightHand','at':[.36,-.16,.40],'to':[-.16,.06,-.30],'fov':62,'roll':12}},{'t':2.6,'v':{'on':'rightHand','at':[.29,-.16,.33],'to':[-.16,.06,-.30],'fov':62,'roll':14},'ease':'snap'},{'t':3.6,'v':{'on':'rightHand','at':[.32,-.18,.36],'to':[-.16,.06,-.30],'fov':62,'roll':17},'ease':'line'}],
 'light':[{'t':0,'v':{**DAYL,'ink':0}},{'t':2.2,'cut':1,'v':{**DAYL,'wind':1.0,'ink':0}},{'t':2.29,'cut':1,'v':{**DAYL,'wind':1.2,'ink':1}},{'t':2.375,'cut':1,'v':{**DAYL,'wind':1.2,'ink':2}},{'t':2.455,'cut':1,'v':{**DAYL,'wind':1.1,'ink':0}}]}
BACK='''// Air behind him: flat sky, then speed lines, then the two impact frames.
fn rays(uv: vec2f, mid: vec2f, t: f32, many: f32, hole: f32) -> f32 {
  let d = (uv - mid) * vec2f(1.778, 1.0); let a = atan2(d.y, d.x) / 6.28318 * many; let k = floor(a); let r = hash3(vec2f(k, floor(t * 12.0)));
  let w = abs(fract(a) - 0.5) * 2.0; let from = hole + 0.45 * r.x; let l = length(d);
  return step(0.42, r.y) * step(from + 0.10, l) * smoothstep(0.02, -0.02, w - (0.15 + 0.75 * r.z) * smoothstep(from, from + 0.9, l));
}
fn paint(uv: vec2f) -> vec4f {
  let t = floor(time * 24.0 + 0.001) / 24.0;
  var c = mix(vec3f(0.56, 0.66, 0.71), vec3f(0.80, 0.84, 0.84), smoothstep(0.0, 1.0, uv.y));
  if (t >= 0.99 && t < 1.62) { c = vec3f(0.62, 0.70, 0.74); }
  if (t >= 1.62 && t < 2.2) { c = mix(vec3f(0.33, 0.40, 0.47), vec3f(0.46, 0.53, 0.58), rays(uv, vec2f(0.5, 0.45), t, 90.0, 0.45)); }
  if (t >= 2.2) { c = mix(vec3f(0.84, 0.35, 0.20), vec3f(0.95, 0.80, 0.58), rays(uv, vec2f(0.5, 0.55), t, 130.0, 0.30)); }
  if (t >= 2.28 && t < 2.37) { c = mix(vec3f(1.0), vec3f(0.0), rays(uv, vec2f(0.5, 0.55), t, 170.0, 0.22)); }
  if (t >= 2.37 && t < 2.45) { c = mix(vec3f(0.0), vec3f(1.0), rays(uv, vec2f(0.5, 0.55), t, 150.0, 0.25)); }
  return vec4f(c, 1.0);
}'''
def go(times,out):
    m=M(); P='punch'
    if not os.path.exists(A+'punch.src'): 
        os.path.exists(A+'punch.made') or m.call('project',{'action':'create','name':P,'width':1920,'height':1080,'duration':3.6})
        x=m.call('project',{'action':'open','id':P}); x=m.call('project',{'action':'import','path':A+'hero.glb'}); open(A+'punch.src','w').write(re.search(r'/api/media/[\w-]+\.glb',x).group(0))
    js=re.sub(r'/\*SHOT\*/.*?/\*END\*/',lambda _:'/*SHOT*/'+json.dumps(SHOT,separators=(',',':'))+'/*END*/',open(A+'stage.js').read(),flags=re.S); v={'model':open(A+'punch.src').read(),'pose':'{}','camera':'{}','light':'{}','fps':24}; print('script',len(js))
    box={'x':0,'y':0,'width':1920,'height':1080}
    if not os.path.exists(A+'punch.made'): ops=[{'op':'add_layer','layerType':'rectangle','name':'air','properties':{**box,'fill':'#8fa0a8'}},{'op':'add_animation','layer':'air','effect':'program','name':'lines','start':0,'duration':3.6,'code':BACK},{'op':'add_layer','layerType':'script','name':'hero','properties':{**box,'script':js,'inputs':[{'key':'model','type':'model'},{'key':'pose','type':'text'},{'key':'camera','type':'text'},{'key':'light','type':'text'},{'key':'fps','type':'number','min':1,'max':60}],'values':v}}]
    else: ops=[{'op':'update_animation','layer':'air','animation':'lines','properties':{'code':BACK}},{'op':'update_layer','layer':'hero','properties':{'script':js,'values':v}}]
    x=m.call('edit',{'project':P,'ops':ops}); print(x[:700]); 'rev ' in x[:60] and open(A+'punch.made','w').close()
    for i,t in enumerate(times): print(m.call('look',{'project':P,'mode':'frame','t':t,'width':960},f'{A}{out}{i}.png')[:300])
    m.p.stdin.close()
    a=['ffmpeg','-v','error','-y']; n=len(times)
    for i in range(n): a+=['-i',f'{A}{out}{i}.png']
    subprocess.run(a+['-filter_complex',''.join(f'[{i}]' for i in range(n))+f'xstack=inputs={n}:layout='+'|'.join(f"{'+'.join(['w0']*(i%3)) or 0}_{'+'.join(['h0']*(i//3)) or 0}" for i in range(n))+',scale=1920:-1',f'{A}{out}.png'])
if __name__=='__main__': go([float(x) for x in sys.argv[1].split(',')],'p')
