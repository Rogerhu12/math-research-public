"""Full-native smooth spectral maximum on every retained R435 grid, with Sobolev L-BFGS."""
import argparse
import hashlib
import os
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cho_solve_banded
from scipy.sparse import csr_matrix


GRIDS=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
       (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]
REF="53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d"


class SpectralEnvelope:
    def __init__(self,grids):
        self.parts=[]
        for grid in grids:
            a,b=grid.harm[:2]
            for _,_,rb,field,E,G in grid.records:
                self.parts.append((csr_matrix(rb[1]),csr_matrix(rb[0]),a,b,
                    field[...,1,:],field[...,2,:],1/np.sqrt(E)[:,:,None],1/np.sqrt(G)[:,:,None]))
    def evaluate(self,c,temp,gradient=True):
        mass=0.;shift=-np.inf;grad=np.zeros_like(c); peak=0.
        for r1,r0,a,b,v0,u0,invv,invu in self.parts:
            v=(v0+np.einsum("rk,ukd->rud",r1@c,a,optimize=True))*invv
            u=(u0+np.einsum("rk,ukd->rud",r0@c,b,optimize=True))*invu
            e=np.einsum("rud,rud->ru",v,v)-1
            f=np.einsum("rud,rud->ru",v,u)
            g=np.einsum("rud,rud->ru",u,u)-1
            mid=(e+g)/2; diff=(e-g)/2; rad=np.hypot(diff,f)
            high=mid+rad;low=mid-rad
            maxblock=float(np.max(abs(mid)+rad));peak=max(peak,maxblock)
            if maxblock>shift:
                ratio=np.exp((shift-maxblock)/temp)
                mass*=ratio;grad*=ratio;shift=maxblock
            oh,ol,nh,nl=[np.exp((z-shift)/temp) for z in (high,low,-high,-low)]
            mass+=np.sum(oh+ol+nh+nl)
            if not gradient:continue
            mean=(oh-nh+ol-nl)/2
            # At a repeated eigenvalue the odd numerator vanishes as well.
            fan=np.divide(oh-nh-ol+nl,rad,out=np.zeros_like(rad),where=rad>0)
            A=2*mean+fan*diff;B=fan*f;C=2*mean-fan*diff
            dv=(A[...,None]*v+B[...,None]*u)*invv
            du=(B[...,None]*v+C[...,None]*u)*invu
            grad+=r1.T@np.einsum("rud,ukd->rk",dv,a,optimize=True)+r0.T@np.einsum("rud,ukd->rk",du,b,optimize=True)
        return shift+temp*np.log(mass),peak,grad/mass


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("scripts","parent","reference","out"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--allow-parent",required=True);p.add_argument("--spans",type=int,default=512)
    p.add_argument("--degree",type=int,default=121);p.add_argument("--steps",type=int,default=5)
    p.add_argument("--temp-ppm",type=float,default=.65);p.add_argument("--step-ppm",type=float,default=1.)
    p.add_argument("--ell",type=float,default=.045);p.add_argument("--memory",type=int,default=6)
    p.add_argument("--gains",type=float,nargs="+",default=[1,.5,.2,.07,.025,.008])
    p.add_argument("--new-grid",type=float,nargs=3,action="append",default=[])
    opt=p.parse_args(); sys.path.insert(0,str(opt.scripts))
    A=__import__("3f95_strong_waist_r410_span_exchange")
    F=A.W.Waist(opt.parent,opt.reference)
    if (F.field_id,F.metric_id)!=(opt.allow_parent,REF):raise ValueError("field or metric mismatch")
    s=A.N.Eq.space(A.N.A,F.m,opt.spans,np.arange(1,opt.degree+1),3);phy=A.N.Physical(s)
    raw=A.N.Eq.load(opt.parent,s);c=A.unpack(phy,raw)
    if not np.array_equal(phy.pack(c),raw):raise ArithmeticError("parent integration")
    opt.out.mkdir(parents=True,exist_ok=True)
    def save(path,z):
        tmp=path.with_suffix(".tmp.npz");np.savez(tmp,c=phy.pack(z),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
        os.replace(tmp,path)
    specs=GRIDS+[(int(r),int(k),float(off)) for r,k,off in opt.new_grid]
    grids=[A.Grid(F,s,phy,*spec) for spec in specs];env=SpectralEnvelope(grids)
    factors=A.inverse(s,opt.ell)
    import importlib
    axis=importlib.import_module("2026-12-02-2f975-fixed-axial-elliptic-ring")
    def branch(path):
        physical=A.W.Waist(path,opt.reference)
        vs=np.linspace(.28,.32,17); vals=[]
        for j in (4,1):
            B=axis.system(physical,s,j,vs,384)[0]
            v=axis.mineig(B)
            vals.append(dict(chart=j,ring=float(v[8].min()),band_min=float(v.min())))
        return vals
    parent_branch=branch(opt.parent)
    if any(r["ring"]<=0 for r in parent_branch):raise ArithmeticError(("parent sign",parent_branch))
    A.emit("stated-positive-branch",records=parent_branch,flat_v=.3)
    def inv(z):
        return np.stack([cho_solve_banded(f,v,check_finite=False) for f,v in zip(factors,z.T,strict=True)],axis=1)
    dot=lambda x,y:float(np.vdot(x,y))
    before=[g.score(c)[0] for g in grids];max0=max(r["peak"] for r in before)
    temp=opt.temp_ppm*1e-6;energy,inc,gradient=env.evaluate(c,temp)
    if abs(inc-max0)>5e-14:raise ArithmeticError(("full-observer peak mismatch",inc,max0))
    A.emit("all-grid-start",settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(opt).items()},
           parent=F.field_id,fixed_metric=F.metric_id,grids=specs,native_unknowns=c.size,rows=before,maximum=inc,energy=energy)
    rng=np.random.default_rng(592);probe=inv(rng.normal(size=c.shape));probe/=np.linalg.norm(probe)
    expected=dot(gradient,probe)
    checks=[]
    for eps in (1e-8,3e-9,1e-9,3e-10):
        plus=env.evaluate(c+eps*probe,temp,False)[0]
        minus=env.evaluate(c-eps*probe,temp,False)[0]
        fd=(plus-minus)/(2*eps);err=abs(fd-expected)/max(1e-9,abs(expected))
        checks.append(dict(eps=eps,direct=fd,relative=err))
        if err<5e-5:break
    if abs(expected)<1e-8:raise ArithmeticError("uninformative adjoint test")
    if err>5e-4:raise ArithmeticError(("all-grid softmax adjoint",checks,expected))
    A.emit("gradient-check",relative=err,adjoint=expected,checks=checks)
    history=[]
    for step in range(1,opt.steps+1):
        q=gradient.copy();alphas=[]
        for change,delta,rho in reversed(history):
            a=rho*dot(change,q);alphas.append(a);q-=a*delta
        # Use only the initial Sobolev metric to precondition the two-loop recursion.
        direction=inv(q)
        if history:
            change,delta,_=history[-1]
            direction*=dot(change,delta)/max(1e-24,dot(delta,inv(delta)))
        for (change,delta,rho),a in zip(history,reversed(alphas)):
            direction+=change*(a-rho*dot(delta,direction))
        direction=-direction;derivative=dot(gradient,direction)
        if derivative>=-1e-24:direction=-inv(gradient);derivative=dot(gradient,direction);history=[]
        if derivative>=-1e-24:raise ArithmeticError("degenerate search")
        # A nominal curvature estimate is refined by exact evaluations.
        scale=opt.step_ppm*1e-6/(-derivative)
        accepted=None;fallback=None
        for gain in opt.gains:
            dx=direction*scale*gain;y=c+dx
            trial,pk,_=env.evaluate(y,temp,False)
            if trial<energy and pk<inc:
                rows=[g.score(y)[0] for g in grids]
                geom=all(r["K"]<2.7 and r["D"]<3.70 and r["rho"]>.40 and r["support"]>.370 and r["offset"]<1.8 for r in rows)
                if abs(max(r["peak"] for r in rows)-pk)>5e-14:raise ArithmeticError("trial observer disagrees")
                mat=None
                if geom:
                    file=opt.out/"trial.npz";save(file,y);mat=A.Witness.compute(file)["decimal_lower_down"]
                    live=branch(file)
                    branch_ok=all(r["ring"]>max(1e-8,.05*pr["ring"]) and
                                  r["band_min"]>min(.0,pr["band_min"])-1e-6
                                  for r,pr in zip(live,parent_branch))
                    A.emit("sampled-branch",step=step,gain=gain,rows=live,accepted_sign=branch_ok)
                    if mat>.1852 and branch_ok:accepted=(y,dx,rows,mat,gain)
                A.emit("test",step=step,gain=gain,energy=trial,maximum=pk,geometry=geom,material=mat)
                if accepted is not None:break
            else:A.emit("test",step=step,gain=gain,energy=trial,maximum=pk)
        if accepted is None:
            A.emit("stop",step=step,maximum=inc,energy=energy);break
        c,dx,rows,mat,gain=accepted
        energy,inc,new=env.evaluate(c,temp);delta=new-gradient;curv=dot(dx,delta)
        if curv>1e-12*np.linalg.norm(dx)*np.linalg.norm(delta):
            history.append((dx,delta,1/curv));history=history[-opt.memory:]
        gradient=new
        file=opt.out/("step-"+str(step)+".npz");save(file,c);save(opt.out/"field.npz",c)
        A.emit("accepted",step=step,gain=gain,rows=rows,energy=energy,maximum=inc,material=mat,
               secant_curvature=curv,history=len(history),field=hashlib.sha256(phy.pack(c).tobytes()).hexdigest(),
               archive=hashlib.sha256(file.read_bytes()).hexdigest())
    A.emit("terminal",maximum=inc,energy=energy,field=hashlib.sha256(phy.pack(c).tobytes()).hexdigest())

if __name__=="__main__":main()
