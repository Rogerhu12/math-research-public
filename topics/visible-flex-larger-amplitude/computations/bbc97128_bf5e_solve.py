"""Reproduce the original non-axisymmetric shoulder before one measured radius-of-turning continuation."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import least_squares
from bbc97128_bf5e_original import Original,CUT,FIELD
from bbc97128_bf5e_relative import Relative
from bbc97128_hopf_solve import fixed

def emit(**kw):print(json.dumps(kw),flush=True)
def prepare(g,nr,N,h,lam):
    S=np.unique(np.r_[np.linspace(0,CUT,nr+1),g.g.kn[g.g.kn<CUT]])
    S=S[np.r_[True,np.diff(S)>1.e-12]]
    nodes=np.sort(np.r_[S,(S[:-1]+S[1:])/2])
    met,raw,allX,allF,oldjet,stats=g.develop(nodes,N,h)
    emit(original_true_6955=stats)
    if abs(stats['waist_gap']-.2997712007881934)>3.e-6 or abs(met[-1,0]-.615612741709189)>5.e-11:
        raise ArithmeticError('original free waist or physical cut not reproduced')
    if stats['actual_Gram']>.001:raise ArithmeticError('mother readback unresolved at this angular resolution')
    raw=raw[::2];r,rp,K=met[::2].T;X=allX[::2];F=allF[::2]
    # Compute the intrinsic conformal coordinate by a separate high-order quadrature.
    v,w=np.polynomial.legendre.leggauss(8);y=[0.]
    for a,b in zip(S[:-1],S[1:]):
        pts=(a+b+(b-a)*v)/2
        y.append(y[-1]+(b-a)/2*sum(ww/g.g.at(t)[0] for ww,t in zip(w,pts)))
    a,b,c=raw.transpose(1,0,2);base=np.stack(((a+c)/2,(a-c)/2,b))
    X0,F0,k=g.waist(N,lam);X1,_,ks=g.waist(N,1.);gap=abs(X0[0,2])-abs(X0[N//4,1])
    strong=abs(X1[0,2])-abs(X1[N//4,1]);expected=(1-lam)*stats['waist_gap']+lam*strong
    if abs(strong-.6204259567)>2.e-6 or abs(gap-expected)>2.e-7:raise ArithmeticError('orientation or turning-radius mix changed the true waist')
    true_II=np.stack((0*k,0*k,k)) if lam else raw[0].copy()
    change=true_II-raw[0]
    taper=(1-S/CUT)**2*np.exp(-(S/.45)**2)
    diff=np.stack((taper[:,None]*(change[0]+change[2])/2,taper[:,None]*(change[0]-change[2])/2,taper[:,None]*change[1]))
    data=dict(t=S/CUT,s=S,y=np.array(y),r=r,rprime=rp,K=K,X0=X0,F0=F0,II0=true_II,capII=raw[-1],
              capX=X[-1],capF=F[-1],baseX=X,baseF=F,midF=allF[1::2],max_radial_Gauss_FD_change=0.)
    delta=dict(data,H=diff[0],d=diff[1],b=diff[2],II0=change,capII=np.zeros_like(change))
    data.update(H=base[0]+diff[0],d=base[1]+diff[1],b=base[2]+diff[2])
    emit(stroke=lam,actual_waist_gap=gap,linear_gap_prediction=expected,strong_waist_gap=strong,
         curvature_range=[float(k.min()),float(k.max())],strong_range=[float(ks.min()),float(ks.max())])
    return data,delta,base,oldjet
def real(g,data,base,oldjet,field,lam,step):
    H,d,b=field-base;dg=np.stack((H+d,b,H-d),axis=1)
    _,_,_,F,jet,stats=g.develop(data['s'],len(dg[0,0]),step,lam,dg)
    L=jet[0]-jet[0].mean(0);R=oldjet[0]-oldjet[0].mean(0);r=data['r'][-1]
    cov=L.T@R+r*r*np.einsum('nij,nkj->ik',F[-1],data['capF'])
    U,_,V=np.linalg.svd(cov);U[:,-1]*=np.linalg.det(U@V);Q=U@V
    shift=jet[0].mean(0)-oldjet[0].mean(0)@Q.T
    val=jet-oldjet@Q.T;val[0]-=shift
    gval=field[0]**2-field[1]**2-field[2]**2-data['K'][:,None]
    stats.update(one_rigid_original_cut_six_jets=np.max(np.linalg.norm(val,axis=2),axis=1).tolist(),
                 connection_Gauss_max=float(np.max(abs(gval))),connection_Gauss_rms=float(np.sqrt(np.mean(gval*gval))),
                 cut_difference_II=float(np.max(abs(np.stack((field[0,-1]+field[1,-1],field[2,-1],field[0,-1]-field[1,-1]))-data['capII']))))
    return stats
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['solve','check']);p.add_argument('field');p.add_argument('joint')
    p.add_argument('support');p.add_argument('fixed');p.add_argument('output');p.add_argument('--nu',type=int,default=192)
    p.add_argument('--nr',type=int,default=88);p.add_argument('--step',type=float,default=.00085);p.add_argument('--stroke',type=float,default=1/16)
    p.add_argument('--evaluations',type=int,default=15);z=p.parse_args();g=Original(z.field,z.joint,z.support,z.fixed)
    D,delta,base,jet=prepare(g,z.nr,z.nu,z.step,z.stroke)
    if z.mode=='check':
        with np.load(z.output,allow_pickle=False) as state:
            if float(state['stroke'])!=z.stroke or str(state['source'])!=FIELD:raise ValueError('incorrect physical continuation')
            for project in (False,True):
                H,d,b,m=fixed(delta,state,project);f=base+np.stack((H,d,b))
                emit(check_type=('project_full_tail' if project else 'saved_finite'),delta_end_moment=m,
                     measured_world=real(g,D,base,jet,f,z.stroke,z.step))
        return
    model=Relative(D,delta,base,14,9);x=np.zeros(model.n);eps=.00001
    direction=.01*np.sin(.17+np.arange(model.n));v=(model.world(x+eps*direction)-model.world(x-eps*direction))/(2*eps)
    err=float(np.max(abs(v-model.world(x,True)@direction)))
    if err>1.e-5:raise ArithmeticError('actual relative spatial Jacobian '+str(err))
    emit(relative_world_jacobian_test=err,parameters=model.n,initial=real(g,D,base,jet,np.asarray(model.fields(x)),z.stroke,z.step))
    fit=least_squares(model.residual,x,jac=lambda x:model.residual(x,True),x_scale='jac',max_nfev=z.evaluations,ftol=1.e-11,gtol=1.e-11,xtol=1.e-11)
    field=np.asarray(model.fields(fit.x));C=np.fft.rfft(field[0]-base[0],axis=1).real/z.nu;C[:,1::2]=0.;C[:,-1]=0.
    np.savez_compressed(z.output,t=D['t'],Hcos=C,coefficients=fit.x,source=FIELD,stroke=z.stroke)
    emit(final=real(g,D,base,jet,field,z.stroke,z.step),evaluations=fit.nfev,cost=float(fit.cost),
         residual_gradient=float(max(abs(fit.grad))),moments=model.diagnostics(fit.x),
         correction_sha256=hashlib.sha256(Path(z.output).read_bytes()).hexdigest())
if __name__=='__main__':main()
