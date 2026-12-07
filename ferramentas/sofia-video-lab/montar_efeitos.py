# Monta o vídeo com trechos em voz lenta (0,8x), fade out e salto de tempo. Precisa de `src16.wav` (ffmpeg -i video -vn -ac 1 -ar 16000 src16.wav) e do vídeo base.
# Ajuste V e a lista `base` (início, fim) de cada trecho. Saída: seg2\sNN.mkv e seglist3.txt; depois: ffmpeg -f concat -safe 0 -i seglist3.txt -c:v libx264 -crf 22 -r 30 -fps_mode cfr -c:a aac -af aresample=async=1 saida.mp4
import subprocess, numpy as np, soundfile as sf
V='/home/claude/final/video-legendado-1080p.mp4'
R=0.8; FADE=0.3; FIN=0.12
y,sr=sf.read('src16.wav'); h=int(sr*0.02); n=len(y)//h
r=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1))
base=[(9.1,10.3),(34.75,35.4),(50.15,51.0),(56.5,57.2),(64.8,65.85),(72.3,73.05),(79.6,80.85),
      (87.7,89.3),(99.85,100.95),(114.2,115.6),(134.3,135.0),(148.9,150.15),(166.05,167.1),(175.8,176.85),(191.65,192.8)]
ev=[]
for a,b in base:
    S=0.2
    for c in (0.6,0.4,0.25):
        if r[int(b/0.02):int((b+c)/0.02)].mean()<0.03: S=c;break
    ev.append((a,b,S))
print(ev)
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V]))
segs=[];pos=0.0
for a,b,s in ev: segs.append(('n',pos,a));segs.append(('f',a,b));pos=b+s
segs.append(('n',pos,dur))
enc=['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','pcm_s16le','-ar','48000','-ac','2','-shortest']
lst=open('seglist3.txt','w')
for k,(kind,a,b) in enumerate(segs):
    out=f'seg2/s{k:02d}.mkv'
    if kind=='n':
        vf='setpts=PTS-STARTPTS'+(f',fade=t=in:st=0:d={FIN}' if k>0 else '')
        cmd=['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',V,'-vf',vf,'-af','asetpts=PTS-STARTPTS']
    else:
        d=(b-a)/R
        cmd=['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',V,
             '-vf',f'setpts=(PTS-STARTPTS)/{R},fade=t=out:st={d-FADE:.3f}:d={FADE}',
             '-af',f'asetpts=PTS-STARTPTS,asetrate=48000*{R},aresample=48000,afade=t=out:st={d-FADE:.3f}:d={FADE}']
    subprocess.run(cmd+enc+[out],check=True)
    lst.write(f"file '{out}'\n")
lst.close();print(len(segs),'ok')
