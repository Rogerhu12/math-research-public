"""Actual R436-overlay Cartesian steps with a frozen R474 marking, complete shoulders, and two signed circle gates."""
import argparse
import hashlib
import importlib
import importlib.util
import os
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cho_solve_banded

GRIDS=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
       (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]

def neighbor(names):
    for name in names:
        p=Path(__file__).resolve().with_name(name)
        if p.is_file():break
    else:raise FileNotFoundError(str(names))
    spec=importlib.util.spec_from_file_location("reg_"+p.stem,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


def registered_grids(ax,F,phy,w,coeff):
    A=ax.A;RF=ax.RF;s=F.real.s
    cap=F.real.base.cap;flatlen=F.m.rf-cap
    q0=(cap-1.02)/s.L;span=s.L*(1-2*q0)
    grids=[]
    for nr,na,off in GRIDS:
        gr=RF.P.Grid(F.real.base,s,phy,nr,na,off)
        for idx,(j,x,_,__,E,G) in enumerate(gr.records):
            z=coeff[[4,1,5,0].index(j)]
            if j in (4,1):
                r=1+F.m.flat*x if j==4 else F.m.rf-F.m.flat*x
                v=(r-cap)/flatlen;vp=F.m.flat/flatlen*(1 if j==4 else -1)
                t=np.clip(v,0,1);base=[w.b(t,k)@z for k in range(3)]
                for b in base:b[(v<0)|(v>1)]=0.
            else:
                v=x if j==5 else 1-x;vp=1. if j==5 else -1.
                base=[b@z for b in w.jets(v)]
            disp,d1,d2=base;xx=x+disp/vp;d1=1+d1;d2=vp*d2
            if np.min(d1)<=0:raise ArithmeticError("invalid material warp")
            Y=F.real.base.six(j,xx,gr.u,0.)
            pos,V,U,acc,mix,uu=Y
            mapped=np.stack([pos,V*d1[:,None,None],U,acc*d1[:,None,None]**2+V*d2[:,None,None],mix*d1[:,None,None],uu],axis=-2)
            data=F.original._data(j,xx)
            speed=np.hypot(data[4],data[5]);dd=(data[4]*data[8]+data[5]*data[9])/speed
            q=(A.qpos(s,j,xx)-q0)/(1-2*q0);take=((q>=0)&(q<=1))[:,None];q=np.clip(q,0,1)
            q1=speed/span*d1;q2=(dd*d1**2+speed*d2)/span
            rb=[s.bs(q)*take,s.bs(q,1)*q1[:,None]*take,(s.bs(q,2)*q1[:,None]**2+s.bs(q,1)*q2[:,None])*take]
            gr.records[idx]=(j,x,rb,mapped,E,G)
        grids.append(gr)
    return grids


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("scripts","native","parent","reference","warp","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--allow-parent",default="5bf100c037dfc49d4d2237efd800dc23fc875fd1cf90c974c682f76ba3df7352")
    p.add_argument("--temp-ppm",type=float,default=24.);p.add_argument("--step-ppm",type=float,default=110.)
    p.add_argument("--ell",type=float,default=.019);p.add_argument("--steps",type=int,default=1)
    p.add_argument("--expected-start-ppm",type=float)
    p.add_argument("--gains",type=float,nargs="+",default=[1,.5,.2,.07,.025,.008])
    opt=p.parse_args();sys.path.insert(0,str(opt.scripts));ax=importlib.import_module("2026-12-02-2f975-fixed-r436-curved-axial")
    flat=neighbor(["flat_meridian_registration.py","fdae-fixed-flat-meridian-registration.py"])
    envmodule=neighbor(["waist_full_softmax.py","fdae-fixed-allgrid-softmax.py"])
    F=ax.CurvedFamily(opt.native,opt.reference,opt.parent)
    if F.field_id!=opt.allow_parent or F.metric_id!=flat.REF:raise ValueError("R474 parent/metric")
    with np.load(opt.warp,allow_pickle=False) as z:
        if tuple(z['chart_numbers'])!=(4,1,5,0) or int(z['curved_v_anchor_den'])!=40 or int(z['curved_v_anchor_num'])!=1:raise ValueError("different registration")
        if str(z['reference'])!=F.metric_id:raise ValueError("metric mismatch")
        w=flat.Warp(int(z['spans']));w.anchor=1/40;warp=z['coeff'].copy()
    with np.load(opt.parent,allow_pickle=False) as z:packet={k:z[k] for k in z.files}
    A=ax.A;phy=A.N.Physical(F.real.s);c=A.unpack(phy,packet['c'])
    if not np.array_equal(phy.pack(c),packet['c']):raise ArithmeticError("native parent coefficient transfer")
    grids=registered_grids(ax,F,phy,w,warp);env=envmodule.SpectralEnvelope(grids)
    factors=A.inverse(ax.overlay_space(F),opt.ell)
    knots=F.real.s.bs.t; ii=np.arange(F.real.s.nr)
    equator=(knots[ii+3]<=.5)&(knots[ii+9]>=.5)
    pinned=c[equator].copy()
    def inverse(g):
        z=g.copy();z[equator]=0.
        y=np.stack([cho_solve_banded(f,x,check_finite=False) for f,x in zip(factors,z.T)],axis=1)
        y[equator]=0.
        return y
    opt.out.mkdir(parents=True,exist_ok=True)
    def save(path,y):
        pp=dict(packet);pp['c']=phy.pack(y)
        tmp=path.with_suffix('.tmp.npz');np.savez(tmp,**pp);os.replace(tmp,path)
    def branch(f):
        ss=ax.overlay_space(f);vals=[]
        for j in (4,1):
            B=ax.system(f,ss,j,np.linspace(.023,.027,17),384)[0]
            v=ax.mineig(-B);vals.append(dict(chart=5 if j==4 else 0,ring=float(v[8].min()),band=float(v.min())))
        return vals
    previous=branch(F);temp=opt.temp_ppm*1e-6
    energy,peak,g=env.evaluate(c,temp);rows=[grid.score(c)[0] for grid in grids]
    if abs(peak-max(r['peak'] for r in rows))>5e-13:raise ArithmeticError("independent native observer mismatch")
    if opt.expected_start_ppm is not None and abs(peak*1e6-opt.expected_start_ppm)>1e-4:raise ArithmeticError(("different field at starting point",peak,opt.expected_start_ppm))
    A.emit("start",parent=F.field_id,warp=hashlib.sha256(warp.tobytes()).hexdigest(),metric=F.metric_id,active=c.size,
           rows=rows,maximum=peak,branches=previous,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(opt).items()})
    rng=np.random.default_rng(594);probe=inverse(rng.normal(size=c.shape));probe/=np.linalg.norm(probe)
    h=1e-8;d=(env.evaluate(c+h*probe,temp,False)[0]-env.evaluate(c-h*probe,temp,False)[0])/(2*h)
    adj=float(np.vdot(g,probe));err=abs(d-adj)/max(1.e-8,abs(adj))
    if err>1e-3 or abs(adj)<1e-7:raise ArithmeticError(("directional derivative",d,adj))
    A.emit("adjoint-check",fd=d,analytic=adj,relative=err)
    for step in range(1,opt.steps+1):
        dc=-inverse(g);slope=float(np.vdot(dc,g));dc*=opt.step_ppm*1e-6/(-slope)
        found=False
        for factor in opt.gains:
            y=c+factor*dc
            if not np.array_equal(y[equator],pinned):raise ArithmeticError("equator controls moved")
            value,maximum,_=env.evaluate(y,temp,False)
            if value>=energy or maximum>=peak:
                A.emit("trial",step=step,gain=factor,maximum=maximum,energy=value);continue
            rows=[gr.score(y)[0] for gr in grids]
            geo=all(r["K"]<2.700 and r["D"]<3.70 and r["rho"]>.4 and r["support"]>.370 and r["offset"]<1.8 for r in rows)
            if not geo:
                A.emit("trial",step=step,gain=factor,maximum=maximum,rejected_geometry=rows);continue
            file=opt.out/'trial.npz';save(file,y);Y=ax.CurvedFamily(opt.native,opt.reference,file)
            circ=branch(Y);material=float(ax.MAT.Triangle(opt.native).lower(phy.pack(y),F.real.s))
            if min(r['ring'] for r in circ)<=1e-6 or min(r['band'] for r in circ)<=1e-6 or material<=.185:
                A.emit("trial",step=step,gain=factor,maximum=maximum,circles=circ,material=material);continue
            file=opt.out/('step-'+str(step)+'.npz');save(file,y);c=y;energy,peak,g=env.evaluate(c,temp)
            A.emit("accepted",step=step,gain=factor,rows=rows,maximum=peak,energy=energy,material=material,circles=circ,
                   native=Y.field_id,overlay=hashlib.sha256(phy.pack(y).tobytes()).hexdigest(),warp=hashlib.sha256(warp.tobytes()).hexdigest(),
                   archive=hashlib.sha256(file.read_bytes()).hexdigest())
            found=True;break
        if not found:A.emit("stop",step=step,maximum=peak);break
    A.emit("terminal",maximum=peak,overlay=hashlib.sha256(phy.pack(c).tobytes()).hexdigest())
if __name__=="__main__":main()
