import numpy as np, wave, subprocess, json
SR=44100; rng=np.random.default_rng(8)
VOG={'a':(680,1150,2500),'o':(470,870,2450),'u':(340,800,2300),'e':(480,1700,2480),'i':(310,2050,2800),'3':(540,1400,2450)}
CON={ # (F1,F2,F3, volume, duracao)
 'm':(270,1000,2200,0.30,0.075),'n':(270,1500,2500,0.30,0.065),'b':(240,900,2200,0.16,0.045),'d':(260,1700,2600,0.18,0.045),
 'g':(260,1900,2300,0.18,0.05),'l':(360,1250,2700,0.55,0.06),'w':(320,720,2300,0.60,0.06),'r':(420,1300,1750,0.50,0.05),'v':(300,1100,2400,0.35,0.055),'':None}
def suave(x,ms):
    n=max(1,int(ms*SR/1000)); k=np.hanning(n+2)[1:-1]; k/=k.sum()
    return np.convolve(np.pad(x,(n,n),mode='edge'),k,'same')[n:-n]
def voz(sils,f0=112,fim='cai',sopro=0.012,tom=None):
    F=[[],[],[]]; A=[]; P=[]
    def seg(d,f,a,p0,p1):
        n=int(d*SR)
        for i in range(3): F[i]+= [f[i]]*n
        A.extend([a]*n); P.extend(np.linspace(p0,p1,n))
    prim=VOG[sils[0][1]]
    seg(0.05,prim,0.0,f0,f0)
    for i,(c,v,d) in enumerate(sils):
        k=i/max(1,len(sils)-1); base=f0*(1.07-0.17*k)*(1+rng.uniform(-0.05,0.08))
        if c:
            q=CON[c]; seg(q[4],q[:3],q[3],base*0.97,base)
        ult=i==len(sils)-1
        if ult:
            fimf=base*0.78 if fim=='cai' else base*1.2
            seg(d*0.5,VOG[v],0.9,base,base); seg(d*0.9,VOG[v],0.62,base,fimf)
        else:
            seg(d*0.55,VOG[v],1.0,base,base*1.05); seg(d*0.45,VOG[v],0.82,base*1.05,base*0.97)
    seg(0.09,VOG[sils[-1][1]],0.0,P[-1],P[-1])
    F=[suave(np.array(x,float),38) for x in F]
    A=suave(np.array(A),28); P=suave(np.array(P),45); n=len(A); t=np.arange(n)/SR
    lento=suave(rng.standard_normal(n),30)*14                    # tremor irregular, leve
    f=P*1.42*(1+0.032*np.sin(2*np.pi*5.6*t)+0.014*lento)
    ph=(np.cumsum(f)/SR)%1
    # pulso da glote (Rosenberg): abre devagar, fecha mais rapido
    g=np.where(ph<0.42,0.5-0.5*np.cos(np.pi*ph/0.42),np.where(ph<0.62,np.cos(np.pi*(ph-0.42)/0.40),0.0))
    fonte=np.diff(g,prepend=g[0])*SR/f/6
    ar=suave(rng.standard_normal(n),0.25)
    fonte=(fonte+ar*(sopro+0.012)*8*(0.3+g))*A*(1+0.07*np.sin(2*np.pi*5.6*t+1.3))
    def reson(x,fr,bw):
        r=np.exp(-np.pi*bw/SR); C=-r*r; B=2*r*np.cos(2*np.pi*fr/SR); G=1-B-C
        y=[0.0]*len(x); y1=y2=0.0
        for i,(v,b,gg) in enumerate(zip(x.tolist(),B.tolist(),G.tolist())):
            o=gg*v+b*y1+C*y2; y[i]=o; y2=y1; y1=o
        return np.array(y)
    um=np.ones(n)
    y=fonte
    for fr,bw in ((F[0]*1.09,100),(F[1]*1.09,120),(F[2]*1.07,180),(um*3500,320)): y=reson(y,fr,bw)
    # abafado de barba: passa-baixa suave
    a=np.exp(-2*np.pi*4600/SR); z=0.0; out=np.empty(n)
    for i,v in enumerate(y.tolist()): z=(1-a)*v+a*z; out[i]=z
    out-=suave(out,12)           # tira grave de estouro
    r=np.sqrt(np.mean(out[np.abs(out)>np.abs(out).max()*0.05]**2))
    out*=0.16/r
    fa=int(0.03*SR); rampa=0.5-0.5*np.cos(np.linspace(0,np.pi,fa)); out[:fa]*=rampa; out[-fa:]*=rampa[::-1]
    return np.tanh(out*1.1)/1.1
S=lambda *l: [tuple(x) for x in l]
frases={
 'frase1':voz(S(('','o',.14),('b','a',.11),('d','e',.10),('m','o',.13),('n','a',.10),('l','u',.17)),112),
 'frase2':voz(S(('','e',.12),('v','a',.10),('g','o',.11),('m','3',.09),('d','a',.12),('r','e',.10),('n','o',.18)),108),
 'frase3':voz(S(('w','o',.15),('l','a',.11),('m','u',.12),('b','e',.10),('d','o',.19)),102),
 'frase4':voz(S(('n','e',.11),('g','a',.12),('l','o',.10),('v','e',.11),('m','a',.17)),116,'sobe'),
 'frase5':voz(S(('','3',.16),('d','o',.10),('m','a',.10),('r','i',.09),('b','a',.12),('n','3',.10),('l','o',.20)),106),
}
# pigarro e tosse leve: voz com mais ar, ataque suave
tos=np.concatenate([voz(S(('','3',.10)),138,sopro=0.07)*0.85,np.zeros(int(.05*SR)),voz(S(('','3',.12)),122,sopro=0.07),np.zeros(int(.12*SR)),voz(S(('m','m',.01)) if False else S(('m','3',.14),('m','u',.20)),104,sopro=0.02)*0.8])
frases['tosse']=tos
frases['fim1']=voz(S(('m','u',.12),('m','u',.30)),104)*0.8
frases['fim2']=voz(S(('','e',.16),('','e',.14),('n','a',.28)),104)*0.9
def salva(nome,x):
    with wave.open(nome+'.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'.wav','-c:a','libvorbis','-q:a','5',nome+'.ogg'],check=True)
sil=lambda d: np.zeros(int(d*SR))
trechos={}; todo=[sil(0.1)]; t=0.1
for n,x in frases.items():
    trechos[n]=(round(t,3),round(t+len(x)/SR,3)); todo+=[x,sil(0.3)]; t+=len(x)/SR+0.3
salva('velho_fala_v3',np.concatenate(todo)); json.dump(trechos,open('trechos3.json','w'))
demo=[]
for n in ['frase1','frase2','fim1',None,'frase4','tosse','frase3','frase5','fim2']:
    demo+=[sil(0.9)] if n is None else [frases[n],sil(0.1)]
d=np.concatenate(demo); salva('velho_fala_amostra_v3',d)
for n,x in frases.items(): print(n,trechos[n],'pico',round(float(np.abs(x).max()),2),'maior salto',round(float(np.abs(np.diff(x)).max()),3))
