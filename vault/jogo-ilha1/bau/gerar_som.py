import numpy as np, subprocess, wave
from PIL import Image
SR=44100; rng=np.random.default_rng(3)
mix=np.zeros(int(SR*2.6))
def add(t,x,g=1.0):
    i=int(t*SR); n=min(len(x),len(mix)-i); mix[i:i+n]+=x[:n]*g
def tt(d): return np.arange(int(d*SR))/SR
def res(x,f,q):
    w=2*np.pi*f/SR; r=1-w/(2*q); a1,a2=-2*r*np.cos(w),r*r
    y=np.zeros_like(x); y1=y2=0.0
    for i,v in enumerate(x):
        y0=v-a1*y1-a2*y2; y[i]=y0; y2,y1=y1,y0
    return y/(np.abs(y).max()+1e-9)
def metal(d,fs,dec):
    t=tt(d); return sum(np.sin(2*np.pi*f*t+rng.random()*6)*np.exp(-t*dec*(1+k*0.35)) for k,f in enumerate(fs))/len(fs)
def noise(d,dec): t=tt(d); return rng.standard_normal(len(t))*np.exp(-t*dec)
# trinco
for t0,g in ((0.0,0.8),(0.09,0.55)):
    add(t0,metal(0.18,[1850,2740,4120,5300],34),g); add(t0,res(noise(0.05,120),3200,3),g*0.5)
# chacoalho
for t0 in (0.18,0.27,0.35,0.41):
    add(t0,res(noise(0.09,55),240,5),0.45); add(t0,metal(0.07,[900,1430],60),0.12)
# rangido (atrito que agarra e solta)
d=0.72; t=tt(d); k=t/d
taxa=55+110*np.sin(np.pi*k)+18*np.sin(2*np.pi*7*t)
fase=np.cumsum(taxa)/SR
imp=np.zeros_like(t); imp[1:]=(np.diff(np.floor(fase))>0).astype(float)
imp*=0.6+0.8*rng.random(len(t))
cr=res(imp,520,14)*0.7+res(imp,1180,18)*0.45+res(imp,2300,22)*0.2
add(0.46,cr*np.sin(np.pi*np.clip(k,0,1))**0.6,0.5)
# batida da tampa
t=tt(0.35); add(1.15,np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*14),0.8); add(1.15,res(noise(0.2,30),380,4),0.35)
# moedas
for _ in range(26):
    t0=1.18+rng.random()**1.7*0.8; f=rng.uniform(3200,5200)
    add(t0,metal(0.22,[f,f*1.51,f*2.13],26),rng.uniform(0.06,0.16))
# brilho (arpejo)
for i,f in enumerate([783.99,987.77,1174.66,1567.98,1975.53]):
    t=tt(1.2); x=(np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)+0.15*np.sin(2*np.pi*3.01*f*t))*np.exp(-t*3.4)*np.minimum(t/0.01,1)
    add(1.2+i*0.085,x,0.2)
# eco curto
for dl,g in ((0.071,0.22),(0.137,0.14),(0.223,0.08)):
    n=int(dl*SR); mix[n:]+=mix[:-n].copy()*g
mix*=np.minimum(1,(len(mix)-np.arange(len(mix)))/(0.3*SR))
mix=mix/np.abs(mix).max()*0.89
with wave.open('bau_abrir.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','bau_abrir.wav','-c:a','libvorbis','-q:a','6','bau_abrir.ogg'],check=True)
# faisca para as particulas
N=256; y,x=(np.mgrid[0:N,0:N]-N/2+0.5)/(N/2)
r=np.hypot(x,y)
a=np.exp(-(r/0.16)**2)+0.9*np.exp(-np.abs(x)/0.025)*np.clip(1-np.abs(y),0,1)**2.5+0.9*np.exp(-np.abs(y)/0.025)*np.clip(1-np.abs(x),0,1)**2.5+0.25*np.exp(-(r/0.45)**2)
a=np.clip(a,0,1)*np.clip((1-r)*6,0,1)
img=np.full((N,N,4),255,np.uint8); img[...,3]=(a*255).astype(np.uint8)
Image.fromarray(img,'RGBA').save('faisca.png')
print(len(mix)/SR,'s')
