"""Compose two globally monotone material shears with a frozen chart, and move the full physical cap and radial metric."""
from pathlib import Path
import time,json
import numpy as np
from fractions import Fraction as Fr
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r940_price_a_true_six_jet_ray_on_every_canonical_material_cell_and_repair_the_actual_twenty_seventh_cap_before_further_metric_steps as latest
short=latest.short;local=latest.loc;native=latest.native;repair=latest.repair
OUT="actual-new-cap-physical-world-and-two-clamped-cartesian-shears"
def ds(a):return np.swapaxes(a,-1,-2)
class Shears:
    def __init__(self,m=14):
        self.m=m;self.k=m//2;self.n=self.k*self.k
        knots=np.r_[np.full(4,-1.),np.asarray([(2*j-(m-3))/(m-3) for j in range(1,m-3)]),np.ones(4)]
        self.B=BSpline(knots,np.eye(m),3);self.dx=3/(knots[4:m+3]-knots[1:m])
    def univariate(self,x,parity):
        z=[self.B(x,k) for k in (0,1,2)]
        return [a[:,:self.k]+parity*a[:,::-1][:,:self.k] for a in z]
    def basis(self,p,axis,second):
        x=p[:,0];y=p[:,1];X=self.univariate(x,(-1 if axis==0 else 1));Y=self.univariate(y,(1 if axis==0 else -1))
        def T(i,j):return np.einsum("ni,nj->nij",X[i],Y[j]).reshape(-1,self.n)
        b=T(0,0);bx=T(1,0);by=T(0,1);t=1-x*x-y*y
        g=t**3;gx=-6*x*t**2;gy=-6*y*t**2
        val=g[:,None]*b;fx=g[:,None]*bx+gx[:,None]*b;fy=g[:,None]*by+gy[:,None]*b
        if not second:return val,fx,fy
        xx=g[:,None]*T(2,0)+2*gx[:,None]*bx+(-6*t**2+24*x*x*t)[:,None]*b
        xy=g[:,None]*T(1,1)+gx[:,None]*by+gy[:,None]*bx+(24*x*y*t)[:,None]*b
        return val,fx,fy,xx,xy
    def positive(self,q):
        ans=[]
        for axis,flat in enumerate(np.split(q,2)):
            a=flat.reshape(self.k,self.k);a=np.concatenate((a,(-1 if axis==1 else 1)*a[:,::-1]),axis=1)
            a=np.concatenate((a,(-1 if axis==0 else 1)*a[::-1]),axis=0)
            d=np.diff(a,axis=axis)*(self.dx[:,None] if axis==0 else self.dx[None,:])
            ans.append(float(1-np.max(abs(d))-1.72*np.max(abs(a))))
        return ans
    def directed_lower(self,q):
        knots=[Fr(float(y)) for y in self.B.t];ans=[]
        for axis,flat in enumerate(np.split(q,2)):
            a=np.asarray([Fr(float(y)) for y in flat],dtype=object).reshape(self.k,self.k)
            a=np.concatenate((a,(-1 if axis==1 else 1)*a[:,::-1]),axis=1)
            a=np.concatenate((a,(-1 if axis==0 else 1)*a[::-1]),axis=0)
            if axis:a=a.T
            d=max(3*abs(a[i+1,j]-a[i,j])/(knots[i+4]-knots[i+1]) for i in range(self.m-1) for j in range(self.m))
            ans.append(1-d-Fr(43,25)*max(abs(y) for y in a.ravel()))
        if min(ans)<=0:raise ArithmeticError("full closed disk fails the certified shear condition")
        return [str(v) for v in ans]
    def maps(self,p,q,column=False):
        k=self.n;f,fx,fy=self.basis(p,0,False);a=q[:k];b=q[k:]
        xx=p[:,0]+f@a;pp=np.column_stack((xx,p[:,1]));X=np.stack((1+fx@a,fy@a),axis=1)
        ww=self.basis(pp,1,column);h,hx,hy=ww[:3];Hs=hx@b;Ht=hy@b
        Q=pp.copy();Q[:,1]+=h@b;D=np.empty((len(p),2,2));D[:,:,0]=X;D[:,:,1]=X*Hs[:,None];D[:,1,1]+=1+Ht
        if not column:return Q,D
        hxx=ww[3]@b;hxy=ww[4]@b;Hc=X*hxx[:,None];Hc[:,1]+=hxy
        v=np.zeros((len(p),2,2*k));dv=np.zeros((len(p),2,2,2*k))
        v[:,0,:k]=f;v[:,1,:k]=Hs[:,None]*f;v[:,1,k:]=h
        db=np.stack((fx,fy),axis=1)
        dv[:,:,0,:k]=db;dv[:,:,1,:k]=Hs[:,None,None]*db+Hc[:,:,None]*f[:,None,:]
        dv[:,:,1,k:]=X[:,:,None]*hx[:,None,:];dv[:,1,1,k:]+=hy
        return Q,D,v,dv
class Evaluation:
    def __init__(self,w,target,reg,q0,shear,n,m,columns):
        start=local.LocalEvaluation(w,target,n,m,reg)
        self.w=w;self.target=target;self.shear=shear;self.columns=columns;self.r=start.r;self.u=start.u
        self.anchor=start.X+start.cB[:,0]@q0;self.grad=start.U+start.cB[:,1:]@q0
        self.dP=start.dP;self.P=start.P;self.cB=None
    def evaluate(self,x,q,h,build=False):
        P=self.P+self.dP@x;vals=[];dvals=[];Bs=[];DD=[];need=self.columns and build
        for m in range(0,len(P),600):
            sl=slice(m,m+600);v=self.shear.maps(self.anchor[sl],q,need);vals.append(v[0]);dvals.append(self.grad[sl]@v[1])
            if need:
                Bs.append(v[2]);DD.append(np.einsum("nij,njak->niak",self.grad[sl],v[3]))
        Q=np.vstack(vals);D=np.concatenate(dvals);z=native.dot(Q,Q)
        if z.max()>1.000000001 or np.linalg.det(D).min()<=.002 or min(z)<=0:raise ValueError("invalid composed disk")
        aa,bb,ap,bp=self.target.read(np.minimum(z,1.),h,False);A=np.exp(aa);B=np.exp(bb);e=Q/np.sqrt(z)[:,None]
        S=B[:,None,None]*np.eye(2)+B[:,None,None]*np.expm1(aa-bb)[:,None,None]*native.outer(e,e)
        H=D@S@ds(D);G=P@ds(P);L=np.linalg.inv(np.linalg.cholesky(H));ev,v=np.linalg.eigh(native.herm(L@G@ds(L)))
        self.data=(P,Q,D,z,A,B,ap,bp,e,S,ev,ds(L)@v)
        if need:self.cB=np.concatenate((np.concatenate(Bs)[:,None],np.concatenate(DD)),axis=1)
        log=np.log(ev);i=np.unravel_index(np.argmax(abs(log)),log.shape)[0]
        return dict(log_peak=float(max(abs(log.ravel()))),rms=float(np.sqrt(np.mean(log*log))),min_log=float(log.min()),
                    max_log=float(log.max()),sampled_jac=float(np.linalg.det(D).min()),where=[float(self.r[i]),float(self.u[i])])
    def rows(self):return native.Evaluation.rows(self)
def direction(d,g,x,q,h,world):
    current=d.evaluate(x,q,h,True);a,Jx,Jq,Jh=d.rows()
    if not world:Jx=np.empty((len(a),0))
    J=np.c_[Jx,Jq,Jh];k,nc,nh=Jx.shape[1],len(q),len(h);dim=J.shape[1];row=lambda x,y:np.c_[x,y]
    A=[row(J,-np.ones(len(J))),row(-J,-np.ones(len(J)))];b=[-a,a]
    _,K,Kb=d.target.curvature(h);A.append(np.c_[np.zeros((len(K),k+nc)),K,np.zeros(len(K))]);b.append(Kb)
    if world:
        g.values(x);Ag,bg=g.linear();A.append(np.c_[Ag,np.zeros((len(Ag),nc+nh+1))]);b.append(bg)
    bounds=([(-.016,.016)]*g.W.base.n+[(-.04,.04)]*(k-g.W.base.n) if world else [])+[(-.015,.015)]*nc+[(-.095,.095)]*nh+[(0,None)]
    out=linprog(np.r_[np.zeros(dim),1],A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=bounds,method="highs")
    if not out.success:return None,out.message
    return (out.x[:k] if world else np.zeros_like(x),out.x[k:k+nc],out.x[k+nc:-1],out.x[-1]),out.message
def load():
    b,sh,rad=local.old.load_world()
    [f]=list(Path("latest-cell-ray").rglob(latest.OUT+".npz"))
    with np.load(f) as z:
        pol=local.parent.DiskPolynomials(local.parent.Half(repair.Augmented(b,z["base_centers"]),z["base_parent"]))
        broad=local.prev.AugmentedWorld(pol,z["centers"]);reg=[(v[:2],v[2:6].reshape(2,2),v[6]) for v in z["regions"]]
        sw=local.LocalWorld(broad,z["reference_world"],reg);w=latest.World(sw,z["second_only_centers"])
        return w,sh,native.Target(rad,z["previous_radial"],w.S),z["world"],z["material"],z["target"],reg,{k:z[k].copy() for k in z.files}
def main():
    start=time.perf_counter();w,sh,H,x,qbase,h,reg,data=load();shear=Shears();q=np.zeros(2*shear.n)
    d=Evaluation(w,H,reg,qbase,shear,55,104,True);v=Evaluation(w,H,reg,qbase,shear,85,152,False)
    bank=latest.Bank(w,x);s,u,k=bank.top(75);s,u,k=latest.refine(w,x,s,u,9);bank.add(w,x,s,u)
    g=short.Geometry(w,sh,239);loc=local;loc.append_stations(g,s,u)
    actual_baseline=float(max(latest.pointscore(bank.F)));initial=v.evaluate(x,q,h)
    # Audit spatial and coefficient derivatives after the first shear is nonzero.
    rng=np.random.default_rng(537);qa=rng.normal(size=len(q))*.0003;dq=rng.normal(size=len(q));dq/=np.linalg.norm(dq)
    pp=d.anchor[::max(1,len(d.anchor)//250)];Y,J,B,D=shear.maps(pp,qa,True);ep=1.e-7
    yp,jp=shear.maps(pp,qa+ep*dq);ym,jm=shear.maps(pp,qa-ep*dq)
    fd=float(max(np.max(abs((yp-ym)/(2*ep)-B@dq)),np.max(abs((jp-jm)/(2*ep)-D@dq))))
    hist=[]
    for world,count in ((False,7),(True,6)):
        for i in range(count):
            dm=d.evaluate(x,q,h);dv=v.evaluate(x,q,h);proposal,status=direction(d,g,x,q,h,world)
            if proposal is None:hist.append(dict(status=status,accepted=False));break
            dx,dq,dh,pred=proposal;Yd=bank.delta(w,dx) if world else None;trials=[];ok=False
            for j in range(11):
                s0=2.**-j;X=x+s0*dx;Q=q+s0*dq;HH=h+s0*dh;lower=shear.positive(Q)
                if min(lower)<.12:continue
                try:tr=d.evaluate(X,Q,HH);he=v.evaluate(X,Q,HH);K=H.curvature(HH)[0]
                except (ValueError,np.linalg.LinAlgError):continue
                ok=tr["log_peak"]<dm["log_peak"]-2e-6 and he["log_peak"]<dv["log_peak"]-2e-6 and max(abs(t) for t in K.values())<.965/1.01**2
                geo=None;pk=None
                if ok and world:
                    f0=bank.F+s0*Yd;ks=latest.pointscore(f0);idx=latest.feet(bank.s,bank.u,ks,45)
                    s,u,k=latest.refine(w,X,bank.s[idx],bank.u[idx],8);pk=max(float(max(ks)),float(max(k)))
                    loc.append_stations(g,s,u);geo=g.values(X);geo["balls"]=g.balls()
                    # Preserve all actual inherited gates; if the superior source had remaining curvature debt, require actual decrease.
                    oldpeak=float(max(latest.pointscore(bank.F)));bound=.99965 if oldpeak<.99965 else oldpeak-1.e-6
                    ok=pk<bound and geo["focal"]<bound and geo["centered_diameter"]<10.0992 and max(geo["balls"])<1
                    if ok:bank.F=f0;bank.add(w,X,s,u)
                trials.append(dict(alpha=s0,held=he,full_shear_derivative_lower=lower,world_geometry=geo,cells_peak=pk,accepted=bool(ok)))
                if ok:x,q,h=X,Q,HH;break
            hist.append(dict(world=world,index=i,predicted=pred,accepted=bool(ok),trials=trials))
            print("CLOSED DISK MONOTONE COMPOSITION AND ACTUAL RELATIVE GRAM",json.dumps(hist[-1]),flush=True)
            if not ok:break
    del d,v
    final=Evaluation(w,H,reg,qbase,shear,131,220,False).evaluate(x,q,h);fine=short.Geometry(w,sh,293)
    s,u,k=bank.top(95);s,u,k=latest.refine(w,x,s,u,12);loc.append_stations(fine,s,u);geometry=fine.values(x);geometry["balls"]=fine.balls()
    report=dict(parent=48342171454,initial=initial,real_inherited_focal=actual_baseline,verified_shear_derivative_floating_difference=fd,
        final=final,geometry=geometry,full_sampled_cell_bank=float(max(latest.pointscore(bank.F))),new_focal_search=float(max(k)),
        composite_shear_lowers=shear.positive(q),exact_each_triangulated_map_lower=shear.directed_lower(q),world_directions=len(x),signed_shear_directions=len(q),radial=len(h),curvature=H.curvature(h)[0],history=hist,seconds=time.perf_counter()-start)
    data.update(world=x,target=h,material=qbase,postcomposed_regular_disk_shears=q)
    np.savez_compressed(OUT+".npz",**data);Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False))
    print("FULL BOUNDARY CLAMPED TWO SHEAR ACTUAL WORLD AND MATERIAL CAP",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
