# Blood moon: a boy with a blade against a giant umbrella ghost. 20 s, 24 drawings a second.
from moves import *
import roof,sys,os,json,re
roof.PROJ,roof.NAME,roof.LEN='battle','battle',22.0; roof.PLACE='temple.js'
F=1/24
def hit(a,t,b,via=None):
    # pose to pose: one in-between, a touch too far, settled
    if via: return [p(t,a),p(t+F,via),p(t+2*F,mix(via,b,.65)),p(t+3*F,mix(a,b,1.04)),p(t+6*F,b)]
    return [p(t,a),p(t+F,mix(a,b,.45)),p(t+2*F,mix(a,b,1.07)),p(t+5*F,b)]
def loud(n):
    # the mouth follows the voice: open when loud, half when softer, shut in the gaps; a new shape every 3 frames
    import array
    b=open(A+f'voice/{n}.wav','rb').read(); a=array.array('h',b[44:]); k=6000; v=[(sum(x*x for x in a[i:i+k])/max(1,len(a[i:i+k])))**.5 for i in range(0,len(a),k)]; top=max(v); out=''
    for x in v:
        c='o' if x>.55*top else 'm' if x>.16*top else 'c'; out+=('m' if c=='o' else 'c') if out[-1:]==c!='c' else c
    return out+'c'
def acts(a,*steps):
    out=[]
    for t,b in steps: out+=hit(a,t,b); a=b
    return out
A_=lambda q,x=0,y=0,z=0,**k: {**q,'at':[x,y,z],**k}
# ---- him
BACK_=A_(turn({**REST_,'hips':[0,-8,3],'spine':[2,-4,-2]},-6),1.55)
BRACE=A_(turn({**REST_,'hips':[14,-30,3],'spine':[8,-6,0],'neck':[-4,0,0],'leftUpperArm':[0,-58,-22],'leftLowerArm':[0,-92,0],'leftUpperLeg':[-34,16,14],'leftLowerLeg':[34,0,0],'rightUpperLeg':[14,-14,-16],'rightLowerLeg':[14,0,0]},-10),1.62,0,-.18)
LOW=turn({**REST_,'hips':[0,-16,3],'neck':[8,0,0],'head':[16,0,0]},6,tilt=-4,fury=.2,face={'Blink':1}); UP=turn({**LOW,'neck':[2,0,0],'head':[3,0,0]},10,tilt=-3,fury=1,face={'EYE_Angry':1,'MTH_Down':.8})
ANG={'EYE_Angry':.8,'A':.75}; SHUTM={'EYE_Angry':1,'MTH_Down':.8}
DRAW=turn({**GUARD,'hips':[6,-30,0]},22,fury=1,face=SHUTM); DRAW0=turn({**LANDED,'hips':[14,-40,0],'spine':[10,-20,0]},24,fury=1,face=SHUTM)
RUN=lambda x,z=0: A_({**RUN1,'fury':1,'face':ANG},x,0,z); RUNB=lambda x,z=0: A_({**RUN1,'leftUpperLeg':[42,4,4],'leftLowerLeg':[46,0,0],'leftFoot':[34,0,0],'rightUpperLeg':[-72,-4,-4],'rightLowerLeg':[50,0,0],'rightFoot':[-10,0,0],'fury':1,'face':ANG},x,0,z)
CLASH=A_({**OVERHEAD,**LOW_L,'hips':[-6,-24,0],'spine':[-8,-10,0],'chest':[-6,-10,0],'rightUpperArm':[0,62,-34],'rightLowerArm':[0,50,0],'leftUpperArm':[0,-66,30],'fury':1,'face':ANG})
WIDE_L=dict(leftUpperLeg=[-30,20,48],leftLowerLeg=[14,0,0],leftFoot=[0,0,-30],rightUpperLeg=[-66,-30,-34],rightLowerLeg=[96,0,0],rightFoot=[-20,0,0])
SL=lambda z: A_({**SLIDE,**WIDE_L,'fury':1,'face':{'EYE_Angry':1,'E':.7}},0,0,z)
HANG={**OVERHEAD,'hips':[-4,-34,12],'spine':[-10,-10,2],'chest':[-12,-8,0],'neck':[10,16,0],'head':[10,14,-6],'rightUpperArm':[0,40,-58],'rightLowerArm':[0,78,0],'leftUpperArm':[0,-46,54],'leftLowerArm':[0,-80,0],
 'leftUpperLeg':[-58,20,14],'leftLowerLeg':[104,0,0],'leftFoot':[30,0,0],'rightUpperLeg':[6,-14,-16],'rightLowerLeg':[84,0,0],'rightFoot':[36,0,0],'fury':1,'face':ANG}
AIR=A_(HANG,0,2.75,0); AIR2=A_({**HANG,'hips':[-8,-36,14]},0,2.86,0)
CUTA=A_(HANG,0,.9,.2); CUTB=A_({**CUT,'fury':1,'face':ANG,'grow':{**CUT['grow'],'rightHand':1.5}},0,.35,.8)
LAND=A_(turn({**LANDED,**WIDE_L,'hips':[24,160,0]},-10,fury=.4,face={'EYE_Angry':.4}),0,0,-1.2); LANDU=A_(turn({**LANDED,**WIDE_L,'hips':[20,160,0],'neck':[-4,0,0],'head':[-4,0,0]},-14,fury=.8,face=SHUTM),0,0,-1.2)
CALM_=A_(turn({**REST_,'hips':[0,-152,4]},-20,tilt=4,face={}),0,0,0); LOOKUP=A_(turn({**REST_,'hips':[0,-152,4],'neck':[-8,0,0],'head':[-10,0,0]},-6,tilt=6,face={'Fun':.3}),0,0,0)
# ---- it
W_={'scale':1,**FAR} if False else {**SHUT,'scale':1}
BIGF=lambda q,y=-3.0,**k: {**q,'scale':4.4,'at':[.7,y,15],**k}
HID=BIGF(SHUT,-19,look=.05); RISE=BIGF({**SHUT,'aim':[-.10,1,.2]},-3.6,look=.05); WAKE={**RISE,'look':1.2,'eye':1.15,'aim':[-.16,1,.36]}; SPREAD=BIGF(OPEN,-3.6,look=.75,eye=1.1,eyeAt=0)
ROAR0={**SQUAT,'scale':1,'at':[0,0,2.6],'look':.3}; ROAR={**WIDE,'scale':1,'at':[0,-.25,2.2],'look':1.2,'eye':1.2,'aim':[0,.5,1],'wide':0}
SW0={**CLAW0,'scale':1,'at':[0,0,3.0],'eyeAt':0,'aim':[0,.7,1],'armR':[-.9,2.7,-.5],'armRSize':1.7}; SW1={**SW0,'chest':[0,1.7,.45],'aim':[0,.45,1],'armR':[-.12,1.35,2.6],'armRBend':[-.4,.3,.1],'armRSize':2.8}; SW2={**SW1,'armR':[.75,.75,2.5],'armRBend':[-.1,.35,.2]}
PRESS={**CLAW2,'scale':1.25,'at':[0,-.1,2.55],'eyeAt':0,'aim':[0,.5,1],'armR':[-.10,1.75,1.55],'armRSize':1.8,'look':.6}; PRESS2={**PRESS,'at':[0,-.1,2.35],'aim':[0,.35,1]}
TALL=BIGF({**OPEN,'wide':1,'armL':[.7,.8,.2],'armR':[-.7,.7,.2]},-3.4,look=1.2,at=[-3.4,-3.4,14]); LIMP={**TALL,'aim':[.35,.8,.7],'armL':[.7,.8,.2],'armR':[-.7,.7,.2]}; GONE={'open':0}
BL=[0,0,-90]; ON=[-90,0,0]
N_={**TOWN,'place':0,'cast':'#9a7d98','gale':[-.8,.22,.15],'blade':BL}; MO={**N_,'cast':'#c4937f'}; ALONE={**N_,'alone':1}
cams=[(0,C([-1.2,.95,-6.0],[.9,2.35,3],34,0,flat=1.2)),(2.25,C([.75,-.10,2.4],[.02,-.03,.03],8.5,4,on='head',flat=1)),(4.25,C([-1.1,1.05,2.7],[.02,1.28,0],30,-9,flat=1)),(4.96,C([.10,.7,-1.6],[0,1.75,2.4],46,7,flat=1)),(5.875,C([.15,.95,-.9],[.05,1.55,3.0],50,-9,flat=1)),
 (6.375,C([-5.2,.9,.6],[.0,1.02,.5],24,5,flat=1.6)),(6.875,C([.8,.7,4.9],[.05,1.22,0],19,-8,flat=1)),(7.375,C([-3.6,1.1,.9],[0,1.55,1.0],34,-7,flat=1.4)),(8.75,C([-1.7,.75,2.7],[0,.95,-1.2],36,8,flat=1)),
 (9.96,C([-.55,-.25,2.4],[0,.035,.03],3.7,-8,on='head',flat=1)),(11.5,C([.6,.8,5.2],[0,1.1,0],30,10,flat=1)),(12.125,C([-1.9,1.0,5.4],[.05,3.72,0],23,-6,flat=1.6)),(13.5,C([-1.1,.95,4.2],[0,1.75,.6],36,-14,flat=1)),
 (14.25,C([-1.0,.75,-5.4],[-.35,1.85,2],32,0,flat=1.2)),(16.75,C([-.9,1.25,-4.4],[-.28,1.35,1],27,0,flat=2))]
EYE=[-4.6,6.6,14]
def eye(fov,roll=0,**k): return {**C([-1.0,.75,-5.4],EYE,fov,roll,flat=1.2),**k}
CL=lambda y,z,f: C([-3.6,1.1,.9],[0,y,z],f,-7,flat=1.4)
FALL=lambda y,f: C([-1.1,.95,4.2],[0,y,.6],f,-14,flat=1)
ZOOMS=[cut(7.917,CL(1.55,1.0,34)),p(8.0,CL(1.27,.42,15)),p(8.5,CL(1.27,.42,13.5)),
 cut(13.0,eye(17,-8)),p(13.083,eye(11,-8)),p(13.46,eye(9.5,-8)),
 p(13.625,FALL(1.6,30)),p(13.667,FALL(1.45,21)),cut(13.708,eye(12,10,shake=.03)),cut(13.875,FALL(1.25,27)),p(14.2,FALL(1.25,24)),
 cut(15.29,eye(15,0)),p(15.375,eye(10.5,0)),p(15.67,eye(9.8,0)),cut(15.708,cams[-2][1])]
MOONS=[(0,[-.10,.30,1]),(2.25,[.5,.35,-1]),(4.25,[-.55,.35,-1]),(8.75,[.55,.42,-1]),(12.125,[.30,.42,-1]),(14.25,[-.02,.34,1]),(16.75,[.42,.36,1])]
HITS=[[1.0,.5,1],[2.0,1,-1],[8.75,.8,1],[14.25,.5,-1],[16.08,1.6,-1]]
PALM={**LOOKUP,'leftUpperArm':[0,-60,-44],'leftLowerArm':[0,-78,0],'neck':[6,8,0],'head':[10,12,4],'face':{'Fun':.45}}
FREE=dict(leftUpperArm=[24,0,-34],leftLowerArm=[0,-24,0])
ASLEEP={**AIR,**FREE,'fury':.1,'face':{'Blink':1},'neck':[26,20,0],'head':[22,14,-10]}; HUNG={**ASLEEP,'at':[0,2.9,0],'hips':[-10,-38,15]}
WAKES={**HUNG,'fury':1,'face':{'EYE_Angry':1},'neck':[8,14,0],'head':[2,8,-6]}
SLOW=[p(12.5,ASLEEP),p(13.6,HUNG),p(13.64,mix(HUNG,WAKES,.5)),p(13.68,WAKES),p(14.9,{**WAKES,'at':[0,2.96,0]})] # given in the new times
NEAR=C([-1.9,1.0,5.4],[-.02,4.21,0],4.7,-3,flat=1.6); WIDE_=cams[11][1]
s.SHOT={'moon':[cut(t,{'at':v}) for t,v in MOONS],'hits':HITS,'flat':2,'draw':24,'cloth':1,
 'talk':[(2.72,loud('j1')),(10.42,loud('j2')),(12.02,loud('j3'))],'blink':[1.0,17.2],
 'brow':[[0,[0,0,0]],[2.25,[.3,-.5,0]],[3.0,[-.5,.7,0]],[4.25,[-.4,.8,0]],[9.96,[.6,-.4,0]],[10.5,[-.9,.7,0]],[11.5,[-.4,1,0]],[14.25,[.2,0,0]],[15.0,[-.4,.5,0]],[16.75,[0,0,0]],[17.8,[.8,-.7,.4]]],
 'slow':[12.6,14.9,.38],'pose':[p(0,BACK_),*hit(BACK_,2.04,BRACE),cut(2.25,LOW),*hit(LOW,3.0,UP),cut(4.25,DRAW0),*hit(DRAW0,4.46,DRAW),cut(4.96,A_(DRAW,0,0,-4)),
  cut(6.375,RUN(0,-1.6)),p(6.5,RUNB(0,-.5)),p(6.625,RUN(0,.7)),p(6.75,RUNB(0,1.9)),p(6.86,RUN(0,3.0)),
  cut(6.875,RUN(-.9,-2.4)),p(7.0,RUNB(-.5,-1.2)),p(7.125,RUN(-.1,0)),p(7.25,RUNB(.3,1.3)),p(7.36,RUN(.6,2.6)),
  cut(7.375,A_(OVERHEAD,0,.5,-.6)),p(7.5,A_(CLASH,0,0,0)),p(8.2,A_(CLASH,0,-.02,-.05)),p(8.5,A_(CLASH,0,-.04,-.10)),p(8.58,A_({**CLASH,'hips':[-20,-24,0]},0,.1,-.7)),
  cut(8.75,SL(.4),go=1.6),p(8.92,SL(-.7)),p(9.17,SL(-1.4)),p(9.5,SL(-1.62)),
  cut(9.96,LOW),*hit(LOW,10.5,UP),
  cut(11.5,RUN(-.3,-7)),p(11.67,RUNB(-.15,-4)),p(11.83,RUN(0,-1)),p(11.96,RUNB(.1,1.8)),p(12.1,RUN(.2,4.3)),
  cut(12.125,A_(HANG,-.5,1.4,0),go=1.8),p(12.42,AIR),*SLOW,
  cut(13.5,CUTA),p(13.625,mix(CUTA,CUTB,.12)),p(13.667,mix(CUTA,CUTB,.65)),p(13.708,mix(CUTA,CUTB,1.06)),p(13.83,CUTB),
  cut(14.25,LAND),*hit(LAND,15.0,LANDU),
  cut(16.75,CALM_),*hit(CALM_,17.45,LOOKUP),*hit(LOOKUP,18.5,PALM)],
 'foe':[p(0,HID),p(.33,HID),p(1.29,{**RISE,'at':[.7,-3.3,15]}),p(1.46,RISE),*acts(RISE,(1.625,WAKE)),*acts(WAKE,(2.0,SPREAD))[1:],
  cut(2.25,GONE),cut(4.96,ROAR0),p(5.12,ROAR0),p(5.17,mix(ROAR0,ROAR,.5)),p(5.21,mix(ROAR0,ROAR,1.1)),p(5.42,ROAR),p(5.85,{**ROAR,'at':[0,-.25,1.95]}),
  act(5.875,SW0,go=.6),p(6.0,SW0),p(6.083,SW1),p(6.25,SW2),cut(6.375,GONE),
  cut(7.375,{**PRESS,'armR':[-.5,3.0,.2]}),p(7.5,PRESS),p(8.5,PRESS2),p(8.58,{**PRESS2,'armR':[-.1,1.1,2.4]}),cut(8.75,GONE),cut(13.0,{**TALL,'look':.5}),*acts({**TALL,'look':.5},(13.125,{**TALL,'eye':1.2})),cut(13.5,GONE),cut(13.708,{**TALL,'eye':1.2}),cut(13.875,GONE),
  cut(14.25,TALL),*acts(TALL,(14.75,{**TALL,'look':.7,'eye':.9}),(15.0,{**TALL,'look':1.2,'eye':1.2})),p(15.62,{**TALL,'eye':1.2}),p(15.71,LIMP),p(16.05,LIMP),cut(16.08,GONE)],
 'rock':[cut(0,{})],'camera':sorted([cut(t,c) for t,c in cams]+ZOOMS,key=lambda c:c['t']),
 'light':[p(0,N_),cut(2.25,{**N_,'gale':[.85,.25,-.25]}),cut(3.0,{**N_,'gale':[.85,.25,-.25]}),cut(4.25,{**MO,'blade':ON,'gale':[-.8,.3,-.4]}),cut(4.96,ALONE),cut(5.875,ALONE),cut(6.375,{**N_,'gale':[0,.15,-1]}),cut(6.875,{**N_,'gale':[-.3,.4,-.9]}),
  cut(7.375,{**MO,'blade':ON,'gale':[.1,.35,-.8]}),cut(7.5,{**MO,'blade':ON,'gale':[.1,.35,-.8],'ink':2}),cut(7.625,{**MO,'blade':ON,'gale':[.1,.35,-.8]}),cut(8.75,{**N_,'gale':[.3,.4,.9]}),cut(9.96,{**MO,'gloom':1,'gale':[.8,.5,-.2]}),
  cut(11.5,{**N_,'gale':[-.25,.45,-.9]}),cut(12.125,{**MO,'blade':[0,0,-128],'gale':[-.85,.45,-.1]}),cut(13.0,{**ALONE,'cast':'#e6b7a2'}),cut(13.5,{**MO,'blade':[0,0,-128],'gale':[-.3,1.0,-.4]}),cut(13.667,{**MO,'gale':[-.3,1.0,-.4]}),cut(13.708,{**MO,'alone':1,'ink':2,'gale':[-.3,1.0,-.4]}),cut(13.875,{**MO,'gale':[-.3,1.0,-.4]}),
  cut(14.25,{**MO,'gale':[-.85,.25,0]}),cut(15.29,{**ALONE,'cast':'#e6b7a2'}),cut(15.708,{**MO,'gale':[-.85,.25,0]}),cut(16.08,{**MO,'gale':[-.95,.35,-.1]}),cut(16.75,{**N_,'cast':'#a88a94','gale':[-.74,-.34,.05]})]}
SHAKE=[(5.21,5.5,.02),(7.5,7.8,.03),(8.55,8.75,.02),(16.08,16.4,.03)]
def shake():
    # the camera jolts, then rests; one entry per jolt so every shot stays locked otherwise
    out=[]; cs=s.SHOT['camera']
    for a,b,n in SHAKE:
        v=[c for c in cs if c['t']<=a+1e-3][-1]['v']; out+=[cut(a,{**v,'shake':n}),cut(b,v)]
    ends={c['t'] for c in cs}; s.SHOT['camera']=sorted(cs+[o for o in out if o['t'] not in ends],key=lambda c:c['t'])
SEEN=[(0,2.25,0),(2.25,4.25,1.1),(4.25,4.96,.2),(8.75,9.96,0),(12.125,13.0,0),(14.25,15.29,0),(15.7,16.75,0),(16.75,30,0)]
for k in s.SHOT['light']:
    for a,b,f in SEEN:
        if a-1e-3<=k['t']<b-1e-3: k['v']={**k['v'],'blur':f}; k['v'].pop('place',None)
shake()
for k in s.SHOT['pose']+s.SHOT['foe']: k.setdefault('late',.02)
for tr in ('pose','foe','camera','light','rock','moon'):
    for k in s.SHOT[tr]: k['t']=round(round(k['t']*24)/24-.0004,4) if k['t'] else 0
# ---- two seconds of slow time are let in just before the drop: everything after them moves later
CUT_,MORE=12.95,2.0
def later(t): return t+MORE if t>=CUT_ else t
mine={id(k) for k in SLOW}
for tr in ('pose','foe','camera','light','rock','moon'):
    for k in s.SHOT[tr]:
        if id(k) not in mine: k['t']=round(later(k['t']),4)
s.SHOT['hits']=[[later(a),b,c] for a,b,c in HITS]+[[15.0,.6,1]]; s.SHOT['talk'][2]=(14.02,s.SHOT['talk'][2][1]); s.SHOT['blink']=[later(t) for t in s.SHOT['blink']]
s.SHOT['brow']=[[later(t),v] for t,v in s.SHOT['brow'] if t<13]+[[12.5,[.2,-.2,0]],[13.64,[-.8,1,0]]]+[[later(t),v] for t,v in s.SHOT['brow'] if t>=13]
s.SHOT['camera']=sorted(s.SHOT['camera']+[cut(12.5,WIDE_),p(14.93,NEAR)],key=lambda k:k['t']); roof.LEN=22.0
s.BACK=roof.RAYS+'''fn paint(uv: vec2f) -> vec4f { let t = floor(time * 24.0 + 0.001) / 24.0; let k = floor(time * 12.0 + 0.01) / 12.0; let m = vec2f(0.5, 0.45);
  if ((t >= 7.49 && t < 7.62) || (t >= 13.70 && t < 13.87)) { return vec4f(mix(vec3f(0.0), vec3f(1.0), rays(uv, m, 2.0, 150.0, 0.28)), 1.0); }
  if (t < 5.87) { return vec4f(mix(vec3f(0.20, 0.03, 0.07), vec3f(0.92, 0.30, 0.18), rays(uv, vec2f(0.5, 0.42), select(1.0, k, t > 5.16), 90.0, 0.10)), 1.0); }
  if (t < 9.9) { return vec4f(four(strokes(uv, k, select(0.10, -0.2, t > 6.86)), vec3f(0.05, 0.05, 0.14), vec3f(0.10, 0.10, 0.26), vec3f(0.27, 0.16, 0.36), vec3f(0.80, 0.33, 0.30)), 1.0); }
  if (t < 11.49) { return vec4f(four(strokes(uv, 0.6, 0.10), vec3f(0.13, 0.03, 0.08), vec3f(0.34, 0.07, 0.11), vec3f(0.66, 0.19, 0.15), vec3f(0.98, 0.56, 0.34)), 1.0); }
  if (t < 12.12) { return vec4f(mix(vec3f(0.06, 0.05, 0.16), vec3f(0.86, 0.35, 0.30), rays(uv, vec2f(0.5, 0.45), k, 130.0, 0.12)), 1.0); }
  return vec4f(four(strokes(uv, k, 1.15), vec3f(0.13, 0.03, 0.08), vec3f(0.40, 0.08, 0.11), vec3f(0.78, 0.24, 0.16), vec3f(1.0, 0.70, 0.42)), 1.0); }'''
star_=open(A+'fight.py').read(); star_=star_[star_.index('fn star'):]; star_=star_[:star_.index("'''")] if "'''" in star_[:3000] else star_; star_=star_[:star_.index('fn paint')] if 'fn paint' in star_ else star_
roof.FRONT=roof.RAYS+star_+'''
// a blade's path: a thin moon shape, thick in the middle, gone at both ends
fn moon(uv: vec2f, c: vec2f, r: f32, w: f32, a0: f32, a1: f32, sq: f32) -> f32 { let d = (uv - c) * vec2f(1.778, sq); let a = atan2(d.y, d.x); let k = (a - a0) / (a1 - a0); if (k < 0.0 || k > 1.0) { return 0.0; } let h = w * sin(k * 3.1416) * (0.25 + 0.75 * k); let l = length(d) - r; return step(-h, l) * step(l, h * 0.25); }
fn ring(uv: vec2f, c: vec2f, r: f32, w: f32) -> f32 { let d = (uv - c) * vec2f(1.778, 1.0); let a = atan2(d.y, d.x); return step(abs(length(d) - r - 0.012 * sin(a * 9.0) - 0.008 * sin(a * 23.0)), w * (0.6 + 0.4 * sin(a * 5.0 + 1.0))); }
fn bolt(uv: vec2f, x0: f32, s: f32) -> f32 { var w = 0.0; var x = x0; for (var i = 0; i < 9; i++) { let y0 = f32(i) / 9.0; let r = hash3(vec2f(f32(i) + s * 7.0, x0 * 31.0 + s)); let x1 = x + (r.x - 0.5) * 0.09; if (uv.y >= y0 && uv.y < y0 + 0.1112) { let k = (uv.y - y0) * 9.0; w = step(abs(uv.x - mix(x, x1, k)), 0.0030 * (1.2 - uv.y)); } x = x1; } return w; }
fn chips(uv: vec2f, c: vec2f, s: f32, fall: f32, size: f32) -> f32 { var w = 0.0; for (var i = 0; i < 26; i++) { let r = hash3(vec2f(f32(i), 3.7)); let a = r.x * 6.283; let o = vec2f(cos(a), sin(a) - 0.35) * (0.10 + 0.75 * r.y) * (1.0 - exp(-s * 5.0)) + vec2f(0.0, fall * s * s); let q = (uv - c) * vec2f(1.778, 1.0) - o; let b = r.z * 6.283 + s * (4.0 * r.x - 2.0) * 3.0; let e = vec2f(q.x * cos(b) + q.y * sin(b), q.y * cos(b) - q.x * sin(b)); let z = size * (0.4 + r.z); if (abs(e.x) + abs(e.y) * (1.3 + r.x) < z) { w = 1.0; } } return w; }
// dust kicked up by his feet: round puffs in two flat tones that swell, drift apart and shrink away
fn puffs(uv: vec2f, s: f32) -> f32 { var w = 0.0; if (uv.y > 0.885 + 0.004 * sin(uv.x * 60.0)) { return 0.0; } for (var i = 0; i < 34; i++) { let r = hash3(vec2f(f32(i), 8.3)); let b = s - r.z * 0.16; if (b < 0.0) { continue; } let o = (f32(i) / 33.0 - 0.5) * (0.26 + 0.62 * (1.0 - exp(-b * 4.0))); let c = vec2f(0.52 + o, 0.885 - 0.012 * r.y - 0.03 * b); let z = (0.018 + 0.105 * r.y * r.y) * (1.25 - 1.6 * abs(o)) * min(1.0, b * 9.0 + 0.4) * step(b, 0.42) * max(0.0, 1.0 - b * 1.3); let q = (uv - c) * vec2f(1.778, 1.25); let l = length(q); if (l < z) { w = max(w, 1.0); } if (length(q - vec2f(0.0, 0.012)) < z * 0.72) { w = 2.0; } } return w; }
fn paint(uv: vec2f) -> vec4f { let t = floor(time * 24.0 + 0.001) / 24.0; let k = floor(time * 12.0 + 0.01) / 12.0; let cream = vec3f(1.0, 0.95, 0.88); let ice = vec3f(0.80, 0.93, 1.0); let red = vec3f(0.72, 0.13, 0.16); let ink = vec3f(0.05, 0.03, 0.09);
  if (t >= 1.62 && t < 1.80) { return vec4f(cream, rays(uv, vec2f(0.62, 0.20), 2.0, 110.0, 0.55)); }
  if (t >= 4.50 && t < 4.75 && star(uv, vec2f(0.60, 0.22), 0.17 * (4.80 - t) * 4.0, 5.0) > 0.5) { return vec4f(1.0); }
  if (t >= 5.20 && t < 5.85) { let r = (t - 5.16) * 2.6; if (ring(uv, vec2f(0.5, 0.42), r, 0.030) > 0.5 || ring(uv, vec2f(0.5, 0.42), r * 0.62, 0.016) > 0.5) { return vec4f(cream, 1.0); } return vec4f(cream, rays(uv, vec2f(0.5, 0.42), k, 120.0, 0.62)); }
  if (t >= 6.37 && t < 7.37) { let q = uv.y * 26.0; let r = hash3(vec2f(floor(q), k * 12.0)); let x = fract(uv.x * 0.7 + r.x * 3.0 + k * 5.0); return vec4f(cream, step(0.86, r.y) * step(x, 0.30 + 0.4 * r.z) * step(abs(fract(q) - 0.5), 0.10 * x + 0.03)); }
  if (t >= 7.62 && t < 8.6) { let c = select(vec2f(0.345, 0.62), vec2f(0.5, 0.5), t > 7.97); let f = floor(time * 12.0); let z = 0.10 + 0.06 * hash3(vec2f(f, 1.0)).x; if (star(uv, c, z, f) > 0.5) { return vec4f(cream, 1.0); } if (chips(uv, c, fract((t - 7.5) * 2.0) * 0.5, 1.2, 0.011) > 0.5) { return vec4f(1.0, 0.78, 0.40, 1.0); } return vec4f(cream, rays(uv, c, k, 100.0, 0.60) * step(t, 7.85)); }
  if (t >= 8.74 && t < 9.95) { let s = t - 8.74; if (chips(uv, vec2f(0.52, 0.86), s + 0.05, 0.9, 0.020) > 0.5) { return vec4f(ink, 1.0); } let g = floor(s * 12.0) / 12.0; let d = puffs(uv, g); if (d > 0.5) { return vec4f(select(vec3f(0.50, 0.33, 0.34), vec3f(0.37, 0.23, 0.27), d > 1.5), 1.0); } }
  if (t >= 10.49 && t < 11.49) { let f = floor(time * 12.0); let r = hash3(vec2f(f, 9.0)); if (bolt(uv, 0.06 + 0.12 * r.x, f) > 0.5 || bolt(uv, 0.80 + 0.14 * r.y, f + 3.0) > 0.5) { return vec4f(ice, 1.0); } return vec4f(cream, rays(uv, vec2f(0.5, 0.45), k, 120.0, 0.66) * step(t, 10.8)); }
  if (t >= 13.66 && t < 13.70) { return vec4f(1.0, 1.0, 1.0, moon(uv, vec2f(0.40, 0.62), 0.62, 0.16, -2.4, 0.5, 1.0)); }
  if (t >= 13.70 && t < 13.87) { let l = (uv.x - 0.5) * 0.9 + uv.y - 0.5; let w = 0.075 * (1.0 - 1.9 * abs(uv.x - 0.5)); if (abs(l) < w) { return vec4f(1.0); } return vec4f(ice, step(abs(l), w * 1.35)); }
  if (t >= 13.87 && t < 14.20) { let s = (t - 13.70) * 2.0; if (moon(uv, vec2f(0.50, 0.62), 0.62 + s * 0.10, 0.17 * (1.0 - s), -2.4 + s * 1.6, 0.9, 1.0) > 0.5) { return vec4f(1.0); } return vec4f(ice, moon(uv, vec2f(0.50, 0.62), 0.70 + s * 0.12, 0.10 * (1.0 - s), -2.2 + s * 1.6, 0.9, 1.0)); }
  if (t >= 15.57 && t < 15.70) { let l = uv.x * 0.50 + uv.y - 0.75; if (abs(l) < 0.007 * step(1.0 - uv.x, (t - 15.53) * 12.0)) { return vec4f(1.0); } }
  if (t >= 15.70 && t < 16.08) { let l = uv.x * 0.50 + uv.y - 0.625; let w = select(0.0022, 0.0045, t > 15.70); if (abs(l) < w * step(0.40, uv.x) && uv.y < 0.75) { return vec4f(1.0); } }
  if (t >= 16.08 && t < 16.25 && star(uv, vec2f(0.68, 0.30), 0.80, 4.0) > 0.5) { return vec4f(cream, 1.0); }
  if (t >= 16.08 && t < 16.75) { let s = t - 16.04; if (ring(uv, vec2f(0.68, 0.30), s * 2.2, 0.022) > 0.5) { return vec4f(cream, 1.0); } if (chips(uv, vec2f(0.68, 0.30), s, 0.25, 0.050) > 0.5) { return vec4f(red, 1.0); } if (chips(uv.yx, vec2f(0.30, 0.68), s, 0.0, 0.030) > 0.5) { return vec4f(cream, 1.0); } }
  if (t >= 18.2) { let a = clamp((t - 18.2) / 0.95, 0.0, 1.0); let c = mix(vec2f(0.53, -0.03), vec2f(0.4115, 0.466), a) + vec2f(0.030 * sin(a * 9.4) * (1.0 - a), 0.0); let q = (uv - c) * vec2f(1.778, 1.0); let b = 0.35 + 5.0 * (1.0 - a); let e = vec2f(q.x * cos(b) + q.y * sin(b), (q.y * cos(b) - q.x * sin(b)) * 1.9); if (abs(e.x) + abs(e.y) < 0.017) { return vec4f(red, 1.0); } }
  if (t >= 16.75) { let s = k - 16.75; for (var i = 0; i < 22; i++) { let r = hash3(vec2f(f32(i), 5.0)); let y = fract(r.y + s * (0.05 + 0.06 * r.z)); let x = fract(r.x - s * (0.05 + 0.05 * r.y) + 0.02 * sin(s * 3.0 + r.z * 6.0)); let q = (uv - vec2f(x, y)) * vec2f(1.778, 1.0); let b = r.z * 6.0 + s * (1.5 + r.x); let e = vec2f(q.x * cos(b) + q.y * sin(b), (q.y * cos(b) - q.x * sin(b)) * (1.6 + 1.2 * sin(s * 4.0 + r.x * 6.0))); if (abs(e.x) + abs(e.y) < 0.008 + 0.012 * r.z) { return vec4f(red, 1.0); } } }
  return vec4f(cream, 0.0); }'''
PLACES=[]
TIME='fn tm_() -> f32 { return select(select(time - 2.0, 12.9, time < 14.95), time, time < 12.95); }\n'
s.BACK=TIME+s.BACK.replace('time * ','tm_() * '); roof.FRONT=TIME+roof.FRONT.replace('time * ','tm_() * ')
def places(m):
    f=A+'battle.places'; old=json.load(open(f)) if os.path.exists(f) else {}; ops=[]; new=dict(old); src={}
    for i,(n,a,b) in enumerate(PLACES):
        q=A+f'bg/{n}.png'; key=[n,a,b,os.path.getmtime(q)]; name=f'place {i}'
        if old.get(name)==key: continue
        if n not in src: x=m.call('project',{'action':'import','path':q}); src[n]=re.search(r'/api/media/[\w-]+\.png',x).group(0)
        if name in old: ops.append({'op':'delete_layer','layer':name})
        ops+=[{'op':'add_layer','layerType':'image','name':name,'start':round(a-.0004,4) if a else 0,'end':round(b-.0004,4),'properties':{'x':0,'y':0,'width':1920,'height':1080,'src':src[n]}},{'op':'reorder_layer','layer':name,'above':'air'}]; new[name]=key
    if ops:
        x=m.call('edit',{'project':'battle','ops':ops}); print('PLACES',x[:500])
        if 'rev ' in x[:60]: json.dump(new,open(f,'w'))
AUDIO=[('sounds','sfx/battle.wav',0),('score','sfx/score.wav',0),('voice 1','voice/j1.wav',2.72),('voice 2','voice/j2.wav',10.42),('voice 3','voice/j3.wav',14.02)]
WORDS=[(2.72,4.2,'終わりにしよう。',"Let's end this."),(10.42,11.46,'まだ…まだだ!','Not yet!'),(14.02,14.95,'さよなら。','Goodbye.')]
def sound(m):
    f=A+'battle.sound'; old=json.load(open(f)) if os.path.exists(f) else {}; ops=[]; new=dict(old)
    for n,q,t in AUDIO:
        key=[os.path.getmtime(A+q),t]
        if old.get(n)==key: continue
        u=re.search(r'/api/media/[\w-]+\.\w+',m.call('project',{'action':'import','path':A+q})).group(0); ops+=([{'op':'delete_layer','layer':n}] if n in old else [])+[{'op':'add_layer','layerType':'audio','name':n,'start':t,'properties':{'src':u}}]; new[n]=key
    if 'words' not in old:
        sh={'color':'#120a12','blur':12,'x':0,'y':2}
        for i,(a,b,ja,en) in enumerate(WORDS): ops+=([{'op':'delete_layer','layer':f'{l} {i+1}'} for l in ('ja','en')] if old else [])+[{'op':'add_layer','layerType':'text','name':f'ja {i+1}','start':a,'end':b,'properties':{'text':ja,'x':260,'y':896,'width':1400,'fontSize':58,'fontWeight':700,'fill':'#fffaf0','textAlign':'center','shadow':sh}},{'op':'add_layer','layerType':'text','name':f'en {i+1}','start':a,'end':b,'properties':{'text':en,'x':260,'y':974,'width':1400,'fontSize':40,'fontWeight':500,'fill':'#fffaf0','textAlign':'center','shadow':sh}}]
        new['words']=1
    if ops:
        x=m.call('edit',{'project':'battle','ops':ops}); print('SOUND',x[:500])
        if 'rev ' in x[:60]: json.dump(new,open(f,'w'))
if __name__=='__main__': m=roof.build(); places(m); sound(m); roof.look(m,[float(x) for x in sys.argv[1].split(',')],'b'); m.p.stdin.close()
