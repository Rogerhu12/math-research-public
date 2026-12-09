"""Use the true rim to impose signed area, mean curvature and Gauss-map distribution on the entire cap."""
from pathlib import Path
import time,json
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.integrate import simpson
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import least_squares
from r940_enforce_one_actual_cartesian_pole_frame_the_full_centered_diameter_and_the_true_two_sided_radial_development_defect_on_the_signed_disk import Pole,defect
from r940_solve_for_one_signed_parallel_world_direction_without_dividing_by_its_vertical_normal_on_the_actual_closed_meridian_disk import System,Prior,prepare,edge,core,cart
OUT="the-actual-rim-three-signed-fluxes-and-full-zonal-gauss-distribution-on-the-regular-pole-cap"

def boundary(clk,K,C,n):
    u=np.arange(n)*2*np.pi/n;X,F,H,q=cart.rim(u,C,clk,K);N=F[:,:,2];nu=N[:,1];sign=float(np.sign(np.linalg.det(F).mean()));du=2*np.pi/n
    D=core.angular(X[None],1)[0];DN=core.angular(N[None],1)[0];daz=np.cross(N,DN)[:,1]/(1-nu*nu)
    endC=clk.radius*float(edge.exact.KG);integral=2*np.pi*(1-endC)
    winding=(sign*integral+np.sum((1+nu)*daz)*du)/(4*np.pi)
    targets=[.5*sign*np.sum(np.cross(X,D)[:,1])*du,-.5*sign*np.sum(np.cross(N,D)[:,1])*du]
    for j in range(1,13):targets.append(sign*np.sum(Legendre.basis(j).deriv()(nu)*np.cross(N,DN)[:,1])*du/(j*(j+1)))
    def above(radius):
        # A cap at the north pole of the normal sphere, with a finite boundary crossing correction.
        nmax=round(winding);return sign*(2*np.pi*nmax*(1-radius)-np.maximum(nu-radius,0)@daz*du)
    return np.array(targets),dict(degree_north=float(winding),normal_y=[float(nu.min()),float(nu.max())],orientation=sign,Gauss_Bonnet=integral,angular_winding=float(daz.sum()/n),above={str(a):float(above(a)) for a in (-.8,-.5,0.,.25,.5,.75)})

class Moments:
    def __init__(self,sys,values):
        self.s=sys;self.targets=values;n=len(sys.md.t);m=len(sys.md.Ang);w=simpson(np.eye(n),x=sys.md.t,axis=0)*sys.md.t*(2*np.pi/m)
        self.w=np.repeat(w,m);self.scale=np.r_[max(1,abs(values[0])),max(1,abs(values[1])),np.full(12,2*np.pi)];self.last=None
    def evaluate(self,z):
        if self.last is not None and np.array_equal(z,self.last):return self.values,self.matrix,self.report
        s=self.s;m=s.md;c=z[s.slices[6]:];H=s.base[:,0,0]+s.ops[0][0]@z[s.slices[0]:s.slices[1]]
        nu=s.base[:,5,0]+s.ops[5][0]@z[s.slices[5]:s.slices[6]]
        rho=s.rho*np.exp(m.R[:,0]@c);mass=self.w*rho**2
        # K dA = (K_base rho_base^2 - Laplacian delta log rho) dx dy.
        kd=self.w*(m.oldK*s.rho**2-m.R[:,2]@c)
        jh=s.sp[0][0];jn=s.sp[5][0];jac=[(mass@jn)+((2*mass*nu)@s.jl),(mass*nu)@jh+(mass*H)@jn+(2*mass*H*nu)@s.jl]
        actual=[mass@nu,(mass*H)@nu]
        for j in range(1,13):
            poly=Legendre.basis(j);P=poly(nu);actual.append(kd@P);jac.append((kd*poly.deriv()(nu))@jn-(self.w*P)@s.jlap)
        error=(actual-self.targets)/self.scale
        self.last=z.copy();self.values=error;self.matrix=csr_matrix(np.stack(jac)/self.scale[:,None]);self.report=dict(targets=self.targets.tolist(),actual=np.asarray(actual).tolist(),max_scaled_error=float(abs(error).max()),positive_gauss=float(np.maximum(kd,0).sum()),negative_gauss=float(np.maximum(-kd,0).sum()),above={str(a):float(kd[nu>a].sum()) for a in (-.8,-.5,0.,.25,.5,.75)})
        return self.values,self.matrix,self.report

def main():
    ts=time.perf_counter();w,x,B,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim();pr=Prior(clk,K,C);args=w,B,h,clk,K,C
    targets,rim=boundary(clk,K,C,4096);target2,rim2=boundary(clk,K,C,8192)
    file,=Path("cartesian-pose").rglob("*.npz")
    with np.load(file) as f:z=f["state"]
    S=System(args,pr,47,80);g=Pole(S);M=Moments(S,target2);S.close_wt=20.
    random=np.random.default_rng(1459).standard_normal(len(z));random/=np.linalg.norm(random);ep=1e-5
    a=M.evaluate(z+ep*random)[0];b=M.evaluate(z-ep*random)[0];J=M.evaluate(z)[1];fd=float(np.linalg.norm((a-b)/(2*ep)-J@random)/max(1e-12,np.linalg.norm(J@random)))
    if fd>3e-6:raise ArithmeticError(("true boundary flux differential",fd))
    initial=dict(shape=S.evaluate(z,report=True),moments=M.evaluate(z)[2],pole=g.evaluate(z)[2]);history=[]
    lb=np.r_[np.full(S.slices[-2],-np.inf),np.full(11,-.16)]
    for wt in (12.,40.,115.):
        def fun(z):return np.r_[S.evaluate(z),32*g.evaluate(z)[0],wt*M.evaluate(z)[0]]
        def jac(z):return vstack((S.evaluate(z,True),32*g.evaluate(z)[1],wt*M.evaluate(z)[1]),format="csr")
        res=least_squares(fun,z,jac=jac,method="trf",tr_solver="lsmr",tr_options={"atol":2e-6,"btol":2e-6,"maxiter":165},x_scale="jac",bounds=(lb,-lb),max_nfev=24)
        z=res.x;history.append(dict(weight=wt,physical=S.evaluate(z,report=True),moments=M.evaluate(z)[2],pose=g.evaluate(z)[2]));np.savez_compressed(OUT+".npz",state=z,world=g.world,pole_cartesian=g.pose)
        print("RETURNED RIM AREA CURVATURE AND GAUSS MOMENTS",history[-1],flush=True)
    fine=System(args,pr,105,182);gg=Pole(fine);MM=Moments(fine,target2);world=fine.g.eval(fine.oldz(z))[2];checks=dict(field=fine.evaluate(z,report=True),moments=MM.evaluate(z)[2],pose=gg.evaluate(z)[2],world=world,curvature_primitive=defect(fine,z))
    np.savez_compressed(OUT+".npz",state=z,world=fine.g.world,frame=fine.g.frame,t=fine.md.t,angles=fine.md.Ang,pole_cartesian=gg.pose,mean_polar_frame=gg.fixed)
    data=dict(parent=48394294971,source=rim2,coarse_boundary=rim,between_boundary_grids=float(abs(targets-target2).max()),differential_relative=fd,initial=initial,history=history,independent=checks,seconds=time.perf_counter()-ts)
    Path(OUT+".json").write_text(json.dumps(data,separators=(",",":"),allow_nan=False));print("INDEPENDENT RIM DEGREE AND COMPLETE CAP FLUX RETURN",json.dumps(data,separators=(",",":")),flush=True)
if __name__=="__main__":main()
