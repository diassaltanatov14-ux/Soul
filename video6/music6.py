import numpy as np, wave
sr=44100; dur=17.0; n=int(sr*dur); t=np.arange(n)/sr
out=np.zeros(n)
bpm=100; beat=60/bpm
# chord progression (Am - F - C - G), each 2 bars
chords=[[220,261.63,329.63],[174.61,220,261.63],[261.63,329.63,392],[196,246.94,293.66]]
bar=beat*4
for k in range(int(dur/(bar*2))+1):
    ch=chords[k%4]; s=int(k*bar*2*sr); e=min(n,int((k+1)*bar*2*sr))
    if s>=n: break
    tt=np.arange(e-s)/sr; env=np.minimum(1,tt/0.6)*np.minimum(1,(bar*2-tt)/0.6)
    for f in ch:
        out[s:e]+=0.05*env*(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*f*2.003*tt))
    # bass
    out[s:e]+=0.08*env*np.sin(2*np.pi*ch[0]/2*tt)
# arpeggio plucks on 8ths
step=beat/2
for i in range(int(dur/step)):
    k=int(i*step/(bar*2))%4; f=chords[k][i%3]*2
    s=int(i*step*sr); L=int(0.35*sr); e=min(n,s+L); tt=np.arange(e-s)/sr
    out[s:e]+=0.035*np.exp(-tt*9)*np.sin(2*np.pi*f*tt)
# soft kick + hat from bar 2 (after hook)
for i in range(int(dur/beat)):
    tb=i*beat
    if tb<2.6 or tb>15.5: continue
    s=int(tb*sr); L=int(0.25*sr); e=min(n,s+L); tt=np.arange(e-s)/sr
    out[s:e]+=0.22*np.exp(-tt*14)*np.sin(2*np.pi*(50+90*np.exp(-tt*30))*tt)
    hs=int((tb+beat/2)*sr); he=min(n,hs+int(0.05*sr))
    if hs<n: out[hs:he]+=0.02*np.random.randn(he-hs)*np.exp(-np.arange(he-hs)/sr*80)
fade=np.ones(n); fl=int(2.5*sr); fade[-fl:]=np.linspace(1,0,fl); fade[:int(.5*sr)]=np.linspace(0,1,int(.5*sr))
out*=fade; out/=np.abs(out).max()*1.1
w=wave.open('music6.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('music ok')
