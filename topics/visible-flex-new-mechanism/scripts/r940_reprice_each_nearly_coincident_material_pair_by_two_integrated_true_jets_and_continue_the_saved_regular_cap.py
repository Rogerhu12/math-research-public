"""Stable four signed rolling estimates for two near material stations, then continue the saved real cap."""
from pathlib import Path
import json,time
import numpy as np
from scipy.spatial import cKDTree
import r940_move_the_current_registered_disk_with_covariant_local_world_and_coordinate_responses_at_its_actual_spectral_and_focal_feet as loc
native=loc.native;prev=loc.prev;parent=loc.parent;old=loc.old;repair=loc.repair
OUT="actual-regular-cap-after-resolving-nearly-coincident-signed-ball-feet"
def short_rows(w,x,s0,u0,s1,u1,count=10):
    ds=s1-s0;du=np.arctan2(np.sin(u1-u0),np.cos(u1-u0));ell=np.hypot(ds,du)
    # Repeated representatives of precisely the same chart point do not describe distinct contact feet.
    ok=(ell>0);out=np.zeros((len(s0),4));i=np.flatnonzero(ok)
    if not len(i):return out
    e=ds[i]/ell[i];f=du[i]/ell[i];a=s0[i];b=u0[i];dd=ell[i]
    vals=loc.reference(w,x,np.r_[a,s1[i]],np.r_[b,u1[i]])
    _,n,_,_=old.shoulder.prices(vals[None]);n=n[0];n0=n[:len(i)];n1=n[len(i):]
    q,weights=np.polynomial.legendre.leggauss(count);E=np.zeros((len(i),3));DN=E.copy();P=np.zeros(len(i));Q=P.copy()
    for t,m in zip((q+1)/2,weights/2):
        X=loc.reference(w,x,a+dd*e*t,b+dd*f*t)
        _,nn,_,_=old.shoulder.prices(X[None]);nn=nn[0];xs=X[:,1];xu=X[:,2]
        vv=xs*e[:,None]+xu*f[:,None]
        vss=X[:,3]*e[:,None]+X[:,4]*f[:,None];vsu=X[:,4]*e[:,None]+X[:,5]*f[:,None]
        acc=vss*e[:,None]+vsu*f[:,None]
        # shoulder.prices orients by Fu cross Fs; differentiate its exact normalization in the same coordinates.
        raw=np.cross(vsu,xs)+np.cross(xu,vss)
        dN=(raw-np.sum(raw*nn,axis=1)[:,None]*nn)/np.linalg.norm(np.cross(xu,xs),axis=1)[:,None]
        E+=m*vv;DN+=m*dN
        P+=m*(1-t)*np.sum(acc*n0,axis=1);Q-=m*t*np.sum(acc*n1,axis=1)
    ee=np.sum(E*E,axis=1);dn=np.sum(DN*DN,axis=1)
    if min(ee)<=0:raise ArithmeticError("a short material arc lost immersion")
    bq=P+Q;h=np.hypot(bq,np.sqrt(ee*dn))
    out[i]=1.01*np.stack((2*abs(P),2*abs(Q),h+bq,h-bq),axis=1)/ee[:,None]
    return out

class Geometry(parent.WorldGeometry):
    def __init__(self,w,sh,n):
        super().__init__(w,sh,n);self.x=None
    def values(self,x):
        self.x=x;return super().values(x)
    def balls(self):
        v,g,n,k=self.current;ids=self.coarse;a=v[ids,0];N=n[ids];s=self.ss[ids];u=self.uu[ids]
        delta=3.e-4
        # Hash the periodic coordinate as (cos u,sin u). The exact angular test follows removal from the tree.
        points=np.column_stack((s,np.cos(u),np.sin(u)));near=cKDTree(points).query_pairs(delta,output_type="ndarray")
        ans=np.zeros(4);saved=0;rawpeak=0.;maxdiff=0.;mins=None
        for j in range(0,len(a),60):
            end=min(j+60,len(a));ia=np.arange(j,end);d=a[None]-a[ia,None];dsq=np.sum(d*d,axis=2)
            P=np.einsum("ija,ia->ij",d,N[ia]);Q=np.einsum("ija,ja->ij",d,N)
            dd=N[ia,None]-N[None];dnn=np.sum(dd*dd,axis=2);rr=np.hypot(P+Q,np.sqrt(dsq*dnn))
            denominator=np.maximum(dsq,1.e-28)
            val=1.01*np.stack((2*abs(P),2*abs(Q),rr+P+Q,rr-P-Q),axis=2)/denominator[:,:,None]
            val[np.arange(end-j),ia,:]=0.
            for z in (near,near[:,::-1]):
                take=z[(z[:,0]>=j)&(z[:,0]<end)]
                if len(take):
                    where=val[take[:,0]-j,take[:,1]];h=float(np.max(where))
                    if h>rawpeak:
                        x,y=np.unravel_index(np.argmax(where),where.shape);a0,b0=take[x];rawpeak=h
                        mins=[float(s[a0]),float(u[a0]),float(s[b0]),float(u[b0]),int(y)]
                    val[take[:,0]-j,take[:,1]]=0.
            ans=np.maximum(ans,np.max(val,axis=(0,1)))
        for j in range(0,len(near),250):
            z=near[j:j+250];i=z[:,0];k=z[:,1]
            A=short_rows(self.W,self.x,s[i],u[i],s[k],u[k],8)
            B=short_rows(self.W,self.x,s[i],u[i],s[k],u[k],12)
            maxdiff=max(maxdiff,float(np.max(abs(A-B))));ans=np.maximum(ans,np.max(np.maximum(A,B),axis=0));saved+=len(i)
        if maxdiff>2.e-6:raise ArithmeticError(("near-pair quadrature discrepancy",maxdiff))
        self.near=dict(pairs=int(saved),replaced_raw_peak=rawpeak,worst_raw_feet=mins,g8_g12_max=maxdiff,
                       whole_top_top_signed=ans.tolist(),near_parameter_cut=delta)
        flip=np.array([1.,-1.,1.]);vals=[float(max(ans))]
        for b,m in ((a*flip,N*flip),(self.fixed,self.fixed_n),(self.fixed*flip,self.fixed_n*flip)):
            vals.append(float(max(old.shoulder.sampled_balls(a,N,b,m,False)["ratios"])))
        return vals

def load_parent():
    b,sh,rad=old.load_world()
    [f]=list(Path("latest").rglob(loc.OUT+".npz"))
    with np.load(f) as z:
        a=z["base_parent"];c=z["base_centers"];sw=prev.AugmentedWorld(parent.DiskPolynomials(parent.Half(repair.Augmented(b,c),a)),z["centers"])
        regions=[(v[:2],v[2:6].reshape(2,2),v[6]) for v in z["regions"]]
        w=loc.LocalWorld(sw,z["reference_world"],regions)
        return w,sh,native.Target(rad,z["previous_radial"],w.S),z["world"],z["material"],z["target"],regions,{k:z[k].copy() for k in z.files}

def main():
    start=time.perf_counter();w,sh,H,x,q,h,reg,data=load_parent()
    d=loc.LocalEvaluation(w,H,57,104,reg);v=loc.LocalEvaluation(w,H,89,152,reg)
    gs=[Geometry(w,sh,n) for n in (169,239)]
    s,u,k=loc.discover(gs[-1],x)
    for g in gs:loc.append_stations(g,s,u)
    initial=v.evaluate(x,q,h);hist=[];first=repair.dense_values(gs,x,True)
    for it in range(9):
        dm,vm,kk,gg=loc.true_pricing(d,v,gs,x,q,h)
        dr,message=native.direction(d,gs[-1],x,q,h,True)
        if dr is None:hist.append(dict(status=message));break
        dx,dq,dh,pred=dr;trials=[];ok=False
        for j in range(12):
            alpha=2.**-j;X=x+alpha*dx;Q=q+alpha*dq;HH=h+alpha*dh
            try:m,va,K,G=loc.true_pricing(d,v,gs,X,Q,HH)
            except (ValueError,np.linalg.LinAlgError):continue
            ok=(m["log_peak"]<dm["log_peak"]-1e-7 and va["log_peak"]<vm["log_peak"]-1e-7 and min(m["minimum_chart_det"],va["minimum_chart_det"])>.045 and
                max(abs(z) for z in K.values())<.963/1.01**2 and max(z["centered_diameter"] for z in G)<10.0985 and max(z["focal"] for z in G)<.9998)
            pk=None;near=[]
            if ok:
                s,u,k=loc.discover(gs[-1],X);pk=float(max(k));ok=pk<.9999
                for g in gs:loc.append_stations(g,s,u)
            if ok:
                G=repair.dense_values(gs,X,True);near=[g.near for g in gs]
                ok=max(max(z["balls"]) for z in G)<1
            trials.append(dict(alpha=alpha,metric=va,geometry=G,near=near,peak_focal=pk,accepted=bool(ok)))
            if ok:x,q,h=X,Q,HH;break
        hist.append(dict(predicted=pred,trials=trials,accepted=bool(ok)))
        print("ACTUAL FULL GRAM AND PAID NEAR TWO-FOOT EXCHANGE",json.dumps(hist[-1]),flush=True)
        if not ok:break
    f=loc.LocalEvaluation(w,H,127,216,reg);final=f.evaluate(x,q,h)
    g=Geometry(w,sh,287);s,u,k=loc.discover(g,x,21);loc.append_stations(g,s,u)
    s,u,k=loc.discover(g,x,21);loc.append_stations(g,s,u);geo=g.values(x);geo["balls"]=g.balls()
    report=dict(initial=initial,initial_geometry=first,history=hist,final=final,held=v.evaluate(x,q,h),geometry=geo,near=g.near,curvature=H.curvature(h)[0],seconds=time.perf_counter()-start)
    data.update(world=x,material=q,target=h);np.savez_compressed(OUT+".npz",**data);Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False))
    print("COMPLETE NEW NATIVE HARMONIC CAP WITH STABLE NEAR FEET",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
