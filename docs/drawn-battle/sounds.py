# Fight sounds made from noise and tones, one mixed track. No samples.
import numpy as np, struct
R=48000; T=22.0; n=int(R*T); out=np.zeros(n); rng=np.random.default_rng(3)
def band(x,lo,hi):
    f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); f*=1/(1+(lo/np.maximum(q,1))**4)/(1+(q/hi)**4); return np.fft.irfft(f,len(x))
def put(t,x,g):
    t=t+2 if t>=12.9 else t; i=int(t*R); m=min(len(x),n-i); out[i:i+m]+=x[:m]*g
tt=lambda d: np.arange(int(R*d))/R
def norm(x): return x/np.max(np.abs(x))
def whoosh(d,lo=300,hi=3500,peak=.5): t=tt(d)/d; return norm(band(rng.standard_normal(len(t)),lo,hi)*np.where(t<peak,(t/peak)**2.5,((1-t)/(1-peak))**1.6))
def boom(d,f0=95,f1=32): t=tt(d); f=f1+(f0-f1)*np.exp(-t*9); return norm(np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*3.6/d)+.5*band(rng.standard_normal(len(t)),40,900)*np.exp(-t*9))
def clang(d,base=1): t=tt(d); x=sum(a*np.sin(2*np.pi*f*base*t+p)*np.exp(-t*k) for f,a,k,p in ((1870,1,5,0),(2741,.8,6,1),(3912,.7,8,2),(5230,.5,10,.5),(7411,.35,14,.2))); return norm(x+1.2*band(rng.standard_normal(len(t)),2000,9000)*np.exp(-t*60))
def shing(d): t=tt(d); return norm(np.sin(2*np.pi*np.cumsum(3200+1500*t/d)/R)*np.exp(-t*4)*.5+band(rng.standard_normal(len(t)),4000,12000)*np.exp(-t*7)*np.minimum(1,t*60))
def roar(d): t=tt(d); f=70+18*np.sin(2*np.pi*5*t)+30*np.exp(-t*4); ph=2*np.pi*np.cumsum(f)/R; x=np.tanh(3*(np.sin(ph)+.6*np.sin(2.02*ph)+.4*np.sin(3.1*ph)))+.9*band(rng.standard_normal(len(t)),150,1400)*(1+.7*np.sin(2*np.pi*31*t)); return norm(x*np.minimum(1,t*18)*np.minimum(1,(d-t)*3))
w=band(rng.standard_normal(n),120,650); t=np.arange(n)/R; out+=norm(w)*.10*(.6+.4*np.sin(t*1.3)*np.sin(t*.7+1))
put(.35,boom(1.5,60,26),.45); put(1.625,clang(.5,.45),.12); put(1.98,whoosh(.35,150,1500),.5); put(2.05,boom(.8),.5)
put(4.42,shing(.9),.35); put(5.12,roar(.95),.55); put(5.17,boom(1.1),.7); put(5.92,whoosh(.42,200,2500),.7)
for a in (6.37,6.62,6.88,7.12): put(a,whoosh(.22,400,3000),.28); put(a+.02,boom(.14,140,70),.22)
put(7.46,clang(1.4),.55); put(7.46,boom(1.0),.8)
for a in (7.7,7.88,8.04,8.2,8.36): put(a,clang(.3,1.2+.3*rng.random()),.12)
put(8.5,whoosh(.45,200,2200,.3),.6); put(8.75,whoosh(1.1,500,5000,.1),.35)
for a in (9.96,10.22): put(a,boom(.3,70,40),.55); put(a+.13,boom(.25,60,38),.35)
put(10.48,clang(.5,.6),.14); 
for i in range(9): put(10.5+i*.1+.04*rng.random(),band(rng.standard_normal(int(R*.05)),2500,9000)*2,.10)
put(11.46,whoosh(.7,300,4000,.85),.6); put(12.12,whoosh(.5,250,2500,.2),.5)
put(13.5,whoosh(.24,500,6000,.8),.9); put(13.70,shing(1.3),.4); put(13.70,boom(1.2,120,30),.9)
put(7.93,whoosh(.16,600,5000,.8),.45); put(12.98,boom(.7,80,34),.8); put(12.98,whoosh(.14,500,4000,.8),.4); put(15.27,boom(.6,70,32),.6); put(15.27,whoosh(.14,500,4000,.8),.3); put(15.58,shing(.6),.36); put(16.06,boom(2.4,110,24),1.0); put(16.06,norm(band(rng.standard_normal(int(R*1.8)),80,3500)*np.exp(-tt(1.8)*2.6)),.55)
# time stops while he hangs in front of the moon, and again before the monster falls
g=np.ones(n); 
for a,b,v in ((12.55,14.9,.30),(16.5,17.55,.6)): g[int(a*R):int(b*R)]=v
g=np.convolve(g,np.ones(2400)/2400,'same'); out*=g; out=np.tanh(out*1.15); out/=max(1,np.max(np.abs(out))/.9); out[-int(R*.6):]*=np.linspace(1,0,int(R*.6))
b=(out*32000).astype('<i2').tobytes(); open('sfx/battle.wav','wb').write(b'RIFF'+struct.pack('<I',36+len(b))+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,1,R,R*2,2,16)+b'data'+struct.pack('<I',len(b))+b)
