# Sword poses for the battle. python3 moves.py draws them all.
from fight import *
from stand import P_,POCKET,LOOSE_L,LOOSE_R,POCKETS
import roof,sys
G={**fist('right'),**fist('left')}
def k_(**k): return BIG({**READY,**G,'face':{},'at':[0,0,0],**k})
LOW_L=dict(leftUpperLeg=[-78,26,12],leftLowerLeg=[88,0,0],leftFoot=[-10,0,0],rightUpperLeg=[22,-24,-22],rightLowerLeg=[52,0,0],rightFoot=[-24,0,14])
AIR_L=dict(leftUpperLeg=[-86,10,6],leftLowerLeg=[112,0,0],leftFoot=[24,0,0],rightUpperLeg=[14,-8,-8],rightLowerLeg=[64,0,0],rightFoot=[34,0,0])
STRIDE=dict(leftUpperLeg=[-72,4,4],leftLowerLeg=[50,0,0],leftFoot=[-10,0,0],rightUpperLeg=[42,-4,-4],rightLowerLeg=[46,0,0],rightFoot=[34,0,0])
GUARD=k_(hips=[8,-34,0],spine=[8,-6,0],chest=[4,-8,0],neck=[0,18,0],head=[0,20,0],rightUpperArm=[0,48,40],rightLowerArm=[0,62,0],leftUpperArm=[0,-52,-44],leftLowerArm=[0,-60,0])
OVERHEAD=k_(hips=[-10,-20,0],spine=[-12,-8,0],chest=[-14,-8,0],neck=[14,14,0],head=[12,12,0],rightUpperArm=[0,30,-62],rightLowerArm=[0,58,0],leftUpperArm=[0,-34,52],leftLowerArm=[0,-62,0],**AIR_L)
CUT=k_(hips=[30,24,0],spine=[22,14,0],chest=[14,14,0],neck=[-22,-18,0],head=[-20,-14,0],rightUpperArm=[0,74,36],rightLowerArm=[0,12,0],leftUpperArm=[0,30,-34],leftLowerArm=[0,-40,0],**LOW_L)
SLIDE=k_(hips=[24,-30,0],spine=[16,-10,0],chest=[8,-10,0],neck=[-14,18,0],head=[-16,18,0],rightUpperArm=[0,-40,30],rightLowerArm=[0,20,0],leftUpperArm=[0,-40,-62],leftLowerArm=[0,-20,0],**LOW_L)
RUN1=k_(hips=[30,0,0],spine=[12,-10,0],chest=[6,-10,0],neck=[-20,8,0],head=[-16,6,0],rightUpperArm=[0,-52,34],rightLowerArm=[0,20,0],leftUpperArm=[0,-50,-50],leftLowerArm=[0,-80,0],**STRIDE)
LANDED=k_(hips=[26,0,0],spine=[14,10,0],chest=[8,10,0],neck=[4,-6,0],head=[10,-6,0],rightUpperArm=[0,-30,16],rightLowerArm=[0,10,0],leftUpperArm=[0,-30,-66],leftLowerArm=[0,-50,0],**LOW_L)
REST_=BIG({**POCKETS,**fist('right'),**LOOSE_R})
ALL=[GUARD,OVERHEAD,CUT,SLIDE,RUN1,LANDED,REST_,GUARD,GUARD,GUARD,GUARD,GUARD]
GRIPS=[[0,0,-90],[0,0,-60],[60,0,-60],[-60,0,-60],[90,0,0],[-90,0,0]]
if __name__=='__main__':
    roof.PROJ,roof.NAME,roof.LEN='moves1','moves1',12.0; roof.PLACE='bare.js'
    s.SHOT={'flat':3,'draw':24,'cloth':1,'pose':[p(0,ALL[0])]+[cut(i,q) for i,q in enumerate(ALL) if i],'foe':[p(0,{'open':0})],'rock':[cut(0,{})],'camera':[p(0,C([-3.0,1.2,4.2],[0,1.02,0],28,0,flat=2))],
     'light':[p(0,{**TOWN,'place':0,'cast':'#ffffff','gale':[-.7,.25,-.2],'blade':GRIPS[0]})]+[cut(i,{**TOWN,'place':0,'cast':'#ffffff','gale':[-.7,.25,-.2],'blade':GRIPS[max(0,i-6)] if i<12 else GRIPS[0]}) for i in range(1,12)]}
    for k in s.SHOT['pose']: k.setdefault('late',.02)
    m=roof.build(); roof.look(m,[i+.5 for i in range(12)],'v'); m.p.stdin.close()
