import numpy as np
from flint import arb,ctx
ctx.prec=106
zero=0.
from pathlib import Path
import sys,json,hashlib
def exact(x):return float(x)
def bycontrol(cfg,raw):
    a=raw["x"][1:]
    p=len(cfg["knots"])-2
    M=cfg["modes"]+1
    m=cfg.get("waist",8)
    assert m%2==0
    k=cfg["seam_order"]+1
    shared=[exact(x) for x in a[:k]]
    u=exact(a[k]);K=np.exp(2*u)
    key=k+1
    nr=M+(M+1)//2
    w=np.zeros(m)
    w[1::2]=a[key:key+m//2];key+=m//2
    H=a[key];key+=1
    B=a[key:key+nr*p].reshape(p,nr);key+=nr*p
    X=B[:,:M];Y=X*(-1.)**np.arange(M)
    Z=np.zeros((p,M));Z[:,::2]=B[:,M:]
    def form(w,H,b,D):
        return [exact(z) for z in w]+[exact(H),u+exact(b),zero]+[exact(z) for z in D.transpose(1,0,2).ravel()]
    center=form(w,H,0.,np.stack([X,Y,Z],axis=1))
    def read(at):
        if at!=9:
            angle=a[key:key+m];pos=key+m
        else:
            angle=np.r_[raw["rows"][at,0],a[key:key+m-1]];pos=key+m-1
        H,b=a[pos:pos+2];pos+=2
        return form(angle,H,b,a[pos:pos+p*3*M].reshape(p,3,M)),pos+p*3*M
    assert cfg["ids"][:3]==[18,0,9]
    forms=[]
    for k in cfg["ids"][1:]:
        f,key=read(k)
        forms.append(f)
    assert key==len(a)
    return forms+[center],shared,K,m



if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True)
    result=[]
    for source in cfg["sources"]:
        f=Path(source["input"])
        assert hashlib.sha256(f.read_bytes()).hexdigest()==source['sha']
        M=np.load(f,allow_pickle=False)
        cfg["ids"]=source["ids"]
        P,k,_,n=bycontrol(cfg,M)
        assert all(np.isfinite(z) for v in P for z in v[:n])
        radii=[max(abs(w) for w in v[:n]) for v in P]
        central=radii[-1]
        # Every binary64 input is a dyadic rational. Include reflections.
        def coeff(a):
            p,q=float(a).as_integer_ratio()
            return arb(p)/q
        def flip(a):
            return tuple(((-1.)**(j+1))*float(t) for j,t in enumerate(a))
        keys=[tuple(v[:n]) for v in P]
        assert flip(keys[-1])==keys[-1]
        full=keys+[flip(v) for v in keys[:-1]]
        N=2048
        polys=[[coeff(z) for z in v[:n]] for v in P]
        floors=[1.]*len(P)
        for k in range(N):
            t=arb(2*k+1,1)*arb.pi()/(4*N)
            g=[(2*(j+1)*t).cos() for j in range(n)]
            for i,W in enumerate(polys):
                h=1+sum(a*b for a,b in zip(W,g))
                assert h>0
                floors[i]=min(floors[i],float(h.lower()))
        assert len(set(full))==len(full) and min(radii)>0.

        record=dict(labels=cfg['ids'][1:]+[18],first=[v[0] for v in P],
            distinct=len(set(tuple(v[:n]) for v in P)),min_norm=min(radii),
            family=len(full),actual_distinct=len(set(full)),turn_floor=min(floors),central=central,central_mode=int(np.argmax(np.abs(P[-1][:n])))+1)
        result.append(record)
        print("TURN",json.dumps(record))
    out=dst/"waist.json"
    out.write_text(json.dumps(result,sort_keys=True))
    print("TURNS",json.dumps(dict(sha=hashlib.sha256(out.read_bytes()).hexdigest())))
