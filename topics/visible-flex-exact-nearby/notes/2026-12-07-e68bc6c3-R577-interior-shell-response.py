"""Unit response to the R540 interior d1 profile at the R497 25-mode reference."""
import hashlib
import importlib.util
import json
import math
import sys
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np

notes=Path(__file__).resolve().parent
area=Path(sys.argv[1]).resolve()
stage=sys.argv[2]
pre="2026-12-07-e68bc6c3-R570-"
radial=notes/"2026-12-06-e68bc6c3-R487-low-schur-ritz-residuals.py"
spec=importlib.util.spec_from_file_location("ritz",radial)
core=importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
b=core.b
north=6.230920331077978
height=1/64
length=7/32
width=1/32
start=1/16
lower=north-height*(start+4*length+width)-2e-14
upper=north-height*start+2e-14
held=np.zeros(25)
held[:4]=[2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523]

def one(s,a,c):
    if s.count(a)!=1: raise ValueError("unexpected source anchor "+a)
    return s.replace(a,c)

class Bump:
    def __init__(self):
        n=self.n=65536
        with localcontext() as ctx:
            ctx.prec=55
            half=[0.]
            for i in range(1,n//2+1):
                x=Decimal(i)/n
                half.append(float((4-1/(x*(1-x))).exp()) if i>100 else 0.)
        self.values=np.asarray(half+half[-2::-1],dtype=np.longdouble)
        self.x=np.arange(n+1,dtype=np.longdouble)/n
        increments=self.partial(np.arange(n),np.full(n,np.longdouble(1)/n))
        self.prefix=np.vstack((np.zeros(3),np.cumsum(increments,axis=0,dtype=np.longdouble)))
        self.mass=self.prefix[-1,0]
        if not .2<self.mass<1 or np.finfo(np.longdouble).nmant<63:raise ValueError("kernel mass or precision")

    def partial(self,i,a):
        x=self.x[i];v=self.values[i]
        d=(self.values[i+1]-v)*self.n
        terms=[a**(k+1)*(v/(k+1)+d*a/(k+2)) for k in range(3)]
        return np.column_stack((terms[0],x*terms[0]+terms[1],x*x*terms[0]+2*x*terms[1]+terms[2]))

    def models(self,L,R):
        mid=(L.astype(np.longdouble)+R.astype(np.longdouble))/2
        u=(np.longdouble(north)-mid)/height
        d=np.zeros((len(u),3),dtype=np.longdouble)
        transitions=np.zeros(len(u),dtype=bool)
        for corner,jump in zip([start,start+length,start+3*length,start+4*length],[1,-2,2,-1]):
            a=u-corner
            q=np.clip(a/width,0,1)
            i=np.minimum((q*self.n).astype(int),self.n-1)
            m=(self.prefix[i]+self.partial(i,q-self.x[i]))/self.mass
            d[:,0]+=jump*height**2*(m[:,0]*a*a-2*width*a*m[:,1]+width**2*m[:,2])/2
            d[:,1]-=jump*height*(a*m[:,0]-width*m[:,1]);d[:,2]+=jump*m[:,0]
            transitions|=(L<north-height*corner+3e-15)&(R>north-height*(corner+width)-3e-15)
        g,gp,gpp=np.asarray(d,dtype=float).T
        h=np.nextafter((R-L)/2,np.inf)
        # The positive linear density spline differs in L1 from the normalized
        # kernel by <1.23e-7. Its first moment is exactly 1/2 by reflection.
        # The true third derivative vanishes away from the four transitions.
        third=np.where(transitions,21000.,0.)
        G=b.Ball([g,gp*h,gpp*h*h/2],7e-12+5e-10*h+1e-6*h*h+third*h**3/6)
        P=b.Ball([gp,gpp*h],5e-10+1e-6*h+third*h*h/2)
        return b.extend(G),b.extend(P)

def prepare():
    head=json.loads((area/"directional-head.json").read_text())
    assert head["grid"][head["anchor"]]<lower
    cm=np.asarray(json.loads((area/"ritz-clock.json").read_text()))
    old=np.asarray(json.loads((area/"specific-load-head.json").read_text()))
    coeff=np.memmap(area/"ritz-coefficients.bin",dtype="<f8",mode="r",shape=(len(cm),8,49,5))
    edges=np.unique(np.r_[cm[:,0],cm[-1,1],np.linspace(lower,upper,1+math.ceil((upper-lower)*2**19))])
    L,R=edges[:-1],edges[1:]
    ids=np.searchsorted(cm[:,0],L,side="right")-1
    if np.any(L<cm[ids,0]) or np.any(R>cm[ids,1]):raise ValueError("crossed reference interval")
    order=np.argsort(old[:,0]); oi=order[np.searchsorted(old[order,0],L,side="right")-1]
    if np.any(L<old[oi,0]) or np.any(R>old[oi,1]):raise ValueError("old physical clock")
    out=[np.memmap(area/f"{name}.bin",mode="w+",dtype="<f8",shape=(len(L),25,10)) for name in ("specific-load","specific-flux")]
    for a in out:a[:]=0
    active=np.flatnonzero((L<upper)&(R>lower)); shape=Bump()
    for j in range(0,len(active),48):
        ix=active[j:j+48];data=cm[ids[ix]];dt=b.extend(b.coordinates(L[ix],R[ix],data[:,0],data[:,1],False))
        v=coeff[data[:,2].astype(int)]
        c=b.compose([b.plain(v[:,:,:,k]) for k in range(4)],dt,v[:,:,:,4])
        D,S,G,V=[core.moment_matrix(core.cball(c,k),24,k) for k in range(4)]
        rows=[core.nested(core.cball(c,k).pick((slice(None),slice(25)))) for k in range(4,7)]
        a=b.plain(np.broadcast_to(held[None,:,None],(len(ix),25,1)))
        p1=b.plus(rows[0],b.mm(D,a),-1);p0=b.scale(b.mm(S,a),-1)
        q1=b.plus(rows[2],b.mm(b.transpose(S),a),-1)
        q0=b.plus(rows[1],b.mm(b.plus(G,V),a),-1)
        gamma,prime=shape.models(L[ix],R[ix])
        P=b.plus(b.times(prime,p1),b.times(gamma,p0))
        Q=b.plus(b.times(prime,q1),b.times(gamma,q0))
        for dst,field in zip(out,[Q,P]):
            for k,z in enumerate(field.c):dst[ix,:,k]=z[:,:,0]
            dst[ix,:,9]=field.e[:,:,0]
    for a in out:a.flush()
    (area/"specific-load-head.json").write_text(json.dumps(np.column_stack((L,R,old[oi,2],old[oi,3])).tolist(),separators=(",",":")))
    print("TRUE_D1_COLUMNS",len(L),len(active),flush=True)

def apply(kind):
    path=notes/(pre+"packed-material-response.py")
    s=path.read_text()
    start=s.index("polar = ");end=s.index("\ndef replace",start)
    s=s[:start]+"polar=[[[0,0] for _ in range(25)] for _ in range(2)]\n"+s[end:]
    s=s.replace("150339791332564632726461","0").replace("29756493648893159442542","0").replace("2.24e-20","1e-22")
    original_read=Path.read_text
    def patched_read(file,*args,**kwargs):
        source=original_read(file,*args,**kwargs)
        if file.name==pre+"selected-three-responses.py" and kind=="select":
            source=one(source,"    order=np.argsort(lo","    flux=np.memmap(directory/'specific-flux.bin',mode='r',dtype='<f8',shape=force.shape)\n    order=np.argsort(lo")
            match="        coord=(tau-grid[parent])/h[parent]"
            source=one(source,match,"""        v=np.asarray(flux[child,:,8]).copy()
        for k in range(7,-1,-1):v=v*t[:,None]+flux[child,:,k]
        v*=((r-l)*wt/(2*h[parent]))[:,None]
        np.add.at(load,parent,-v);np.add.at(load,parent+1,v)
"""+match)
        if file.name==pre+"selected-split-residual.py" and kind=="price":
            anchor="    replace_once('    constant=np.zeros"
            target="q=b.plus(q,vol,-1);value_err[ix]=q.e[:,:,0]"
            new="""extraFlux=allFlux[fi,:e,:]
        fp=b.compose([b.plain(extraFlux[:,:,k,None]) for k in range(9)],b.extend(tf),extraFlux[:,:,9,None])
        p=b.plus(p,fp,-1)
        """+target
            source=one(source,anchor,
                '    replace_once('+repr("    for st in range(0,N,128):")+','+repr("    allFlux=np.memmap(dest/'specific-flux.bin',mode='r',dtype='<f8',shape=force.shape)\n    for st in range(0,N,128):")+')\n'+
                '    replace_once('+repr(target)+','+repr(new)+')\n'+anchor)
        return source
    Path.read_text=patched_read
    sys.argv=[str(path),str(area),kind]
    exec(compile(s,str(path),"exec"),{"__name__":"__main__","__file__":str(path)})

if stage=="prepare":prepare()
elif stage in ("select","price"):apply(stage)
else:raise ValueError(stage)
