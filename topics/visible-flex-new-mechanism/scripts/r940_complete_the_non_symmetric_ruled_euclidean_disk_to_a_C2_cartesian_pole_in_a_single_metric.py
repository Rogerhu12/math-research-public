"""Single-mirror completion of a rolled Euclidean disk using the true two-jet at all angles."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
import r940_lift_the_two_positive_winding_mouth_and_its_reverse_side_to_separate_signed_physical_disks_with_a_common_first_ring as base
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import solve,norm,proj,log,hits,piece,weighted
from r940_jointly_move_both_poles_and_all_physical_caps_of_the_space_waist_using_cross_diameter_supports import pairs

class Directrix:
    def __init__(self,cfg,width):
        self.l=l=cfg["l"]
        self.a=cfg["unit"]
        self.twist=cfg['beta']
        self.origin=complex(*cfg['origin'])
        K=np.array(cfg["k"]);d=2*l/len(K)
        edges=np.linspace(-l,l,len(K)+1)[1:-1]
        assert 0<2*width<d
        t=np.sort(np.r_[-l-5.,edges-width,edges+width,l+5.])
        self.left=t[:-1]
        self.w=np.diff(t)
        self.a0=K[np.arange(len(self.w))//2]
        self.a1=K[(np.arange(len(self.w))+1)//2]
        self.da=self.a1-self.a0
        self.th=np.r_[0.,np.cumsum(.5*(self.a0+self.a1)*self.w)][:-1]
        j=np.searchsorted(self.left,0.,side='right')-1
        self.th-=self.angle(j,-self.left[j])+self.twist
        self.z,self.wg=np.polynomial.legendre.leggauss(12)
        self.z=(self.z+1.)*.5;self.wg*=.5
        self.starts=np.r_[0.,np.cumsum(self.advance(np.arange(len(self.w)),self.w))][:-1]
        self.starts-=self.starts[j]+self.advance(np.array([j]),np.array([-self.left[j]]))[0]+self.origin*np.exp(-1j*self.twist)
    def angle(self,i,d):
        u=d/self.w[i]
        return self.th[i]+d*(self.a0[i]+self.da[i]*(u**3*(2.5+u*(-3+u))))
    def advance(self,i,d):
        return ((np.exp(1j*self.angle(i[:,None],d[:,None]*self.z)))@self.wg)*d
    def __call__(self,t):
        i=np.searchsorted(self.left,t,side='right')-1
        d=t-self.left[i]
        g=self.starts[i]+self.advance(i,d)
        v=np.exp(1j*self.angle(i,d));u=d/self.w[i]
        k=self.a0[i]+self.da[i]*u**3*(10.+u*(-15.+6.*u))
        return g,v,1j*v*k
    def surface(self,h,phi,derivatives=None):
        c=np.cos(phi);s=np.sin(phi);w=np.pi/4
        r=h*c
        f,v,a=self(r)
        def xyz(z,y):return self.a*np.stack([z.real,y,z.imag],axis=1)
        X=xyz(f,h*s)
        N=np.stack([v.imag,np.zeros(len(v)),-v.real],axis=1)
        if derivatives is None:return X,N
        p,q=derivatives
        return np.stack([X,xyz(-w*h*s*v,w*h*c),xyz(p*c*v,p*s),
                         xyz(w*w*(a*(h*s)**2-v*h*c),-w*w*h*s),
                         xyz(-w*p*s*(a*h*c+v),w*p*c),xyz(a*(p*c)**2+q*c*v,q*s)])

def angular(x,num,component):
    p=BSpline.basis_element(np.arange(-3.,4.),extrapolate=False)
    A=(1.,-1.,1.)[component]
    first=1 if A<0 else 0
    last=num-first
    for der in range(3):
        b=np.zeros((len(x),last-first+1))
        for j in range(-2,num+3):
            q=j if 0<=j<=num else -j if j<0 else 2*num-j
            if not first<=q<=last:continue
            f=A if j<0 or j>num else 1.
            b[:,q-first]+=f*(num/4)**der*np.nan_to_num(p(x*num/4-j,der))
        yield sp.csr_matrix(b)
base.angular=lambda x,n,d:list(angular(x,n,d))

def product(J,K):
    a,b,c=K
    return np.stack([a*J[0],a*J[1],a*J[2]+b*J[0],
        a*J[3],a*J[4]+b*J[1],a*J[5]+2*b*J[2]+c*J[0]])

class Roll:
    def __init__(self,cfg):
        self.cfg=cfg;self.n=n=cfg['nodes'];self.q=1.
        self.C=cfg["l"]*cfg["unit"]
        self.g=Directrix(cfg,cfg['eps'])
        self.h=Directrix(cfg,cfg['blend'])
        phi=np.linspace(0,np.pi,n//2+1)
        self.X,self.N=self.g.surface(cfg["l"],phi)
        log("BOUNDARY",xtips=self.X[[0,-1]].tolist(),normals=self.N[[0,-1]].tolist(),
            long=self.X[n//4].tolist(),C=self.C)
    def disk(self,nx,ny):
        l=self.cfg['l']
        s,t=np.meshgrid(np.linspace(-l,l,nx),np.linspace(0,1,ny))
        U=s.ravel();V=t.ravel()*np.sqrt(np.maximum(0.,l*l-U*U))
        return self.g.surface(np.hypot(U,V),np.arctan2(V,U))
    def basis(self,y,ix):
        # The actual ruled continuation and all switch functions have prescribed jets.
        cfg=self.cfg;L=cfg['scale']
        W=np.pi/4;A=cfg['start_span'];s=y/A
        d=L/cfg["unit"];m=1+s**3
        repeat=lambda x:x.repeat(len(ix))
        h=repeat(cfg['l']+d*y*m**(-1./3))
        p=repeat(d*m**(-4./3))
        q=repeat(-4*d*s*s/A*m**(-7./3))
        phi=np.tile(ix*2*np.pi/self.n,len(y))
        def mix(c):return [repeat(piece(np.minimum(y/c,1.),0,j)/c**j)[:,None] for j in range(3)]
        B=self.h.surface(h,phi,(p,q))
        zero=self.g.surface(h,phi,(p,q))
        Q=product(B+product(zero-B,mix(cfg['literal'])),mix(1.))
        P=np.zeros((6,len(h),3,3))
        for j in range(3):
            r0=repeat((-1)**j*piece(1-y,0,j))
            r1=repeat((-1)**j*piece(1-y,1,j)*L)
            r2=repeat(-(-1)**j*piece(1-y,2,j)*L*L)
            for i in range(3-j):
                z={(0,0):0,(1,0):1,(0,1):2,(2,0):3,(1,1):4,(0,2):5}[i,j]
                Q[z,:,0]+=r1*W**i*np.cos(phi+i*np.pi/2)
                Q[z,:,1]+=r1*W**i*np.sin(phi+i*np.pi/2)
                if i==0:P[z,:,2,0]=r0
                cs=(2*W)**i*np.cos(2*phi+i*np.pi/2)
                P[z,:,2,1]=.5*r2*((i==0)+cs)
                P[z,:,2,2]=.5*r2*((i==0)-cs)
        return Q,P

class Full:
    def __init__(self,rim,cfg,y,ix):
        self.rim=rim;self.cfg=cfg;self.obj=o=base.Grid(rim,cfg,y,ix,True)
        self.n=o.n
        a,b=np.meshgrid(np.linspace(0,np.pi,22),np.linspace(0,np.pi/2,13))
        a=a.ravel();b=b.ravel()
        self.d=np.unique(np.array([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)]).T.round(13),axis=0)
        self.d/=norm(self.d)[:,None]
        self.axes=np.vstack([self.d,self.d*[-1.,1.,-1.]])
        self.sample=(np.arange(len(y))[:,None]*len(ix)+np.unique(np.r_[np.arange(len(ix))[::2],len(ix)-1])).ravel()
        self.bottom=rim.disk(115,11)[0]
    def evaluate(self,x,jac=False,info=False):
        obj=self.obj
        f=obj.evaluate(x,jac,info)
        if info:return f
        idx=self.sample
        X=np.vstack([obj.jets(x)[0][0,idx],[[0.,0.,x[0]]],self.bottom])
        Y=X.copy();Y[:,1]=np.abs(Y[:,1])
        score=Y@self.axes.T
        i=score.argmax(axis=0)
        h=score[i,np.arange(len(i))]
        m=len(self.d);k=len(idx)
        cfg=self.cfg
        width=h[:m]+h[m:]
        fac=np.sqrt(self.n/m)*cfg['width_price']
        t=(width-cfg['cap_diam'])/.003
        cost=.003*fac*np.logaddexp(t,0.)
        if not jac:return np.r_[f,cost]
        local=self.axes.copy()
        local[:,1]*=np.sign(X[i,1])
        mask=(i<k)[:,None]
        a=idx[np.minimum(k-1,i)]
        P=np.einsum("ij,ijt->it",local*mask,obj.P[0,a])
        P[i==k,0]+=local[i==k,2]
        parts=[sp.csr_matrix(P),sp.csr_matrix((len(i),obj.nu-3))]
        for j in range(3):
            parts.append(obj.ops[j][0][a].multiply(mask*local[:,j,None]))
        B=sp.hstack(parts,format='csr')
        V=weighted(B[:m]+B[m:],fac*np.exp(-np.logaddexp(-t,0.)))
        return np.r_[f[0],cost],sp.vstack([f[1],V],format="csr")

def measure(rim,x,cfg):
    y=np.linspace(.00021,.99979,66)
    ix=np.rint(np.linspace(0,rim.n//2,100)).astype(int)
    obj=base.Grid(rim,cfg,y,ix,False)
    X,N=obj.evaluate(x,points=True)
    A,B=rim.disk(151,33)
    pieces=[(np.vstack([X,[[0.,0.,x[0]]]]),np.vstack([N,[[0.,0.,1.]]])),
            (np.vstack([A,rim.X[::5]]),np.vstack([B,rim.N[::5]]))]
    return pairs(pieces,[[1,1,1],[1,-1,1]])

def check(rim,cfg,x):
    n=rim.n
    y=hits(np.array(cfg['knots']),[.015,.158,.371,.528,.715,.873,.98])
    y=np.unique(np.r_[y,np.geomspace(2.e-6,.006,16),1.-np.geomspace(2.e-5,.012,15)])
    checks=[]
    for i,yy in enumerate(np.array_split(y,16)):
        ix=np.unique(np.r_[0,n//2,np.arange((3*i+1)%(n//1536),n//2,n//1536),np.arange(n//200),n//2-np.arange(n//200)])
        obj=base.Grid(rim,cfg,yy,ix,False)
        checks.append(obj.evaluate(x,info=True))
        del obj
    joint={}
    for key in checks[0]:
        a=[v[key] for v in checks]
        if key=='n':joint[key]=sum(a)
        elif key in ('area','flow','low_focus','Jmin','Dmin','vertical'):joint[key]=min(a)
        else:joint[key]=max(a)
    joint["pairs"]=measure(rim,x,cfg)
    nodes,weights=np.polynomial.legendre.leggauss(6)
    r=np.array(cfg['knots'])
    y=.5*(r[1:]+r[:-1])[:,None]+.5*np.diff(r)[:,None]*nodes
    yy=.5*np.diff(r)[:,None]*weights
    obj=base.Grid(rim,cfg,y.ravel(),np.arange(2),False)
    joint["length"]=float(yy.ravel()@obj.jets(x)[2][::2])
    joint["rms_max_block"]=joint.pop("rms")
    return joint


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    rim=Roll(cfg)
    n=rim.n
    x=None;report=[]
    for k,level in enumerate(cfg["schedule"]):
        cfg.update(level)
        y=hits(np.array(cfg["knots"]),cfg["off"])
        y=np.unique(np.r_[y,cfg['ys']])
        ix=np.unique(np.r_[np.rint(np.linspace(0,n//2,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
                 np.arange(0,n//100,n//1536),n//2-np.arange(0,n//100,n//1536)]).astype(int)
        obj=Full(rim,cfg,y,ix)
        if x is None:x=np.r_[cfg['pole'],np.zeros(obj.obj.total-3)]
        log("OPEN_ROLL_INIT",stage=k,**obj.evaluate(x,info=True))
        x=solve(obj,x,cfg)
        training=obj.evaluate(x,info=True)
        del obj
        f=dest/f'rolled-physical-chart-{k}.npz'
        np.savez_compressed(f,x=x,angles=cfg['na'],knots=cfg['knots'],scale=cfg["scale"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        log("OPEN_ROLL_SAVE",stage=k,sha=sha)
        test=check(rim,cfg,x)
        for key in ["spec","focal","radius"]:
            _,v,t,_=test[key]
            cfg["ys"].append(v);cfg["xs"].append(t)
        row=dict(stage=k,train=training,independent=test,sha=sha)
        report.append(row)
        (dest/'solved-roll.json').write_text(json.dumps(report,indent=2))
        log("OPEN_ROLL_HOLDOUT",**row)
if __name__=='__main__':main()
