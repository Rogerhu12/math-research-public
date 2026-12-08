"""Directed H1 angular bands of the literal meridians and the two physical wave tests."""
import hashlib, importlib.util, json, sys
from fractions import Fraction
from pathlib import Path
import numpy as np

p=Path(__file__).with_name("2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py")
spec=importlib.util.spec_from_file_location("ritzpoly",p)
b=importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
def trials(root):
    def one(name):
        (p,)=root.rglob(name)
        return p
    head=json.loads(one("directional-head.json").read_text())
    grid=np.array(head["grid"])
    anchor=head["anchor"]
    assert len(grid)==19602 and np.all(np.diff(grid)>0)
    for role,sha in [("negative-newton","08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10"),("unit-shell","ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0")]:
        data=one(role+".bin").read_bytes()
        assert hashlib.sha256(data).hexdigest()==sha
        f=-np.frombuffer(data,dtype="<f8")
        y=f[:-2].reshape(len(grid),47,1)
        ds,dds=b.slopes(y,grid,anchor)
        for d in (ds,dds):
            d[anchor-1,1]=d[anchor,0]=(d[anchor-1,1]+d[anchor,0])/2
        yield role,grid,y,ds,dds,abs(f[-2]),abs(f[-1])

def observe(root):
    j=np.arange(47)
    w=np.where(j==0,1.,.5)
    for role,grid,y,ds,dds,eta,kw in trials(root):
        e=np.zeros(47)
        for start in range(0,len(grid)-1,64):
            i=np.arange(start,min(start+64,len(grid)-1))
            l,r=grid[i],grid[i+1]
            x=b.coordinates(l,r,l,r,True)
            a,p,_,_=b.hfield(y,ds,dds,grid,i,x)
            a,p=[z.norm()[:,:,0] for z in (a,p)]
            e+=np.sum((r-l)[:,None]*(p*p+(1+9*j*j)*a*a)*w,axis=0)
        H=[float(np.sqrt(e[l:r].sum())*(1+1e-9)+1e-190) for l,r in ((0,25),(25,40),(40,47))]
        print("R596_SIGNED_H_BANDS",role,H,eta,kw,flush=True)
    parts=sorted((json.loads(p.read_text())["first"],p.parent) for p in root.rglob("zero.json"))
    assert len(parts)==8
    E=[[Fraction() for _ in range(355)] for _ in range(2)]
    end=0
    for start,d in parts:
        info=json.loads((d/"zero.json").read_text());p=d/"zero.npy"
        assert end==start and hashlib.sha256(p.read_bytes()).hexdigest()==info["modeSha"]
        end=info["end"];a=np.load(p)
        for n in range(2):
            for i in range(355): E[n][i]+=Fraction(float(a[n,0,i]))+Fraction(float(a[n,1,i]))
    assert end==4119
    cuts=[0,47,64,80,105,129,160,200,257,300,333,355]
    for n,e in zip((1,3),E):
        print("R596_PROBE_BANDS",n,[np.nextafter(float(sum(e[l:r])),np.inf).item() for l,r in zip(cuts,cuts[1:])],flush=True)

if __name__=="__main__": observe(Path(sys.argv[1]))
