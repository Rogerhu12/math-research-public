"""Build a C2 angularly damped extension of the actual long shoulder's terminal data."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

import r940_develop_the_long_chiral_terminal_curve_and_its_free_waist_variations_before_filling_the_complete_polar_cap as seam

PI=np.pi
L=seam.L


def to_y(F,t):
    si=np.sin(t)[:,None,None]
    y=np.cos(t)[:,None,None]
    Fy=-F[1]/si
    return np.stack((F[0],Fy,F[2],(F[3]+y*Fy)/(si*si),-F[4]/si,F[5]))


def to_t(F,t):
    si=np.sin(t)[:,None,None]
    y=np.cos(t)[:,None,None]
    return np.stack((F[0],-si*F[1],F[2],si*si*F[3]-y*F[1],-si*F[4],F[5]))


def multiply(B,c,d,e):
    c,d,e=[a[:,None,None] for a in (c,d,e)]
    out=B*c[None]
    out[1]+=d*B[0];out[3]+=2*d*B[1]+e*B[0];out[4]+=d*B[2]
    return out


class Source:
    def __init__(self,d,old,t,u,b,origin,K):
        self.b=b;self.t=t;self.u=u;self.y=np.cos(t);self.origin=origin
        self.jo=seam.ClosedSeed(d,old,b,.99);self.K=K
        tt=np.repeat(t,len(u));uu=np.tile(u,len(t));nj=(6,len(t),len(u),3)
        self.raw=to_y(self.jo.developed(tt,uu).reshape(nj)-origin,t)
        self.k=np.arange(K+1)
        self.phase=np.exp(1j*self.k*u[0])
        v=2*PI*np.arange(d.n)/d.n;at=np.full(len(v),np.arccos(b))
        delta=(self.jo.developed(at,v)-old.jets(at,v))[:,None]
        Dy=to_y(delta,np.array([np.arccos(b)]))[[0,1,3],0]
        self.co=np.fft.rfft(Dy,axis=1)[:,:K+1]/len(v)
        self.flat=self.to_grid(np.zeros(K+1))

    def transform(self,B,der):
        buf=np.zeros((len(self.t),len(self.u)//2+1,3),dtype=complex)
        buf[:,:self.K+1]=B*(self.phase*(1j*self.k)**der)[None,:,None]
        return np.fft.irfft(buf,n=len(self.u),axis=1)*len(self.u)

    def to_grid(self,g):
        x=np.maximum(self.y-self.b,0)[:,None,None]
        g=g[None,:,None]
        A,B,C=self.co
        b=B+g*A;c=C+2*g*B+g*g*A
        P=A+x*(b+.5*x*c)
        deriv=b+x*c;ex=np.exp(-g*x)
        v=ex*P;dv=ex*(deriv-g*P);ddv=ex*(c-2*g*deriv+g*g*P)
        return np.stack((self.transform(v,0),self.transform(dv,0),self.transform(v,1),
                         self.transform(ddv,0),self.transform(dv,1),self.transform(v,2)))

    def terms(self,g0,freq):
        rates=np.hypot(g0,freq*self.k)
        smooth=self.to_grid(rates)
        v=np.maximum(self.y-self.b,0);g=rates[-1];w=g*v
        E=np.exp(-w)
        r=E*(1+w+.5*w*w);ry=-.5*g*w*w*E;ryy=g*g*(.5*w*w-w)*E
        # This residual splice retains the full literal seam, including unrepresented modes.
        return smooth+multiply(self.raw-self.flat,r,ry,ryy)

    def build(self,C,end):
        w=end-self.b;x,dy,ddy=seam.j.installed.step((self.y-self.b)/w)
        target=multiply(C,1-x,-dy/w,-ddy/(w*w))
        target[:,self.y<=self.b]=self.raw[:,self.y<=self.b]
        return self.origin+to_t(target,self.t)


def grid(old,shape,shift):
    nr,nu=shape;t=(np.arange(nr)+shift[0])*PI/(2*nr);u=(np.arange(nu)+shift[1])*2*PI/nu
    F=old.jets(np.repeat(t,nu),np.tile(u,nr)).reshape(6,nr,nu,3)
    return t,u,F


def score(v):
    # Geometry recovery uses all values. Among feasible candidates the tensor wins.
    return (max(v["focal"]-1,0)+3*max(v["D"]-2.84,0)+5*max(.01-v["support"],0),v["gram"])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2])
    f=next(root.rglob("actual-long-negative-chiral-terminal-and-its-free-waist-response.npz"))
    g=next(root.rglob("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz"))
    if hashlib.sha256(g.read_bytes()).hexdigest()!=cfg["parent_member"]:raise ArithmeticError("world predecessor")
    meta=np.load(f);old=seam.previous.World(np.load(g),cfg)
    dev=seam.Developed.__new__(seam.Developed)
    dev.rows=meta["shared_deviation_jet"];dev.n=dev.rows.shape[1]
    dev.nr=len(dev.rows)-1;dev.dz=L/dev.nr;dev.du=2*PI/dev.n
    dev.waist=seam.Waist(meta["control_coefficients"])
    t,u,F0=grid(old,cfg["working_extension"],(.31,.719))
    base=[];search=[]
    def price(F,d,x):
        v=seam.prices(F.reshape(6,-1,3),F.shape[1:3],cfg["radius"])
        i=v.pop("focal_index");v["focal_y_u"]=[float(np.cos(d.t[i//len(d.u)])),float(d.u[i%len(d.u)])]
        v["parameters"]=x
        return v
    for b in cfg["edges"]:
        d=Source(dev,old,t,u,b,F0,cfg["modes"])
        for g0 in cfg["low_rates"]:
            for q in cfg["angular_rates"]:
                C=d.terms(g0,q)
                for end in cfg["ends"]:
                    if end<=b+.08:continue
                    x=[b,end,g0,q]
                    search.append(price(d.build(C,end),d,x))
    best=sorted(search,key=score)
    t,u,F0=grid(old,cfg["independent_extension"],(.779,.193))
    saved=[]
    for b in sorted({s["parameters"][0] for s in best[:12]}):
        d=Source(dev,old,t,u,b,F0,cfg["modes"])
        for s in best[:12]:
            a,e,g,q=s["parameters"]
            if a!=b:continue
            C=d.terms(g,q);F=d.build(C,e)
            saved.append(price(F,d,s["parameters"]))
    winner=min(saved,key=score)
    report={"terminal_sha":hashlib.sha256(f.read_bytes()).hexdigest(),"underlying_world":cfg["parent_member"],
       "total":len(search),"best_work":best[:12],"independent":saved,"chosen":winner}
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    share=dict(meta);share["outward_extension_parameters"]=np.array(winner["parameters"])
    share["outward_extension_modes"]=cfg["modes"]
    np.savez_compressed(out/"spectrally-extended-physical-chiral-cap-and-waist-terminal.npz",**share)
    (out/"whole-angular-extension-prices.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k not in ("independent","best_work")}),flush=True)

if __name__=="__main__":main()
