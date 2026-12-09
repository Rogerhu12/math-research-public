"""Direct physical Fermi transport and its covariant shape derivative on the corrected embedded cap."""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import lsq_linear
import r940_attach_the_new_exact_intrinsically_rotational_circle_data_to_both_sides_of_the_actual_seventy_fifth_gamma20_world as edge
OUT="actual-complete-rim-fermi-rays-and-covariant-shape-response"

def prepare():
    w,H,x,q0,q1,q,h,reg=edge.restore()
    [f]=list(Path("actual-optimized").rglob("*.npz"));[j]=list(Path("actual-optimized").rglob("*.json"))
    with np.load(f) as z:
        controls=z["actual_clamped_quintic_fields"];x=z["full_physical_coefficients"];q=z["material"];h=z["radial"];K=Fraction(str(z["exact_rim_K"]))
    w=edge.fit.ActualWorld(w.prior,controls);curve=edge.actual_rim();jet=edge.exact.Edge(curve,K)
    clk=edge.Clock(curve);jet.clock=clk;w.C=edge.Corrected(w.C,jet);sh,cfg=edge.sleeve();sh=edge.Corrected(sh,jet,sh.S);sh.metric_cfg=cfg
    return w,x,H,q0,q1,q,h,reg,json.loads(j.read_text()),clk,K,sh,jet

def rhs(s,Y,w,x,names,want=False):
    n=len(Y);u=Y[:,0];m=Y[:,1];ns=len(names);th=np.mod(u,2*np.pi);ss=np.full(n,s)
    basis=w.fields(ss,th);F=w.C.field(ss,th)+basis@x
    V=basis[:,:,:,names];E=F[:,1:3];G=E@E.swapaxes(1,2)
    fs,fu=E[:,0],E[:,1];N=np.cross(fs,fu);ar=np.linalg.norm(N,axis=1);N/=ar[:,None]
    T=fs+m[:,None]*fu;v=np.linalg.norm(T,axis=1);T/=v[:,None];U=np.cross(N,T)
    B=F[:,3:6];II=np.einsum("nij,nj->ni",B,N);K=(II[:,0]*II[:,2]-II[:,1]**2)/(ar*ar)
    acc=B[:,0]+2*m[:,None]*B[:,1]+m[:,None]**2*B[:,2]
    cov=np.linalg.solve(G,np.einsum("nij,nj->ni",E,acc)[...,None])[:,:,0]
    uc=np.linalg.solve(G,np.einsum("nij,nj->ni",E,U)[...,None])[:,:,0]
    dy=np.zeros_like(Y);dy[:,0]=m;dy[:,1]=m*cov[:,0]-cov[:,1];dy[:,2]=v;dy[:,3]=v*Y[:,4];dy[:,4]=-v*K*Y[:,3]
    # All differentiation of the world itself ends at its second spatial derivatives.
    def vec(Z,A):return np.einsum("nik,ni->nk",Z,A)
    TT=(V[:,1]+m[:,None,None]*V[:,2])/v[:,None,None]
    UU=uc[:,0,None,None]*V[:,1]+uc[:,1,None,None]*V[:,2]
    HT=vec(TT,T);HU=vec(UU,U)
    Z=V[:,3]+2*m[:,None,None]*V[:,4]+m[:,None,None]**2*V[:,5]-cov[:,0,None,None]*V[:,1]-cov[:,1,None,None]*V[:,2]
    kn=II[:,0]+2*m*II[:,1]+m*m*II[:,2]
    force=(vec(Z,U)+kn[:,None]*vec(UU,N))/(v*v)[:,None]
    dy[:,5:5+ns]=-v[:,None]*HT;dy[:,5+ns:5+2*ns]=v[:,None]*Y[:,5+2*ns:]
    dy[:,5+2*ns:]=-v[:,None]*(K[:,None]*Y[:,5+ns:5+2*ns]+force)
    if want:return dy,HU,v,ar
    return dy

def shoot(w,x,names,n,steps):
    u=np.arange(n)*2*np.pi/n;ns=len(names);Y=np.zeros((n,5+3*ns));Y[:,0]=u;Y[:,3]=1;Y[:,4]=-float(edge.exact.KG)
    y=[];world=[];hist=[];d=w.S*.973/steps;saved_stop="reached prescribed regular-pole interface"
    speed0=None
    for i in range(steps+1):
        s=i*d
        k1,load,v,ar=rhs(s,Y,w,x,names,True)
        if i==0:speed0=ar/v
        if not np.all(np.isfinite(k1)) or max(v)>12 or np.max(abs(Y[:,1]))>14:
            saved_stop="first loss of the inward native-radius graph guard";break
        if min(Y[:,3])<.06:
            saved_stop="Jacobi separation reached the retained pre-focal threshold";break
        y.append(Y.copy());world.append(load);hist.append([s,min(Y[:,2]),max(Y[:,2]),min(Y[:,3]),max(Y[:,3]),max(v)])
        if i==steps:break
        k2=rhs(s+d/2,Y+d/2*k1,w,x,names);k3=rhs(s+d/2,Y+d/2*k2,w,x,names);k4=rhs(s+d,Y+d*k3,w,x,names)
        Y=Y+d*(k1+2*k2+2*k3+k4)/6
    if len(y)<5:raise ArithmeticError(("too few complete regular Fermi levels",saved_stop,hist))
    return np.array(y),np.array(world),np.array(hist),speed0,saved_stop

def price(series,load,ring,v0,levels=None):
    # Compare all angles at the same true traveled arclength, rather than at equal native radius.
    n=series.shape[1];k=load.shape[-1];safe=np.min(series[-1,:,2])*.991
    if levels is None:levels=np.linspace(0,safe,51)
    if levels[-1]>safe:raise ArithmeticError(("changed rays end before the requested common arc",safe,levels[-1]))
    field=np.empty((len(levels),n,4+3*k))
    for j in range(n):
        y=series[:,j]
        if np.min(np.diff(y[:,2]))<=0:raise ArithmeticError("nonmonotonic true arclength")
        trace=np.column_stack((y[:,3],y[:,4],y[:,0],ring[:,0],y[:,5:5+2*k],load[:,j]))
        field[:,j]=PchipInterpolator(y[:,2],trace,axis=0)(levels)
    J,Jt=field[:,:,0],field[:,:,1];sg=np.log(J)
    w=v0/v0.sum();center=lambda a:a-np.einsum("j,ij...->i...",w,a)[:,None]
    corr=center(sg)
    C=field[:,:,4+k:4+2*k];f=np.fft.rfft(C,axis=1);freq=np.arange(f.shape[1]);freq[-1]=0
    up=np.fft.irfft(f*(1j*freq)[None,:,None],n=n,axis=1)/v0[None,:,None]
    raw=field[:,:,4+2*k:]+(up+Jt[:,:,None]*field[:,:,4:4+k])/J[:,:,None]
    jac=center(raw)
    extremes=sg.max(axis=1)-sg.min(axis=1)
    return levels,corr,jac,sg,dict(common_true_arc=float(levels[-1]),max_jacobi_log_spread=float(max(extremes)),
      rms_centered_log_J=float(np.sqrt(np.mean(corr**2))),last_normalized_ring_range=[float(J[-1].min()),float(J[-1].max())],
      interior_five_equal_arclength_spreads=extremes[[round(x*(len(extremes)-1)) for x in (.15,.3,.5,.7,.9)]].tolist())
def run():
    start=time.perf_counter();w,x,H,q0,q1,q,h,reg,parent,clk,K,shoulder,jet=prepare()
    nold=len(x);names=np.arange(nold-len(w.z)+5,nold);names=names[np.linspace(0,len(names)-1,min(27,len(names))).astype(int)]
    ys,ls,hs,v,reason=shoot(w,x,names,96,83);t,c,J,logJ,base=price(ys,ls,hs,v)
    receipt=dict(parent_receipt=48368042985,base=base,complete_ray_termination=reason,base_last_native_s=float(hs[-1,0]),
         regular_material_control_indices=names.tolist())
    Path(OUT+".json").write_text(json.dumps(receipt,separators=(",",":")));print("ACTUAL RIM FERMI BASE",receipt,flush=True)
    # A nonzero actual spatial shape ray tests the connection force and both boundary initial data.
    rng=np.random.default_rng(760157);ray=rng.normal(size=len(names));ray/=np.linalg.norm(ray)
    dx=np.zeros_like(x);dx[names]=ray;eta=7.e-5;tt=t[:max(6,int(.69*len(t)))]
    values=[]
    for s in (-1,1):
        yy,ll,hh,vv,_=shoot(w,x+s*eta*dx,names[:0],96,83)
        values.append(price(yy,ll,hh,vv,tt)[1])
    approx=(values[1]-values[0])/(2*eta);pred=J[:len(tt)]@ray
    inner=slice(2,-2);rel=float(np.linalg.norm((pred-approx)[inner])/(np.linalg.norm(approx[inner])+1.e-14))
    record=dict(max_abs=float(np.max(abs(approx[inner]-pred[inner]))),relative_l2=rel,eta=eta)
    receipt["physical_ray_linearization"]=record
    Path(OUT+".json").write_text(json.dumps(receipt,separators=(",",":")));print("TRUE FERMI COVARIANT SHAPE TEST",record,flush=True)
    # Use the accepted endpoint only. Even a rejected trial carries its own full physical and material prices.
    work=t[:max(7,int(.8*len(t)))];active=J[:len(work)];cc=c[:len(work)]
    W=np.sqrt(np.maximum(.05,np.max(abs(cc),axis=1)/max(.001,max(abs(cc).ravel()))))
    AA=(active*W[:,None,None]).reshape(-1,len(names));bb=(-cc*W[:,None]).ravel()
    AA=np.vstack((AA,.005*np.linalg.norm(AA,axis=0)*np.eye(len(names))));bb=np.r_[bb,np.zeros(len(names))]
    sol=lsq_linear(AA,bb,bounds=(-.018,.018),max_iter=250);delta=sol.x
    trial=[];answer=x.copy();shear=edge.fit.prior.parent.Shears()
    check=edge.fit.current.Evaluator(w,H,reg,q0,q1,shear,143,236,False);old=edge.gram_price(check,x,q,h,clk,K)
    held,heldl,heldh,heldv,endreason=shoot(w,x,names[:0],152,137)
    held0=price(held,heldl,heldh,heldv,work)[4];receipt["independent_base"]=held0
    for a in (1.,.5,.25,.125):
        X=x.copy();X[names]+=a*delta
        yy,ll,hh,vv,why=shoot(w,X,names[:0],96,83);now=price(yy,ll,hh,vv,work)[4]
        row=dict(scale=a,work=now,terminal=why);trial.append(row)
        cmp=edge.gram_price(check,X,q,h,clk,K);row["complete_fixed_chart_and_target"]=cmp
        if (now["rms_centered_log_J"]>=float(np.sqrt(np.mean(cc**2))) or
            cmp["max_abs_log"]>old["max_abs_log"]+.00005):continue
        yy,ll,hh,vv,why=shoot(w,X,names[:0],152,137);ih=price(yy,ll,hh,vv,work)[4];row["independent_fermi"]=ih
        if ih["rms_centered_log_J"]>=held0["rms_centered_log_J"]-1e-7:continue
        g=edge.two_geometry(w,X,shoulder,jet);row["actual_geometry"]=g
        bank=edge.fit.latest.Bank(w,X);edge.fit.physical.radial_bank(bank,w,X);edge.fit.whole_axes(bank,w,X)
        peak=edge.fit.latest.pointscore(bank.F);nodes=edge.fit.latest.feet(bank.s,bank.u,peak,100)
        ss,uu,pk=edge.fit.latest.refine(w,X,bank.s[nodes],bank.u[nodes],14)
        row["complete_axis_and_refined_focal"]=float(max(np.max(pk),np.max(peak)))
        row["refined_worst_native_s_u"]=[float(ss[np.argmax(pk)]),float(uu[np.argmax(pk)])]
        if row["complete_axis_and_refined_focal"]>=.99965:continue
        if max(g["cap"]["max_focal"],g["negative"]["max_focal"],max(g["four_sampled_ball_ratios"]))>=.99965 or g["sampled_centered_diameter"]>=10.09991:continue
        row["accepted"]=True;answer=X;break
    receipt.update(trials=trial,independent_termination=endreason,old_registered_peak=old,accepted_shape_steps=int(np.any(answer!=x)),elapsed=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",parent=x,selected_world=answer,physical_column_indices=names,proposal=delta,
        common_arclength=t,base_log_jacobi=logJ,covariant_relative_world_columns=J,whole_base_shape_ray_positions=ys[:,:,:5],native_summary=hs)
    Path(OUT+".json").write_text(json.dumps(receipt,separators=(",",":"),allow_nan=False))
    print("TRUE RIM FERMI SHAPE AND ENTIRE PHYSICAL CHECK",json.dumps(receipt,separators=(",",":")),flush=True)
if __name__=="__main__":run()
