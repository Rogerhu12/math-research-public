"""Return the full Cartesian pole frame, every sampled position bound, and both radial defect primitives."""
from pathlib import Path
import numpy as np,json,time
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from scipy.integrate import cumulative_trapezoid
from r940_solve_for_one_signed_parallel_world_direction_without_dividing_by_its_vertical_normal_on_the_actual_closed_meridian_disk import System,Prior,prepare,edge,core
from r940_close_the_actual_free_cartesian_codazzi_disk_at_one_pole_by_differentiating_all_the_darboux_world_transports import jacleft,skew
OUT="one-cartesian-pole-frame-and-diameter-on-the-actual-signed-regular-cap"
class Pole:
    def __init__(self,sys):
        self.s=sys;self.m=sys.md;self.cl=sys.g;self.last=None
    def evaluate(self,z):
        if self.last is not None and np.array_equal(z,self.last):return self.res,self.j,self.stats
        m=self.m;g=self.cl;v0=self.s.oldz(z);t=m.t;n=len(t);angles=m.Ang;na=len(angles);p=len(v0);sl=slice(m.slices[-2],None)
        h,u,v=m.val(v0)[:3];q=(u+1j*v).reshape(n,na)*np.exp(-2j*angles);a=h.reshape(n,na)+q.real;b=q.imag
        warp=m.U*np.exp(g.rad@v0[sl]);X=g.trace[0].copy();fr=g.trace[1].copy();eta=np.zeros((na,3,p));dX=eta.copy();xy=[X.copy()]
        rr=[];JJ=[];top=0.;kD=np.arange(n-1,-1,-2);scale=1/np.sqrt(len(kD)*na);ctr=3.5
        for i in range(n-2,-1,-1):
            dt=t[i]-t[i+1];dl=dt*(warp[i]+warp[i+1])/2;ddl=np.zeros(p);ddl[sl]=dt*(warp[i]*g.rad[i]+warp[i+1]*g.rad[i+1])/2
            VV=.5*np.column_stack((b[i]+b[i+1],-a[i]-a[i+1],np.zeros(na)));D=g.fixed[i]+g.fixed[i+1];dv=.5*np.stack((D[:,1],-D[:,0],np.zeros_like(D[:,0])),axis=1)
            om=dl*VV;dom=dl*dv+VV[:,:,None]*ddl;rot=Rotation.from_rotvec(om/2).as_matrix();mid=fr@rot;ee=mid[:,:,0]
            de=(g.det[:,None,None]*(fr@jacleft(om)))@dom;half=eta+(g.det[:,None,None]*(fr@jacleft(om/2)))@(dom/2)
            dX+=ee[:,:,None]*ddl-dl*(skew(ee)@half);X=X+dl*ee;fr=mid@rot;eta+=de;xy.append(X.copy())
            rn=core.norm(X);top=max(top,float(rn.max()))
            if i in kD:
                over=rn>5.025;rr.append(ctr*scale*np.maximum(rn-5.025,0));JJ.append(ctr*scale*over[:,None]*np.einsum("ni,nij->nj",X/rn[:,None],dX))
        co,si=np.cos(angles),np.sin(angles);R=np.zeros((na,3,3));R[:,0,0]=co;R[:,1,0]=-si;R[:,0,1]=si;R[:,1,1]=co;R[:,2,2]=1
        cart=fr@R;mean=cart.mean(axis=0);A,S,bt=np.linalg.svd(mean);O=A@bt;rel=cart@O.T
        if np.linalg.det(rel).min()<0:raise ArithmeticError("change of pole frame orientation")
        spread=Rotation.from_matrix(rel).magnitude();dA=np.stack([-skew(cart[:,:,j])@eta for j in range(3)],axis=2)
        rr.append(((cart-mean)/np.sqrt(na)).ravel());JJ.append(((dA-dA.mean(axis=0))/np.sqrt(na)).reshape(-1,p))
        # The recovered full frame must coexist with the actual single pole at a macroscopic admissible height.
        center=X.mean(axis=0);dcenter=dX.mean(axis=0);hi=max(0.,abs(center[1])-5.02)
        if hi:dy=np.sign(center[1])*dcenter[1]
        else:dy=np.zeros(p)
        rr.append(np.array([2*hi]));JJ.append(2*dy[None,:])
        self.res=np.concatenate(rr);J=np.vstack(JJ);self.j=csr_matrix(np.c_[J[:,:m.slices[-2]],np.zeros((len(J),self.s.slices[6]-self.s.slices[3])),J[:,m.slices[-2]:]])
        self.world=np.array(xy[::-1]);self.pose=cart;self.fixed=O;self.stats=dict(max_centered_D=2*top,pole=center.tolist(),angle_spread=float(spread.max()),mean_frame_singular_values=S.tolist(),pose_RMS=float(np.sqrt(np.mean((cart-mean)**2))))
        self.last=z.copy();return self.res,self.j,self.stats
def defect(sys,z):
    m=sys.md;v=sys.oldz(z);h,u,b,lx,ly,k,ds,c1,c2,gg,_,_=m.val(v);n=len(m.t);na=len(m.Ang);U=np.exp((m.R[:,0]@v[m.slices[-2]:]).reshape(n,na)[:,0])*m.U
    r=np.sqrt(gg**2+ds*(c1**2+c2**2)).reshape(n,na);s=cumulative_trapezoid(U,m.t,initial=0);C=m.t*U
    src=C[:,None]*r;f=cumulative_trapezoid(cumulative_trapezoid(src,s,axis=0,initial=0),s,axis=0,initial=0)
    b=cumulative_trapezoid(cumulative_trapezoid(src[::-1],s[::-1],axis=0,initial=0),s[::-1],axis=0,initial=0)[::-1]
    d=f[1:]/C[1:,None];return dict(full_curvature_peak=float(r.max()),pole_to_disk_angular_vector_bound_sample=float(d.max()),terminal_integrated_angle_connection_sample=float(cumulative_trapezoid(src,s,axis=0,initial=0)[-1].max()),two_ended_bound_if_poles_match=float(np.max(np.minimum(f,b)[1:]/C[1:,None])))
def setup(args,pr,n,m,z):
    s=System(args,pr,n,m);s.close_wt=20.;g=Pole(s);return s,g
def run():
    start=time.perf_counter();w,x,B,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim();pr=Prior(clk,K,C);args=w,B,h,clk,K,C
    [f]=Path("signed-return").rglob("*.npz")
    with np.load(f) as z0:z=z0["state"]
    s,g=setup(args,pr,43,84,z);rng=np.random.default_rng(271);v=rng.normal(size=len(z));v/=np.linalg.norm(v);ep=1e-6
    delta=(g.evaluate(z+ep*v)[0]-g.evaluate(z-ep*v)[0])/(2*ep);pred=g.evaluate(z)[1]@v;fd=float(np.linalg.norm(pred-delta)/np.linalg.norm(delta))
    if fd>1e-5:raise ArithmeticError(("actual pose/diameter variation",fd))
    first=dict(pose=g.evaluate(z)[2],world=s.g.eval(s.oldz(z))[2],defect=defect(s,z));hist=[];lb=np.r_[np.full(s.slices[-2],-np.inf),np.full(11,-.16)]
    for weight in (12.,38.,100.):
        s.close_wt=.50*weight
        def fun(z):return np.r_[s.evaluate(z),weight*g.evaluate(z)[0]]
        def jac(z):return vstack((s.evaluate(z,True),weight*g.evaluate(z)[1]),format="csr")
        inv=least_squares(fun,z,jac=jac,method="trf",tr_solver="lsmr",tr_options={"maxiter":155,"atol":2e-6,"btol":2e-6},x_scale="jac",bounds=(lb,-lb),max_nfev=24);z=inv.x
        hist.append(dict(weight=weight,pose=g.evaluate(z)[2],field=s.evaluate(z,report=True),world=s.g.eval(s.oldz(z))[2]));np.savez_compressed(OUT+".npz",state=z,world=g.world,pole_cartesian=g.pose)
        print("ACTUAL CARTESIAN POLE FRAME AND FULL WORLD",hist[-1],flush=True)
    fine,g2=setup(args,pr,97,172,z);shape=fine.evaluate(z,report=True);position=fine.g.eval(fine.oldz(z))[2];pose=g2.evaluate(z)[2];audit=defect(fine,z)
    info=dict(seed=48392944892,differential_relative=fd,initial=first,history=hist,independent=dict(shape=shape,position=position,pose=pose,curvature_primitives=audit),seconds=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(info,separators=(",",":"),allow_nan=False));np.savez_compressed(OUT+".npz",state=z,world=fine.g.world,frame=fine.g.frame,t=fine.md.t,angles=fine.md.Ang,pole_cartesian=g2.pose,mean_polar_frame=g2.fixed)
    print("INDEPENDENT TRUE POLE POSE AND CURVATURE PRIMITIVES",json.dumps(info,separators=(",",":")),flush=True)
if __name__=="__main__":run()
