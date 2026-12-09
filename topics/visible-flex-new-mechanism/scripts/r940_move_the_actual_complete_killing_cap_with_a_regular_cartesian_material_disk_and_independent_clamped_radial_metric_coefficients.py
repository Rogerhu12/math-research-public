"""Optimize an actual embedded cap, its full material disk and both functions of a general rotational comparison."""
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import BSpline
import r940_differentiate_both_paths_of_the_intrinsic_killing_clock_on_the_actual_polynomial_gamma20_cap_and_follow_its_physical_world_gradient as prev

parent=prev.parent
old=prev.old
repair=prev.repair
OUT="actual-killing-cap-with-full-native-material-and-regular-rotational-metric"
def dot(x,y):return np.einsum("...i,...i->...",x,y)
def herm(x):return (x+x.swapaxes(-1,-2))/2
def outer(x,y):return np.einsum("...i,...j->...ij",x,y)

class Target:
    """Positive regular metric e^a dr^2+r^2 e^b dtheta^2. Its initial state is a pullback of the previous actual target."""
    def __init__(self,rad,h,S,m=19):
        self.rad=rad;self.h=h;self.S=S
        _,hp,hpp=rad.read(np.array([1.]),h);hp=hp[0];hpp=hpp[0]
        d=S/rad.c;d2=-hp*d*d
        d3=d*((d2/d)**2-2*hpp*d*d-hp*(d*d+d2))
        e1=(d-1)/2;e2=(d2-d*d+1-2*e1)/4;e3=(d3-d**3-3*d*(d2-d*d)-2-12*e2)/8
        self.ep=np.polynomial.Polynomial([0,e1,e2/2,e3/6])
        knots=np.r_[np.zeros(4),np.arange(1,m-3)/(m-3),np.ones(4)]
        self.B=BSpline(knots,np.eye(m)[:,:m-3],3);self.nb=m-3;self.n=2*self.nb-1
        z=np.linspace(0,1,2001);_,w,_,_,_=self.map(z)
        if min(w)<=.02:raise ArithmeticError("radial pullback ceased to be a diffeomorphism")

    def map(self,z):
        eta,ep,epp=[self.ep.deriv(i)(z-1) for i in range(3)]
        w=1+2*z*ep;wp=2*(ep+z*epp);ex=np.exp(2*eta)
        return z*ex,w,ex*w,ex*(2*ep*w+wp),wp

    def basis(self,z,q=0):
        F=self.B(z,q)
        aa=np.zeros((len(z),self.n));bb=aa.copy();aa[:,:self.nb]=F
        bb[:,0]=F[:,0];bb[:,self.nb:]=F[:,1:]
        return aa,bb

    def read(self,z,x,curvature=True):
        v,w,vp,vpp,wp=self.map(z);h,hp,hpp=self.rad.read(v,self.h)
        eta,ep,epp=[self.ep.deriv(i)(z-1) for i in range(3)]
        bb=h+2*eta;bp=hp*vp+2*ep;bpp=hpp*vp**2+hp*vpp+2*epp
        aa=bb+2*np.log(w);ap=bp+2*wp/w
        a,b=self.basis(z);da,db=self.basis(z,1)
        aa+=a@x;bb+=b@x;ap+=da@x;bp+=db@x
        if not curvature:return aa,bb,ap,bp
        _,d2b=self.basis(z,2);bpp+=d2b@x
        inner=3*bp-ap+z*((bp-ap)*bp+2*bpp)
        K=-np.exp(-aa)*inner
        dK=-K[:,None]*a-np.exp(-aa)[:,None]*(3*db-da+z[:,None]*((2*bp-ap)[:,None]*db-bp[:,None]*da+2*d2b))
        return K,dK

    def curvature(self,x):
        a=np.linspace(0,1,1153);K,J=self.read(a,x)
        return dict(min_K=float(K.min()),max_K=float(K.max())),np.r_[J,-J],np.r_[.956/1.01**2-K,.956/1.01**2+K]

class Evaluation:
    def __init__(self,w,r,rad_count,ang_count,columns=True):
        self.w=w;self.target=r
        radii=np.r_[.0001,.004,np.linspace(.015,1.,rad_count)]
        u0=np.arange(ang_count)*2*np.pi/ang_count
        self.r=np.repeat(radii,len(u0));self.u=np.tile(u0,len(radii));self.s=w.S*(1-self.r)
        self.theta=np.stack((np.cos(self.u),np.sin(self.u)),axis=1)
        self.X=self.r[:,None]*self.theta
        self.U=np.stack((self.theta,np.column_stack((-np.sin(self.u),np.cos(self.u)))),axis=1)
        base=np.concatenate([w.C.field(self.s[i:i+600],self.u[i:i+600]) for i in range(0,len(self.r),600)])
        self.P=np.stack((-w.S*base[:,1],base[:,2]/self.r[:,None]),axis=1)
        blocks=[];mat=[]
        self.sel=np.array([j for j,z in enumerate(w.base.labels) if z[0]!=1])
        for i in range(0,len(self.r),550):
            sl=slice(i,i+550);allb=w.fields(self.s[sl],self.u[sl],(0,1,2))
            blocks.append(np.stack((-w.S*allb[:,1],allb[:,2]/self.r[sl,None,None]),axis=1))
            Q=allb[:,:,:,self.sel][:,:,[0,2],:]
            Q[:,1]*=-w.S;Q[:,2]/=self.r[sl,None,None]
            mat.append(Q)
        self.dP=np.concatenate(blocks);self.cB=np.concatenate(mat);self.nc=len(self.sel)

    def evaluate(self,x,q,h):
        P=self.P+np.einsum("nijk,k->nij",self.dP,x)
        Q=self.X+np.einsum("nik,k->ni",self.cB[:,0],q)
        D=self.U+np.einsum("nijk,k->nij",self.cB[:,1:],q)
        z=dot(Q,Q)
        if z.max()>1.000000001 or np.linalg.det(D).min()<=.002 or min(z)<=0:raise ValueError("invalid material disk")
        aa,bb,ap,bp=self.target.read(np.minimum(z,1.),h,False)
        B=np.exp(bb);A=np.exp(aa);e=Q/np.sqrt(z)[:,None]
        S=B[:,None,None]*np.eye(2)+np.exp(bb)[:,None,None]*np.expm1(aa-bb)[:,None,None]*outer(e,e)
        H=D@S@D.swapaxes(-1,-2);G=P@P.swapaxes(-1,-2)
        L=np.linalg.inv(np.linalg.cholesky(H));ev,ee=np.linalg.eigh(herm(L@G@L.swapaxes(-1,-2)))
        v=L.swapaxes(-1,-2)@ee
        self.data=P,Q,D,z,A,B,ap,bp,e,S,ev,v
        logr=np.log(ev);where=np.unravel_index(np.argmax(abs(logr)),logr.shape)
        return dict(log_peak=float(np.max(abs(logr))),min_log=float(logr.min()),max_log=float(logr.max()),
            rms=float(np.sqrt(np.mean(logr*logr))),minimum_chart_det=float(np.linalg.det(D).min()),
            worst_r_u=[float(self.r[where[0]]),float(self.u[where[0]])])

    def rows(self):
        P,Q,D,z,A,B,ap,bp,e,S,ev,v=self.data
        n=len(P);qmax=np.max(abs(np.log(ev)),axis=1)
        ix=np.unique(np.r_[np.argsort(qmax)[-1500:],np.arange(0,n,max(1,n//3000)),np.arange(n-48,n)])
        ind=np.tile(ix,2);vv=np.vstack((v[ix,:,0],v[ix,:,1]));vals=np.r_[ev[ix,0],ev[ix,1]]
        E=e[ind];U=np.einsum("ni,nij->nj",vv,D[ind]);p=dot(U,E);U2=dot(U,U);zz=z[ind]
        aw=p*p*A[ind];bw=(U2-p*p)*B[ind]
        ra,rb=self.target.basis(zz)
        Jh=-aw[:,None]*ra-bw[:,None]*rb
        F=np.einsum("ni,nij->nj",vv,P[ind]);Jx=2*np.einsum("ni,nijc,nj->nc",vv,self.dP[ind],F)/vals[:,None]
        basis=self.cB[ind];dz=2*np.einsum("ni,nic->nc",Q[ind],basis[:,0])
        proj=np.einsum("ni,nic->nc",U-p[:,None]*E,basis[:,0])/np.sqrt(zz)[:,None]
        U1=np.einsum("ni,nij->nj",U,S[ind])
        Jq=-2*np.einsum("ni,nijc,nj->nc",vv,basis[:,1:],U1)
        Jq-=(aw*ap[ind]+bw*bp[ind])[:,None]*dz+2*((A[ind]-B[ind])*p)[:,None]*proj
        return np.log(vals),Jx,Jq,Jh

def direction(d,g,x,q,h,world):
    report=d.evaluate(x,q,h);v,Jx,Jq,Jh=d.rows();k=len(x);nq=len(q);n=len(h)
    J=np.c_[Jx,Jq,Jh] if world else np.c_[Jq,Jh];nv=J.shape[1]
    cur,ca,cb=d.target.curvature(h)
    # A linearization of the true radial curvature is separately checked on each proposed finite step.
    rows=[np.c_[J,-np.ones(len(J))],np.c_[-J,-np.ones(len(J))],np.c_[np.zeros((len(ca),nv-n)),ca,np.zeros(len(ca))]]
    rhs=[-v,v,cb]
    if world:
        g.values(x);a,b=g.linear();rows.append(np.c_[a,np.zeros((len(a),nq+n+1))]);rhs.append(b)
    bounds=([(-.055,.055)]*g.W.base.n+[(-.15,.15)]*(k-g.W.base.n) if world else [])+[(-.022,.022)]*nq+[(-.20,.20)]*n+[(0,None)]
    result=linprog(np.r_[np.zeros(nv),1],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,method="highs")
    if not result.success:return None,result.message
    dx=result.x[:k] if world else np.zeros(k);off=k if world else 0
    return (dx,result.x[off:off+nq],result.x[off+nq:-1],result.x[-1]),result.message

def main():
    start=time.perf_counter();b,sh,rad=old.load_world();[f]=list(Path("true-ten").rglob(prev.OUT+".npz"))
    with np.load(f) as z:
        q0=z["base_parent"];cent=z["base_centers"];x=z["world"].copy();loc=z["centers"];h0=z["radial"]
    poly=parent.DiskPolynomials(parent.Half(repair.Augmented(b,cent),q0))
    w=prev.AugmentedWorld(poly,loc);target=Target(rad,h0,w.S);q=np.zeros(32);h=np.zeros(target.n)
    d=Evaluation(w,target,54,96);val=Evaluation(w,target,83,148)
    gs=[parent.WorldGeometry(w,sh,n) for n in (162,239)]
    e=d.evaluate(x,q,h);eh=val.evaluate(x,q,h);cr=target.curvature(h)[0]
    print("INHERITED METRIC IN A GENUINE NATIVE GAUGE",json.dumps(dict(fit=e,held=eh,curvature=cr)),flush=True)
    # Audit the actual two generalized log eigenvalues at the same extremal rays.
    v,Jx,Jq,Jh=d.rows();P,Q,D,z,A,B,ap,bp,evec,S,ev,eigvec=d.data
    indices=np.unique(np.r_[np.argsort(np.max(abs(np.log(ev)),axis=1))[-1500:],np.arange(0,len(P),max(1,len(P)//3000)),np.arange(len(P)-48,len(P))])
    rng=np.random.default_rng(72);vs=[rng.normal(size=len(a)) for a in (x,q,h)];vs=[y/np.linalg.norm(y) for y in vs]
    eps=1.e-7;ans=[]
    for sig in (1,-1):
        d.evaluate(x+sig*eps*vs[0],q+sig*eps*vs[1],h+sig*eps*vs[2]);a=d.data[-2]
        ans.append(np.log(np.r_[a[indices,0],a[indices,1]]))
    # At a repeated eigenvalue use neither arbitrary eigenvector for this differentiability audit.
    relevant=np.tile(ev[indices,1]-ev[indices,0]>1.e-4,2)
    fd=float(np.max(abs(((ans[0]-ans[1])/(2*eps)-Jx@vs[0]-Jq@vs[1]-Jh@vs[2])[relevant])))
    hist=[]
    for stage,count in (("material",7),("whole",7)):
        for it in range(count):
            init=d.evaluate(x,q,h);ih=val.evaluate(x,q,h)
            direction0,status=direction(d,gs[1],x,q,h,stage=="whole");trials=[]
            if direction0 is None:
                hist.append(dict(stage=stage,it=it,status=status,accepted=False));break
            dx,dq,dh,pred=direction0;accepted=False
            for j in range(11):
                a=2.**-j;X=x+a*dx;Q=q+a*dq;H=h+a*dh
                try:train=d.evaluate(X,Q,H);held=val.evaluate(X,Q,H)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                kk=target.curvature(H)[0];geo=[];kmax=max(abs(z) for z in kk.values())
                ok=(train["log_peak"]<init["log_peak"]-2.e-7 and held["log_peak"]<ih["log_peak"]-2.e-7 and
                    kmax<.963/1.01**2 and min(train["minimum_chart_det"],held["minimum_chart_det"])>.035)
                if ok and stage=="whole":
                    geo=repair.dense_values(gs,X)
                    ok=(max(v["focal"] for v in geo)<.99985 and max(v["centered_diameter"] for v in geo)<10.098 and min(v["pole_immersion"] for v in geo)>0)
                    if ok:
                        for g,z in zip(gs,geo):z["balls"]=g.balls()
                        ok=max(max(v["balls"]) for v in geo)<1
                trials.append(dict(alpha=a,held=held,curvature=kk,geometry=geo,accepted=bool(ok)))
                if ok:x,q,h=X,Q,H;accepted=True;break
            hist.append(dict(stage=stage,it=it,predicted=pred,trials=trials,accepted=accepted))
            print("ACTUAL FULL NATIVE WORLD OR MATERIAL AND TWO METRIC FUNCTIONS",json.dumps(hist[-1]),flush=True)
            if not accepted:break
    fine=Evaluation(w,target,121,212);final=fine.evaluate(x,q,h);newgeom=parent.WorldGeometry(w,sh,277);g=newgeom.values(x);g["balls"]=newgeom.balls()
    report=dict(parent=48331458362,full_fd=fd,initial=eh,initial_curvature=cr,history=hist,held=val.evaluate(x,q,h),
                independent=final,geometry=g,curvature=target.curvature(h)[0],normalization_jet=target.ep.coef.tolist(),
                physical=w.n,material=len(q),target=target.n,seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",world=x,material=q,target=h,previous_radial=h0,polar_gauge=target.ep.coef,
        centers=loc,base_parent=q0,base_centers=cent,poly_labels=poly.labels,radial_unit_interval_knots=target.B.t)
    Path(OUT+".json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    print("ACTUAL COMPLETE NATIVE CAP GEOMETRY AND FULL RELATIVE THREE GRAM",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
