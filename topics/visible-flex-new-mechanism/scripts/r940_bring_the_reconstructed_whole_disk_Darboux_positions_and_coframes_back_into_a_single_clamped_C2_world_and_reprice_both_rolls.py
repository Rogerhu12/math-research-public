"""Fit global Darboux position/coframe data by genuine C2 Cartesian displacements of the returned complete cap."""
from pathlib import Path
from types import SimpleNamespace
import numpy as np,json,time
from scipy.linalg import cho_factor,cho_solve
from scipy.interpolate import RegularGridInterpolator,PchipInterpolator
from scipy.optimize import linprog,minimize
from r940_put_the_wider_certified_negative_curvature_surface_into_the_complete_returned_world_and_reprice_all_real_material_tangents import prepare,edge,bridge,Added
from r940_solve_the_complete_regular_cartesian_codazzi_gauss_system_with_a_free_radial_conformal_metric_and_the_actual_full_spatial_rim import metric,radials
OUT="actual-single-regular-cartesian-cap-from-the-global-darboux-boundary-solve"
class Open(edge.fit.Quintic):
    def __init__(self,S):
        super().__init__(22);self.S=S
    def ingredients(self,x,y,ax):
        A,B,_=super().ingredients(x,y,ax);z=x*x+y*y;lo=.84**2;hi=(1-.06/self.S)**2;v=np.clip((z-lo)/(hi-lo),0,1);inside=(z>lo)&(z<hi)
        f=1-v**3*(10-15*v+6*v*v);fz=-30*v*v*(1-v)**2/(hi-lo)*inside;fzz=-60*v*(1-v)*(1-2*v)/(hi-lo)**2*inside
        return A,B,[f,2*x*fz,2*y*fz,2*fz+4*x*x*fzz,4*x*y*fzz,2*fz+4*y*y*fzz]
class Physical:
    def __init__(self,w,x,qs,coef):
        self.w=w;self.x=x;self.qs=qs;self.z=coef;self.S=w.S;self.C=self;self.s=w.C.s
    def new(self,s,u):
        r=1-s/self.S;c=np.cos(u);a=np.sin(u);X=r*c;Y=r*a
        xs=(-c/self.S)[:,None];ys=(-a/self.S)[:,None];xu=-Y[:,None];yu=X[:,None];result=[]
        for i in range(3):
            P,F,G,H,I,J=self.qs.fields(X,Y,i,self.z[:,i]);g=(P,xs*F+ys*G,xu*F+yu*G,xs**2*H+2*xs*ys*I+ys**2*J,
              xs*xu*H+(xs*yu+ys*xu)*I+ys*yu*J+a[:,None]*F/self.S-c[:,None]*G/self.S,
              xu**2*H+2*xu*yu*I+yu**2*J-X[:,None]*F-Y[:,None]*G)
            result.append(np.stack(g,axis=1))
        return np.stack(result,axis=2)
    def field(self,s,u):
        return np.concatenate([edge.reference(self.w,self.x,s[i],u[i])+self.new(s[i],u[i])@self.weight for i in np.array_split(np.arange(len(s)),max(1,(len(s)+199)//200))])
    def fields(self,s,u,*args):return np.zeros((len(s),6,3,1))

def chart(w,reg,q0,q1,q,H,h,clk,K,r,u,inner):
    sh=edge.fit.prior.parent.Shears();Q,D=bridge.evaluate(r,u,w,reg,q0,q1,q,sh,inner=inner);v=np.linalg.norm(Q,axis=1);th=np.arctan2(Q[:,1],Q[:,0]);e=Q/v[:,None];T=np.c_[-e[:,1],e[:,0]]
    dr=np.einsum("nij,nj->ni",D,e);dt=np.einsum("nij,nj->ni",D,T)/v[:,None]
    s=w.S*(1-v);cut,dc=edge.cutoff(s);shift,dd=clk.read(th)
    t=np.mod(th+cut*shift,2*np.pi);dt=(1+cut*dd)[:,None]*dt-(w.S*shift*dc)[:,None]*dr
    aa,bb,*_=H.read(v*v,h,False);A=np.sqrt((1-cut)*np.exp(aa)+cut*w.S**2)
    C=np.sqrt((1-cut)*v*v*np.exp(bb)+cut*(clk.radius*(1-float(edge.exact.KG)*s-K*s*s/2))**2)
    G=(A[:,None]*dr)[:,:,None]*(A[:,None]*dr)[:,None,:]+(C[:,None]*dt)[:,:,None]*(C[:,None]*dt)[:,None,:]
    return v,t,A[:,None]*dr,C[:,None]*dt,G

class Target:
    def __init__(self,w,H,h,clock,K,inner,reg,q0,q1,q):
        self.args=w,reg,q0,q1,q,H,h,clock,K;self.S=w.S;self.inner=inner
        tx,r0,*_=metric(H,h,w.S,clock,K,2401);self.iso=PchipInterpolator(r0,tx)
        [f]=Path("pole-return").rglob("*.npz")
        with np.load(f) as z:
            self.z=z["accepted_state"][-11:];s=z["t"];a=z["angles"];Y=z["world"];FR=z["frame"]
        sample=np.concatenate((Y,FR[...,0],FR[...,1]),axis=-1)
        self.value=RegularGridInterpolator((s,np.r_[a,2*np.pi]),np.concatenate((sample,sample[:,:1]),axis=1))
    def read(self,r,u):
        v,t,dr,dt,H=chart(*self.args,r,u,self.inner);z=self.iso(v);D=self.value(np.c_[z,t]);Y,E,T=np.split(D,3,axis=1)
        C=radials(z*z,len(self.z))[:,0]@self.z;ss=self.S*(1-v);sm=np.clip((ss-.021)/.039,0,1)
        C*=sm**3*(10-15*sm+6*sm*sm)
        P=dr[:,:,None]*E[:,None,:]+dt[:,:,None]*T[:,None,:]
        return Y,P,C,H
def raw(w,x,r,u):return edge.reference(w,x,w.S*(1-r),u)
def Rpol(u):
    c=np.cos(u);s=np.sin(u);return np.stack((np.c_[c,s],np.c_[-s,c]),axis=1)
def fit(w,x,T,qs):
    r,u=np.meshgrid(np.linspace(.002,.995,49),np.arange(86)*2*np.pi/86,indexing="ij");r=r.ravel();u=u.ravel();v=raw(w,x,r,u)
    P=np.stack((-w.S*v[:,1],v[:,2]/r[:,None]),axis=1);Y,A,C,H=T.read(r,u);Q=Rpol(u).swapaxes(1,2);xy=r[:,None]*np.c_[np.cos(u),np.sin(u)]
    shapes=[]
    for smooth,scale,poswt,focus in ((.03,0,.12,0),(.08,0,.22,0),(.045,.25,.3,0),(.055,1,.03,0),(.12,.3,.6,3),(.04,.1,.05,8),(.08,.5,1.5,1),(.018,.05,.15,5)):
        vals=[];E=Q@(A*np.exp(scale*C)[:,None,None]-P);J=Y-v[:,0]
        wt=(r+.012)*(1+focus*np.exp(-((r-.42)/.15)**2));wt/=sum(wt)
        for ax in range(3):
            f,fx,fy,fxx,fxy,fyy=qs.fields(xy[:,0],xy[:,1],ax);B=poswt**2*f.T@(wt[:,None]*f)+fx.T@(wt[:,None]*fx)+fy.T@(wt[:,None]*fy)
            for n,g in zip((1,2,1),(fxx,fxy,fyy)):B+=smooth**2*n*g.T@(wt[:,None]*g)
            B+=np.eye(len(B))*1e-10;load=poswt**2*f.T@(wt*J[:,ax])+fx.T@(wt*E[:,0,ax])+fy.T@(wt*E[:,1,ax])
            vals.append(cho_solve(cho_factor(B),load).reshape(qs.k,qs.k))
        shapes.append(vals)
    return np.array(shapes)
def grid(n,m):
    r,u=np.meshgrid(np.linspace(.0006,.99995,n),np.arange(m)*2*np.pi/m,indexing="ij");return r.ravel(),u.ravel()
class Bank:
    def __init__(self,F,T,r,u):
        V=raw(F.w,F.x,r,u);self.P=np.stack((-F.S*V[:,1],V[:,2]/r[:,None]),axis=1)
        N=F.new(F.S*(1-r),u);self.D=np.stack((-F.S*N[:,1],N[:,2]/r[:,None,None]),axis=1)
        _,_,self.dl,H=T.read(r,u);self.I=np.linalg.inv(np.linalg.cholesky(H))
    def logs(self,z,jac=False):
        P=self.I@(self.P+self.D@z[:-1]);ev,v=np.linalg.eigh(P@P.swapaxes(-1,-2))
        L=np.log(ev)-2*z[-1]*self.dl[:,None]
        if not jac:return L
        G=np.einsum("nij,njkc->nikc",self.I,self.D)
        p=v.swapaxes(1,2)@P;g=np.einsum("nji,njkc->nikc",v,G)
        j=2*np.einsum("nik,nikc->nic",p,g)/ev[:,:,None]
        return L,np.concatenate((j,np.broadcast_to(-2*self.dl[:,None,None],(len(L),2,1))),axis=-1)

def sr(V):
    p=V[:,1:3];G=p@p.swapaxes(1,2);N=np.cross(p[:,0],p[:,1]);N/=np.linalg.norm(N,axis=1)[:,None];B=np.einsum("nki,ni->nk",V[:,3:6],N)
    c=np.stack((B[:,:2],B[:,1:]),axis=1);I=np.linalg.inv(np.linalg.cholesky(G));return 1.01*np.linalg.eigvalsh(I@c@I.swapaxes(1,2))
def main():
    from scipy.interpolate import CubicSpline
    ts=time.perf_counter();w,x,H,q0,q1,q,h,reg,parent,clk,K,sh,jet=prepare();K=float(K);[f]=Path("installed-wider").rglob("*.npz")
    with np.load(f) as z:
        sh=Added(sh,z["negative_radial_difference"],float(z["negative_half_width"]),-1,sh.S);w.C=Added(w.C,z["positive_radial_difference"],float(z["positive_half_width"]),1,0);inner=float(z["material_compression"])
    qs=Open(w.S);target=Target(w,H,h,clk,K,inner,reg,q0,q1,q);cc=fit(w,x,target,qs);surface=Physical(w,x,qs,cc);surface.weight=np.zeros(len(cc));z=np.zeros(len(cc)+1)
    # Geometric test includes all mirror axes and both near-axis sides.
    rr,uu=grid(76,136);a,b=np.meshgrid(np.linspace(.0005,.9999,351),np.r_[0,.002,.01,.03,np.pi/2-np.array([0,.002,.01,.03])],indexing="ij");rr=np.r_[rr,a.ravel()];uu=np.r_[uu,b.ravel()]
    V=raw(w,x,rr,uu);DV=surface.new(w.S*(1-rr),uu);W=Bank(surface,target,*grid(77,146));J=Bank(surface,target,*grid(141,230));ind=Bank(surface,target,*grid(171,274))
    def best(B,z):v=B.logs(z);return [float(abs(v).max()),float(np.sqrt(np.mean(v*v)))]
    def curv(sigma):
        t,r,U,k=metric(H,h,w.S,clk,K,5201);v=radials(t*t,len(target.z))[:,0]@target.z;sm=np.clip((w.S*(1-r)-.021)/.039,0,1);v*=sm**3*(10-15*sm+6*sm*sm)
        cp=CubicSpline(t,v,bc_type=((1,0.),(1,0.)));lap=cp(t,2)+np.r_[cp(0,2),cp(t[1:],1)/t[1:]]
        return float(np.max(abs(np.exp(-2*sigma*v)*(k-sigma*lap/(U*U)))))
    init=dict(work=best(W,z),held=best(J,z),independent=best(ind,z),bank_focal=float(abs(sr(V)).max()))
    hist=[]
    for it in range(9):
        C=[];a=[]
        for bank in (W,J):
            L,d=bank.logs(z,True);keep=np.argsort(-np.max(abs(L),axis=1))[:1700];C.append(d[keep].reshape(-1,len(z)));a.append(L[keep].ravel())
        d=np.vstack(C);val=np.concatenate(a);A=[np.c_[d,-np.ones(len(d))],np.c_[-d,-np.ones(len(d))]];rhs=[-val,val]
        jets=V+DV@z[:-1];k=sr(jets);ids=np.flatnonzero(np.max(abs(k),axis=1)>.96)
        if len(ids):
            ds=1e-5;JJ=np.stack([(sr(jets[ids]+ds*DV[ids,:,:,i])-sr(jets[ids]-ds*DV[ids,:,:,i]))/(2*ds) for i in range(len(cc))],axis=-1).reshape(-1,len(cc));vk=k[ids].ravel();zz=np.zeros((len(vk),2))
            A.extend((np.c_[JJ,zz],np.c_[-JJ,zz]));rhs.extend((.99965-vk,.99965+vk))
        limits=np.r_[np.full(len(cc),.16),.08];ans=linprog(np.r_[np.zeros(len(z)),1.],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),bounds=list(zip(-limits,limits))+[(0,None)],method="highs")
        if not ans.success:hist.append(dict(reason=ans.message));break
        dz=ans.x[:-1];ok=False;trials=[];held=best(J,z);work=best(W,z)
        for j in range(15):
            step=2.**-j;v=z+step*dz;tr=dict(scale=step);trials.append(tr)
            work1=best(W,v);held1=best(J,v);tr.update(work=work1,held=held1)
            if work1[0]>=work[0]-1e-7 or held1[0]>=held[0]-1e-7:continue
            k=abs(sr(V+DV@v[:-1])).max(axis=1);tr["focal"]=float(max(k));tr["target_k"]=curv(v[-1])
            if tr["focal"]>=.9999 or tr["target_k"]>=.98/1.01**2:continue
            surface.weight=v[:-1];high=np.argsort(-k)[:35];refined=[]
            def price(s):
                t,a=s;v=surface.field(w.S*(1-np.array([t])),np.array([a]));return -float(abs(sr(v)).max())
            for ix in high[::2]:
                fit0=minimize(price,[rr[ix],uu[ix]],method="Nelder-Mead",bounds=[(.0002,.99995),(uu[ix]-.06,uu[ix]+.06)],options={"maxiter":45,"xatol":2e-7,"fatol":4e-9});refined.append(-fit0.fun)
            tr["refined_focal"]=float(max(refined))
            if tr["refined_focal"]>=.99995:continue
            geo=edge.two_geometry(surface,np.zeros(1),sh,jet);tr["geometry"]=geo
            if max(geo["four_sampled_ball_ratios"])>=1 or geo["sampled_centered_diameter"]>=10.09995 or geo["cap"]["max_focal"]>=1:continue
            z=v;ok=True;break
        surface.weight=z[:-1];hist.append(dict(accepted=ok,pred=ans.fun,trials=trials))
        print("GLOBAL POLE BVP PHYSICAL C2 CAP TRIAL",it,hist[-1],flush=True)
        np.savez_compressed(OUT+".npz",actual_clamped_global_modes=cc,weights=z,parent=x)
        if not ok:break
    geo=edge.two_geometry(surface,np.zeros(1),sh,jet)
    info=dict(initial=init,history=hist,final=best(ind,z),new_actual_spatial_weights=z[:-1].tolist(),new_actual_warp_weight=z[-1],whole_world=geo,observed_radial_target_curvature=curv(z[-1]),elapsed=time.perf_counter()-ts)
    Path(OUT+".json").write_text(json.dumps(info,separators=(",",":"),allow_nan=False))
    print("GENUINE C2 CAP AFTER THE WHOLE POLAR BOUNDARY SOLVE",json.dumps(info,separators=(",",":")),flush=True)
if __name__=="__main__":main()
