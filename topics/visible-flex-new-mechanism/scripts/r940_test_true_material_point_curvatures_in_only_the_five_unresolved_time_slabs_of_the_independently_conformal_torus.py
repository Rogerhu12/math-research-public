"""Test actual marked directions only in the five remaining conformal focal slabs."""
from fractions import Fraction as F
from pathlib import Path
import io,zipfile
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
from sharp_world_diameter_and_persistent_focal_points import centers
from actual_between_site_two_contacts import approx
from conformal_weighted_area import actual
from interval_material_anchors import exact_parameter,combine
from endpoint_conformal_proof import fr,at,DEN,SH
from constant_area_parallel_repair import report

def param_numeric(maps,t):
    nodes=maps['knots'];k=np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2)
    w=(t-nodes[k])/(nodes[k+1]-nodes[k]);b=maps['centers']/int(maps['denominator'])
    return (1-w[:,None])*b[k]+w[:,None]*b[k+1]

def sample(K,ts,maps,phase,y,row,a0,dir=False):
    y=np.atleast_2d(y);u=np.clip(y[:,0],0,1);h=u*u*(3-2*u)
    q=y[:,1:];t=ts[phase]+u*(ts[phase+1]-ts[phase]);b=param_numeric(maps,t)
    W=(1-h[:,None,None])*approx(K[phase],q)+h[:,None,None]*approx(K[phase+1],q)
    T=W[:,1:3];L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    raw=(W[:,3:]@N[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    k,ev=np.linalg.eigh(L@raw@L.swapaxes(1,2));x=W[:,0];bb=(b*b).sum(1)
    w=1-2*(b*x).sum(axis=1)+bb*(x*x).sum(axis=1)
    shift=2*((bb[:,None]*x-b)*N).sum(axis=1)
    acc=w[:,None]*k+shift[:,None];ii=np.abs(acc).argmax(1);ids=np.arange(len(ii))
    if dir:return (L.swapaxes(1,2)@ev)[ids,:,ii]
    factor=((1-h)**2*row[1]+2*h*(1-h)*row[3]+h*h*row[5])/a0
    return np.abs(acc[ids,ii])*np.sqrt(factor)

def box_value(K,ts,maps,phase,y,row,Dlo,A0hi):
    t=float(np.clip(ts[phase]+y[0]*(ts[phase+1]-ts[phase]),ts[phase],ts[phase+1]))
    h=(F(t)-F(float(ts[phase])))/(F(float(ts[phase+1]))-F(float(ts[phase])))
    h=h*h*(3-2*h);hh=fr(h);q=y[1:]%1.
    def at_t(order):
        a=at(K[phase],q,DEN,order);b=at(K[phase+1],q,DEN,order)
        return np.array([(1-hh)*e+hh*f for e,f in zip(a,b)],object)
    xx=at_t((0,0));T=np.stack([at_t((1,0)),at_t((0,1))]);W=np.stack([at_t((2,0)),at_t((1,1)),at_t((0,2))])
    N=np.array([T[0,(j+1)%3]*T[1,(j+2)%3]-T[0,(j+2)%3]*T[1,(j+1)%3] for j in range(3)],object)
    N=N/(N@N).sqrt()
    ray=sample(K,ts,maps,phase,y,row,float(A0hi.mid()),True)[0]
    ray/=max(abs(ray));a,b=[fr(F(float(z))) for z in ray]
    vv=a*T[0]+b*T[1];vv2=a*a*W[0]+2*a*b*W[1]+b*b*W[2]
    par=np.array([fr(q) for q in exact_parameter(maps,t)],object);ss=par@par
    weight=1-2*(par@xx)+ss*(xx@xx)
    curvature=abs(weight*(vv2@N)/(vv@vv)+2*(ss*(N@xx)-N@par))
    ar=[fr(F(float(row[k]))) for k in (1,3,5)]
    amin=((1-hh)**2*ar[0]+2*hh*(1-hh)*ar[1]+hh**2*ar[2]).lower()
    sqratio=arb(1) if t==0. else (amin/A0hi).sqrt().lower()
    val=(Dlo*curvature*sqratio/10).lower()
    return dict(time=t,coordinates=q.tolist(),ray=ray.tolist(),blend=str(h),raw_curvature=str(curvature.lower()),
                area_lower=str(amin),radius_ratio_lower=str(val))

def main():
    ctx.prec=182;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    K,ts,maps,proof=actual()
    g=np.load(p/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')
    with zipfile.ZipFile(Path('..')/'saved.zip') as parent:
        names=[n for n in parent.namelist() if Path(n).name=='remaining-full-step-focal.txt']
        if len(names)!=1:raise ValueError('missing unique focal address file in the pinned first archive')
        R=np.loadtxt(io.BytesIO(parent.read(names[0])),dtype=np.int64,ndmin=2)
    phases=np.unique(R[:,0])
    if len(R)!=29425 or phases.tolist()!=[0,1,2,327,328] or np.any(g['counts'][:,-1]):raise ArithmeticError('wrong original residual')
    tree=proof['diameter_tree'];Dlo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    A0hi=arb(proof['raw_area'][0][1]).upper()
    best=[];allrows=[]
    for phase in phases:
        phase=int(phase);row=g['area'][phase];mask=R[:,0]==phase
        ext=np.column_stack((R[mask],np.zeros((sum(mask),2),np.int64)))
        yy=centers(ext);trans=lambda a:.5-np.sin(np.arcsin(1-2*np.clip(a,0,1))/3)
        yy[:,0]=trans(yy[:,0])
        ys=np.vstack([yy,np.column_stack((np.zeros(len(yy)),yy[:,1:])),np.column_stack((np.ones(len(yy)),yy[:,1:]))])
        ranked=np.concatenate([sample(K,ts,maps,phase,u,row,float(A0hi.mid())) for u in np.array_split(ys,max(1,len(ys)//400))])
        seeds=[];sp=set()
        for i in np.argsort(-ranked):
            q=ys[i];key=(int(q[0]*6),*np.rint(q[1:]*np.array(SH)*3).astype(int))
            if key in sp:continue
            seeds.append(q);sp.add(key)
            if len(seeds)==12:break
        rec=[]
        for v in seeds:
            fn=lambda y:-float(sample(K,ts,maps,phase,y,row,float(A0hi.mid()))[0])
            fit=minimize(fn,v,method='L-BFGS-B',bounds=[(0,1),*[(max(0,y-.018),min(1,y+.018)) for y in v[1:]]],
                options=dict(maxiter=65,ftol=1.e-14,gtol=4.e-8))
            out=box_value(K,ts,maps,phase,fit.x if np.isfinite(fit.fun) and fit.fun<=fn(v) else v,row,Dlo,A0hi)
            rec.append(out);allrows.append(dict(phase=phase,**out))
            if arb(out['radius_ratio_lower'])>1:break
        high=max(rec,key=lambda x:float(arb(x['radius_ratio_lower']).mid()))
        best.append(dict(phase=phase,**high))
        print('actual curvature point from returned conformal residual',phase,high,flush=True)
    report(o,'actual_physical_point_curvatures_in_only_the_five_unresolved_conformal_torus_time_slabs.json',
           dict(true_raw_diameter_lower=str(Dlo),raw_initial_area_upper=str(A0hi),tested=len(allrows),best=best,
                all_checked=allrows,strictly_failed=[r['phase'] for r in best if arb(r['radius_ratio_lower'])>1]))
if __name__=='__main__':main()
