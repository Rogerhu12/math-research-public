"""Change the actual endpoint Gram rays, including at both marked points with their positions fixed."""
from pathlib import Path
from inspect import getsource
import json
import numpy as np
from scipy import sparse
import r940_couple_the_actual_initial_diameter_to_every_focal_and_rolling_row_and_release_the_two_principal_tangent_stretches as radius

joint=radius.joint;base=radius.base;critical=radius.critical;finite=radius.finite
ordinary_template=joint.template
BANDS={}
RAW_MARKS=4
def marked_template(q,w,k,j):
    if j<q[0].shape[1]-RAW_MARKS:
        return ordinary_template(q,w,k,j)
    slot=j-(q[0].shape[1]-RAW_MARKS);i=slot//2
    landmarks=q[6][k];rho=min(float(q[4][j]),np.linalg.norm(landmarks[0]-landmarks[1])/4)
    if rho<=0:raise ArithmeticError("the two world landmarks must be distinct")
    return base.local_field(w,landmarks[i],q[1][k,j],q[2][k,j],q[3][k,j],rho)
def pair_rays(w,h,z):
    T=w[:,:,1:3];G=T@base.transpose(T);L=base.transpose(np.linalg.inv(np.linalg.cholesky(h[:,0])))
    n=len(z);best=np.full(n,-np.inf);low=np.zeros(n,int);high=low.copy();ray=np.zeros((n,2));m=np.zeros(n);columns=np.arange(n)
    for theta in np.pi*np.arange(64)/64:
        v=L@np.array([np.cos(theta),np.sin(theta)])
        values=G[:,:,0,0]*v[:,0]**2+2*G[:,:,1,0]*v[:,0]*v[:,1]+G[:,:,1,1]*v[:,1]**2
        lo=np.argmin(values,axis=0);hi=np.argmax(values,axis=0)
        l,u=np.log(values[lo,columns]),np.log(values[hi,columns]);d=(u-l)/2;use=d>best
        best[use]=d[use];low[use]=lo[use];high[use]=hi[use];ray[use]=v[use];m[use]=((l+u)/2)[use]
    return best,low,high,ray,m
def add_columns(w,h,z,t,q,mids):
    C,A,B,N,radii,translations=radius.add_principal_columns(w,h,z,t,q,mids)
    gap,low,high,ray,mean=pair_rays(w,h,z)
    BANDS.update(phase_low=low,phase_high=high,ray=ray,gap=gap)
    selected=[i for i in base.top_sites(gap,z,10,.035) if i not in (0,1)][:8]
    sites=selected+[0,1]
    phase=[int(np.argmin(abs(t-i/(base.KNOTS-1)))) for i in range(base.KNOTS)]
    M=len(phase);new=len(sites)*2
    C1=np.empty((M,new,3));A1=np.zeros((M,new,3,3));B1=np.zeros_like(A1);N1=C1.copy()
    for k,it in enumerate(phase):
        Y=w[it,sites];T,G,n,II,_,_=base.shape(Y)
        for x,p in enumerate(sites):
            pin=T[x].T@np.linalg.inv(G[x]);S=pin@II[x]@pin.T
            tangent=ray[p]@T[x];length=np.linalg.norm(tangent);e=tangent/length;v=np.cross(n[x],e)
            stretch=np.clip(np.exp(.5*(mean[p]-2*np.log(length)))-1,-.14,.14)
            scale=np.clip(np.sqrt(np.linalg.det(h[p,0])/np.linalg.det(G[x]))/(1+stretch)-1,-.14,.14)
            for j,(direction,amplitude) in enumerate(((e,stretch),(v,scale))):
                b=2*x+j;a=amplitude*np.outer(direction,direction)
                C1[k,b]=Y[x,0];A1[k,b]=a;B1[k,b]=a@S+S@a+.5*a@S@a;N1[k,b]=n[x]
    BANDS.update(sites=sites,top_index=int(gap.argmax()),top_log=float(gap.max()),mark_logs=gap[:2].tolist())
    return (np.concatenate((C,C1),axis=1),np.concatenate((A,A1),axis=1),np.concatenate((B,B1),axis=1),np.concatenate((N,N1),axis=1),
            np.r_[radii,np.repeat([.86]*len(selected)+[.5,.5],2)],np.concatenate((translations,np.zeros_like(C1)),axis=1))
def pair_rows(w,t,q,n):
    ns=q[0].shape[1];nk=base.KNOTS;knots,frac=base.splines(t)
    keys=np.unique(np.r_[np.argsort(BANDS["gap"])[-100:],BANDS["sites"]]).astype(int)
    J=np.zeros((len(keys),n));J[:,-2]=-1
    rays=BANDS["ray"][keys];lo=BANDS["phase_low"][keys];hi=BANDS["phase_high"][keys]
    for sign,which in ((1,hi),(-1,lo)):
        for it in np.unique(which):
            at=np.flatnonzero(which==it);Y=w[it,keys[at]];v=rays[at];u=np.einsum("pi,pic->pc",v,Y[:,1:3])
            support=u/np.sum(u*u,axis=1)[:,None];k=knots[it];f=frac[it]
            for knot,a in ((k,1-f),(k+1,f)):
                if not a:continue
                for j in range(ns):
                    d=marked_template(q,Y,knot,j);dvel=np.einsum("pi,pic->pc",v,d[:,1:3])
                    J[at,knot*ns+j]+=sign*a*np.sum(dvel*support,axis=1)
                J[at,nk*ns+knot]+=sign*a
    return sparse.csr_matrix(J),-BANDS["gap"][keys],keys
def install(w,H,F,t,q,R,bank,work,ep):
    matrix,rhs=radius.install_dynamic(w,H,F,t,q,R,bank,work,ep)
    old=work.__globals__["linprog"]
    extra,b,keys=pair_rows(w,t,q,matrix.shape[1]);BANDS.update(rows=len(keys))
    def solve(c,**kw):
        kw["A_ub"]=sparse.vstack((kw["A_ub"],extra),format="csr");kw["b_ub"]=np.r_[kw["b_ub"],b]
        return old(c,**kw)
    work.__globals__["linprog"]=solve
    return matrix,rhs
def audit_ray(w,t,q,world,amps,scales):
    ns=q[0].shape[1];nc=len(amps.ravel())+len(scales)+2
    J,_,keys=pair_rows(w,t,q,nc);v=BANDS["ray"][keys];lo=BANDS["phase_low"][keys];hi=BANDS["phase_high"][keys]
    def value(alpha):
        def lognorm(it):
            W=w[it,keys,1:3]+alpha*world[it,keys,1:3]
            z=np.einsum("pi,pic->pc",v,W)
            return np.log(np.sum(z*z,axis=1))
        return .5*(lognorm(hi)-lognorm(lo))
    delta=2e-5
    finite_diff=(value(delta)-value(-delta))/(2*delta)
    error=float(np.max(abs(finite_diff-J@np.r_[amps.ravel(),scales,0.,0.])))
    zero=first=0.
    for knot,it in ((0,0),(base.KNOTS-1,len(t)-1)):
        for j in range(ns-RAW_MARKS,ns):
            row=marked_template(q,w[it,:2],knot,j)
            zero=max(zero,float(abs(row[:,0]).max()))
            first=max(first,float(abs(row[:,1:3]).max()))
    if error>1e-7 or zero>1e-13:raise ArithmeticError(("physical cross-time ray and fixed marks",error,zero))
    return dict(active_pair_rows=len(keys),finite_derivative_error=error,maximum_mark_displacement_column=zero,
                maximum_mark_tangent_response=first,largest_parent_pair_log=BANDS["top_log"],
                largest_parent_pair_material=BANDS["top_index"],two_parent_mark_logs=BANDS["mark_logs"])
def main():
    out="cross-time-physical-rays-with-released-marked-tangent-jets-on-the-actual-diameter-coupled-torus"
    parent=json.loads(base.file("parent",".json").read_text())
    if not parent["complete"]:raise ValueError("an actual completed primary exchange is required")
    folder="parent" if parent["accepted"] else "initial"
    with np.load(base.file(folder,".npz")) as f:w,h,z,t=[f[k] for k in ("final_six","final_common_two","material","phases")]
    ep=parent["endpoint_certificate"];radius.set_radius(joint.Q(ep["D0_upper"])/10)
    base.geometric_pairs=critical.critical_pairs;base.pair_grad=critical.derivative;base.template=marked_template;joint.template=marked_template
    lr,fc,o,x=base.extrema(w,h)
    evolve=radius.build_stage();scope=evolve.__globals__;scope.update(add_principal_columns=add_columns,install=install)
    original=scope["check_radius_differential"]
    def check(w,world,a,s,mag,ep,o,x):
        ans=original(w,world,a,s,mag,ep,o,x)
        ans.update(audit_ray(w,t,BANDS["full"],world,a,s));return ans
    scope["check_radius_differential"]=check
    full_install=scope["install"]
    def wrapper(w,H,F,t,q,R,bank,work,ep):BANDS["full"]=q;return full_install(w,H,F,t,q,R,bank,work,ep)
    scope["install"]=wrapper
    result=dict(complete=False,parent_accepted=parent["accepted"],accepted=0,initial=base.stats(lr,fc,o,x),history=[])
    layers={}
    def save():
        Path(out+".json").write_text(json.dumps(result,indent=2))
        if result["accepted"]:
            tmp=Path(out+".partial.npz");np.savez_compressed(tmp,final_six=w,final_common_two=h,material=z,phases=t,**layers);tmp.replace(out+".npz")
    for j in range(2):
        trace,win=evolve(w,h,z,t,joint.data(ep),lr,fc,o,x)
        result["history"].append(dict(trace=trace,selected=None))
        if win is None:save();break
        rec,w,h,lr,fc,o,x,aux=win;ep=rec["endpoint_certificate"]
        for k,v in aux.items():layers["stage_"+str(j)+"_"+k]=v
        result["history"][-1]["selected"]=rec;result["accepted"]+=1;save()
    result.update(complete=True,final=base.stats(lr,fc,o,x),endpoint_certificate=ep);save()
    gap,lo,hi,_,_=pair_rays(w,h,z);k=int(gap.argmax())
    result["independent_post_pair_price"]=dict(material=k,phase=[float(t[lo[k]]),float(t[hi[k]])],log_floor=float(gap[k]),
        ordinary_relative_floor=float(np.tanh(gap[k])),two_mark_log_floor=gap[:2].tolist())
    Path(out+".json").write_text(json.dumps(result,indent=2))
    print("RETURNED RELEASED-MARK AND CROSS-TIME WORLD",result["accepted"],result["final"],result["independent_post_pair_price"],flush=True)
if __name__=="__main__":
    main()
