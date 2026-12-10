"""Endpoint boxes of four actual normal sections. Shift the initial radius to
2.430 using the direction test, then operate with one equal-weight dual."""
from flint import arb,ctx
import os,numpy as np,itertools,json,hashlib
from pathlib import Path
ctx.prec=128
def up(q):return int(q.upper().ceil().unique_fmpz())
def down(q):return int(q.lower().floor().unique_fmpz())
F=10**6
J=1000
e=np.array([[1,0,0],[0,1,0],[-1,0,0],[0,-1,0]],dtype=np.int64)
a=np.array([1,-1,1,-1])
words=np.array(list(itertools.product([0,1],repeat=8)))
signs=np.array([[-1,-1,-1,-1],[1,-1,-1,-1],[1,1,-1,-1],[1,-1,1,-1],[1,1,1,-1],[1,1,1,1]],dtype=np.int64)
def corners(s,angles):
    t=arb(s)/1000
    r0=2430000-1000*s
    r1=2430000-down(t.sin()*F)
    rad=F-down(t.cos()*F)
    R=r0+(r1-r0)*words[:,:4]
    pts=[]
    for th in angles:
        q=arb(th)/1000
        N=np.roll(e,-1,axis=0)*down(rad*q.sin())
        N[:,2]=a*down(rad*q.cos())
        p=R[:,:,None]*e[None,:,:]+(2*words[:,4:,None]-1)*N[None,:,:]
        pts.append(p-np.roll(p,-1,axis=1))
    return np.stack(pts),r1,rad
def grad(z,sig):
    return sig*np.roll(z,1,axis=-2)+np.roll(sig*z,-1,axis=-2)
def score(d,sig,k):
    # k is in units of .001, z in .001 and D in .000001.
    sig=np.array(sig)[:,None]
    D=d/F
    z=D/np.linalg.norm(D,axis=-1,keepdims=True)
    for loop in range(22):
        g=D+(k/J)*grad(z,sig)
        z=g/np.maximum(.01,np.linalg.norm(g,axis=-1,keepdims=True))
    z=np.rint(z*J).astype(np.int64)
    assert np.max(abs(z))<=J
    g=d+k*grad(z,sig)
    w=np.rint(np.linalg.norm(g,axis=-1)/2000).astype(np.int64)
    w=np.maximum(w,k+50)
    assert w.max()<=3000 and abs(g).max()<5000000
    delta=g-2*w[...,None]*z
    assert np.max(abs(delta))<=11000000
    # 4(M+k/1000) <= sum d.z + k sum sig z.zprev + w(1-z^2)
    #                   + 5 sum |g-2wz|^2 . Numerator on scale 10**12.
    value=(d*z).sum(axis=(-1,-2))+k*(sig*z*np.roll(z,1,axis=-2)).sum(axis=(-1,-2))
    value+=(w*(J**2-(z*z).sum(axis=-1))).sum(axis=-1)
    upper=1000*value+5*(delta*delta).sum(axis=(-1,-2))-4*k*10**9
    return upper
sel=int(os.environ["RAY_ANGLE"])
s,k=[(875,540),(950,540),(1000,540),(1040,540),(1040,580),(1040,630),(1100,540),(1150,540),(1200,540),(1250,540)][sel]
angles=list(range(0,1051,10))
D,r1,rad=corners(s,angles)
L=[]
for j,sig in enumerate(signs):
    table=score(D,sig,k)
    assert table.shape==(len(angles),256)
    m=table.max(axis=1)
    ix=table.argmax(axis=1)
    L.append([m.tolist(),ix.tolist()])
    for lo,hi in [(0,50),(50,75),(75,85),(85,105)]:
        row=m[lo:hi+1]
        pos=lo+int(row.argmax())
        print("BOX",s,k,j,angles[lo],angles[hi],round(int(m[pos])/4.e12,8),angles[pos],words[ix[pos]].tolist(),flush=True)
raw=json.dumps([s,k,r1,rad,L],separators=(',',':')).encode()
Path("boxes.json").write_bytes(raw)
print("DIGEST","boxes.json",len(raw),hashlib.sha256(raw).hexdigest())
