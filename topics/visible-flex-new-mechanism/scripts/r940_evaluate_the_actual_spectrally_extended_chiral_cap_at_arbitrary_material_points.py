"""Arbitrary material point two-jets of the exact same chosen angular extension."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import r940_extend_the_actual_chiral_terminal_two_jet_by_angular_decay_before_solving_the_complementary_cap as ext

seam=ext.seam
j=seam.j
PI=np.pi


def product(B,f,g,h):
    C=B*f[None,:,None]
    C[1]+=g[:,None]*B[0];C[3]+=2*g[:,None]*B[1]+h[:,None]*B[0];C[4]+=g[:,None]*B[2]
    return C


class Evaluator:
    """Use the chosen spectral NPZ, the original short-world NPZ, and its JSON config."""
    def __init__(self,meta,parent,cfg):
        self.old=seam.previous.World(parent,cfg)
        self.b,self.end,self.g0,self.rate=map(float,meta["outward_extension_parameters"])
        K=int(meta["outward_extension_modes"]);self.k=np.arange(K+1)
        d=seam.Developed.__new__(seam.Developed);d.rows=meta["shared_deviation_jet"]
        d.n=d.rows.shape[1];d.nr=len(d.rows)-1;d.dz=seam.L/d.nr;d.du=2*PI/d.n
        d.waist=seam.Waist(meta["control_coefficients"])
        self.dev=d;self.join=seam.ClosedSeed(d,self.old,self.b,self.end)
        self.rates=np.hypot(self.g0,self.rate*self.k)
        u=2*PI*np.arange(d.n)/d.n;t=np.full(d.n,np.arccos(self.b))
        delta=(self.join.developed(t,u)-self.old.jets(t,u))[:,None]
        raw=ext.to_y(delta,np.array([t[0]]))[[0,1,3],0]
        self.co=np.fft.rfft(raw,axis=1)[:,:K+1]/len(u)
        self.co[:,1:]*=2.

    def phase(self,u):
        return self.dev.waist.jets(np.asarray(u))[0]

    def low(self,x,u,t,rates):
        y=np.cos(t)[:,None];sn=np.sin(t)[:,None]
        x=x[:,None,None];g=rates[None,:,None]
        A,B,C=self.co
        b=B+g*A;c=C+2*g*B+g*g*A
        P=A+x*(b+.5*x*c);P1=b+x*c;factor=np.exp(-g*x)
        V=factor*P;V1=factor*(P1-g*P);V2=factor*(c-2*g*P1+g*g*P)
        phase=np.exp(1j*u[:,None]*self.k[None,:])
        def calc(a,k):
            return np.real(np.einsum('pk,pkc->pc',phase*(1j*self.k)**k,a))
        val,vy,vu=calc(V,0),calc(V1,0),calc(V,1)
        return np.stack((val,-sn*vy,vu,sn*sn*calc(V2,0)-y*vy,-sn*calc(V1,1),calc(V,2)))

    def _jets(self,t,u):
        # Avoid outside evaluation of singular polar conversions and use the original
        # position literally in an entire polar neighborhood.
        out=self.old.jets(t,u);y=np.cos(t);soft=(y>self.b)&(y<self.end);hard=y<=self.b
        if np.any(hard):out[:,hard]=self.join.developed(t[hard],u[hard])
        if not np.any(soft):return out
        t,u,y=t[soft],u[soft],y[soft];sn=np.sin(t);x=y-self.b
        outside=out[:,soft]
        original=self.join.developed(t,u)-outside
        smooth=self.low(x,u,t,self.rates)
        polynomial=self.low(x,u,t,0*self.rates)
        rate=self.rates[-1];q=rate*x;ex=np.exp(-q)
        f=(1+q+.5*q*q)*ex;fy=-.5*rate*q*q*ex;fyy=rate**2*(.5*q*q-q)*ex
        correction=smooth+product(original-polynomial,f,-sn*fy,sn*sn*fyy-y*fy)
        width=self.end-self.b
        s,ds,dds=j.installed.step(x/width)
        out[:,soft]=outside+product(correction,1-s,ds*sn/width,ds*y/width-dds*sn*sn/width**2)
        return out

    def jets(self,t,u):
        t,u=np.broadcast_arrays(np.asarray(t,float),np.asarray(u,float))
        t,u=t.ravel(),np.mod(u.ravel(),2*PI)
        if len(t)==0:return np.empty((6,0,3))
        return np.concatenate([self._jets(t[i:i+384],u[i:i+384]) for i in range(0,len(t),384)],axis=1)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2])
    f=next(root.rglob("spectrally-extended-physical-chiral-cap-and-waist-terminal.npz"))
    g=next(root.rglob("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz"))
    parent=np.load(g);meta=np.load(f);world=Evaluator(meta,parent,cfg)
    nr,nu=41,90
    # The public Source supports uniform angles; use a sufficiently large Nyquist rate.
    nu=128
    t=(np.arange(nr)+.573)*PI/(2*nr);u=(np.arange(nu)+.781)*2*PI/nu
    tt=np.repeat(t,nu);uu=np.tile(u,nr)
    F=world.jets(tt,uu);old=world.old.jets(tt,uu).reshape(6,nr,nu,3)
    source=ext.Source(world.dev,world.old,t,u,world.b,old,len(world.k)-1)
    grid=source.build(source.terms(world.g0,world.rate),world.end).reshape(6,-1,3)
    gg=abs(grid-F).max(axis=(1,2))
    if gg.max()>2e-8:raise ArithmeticError(("actual inherited grid jets",gg))
    i=np.arange(73.);tt=.025+1.52*np.mod(.13+i*.61803398875,1)
    uu=2*PI*np.mod(.17+i*.437173,1);h=2e-6
    base=world.jets(tt,uu);dt=(world.jets(tt+h,uu)-world.jets(tt-h,uu))/(2*h)
    da=(world.jets(tt,uu+h)-world.jets(tt,uu-h))/(2*h)
    errors=[np.max(abs(dt[0]-base[1])),np.max(abs(da[0]-base[2])),np.max(abs(dt[1]-base[3])),
            np.max(abs(da[1]-base[4])),np.max(abs(dt[2]-base[4])),np.max(abs(da[2]-base[5]))]
    report={"seed_member":hashlib.sha256(f.read_bytes()).hexdigest(),"parent_member":hashlib.sha256(g.read_bytes()).hexdigest(),
       "chart":["t","u"],"jet_order":["position","t","u","tt","tu","uu"],
       "grid_agreement":gg.tolist(),"off_grid_differential_checks":errors,
       "selected":[world.b,world.end,world.g0,world.rate],"modes":len(world.k)-1}
    out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    (out/"actual-arbitrary-chiral-location-jet-interface.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":main()
