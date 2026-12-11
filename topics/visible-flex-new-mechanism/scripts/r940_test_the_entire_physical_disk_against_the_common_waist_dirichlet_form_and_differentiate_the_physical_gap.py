"""Physical Dirichlet energy with the exact arclength trace at the waist."""
from pathlib import Path
import hashlib,sys,json
import numpy as np
import r940_correct_the_focal_extrema_of_the_returned_four_integral_caps_and_preserve_both_true_mirror_lengths as shape
log=shape.log

def quadrature(kn,m):
    u,w=np.polynomial.legendre.leggauss(m)
    r=np.diff(kn)*.5
    return (np.array(kn[:-1])[:,None]+np.outer(r,1+u)).ravel(),np.outer(r,w).ravel()

def radial(u,n):
    x=2*u-1
    Z=np.polynomial.chebyshev.chebvander(x,n-1)
    T=np.polynomial.chebyshev.chebder(np.eye(n))
    D=2*Z[:,:-1]@T
    return (u*(1-u))[:,None]*Z,(1-2*u)[:,None]*Z+(u*(1-u))[:,None]*D

class Trial:
    def __init__(self,cfg,m,n):
        u,w=quadrature(cfg["knots"],m)
        a,v=quadrature([0.,np.pi/2],n)
        self.weights=4*np.outer(w,v).ravel()
        self.grid=shape.Grid(cfg,u,a)
        self.u=u;self.a=a;self.radial=radial(u,cfg["radial_degree"])
        self.freq=2*np.arange(cfg["odd_modes"])+1
        self.cfg=cfg
    def geometry(self,t,h):
        g=self.grid;g.object(t)
        H,U,A,B,C,AA=g.base+np.stack([q@h for q in g.ops])
        self.w=np.hypot(g.vertical[2],U)
        self.rho=H+AA;self.U=U;self.C=C
        if self.rho.min()<=0:raise ValueError("concave horizontal support")
        self.M=self.weights*self.w/self.rho
        self.L=self.weights*self.rho/self.w
        self.shift=C/self.rho
    def test(self,t,h,mode,coeff=None):
        self.geometry(t,h)
        u=self.u;a=self.a;freq=self.freq
        K,S,_,jets=shape.a.s.oval(self.cfg,t,a)
        f=lambda beta:np.sin(beta+mode*np.pi/2)
        df=lambda beta:np.cos(beta+mode*np.pi/2)
        R,Ru=self.radial
        values=f(np.outer(a,freq))
        deriv=df(np.outer(a,freq))*freq
        initial_a=np.outer(1-u,df(S)*jets[0]/K).ravel()
        initial_u=-np.tile(f(S),len(u))
        Va=np.column_stack([initial_a,np.kron(R,deriv)])
        Vu=np.column_stack([initial_u,np.kron(Ru,values)])
        Vd=Vu-self.shift[:,None]*Va
        if coeff is None:
            mat=Va.T@(self.M[:,None]*Va)+Vd.T@(self.L[:,None]*Vd)
            coeff=np.r_[1.,np.linalg.solve(mat[1:,1:],-mat[1:,0])]
        fa=Va@coeff;fd=Vd@coeff
        pm=self.M*fa*fa;pl=self.L*fd*fd
        E=np.sum(pm+pl)
        dr=(pl-pm+2*self.L*fd*fa*self.shift)/self.rho
        dc=-2*self.L*fd*fa/self.rho
        du=(pm-pl)*self.U/self.w**2
        ops=self.grid.ops
        J=(ops[0].T@dr+ops[5].T@dr+ops[1].T@du+ops[4].T@dc)
        return float(E),np.asarray(J).ravel(),coeff

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    source=cfg["sources"][0];file=Path(source["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==source["sha"]
    data=np.load(file,allow_pickle=False)
    c=Trial(cfg,cfg["radial_quadrature"],cfg["angular_quadrature"])
    fine=Trial(cfg,23,179)
    records=[];basis=[];gradients=[]
    rng=np.random.default_rng(510)
    for index in cfg["clocks"]:
        h=data["restored"][index];t=float(data["times"][index])
        b=[];g=[];V=[]
        for mode in [0,1]:
            E,J,coeff=c.test(t,h,mode)
            E2,J2,_=fine.test(t,h,mode,coeff)
            b.append(coeff);g.append(J2);V.append(E2)
            audit=[]
            if index==0:
                v=rng.normal(size=len(h));v/=np.linalg.norm(v)
                for step in [1.e-6,1.e-7,1.e-8]:
                    fd=(c.test(t,h+step*v,mode)[0]-c.test(t,h-step*v,mode)[0])/(2*step)
                    audit.append(dict(step=step,fd=float(fd),derivative=float(J@v)))
            log("DISK_ENERGY",time=t,mode=mode,energy=E,independent=E2,gradient=float(np.linalg.norm(J)),
                energy_ratio=E2/np.pi,gradient_change=float(np.linalg.norm(J2-J)),audit=audit)
        basis.append(b);gradients.append(g);records.append(V)
    records=np.array(records);ratios=records[0]*records[-1]/np.pi**2
    path=out/"physical-disk-prices.npz"
    np.savez_compressed(path,coefficients=np.array(basis),gradient=np.array(gradients),
        times=data["times"][cfg["clocks"]],energy=records)
    log("DISK_SWAP",ratios=ratios.tolist(),floors=((1-ratios)/(1+ratios)).tolist(),
        sha=hashlib.sha256(path.read_bytes()).hexdigest())
if __name__=="__main__":main()
