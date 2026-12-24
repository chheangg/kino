# Natural standing poses: both arms never do the same thing. python3 stand.py draws them all.
from fight import *
import roof,sys
BASE={**STAND,'hips':[0,-10,3],'spine':[3,-2,-3],'chest':[0,-3,-3],'neck':[0,0,0],'head':[0,0,0],'at':[0,0,-.5],'leftUpperLeg':[-14,12,3],'leftLowerLeg':[22,0,0],'leftFoot':[-6,6,0],'rightUpperLeg':[2,-8,-6],'rightLowerLeg':[2,0,0],**fist('right',.3),**fist('left',.3)}
POCKET=dict(rightUpperArm=[20,28,75],rightLowerArm=[0,46,0])
LOOSE_L=dict(leftUpperArm=[6,0,-80],leftLowerArm=[0,-14,0]); LOOSE_R=dict(rightUpperArm=[8,0,80],rightLowerArm=[0,16,0])
P_=lambda *d,**k: {**BASE,**{a:b for x in d for a,b in x.items()},**k}
POCKETS=P_(POCKET,LOOSE_L)
BOTH=P_(POCKET,dict(leftUpperArm=[22,-24,-73],leftLowerArm=[0,-42,0]),spine=[-3,-2,-3])
CROSS=P_(dict(rightUpperArm=[-22,52,66],rightLowerArm=[0,98,0],leftUpperArm=[-14,-50,-70],leftLowerArm=[0,-104,0]),spine=[-2,-2,-2])
HIP=P_(dict(leftUpperArm=[14,0,-48],leftLowerArm=[0,0,-82]),LOOSE_R)
REACH_=P_(POCKET,dict(leftUpperArm=[0,-66,-30],leftLowerArm=[0,-16,0]),**fist('left',.1))
POINT=P_(POCKET,dict(leftUpperArm=[0,-80,-8],leftLowerArm=[0,-6,0]))
NECK=P_(dict(rightUpperArm=[0,-14,-8],rightLowerArm=[0,0,-138]),LOOSE_L,head=[8,0,-6])
SLOUCH=P_(LOOSE_R,LOOSE_L,spine=[10,-2,-2],head=[-4,0,0])
ALL=[POCKETS,BOTH,CROSS,HIP,REACH_,POINT,NECK,SLOUCH]
if __name__=='__main__':
    roof.PROJ,roof.NAME,roof.LEN='stand1','stand1',9.0
    cam=C([-1.3,1.45,3.4],[0,1.25,-.5],26,0,flat=4)
    s.SHOT={'flat':4,'draw':24,'pose':[p(0,turn(ALL[0],8))]+[cut(i,turn(q,8)) for i,q in enumerate(ALL) if i],'foe':[p(0,{'open':0})],'rock':[cut(0,{})],'camera':[p(0,cam)],'light':[p(0,TOWN)]}
    m=roof.build(); roof.look(m,[i+.5 for i in range(len(ALL))],'st'); m.p.stdin.close()
