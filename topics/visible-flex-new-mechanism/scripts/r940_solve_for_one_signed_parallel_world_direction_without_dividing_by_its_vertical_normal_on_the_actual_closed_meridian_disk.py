"""Global signed vertical section on the actual seventh meridian cap, with its bounded-curvature warp."""
from pathlib import Path
import json,time
import numpy as np
from scipy.interpolate import BSpline,CubicSpline,PchipInterpolator,RegularGridInterpolator
from scipy.integrate import cumulative_simpson
from scipy.sparse import csr_matrix,hstack,vstack,diags
from scipy.sparse.linalg import lsqr
from scipy.optimize import least_squares
import r940_solve_the_complete_regular_cartesian_codazzi_gauss_system_with_a_free_radial_conformal_metric_and_the_actual_full_spatial_rim as cart
from r940_close_the_actual_free_cartesian_codazzi_disk_at_one_pole_by_differentiating_all_the_darboux_world_transports import Closing
from r940_follow_the_inverse_of_the_whole_positive_disk_chart_before_selecting_the_common_unit_meridians_and_their_actual_warp import core,edge,prepare
OUT="actual-signed-world-connection-on-the-whole-flat-pole-to-true-rim-disk"
def parity(X,Y,m,sx,sy):
    knots=np.r_[np.full(4,-1.),np.linspace(-1,1,m-2)[1:-1],np.ones(4)];sp=BSpline(knots,np.eye(m),3)
    def axis(a,sg):
        u=sp(a);v=sp(a,1);n=m//2
        def fold(M):
            A=M[:,:n]+sg*M[:,::-1][:,:n];return np.c_[A,M[:,n]] if m%2 and sg>0 else A
        return fold(u),fold(v)
    A,Ax=axis(X,sx);B,By=axis(Y,sy);f=1-X*X-Y*Y
    def prod(a,b):return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)
    p=prod(A,B);return [csr_matrix(F) for F in (f[:,None]*p,f[:,None]*prod(Ax,B)-2*X[:,None]*p,f[:,None]*prod(A,By)-2*Y[:,None]*p)]
class Prior:
    def __init__(self,clk,K,curve):
        [p]=Path("seventh-meridian").rglob("*.json");[f]=Path("seventh-meridian").rglob("*.npz")
        data=json.loads(p.read_text());c=data["independent"]["targets"][-1]["coefficients"]
        with np.load(f) as z:s=z["ell"];Y=z["world"];T=z["meridian"]
        n,m=T.shape[:2];u=np.arange(m)*2*np.pi/m;L=s[-1];end=L-1/64;kg=float(edge.exact.KG)
        knot=np.linspace(.04,end,41);spl=BSpline(np.r_[np.full(3,.04),knot,np.full(3,end)],c,3)
        l=np.unique(np.r_[np.linspace(0,L,18001),knot]);ss=L-l
        C=np.where(l<=.04,l,np.where(l>=end,clk.radius*(1-kg*ss-K*ss*ss/2),spl(l)))
        Cp=np.where(l<=.04,1.,np.where(l>=end,clk.radius*(kg+K*ss),spl(l,1)));dd=np.where(l<=.04,0.,np.where(l>=end,-clk.radius*K,spl(l,2)));d=np.zeros_like(l);d[1:]=1/C[1:]-1/l[1:]
        a=cumulative_simpson(d,x=l,initial=0);t=l/L*np.exp(a-a[-1]);warp=np.r_[L*np.exp(a[-1]),C[1:]/t[1:]];self.warp=PchipInterpolator(t,warp)
        self.lp=PchipInterpolator(t,np.r_[0.,(Cp[1:]-1)/t[1:]]);self.k=PchipInterpolator(t,np.r_[0.,-dd[1:]/C[1:]]);self.s=PchipInterpolator(t,l);self.c=curve;self.clock=clk;self.K=K
        D=core.angular(Y,1);B=np.sum(D*T,axis=2);normal=core.unit(np.cross(T,D));_,fr,_,_=cart.rim(u,curve,clk,K);sign=np.sign(np.mean(np.sum(normal[-1]*fr[:,:,2],axis=1)))
        normal*=sign;R=D-B[:,:,None]*T;length=core.norm(R);length[0]=1.;V=R/length[:,:,None];rad=CubicSpline(s,T,axis=0)(s,1)
        a=np.sum(rad*normal,axis=2);j=(np.sum(core.angular(T,1)*normal,axis=2)-B*a)/length
        c=(np.sum(core.angular(Y,2)*normal,axis=2)-2*B*j*length-B*B*a)/length**2
        Q=((a-c)/2+1j*j)*np.exp(2j*u);H=(a+c)/2;co,si=np.cos(u),np.sin(u)
        Z=np.stack((H,Q.real,Q.imag,T[:,:,1]*co-V[:,:,1]*si,T[:,:,1]*si+V[:,:,1]*co,normal[:,:,1]),axis=-1)
        Z[0]=Z[1].mean(axis=0);self.sample=RegularGridInterpolator((s,np.r_[u,2*np.pi]),np.concatenate((Z,Z[:,:1]),axis=1))
        self.source=dict(sign=float(sign),actual_vertical_range=[float(normal[1:,:,1].min()),float(normal[1:,:,1].max())],rim_vertical_range=[float(normal[-1,:,1].min()),float(normal[-1,:,1].max())],curvature=[float(self.k(t).min()),float(self.k(t).max())])
class System:
    def __init__(self,args,prior,n,m):
        w,B,h,clk,K,C=args;self.md=cart.Model(B,h,w.S,clk,K,C,n,m,include_pole=True);md=self.md
        t=md.t;u=md.Ang;rho=np.repeat(prior.warp(t),m);md.U=prior.warp(t);md.oldK=np.repeat(prior.k(t),m);md.iU2=1/rho**2
        md.lx=(prior.lp(t)[:,None]*np.cos(u)).ravel();md.ly=(prior.lp(t)[:,None]*np.sin(u)).ravel();md.W=np.sqrt(np.maximum(.012,np.repeat(t,m)*rho**2));md.W/=np.sqrt(np.mean(md.W**2));self.rho=rho
        ui=np.arange(2048)*2*np.pi/2048;_,fr,*_=cart.rim(ui,C,clk,K);co,si=np.cos(ui),np.sin(ui);v=fr[:,1,:]
        self.V0=np.stack([cart.harmonic(k,t,u) for k in (v[:,0]*co-v[:,1]*si,v[:,0]*si+v[:,1]*co,v[:,2])],axis=1)
        self.Vops=[parity(md.X,md.Y,17,*sg) for sg in ((-1,1),(1,-1),(1,1))];self.ops=md.ops+self.Vops
        self.sizes=[x[0].shape[1] for x in self.ops]+[11];self.slices=np.cumsum([0,*self.sizes]);self.P=self.slices[-1];M=len(md.X);self.Z=csr_matrix((M,self.P))
        def pad(x,k):
            left=self.slices[k];return hstack((csr_matrix((M,left)),csr_matrix(x),csr_matrix((M,self.P-self.slices[k+1]))),format="csr")
        self.sp=[[pad(z,j) for z in b] for j,b in enumerate(self.ops)];self.jl=pad(md.R[:,0],6);self.jx=pad(md.dx,6);self.jy=pad(md.dy,6);self.jlap=pad(md.R[:,2],6)
        self.initial=np.zeros(self.P);rs=prior.s(t);pts=np.stack(np.meshgrid(rs,u,indexing="ij"),axis=-1).reshape(-1,2);Vprior=prior.sample(pts)
        self.base=np.concatenate((md.old,self.V0),axis=1)
        for j,op in enumerate(self.ops):
            dz=Vprior[:,j]-self.base[:,j,0];self.initial[self.slices[j]:self.slices[j+1]]=lsqr(op[0],dz,atol=2e-9,btol=2e-9,damp=.02,iter_lim=160)[0]
        self.g=Closing(md)
    def oldz(self,z):return np.r_[z[:self.slices[3]],z[self.slices[-2]:]]
    def evaluate(self,z,deriv=False,report=False):
        m=self.md;cells=self.base.copy()
        for i,b in enumerate(self.ops):
            w=z[self.slices[i]:self.slices[i+1]];cells[:,i,:]+=np.column_stack([v@w for v in b])
        H,U,B,p,q,v=cells[:,:,0].T;px,qx,vx=cells[:,3:,1].T;py,qy,vy=cells[:,3:,2].T
        controls=z[self.slices[6]:];l=m.R[:,0]@controls;rho=self.rho*np.exp(l);lx=m.lx+m.dx@controls;ly=m.ly+m.dy@controls
        ds=m.iU2*np.exp(-2*l);pp=m.R[:,2]@controls;K=m.oldK*np.exp(-2*l)-ds*pp
        A=H+U;C=H-U;P=A*p+B*q;Q=B*p+C*q
        conn=[px+ly*q-rho*v*A,qx-ly*p-rho*v*B,vx+rho*P,py-lx*q-rho*v*B,qy+lx*p-rho*v*C,vy+rho*Q]
        mag=np.hypot(U,B);foc=abs(H)+mag;gauss=H*H-mag*mag-K;no=p*p+q*q+v*v-1
        if report:return dict(connection_peak=float(np.max(np.linalg.norm(np.stack(conn)/rho,axis=0))),connection_RMS=float(np.sqrt(np.mean((np.stack(conn)/rho)**2))),Gauss_peak=float(max(abs(gauss))),Gauss_RMS=float(np.sqrt(np.mean(gauss**2))),unit_peak=float(max(abs(no))),focal=float(1.01*max(foc)),K=[float(min(K)),float(max(K))],vertical_range=[float(min(v)),float(max(v))])
        W=m.W;J=[];rows=[]
        def row(s,w,j=None):
            rows.append(w*s)
            if deriv:J.append(diags(w)@j)
        if deriv:
            (jh,_,_),(ju,_,_),(jb,_,_),(jp,jpx,jpy),(jq,jqx,jqy),(jv,jvx,jvy)=self.sp
            def mul(v,M):return diags(v)@M
            ja=jh+ju;jc=jh-ju;jl,jx,jy=self.jl,self.jx,self.jy
            def prod(z,dz):return mul(rho*z,jl)+mul(rho,dz)
            jj=[jpx+mul(ly,jq)+mul(q,jy)-prod(v*A,mul(A,jv)+mul(v,ja)),
                 jqx-mul(ly,jp)-mul(p,jy)-prod(v*B,mul(B,jv)+mul(v,jb)),
                 jvx+prod(P,mul(p,ja)+mul(q,jb)+mul(A,jp)+mul(B,jq)),
                 jpy-mul(lx,jq)-mul(q,jx)-prod(v*B,mul(B,jv)+mul(v,jb)),
                 jqy+mul(lx,jp)+mul(p,jx)-prod(v*C,mul(C,jv)+mul(v,jc)),
                 jvy+prod(Q,mul(p,jb)+mul(q,jc)+mul(B,jp)+mul(C,jq))]
            jK=mul(-2*K,jl)-mul(ds,self.jlap);jg=mul(2*H,jh)-mul(2*U,ju)-mul(2*B,jb)-jK
            jf=mul(np.sign(H),jh)+mul(U/np.maximum(mag,1e-10),ju)+mul(B/np.maximum(mag,1e-10),jb)
            jn=2*(mul(p,jp)+mul(q,jq)+mul(v,jv))
        for j,r in enumerate(conn):row(r,W/self.rho,jj[j] if deriv else None)
        row(gauss,2*W,jg if deriv else None);row(no,.95*W,jn if deriv else None)
        row(np.maximum(foc-1/1.01,0),8*W,diags(foc>1/1.01,dtype=float)@jf if deriv else None)
        row(np.maximum(abs(K)-.97/1.01**2,0),5*W,diags(np.sign(K)*(abs(K)>.97/1.01**2))@jK if deriv else None)
        v0,j0,_=self.g.eval(self.oldz(z))
        R=np.c_[j0[:,:self.slices[3]],np.zeros((len(j0),self.slices[-2]-self.slices[3])),j0[:,self.slices[3]:]]
        rows.append(self.close_wt*v0)
        if deriv:J.append(self.close_wt*csr_matrix(R))
        rows.append(.001*z)
        if deriv:J.append(.001*diags(np.ones(self.P)))
        return vstack(J,format="csr") if deriv else np.concatenate(rows)
def main():
    st=time.perf_counter();w,x,B,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim();pr=Prior(clk,K,C)
    system=System((w,B,h,clk,K,C),pr,39,72);system.close_wt=2.;z=system.initial.copy();before=system.evaluate(z,report=True);p0=system.g.eval(system.oldz(z))[2]
    rg=np.random.default_rng(137);v=rg.normal(size=len(z));v/=np.linalg.norm(v);eps=2e-6
    delta=(system.evaluate(z+eps*v)-system.evaluate(z-eps*v))/(2*eps);fd=float(np.linalg.norm(delta-system.evaluate(z,True)@v)/np.linalg.norm(delta))
    print("SIGNED CONNECTION INITIAL",pr.source,before,p0,fd,flush=True)
    if fd>1e-4:raise ArithmeticError(("signed disk JVP",fd))
    history=[];lb=np.r_[np.full(system.slices[-2],-np.inf),np.full(11,-.16)]
    for a in (4.,15.,36.):
        system.close_wt=a
        sol=least_squares(lambda x:system.evaluate(x),z,jac=lambda x:system.evaluate(x,True),method="trf",tr_solver="lsmr",tr_options={"atol":1e-6,"btol":1e-6,"maxiter":110},x_scale="jac",bounds=(lb,-lb),max_nfev=23)
        z=sol.x;state=system.g.eval(system.oldz(z))[2];history.append(dict(weight=a,fields=system.evaluate(z,report=True),world=state));print("GENUINE SIGNED SECTION AND FULL WORLD",history[-1],flush=True);np.savez_compressed(OUT+".npz",state=z,world=system.g.world,frame=system.g.frame)
    fine=System((w,B,h,clk,K,C),pr,93,184);fine.close_wt=36.;rec=fine.evaluate(z,report=True);sp=fine.g.eval(fine.oldz(z))[2];sp["maximum_centered_diameter"]=float(2*core.norm(fine.g.world).max())
    out=dict(parent=48389385365,reference=pr.source,initial=before,initial_pole=p0,differential_relative=fd,history=history,independent_fields=rec,independent_world=sp,seconds=time.perf_counter()-st)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False));np.savez_compressed(OUT+".npz",state=z,t=fine.md.t,angles=fine.md.Ang,world=fine.g.world,frame=fine.g.frame)
    print("ENTIRE REGULAR SIGNED SECTION AND INDEPENDENT RADIAL WORLD",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
