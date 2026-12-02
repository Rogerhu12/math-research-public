"""Release the whole former R436 rotational shoulder through the original untrimmed native Cartesian space."""
import argparse
import hashlib
import importlib
import importlib.util
import os
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np
from scipy.linalg import cho_solve_banded

def neighbor(names):
    for name in names:
        p=Path(__file__).resolve().with_name(name)
        if p.is_file():break
    else:raise FileNotFoundError(names)
    sp=importlib.util.spec_from_file_location("local_"+p.stem,p);m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m);return m


class Release:
    def __init__(self,A,family,spans,degree):
        self.A=A;self.F=family;self.m=family.m;self.field=None
        self.s=A.N.Eq.space(A.N.A,self.m,spans,np.arange(1,degree+1),3)
        self.phy=A.N.Physical(self.s)
        self.c=np.zeros((self.s.nr,self.phy.n))
        self.c3=next(i for i,v in enumerate(self.phy.desc) if v==(3,'z'))
        self.eq=self.s.bs.t[np.arange(self.s.nr)+3]<=.5
        self.eq&=self.s.bs.t[np.arange(self.s.nr)+9]>=.5
        self.capq=(family.real.base.cap-1.02)/self.s.L
    def radial(self,j,x,d1=None,d2=None):
        s=self.s
        if d1 is None:d1=np.ones_like(x)
        if d2 is None:d2=np.zeros_like(x)
        q=self.A.qpos(s,j,x);use=((q>=0)&(q<=1))[:,None];q=np.clip(q,0,1)
        d=self.F._data(j,x);speed=np.hypot(d[4],d[5]);acc=(d[4]*d[8]+d[5]*d[9])/speed
        q1=speed/s.L*d1;q2=(acc*d1**2+speed*d2)/s.L
        return [s.bs(q)*use,s.bs(q,1)*q1[:,None]*use,(s.bs(q,2)*q1[:,None]**2+s.bs(q,1)*q2[:,None])*use]
    def seed(self,amp):
        spans=self.s;center=np.array([np.mean(spans.bs.t[i+4:i+9]) for i in range(spans.nr)])
        d=np.minimum(center,1-center)/(2*self.capq);t=np.clip(d,0,1)
        seed=self.c.copy();seed[:,self.c3]=amp*64*t**3*(1-t)**3
        return seed
    def signed_ctrl(self,c):
        # Actual tensor is padded by three exact zero controls on both ends.
        z=np.pad(c[:,self.c3],(3,3));n=self.s.spans
        # Include one extra entire span on each end of the capq circle
        # to absorb numerical localization. Cross-reference the directed capq consumer.
        nc=int(np.floor(self.capq*n))+2
        signs=[];margins=[]
        for spanlist in (range(nc),range(n-nc,n)):
            vals=[]
            for j in spanlist:
                start=j+(2 if 2*j>=n else 0)
                vals.append(z[start:start+6])
            ok=[]
            for sg in (1,-1):
                if all(np.min(sg*row)>=0 and np.max(sg*row)>0 for row in vals):ok.append(sg)
            signs.append(ok[0] if ok else 0)
            margins.append(min(float(np.max((ok[0] if ok else 1)*row)) for row in vals))
        return signs,margins
    def _data(self,j,x):return self.F._data(j,x)
    def _jets(self,j,x,u,h,unused,marks):
        base=self.F.real.jets(j,x,u,h)
        r=self.radial(j,x);a=[self.phy.angular(u-h,k) for k in range(3)]
        yaw=np.array([[np.cos(h),np.sin(h),0],[-np.sin(h),np.cos(h),0],[0,0,1]])
        for k,(i,l) in enumerate(self.A.W.JET):
            base[...,k,:]+=np.einsum("rk,ukd->rud",r[i]@self.c,a[l],optimize=True)@yaw
        return base


def registration_grid(ax,rel,w,coeff,extra_grids=()):
    F=rel.F;A=rel.A;RF=ax.RF;cap=F.real.base.cap;flatlen=F.m.rf-cap
    ph0=A.N.Physical(F.real.s);ph=rel.phy;grids=[]
    cfg=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
         (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]
    cfg += list(extra_grids)
    for nr,na,off in cfg:
        gr=RF.P.Grid(F.real.base,F.real.s,ph0,nr,na,off)
        gr.s=rel.s;gr.harm=[ph.angular(gr.u,k) for k in range(3)]
        for ix,(j,x,_,__,E,G) in enumerate(gr.records):
            z=coeff[[4,1,5,0].index(j)]
            if j in (4,1):
                r=1+F.m.flat*x if j==4 else F.m.rf-F.m.flat*x
                v=(r-cap)/flatlen;vp=F.m.flat/flatlen*(1 if j==4 else -1)
                t=np.clip(v,0,1);b=[w.b(t,k)@z for k in range(3)]
                for arr in b:arr[(v<0)|(v>1)]=0.
            else:
                v=x if j==5 else 1-x;vp=1. if j==5 else -1.;b=[a@z for a in w.jets(v)]
            disp,d1,d2=b;xx=x+disp/vp;d1=1+d1;d2=d2*vp
            base=F.real.jets(j,xx,gr.u,0.)
            pos,V,U,acc,mix,uu=np.moveaxis(base,-2,0)
            mapped=np.stack([pos,V*d1[:,None,None],U,acc*d1[:,None,None]**2+V*d2[:,None,None],mix*d1[:,None,None],uu],axis=-2)
            gr.records[ix]=(j,x,rel.radial(j,xx,d1,d2),mapped,E,G)
        grids.append(gr)
    return grids,cfg


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("scripts","native","base-overlay","reference","warp","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--allow-overlay",required=True);p.add_argument("--warm",type=Path)
    p.add_argument("--spans",type=int,default=256);p.add_argument("--degree",type=int,default=25)
    p.add_argument("--amp",type=float,default=.00017);p.add_argument("--seed-scales",type=float,nargs="+",default=[1.]);p.add_argument("--ell",type=float,default=.028)
    p.add_argument("--temp-ppm",type=float,default=25);p.add_argument("--step-ppm",type=float,default=100)
    p.add_argument("--steps",type=int,default=2);p.add_argument("--expected-base-ppm",type=float)
    p.add_argument("--new-grid",type=float,nargs=3,action="append",default=[])
    opt=p.parse_args();sys.path.insert(0,str(opt.scripts))
    ax=importlib.import_module("2026-12-02-2f975-fixed-r436-curved-axial")
    A=ax.A;flat=neighbor(["flat_meridian_registration.py","fdae-fixed-flat-meridian-registration.py"])
    ss=neighbor(["waist_full_softmax.py","fdae-fixed-allgrid-softmax.py"])
    F=ax.CurvedFamily(opt.native,opt.reference,opt.base_overlay)
    if F.field_id!=opt.allow_overlay or F.metric_id!=flat.REF:raise ValueError(("base identity",F.field_id))
    with np.load(opt.warp,allow_pickle=False) as z:
        if tuple(z['chart_numbers'])!=(4,1,5,0) or int(z['curved_v_anchor_den'])!=40 or int(z['curved_v_anchor_num'])!=1:raise ValueError("different marking")
        w=flat.Warp(int(z['spans']));w.anchor=1/40;warp=z['coeff'].copy()
    rel=Release(A,F,opt.spans,opt.degree);grids,cfg=registration_grid(ax,rel,w,warp,[(int(r),int(n),o) for r,n,o in opt.new_grid])
    env=ss.SpectralEnvelope(grids);temp=opt.temp_ppm*1e-6
    warp_sha=hashlib.sha256(warp.tobytes()).hexdigest()
    sf=lambda c:hashlib.sha256(rel.phy.pack(c).tobytes()).hexdigest()
    opt.out.mkdir(parents=True,exist_ok=True)
    def write(file,c):
        tmp=file.with_suffix(".tmp.npz")
        np.savez(tmp,c=rel.phy.pack(c),spans=rel.s.spans,ks=rel.s.ks,eps=rel.m.eps,roots=rel.m.bs,
                 equator_multiplicity=3,overlay=F.field_id,warp=warp_sha,metric=F.metric_id)
        os.replace(tmp,file)
    def calcbranch(c):
        rel.c=c
        vals=[]
        for j in (4,1):
            B=ax.system(rel,rel.s,j,np.linspace(.023,.027,17),384)[0];v=ax.mineig(-B)
            vals.append(dict(chart=5 if j==4 else 0,ring=float(v[8].min()),band=float(v.min())))
        return vals
    def gates(rows):
        return all(r["K"]<2.700 and r["D"]<3.70 and r["rho"]>.4 and r["support"]>.370 and r["offset"]<1.8 for r in rows)
    zero=np.zeros_like(rel.c);old=[gr.score(zero)[0] for gr in grids];peak0=max(r['peak'] for r in old)
    if opt.expected_base_ppm is not None and abs(peak0*1e6-opt.expected_base_ppm)>1.e-4:raise ArithmeticError("material composite baseline")
    if opt.warm:
        with np.load(opt.warm,allow_pickle=False) as z:
            if str(z["overlay"])!=F.field_id or str(z["warp"])!=warp_sha:raise ValueError("warm identity")
        c=A.unpack(rel.phy,A.N.Eq.load(opt.warm,rel.s))
    else:
        c=rel.seed(opt.amp)
    pin=rel.eq
    if np.any(c[pin]):raise ValueError("equator moved")
    for amp_scale in ([1.] if opt.warm else opt.seed_scales):
        if not opt.warm:c=rel.seed(opt.amp*amp_scale)
        sg,low=rel.signed_ctrl(c);rows=[gr.score(c)[0] for gr in grids];branch=calcbranch(c)
        if 0 not in sg and gates(rows) and min(r['band'] for r in branch)>0:break
        A.emit("released-seed-rejected",amp_scale=amp_scale,rows=rows,signs=sg,branch=branch,maximum=max(r['peak'] for r in rows))
    else:return
    energy,inc,g=env.evaluate(c,temp)
    file=opt.out/'start.npz';write(file,c)
    A.emit("released-seed",base_overlay=F.field_id,material_map=warp_sha,metric=F.metric_id,grids=cfg,
       amp_scale=amp_scale,previous_pinned_max=peak0,maximum=inc,rows=rows,branch=branch,signs=sg,span_positive_control_min=low,
       native_slots=rel.c.size,unpinned_slots=int((~pin).sum())*rel.phy.n,capq=rel.capq,coefficient=sf(c),archive=hashlib.sha256(file.read_bytes()).hexdigest(),
       settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(opt).items()})
    fac=A.inverse(rel.s,opt.ell)
    def inv(z):
        b=z.copy();b[pin]=0.;z=np.stack([cho_solve_banded(a,r,check_finite=False) for a,r in zip(fac,b.T)],axis=1)
        z[pin]=0.;return z
    probe=inv(np.random.default_rng(475).normal(size=c.shape));probe/=np.linalg.norm(probe)
    h=1e-8;adj=float(np.vdot(g,probe));fd=(env.evaluate(c+h*probe,temp,False)[0]-env.evaluate(c-h*probe,temp,False)[0])/(2*h)
    err=abs(adj-fd)/max(abs(adj),1e-8)
    if err>1e-3 or abs(adj)<1e-7:raise ArithmeticError(("released adjoint",adj,fd))
    A.emit("released-adjoint",analytic=adj,fd=fd,relative=err)
    for i in range(1,opt.steps+1):
        dc=-inv(g);dc*=opt.step_ppm*1e-6/(-float(np.vdot(g,dc)));best=False
        for f in (1.,.5,.2,.07,.025,.008,.002):
            y=c+f*dc;signs,marg=rel.signed_ctrl(y)
            if signs!=sg: A.emit("trial",step=i,scale=f,reason="unverified shoulder Fourier control");continue
            value,mx,_=env.evaluate(y,temp,False)
            if mx>=inc or value>=energy:A.emit("trial",step=i,scale=f,maximum=mx,energy=value);continue
            obs=[gr.score(y)[0] for gr in grids];br=calcbranch(y)
            if not gates(obs) or min(r['band'] for r in br)<=1e-6:
                A.emit("trial",step=i,scale=f,maximum=mx,rows=obs,branch=br,passed=False);continue
            c=y;energy,inc,g=env.evaluate(c,temp);file=opt.out/('step-'+str(i)+'.npz');write(file,c)
            A.emit("accepted",step=i,scale=f,maximum=inc,rows=obs,branch=br,signs=sg,span_positive_control_min=marg,
                   coefficient=sf(c),archive=hashlib.sha256(file.read_bytes()).hexdigest(),base_overlay=F.field_id,material_map=warp_sha,
                   equator_controls_unchanged=not np.any(c[pin]))
            best=True;break
        if not best:A.emit("stop",step=i,maximum=inc);break
    A.emit("terminal",maximum=inc,coefficient=sf(c))

if __name__=="__main__":main()
