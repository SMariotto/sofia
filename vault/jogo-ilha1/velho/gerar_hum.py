import numpy as np, wave, subprocess, json
SR=44100; rng=np.random.default_rng(4)
def suave(x,ms):
    n=max(1,int(ms*SR/1000)); k=np.hanning(n+2)[1:-1]; k/=k.sum()
    return np.convolve(np.pad(x,(n,n),mode='edge'),k,'same')[n:-n]
def hum(dur,notas,forca=1.0):
    # notas: contorno de tom (Hz) ao longo do "hmm"
    n=int(dur*SR); t=np.arange(n)/SR
    f=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(notas)),notas)
    f=suave(f,40)*(1+0.017*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/0.25))*(1+0.004*suave(rng.standard_normal(n),40)*14)
    ph=2*np.pi*np.cumsum(f)/SR
    y=np.zeros(n)
    for k in range(1,16):
        fk=k*f
        # boca fechada: quase tudo no grave, um fio de nasal em 1100 e 2400
        g=1/(1+((fk-260)/170)**2)+0.10/(1+((fk-1100)/220)**2)+0.035/(1+((fk-2400)/260)**2)
        y+=g/k**0.55*np.sin(k*ph+0.7*k*k%6.28)
    a=min(0.07,dur*0.35); r=min(0.12,dur*0.45)
    env=np.clip(t/a,0,1)*np.clip((dur-t)/r,0,1); env=0.5-0.5*np.cos(np.pi*env)
    return y*env*forca*0.24
sil=lambda d: np.zeros(int(d*SR))
j=lambda *p: np.concatenate(p)
frases={
 'frase1': j(hum(0.36,[168,176,162]),sil(0.09),hum(0.17,[170,158],0.85),sil(0.07),hum(0.62,[166,182,150])),
 'frase2': j(hum(0.2,[158,164]),sil(0.06),hum(0.2,[172,168],0.9),sil(0.1),hum(0.72,[180,170,158,146])),
 'frase3': j(hum(0.8,[160,186,170,152])),
 'frase4': j(hum(0.24,[170,160]),sil(0.08),hum(0.5,[156,162,196])),
 'frase5': j(hum(0.45,[176,160,168]),sil(0.11),hum(0.18,[162,156],0.85),sil(0.05),hum(0.18,[172,164],0.9),sil(0.08),hum(0.44,[164,142])),
}
frases['tosse']=frases['frase2']
frases['fim1']=j(hum(0.16,[172,168],0.8),sil(0.07),hum(0.55,[164,150,132],0.9))
frases['fim2']=j(hum(0.7,[158,170,138],0.85))
def salva(nome,x):
    with wave.open(nome+'.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'.wav','-c:a','libvorbis','-q:a','6',nome+'.ogg'],check=True)
trechos={}; todo=[sil(0.1)]; t=0.1
for n,x in frases.items():
    trechos[n]=(round(t,3),round(t+len(x)/SR,3)); todo+=[x,sil(0.3)]; t+=len(x)/SR+0.3
salva('velho_hum',np.concatenate(todo))
d=j(frases['frase1'],sil(0.35),frases['frase3'],sil(0.35),frases['frase5'],sil(1.0),frases['frase4'],sil(1.0),frases['fim1'])
salva('velho_hum_amostra',d)
print(trechos); print('pico',np.abs(d).max(),'salto',np.abs(np.diff(d)).max())
