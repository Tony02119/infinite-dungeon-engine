import sys, subprocess, numpy as np
SR = 16000
def load(p):
    raw = subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw, np.float32)
for p in sys.argv[1:]:
    x = load(p); w = int(0.02*SR); n = len(x)//w
    e = 20*np.log10(np.sqrt((x[:n*w].reshape(n,w)**2).mean(1))+1e-9)
    thr = max(e.max()-38, -55); on = e > thr
    segs=[]; i=0
    while i<n:
        if on[i]:
            j=i
            while j<n and (on[j] or (j+1<n and on[j+1]) ): j+=1
            segs.append([i*0.02,j*0.02]); i=j
        else: i+=1
    # merge gaps < 0.18 s
    m=[]
    for s in segs:
        if m and s[0]-m[-1][1] < 0.18: m[-1][1]=s[1]
        else: m.append(s)
    m=[s for s in m if s[1]-s[0]>0.06]
    print(p, f'{len(x)/SR:.2f}s', ' '.join(f'{a:.2f}-{b:.2f}' for a,b in m))
