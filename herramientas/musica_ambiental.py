# Música ambiental original sintetizada (pad suave) para fondo.
import numpy as np, soundfile as sf, sys
sr=48000; dur=float(sys.argv[1]); out=sys.argv[2]
t=np.arange(int(sr*dur))/sr
def note(m): return 440*2**((m-69)/12)
# progresión I–vi–IV–V en Re mayor, 8 s por acorde
prog=[[62,66,69,74],[59,62,66,71],[55,59,62,67],[57,61,64,69]]
y=np.zeros_like(t); L=8.0
for i in range(int(dur//L)+1):
    ch=prog[i%4]; s=i*L; idx=(t>=s-1)&(t<s+L+2)
    tt=t[idx]-s
    env=np.clip(tt/2.0,0,1)*np.clip((L+2-tt)/2.5,0,1)
    for k,m in enumerate(ch):
        f=note(m-12 if k==0 else m)
        v=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt+0.5)+0.12*np.sin(2*np.pi*3*f*tt))
        v*=1+0.15*np.sin(2*np.pi*0.2*tt+k)
        y[idx]+=env*v*(0.5 if k==0 else 0.28)
    # arpegio suave
    for j in range(8):
        ts=s+j*1.0; m=ch[(j*2)%4]+12; idx2=(t>=ts)&(t<ts+1.6); tt2=t[idx2]-ts
        y[idx2]+=0.12*np.exp(-tt2*3)*np.sin(2*np.pi*note(m)*tt2)
# reverb simple por retardos
for d,g in [(0.113,0.35),(0.229,0.25),(0.371,0.18),(0.53,0.12)]:
    n=int(d*sr); y[n:]+=g*y[:-n]
fade=np.clip(t/3,0,1)*np.clip((dur-t)/5,0,1); y*=fade
y=y/np.max(np.abs(y))*0.5
sf.write(out,np.stack([y,np.roll(y,int(0.012*sr))],1).astype(np.float32),sr)
