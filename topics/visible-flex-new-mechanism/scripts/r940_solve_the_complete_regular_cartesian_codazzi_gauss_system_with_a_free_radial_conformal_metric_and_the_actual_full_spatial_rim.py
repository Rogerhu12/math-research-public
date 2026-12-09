"""Simultaneous Cartesian Codazzi, Gauss, focal and radial metric corrections at the actual whole spatial rim."""
from pathlib import Path
import time,json
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.sparse import csr_matrix,hstack,vstack,diags
from scipy.optimize import least_squares
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial.legendre import Legendre
from r940_solve_the_complete_polar_codazzi_boundary_moments_and_reconstruct_the_radial_disk_from_the_actual_corrected_spatial_rim import prepare,metric,rim,edge
OUT="free-warp-and-three-cartesian-regular-shape-fields-on-the-complete-real-gamma20-disk"

def harmonic(values,t,theta):
    n=len(values);f=np.fft.fft(values)/n;k=np.rint(np.fft.fftfreq(n,1/n)).astype(int)
    z=np.exp(1j*np.outer(k,theta));p=abs(k);v=t[:,None]**p
    # The two boundary vector components are interpolated as real data separately.
    val=((v*f)@z).real;ft=(((t[:,None]**np.maximum(p-1,0))*(p*f))@z).real
    az=(((t[:,None]**np.maximum(p-1,0))*(1j*k*f))@z).real
    co,si=np.cos(theta),np.sin(theta)
    return np.stack((val,ft*co-az*si,ft*si+az*co),axis=-1).reshape(-1,3)
def space(X,Y,m,odd):
    knots=np.r_[np.full(4,-1.),np.linspace(-1,1,m-2)[1:-1],np.ones(4)]
    q=BSpline(knots,np.eye(m),3)
    def one(a):
        M=[]
        for d in (0,1):
            u=q(a,d);sz=m//2;v=u[:,:sz]+(-1 if odd else 1)*u[:,::-1][:,:sz]
            if m%2 and not odd:v=np.column_stack((v,u[:,sz]))
            M.append(v)
        return M
    A,Ax=one(X);B,By=one(Y)
    def mul(a,b):return (a[:,:,None]*b[:,None,:]).reshape(len(X),-1)
    p=mul(A,B);f=1-X*X-Y*Y
    return [csr_matrix(v) for v in (f[:,None]*p,f[:,None]*mul(Ax,B)-2*X[:,None]*p,f[:,None]*mul(A,By)-2*Y[:,None]*p)]
def radials(z,orders):
    y=Poly([0,1]);s=Poly([-1,2]);arr=[]
    for j in range(orders):
        a=(1-y)**3*Legendre.basis(j).convert(kind=Poly)(s)
        arr.append([a(z),a.deriv()(z),4*(a.deriv()(z)+z*a.deriv(2)(z))])
    return np.asarray(arr).transpose(2,1,0)
class Model:
    def __init__(self,B,h,scale,clk,K,C,n,m,sp=19,order=11,include_pole=False):
        dense,rr,U,kk=metric(B,h,scale,clk,K,2201)
        t=np.linspace(0 if include_pole else .003,1,n);ang=np.arange(m)*2*np.pi/m
        self.t=t;self.r=PchipInterpolator(dense,rr)(t);self.U=PchipInterpolator(dense,U)(t)
        S=PchipInterpolator(dense,np.log(U));lp=S.derivative()(t);lp[0]=0 if include_pole else lp[0]
        self.X=(t[:,None]*np.cos(ang)).ravel();self.Y=(t[:,None]*np.sin(ang)).ravel();z=self.X**2+self.Y**2
        self.oldK=np.repeat(PchipInterpolator(dense,kk)(t),m);self.iU2=1/np.repeat(self.U**2,m)
        self.lx=(lp[:,None]*np.cos(ang)).ravel();self.ly=(lp[:,None]*np.sin(ang)).ravel()
        u=np.arange(2048)*2*np.pi/2048;_,_,H,q=rim(u,C,clk,K);Q=q*np.exp(2j*u)
        self.old=np.stack([harmonic(s,t,ang) for s in (H,Q.real,Q.imag)],axis=1)
        self.Ang=ang;self.C=C;self.clk=clk;self.K=K
        e=space(self.X,self.Y,sp,False);o=space(self.X,self.Y,sp,True)
        self.ops=[e,e,o];self.size=[v[0].shape[1] for v in self.ops]+[order]
        self.slices=np.cumsum([0]+self.size)
        self.R=radials(z,order);self.dx=2*self.X[:,None]*self.R[:,1];self.dy=2*self.Y[:,None]*self.R[:,1]
        self.W=np.sqrt(np.maximum(.012,np.repeat(t*self.U**2,m)));self.W/=np.sqrt(np.mean(self.W**2))
    def val(self,z):
        vals=self.old.copy()
        for j,B in enumerate(self.ops):
            w=z[self.slices[j]:self.slices[j+1]]
            vals[:,j]+=np.column_stack([v@w for v in B])
        p=z[self.slices[-2]:];f=self.R[:,0]@p;ds=np.exp(-2*f)*self.iU2
        k=np.exp(-2*f)*self.oldK-ds*(self.R[:,2]@p)
        x=self.lx+self.dx@p;y=self.ly+self.dy@p
        (h,hx,hy),(u,ux,uy),(v,vx,vy)=[i.T for i in vals.transpose(1,0,2)]
        c1=ux+vy-hx+2*(x*u+y*v);c2=vx-uy-hy+2*(x*v-y*u)
        mag=np.hypot(u,v);g=h*h-mag*mag-k;foc=abs(h)+mag
        return h,u,v,x,y,k,ds,c1,c2,g,foc,mag
    def f(self,z):
        h,u,v,x,y,k,ds,c1,c2,g,foc,mag=self.val(z);M=self.W
        return np.r_[M*np.sqrt(self.iU2)*c1,M*np.sqrt(self.iU2)*c2,M*g,2*M*np.maximum(foc-1/1.01,0),M*np.maximum(abs(k)-1/1.01**2,0),.002*z]
    def jac(self,z):
        h,u,v,x,y,k,ds,c1,c2,g,foc,mag=self.val(z);Hb,Hx,Hy=self.ops[0];Ub,Ux,Uy=self.ops[1];Vb,Vx,Vy=self.ops[2]
        r=self.R[:,0];lap=self.R[:,2];dk=-2*k[:,None]*r-ds[:,None]*lap
        def row(v,*blocks):return diags(v)@hstack(blocks,format="csr")
        S=self.W*np.sqrt(self.iU2);F=2*self.W*(foc>1/1.01);Z=Hb*0
        return vstack((row(S,-Hx,Ux+diags(2*x)@Ub,Vy+diags(2*y)@Vb,csr_matrix(2*(u[:,None]*self.dx+v[:,None]*self.dy))),
            row(S,-Hy,-Uy-diags(2*y)@Ub,Vx+diags(2*x)@Vb,csr_matrix(2*(v[:,None]*self.dx-u[:,None]*self.dy))),
            row(self.W,diags(2*h)@Hb,diags(-2*u)@Ub,diags(-2*v)@Vb,csr_matrix(-dk)),
            row(F,diags(np.sign(h))@Hb,diags(u/np.maximum(mag,1e-100))@Ub,diags(v/np.maximum(mag,1e-100))@Vb,csr_matrix(r*0)),
            row(self.W*(abs(k)>1/1.01**2),Z,Z,Vb*0,csr_matrix(np.sign(k)[:,None]*dk)),diags(np.full(len(z),.002))),format="csr")
    def report(self,z):
        h,u,v,x,y,k,ds,c1,c2,g,foc,mag=self.val(z)
        return dict(gauss_peak=float(max(abs(g))),gauss_rms=float(np.sqrt(np.mean(g*g))),codazzi_peak=float(max(np.hypot(c1,c2)*np.sqrt(self.iU2))),
         codazzi_rms=float(np.sqrt(np.mean((c1*c1+c2*c2)*self.iU2))),focal=float(1.01*max(foc)),K=[float(k.min()),float(k.max())],
         conformal_change_max=float(np.max(abs(self.R[:,0]@z[self.slices[-2]:]))),rms_objective=float(np.sqrt(np.mean(self.f(z)**2))))

def reconstruct(model,z,C,clk,K):
    from scipy.spatial.transform import Rotation
    from scipy.integrate import cumulative_trapezoid
    t,ang=model.t,model.Ang;n=len(t);m=len(ang);H,U,V=model.val(z)[:3]
    h=H.reshape(n,m);Q=((U+1j*V).reshape(n,m))*np.exp(-2j*ang)
    warp=model.U*np.exp((model.R[:,0]@z[model.slices[-2]:]).reshape(n,m)[:,0]);ell=cumulative_trapezoid(warp,t,initial=0)
    X,fr,h0,q0=rim(ang,C,clk,K);hist=[X.copy()];frames=[fr.copy()]
    for j in range(n-2,-1,-1):
        d=ell[j]-ell[j+1];a=.5*(h[j]+Q[j].real+h[j+1]+Q[j+1].real);b=.5*(Q[j].imag+Q[j+1].imag)
        rot=Rotation.from_rotvec(.5*d*np.stack((b,-a,np.zeros_like(a)),axis=1)).as_matrix()
        mid=fr@rot;X=X+d*mid[:,:,0];fr=mid@rot;hist.append(X.copy());frames.append(fr.copy())
    world=np.array(hist[::-1]);fr=np.array(frames[::-1]);freq=np.fft.fftfreq(m,1/m);freq[m//2]=0
    D=np.fft.ifft(np.fft.fft(world,axis=1)*(1j*freq)[None,:,None],axis=1).real
    c=t*warp
    return dict(rim_h=float(max(abs(h[-1]-h0))),rim_q=float(max(abs(Q[-1]-q0))),all_angular_frame_defect=float(np.linalg.norm(D-c[:,None,None]*fr[:,:,:,1],axis=-1).max()),
        small_t=float(t[0]),small_circle_enclosing_radius=float(np.linalg.norm(world[0]-world[0].mean(axis=0),axis=1).max())),world,fr
def main():
    from scipy.sparse.linalg import lsqr
    start=time.perf_counter();w,x,B,q0,q1,q,h,reg,parent,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim()
    md=Model(B,h,w.S,clk,K,C,47,92);z=np.zeros(md.slices[-1]);[f]=Path("polar-shape").rglob("*.npz")
    with np.load(f) as old:
        t=old["radial"];H=old["mean"];Q=old["polar_deviator"];ang=np.arange(H.shape[1])*2*np.pi/H.shape[1];Q=Q*np.exp(2j*ang)
        fields=[H,Q.real,Q.imag]
        for i,a in enumerate(fields):
            modes=np.fft.rfft(a,axis=1)/a.shape[1];co=np.fft.rfft(a,axis=1)[:,0:1];modes[:,1:-1]*=2
            f=PchipInterpolator(t,modes.real,axis=0)(md.t)+1j*PchipInterpolator(t,modes.imag,axis=0)(md.t)
            F=(f@np.exp(1j*np.outer(np.arange(f.shape[1]),md.Ang))).real
            d=F.ravel()-md.old[:,i,0]
            z[md.slices[i]:md.slices[i+1]]=lsqr(md.ops[i][0],d,damp=.016,atol=1e-9,btol=1e-9,iter_lim=240)[0]
    old=md.report(z);rng=np.random.default_rng(643);ray=rng.normal(size=len(z));ray/=np.linalg.norm(ray);eps=2e-6
    pred=md.jac(z)@ray;actual=(md.f(z+eps*ray)-md.f(z-eps*ray))/(2*eps)
    fd=float(np.linalg.norm(pred-actual)/max(1e-12,np.linalg.norm(actual)))
    print("FULL CARTESIAN BVP INITIAL",old,"FD",fd,flush=True)
    if fd>.005:raise ArithmeticError(("physical tensor Jacobian test",fd))
    answers=[];last=z.copy();lb=np.r_[np.full(md.slices[-2],-np.inf),np.full(md.size[-1],-.14)];ub=-lb
    for it in range(4):
        sol=least_squares(md.f,last,jac=md.jac,method="trf",tr_solver="lsmr",bounds=(lb,ub),max_nfev=20,ftol=5e-10,xtol=1e-10,
             tr_options={"maxiter":170,"atol":1e-7,"btol":1e-7},x_scale="jac")
        last=sol.x;answers.append(md.report(last));print("ACTUAL THREE SHAPE FIELDS AND FREE WARP",it,answers[-1],flush=True)
        np.savez_compressed(OUT+".npz",accepted_state=last,starting_state=z)
    end=Model(B,h,w.S,clk,K,C,103,212);report=end.report(last);state,Y,fr=reconstruct(end,last,C,clk,K)
    sol=dict(initial=old,physical_differential_relative=fd,iterations=answers,independent=report,spatial_reconstruction=state,source_parent=48368042985,codazzi_parent=48383325024,elapsed=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(sol,separators=(",",":"),allow_nan=False))
    np.savez_compressed(OUT+".npz",accepted_state=last,starting_state=z,world=Y,frame=fr,r=end.r,t=end.t,angle=end.Ang)
    print("CARTESIAN FREE WARP AND COMPLETE SPATIAL FIELDS",json.dumps(sol,separators=(",",":")),flush=True)
if __name__=="__main__":main()
