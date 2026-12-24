# Original score for the battle: drums, plucked shamisen, low strings, a breathy flute. All made here from tones and noise.
import numpy as np, struct
exec(open('sounds.py').read().split('w=band(')[0]); T=22.0; n=int(R*T); mus=np.zeros(n); rng=np.random.default_rng(5)
def add(t,x,g):
    i=int(t*R); m=min(len(x),n-i)
    if m>0: mus[i:i+m]+=x[:m]*g
HZ=lambda k: 440*2**((k-69)/12)   # note numbers; the scale is D, Eb, G, A, Bb
def pluck(k,d=1.0,bite=.6):
    f=HZ(k); L=int(R/f); b=rng.uniform(-1,1,L); b=np.convolve(b,np.ones(3)/3,'same'); m=int(R*d); o=np.empty(m); o[:L]=b[:m]
    reps=m//L+1; cur=b
    for r in range(1,reps):
        cur=.5*(cur+np.roll(cur,1))*.994; s=o[r*L:(r+1)*L]; s[:]=cur[:len(s)]
    t=np.arange(m)/R; hit=band(rng.standard_normal(m),900,5000)*np.exp(-t*90)*bite; return norm(np.tanh(1.8*o)+hit)*np.minimum(1,(d-t)*30)
def taiko(big=1,d=1.1): t=tt(d); f=(52 if big else 88)+(70 if big else 90)*np.exp(-t*26); return norm(np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*(4.2 if big else 8))+.55*band(rng.standard_normal(len(t)),120,1500)*np.exp(-t*38))
def rim(): t=tt(.12); return norm(band(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*70)+np.sin(2*np.pi*820*t)*np.exp(-t*60))
def strings(ks,d,att=.02,rel=.12,bright=2200):
    t=tt(d); x=np.zeros(len(t))
    for k in ks:
        for det in (-.09,-.03,.04,.10): f=HZ(k+det)*(1+.0025*np.sin(2*np.pi*5.3*t+det*50)*np.minimum(1,t*2)); ph=np.cumsum(f)/R+rng.random(); x+=2*(ph%1)-1
    return norm(band(x,90,bright))*np.minimum(1,t/att)*np.minimum(1,(d-t)/rel)
def flute(k,d,slide=0):
    t=tt(d); vib=.12*np.sin(2*np.pi*5*t)*np.clip(t*1.6-.4,0,1); f=HZ(k+vib-slide*np.exp(-t*12)); ph=2*np.pi*np.cumsum(f)/R; x=np.sin(ph)+.28*np.sin(2*ph)+.10*np.sin(3*ph)+.35*norm(band(rng.standard_normal(len(t)),HZ(k)*.9,HZ(k)*2.5)); return norm(x)*np.minimum(1,t*14)*np.minimum(1,(d-t)*5)
def swell(d): t=tt(d); return norm(band(rng.standard_normal(len(t)),900,9000)*(t/d)**3)
B=60/144; S=B/4
add(0,strings([38,45],2.4,.8,.5,500),.22); add(.0,taiko(),.5); add(1.0,taiko(),.45); add(1.62,rim(),.3); add(1.55,swell(.45),.25); add(2.0,taiko(),1); add(2.0,strings([38,39,50],1.1,.01,.9,1600),.5)
# close-up: the shamisen walks in
for i,k in enumerate([62,None,62,63,62,None,57,58,57,None,55,57]): 
    if k: add(2.46+i*S*2,pluck(k,.8),.30)
add(2.3,strings([38,45],2.7,.5,.2,700),.20)
for i,g in enumerate((.35,.45,.6,.8)): add(4.54+i*S,taiko(0),g)
# the fight: 16ths, drums, bass, a rising line
t0=4.96; RIFF=[62,62,74,62,63,62,70,69,62,62,74,62,67,69,70,69]
for b in range(int((8.72-t0)/S)):
    t=t0+b*S; add(t,pluck(RIFF[b%16],.35,.9),.30 if b%4 else .42); add(t,rim(),.10 if b%2 else .05)
    if b%16 in (0,3,6,8,11,14): add(t,taiko(),.75 if b%8==0 else .55)
    if b%4==2: add(t,taiko(0,.5),.30)
for i,(r,h) in enumerate([(38,[50,57,62]),(39,[51,55,63]),(43,[55,58,67]),(45,[57,61,69])]): t=t0+i*B*2.25; add(t,strings([r,r+12]+h,B*2.2,.01,.06,2600),.40)
# thrown back, then the held breath
add(8.75,taiko(),1); add(8.75,strings([38,45],1.3,.01,1.0,900),.40); add(9.96,strings([50,51],1.5,.9,.05,2400),.26)
for a in (10.5,): add(a,taiko(),.8); add(a,strings([38,50,57,63],1.0,.01,.4,2400),.34)
for i in range(18): add(11.5+i*(.62/18),taiko(0,.3),.15+.55*i/18)
add(11.3,swell(.82),.40); add(12.125,taiko(),1); add(12.125,strings([43,50,55,58,62],.9,.01,.8,2600),.42)
# time slows: a flute over almost nothing
add(12.4,strings([38,50,57],2.7,.8,.25,650),.26); add(12.62,flute(74,.62,1.5),.26); add(13.22,flute(75,.24),.24); add(13.44,flute(74,.34),.25); add(13.76,flute(69,1.10,.8),.28)
for t,k in ((12.62,50),(13.02,57),(13.44,62),(13.86,63),(14.28,57)): add(t,pluck(k,1.6,.15),.17)
add(14.35,swell(.62),.45)
# the drop and the cut
add(15.0,taiko(),1); add(15.0,strings([38,39,50,51],.55,.005,.1,3000),.50)
for i in range(4): add(15.42+i*S*.62,taiko(0,.3),.5+.12*i)
add(15.70,taiko(),1.2); add(15.70,strings([38,45,50,57,62,69],.75,.005,.5,3400),.62)
# silence, the line, the burst
add(17.28,strings([74,75],.30,.02,.08,5000),.12); add(18.06,taiko(),1.2); add(18.06,strings([31,43,50,55,58,62,67],1.9,.01,1.4,2600),.60)
# after: the same tune, at rest
for t,k in ((19.0,62),(19.42,67),(19.84,69),(20.26,70),(20.68,69),(21.1,62)): add(t,pluck(k,1.9,.12),.22)
add(18.9,strings([43,50,58],3.0,.8,1.4,800),.22); add(19.84,flute(74,1.7,.8),.20)
def room(x,d,g):
    t=tt(d); ir=band(rng.standard_normal(len(t)),200,5000)*np.exp(-t*6.9/d); ir/=np.sqrt(np.sum(ir**2)); N=1<<int(np.ceil(np.log2(len(x)+len(ir)))); return x+g*np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:len(x)]
if __name__=='__main__':
    def save(f,x): b=(np.clip(x,-1,1)*32000).astype('<i2').tobytes(); open(f,'wb').write(b'RIFF'+struct.pack('<I',36+len(b))+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,1,R,R*2,2,16)+b'data'+struct.pack('<I',len(b))+b)
    m=room(mus,1.8,.28); m=np.tanh(m*1.05); m[-int(R*.7):]*=np.linspace(1,0,int(R*.7))
    # voice: 48 kHz, even level, a little of the court around it; the music steps back under each line
    duck=np.ones(n)
    for name,t in (('j1',2.72),('j2',10.42),('j3',14.02)):
        b=open(f'voice/jm_kumo-{name}.wav','rb').read(); a=np.frombuffer(b[44:],'<i2').astype(float)/32768; loud_=np.where(np.abs(a)>.03)[0]; a=a[max(0,loud_[0]-600):loud_[-1]+2400]
        x=np.interp(np.arange(len(a)*2)/2,np.arange(len(a)),a); x=band(x,90,9500); x=norm(np.tanh(2.0*norm(x))); x=np.concatenate([x,np.zeros(int(R*.5))]); save(f'voice/{name}.wav',norm(room(x,.7 if name!='j3' else 1.6,.10 if name!='j3' else .22))*.92); print(name,t,round(len(a)/24000,2),'s'); i=int(t*R); duck[i:i+len(a)*2]=.42
    duck=np.convolve(duck,np.hanning(7200)/np.sum(np.hanning(7200)),'same'); save('sfx/score.wav',m/np.max(np.abs(m))*.80*duck)
