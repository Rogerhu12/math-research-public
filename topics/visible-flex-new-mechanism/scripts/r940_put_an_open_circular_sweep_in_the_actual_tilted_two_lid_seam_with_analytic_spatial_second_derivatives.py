"""Literal C2 mouth on both sides, including a positive-width surface of revolution for a moving mark."""
import numpy as np
import json,hashlib,sys
from pathlib import Path
from scipy import sparse as sp
from math import comb
import r940_vary_the_common_spatial_tilt_and_both_signed_disk_positions_with_direct_frame_reconstruction as search
import r940_lift_the_two_positive_winding_mouth_and_its_reverse_side_to_separate_signed_physical_disks_with_a_common_first_ring as disk
import r940_jointly_move_both_poles_and_all_physical_caps_of_the_space_waist_using_cross_diameter_supports as both
from r940_construct_a_spatial_tilted_single_waist_with_constant_geodesic_curvature_and_one_pole_passing_three_boundary_degrees import parameter,smooth5
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import Rim as Literal,piece,weighted,solve,norm,log
W=np.pi/4
# Two derivatives with respect to the standard horizontal normal angle.
class Jet:
    def __init__(self,x,u=0.,v=0.):self.x=x;self.u=u;self.v=v
    def __add__(self,b):
        if not isinstance(b,Jet):b=Jet(b)
        return Jet(self.x+b.x,self.u+b.u,self.v+b.v)
    __radd__=__add__
    def __neg__(self):return Jet(-self.x,-self.u,-self.v)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if not isinstance(b,Jet):b=Jet(b)
        return Jet(self.x*b.x,self.x*b.u+self.u*b.x,self.v*b.x+2*self.u*b.u+self.x*b.v)
    __rmul__=__mul__
    def __pow__(self,p):
        return Jet(self.x**p,p*self.x**(p-1)*self.u,
             p*self.x**(p-1)*self.v+p*(p-1)*self.x**(p-2)*self.u**2)
    def __truediv__(self,b):return self*(b**(-1.))
    def __rtruediv__(self,b):return self**(-1.)*b

class Smooth(search.Source):
    def deriv(self,a,n):
        t=np.clip(a/self.vend,0.,1.)
        # (1 - S9) has four vanishing derivatives at the two ends.
        poly=np.polynomial.Polynomial([1,0,0,0,0,-126,420,-540,315,-70])
        return [-self.incline*sum(comb(i,j)*np.sin(a+(i-j)*np.pi/2)*poly.deriv(j)(t)/self.vend**j
                     for j in range(i+1)) for i in range(n+1)]
    def slope(self,a):return self.deriv(a,2)
    def curvatures(self,a,K):
        t=(a-self.a1)/self.width
        eps=.13;u,u1=parameter(t,eps)
        z=np.clip(np.minimum(t,1-t)/eps,0.,1.)
        _,d1,d2=smooth5(z)
        u2=d1*np.sign(.5-t)/(eps*(1-eps));u3=d2/(eps*eps*(1-eps))
        b=self.lam/self.width
        f=self.M/np.expm1(self.lam);g=f*np.exp(self.lam*u)
        x=self.rb+g-f
        y=g*b*u1
        z=g*((b*u1)**2+b*u2/self.width)
        w=g*((b*u1)**3+3*b*b*u1*u2/self.width+b*u3/self.width**2)
        rho=Jet(x,y,z);dr=Jet(y,z,w)
        u=self.deriv(a,4);p=Jet(*u[:3]);s=Jet(*u[1:4]);d=Jet(*u[2:])
        G=1+p*p;A=G+s*s
        kappa=A**.5/(rho*G**1.5)
        dk=s*(p+d)/A-dr/rho-3*p*s/G
        st=-self.beta/kappa;ct=(1-st*st)**.5;speed=rho*G**.5
        k=kappa*ct;m=-st*dk/(speed*ct)-(p+d)/(rho*A)
        n=(m*m+K)/k
        def scale(f):
            a=(W*self.C)/speed.x
            return f.x,a*f.u,a*a*(f.v-f.u*speed.u/speed.x)
        return scale(k),scale(m),scale(n)

def mul(a,X):return a[:,None]*X
class Rim(disk.Rim):
    def __init__(self,cfg):
        self.src=Smooth()
        super().__init__(cfg)
        self.j=self.C*W;self.h=cfg['side']
        a=self.src
        self.rho=a.rb+a.M;self.margin=self.rho*a.w-W*self.C
        self.curve=(self.rho**-2-a.beta**2)**.5
        self.a=cfg['start_K']/self.curve
        self.turn=self.h*a.beta
        assert self.margin>cfg['inside']+cfg['taper']
        ix=np.arange(0,self.n//4+1)
        err=np.max(abs(self.tail(ix)),axis=(2,3))
        log('EXACT_EDGE',margin=self.margin,c=self.curve,a=self.a,tail=err.tolist())
    def real(self,ix):
        assert ix.max()<=self.n//4
        src=self.src;h=self.h;J=self.j;v=ix*(2*np.pi/self.n)
        t=src.angle(v*src.C);d=src.at(v,K=self.cfg['start_K'])
        X,T,V,N=[d[k]*[1.,1.,h] for k in ['X','T','V','N']]
        V*=h
        (c,cx,_),(m,mx,_),(a,ax,axx)=src.curvatures(t,self.cfg['start_K'])
        m*=h;mx*=h
        assert max(abs(c-d["k"]).max(),abs(m-h*d["m"]).max(),abs(a-d["n"]).max())<5.e-9
        Tx=-J*(self.turn*V+mul(c,N))
        Vx=J*(self.turn*T-mul(m,N))
        Nx=J*(mul(c,T)+mul(m,V))
        Vxx=J*(self.turn*Tx-mul(mx,N)-mul(m,Nx))
        Nxx=J*(mul(cx,T)+mul(c,Tx)+mul(mx,V)+mul(m,Vx))
        A=-mul(a,N)
        Ax=-mul(ax,N)-mul(a,Nx)
        Axx=-mul(axx,N)-2*mul(ax,Nx)-mul(a,Nxx)
        return np.stack([[X,V,A],[J*T,Vx,Ax],[J*Tx,Vxx,Axx]]),np.stack([N,Nx,Nxx])
    def physical(self,ix):return self.real(ix)[0]
    def tail(self,ix):return Literal.tail(self,ix)

# The mixed product formula will apply the same switch to the nominal position
# and to every free perturbation, including the three Cartesian polar controls.
order=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
def multiply(O,h,identity=False):
    Z=[]
    for i,j in order:
        acc=0*O[0]
        for a in range(i+1):
            for b in range(j+1):
                v=h[order.index((a,b))]*comb(i,a)*comb(j,b)
                z=O[order.index((i-a,j-b))]
                if sp.issparse(z):acc+=weighted(z,v)
                else:acc+=v.reshape((-1,)+(1,)*(z.ndim-1))*z
        Z.append(acc)
    return Z

class Grid(disk.Grid):
    def __init__(self,rim,cfg,y,ix,jac):
        super().__init__(rim,cfg,y,ix,jac)
        R=rim;L=cfg['scale'];a=R.a
        nx=len(ix)
        s=L*y
        z=(s-cfg['depth'])/cfg['exit']
        h=np.clip(z,0,1)
        A=np.stack([piece(h,0,j)*(L/cfg['exit'])**j for j in range(3)])
        x=ix*8./R.n
        v=((1.-x)*R.j-cfg['inside'])/cfg['taper']
        u=np.clip(v,0.,1.)
        B=np.stack([piece(u,0,i)*(-R.j/cfg['taper'])**i for i in range(3)])
        mask=np.stack([np.outer(A[j],B[i]).ravel() for i,j in order])
        rest=-mask.copy();rest[0]+=1.
        r,n=R.real(ix)
        wrap=[]
        for i,j in order:
            f=L**j*a**(j-1)*np.sin(a*s+j*np.pi/2)
            g=L**j*a**(j-1)*(np.cos(a*s+j*np.pi/2)-(1 if j==0 else 0))
            P=f[:,None,None]*r[i,1]+g[:,None,None]*n[i]
            if j==0:P+=r[i,0][None,:,:]
            wrap.append(P.reshape(-1,3))
        self.Q=np.stack(multiply(self.Q,rest))+np.stack(multiply(wrap,mask))
        self.P=np.stack(multiply(self.P,rest))
        self.ops=[multiply(t,rest) for t in self.ops]
        target=R.j*(1.+R.turn*np.sin(a*s)/a+R.curve*(np.cos(a*s)-1)/a)
        self.J0=(1.-A[0])*self.J0+A[0]*target
        self.B=(1.-A[0])[:,None]*self.B
        self.BB=sp.csr_matrix(self.B.repeat(nx,axis=0))

def verify(r,cfg,x):
    # Exact angular sector and physical meridian depth, in both charts.
    s=np.r_[0.,cfg['depth']*np.arange(1,14)/13.]
    ix=np.linspace(np.ceil((2.-(W*r.C+cfg['inside']*.999)/r.j)*r.n/8),
                   r.n//4,155).astype(int)
    o=Grid(r,r.cfg,s/r.cfg['scale'],ix,False)
    row=o.evaluate(x,info=True)
    if cfg.get('require_swept',False):
        assert row['spec'][0]<5.e-8, ('swept arc is not circular',row['spec'])
    return row
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    item=cfg['sources'][0]
    assert hashlib.sha256(Path(item['input']).read_bytes()).hexdigest()==item['sha']
    data=np.load(item['input'],allow_pickle=False)
    assert np.array_equal(data['knots'],cfg['knots']) and int(data['na'])==cfg['na']
    x=data['x'][:-1]
    Smooth.current=float(data['x'][-1])
    disk.Source=Smooth
    disk.Grid=Grid
    both.Grid=Grid
    rims=[Rim(dict(s,**{k:v for k,v in cfg.items() if k!='profiles'})) for s in cfg["profiles"]]
    rows=[]
    for k,st in enumerate(cfg['schedule']):
        cfg.update(st)
        for r in rims:r.cfg.update(st)
        obj=both.Joint(rims,cfg)
        assert obj.cut*2==len(x)
        pair=np.split(x,[obj.cut])
        log("SEAT_CLOSED",stage=k,before=obj.evaluate(x,info=True),swept=[verify(r,cfg,u) for r,u in zip(rims,pair)])
        if cfg["steps"]:x=solve(obj,x,cfg)
        pair=np.split(x,[obj.cut]);del obj
        file=dest/f'literal-sweep-{k}.npz'
        np.savez_compressed(file,x=x,tilt=Smooth.current,na=cfg['na'],knots=cfg["knots"])
        sha=hashlib.sha256(file.read_bytes()).hexdigest()
        log("LITERAL_SHA",stage=k,sha=sha)
        fine=[]
        for r,z in zip(rims,pair):
            row=disk.check(r,r.cfg,z)
            for key in ["spec","focal"]:
                _,v,t,_=row[key]
                cfg["ys"].append(v);cfg["xs"].append(t)
            fine.append(row)
        result=dict(stage=k,north=fine[0],south=fine[1],parts=both.measure(rims,pair,cfg),sha=sha)
        rows.append(result)
        (dest/'common-world.json').write_text(json.dumps(rows))
        log("BOTH_LIDS",**result)
if __name__=='__main__':main()
