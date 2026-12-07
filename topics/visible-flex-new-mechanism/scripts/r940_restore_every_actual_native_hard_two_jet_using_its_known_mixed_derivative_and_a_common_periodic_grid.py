"""Restore every native hard two-jet using its known mixed derivative.

The scalar is lifted in the initial regular stereographic disk. A C2 periodic
quintic uses the known radial-value theta derivative instead of discarding it
in a value-only cubic. A 6144-point boundary contains both the 384 material
sample grid and the 2048 saved true belt grid. No belt PDE or old optimization
is repeated. The old imperfect reconstruction is measured before replacement.
"""
from pathlib import Path
import argparse,hashlib,json,time,math
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.signal import resample
from scipy.interpolate import BPoly,CubicSpline
import harmonic as h

class ExactSixBoundary(h.Boundary):
    def rim_decomposition(self,g):
        A=self.x0[:,1:3];xi=self.x0[:,0]
        grad=np.linalg.solve(A,g[:,1:3,None])[:,:,0]
        nat=g[:,[3,4,4,5]].reshape(-1,2,2)
        nat=nat-np.einsum("nijk,nk->nij",self.x0[:,[3,4,4,5]].reshape(-1,2,2,2),grad)
        invA=np.linalg.inv(A);H=invA@nat@invA.swapaxes(1,2)
        u=np.einsum("ni,ni->n",grad,xi)
        us=g[:,2]+np.einsum("ni,nij,nj->n",xi,H,self.x0[:,2])
        utheta=us/self.theta[:,2]
        cubic=CubicSpline(self.ang,np.r_[u,u[0]],bc_type="periodic")
        usecond=cubic(self.ang[:-1],2)
        trip=np.column_stack((u,utheta,usecond))
        radial=BPoly.from_derivatives(self.ang,np.vstack((trip,trip[:1])))
        v=np.einsum("ni,nij,nj->n",xi,H,xi)
        return self.physical_angular_fit(g),radial,CubicSpline(self.ang,np.r_[v,v[0]],bc_type="periodic")

def multiply_pullback(other,cotangent):
    out=np.empty_like(cotangent)
    out[:,0]=np.sum(other*cotangent,axis=1)
    out[:,1]=other[:,0]*cotangent[:,1]+2*other[:,1]*cotangent[:,3]+other[:,2]*cotangent[:,4]
    out[:,2]=other[:,0]*cotangent[:,2]+other[:,1]*cotangent[:,4]+2*other[:,2]*cotangent[:,5]
    out[:,3:]=other[:,0,None]*cotangent[:,3:]
    return out

class ExactLiftTranspose:
    def __init__(self,bound,xi):
        self.bound=bound;self.xi=xi
        self.theta,level=bound.geometry(xi)
        one=h.const(np.ones(len(xi)));self.t=level-one
        self.chi=h.smoother(level,.10,.88)
        self.grid=bound.ang;self.n=len(self.grid)-1
        self.index=np.clip(np.searchsorted(self.grid,self.theta[:,0],side="right")-1,0,self.n-1)
        self.next=(self.index+1)%self.n
        self.width=np.diff(self.grid)
        self.hs=self.width[self.index]
        self.x=(self.theta[:,0]-self.grid[self.index])/self.hs
        i=np.arange(self.n);before=(i-1)%self.n;after=(i+1)%self.n
        hp=np.roll(self.width,1);hn=self.width
        row=np.repeat(i,3);col=np.column_stack((before,i,after)).ravel()
        A=sp.coo_matrix((np.column_stack((hp,2*(hp+hn),hn)).ravel(),(row,col)),shape=(self.n,self.n)).tocsc()
        self.cubic_factor=splu(A)
        self.cubic_rhs=sp.coo_matrix((6*np.column_stack((1/hp,-1/hp-1/hn,1/hn)).ravel(),(row,col)),shape=(self.n,self.n)).tocsr()
        self.polynomials=[
            [1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
            [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]

    def compose_pullback(self,load):
        t=self.theta
        return np.column_stack((load[:,0],
            load[:,1]*t[:,1]+load[:,2]*t[:,2]+np.sum(load[:,3:]*t[:,3:],axis=1),
            load[:,3]*t[:,1]**2+load[:,4]*t[:,1]*t[:,2]+load[:,5]*t[:,2]**2))

    def quintic(self,load):
        out=np.zeros((self.n,3))
        for endpoint,index in ((0,self.index),(1,self.next)):
            for order in range(3):
                polynomial=np.asarray(self.polynomials[3*endpoint+order])
                value=np.zeros(len(self.x))
                for derivative in range(3):
                    coef=np.polynomial.polynomial.polyder(polynomial,m=derivative)
                    value+=load[:,derivative]*np.polynomial.polynomial.polyval(self.x,coef)*self.hs**(order-derivative)
                out[:,order]+=np.bincount(index,weights=value,minlength=self.n)
        return out

    def cubic(self,load):
        t=self.x;om=1-t;hh=self.hs
        direct=np.bincount(self.index,weights=load[:,0]*om-load[:,1]/hh,minlength=self.n)
        direct+=np.bincount(self.next,weights=load[:,0]*t+load[:,1]/hh,minlength=self.n)
        q0=load[:,0]*hh**2*(om**3-om)/6+load[:,1]*hh*(-3*om**2+1)/6+load[:,2]*om
        q1=load[:,0]*hh**2*(t**3-t)/6+load[:,1]*hh*(3*t**2-1)/6+load[:,2]*t
        second=np.bincount(self.index,weights=q0,minlength=self.n)
        second+=np.bincount(self.next,weights=q1,minlength=self.n)
        return direct+self.cubic_rhs.T@self.cubic_factor.solve(second,trans="T")

    def forward(self,jet):
        return self.bound.lifts(self.xi,[self.bound.rim_decomposition(jet)],True)[1][0]

    def reverse(self,load):
        q=multiply_pullback(self.chi,load)
        value=self.quintic(self.compose_pullback(q))
        radial_triple=self.quintic(self.compose_pullback(multiply_pullback(self.t,q)))
        radial=radial_triple[:,0]+self.cubic_rhs.T@self.cubic_factor.solve(radial_triple[:,2],trans="T")
        radial_angular=radial_triple[:,1]
        radial2=self.cubic(self.compose_pullback(.5*multiply_pullback(h.mul(self.t,self.t),q)))
        result=np.zeros((self.n,6))
        t=self.bound.theta
        result[:,0]=value[:,0]
        result[:,2]=value[:,1]/t[:,2]-value[:,2]*t[:,5]/t[:,2]**3
        result[:,5]=value[:,2]/t[:,2]**2
        A=self.bound.x0[:,1:3];xi=self.bound.x0[:,0]
        direction=np.linalg.solve(A.swapaxes(1,2),xi[:,:,None])[:,:,0]
        beta=np.einsum("ni,nj,nija->na",direction,direction,
            self.bound.x0[:,[3,4,4,5]].reshape(-1,2,2,2))
        subtract=np.linalg.solve(A.swapaxes(1,2),beta[:,:,None])[:,:,0]
        result[:,1:3]+=radial[:,None]*direction-radial2[:,None]*subtract
        result[:,3]+=radial2*direction[:,0]**2
        result[:,4]+=2*radial2*direction[:,0]*direction[:,1]
        result[:,5]+=radial2*direction[:,1]**2
        # u_theta=(g_s+d_v*g_vs+d_s*g_ss-beta_s*grad_xi)/theta_s.
        scaled=radial_angular/t[:,2]
        beta_s=direction[:,0,None]*self.bound.x0[:,4]+direction[:,1,None]*self.bound.x0[:,5]
        correction=np.linalg.solve(A.swapaxes(1,2),beta_s[:,:,None])[:,:,0]
        result[:,1:3]-=scaled[:,None]*correction
        result[:,2]+=scaled
        result[:,4]+=scaled*direction[:,0]
        result[:,5]+=scaled*direction[:,1]
        return result

def evaluate_saved_periodic_field(values,nout):
    # scipy.resample directly to fewer points is an antialiasing projection,
    # not evaluation of the retained higher-frequency physical function.
    common=math.lcm(len(values),nout)
    return resample(values,common,axis=0)[::common//nout]

def make_boundary(J0,hard,n,exact):
    if n!=len(hard):hard=resample(hard,n,axis=0)
    return (ExactSixBoundary if exact else h.Boundary)(J0,hard)

def native_reconstruction(J0,hard,n,exact,sites):
    bound=make_boundary(J0,hard,n,exact)
    source=resample(J0,sites,axis=0);target=evaluate_saved_periodic_field(hard,sites)
    r0,xi=h.stereographic(source)
    base=resample(J0,n,axis=0);rb,zb=h.stereographic(base)
    rh,zh=h.stereographic(bound.hard)
    radial=bound.lifts(xi,[bound.rim_decomposition(rh-rb)],True)[1][0]
    z=xi+np.stack(bound.lifts(xi,bound.Zdata,True)[1],axis=2)
    world=h.inverse_map(z.transpose(2,0,1),r0+radial)
    error=np.max(np.linalg.norm(world-target,axis=2),axis=0)
    return bound,xi,world,target,error

def existing_squared_radius_trace(J0,hard):
    n=len(J0);s=np.arange(n)*h.cap.PERIOD/n
    old=h.surf.Hard(.025,J0)
    f=h.surf.scalar_product(J0)+old.correction(np.full(n,.30),s)
    r=h.root(2*f)
    bound=h.Boundary(J0,hard);r0,xi=h.stereographic(J0)
    z=xi+np.stack(bound.lifts(xi,bound.Zdata,True)[1],axis=2)
    world=h.inverse_map(z.transpose(2,0,1),r)
    target=evaluate_saved_periodic_field(hard,n)
    return dict(native_hard_six=np.max(np.linalg.norm(world-target,axis=2),axis=0).tolist(),
        radial_native_six=np.max(abs(r-h.stereographic(target)[0]),axis=0).tolist(),
        sphere_native_six=np.max(abs(z-h.stereographic(target)[1]),axis=(0,2)).tolist())

def main(cfg):
    start=time.perf_counter();Path("out").mkdir(exist_ok=True)
    y,s,rings=h.surf.as_radial_rings(.025);J0=rings[0]
    saved=np.load("actual-hard.npz");hard=saved["jets"][-1]
    n=len(hard);omega=2j*np.pi*np.fft.fftfreq(n,d=h.cap.PERIOD/n)
    hard=np.fft.ifft(np.fft.fft(hard,axis=0)*np.exp(omega*.32*.025/.95)[:,None,None],axis=0).real
    rows=list(cfg["prior_interpolation_rows"]);all_world={}
    historical=dict(prior_run=47719316070,prior_successful_rows_recomputed=0,
        original_failure="The 6144 lift was compared against a downsampled, frequency-truncated384-point target.")
    bound,xi,world,target,error=native_reconstruction(J0,hard,int(cfg["aligned_nodes"]),True,len(J0))
    lowpass=resample(hard,len(J0),axis=0)
    row=dict(boundary_nodes=int(cfg["aligned_nodes"]),known_mixed_jet=True,evaluation_nodes=len(J0),
        target="the same full2048-frequency physical field at the384 material points",
        hard_six=error.tolist(),old_lowpass_target_difference=np.max(np.linalg.norm(target-lowpass,axis=2),axis=0).tolist())
    rows.append(row);all_world["corrected_actual384"]=world
    np.savez_compressed("out/actual-aligned-hard-six-fields.npz",initial_native=J0,target_native=target,
        corrected_native=world,old_lowpass_target=lowpass)
    Path("out/actual-hard-six-progress.json").write_text(json.dumps(dict(historical=historical,rows=rows),indent=2)+"\n")
    print("ACTUAL_HARD_SIX_TRUE_POINT_VALUES",json.dumps(row),flush=True)
    if max(error)>float(cfg["hard_jet_gate"]):
        raise ArithmeticError(("The corrected aligned lift does not reproduce its actual physical hard data",error.tolist()))
    rng=np.random.default_rng(94020261209)
    checks=[]
    for grid in (len(J0),n):
        xi=h.stereographic(resample(J0,grid,axis=0))[1]
        # Interior and boundary points require the complete C2 jet transpose.
        sites=np.vstack((xi,xi*.83,xi*.46))
        # Scaling all six entries is the native jet of the scaled xi map.
        lift=ExactLiftTranspose(bound,sites)
        theta=bound.ang[:-1];test=np.zeros((len(theta),6))
        for j in range(6):
            for degree in range(1,6):
                test[:,j]+=rng.normal()*np.cos(degree*theta)+rng.normal()*np.sin(degree*theta)
        load=rng.normal(size=(len(sites),6))
        forward=float(np.sum(lift.forward(test)*load))
        reverse=float(np.sum(test*lift.reverse(load)))
        relative=abs(forward-reverse)/max(abs(forward),abs(reverse),1.e-10)
        check=dict(evaluation_nodes=grid,forward=forward,reverse=reverse,relative_error=relative)
        checks.append(check)
        if relative>float(cfg["transpose_gate"]):raise ArithmeticError(("Exact mixed-jet lift transpose failed",check))
    np.savez_compressed("out/actual-aligned-hard-six-fields.npz",initial_native=J0,target_native=target,
        corrected_native=world,**all_world)
    summary=dict(historical=historical,rows=rows,transpose_checks=checks,
        aligned_grid=int(cfg["aligned_nodes"]),seconds=time.perf_counter()-start,
        old_belt_pde_calls=0,old_scalar_optimization_steps=0,old_cap_optimization_steps=0,prior_interpolation_rows_recomputed=0,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="A representation correction and exact transpose for the whole native hard six-jet at retained physical material nodes. This does not solve the cap interior, certify off-grid convergence, or close the surface.")
    Path("out/actual-hard-six-interpolation-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("ACTUAL_ALIGNED_HARD_SIX_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()))
