"""Continue the frozen forty-step immersion with a Cartesian quintic world and two new global material shears."""
from pathlib import Path
import json,time
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r940_compose_two_boundary_clamped_monotone_disk_shears_with_the_actual_registered_gamma20_cap_and_its_world_and_radial_metric as parent
latest=parent.latest
local=parent.local
short=parent.short
native=parent.native
OUT="gamma20-fortieth-cap-and-new-complete-quintic-world-with-four-material-shears"

class QuinticWorld:
    def __init__(self,world,m=12):
        self.prior=world;self.base=world.base;self.C=world.C;self.S=world.S
        self.m=m;self.k=m//2;self.n=world.n+3*self.k**2
        t=np.r_[np.full(6,-1.),[(2*j-(m-5))/(m-5) for j in range(1,m-5)],np.ones(6)]
        self.Q=BSpline(t,np.eye(m),5)

    def pole(self,x):
        return self.prior.pole(x[:self.prior.n])

    def cartesian(self,x,y):
        n=len(x);M=self.k**2
        # An exact C2 gate is zero on a true polar neighbourhood. The previous freely moving
        # Cartesian pole remains the physical pole and retains its independent immersion checks.
        z=x*x+y*y;a=.015625;b=.0625;v=np.clip((z-a)/(b-a),0.,1.)
        gate=v**3*(10+v*(-15+6*v))
        g1=30*v*v*(1-v)**2/(b-a);g2=60*v*(1-v)*(1-2*v)/(b-a)**2
        u=1-z;f=gate*u**3;fz=g1*u**3-3*gate*u*u
        fzz=g2*u**3-6*g1*u*u+6*gate*u
        fx=2*x*fz;fy=2*y*fz;fxx=2*fz+4*x*x*fzz;fxy=4*x*y*fzz;fyy=2*fz+4*y*y*fzz
        X=[self.Q(x,j) for j in range(3)];Y=[self.Q(y,j) for j in range(3)]
        jets=np.zeros((n,6,3,3*M))
        for axis in range(3):
            px=-1 if axis==0 else 1;py=-1 if axis==2 else 1
            U=[v[:,:self.k]+px*v[:,::-1][:,:self.k] for v in X]
            V=[v[:,:self.k]+py*v[:,::-1][:,:self.k] for v in Y]
            def B(i,j):return (U[i][:,:,None]*V[j][:,None,:]).reshape(n,M)
            p=B(0,0);p1=B(1,0);p2=B(0,1)
            out=jets[:,:,axis,axis*M:(axis+1)*M]
            out[:,0]=f[:,None]*p
            out[:,1]=fx[:,None]*p+f[:,None]*p1;out[:,2]=fy[:,None]*p+f[:,None]*p2
            out[:,3]=fxx[:,None]*p+2*fx[:,None]*p1+f[:,None]*B(2,0)
            out[:,4]=fxy[:,None]*p+fx[:,None]*p2+fy[:,None]*p1+f[:,None]*B(1,1)
            out[:,5]=fyy[:,None]*p+2*fy[:,None]*p2+f[:,None]*B(0,2)
        return jets
    def fields(self,s,u,orders=(0,1,2,3,4,5)):
        r=1-s/self.S;cs=np.cos(u);sn=np.sin(u);x=r*cs;y=r*sn
        C=self.cartesian(x,y);F=C[:,0];Fx=C[:,1];Fy=C[:,2];Fxx=C[:,3];Fxy=C[:,4];Fyy=C[:,5]
        def col(v):return v[:,None,None]
        xs=-cs/self.S;ys=-sn/self.S;xu=-y;yu=x
        W=(F,col(xs)*Fx+col(ys)*Fy,col(xu)*Fx+col(yu)*Fy,
           col(xs*xs)*Fxx+col(2*xs*ys)*Fxy+col(ys*ys)*Fyy,
           col(xs*xu)*Fxx+col(xs*yu+ys*xu)*Fxy+col(ys*yu)*Fyy+col(sn/self.S)*Fx-col(cs/self.S)*Fy,
           col(xu*xu)*Fxx+col(2*xu*yu)*Fxy+col(yu*yu)*Fyy-col(x)*Fx-col(y)*Fy)
        return np.concatenate((self.prior.fields(s,u,orders),np.stack([W[j] for j in orders],axis=1)),axis=-1)

def restore():
    b,sh,rad=local.old.load_world();[f]=list(Path("forty").rglob(parent.OUT+".npz"))
    with np.load(f) as z:
        pol=local.parent.DiskPolynomials(local.parent.Half(parent.repair.Augmented(b,z["base_centers"]),z["base_parent"]))
        broad=local.prev.AugmentedWorld(pol,z["centers"]);reg=[(v[:2],v[2:6].reshape(2,2),v[6]) for v in z["regions"]]
        sw=local.LocalWorld(broad,z["reference_world"],reg);ow=latest.World(sw,z["second_only_centers"]);w=QuinticWorld(ow)
        return w,sh,native.Target(rad,z["previous_radial"],w.S),np.r_[z["world"],np.zeros(w.n-ow.n)],z["material"],z["postcomposed_regular_disk_shears"],z["target"],reg,{k:z[k].copy() for k in z.files}

class Evaluator(parent.Evaluation):
    def __init__(self,w,H,regions,q0,q1,shear,n,m,columns):
        super().__init__(w,H,regions,q0,shear,n,m,columns)
        yy=[];jj=[]
        for i in range(0,len(self.r),500):
            sl=slice(i,i+500)
            P,D=shear.maps(self.anchor[sl],q1);yy.append(P);jj.append(self.grad[sl]@D)
        self.anchor=np.concatenate(yy);self.grad=np.concatenate(jj)
    def subset(self,ix):
        out=object.__new__(Evaluator);out.__dict__=self.__dict__.copy();out.columns=True;out.cB=None
        for k in ("anchor","grad","dP","P","r","u"):setattr(out,k,getattr(self,k)[ix])
        return out

def active_held(v):
    ev=v.data[-2];cost=np.max(abs(np.log(ev)),axis=1);angles=np.arctan2(abs(np.sin(v.u)),abs(np.cos(v.u)))
    cells=np.floor(angles/(np.pi/2)*59.999).astype(int)+60*np.floor(v.r*55.999).astype(int)
    order=np.argsort(-cost,kind="stable");first=np.sort(np.unique(cells[order],return_index=True)[1])
    return order[first[:min(1100,len(first))]]

def step(d,v,g,x,q,h):
    d.evaluate(x,q,h,True);v.evaluate(x,q,h)
    rows=list(d.rows());sub=v.subset(active_held(v));sub.evaluate(x,q,h,True);rows=[np.concatenate((a,b)) for a,b in zip(rows,sub.rows())]
    a,Jx,Jq,Jh=rows;k=len(x);nc=len(q);nh=len(h)
    J=np.c_[Jx,Jq,Jh];unit=np.ones(len(J));A=[np.c_[J,-unit],np.c_[-J,-unit]];b=[-a,a]
    _,K,Kb=d.target.curvature(h);A.append(np.c_[np.zeros((len(K),k+nc)),K,np.zeros(len(K))]);b.append(Kb)
    g.values(x);Ag,bg=g.linear();A.append(np.c_[Ag,np.zeros((len(Ag),nc+nh+1))]);b.append(bg)
    bounds=[(-.020,.020)]*g.W.base.n+[(-.045,.045)]*(g.W.prior.n-g.W.base.n)+[(-.110,.110)]*(g.W.n-g.W.prior.n)
    lim=np.r_[[x[1] for x in bounds],np.full(nc,.012),np.full(nh,.095)]
    A=np.vstack(A);b=np.concatenate(b);dim=len(lim)
    r=linprog(np.r_[np.zeros(dim),1.],A_ub=A,b_ub=b,bounds=list(zip(-lim,lim))+[(0,None)],method="highs")
    if not r.success:return None,r.message
    # Among nearly optimal max-error proposals prefer the smallest weighted coefficient radius.
    slack=max(.0003,.04*max(0.,max(abs(a))-r.x[-1]));M=np.vstack((np.c_[A[:,:-1],np.zeros(len(A))],np.c_[np.eye(dim),-lim],np.c_[-np.eye(dim),-lim]))
    R=linprog(np.r_[np.zeros(dim),1.],A_ub=M,b_ub=np.r_[b-A[:,-1]*(r.x[-1]+slack),np.zeros(2*dim)],bounds=list(zip(-lim,lim))+[(0,1.000001)],method="highs")
    z=(R if R.success else r).x
    return (z[:k],z[k:k+nc],z[k+nc:-1],float(r.x[-1]),float(z[-1])),r.message

def audit(w):
    rng=np.random.default_rng(8233);ss=rng.uniform(.05,.94,40)*w.S;uu=rng.uniform(.02,1.52,40)
    c=rng.normal(size=w.n);c[:w.prior.n]=0;c/=np.linalg.norm(c);ep=1.e-5
    f=lambda a,b:w.fields(a,b)@c
    F=f(ss,uu);ds=(f(ss+ep,uu)-f(ss-ep,uu))/(2*ep);du=(f(ss,uu+ep)-f(ss,uu-ep))/(2*ep)
    return [float(np.max(abs(ds[:,[0,1,2]]-F[:,[1,3,4]]))),float(np.max(abs(du[:,[0,1,2]]-F[:,[2,4,5]])))]
def main():
    start=time.perf_counter();w,sh,H,x,q0,q1,h,reg,data=restore();shear=parent.Shears();q=np.zeros(2*shear.n)
    fd=audit(w)
    if max(fd)>2.e-5:raise ArithmeticError(("physical quintic field derivative",fd))
    d=Evaluator(w,H,reg,q0,q1,shear,55,100,True);v=Evaluator(w,H,reg,q0,q1,shear,87,148,False)
    initial=v.evaluate(x,q,h);bank=latest.Bank(w,x);ss,uu,kk=bank.top(100);ss,uu,kk=latest.refine(w,x,ss,uu,9);bank.add(w,x,ss,uu)
    g=short.Geometry(w,sh,247);local.append_stations(g,ss,uu)
    history=[];print("RESTORED FORTIETH WORLD AND CARTESIAN QUINTIC JETS",initial,fd,flush=True)
    for it in range(10):
        d0=d.evaluate(x,q,h);v0=v.evaluate(x,q,h);dr,msg=step(d,v,g,x,q,h)
        if dr is None:history.append(dict(ok=False,status=msg));break
        dx,dq,dh,pred,trust=dr;Y=bank.delta(w,dx);trials=[];ok=False
        for j in range(12):
            a=2.**-j;X=x+a*dx;Q=q+a*dq;HH=h+a*dh
            if min(shear.positive(Q))<=.04:continue
            try:
                td=d.evaluate(X,Q,HH);vd=v.evaluate(X,Q,HH);cur=H.curvature(HH)[0]
            except (ValueError,np.linalg.LinAlgError):continue
            L=bank.F+a*Y;k=latest.pointscore(L);peak=float(max(k));diam=float(2*max(np.linalg.norm(L[:,0],axis=1)))
            if td["log_peak"]>=d0["log_peak"]-1.e-6 or vd["log_peak"]>=v0["log_peak"]-1.e-6 or max(abs(e) for e in cur.values())>=.968/1.01**2 or peak>=.99965 or diam>=10.0996:
                trials.append(dict(a=a,spectrum=vd["log_peak"],focal=peak,diam=diam));continue
            ids=latest.feet(bank.s,bank.u,k,48);ss,uu,kk=latest.refine(w,X,bank.s[ids],bank.u[ids],9);local.append_stations(g,ss,uu)
            p=g.values(X);p["balls"]=g.balls();ok=max(p["focal"],float(max(kk)))<.99965 and p["centered_diameter"]<10.0996 and max(p["balls"])<1
            trials.append(dict(a=a,spectrum=vd["log_peak"],rms=vd["rms"],focal=peak,refined=float(max(kk)),geometry=p,ok=bool(ok)))
            if ok:x,q,h=X,Q,HH;bank.F=L;bank.add(w,x,ss,uu);break
        history.append(dict(i=it,pred=pred,trust=trust,ok=bool(ok),trials=trials))
        print("EXCHANGED EXTREMA FOUR SHEAR AND QUINTIC POSITION",json.dumps(history[-1]),flush=True)
        if not ok:break
    del d,v
    fi=Evaluator(w,H,reg,q0,q1,shear,137,228,False).evaluate(x,q,h);g=short.Geometry(w,sh,301)
    ss,uu,kk=bank.top(95);ss,uu,kk=latest.refine(w,x,ss,uu,12);local.append_stations(g,ss,uu);ge=g.values(x);ge["balls"]=g.balls()
    result=dict(parent=48343929665,initial=initial,physical_derivative_audit=fd,final=fi,geometry=ge,search_focal=float(max(kk)),bank_focal=float(max(latest.pointscore(bank.F))),comparison_curvature=H.curvature(h)[0],
        prior_shear_exact=parent.Shears().directed_lower(q1),new_shear_exact=shear.directed_lower(q),accepted=sum(v["ok"] for v in history),history=history,seconds=time.perf_counter()-start)
    data.update(world=x[:w.prior.n],quintic_world=x[w.prior.n:],target=h,second_pair_disk_shears=q)
    np.savez_compressed(OUT+".npz",**data);Path(OUT+".json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False))
    print("FULL FORTIETH POSITION CONTINUATION",json.dumps(result,separators=(",",":"),allow_nan=False),flush=True)
if __name__=="__main__":main()
