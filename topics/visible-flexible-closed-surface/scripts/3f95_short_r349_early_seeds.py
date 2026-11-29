"""Find actual low-curvature seeds for earlier complete R349 receiving cuts.

The endpoint Hermite lift alone overbends the early ports. Interior quintic
spline coefficients preserve all physical seams. A small linear minimax
subproblem uses both principal curvatures and the genuine changing angular
means. Every accepted update is re-evaluated nonlinearly on two grids.
"""
import argparse
import json
import os
from pathlib import Path
import importlib.util
import time
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from scipy.optimize import linprog
HERE=Path(__file__).resolve().parent
def module(stem):
    sp=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"));obj=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(obj)
    return obj
reg=module("3f95_short_arc_registrations")
proj=module("3f95_short_arc_projected_search")
design,band,geo=proj.design,proj.band,proj.geo
limits=dict(norm=1.862,mixed=3.735,support=.170,curvature=8.25,area=.230)
weights=dict(norm=.03,mixed=.05,negative_support=.10,abs_k0=1.,abs_k1=1.,negative_area=.20)
mid=(np.arange(181)+.5)*np.pi/(3*181)

def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw),allow_nan=False),flush=True)

def velocities(model,x):
    return [v.reshape((*model.shape,3)) for v in model.jets(x,[(1,0),(0,1)])]

def dot(x,y):return np.einsum('...c,...c->...',x,y)

def mean_rows(model,x):
    V,U=velocities(model,x)
    E,G=dot(V,V).mean(axis=1),dot(U,U).mean(axis=1)
    rows=[]
    for A,k in ((V,(1,0)),(U,(0,1))):
        R,Q=model.factors[k]
        linear=np.einsum('tuc,ucj->tj',A,Q,optimize=True)*2/len(model.u)
        rows.append((R[:,:,None]*linear[:,None,:]).reshape(len(R),-1))
    return E,G,rows[0],rows[1]

def gram_data(model,mean,x):
    V,U=velocities(model,x);E,F,G=dot(V,V),dot(V,U),dot(U,U)
    e,g,je,jg=mean_rows(mean,x)
    er,gr=e[:,None],g[:,None];root=np.sqrt(er*gr)
    H=np.zeros((*model.shape,2,2))
    H[...,0,0]=E/er-1;H[...,1,1]=G/gr-1
    H[...,1,0]=F/root;H[...,0,1]=H[...,1,0]
    eig,vec=np.linalg.eigh(H)
    groups=[]
    for k in (0,1):
        sign=np.sign(eig[...,k]);y,z=vec[...,0,k],vec[...,1,k]
        ce=sign*y*y/er;cg=sign*z*z/gr;cf=sign*2*y*z/root
        qe=-(ce*E+.5*cf*F)/er
        qg=-(cg*G+.5*cf*F)/gr
        groups.append((abs(eig[...,k]),ce,cg,cf,qe,qg))
    return V,U,je,jg,groups

def gram_cuts(model,data,dx,top):
    V,U,je,jg,groups=data
    rV,qV=model.factors[1,0];rU,qU=model.factors[0,1]
    dV,dU=[q.reshape((*model.shape,3)) for q in model.jets(dx,[(1,0),(0,1)])]
    # model.jets includes its affine base. These are coefficients-only jets.
    v0,u0=velocities(model,None)
    dV-=v0;dU-=u0
    de,dg=(je@dx)[:,None],(jg@dx)[:,None]
    pE,pF,pG=2*dot(V,dV),dot(V,dU)+dot(U,dV),2*dot(U,dU)
    rows=[]
    for k,(value,ce,cg,cf,qe,qg) in enumerate(groups):
        pred=value+ce*pE+cg*pG+cf*pF+qe*de+qg*dg
        for i,j in set(geo.sites(value,top)+geo.sites(pred,top)):
            g1=(2*ce[i,j]*V[i,j]+cf[i,j]*U[i,j])@qV[j]
            g2=(2*cg[i,j]*U[i,j]+cf[i,j]*V[i,j])@qU[j]
            row=(rV[i,:,None]*g1+rU[i,:,None]*g2).ravel()+qe[i,j]*je[i]+qg[i,j]*jg[i]
            rows.append((('gram'+str(k),float(model.t[i]),float(model.u[j])),row,-value[i,j],1.))
    return rows


def check_metric_rows(model,mean,x):
    direction=np.cos(np.arange(len(x))*.731+.217)/np.sqrt(len(x))
    data=gram_data(model,mean,x)
    rows=gram_cuts(model,data,direction,3)
    h=2e-7
    lower=gram_data(model,mean,x-h*direction)[-1]
    upper=gram_data(model,mean,x+h*direction)[-1]
    err=0.;checked=0
    for (name,t,u),row,rhs,_ in rows:
        i=int(np.searchsorted(model.t,t));j=int(np.searchsorted(model.u,u));k=int(name[-1])
        if -rhs<1e-5:continue
        finite=(upper[k][0][i,j]-lower[k][0][i,j])/(2*h)
        analytic=row@direction
        err=max(err,abs(finite-analytic)/(1+abs(analytic)));checked+=1
    if not checked or err>2e-6:raise ArithmeticError(f"Actual changing-mean metric derivative {err} on {checked} sites")
    return err


def merit(o):
    return max(o['gram'],(o['k']-limits['curvature'])/weights['abs_k0'],
        (o['norm']-limits['norm'])/weights['norm'],(o['mixed']-limits['mixed'])/weights['mixed'],
        (limits['support']-o['support'])/weights['negative_support'],
        (limits['area']-o['area'])/weights['negative_area'])


def stats(models,x,cap):
    obs=[design.observe(mod,x,design.mean_metric(mean,x),cap) for mod,mean in models]
    worst={k:(min if k in ('support','area') else max)(o[k] for o in obs)
           for k in ('gram','k','support','norm','mixed','area')}
    return worst,merit(worst)


def proposal(models,geometry,gram,dx,trust,top,pool):
    geoA,b,keys=geo.cuts(geometry,dx,top)
    for row,limit,key in zip(geoA,b,keys):
        grid,name,t,u=key;pool[name,t,u]=(row,limit,weights[name])
    for (mod,_),data in zip(models,gram):
        for key,row,rhs,weight in gram_cuts(mod,data,dx,top):pool[key]=(row,rhs,weight)
    dim=len(dx)
    A=np.asarray([q[0] for q in pool.values()]);b=np.asarray([q[1] for q in pool.values()])
    w=np.asarray([q[2] for q in pool.values()])
    # The trust variables z_i=dx_i/trust_i lie in [-1,1]. The common
    # epigraph is an upper bound for the normalized constraint violations
    # and both signs of both relative Gram eigenvalues.
    nr=models[0][0].factors[0,0][0].shape[1]
    ch=dim//nr
    mode=np.array([m for m in range((ch-2)//3+1) for a in range(3) if a!=1 or m])
    trustvec=np.tile(trust/(1.+(mode/2.5)**2),nr)
    C=np.c_[A*trustvec,-w,np.zeros((len(A),dim))]
    eye=np.eye(dim);zero=np.zeros((dim,1))
    extra=np.r_[np.c_[eye,zero,-eye],np.c_[-eye,zero,-eye]]
    obj=np.r_[np.zeros(dim),1.,np.full(dim,.00015)]
    lp=linprog(obj,A_ub=np.r_[C,extra],b_ub=np.r_[b,np.zeros(2*dim)],method="highs",
        bounds=[(-1.,1.)]*dim+[(0.,None)]+[(0.,1.)]*dim)
    if not lp.success:raise ArithmeticError(lp.message)
    return lp.x[:dim]*trustvec,float(lp.x[dim])


def grids(ports,d,space):
    sp,mo=space
    t0=np.unique(np.r_[0.,1.,np.arange(sp+1)/sp,(np.arange(3*sp+5)+.27)/(3*sp+5)])
    t1=np.unique(np.r_[0.,1.,(np.arange(4*sp+11)+.61)/(4*sp+11),
                       np.arange(sp+1)/sp,np.clip(np.arange(sp+1)/sp+1e-5,0,1)])
    u0=np.unique(np.r_[0.,np.pi/3,ports.u0,ports.u0+ports.w,(np.arange(39)+.29)*np.pi/(3*39)])
    u1=np.unique(np.r_[0.,np.pi/3,ports.u0,ports.u0+ports.w/2,ports.u0+ports.w,
                       (np.arange(55)+.61)*np.pi/(3*55)])
    return [(design.Field(ports,d,t,u,*space),design.Field(ports,d,t,mid,*space)) for t,u in ((t0,u0),(t1,u1))]


def improve(ports,d,cap,space,x,iterations,top):
    models=grids(ports,d,space)
    derivative_check=check_metric_rows(*models[0],x)
    old,loss=stats(models,x,cap)
    first=old.copy();accepted=0;trust=.045
    for it in range(iterations):
        prepared=geo.prepare(band,[m for m,_ in models],x,limits)
        gd=[gram_data(m,mean,x) for m,mean in models]
        take=False
        for attempt in range(5):
            dx=np.zeros_like(x);pool={}
            # Exchange active rows using predicted violations before testing
            # the actual nonlinear trial. No linearized quantity is accepted.
            for sweep in range(3):
                dx,pred=proposal(models,prepared,gd,dx,trust,top,pool)
            for fac in (1.,.5,.25,.125,.0625,.03125):
                y=x+fac*dx;obs,v=stats(models,y,cap)
                if v<loss-max(2e-8,1e-7*loss):
                    x,old,loss=y,obs,v;accepted+=1;take=True
                    if fac>=.5:trust=min(.12,trust*1.30)
                    elif fac<=.125:trust=max(.0001,trust*.7)
                    break
            if take:break
            trust*=.3
        if not take:break
    return x,dict(first=first,final=old,merit=loss,accepted=accepted,space=space,derivative_check=derivative_check)

def observer(ports,d,cap,space,x):
    sp=space[0]
    t=np.unique(np.clip(np.r_[0.,1.,(np.arange(191)+.418)/191,np.arange(sp+1)/sp,
                              np.arange(sp+1)/sp+1e-5,np.arange(sp+1)/sp-1e-5],0,1))
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(151)+.38)*np.pi/(3*151),ports.u0,ports.u0+ports.w,ports.u0+ports.w/2])
    f=design.Field(ports,d,t,u,*space)
    mean=design.Field(ports,d,t,mid,*space)
    g=design.mean_metric(mean,x)
    obs=design.observe(f,x,g,cap)
    return {k:obs[k] for k in ('gram','k','support','norm','mixed','area','peak')}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("work","manifest","early","screen"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--data",type=Path)
    p.add_argument("--cuts",default="1.25,1.4,1.55")
    p.add_argument("--coarse-steps",type=int,default=22)
    p.add_argument("--fine-steps",type=int,default=26)
    p.add_argument("--fine-count",type=int,default=2)
    p.add_argument("--top",type=int,default=5)
    o=p.parse_args()
    o.work.mkdir(parents=True,exist_ok=True)
    source=o.data or o.work/"m12-prefix-data.npz.gz"
    if not source.exists():
        r=module("2ecf-r262-four-field-reconstruction")
        r.fetch_blob(r.PREFIX_BLOB,3112330,r.PREFIX_SHA,source)
    port=reg.arc.ArcPorts(o.manifest,source)
    screen=json.loads(o.screen.read_text())
    if port.payload_sha!=proj.PAYLOAD or screen["donor_sha"]!=port.payload_sha or screen["early_sha"]!=reg.arc.hashfile(o.early):
        raise ValueError("Different genuine donor, cap, or registration table")
    caps=reg.cut_data(port,o.early)
    now=time.monotonic();results=[]
    def stage(row,space,x,it,tag):
        d=tuple(row["design"]);flag=row["registration_half_sector"]
        ports=reg.registered(port,flag)
        cap=dict(caps[d[:3]],L=d[3])
        before,rowout=improve(ports,d,cap,space,x,it,o.top)
        obs=observer(ports,d,cap,space,before)
        name=f"early-seed-{tag}-{d[0]:.2f}-{flag}"
        saved=design.save_field(o.work,name,x=before,space=space,physical=d,rotation=flag,
              donor=port.payload_sha,design_source=reg.arc.hashfile(Path(__file__)),
              screen_sha=reg.arc.hashfile(o.screen),early_sha=reg.arc.hashfile(o.early))
        data=dict(tag=tag,design=d,registration=flag,space=space,start=rowout["first"],local=rowout["final"],
            accepted=rowout["accepted"],derivative_check=rowout["derivative_check"],observation=obs,merit=merit(obs),solver_feasible=geo.sample_feasible(obs),
            physical_sample_gates=bool(obs["k"]<1/.113 and obs["norm"]<1.8795 and obs["mixed"]<3.759
                                      and obs["support"]>.113 and obs["area"]>0),
            field_sha=saved["sha"],field_file=saved["file"],coef_sha=design.arrsha(before))
        results.append(data)
        emit("genuine_early_seed",**data)
        return before,data
    trials=[]
    small=(6,4);large=(12,8)
    for cut in map(float,o.cuts.split(",")):
        for flag in (0,1):
            group=[r for r in screen["rows"] if r["design"][0]==cut and r["registration_half_sector"]==flag]
            if not group:raise ValueError("No genuine earlier cap at this depth/registration")
            row=min(group,key=lambda q:q["score"])
            x,data=stage(row,small,np.zeros((small[0]-1)*(3*small[1]+2)),o.coarse_steps,"coarse")
            trials.append((data["merit"],row,x))
    for _,row,x in sorted(trials,key=lambda it:it[0])[:o.fine_count]:
        stage(row,large,design.transfer(x,small,large),o.fine_steps,"fine")
    summary=dict(schema="actual-earlier-R349-geometry-seeds-v1",donor=port.payload_sha,
        cap=reg.arc.hashfile(o.early),screen=reg.arc.hashfile(o.screen),
        source=reg.arc.hashfile(Path(__file__)),seconds=time.monotonic()-now,states=results)
    with (o.work/"early-seeds.json").open("x") as fp:json.dump(summary,fp);fp.write("\n")
    emit("early_seed_scope",seconds=summary["seconds"],states=len(results),
         geometrically_feasible=sum(r["solver_feasible"] for r in results),best=min(r["merit"] for r in results),
         frozen_target=False,complete_closed_certificate=False)

if __name__=="__main__":main()
