"""Full material disk, one fixed positive A and a free, globally curvature-constrained C in physical arclength."""
from pathlib import Path
from types import SimpleNamespace
import json,time
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline,CubicSpline,PchipInterpolator
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.optimize import linprog,minimize
import r940_bring_the_reconstructed_whole_disk_Darboux_positions_and_coframes_back_into_a_single_clamped_C2_world_and_reprice_both_rolls as parent
from r940_put_the_wider_certified_negative_curvature_surface_into_the_complete_returned_world_and_reprice_all_real_material_tangents import prepare,edge,Added
OUT="regular-pole-world-projection-with-free-curvature-limited-warp"
class Warp:
    def __init__(self,w,H,h,clk,K):
        S=w.S;v=np.linspace(0,1,20001);s=S*(1-v);a,b,*_=H.read(v*v,h,False);om,_=edge.cutoff(s);kg=float(edge.exact.KG)
        A=np.sqrt((1-om)*np.exp(a)+om*S*S);B=np.sqrt((1-om)*v*v*np.exp(b)+om*(clk.radius*(1-kg*s-K*s*s/2))**2)
        ell=cumulative_simpson(A,x=v,initial=0);self.ell=PchipInterpolator(v,ell);self.original=PchipInterpolator(ell,B);self.L=ell[-1];self.a=.021;self.b=self.L-1/64;self.C0=clk.radius;self.kg=kg;self.K=K
        pts=np.unique(np.r_[np.linspace(self.a,self.b,77),self.a+np.array([.009,.022,.043]),self.b-np.array([.003,.008,.02,.035,.05,.08,.12])]);self.pts=pts;kn=np.r_[np.full(3,pts[0]),pts,np.full(3,pts[-1])];self.n=len(kn)-4;self.spline=BSpline(kn,np.eye(self.n),3)
        t=np.linspace(0,1,4);Bz=np.column_stack(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3));D=np.linalg.inv(Bz)
        raw=pts[:-1,None]+np.diff(pts)[:,None]*t;bmat=lambda k:np.einsum("ij,kjl->kil",D,self.spline(raw,k)).reshape(-1,self.n)
        self.B=bmat(0);self.D=bmat(2);self.limit=.97/1.01**2;self.ine=csr_matrix(np.r_[self.D-self.limit*self.B,-self.D-self.limit*self.B])
        self.eq=csr_matrix(np.stack([self.spline(ell,k) for ell in (self.a,self.b) for k in range(3)]));s=1/64;self.rhs=np.array([self.a,1.,0.,clk.radius*(1-kg*s-K*s*s/2),clk.radius*(kg+K*s),-clk.radius*K])
    def matrix(self,v):
        ell=self.ell(v);hot=(ell>self.a)&(ell<self.b);F=np.zeros((len(v),self.n));F[hot]=self.spline(ell[hot]);s=self.L-ell
        fixed=np.where(ell<=self.a,ell,np.where(ell>=self.b,self.C0*(1-self.kg*s-self.K*s*s/2),0.));return csr_matrix(F),fixed
    def audit(self,c):return dict(endpoint=float(abs(self.eq@c-self.rhs).max()),maximum_signed_Bernstein_row=float((self.ine@c).max()),lowest_C_control=float((self.B@c).min()),sampled_K=float(np.max(abs((self.spline(np.linspace(self.a,self.b,10001),2)@c)/(self.spline(np.linspace(self.a,self.b,10001))@c)))))
class Bank:
    def __init__(self,F,warp,clk,K,H,h,reg,q0,q1,q,inner,r,u):
        buf=[[],[],[],[]]
        for ii in np.array_split(np.arange(len(r)),max(1,len(r)//230)):
            xx,yy=r[ii],u[ii];v,t,dr,dt,_=parent.chart(F.w,reg,q0,q1,q,H,h,clk,K,xx,yy,inner)
            D=np.stack((dr,dt),axis=2);inv=np.linalg.inv(D);R=parent.raw(F.w,F.x,xx,yy);P=inv@np.stack((-F.S*R[:,1],R[:,2]/xx[:,None]),axis=1)
            V=F.new(F.S*(1-xx),yy);DV=np.stack((-F.S*V[:,1],V[:,2]/xx[:,None,None]),axis=1)
            buf[0].append(v);buf[1].append(P);buf[2].append(np.einsum("nij,njkl->nikl",inv,DV));buf[3].append(warp.original(warp.ell(v)))
        self.v,self.P,self.D,self.Cref=map(np.concatenate,buf);self.M,self.fixed=warp.matrix(self.v)
    def logs(self,y,c,full=False):
        C=self.fixed+self.M@c;scale=self.Cref/C;P=self.P+self.D@y;T=P.copy();T[:,1]*=scale[:,None]
        ev,v=np.linalg.eigh(T@T.swapaxes(1,2));L=np.log(np.maximum(1e-99,ev))
        if not full:return L
        V=self.D.copy();V[:,1]*=scale[:,None,None];j=np.einsum("nji,njkc->nikc",v,V);p=v.swapaxes(1,2)@T
        jy=2*np.einsum("nik,nikc->nic",p,j)/ev[:,:,None];jc=-2*v[:,1,:]**2/C[:,None]
        return L,jy,jc
def shape_initial(warp,banks,y):
    def price(tau):
        lo=np.exp(-tau);hi=np.exp(tau);MM=[];bb=[]
        for o in banks:
            T=o.P+o.D@y;u=(T[:,0]**2).sum(1);b=np.sum(T[:,0]*T[:,1],1)*o.Cref;c=(T[:,1]**2).sum(1)*o.Cref**2
            if np.any(u<=lo) or np.any(u>=hi):return None
            lb=np.sqrt((c+b*b/(hi-u))/hi);ub2=(c-b*b/(u-lo))/lo
            if np.any(ub2<lb*lb):return None
            MM+=[o.M,-o.M];bb+=[np.sqrt(ub2)-o.fixed,o.fixed-lb]
        A=vstack(MM+[warp.ine],format="csr");rhs=np.r_[np.concatenate(bb),np.zeros(warp.ine.shape[0])]
        sol=linprog(np.zeros(warp.n),A_ub=A,b_ub=rhs,A_eq=warp.eq,b_eq=warp.rhs,bounds=(1e-9,20),method="highs")
        return sol.x if sol.success else None
    low,high=.001,.64;best=price(high)
    if best is None:raise ArithmeticError("unreachable initial radial windows up to .64 log")
    for _ in range(15):
        mid=(low+high)/2;c=price(mid)
        if c is None:low=mid
        else:high=mid;best=c
    return best,high
def summary(B,y,c):
    L=B.logs(y,c);return dict(lo=float(L.min()),hi=float(L.max()),peak=float(abs(L).max()),rms=float(np.sqrt(np.mean(L*L))))
def main():
    st=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K)
    [f]=Path("installed-wider").rglob("*.npz")
    with np.load(f) as z:
        sh=Added(sh,z["negative_radial_difference"],float(z["negative_half_width"]),-1,sh.S);w.C=Added(w.C,z["positive_radial_difference"],float(z["positive_half_width"]),1,0);inner=float(z["material_compression"])
    [f]=Path("clamped-world").rglob("*.npz")
    with np.load(f) as z:cc=z["actual_clamped_global_modes"]
    F=parent.Physical(w,x,parent.Open(w.S),cc);n=len(cc);y=np.zeros(n);F.weight=y;warp=Warp(w,H,h,clk,K)
    def make(aa,bb):return Bank(F,warp,clk,K,H,h,reg,q0,q1,q,inner,*parent.grid(aa,bb))
    work=make(66,122);held=make(107,174);ind=make(177,286);banks=(work,held)
    c,up=shape_initial(warp,banks,y);ini=[summary(o,y,c) for o in (*banks,ind)]
    print("FULL CURVATURE LIMITED WARP ON THE ACTUAL RIM",up,ini,warp.audit(c),flush=True)
    rr,uu=parent.grid(74,124);a,b=np.meshgrid(np.linspace(.001,.99991,337),np.r_[0,.004,.014,.035,np.pi/2-np.array([0,.004,.014,.035])],indexing="ij");rr=np.r_[rr,a.ravel()];uu=np.r_[uu,b.ravel()]
    V=parent.raw(w,x,rr,uu);DV=F.new(w.S*(1-rr),uu);history=[]
    for it in range(12):
        rows=[];rhs=[];count=warp.n+n
        for o in banks:
            L,dy,dc=o.logs(y,c,True);ids=np.argsort(-np.max(abs(L),axis=1))[:1350]
            for j in (0,1):
                U=hstack((csr_matrix(dy[ids,j]),o.M[ids].multiply(dc[ids,j,None])),format="csr")
                for sign in (-1,1):rows.append(hstack((sign*U,-np.ones((len(ids),1)))));rhs.append(-sign*L[ids,j])
        rows.append(hstack((csr_matrix((warp.ine.shape[0],n)),warp.ine,csr_matrix((warp.ine.shape[0],1)))));rhs.append(-warp.ine@c)
        E=hstack((csr_matrix((6,n)),warp.eq,csr_matrix((6,1))));jets=V+DV@y;kv=parent.sr(jets);ids=np.flatnonzero(abs(kv).max(1)>.96)
        if len(ids):
            ep=1e-5;ds=np.stack([(parent.sr(jets[ids]+ep*DV[ids,:,:,k])-parent.sr(jets[ids]-ep*DV[ids,:,:,k]))/(2*ep) for k in range(n)],axis=-1).reshape(-1,n)
            for sign in (-1,1):rows.append(hstack((csr_matrix(sign*ds),csr_matrix((len(ds),warp.n+1)))));rhs.append(.99972-sign*kv[ids].ravel())
        sol=linprog(np.r_[np.zeros(count),1.],A_ub=vstack(rows,format="csr"),b_ub=np.concatenate(rhs),A_eq=E,b_eq=warp.rhs-warp.eq@c,bounds=[(-.13,.13)]*n+[(-.22,.22)]*warp.n+[(0,None)],method="highs")
        if not sol.success:history.append(dict(message=sol.message));break
        peak=[summary(o,y,c)["peak"] for o in banks];trials=[];ok=False
        for j in range(13):
            step=2.**-j;z=y+step*sol.x[:n];d=c+step*sol.x[n:-1];sc=[summary(o,z,d)["peak"] for o in banks];tr=dict(alpha=step,peaks=sc);trials.append(tr)
            if max(sc[i]-peak[i] for i in (0,1))>=-8e-8:continue
            k=abs(parent.sr(V+DV@z)).max(axis=1);tr["focal"]=float(k.max());F.weight=z
            def price(pt):
                r,ang=pt;v=F.field(w.S*(1-np.array([r])),np.array([ang]));return -float(abs(parent.sr(v)).max())
            if k.max()>=.99998:continue
            refined=[]
            for i in np.argsort(-k)[:32:3]:
                res=minimize(price,[rr[i],uu[i]],method="Nelder-Mead",bounds=[(.0003,.99994),(uu[i]-.045,uu[i]+.045)],options={"maxiter":45,"xatol":2e-7,"fatol":4e-9});refined.append(-res.fun)
            tr["refined_focal"]=float(max(refined))
            if max(refined)>=.99999:continue
            geo=edge.two_geometry(F,np.zeros(1),sh,jet);tr["whole_balls"]=geo["four_sampled_ball_ratios"];tr["diameter"]=geo["sampled_centered_diameter"]
            if max(tr["whole_balls"])>=1 or tr["diameter"]>=10.09995 or geo["cap"]["max_focal"]>=1:continue
            y,c=z,d;ok=True;break
        F.weight=y;history.append(dict(accepted=ok,pred=sol.fun,trials=trials));print("CLOSED CAP FREE CURVATURE WARP STEP",history[-1],flush=True)
        np.savez_compressed(OUT+".npz",physical_weights=y,radial_warp_controls=c,knots=warp.pts,clamped_modes=cc)
        if not ok:break
    geo=edge.two_geometry(F,np.zeros(1),sh,jet);out=dict(initial=ini,initial_warp_upper=float(up),history=history,independent=summary(ind,y,c),final_work=[summary(o,y,c) for o in banks],geometry=geo,warp=warp.audit(c),actual_world_weights=y.tolist(),seconds=time.perf_counter()-st)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False));print("REGULAR POLE ACTUAL WORLD WITH ENTIRE CURVATURE LIMITED WARP",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
