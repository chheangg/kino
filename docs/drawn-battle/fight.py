# The fight: python3 fight.py 0.5,1.5,...   Every shot is a held drawing; moves are two or three drawings on threes.
import roof,sys
from roof import *
roof.PROJ,roof.NAME,roof.LEN='fight7','fight7',11.75
def p(t,v,**k): return {'t':t,'v':v,**k}
cut=lambda t,v,**k: p(t,v,cut=1,**k)
snap=lambda t,v,n=1: p(t,v,n=n,hold=2,ease='snap')
m=lambda t,v,n,ease='snap': p(t,v,n=n,ease=ease) # n drawings on the way in, one per frame
act=lambda t,v,go=.8,late=.13: p(t,v,cut=1,go=go,late=late) # cut in on a move that has already begun
# hold one drawing dead still until t0, then snap to the next by t1: big first step, small last ones, on twos
go=lambda a,t0,t1,b,n=2: [p(t0,a,go=2.2),p(t1,b,n=n)]
# drawn proportions: a bigger head and bigger hands than a real body
def BIG(q): g=q.get('grow',{}); return {**q,'grow':{'head':1.18,'legs':.10,'leftHand':1.12,**{k:v for k,v in g.items() if k!='rightHand'},'rightHand':max(1.12,g.get('rightHand',1)*1.12)}}
ANGRY={'BRW_Angry':1,'EYE_Angry':.7,'MTH_Down':.6}; YELL={'BRW_Angry':1,'EYE_Angry':.6,'A':.9}
READY=turn({**TIGHT,'hips':[8,-34,0],'spine':[8,-6,0],'leftUpperLeg':[-30,12,14],'leftLowerLeg':[34,0,0],'rightUpperLeg':[8,-14,-16],'rightLowerLeg':[22,0,0],'rightUpperArm':[0,10,50],'rightLowerArm':[0,95,0],'leftUpperArm':[0,-10,-52],'leftLowerArm':[0,-95,0]},20,fury=.8,face=ANGRY)
DUCK=turn({**READY,'hips':[42,-20,0],'spine':[22,0,0],'chest':[12,0,0],'neck':[-24,0,0],'head':[-26,0,0],'leftUpperLeg':[-118,16,14],'leftLowerLeg':[112,0,0],'leftFoot':[-24,0,0],'rightUpperLeg':[-52,-20,-18],'rightLowerLeg':[118,0,0],'rightFoot':[-8,0,0],'leftUpperArm':[0,30,-30],'rightUpperArm':[0,-30,40]},10,fury=1,face=ANGRY)
LEAN=turn({**READY,'hips':[-26,-30,0],'spine':[-16,0,0],'chest':[-14,0,0],'neck':[16,0,0],'head':[14,0,0],'leftUpperLeg':[-6,10,16],'leftLowerLeg':[48,0,0],'rightUpperLeg':[38,-14,-20],'rightLowerLeg':[14,0,0],'rightUpperArm':[0,-40,22],'rightLowerArm':[0,30,0],'leftUpperArm':[0,-30,-26],'leftLowerArm':[0,-34,0]},24,fury=1,face=ANGRY)
def mix(a,b,k): return {n:([x+(y-x)*k for x,y in zip(a.get(n,[0,0,0]),b.get(n,[0,0,0]))] if isinstance(b.get(n,a.get(n)),list) else b.get(n,a.get(n))) for n in {**a,**b}}
BRACE=mix(READY,DUCK,.22); DUCK2=mix(READY,DUCK,1.10); LEAN2=mix(READY,LEAN,1.18); END0=mix(END,EASE,.0); END0['head']=[14,-6,0]; END0['spine']=[8,-6,0]
# weight on one leg: hips tip one way, shoulders the other, one knee loose, arms not alike
END=turn({**END,'hips':[-3,-158,-6],'spine':[4,-4,6],'chest':[-4,-6,5],'leftUpperLeg':[-20,16,7],'leftLowerLeg':[30,0,0],'leftFoot':[-6,12,0],'rightUpperLeg':[4,-8,-2],'rightLowerLeg':[0,0,0],'rightUpperArm':[14,0,66],'rightLowerArm':[0,34,0],'leftUpperArm':[-6,0,-64],'leftLowerArm':[0,-26,0]},-26,tilt=5,fury=.7,face=ANGRY); END0=mix(END,END,1); END0['head']=[-3,-12,3]; END0['spine']=[11,-4,6]; END0['chest']=[4,-6,5]
W=dict(yaw=180,eyeAt=0,spin=0)
SHUT={**W,'at':[1.0,0,4.2],'open':0,'aim':[0,1,.12],'hip':[0,1.25,0],'chest':[0,2.0,.05],'armL':[.42,.85,.1],'armR':[-.42,.85,.1],'eyeAt':0}
OPEN={**SHUT,'open':1.05,'aim':[0,.75,1],'armL':[1.15,1.35,.35],'armR':[-1.15,1.35,.35],'legL':[.42,0,.1],'legR':[-.42,0,0]}
SQUAT={**SHUT,'hip':[0,1.02,-.1],'chest':[0,1.66,.14],'aim':[0,.8,.5],'armL':[.62,.75,-.2],'armR':[-.62,.75,-.2]}; WIDE={**OPEN,'open':1.18,'hip':[0,1.32,0],'chest':[0,2.1,.05],'armL':[1.35,1.75,.3],'armR':[-1.35,1.75,.3]}
STAB0={**W,'at':[0,0,2.7],'open':0,'eyeAt':-90,'hip':[0,1.1,-.35],'chest':[0,1.75,-.55],'aim':[0,.15,1],'legL':[.2,0,.45],'legR':[-.2,0,-.75],'armL':[.5,1.2,-.9],'armR':[-.5,1.9,-1.0]}
STAB1={**STAB0,'at':[0,0,2.15],'hip':[0,1.05,.35],'chest':[0,1.52,.72],'aim':[0,.10,1],'legL':[.2,0,.8],'legR':[-.2,0,-1.0],'armL':[.55,1.35,-.35],'armR':[-.55,1.6,-.6]}
STABUP={**STAB0,'at':[0,0,2.85],'chest':[0,1.68,-.78],'armL':[.5,1.1,-1.15],'armR':[-.5,1.8,-1.25]}; STAB2={**STAB1,'at':[0,0,2.02],'chest':[0,1.50,.80]}
CLAW0={**W,'at':[0,0,2.7],'open':1,'aim':[0,1,.45],'eyeAt':-55,'hip':[0,1.2,-.1],'chest':[0,1.9,-.1],'legL':[.25,0,.4],'legR':[-.25,0,-.4],'armR':[-.55,2.6,-1.05],'armRBend':[-.2,.1,-.5],'armRSize':1.6,'armL':[.5,1.1,.5]}
CLAW1={**CLAW0,'at':[0,0,2.85],'chest':[0,1.75,.45],'aim':[0,.8,.8],'armR':[-.35,1.86,2.75],'armRBend':[-.1,.45,.2],'armRSize':1.9}
CLAW2={**CLAW1,'chest':[0,1.65,.5],'armR':[-.3,.66,1.95],'armRBend':[-.1,.55,.35]}
CLAWUP={**CLAW0,'chest':[0,1.98,-.28],'armR':[-.6,2.85,-1.3],'aim':[0,1,.25]}; CLAW3={**CLAW2,'chest':[0,1.70,.42],'armR':[-.3,.74,1.85]}
WALL={**W,'at':[0,0,2.28],'open':1.05,'aim':[0,.02,1],'hip':[0,1.05,-.15],'chest':[0,1.42,.02],'legL':[.25,0,.35],'legR':[-.25,0,-.55],'eyeAt':-90,'armL':[.75,1.5,.1],'armR':[-.75,1.2,.1]}
BENT={**WALL,'at':[0,0,2.7],'open':1.12,'aim':[-.30,.55,1],'eyeAt':-10,'wide':1,'look':1.2,'eye':1.15,'chest':[0,1.5,-.45],'hip':[0,1.15,.15],'armL':[.9,1.9,.9],'armR':[-.9,1.0,1.0],'legL':[.25,.12,.9],'legR':[-.25,0,.35]}
DONE={**W,'high':1,'at':[0,.95,4.35],'open':1.1,'aim':[.22,.75,.8],'wide':1,'look':1.2,'eye':1.1,'eyeAt':0,'hip':[0,.75,.1],'chest':[0,1.35,-.05],'armL':[1.05,1.75,.25],'armR':[-1.1,.55,.45],'legL':[.45,-.35,.75],'legR':[-.35,-.5,.55]}
# thrown: limbs trail behind the body; then flat against the rock, then sitting at its foot, folded
FLY={**W,'high':1,'at':[0,.55,2.5],'open':1.12,'aim':[0,.75,.8],'wide':1,'look':1.2,'eyeAt':-50,'hip':[0,.75,-.25],'chest':[0,1.2,-.55],'armL':[.5,1.45,.75],'armR':[-.5,1.15,.8],'legL':[.2,.55,.85],'legR':[-.2,.25,.8]}
HIT={**FLY,'at':[0,.60,4.55],'open':1.3,'aim':[0,1,.35],'hip':[0,.8,.05],'chest':[0,1.35,-.10],'armL':[.9,2.05,.15],'armR':[-.8,1.95,.15],'legL':[.3,.35,.75],'legR':[-.3,.05,.65]}
STUCK={**HIT,'open':1.05,'armL':[.95,1.75,.1],'armR':[-.85,1.6,.1],'legL':[.3,.12,.5],'legR':[-.3,-.05,.42]}
SAT={**STUCK,'at':[0,0,4.45],'high':0,'open':.95,'aim':[0,.9,.6],'hip':[0,.30,.05],'chest':[0,.92,-.12],'belly':[0,0,-.02],'armL':[.62,.10,.35],'armR':[-.62,.10,.35],'legL':[.30,0,.95],'legR':[-.30,0,.85],'legLBend':[.05,.30,0],'legRBend':[-.05,.30,0],'look':.7,'wide':0}
FOLD={**SAT,'chest':[0,.86,.02],'open':.12,'aim':[.10,.75,.75],'look':-.3,'scowl':0,'eyeAt':0}
FLAT={**HIT,'open':1.38,'chest':[0,1.28,-.02],'hip':[0,.86,.10],'armL':[1.0,2.0,.22],'armR':[-.95,1.85,.22]}
LAND={**SAT,'chest':[0,.80,-.04],'hip':[0,.25,.05],'aim':[0,.75,.8],'open':.82}
PUSHED={**WALL,'at':[0,0,2.52],'aim':[0,.12,1],'chest':[0,1.42,-.12]}
EYE={**OPEN,'aim':[0,.05,1],'look':.35}; LAST={**SAT,'chest':[0,.98,-.16]}
NONE={'open':0}
TOWN={**DUSK,'washA':[.80,.84,.90],'washB':[.92,.87,.82]}
SIDE=C([-6.2,1.15,1.25],[0,1.50,1.25],31,0); NEAR=C([-4.6,1.05,1.15],[0,1.20,1.15],37,4)
ROCK=C([-6.4,1.45,4.9],[0,1.62,4.9],33,0)
s.SHOT={'flat':9,'draw':24,
 'pose':[p(0,BIG(READY)),cut(1.25,STARE),*go(STARE,1.625,1.75,GLARE,1),
   # the claw: braces, holds, drops under it, holds
   cut(3.0,BIG(READY),late=.05),*go(BIG(READY),3.17,3.33,BIG(BRACE)),*go(BIG(BRACE),3.5,3.667,BIG(DUCK2),1),p(3.833,BIG(DUCK),n=2),
   cut(4.5,BIG(READY),late=.05),*go(BIG(READY),4.667,4.833,BIG(BRACE)),*go(BIG(BRACE),4.958,5.125,BIG(LEAN2),1),p(5.292,BIG(LEAN),n=2),
   cut(5.75,CL0),*go(CL0,5.833,6.0,CL1),
   # the punch: coil in three drawings, hold it, two frames out, freeze on the hit
   cut(6.25,BIG(COIL),late=.03),*go(BIG(COIL),6.333,6.583,BIG(DEEP)),p(6.875,BIG(DEEP)),p(6.93,BIG(SMEAR)),p(6.96,BIG(BLOW)),*go(BIG(BLOW),7.167,7.333,BIG(PUSH)),
   cut(9.75,BIG(END0)),*go(BIG(END0),10.79,11.0,BIG(END))],
 'foe':[p(0,SHUT,late=.05),*go(SHUT,.417,.583,SQUAT),p(.667,SQUAT),p(.792,WIDE),p(1.0,OPEN,n=2),cut(1.25,NONE),
   cut(2.125,EYE),p(2.54,EYE),p(2.667,{**EYE,'wide':1,'look':1.3,'scowl':0}),
   cut(3.0,CLAW0,late=.04),*go(CLAW0,3.083,3.333,CLAWUP),p(3.5,CLAWUP),p(3.583,CLAW1),p(3.667,CLAW2),p(3.833,CLAW3,n=2),
   cut(4.5,STAB0,late=.04),*go(STAB0,4.583,4.833,STABUP),p(4.958,STABUP),p(5.083,STAB2),p(5.25,STAB1,n=2),cut(5.75,NONE),
   cut(6.25,WALL,late=.03),*go(WALL,7.167,7.333,PUSHED),
   act(7.5,WALL,go=1.6,late=.06),p(7.625,{**BENT,'chest':[0,1.45,-.7],'aim':[-.3,.95,1]}),p(7.833,BENT,n=2),
   # thrown fast, flattened, stuck there for a beat, then dropped
   act(8.25,{**FLY,'at':[0,.75,1.9]},go=1,late=.05),p(8.458,HIT),p(8.542,FLAT),p(8.708,STUCK,n=2),p(8.958,STUCK),p(9.083,mix(STUCK,SAT,.32)),p(9.167,SAT),p(9.208,LAND),p(9.417,{**SAT,'chest':[0,.98,-.16]},n=2),
   # one last look, then it folds shut; only then he looks up
   cut(9.75,LAST,late=.04),*go(LAST,10.0,10.125,{**LAST,'chest':[0,1.05,-.18],'open':1.06,'look':.6}),p(10.25,{**LAST,'chest':[0,1.05,-.18],'open':1.06,'look':.6}),p(10.375,{**FOLD,'open':.04,'chest':[0,.80,.08],'aim':[.10,.60,.90]}),p(10.542,FOLD,n=2)],
 'rock':[cut(0,{'at':[1.0,1.45,7.4],'size':1.9,'turn':0}),cut(2.0,{}),cut(8.25,{'at':[0,1.45,6.75],'size':1.9,'turn':0}),cut(8.5,{'at':[0,1.45,6.75],'size':1.9,'turn':0,'broken':1})],
 'camera':[p(0,C([1.7,1.45,-4.6],[.30,1.50,2],35,0)),cut(1.25,C([-1.25,-.62,2.8],[0,.03,.03],4.5,-5,on='head',flat=1)),
   cut(2.125,C([.35,1.2,.2],[1.0,1.42,3.4],20,7)),cut(3.0,SIDE),cut(4.5,NEAR),cut(5.75,C([-2.6,.1,1.6],[0,-.01,.03],3.4,8,on='rightHand',flat=1)),
   cut(6.25,C([-5.0,.95,.85],[0,1.22,.85],30,5)),cut(7.5,C([-1.9,1.0,-1.2],[0,1.55,2.3],34,-8)),cut(8.25,ROCK),cut(8.5,{**ROCK,'shake':.03}),cut(8.62,ROCK),cut(9.75,C([-3.0,1.45,-3.0],[.15,1.42,2.2],33,0))],
 'light':[p(0,TOWN),cut(1.25,{**GOLD,'wind':0,'washA':[.90,.91,.95],'washB':[.95,.92,.89]}),cut(2.125,{**HOT,'alone':1}),cut(3.0,TOWN),cut(4.5,HOT),cut(5.75,HOT),
   cut(7.0,{**HOT,'ink':1}),cut(7.08,{**HOT,'ink':2}),cut(7.16,HOT),cut(7.5,{**HOT,'alone':1}),cut(8.25,{**TOWN,'alone':1}),cut(9.75,TOWN)]}
s.BACK=roof.RAYS+'''fn paint(uv: vec2f) -> vec4f { let t = floor(time * 24.0 + 0.001) / 24.0; let k = floor(time * 8.0 + 0.01) / 8.0; let m = vec2f(0.50, 0.50);
  if (t >= 6.99 && t < 7.08) { return vec4f(mix(vec3f(1.0), vec3f(0.0), rays(uv, m, 1.0, 170.0, 0.26)), 1.0); }
  if (t >= 7.08 && t < 7.16) { return vec4f(mix(vec3f(0.0), vec3f(1.0), rays(uv, m, 2.0, 150.0, 0.28)), 1.0); }
  if (t < 2.99) { return vec4f(four(strokes(uv, 0.4, 1.3), vec3f(0.09, 0.05, 0.07), vec3f(0.20, 0.07, 0.09), vec3f(0.34, 0.11, 0.11), vec3f(0.52, 0.20, 0.15)), 1.0); }
  if (t < 5.74) { return vec4f(four(strokes(uv, select(0.3, 0.9, t > 5.07), 0.10), vec3f(0.10, 0.12, 0.17), vec3f(0.17, 0.21, 0.27), vec3f(0.29, 0.34, 0.39), vec3f(0.60, 0.59, 0.55)), 1.0); }
  if (t < 6.24) { return vec4f(four(strokes(uv, 0.2, 0.5), vec3f(0.10, 0.11, 0.15), vec3f(0.15, 0.17, 0.22), vec3f(0.24, 0.26, 0.31), vec3f(0.42, 0.42, 0.44)), 1.0); }
  return vec4f(four(strokes(uv, select(0.6, k, t < 6.99), 0.06), vec3f(0.23, 0.07, 0.08), vec3f(0.44, 0.13, 0.11), vec3f(0.64, 0.27, 0.17), vec3f(0.84, 0.68, 0.50)), 1.0); }'''
roof.FRONT=roof.RAYS+'''// Drawn effects: a dry brush arc behind a claw, a cut-paper star where a blow lands.
fn arc(uv: vec2f, c: vec2f, r: f32, wide: f32, a0: f32, a1: f32) -> f32 { let p = (uv - c) * vec2f(1.778, 1.0); let a = atan2(p.y, p.x); let k = clamp((a - a0) / (a1 - a0), 0.0, 1.0); let d = (length(p) - r) / (wide * k * (1.15 - k) * 3.0 + 0.0001); let dry = v2(vec2f(length(p) * 90.0, a * 2.0)); if (a < a0 || a > a1 || abs(d) > 1.0 || dry > 0.42 + 0.5 * k) { return 0.0; } return 1.0; }
fn star(uv: vec2f, c: vec2f, r: f32, seed: f32) -> f32 { let p = (uv - c) * vec2f(1.778, 1.0); let a = atan2(p.y, p.x) / 6.28318 * 11.0 + seed; let i = floor(a); let f = abs(fract(a) - 0.5) * 2.0; let tall = r * (0.45 + 0.75 * hash3(vec2f(i - floor(i / 11.0) * 11.0, seed)).x); return step(length(p), mix(tall, r * 0.26, pow(f, 0.55))); }
fn paint(uv: vec2f) -> vec4f { let t = floor(time * 24.0 + 0.001) / 24.0; let cream = vec3f(1.0, 0.96, 0.88); let red = vec3f(0.80, 0.22, 0.16);
  if (t >= 3.53 && t < 3.86) { let a = arc(uv, vec2f(0.62, 0.62), select(0.47, 0.50, t > 3.66), select(0.075, 0.045, t > 3.66), -2.9, -0.7); return vec4f(cream, a); }
  if (t >= 5.07 && t < 5.32) { let y = abs(uv.y - 0.36 - 0.02 * sin(uv.x * 9.0)); let dry = v2(vec2f(uv.x * 4.0, uv.y * 160.0)); return vec4f(cream, step(y, 0.05) * step(dry, 0.36) * step(0.60, uv.x)); }
  if (t >= 7.16 && t < 7.49) { let c = vec2f(0.63, 0.52); let big = select(0.27, 0.18, t > 7.28); let sd = select(1.0, 4.0, t > 7.28); if (star(uv, c, big * 0.62, sd + 2.0) > 0.5) { return vec4f(cream, 1.0); } return vec4f(red * 0.55, star(uv, c, big, sd)); }
  if (t >= 7.49 && t < 7.74) { return vec4f(cream, rays(uv, vec2f(0.5, 0.45), 3.0, 120.0, 0.50)); }
  if (t >= 8.49 && t < 8.75) { let c = vec2f(0.53, 0.50); if (t < 8.62 && star(uv, c, 0.20, 6.0) > 0.5) { return vec4f(cream, 1.0); } return vec4f(cream, rays(uv, c, 5.0, 120.0, 0.42)); }
  return vec4f(cream, 0.0); }'''
for tr in ('pose','foe'):
    for k in s.SHOT[tr]: k['t']=round(round(k['t']*24)/24-.0004,4) if k['t'] else 0
if __name__=='__main__': m=roof.build(); roof.look(m,[float(x) for x in sys.argv[1].split(',')],'g'); m.p.stdin.close()
