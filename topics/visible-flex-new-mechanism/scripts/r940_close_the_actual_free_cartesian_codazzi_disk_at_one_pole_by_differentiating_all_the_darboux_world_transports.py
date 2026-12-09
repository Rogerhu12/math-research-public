"""Global disk compatibility of the actual radial Darboux integrations and the three regular shape fields."""
from pathlib import Path
import json,time
import numpy as np
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from r940_solve_the_complete_regular_cartesian_codazzi_gauss_system_with_a_free_radial_conformal_metric_and_the_actual_full_spatial_rim import Model,prepare,edge,rim
OUT="actual-regular-pole-and-moving-radial-darboux-loop-closure-of-the-wide-disk"
def jacleft(v):
    mag=np.linalg.norm(v,axis=1)
    x,y,z=v.T;O=np.zeros((len(v),3,3));O[:,0,1]=-z;O[:,1,0]=z;O[:,0,2]=y;O[:,2,0]=-y;O[:,1,2]=-x;O[:,2,1]=x
    a=np.empty_like(mag);b=a.copy();i=mag>.001;s=mag[i];a[i]=(1-np.cos(s))/(s*s);b[i]=(s-np.sin(s))/(s**3);s=mag[~i]**2;a[~i]=.5-s/24+s*s/720;b[~i]=1/6-s/120+s*s/5040
    return np.eye(3)[None,:,:]+a[:,None,None]*O+b[:,None,None]*(O@O)
def skew(v):
    x,y,z=v.T;O=np.zeros((len(v),3,3));O[:,0,1]=-z;O[:,1,0]=z;O[:,0,2]=y;O[:,2,0]=-y;O[:,1,2]=-x;O[:,2,1]=x;return O
class Closing:
    def __init__(self,m):
        self.m=m;ang=m.Ang;self.n=len(m.t);self.d=len(ang);n=self.n;d=self.d;self.nv=m.slices[-1]
        self.bl=np.stack([np.ones(d)]+[f(k*ang) for k in range(1,11) for f in (np.cos,np.sin)])/d
        self.bd=np.stack([np.zeros(d)]+[v for k in range(1,11) for v in (-k*np.sin(k*ang),k*np.cos(k*ang))])/d
        self.rings=set(int(z*(n-1)) for z in (.13,.27,.43,.60,.76,.89))
        self.trace=rim(ang,m.C,m.clk,m.K)
        self.det=np.linalg.det(self.trace[1]);assert np.max(abs(abs(self.det)-1))<1e-8
        self.fixed=np.zeros((n,d,2,self.nv))
        for k,B in enumerate(m.ops):
            b=B[0].toarray().reshape(n,d,-1);c=np.cos(2*ang)[None,:,None];s=np.sin(2*ang)[None,:,None]
            sl=slice(m.slices[k],m.slices[k+1])
            if k==0:self.fixed[:,:,0,sl]=b
            if k==1:self.fixed[:,:,0,sl]=c*b;self.fixed[:,:,1,sl]=-s*b
            if k==2:self.fixed[:,:,0,sl]=s*b;self.fixed[:,:,1,sl]=c*b
        self.rowscale=np.r_[np.ones(1),np.repeat(1/np.sqrt(1+np.arange(1,11)**2),2)]
        self.rad=m.R[:,0].reshape(n,d,-1)[:,0];self.key=None
    def eval(self,z):
        if self.key is not None and np.array_equal(z,self.key):return self.res,self.J,self.record
        m=self.m;n=self.n;d=self.d;p=self.nv;ang=m.Ang;sl=slice(m.slices[-2],None)
        H,U,V=m.val(z)[:3];Q=(U+1j*V).reshape(n,d)*np.exp(-2j*ang);a=H.reshape(n,d)+Q.real;b=Q.imag
        warp=m.U*np.exp(self.rad@z[sl]);X=self.trace[0].copy();fr=self.trace[1].copy()
        eta=np.zeros((d,3,p));dX=eta.copy();rr=[];JJ=[];max_ring=0.;XYZ=[X.copy()];RF=[fr.copy()]
        for j in range(n-2,-1,-1):
            dt=m.t[j]-m.t[j+1];dl=dt*(warp[j]+warp[j+1])/2
            ddl=np.zeros(p);ddl[sl]=dt*(warp[j]*self.rad[j]+warp[j+1]*self.rad[j+1])/2
            v=.5*np.column_stack((b[j]+b[j+1],-a[j]-a[j+1],np.zeros(d)))
            D=self.fixed[j]+self.fixed[j+1];dv=.5*np.stack((D[:,1],-D[:,0],np.zeros_like(D[:,0])),axis=1)
            om=dl*v;dom=dl*dv+v[:,:,None]*ddl
            rot=Rotation.from_rotvec(om/2).as_matrix();mid=fr@rot;e=mid[:,:,0]
            deta=(self.det[:,None,None]*(fr@jacleft(om)))@dom
            Qmid=eta+(self.det[:,None,None]*(fr@jacleft(om/2)))@(dom/2)
            dX+=e[:,:,None]*ddl-dl*(skew(e)@Qmid)
            X=X+dl*e;fr=mid@rot;eta+=deta;XYZ.append(X.copy());RF.append(fr.copy())
            if j in self.rings:
                c=m.t[j]*warp[j];T=fr[:,:,1];f=self.bd@X+c*(self.bl@T)
                J=np.einsum("ai,ijk->ajk",self.bd,dX)+c*np.einsum("ai,ijk->ajk",self.bl,-skew(T)@eta)
                J[:,:,sl]+=c*(self.bl@T)[:,:,None]*self.rad[j]
                max_ring=max(max_ring,float(abs(f).max()))
                rr.append((self.rowscale[:,None]*f).ravel());JJ.append((self.rowscale[:,None,None]*J).reshape(-1,p))
        center=X.mean(axis=0);Y=X-center;pole=float(np.linalg.norm(Y,axis=1).max())
        rr.append((Y/np.sqrt(d)).ravel());JJ.append(((dX-dX.mean(axis=0))/np.sqrt(d)).reshape(-1,p))
        self.res=np.concatenate(rr);self.J=np.vstack(JJ);self.key=z.copy();self.world=np.array(XYZ[::-1]);self.frame=np.array(RF[::-1])
        self.record=dict(pole_enclosing_radius=pole,maximum_weak_angular_return=max_ring,minimum_axis_extents=(self.world.reshape(-1,3).max(axis=0)-self.world.reshape(-1,3).min(axis=0)).tolist())
        return self.res,self.J,self.record
def run():
    start=time.perf_counter();w,x,B,q0,q1,q,h,reg,parent,clk,K,sh,jet=prepare();C=edge.actual_rim();K=float(K)
    m=Model(B,h,w.S,clk,K,C,43,84,include_pole=True);g=Closing(m)
    [f]=Path("previous-free-disk").rglob("*.npz")
    with np.load(f) as old:z=old["accepted_state"]
    rng=np.random.default_rng(1126);ray=rng.normal(size=len(z));ray/=np.linalg.norm(ray);eps=2e-6
    j=g.eval(z)[1]@ray;fp=(g.eval(z+eps*ray)[0]-g.eval(z-eps*ray)[0])/(2*eps)
    fd=float(np.linalg.norm(fp-j)/max(1e-12,np.linalg.norm(fp)))
    if fd>1e-5:raise ArithmeticError(("full radial world closure derivative",fd))
    history=[];initial=g.eval(z)[2];base=m.report(z);lb=np.r_[np.full(m.slices[-2],-np.inf),np.full(m.size[-1],-.28)]
    for weight in (7.,21.,52.):
        def fun(v):return np.r_[m.f(v),weight*g.eval(v)[0]]
        def jac(v):return vstack((m.jac(v),csr_matrix(weight*g.eval(v)[1])),format="csr")
        sol=least_squares(fun,z,jac=jac,bounds=(lb,-lb),max_nfev=26,tr_solver="lsmr",tr_options={"maxiter":155,"atol":1e-7,"btol":1e-7},x_scale="jac")
        z=sol.x;last=dict(weight=weight,field=m.report(z),world=g.eval(z)[2]);history.append(last);print("POLAR WORLD AND DEFECT STEP",last,flush=True)
        np.savez_compressed(OUT+".npz",accepted_state=z,world=g.world,frame=g.frame)
    mm=Model(B,h,w.S,clk,K,C,91,160,include_pole=True);gg=Closing(mm);final=gg.eval(z)[2]
    result=dict(physical_parent=48368042985,shape_parent=48384405274,position_fd_relative=fd,start_field=base,start_position=initial,history=history,independent_field=mm.report(z),independent_position=final,elapsed=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False));np.savez_compressed(OUT+".npz",accepted_state=z,world=gg.world,frame=gg.frame,t=mm.t,r=mm.r,angles=mm.Ang)
    print("COMPLETE FREE RADIAL METRIC AND RECONSTRUCTED GLOBAL POLE",json.dumps(result,separators=(",",":")),flush=True)
if __name__=="__main__":run()
