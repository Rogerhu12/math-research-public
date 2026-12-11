"""The true horizontal support, a regular area scalar and one common intrinsic profile."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.integrate import simpson,cumulative_simpson
import sys,json,hashlib,inspect,textwrap
from math import comb
import r940_horizontally_convex_sections_with_the_exact_same_moving_oval_waist_and_one_intrinsic_chart as s
import r940_an_area_potential_and_one_common_profile_solve_the_full_closed_physical_oval_without_longitude_unknowns as p
from r940_an_area_potential_and_one_common_profile_solve_the_full_closed_physical_oval_without_longitude_unknowns import mul,norm,proj,weighted
l=np.pi/2
T=np.array([0.,0.,0.,1.,-3.,3.,-1.])

def install():
    z=textwrap.dedent(inspect.getsource(s.Body.evaluate))
    z=z.replace("return eps*h*np.logaddexp(0.,z/eps),h*np.exp(-np.logaddexp(0.,-z/eps))",
        "u=np.maximum(z,0.)\n        return h*np.where(u<eps,u*u/(2*eps),u-eps/2),h*np.minimum(u/eps,1.)")
    z=z.replace("cfg['bend'],.008","cfg['bend'],cfg['hinge']").replace('cfg["bend"],.008','cfg["bend"],cfg["hinge"]')
    z=z.replace("else .18),.002","else .18),cfg['radial_soft']")
    g=s.__dict__.copy();exec(z,g);s.Body.evaluate=g["evaluate"]

def support(cfg,t,y,a):
    C,alpha,h,rho=s.oval(cfg,t,a)
    power=cfg["power"]
    M=cfg["gap"]/(np.prod([2*i/(2*i+1) for i in range(1,power+1)])-1/(2*power+1))
    coeff={2*j:2*M*(-1.)**j*comb(2*power,power+j)/4**power for j in range(1,power+1)}
    for j,v in zip([4,8,12],[25,-168,143]):coeff[j]+=cfg["motion"]*t*v/336
    h.append(sum(j**3*v*np.cos(j*a+3*l)/(1-j*j) for j,v in coeff.items()))
    rho.append(sum(j**3*v*np.cos(j*a+3*l) for j,v in coeff.items()))
    F=s.free(cfg["knots"]);orders=2*np.arange(cfg["modes"]+1);ops=[];base=[]
    for i,j in [(0,0),(0,1),(1,0),(0,2),(1,1),(2,0),(3,0),(2,1),(1,2)]:
        A=orders[None,:]**i*np.cos(a[:,None]*orders+i*l)
        ops.append(sp.kron(sp.csr_matrix(F(y,j)),sp.csr_matrix(A),format="csr"))
        e=cfg["fade"]
        fade=np.exp(-e*y)*sum(comb(j,d)*(-e)**(j-d)*s.piece(y,2,d) for d in range(j+1))
        b=np.outer(s.piece(y,0,j),h[i])-cfg["start_K"]*(cfg["height"]*l)**2*np.outer(fade,rho[i])
        if i==0:b+=((-1)**j*cfg["pole"]*l*s.piece(1-y,1,j))[:,None]
        base.append(b.ravel())
    return C,ops,np.stack(base)

class Geometry:
    def __init__(self,cfg,t,y,a,seed):
        self.body=s.Body(cfg,t,y,a)
        self.fixed=seed.copy()
        self.k=self.body.k;self.p=self.body.sizes[1]
    def full(self,h):
        x=self.fixed.copy();x[self.k:self.k+self.p]=h
        return x
    def evaluate(self,h,jac=False,info=False):
        v=self.body.evaluate(self.full(h),jac,info)
        if info:
            v["pole"]=[self.body.cfg["height"],self.body.cfg["height"]/self.body.cfg["pole"]**2]
            return v
        if jac:return v[0],v[1][:,self.k:self.k+self.p]
        return v

class Grid:
    def __init__(self,cfg,t,y,a,seed):
        self.y=y;self.ix=a;self.n=len(y)*len(a)
        self.C,self.ops,self.base=support(cfg,t,y,a)
        a0=np.tile(a,len(y));u=np.repeat(y,len(a))
        n=np.column_stack([np.cos(a0),np.sin(a0),0*a0]);d=np.column_stack([-np.sin(a0),np.cos(a0),0*a0])
        self.parts=[[(0,n),(2,d)],[(0,d),(5,d)],[(1,n),(4,d)],
            [(2,d),(6,d),(0,-n),(5,-n)],[(1,d),(7,d)],[(3,n),(8,d)]]
        h=cfg["height"]
        self.vertical=np.array([h*np.sin(l*u),0*u,l*h*np.cos(l*u),0*u,0*u,-l*l*h*np.sin(l*u)])
        v=np.stack([O@seed for O in self.ops])+self.base
        self.scales=(v[0]+v[5],np.hypot(self.vertical[2],v[1]))
    def jets(self,x):
        h=np.stack([O@x for O in self.ops])+self.base
        Y=[]
        for j,parts in enumerate(self.parts):
            z=sum(mul(h[i],v) for i,v in parts);z[:,2]+=self.vertical[j];Y.append(z)
        return np.stack(Y),self.scales[0],self.scales[1]
    def assemble(self,coeff,dJ=None,dD=None):
        v=sp.csr_matrix((self.n,self.ops[0].shape[1]))
        for j,q in coeff.items():
            for i,a in self.parts[j]:v+=weighted(self.ops[i],proj(a,q))
        return v

class Patch(p.Patch):
    def __init__(self,cfg,t,y,a,seed):
        self.cfg=cfg
        self.domain=Geometry(cfg,t,y,a,seed)
        self.p=self.domain.p;self.ids=np.arange(self.p)
        self.g=Grid(cfg,t,y,a,seed[self.domain.k:self.domain.k+self.p])
        self.n=self.g.n;self.z=self.g.C;self.JD=self.g.scales
        self.spline=p.free(cfg["profile_knots"],3);self.k=self.spline([0.]).shape[1]
        f=p.free(cfg["potential_knots"],4)
        self.ops=[];self.base=[];self.unit=[]
        m=cfg["potential_modes"];r=2*np.arange(m+1)
        D=cfg["height"]*l;P=cfg["pole"]*l
        for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            A=r[None,:]**i*np.cos(a[:,None]*r+i*l)
            self.ops.append(sp.kron(sp.csr_matrix(f(y,j)),sp.csr_matrix(A),format="csr"))
            v=np.polynomial.polynomial.polyval(y,np.polynomial.polynomial.polyder(T,j))
            q=(-1)**j*s.piece(1-y,0,j)+10*v
            b=self.z*D*s.piece(y,1,j)-P*P*(-1)**j*s.piece(1-y,2,j)-(4*self.z*D+1.5*P*P)*v
            self.unit.append(np.repeat(q*(i==0),len(a)))
            self.base.append(np.repeat(b*(i==0),len(a)))
        self.unit=np.stack(self.unit);self.base=np.stack(self.base)
        self.q=self.ops[0].shape[1]
        self.K=cfg["height"]**2/cfg["pole"]**4
    def split(self,x):return x[:self.k+1],x[self.k+1:self.k+1+self.p],x[self.k+1+self.p:]
    def profile(self,F,coeff,v,d=0):
        return self.z**2*s.piece(v,0,d)-2*self.cfg["start_K"]*F*F*s.piece(v,2,d)+2*F*(-1)**d*s.piece(1-v,1,d)-2*self.K*F*F*(-1)**d*s.piece(1-v,2,d)+self.spline(v,d)@coeff
    def profile_A(self,F,v,d):
        return -4*self.cfg["start_K"]*F*s.piece(v,2,d)+2*(-1)**d*s.piece(1-v,1,d)-4*self.K*F*(-1)**d*s.piece(1-v,2,d)

def install_patch():
    z=textwrap.dedent(inspect.getsource(p.Patch.evaluate))
    z=z.replace('if not 0.25<F<3.4:','if not 0.2<F<5.:')
    old='dW1=(-4*cfg["start_K"]*F*cap.parent.piece(v,2,1)\n                  -2*cap.parent.piece(1-v,1,1))/F-W1/F-W2*v'
    assert old in z
    z=z.replace(old,"dW1=self.profile_A(F,v,1)/F-W1/F-W2*v")
    old='dW0=-4*cfg["start_K"]*F*cap.parent.piece(v,2)+2*cap.parent.piece(1-v,1)-W1*v'
    assert old in z
    z=z.replace(old,"dW0=self.profile_A(F,v,0)-W1*v")
    z=z.replace("raw.update(potential_hessian=",
        'j=int(np.argmax(np.max(abs(np.stack(values)),axis=0)));iy,ix=divmod(j,len(self.g.ix))\n        raw.update(potential_at=[float(self.g.y[iy]),float(self.g.ix[ix])],potential_hessian=')
    g=p.__dict__.copy();exec(z,g);Patch.evaluate=g["evaluate"]

class Family:
    def __init__(self,cfg,times,seed):
        self.cfg=cfg;self.times=times
        y=np.unique(np.r_[s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        a=np.unique(np.r_[0.,l,l*(np.arange(cfg["angles"])+cfg["shift"])/cfg["angles"],cfg["xs"]])
        self.obj=[Patch(cfg,t,y,a,(1-t)*seed[0]+t*seed[1]) for t in times]
        o=self.obj[0];self.k=o.k+1;self.d=o.p+o.q;self.n=sum(o.n for o in self.obj)
        def select(q):
            ix=np.r_[0:self.k,q:q+self.d]
            return sp.csr_matrix((np.ones(len(ix)),(np.arange(len(ix)),ix)),shape=(len(ix),self.k+2*self.d))
        self.maps=[(1-t)*select(self.k)+t*select(self.k+self.d) for t in times]
    def evaluate(self,x,jac=False,info=False):
        v=[o.evaluate(M@x,jac,info) for o,M in zip(self.obj,self.maps)]
        if info:return [[d["potential_hessian"],d["potential_norm"],d["focal"][0],d["nest"][0],d["radius"][0]] for d in v]
        if jac:return np.concatenate([q[0] for q in v]),sp.vstack([q[1]@M for q,M in zip(v,self.maps)],format="csr")
        return np.concatenate(v)
    def initial(self,seed):
        o=self.obj[0];cfg=self.cfg
        y=np.linspace(0,1,1501);a=np.linspace(0,l,81);all_phi=[];all_mean=[]
        F=s.free(cfg["knots"]);ang=np.cos(2*np.outer(a,np.arange(cfg["modes"]+1)))
        for t,base in enumerate(seed):
            hcoeff=base[o.domain.k:o.domain.k+o.p].reshape(-1,cfg["modes"]+1)
            C,alpha,h,rho=s.oval(cfg,t,a)
            hlist=[]
            for i,j in [(0,0),(0,1),(2,0)]:
                r=2*np.arange(cfg["modes"]+1)
                A=r[None,:]**i*np.cos(a[:,None]*r+i*l)
                e=cfg["fade"]
                fade=np.exp(-e*y)*sum(comb(j,d)*(-e)**(j-d)*s.piece(y,2,d) for d in range(j+1))
                v=np.outer(s.piece(y,0,j),h[i])-cfg["start_K"]*(cfg["height"]*l)**2*np.outer(fade,rho[i])+(F(y,j)@hcoeff)@A.T
                if i==0:v+=((-1)**j*cfg["pole"]*l*s.piece(1-y,1,j))[:,None]
                hlist.append(v)
            H,Hu,Haa=hlist
            density=simpson((H+Haa)*np.hypot((cfg["height"]*l*np.cos(l*y))[:,None],Hu),x=a,axis=1)/l
            all_phi.append(cumulative_simpson(density,x=y,initial=0.))
            all_mean.append(simpson(H,x=a,axis=1)/l)
        total=[q[-1] for q in all_phi];A=float(np.mean(total))
        U=s.piece(1-y,0)+10*np.polynomial.polynomial.polyval(y,T)
        base=o.z*cfg["height"]*l*s.piece(y,1)-(cfg["pole"]*l)**2*s.piece(1-y,2)-(4*o.z*cfg["height"]*l+1.5*(cfg["pole"]*l)**2)*np.polynomial.polynomial.polyval(y,T)
        phis=[f+(A-f[-1])*U for f in all_phi]
        P=p.free(cfg["potential_knots"],4)(y);fields=[]
        for old,phi in zip(seed,phis):
            z=np.zeros((P.shape[1],cfg["potential_modes"]+1))
            z[:,0]=np.linalg.lstsq(P,phi-base-A*U,rcond=1e-12)[0]
            fields.append(np.r_[old[o.domain.k:o.domain.k+o.p],z.ravel()])
        R=np.vstack([o.spline(q[1:-1]/A) for q in phis])
        target=np.concatenate([h[1:-1]**2-o.profile(A,np.zeros(o.k),f[1:-1]/A) for h,f in zip(all_mean,phis)])
        b=np.linalg.lstsq(R,target,rcond=1e-12)[0]
        s.log("SUPPORT_AREA_INITIAL",individual_areas=total,common_area=A,polar_gaussian=o.K)
        return np.r_[A,b,*fields]

def inspect_family(cfg,seed,x):
    y=np.unique(np.r_[s.hits(np.array(cfg["knots"]),[.043,.297,.573,.814,.967]),.00001,.0002,.998,.99997])
    a=np.unique(np.r_[0.,l,l*(np.arange(151)+.317)/151])
    o=Family(cfg,[0,1],seed);k=o.k;d=o.d;rows=[]
    for t in np.arange(9)/8:
        X=np.r_[x[:k],(1-t)*x[k:k+d]+t*x[k+d:]];r=[]
        for yy in np.array_split(y,12):
            z=Patch(cfg,t,yy,a,(1-t)*seed[0]+t*seed[1]);r.append(z.evaluate(X,info=True))
        h=max(r,key=lambda q:q["potential_hessian"])
        row=dict(t=float(t),hess=h["potential_hessian"],hess_at=h["potential_at"],
             norm=max(q["potential_norm"] for q in r),monotone=min(q["potential_monotone"] for q in r),
             focus=max(q["focal"] for q in r),nest=max(q["nest"] for q in r),radius=max(q["radius"] for q in r),
             horizontal=min(q["horizontal"] for q in r),period=float(x[0]))
        rows.append(row)
    return rows

def main():
    install();install_patch()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(f,allow_pickle=False)
    if "seed" in v:seed=v["seed"];x=v["X"]
    else:
        q=v["X"];k=int(v["k"]);d=(len(q)-k)//2
        seed=np.stack([np.r_[q[:k],q[k:k+d]],np.r_[q[:k],q[k+d:]]]);x=None
    rows=[]
    for j,st in enumerate(cfg["schedule"]):
        cfg.update(st);o=Family(cfg,cfg["times"],seed)
        if x is None:x=o.initial(seed)
        s.log("SUPPORT_POTENTIAL_START",stage=j,actual=o.evaluate(x,info=True),sites=o.n)
        x=s.solve(o,x,cfg)
        f=dest/f"support-potential-{j}.npz";np.savez_compressed(f,X=x,seed=seed)
        checks=inspect_family(cfg,seed,x)
        row=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),checks=checks)
        s.log("SUPPORT_POTENTIAL",**row);rows.append(row)
        (dest/"support-potential.json").write_text(json.dumps(rows))
        for q in checks:
            for y,a in [q["hess_at"],q["focus"][1:],q["nest"][1:]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],a,atol=.001)):cfg["xs"].append(a)
if __name__=="__main__":main()
