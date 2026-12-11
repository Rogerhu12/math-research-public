"""The actual common tensor, its intrinsic Gaussian curvature and its complete coefficient derivative."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
from fractions import Fraction as F
from math import comb
import json,sys,hashlib
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import piece,weighted,hits,log
from r940_enclose_the_fixed_polar_metric_curvature_and_compare_it_with_the_required_reach import spline_last

def curvature(v):
    E,F0,G,Ea,Eu,Fa,Fu,Ga,Gu,Euu,Fau,Gaa=v
    det=E*G-F0*F0
    a,b=.5*Ea,Fa-.5*Eu
    c,d=.5*Eu,.5*Ga
    e,f=Fu-.5*Ga,.5*Gu
    Q=G*c*c-2*F0*c*d+E*d*d-G*a*e+F0*(a*f+b*e)-E*b*f
    return (Fau-.5*(Euu+Gaa)+Q/det)/det

class Tensor:
    def __init__(self,cfg,seed,y=None,ang=None):
        self.cfg=cfg
        if y is None:
            kn=np.unique(np.r_[cfg["knots"],cfg["radial"]])
            y=np.unique(np.r_[hits(kn,[.137,.483,.819]),.0001,.999])
        if ang is None:ang=np.pi*(np.arange(57)+.271)/57
        self.y=y;self.ang=ang;self.n=n=len(y)*len(ang)
        power=cfg["power"];den=F(1)
        for i in range(1,power+1):den*=F(2*i,2*i+1)
        m=F(str(cfg["gap"]))/(den-F(1,2*power+1))
        C=F(str(cfg["base"]))+m*F(comb(2*power,power),4**power)
        L=F(str(cfg["scale"]));K=F(str(cfg["start_K"]))
        B0=spline_last(cfg["knots"])
        q=sum(F(float(seed[3+i]))*b[3] for i,b in enumerate(B0))
        old=float(-6*(10*C-C*K*L*L/2-6*L)/L**3)-float(24*q/L**3)/np.pi
        self.old_curvature=old
        C=float(C);L=float(L);K=float(K);W=np.pi/4
        kn=cfg["knots"];P=BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,3:-3],5)
        k=P([0.]).shape[1]
        j=[];d=[]
        for o in range(3):
            z=C*piece(y,0,o)-C*K*L*L*piece(y,2,o)+L*(-1)**o*piece(1-y,1,o)+P(y,o)@seed[3:3+k]/W
            j.append(np.repeat(z,len(ang)))
            z=(L if o==0 else 0.)+P(y,o)@seed[3+k:3+2*k]
            d.append(np.repeat(z,len(ang)))
        j,j1,j2=j;d,d1,d2=d
        kn=cfg["radial"];P=BSpline(np.r_[[0.]*5,kn,[1.]*5],np.eye(len(kn)+4)[:,3:-3],5)
        mode=2*np.arange(1,cfg["modes"]+1)
        def basis(i,o):
            h=np.outer(ang,mode)+i*np.pi/2
            A=np.c_[np.full(len(ang),float(i==0)),mode[None,:]**i*np.cos(h),mode[None,:]**i*np.sin(h)]
            return sp.kron(sp.csr_matrix(P(y,o)),sp.csr_matrix(A),format="csr")
        T=basis(0,0);Ta=basis(1,0);Tu=basis(0,1);Taa=basis(2,0);Tau=basis(1,1);Tuu=basis(0,2)
        self.k=3*T.shape[1]
        pol=np.array([0.,0.,0.,1.,-2.,1.])
        lam=cfg["polar_fade"];coeff=-(cfg["pole_curvature"]-old)*L*L/3
        f=np.exp(-lam*(1-y))
        p=[np.polynomial.polynomial.polyval(y,np.polynomial.polynomial.polyder(pol,i)) for i in range(3)]
        off=[coeff*p[0]*f,coeff*(p[1]+lam*p[0])*f,coeff*(p[2]+2*lam*p[1]+lam*lam*p[0])*f]
        off,off1,off2=[np.repeat(v,len(ang)) for v in off]
        z=0*j;sq=np.sqrt(2.)
        self.base=np.stack([j*j*(1+off),z,d*d,z,2*j*j1*(1+off)+j*j*off1,z,z,z,2*d*d1,
              2*(j1*j1+j*j2)*(1+off)+4*j*j1*off1+j*j*off2,z,z])
        self.ops=[]
        def put(block,M):
            parts=[sp.csr_matrix(M.shape) for q in range(3)];parts[block]=M
            return sp.hstack(parts,format="csr")
        rows=[
          (0,weighted(T,j*j)),(1,weighted(T,j*d/sq)),(2,weighted(T,d*d)),
          (0,weighted(Ta,j*j)),(0,weighted(T,2*j*j1)+weighted(Tu,j*j)),
          (1,weighted(Ta,j*d/sq)),(1,weighted(T,(j1*d+j*d1)/sq)+weighted(Tu,j*d/sq)),
          (2,weighted(Ta,d*d)),(2,weighted(T,2*d*d1)+weighted(Tu,d*d)),
          (0,weighted(T,2*(j1*j1+j*j2))+weighted(Tu,4*j*j1)+weighted(Tuu,j*j)),
          (1,weighted(Ta,(j1*d+j*d1)/sq)+weighted(Tau,j*d/sq)),(2,weighted(Taa,d*d))]
        self.ops=[put(i,A) for i,A in rows]
    def jets(self,x):return self.base+np.stack([A@x for A in self.ops])
    def gaussian(self,x,jac=False):
        v=self.jets(x)
        if (v[0]*v[2]-v[1]**2).min()<=0:raise ValueError("comparison tensor curvature chart")
        k=curvature(v)
        if not jac:return k
        z=sp.csr_matrix((self.n,self.k))
        for i,A in enumerate(self.ops):
            w=v.astype(complex);w[i]+=1.e-28j
            dk=curvature(w).imag/1.e-28
            z+=weighted(A,dk)
        z.eliminate_zeros()
        return k,z
    def evaluate(self,x,jac=False):
        cfg=self.cfg
        raw=self.gaussian(x,jac)
        if jac:k,A=raw
        else:k=raw
        v=cfg["R"]**2*k;values=[];rows=[]
        for sign in [1.,-1.]:
            u=np.maximum(sign*v-cfg["intrinsic_limit"],0.)
            e=cfg["intrinsic_soft"];price=cfg["intrinsic_price"]
            values.append(price*np.where(u<e,u*u/(2*e),u-e/2))
            if jac:rows.append(weighted(A,sign*cfg["R"]**2*price*np.minimum(u/e,1.)))
        if jac:return np.r_[*values],sp.vstack(rows,format="csr")
        return np.r_[*values]
    def check(self,x):
        k=self.gaussian(x);i=int(np.argmin(k));j=int(np.argmax(k))
        def point(z):
            iy,ia=divmod(z,len(self.ang));return [float(k[z]),float(self.y[iy]),float(self.ang[ia])]
        return dict(minimum=point(i),maximum=point(j),old_pole=self.old_curvature,new_pole=self.cfg["pole_curvature"],
                    violation=float(max(abs(k))*self.cfg["R"]**2),sites=self.n)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(file,allow_pickle=False);seed=v["seed"][0];x=v["M"]
    o=Tensor(cfg,seed);k,J=o.gaussian(x,True)
    q=np.random.default_rng(710).normal(size=len(x));q/=np.linalg.norm(q);errors=[]
    for h in [1.e-5,3.e-6,1.e-6]:
        d=(o.gaussian(x+h*q)-o.gaussian(x-h*q))/(2*h)
        errors.append(float(np.linalg.norm(d-J@q)/np.linalg.norm(J@q)))
    result=dict(**o.check(x),directional_errors=errors)
    file=out/"comparison-gaussian.json";file.write_text(json.dumps(result,indent=2))
    log("COMMON_GAUSSIAN",**result,sha=hashlib.sha256(file.read_bytes()).hexdigest())
if __name__=="__main__":main()
