def fist(side,k=1):
    s=-1 if side=='left' else 1; d={}
    for f in('Index','Middle','Ring','Little'):
        d[f'{side}{f}Proximal']=[0,0,s*78*k]; d[f'{side}{f}Intermediate']=[0,0,s*95*k]; d[f'{side}{f}Distal']=[0,0,s*60*k]
    d[f'{side}ThumbProximal']=[30*k,-s*40*k,s*30*k]; d[f'{side}ThumbIntermediate']=[0,-s*70*k,0]; d[f'{side}ThumbDistal']=[0,-s*50*k,0]
    return d
def claw(side):
    s=-1 if side=='left' else 1; d={}
    for f,y in zip(('Index','Middle','Ring','Little'),(12,3,-6,-16)):
        d[f'{side}{f}Proximal']=[0,s*y,-s*14]; d[f'{side}{f}Intermediate']=[0,0,s*38]; d[f'{side}{f}Distal']=[0,0,s*34]
    d[f'{side}ThumbProximal']=[0,s*-18,0]; d[f'{side}ThumbDistal']=[0,s*30,0]
    return d
PUNCH={'hips':[14,28,0],'spine':[12,8,0],'chest':[8,8,0],'neck':[-10,-16,0],'head':[-14,-24,6],
 'rightShoulder':[0,18,0],'rightUpperArm':[0,30,-4],'rightLowerArm':[0,4,0],'rightHand':[0,0,0],
 'leftShoulder':[0,10,0],'leftUpperArm':[0,42,-48],'leftLowerArm':[0,-105,0],
 'leftUpperLeg':[-82,-8,8],'leftLowerLeg':[88,0,0],'leftFoot':[-14,0,0],
 'rightUpperLeg':[26,-6,-10],'rightLowerLeg':[26,0,0],'rightFoot':[28,0,0],'rightToes':[-30,0,0],
 'face':{'Angry':1,'E':0.55},**fist('right'),**fist('left')}
CAST={'hips':[4,-12,0],'spine':[8,-6,0],'chest':[4,-4,0],'neck':[8,10,0],'head':[8,10,-6],
 'rightUpperArm':[0,88,-10],'rightLowerArm':[0,14,0],'rightHand':[0,0,-62],
 'leftUpperArm':[0,30,-62],'leftLowerArm':[0,-28,0],
 'leftUpperLeg':[-10,20,16],'leftLowerLeg':[18,0,0],'leftFoot':[-8,0,-14],'rightUpperLeg':[6,-20,-20],'rightLowerLeg':[14,0,0],'rightFoot':[-14,0,16],
 'face':{'Angry':0.9},**claw('right'),**claw('left')}
FIRE={'key':[-0.55,0.6,0.55],'keyColor':'#fff4ea','shade':'#6a68b4','skinShade':'#c06f86','rim':[0.75,0.25,-0.6],'rimColor':'#ff6a2c','glow':1,'fireColor':'#ff8a3a','fireOn':'rightHand'}
DAY={'key':[-0.35,0.8,0.65],'keyColor':'#fffaf2','glow':0,'shade':'#a79fa8','skinShade':'#d9a79c'}
SHOW={**CAST,'hips':[2,-18,0],'spine':[4,-8,0],'chest':[2,-6,0],'neck':[-2,16,0],'head':[-10,16,-12],'rightShoulder':[0,20,0],'rightUpperArm':[0,62,26],'rightLowerArm':[0,46,0],'rightHand':[0,0,0],'leftUpperArm':[0,-10,-66],'leftLowerArm':[0,-40,0],**fist('right'),'face':{'Joy':0.0,'Fun':0.7,'A':0.8}}
