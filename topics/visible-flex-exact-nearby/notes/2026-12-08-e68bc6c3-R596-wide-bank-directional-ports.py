"""Fourier transfer to missing material rows, using the frozen cubic continuum tapes."""
import hashlib,json,math,mmap,struct,sys
from pathlib import Path
import numpy as np

root=Path(sys.argv[1])
M=np.array([157.,12.3,36.3,130.,1.64,2860.,454.])
strip=.07158
pad=1+2e-9
groups={}
seen=[]
paths=list(root.rglob("rows.bin"))
if len(paths)!=24: raise ValueError("expected 24 signed cubic tapes")
for path in paths:
    sha=[s.split()[0] for s in path.with_name("hashes.txt").read_text().splitlines() if s.endswith("rows.bin")]
    if len(sha)!=1 or hashlib.sha256(path.read_bytes()).hexdigest()!=sha[0]: raise ValueError("signed tape")
    with path.open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm:
        if mm[:10]!=b"MTERM001\x08\x04": raise ValueError("channel basis")
        pos=10
        while pos<len(mm):
            l,r,*err=struct.unpack_from("<10d",mm,pos);pos+=80;seen.append((l,r))
            # Group only to reuse real upper bounds; no clock interpolation.
            key=int(80*l);g=groups.setdefault(key,[np.zeros((7,709)),np.zeros(7),False])
            g[1]=np.maximum(err[:7],g[1])
            g[2]=g[2] or (r>=6.21577 and l<=6.22996)
            for channel in range(8):
                ck=np.zeros(709)
                for power in range(4):
                    n=struct.unpack_from("<H",mm,pos)[0];pos+=2
                    if n>709: raise ValueError("Fourier order")
                    if channel<7: ck[:n]+=np.abs(np.frombuffer(mm,"<f8",count=n,offset=pos))
                    pos+=8*n
                if channel<7: g[0][channel]=np.maximum(g[0][channel],ck*pad+1e-222)
        if pos!=len(mm): raise ValueError("partial row")
seen.sort()
assert all(l<r for l,r in seen) and all(a[1]==b[0] for a,b in zip(seen,seen[1:]))
assert seen[0][0]==0 and 11.0<seen[-1][1]<12
cases=[(0,46,j) for j in [47,64,80,105,129,160,200,257,300,333]]+[(0,24,47),(25,39,47),(40,46,47)]
def gain(g,start,stop,J,idx):
    low=np.arange(start,stop+1)[None,:];high=np.arange(J,355)[:,None]
    us,er=g[:2]; idx=np.asarray(idx)
    K=(us[idx][:,high-low]*np.where(low==0,math.sqrt(2),1.)+us[idx][:,high+low]*(low!=0))*pad
    # Schur and four positive-vector tests, each for the complete finite absolute matrix.
    u=np.sqrt(K.sum(axis=2).max(axis=1)*K.sum(axis=1).max(axis=1))*pad
    x=np.ones((len(idx),K.shape[2],1))
    for _ in range(4):
        y=K.transpose(0,2,1)@(K@x)
        u=np.minimum(u,np.sqrt((y/x).max(axis=(1,2)))*pad)
        x=y/np.maximum(y.max(axis=1,keepdims=True),1e-150)+.000001
    # The two test ranges are orthogonal in L2. For a real input the norms of
    # both shifted input traces give 2*cosh(2*stop*s), including the zero input mode.
    tail=M[idx]*math.exp(-(355-stop)*strip)*math.sqrt(1+math.exp(-4*stop*strip))*pad
    return np.hypot(u+er[idx]*pad+1e-220,tail)*pad
def field(g,start,stop,J):
    D,S,G,V=gain(g,start,stop,J,[0,1,2,3])
    return math.hypot((D+G+math.hypot(D-G,2*S))/2,V/math.hypot(1,3*J))*pad
ell=7/2048;dn=math.sqrt(4/3*ell**3)*pad;hn=math.sqrt(23/15*ell**5)*pad
held=math.sqrt((2.32*dn)**2+(.789*hn)**2+(2.32*hn)**2)*pad
head=np.zeros(len(cases));shell={}
for i,(lo,hi,J) in enumerate(cases):
    head[i]=max(field(g,lo,hi,J) for g in groups.values())
    if lo==0 and hi==46:
        o=math.hypot(1,3*J)
        def pulse(g):
            f=field(g,0,3,J);v=gain(g,0,0,J,[4,5,6])
            # Raw V=2kJ+3w²FJ/W and complete metric g*w²FJ(1-6v/W).
            # Real |w²FJ|<.03, W>.630, |v|<2.213 give these two value costs.
            extra=hn*.03*(1+6*2.213/.630+3*2.32/.630)/o
            return (f*held+dn*v[0]+(hn*v[1]+dn*v[2])/o+extra)*pad
        shell[J]=max(pulse(g) for g in groups.values() if g[2])
print("R596_709_PORTS",json.dumps({"cells":len(seen),"groups":len(groups),"field":dict(zip(map(str,cases),head.tolist())),"shellUnit":shell}),flush=True)
