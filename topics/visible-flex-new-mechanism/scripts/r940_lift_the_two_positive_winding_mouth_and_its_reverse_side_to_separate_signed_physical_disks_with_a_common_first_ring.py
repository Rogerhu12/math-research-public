"""Actual alternating-sign lift of one side of the tilted mouth using signed radial speeds."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
from scipy.spatial.distance import cdist
import sys,json,hashlib
import r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions as parent
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import piece,log,hits,angular,weighted,solve,norm,proj,exposure
from r940_construct_a_spatial_tilted_single_waist_with_constant_geodesic_curvature_and_one_pole_passing_three_boundary_degrees import Source

def source_quarter(n):
    src=Source()
    q=src.at(np.linspace(0,np.pi/2,n),K=0.)
    return q['X'],q['T'],q['V'],q['N'],q['k'],q['m'],q['n'],src.C,src.q

class Rim(parent.Rim):
    def __init__(self,cfg,w=None,eps=None):
        self.cfg=cfg;n=self.n=cfg['nodes']
        h=cfg['side']
        X,T,V,N,c,m,a,self.C,self.q=source_quarter(n//4+1)
        self.q*=h
        a=(m*m+cfg['start_K'])/c
        X,T,V,N=[v*np.array([1.,1.,h]) for v in [X,T,V,N]]
        V*=h;m*=h
        self.X=X;self.N=N
        # Two vertical mirror planes, index zero at the long axis.
        def expand(A,j=1):
            M=np.r_[A[:-1],j*A[:0:-1]*[-1,1,1]]
            return np.r_[M,M*[-1,-1,1]]
        J=self.C*np.pi/4
        first=np.stack([expand(X),expand(V),expand(-a[:,None]*N)])
        exact=np.stack([J*expand(T,-1),-J*J*expand(c[:,None]*N+(self.q/self.C)*V),
                         J*expand((self.q/self.C)*T-m[:,None]*N,-1)])
        self.k=np.fft.rfftfreq(n)[:,None]*n*np.pi/4
        self.f=f=np.fft.rfft(first,axis=1)
        self.s=(cfg['filter']*self.k)**2
        self.f[2]+=self.s*f[0]
        fft=np.fft.irfft(np.stack([1j*self.k*f[0],-self.k**2*f[0],1j*self.k*f[1]]),n,axis=1)
        log("TRUE_SPATIAL_QUARTER",side=h,C=self.C,q=self.q,X0=X[0].tolist(),X1=X[-1].tolist(),
            derivatives=np.max(abs(fft-exact),axis=(1,2)).tolist(),
            curvatures=[float(c.min()),float(c.max()),float(abs(m).max()),float(a.min()),float(a.max())],
            frame=float(norm(np.cross(T,V)-N).max()))
    def tail(self,ix):
        # Diagnostic Fourier input. It still needs its exact seam extension.
        return np.zeros((3,3,len(ix),3))

class Grid:
    def __init__(self,rim,cfg,y,ix,jac):
        self.cfg=cfg;self.rim=rim;L=cfg['scale']
        self.ix=ix;self.y=y;self.n=n=len(y)*len(ix)
        self.Q,self.P=rim.basis(y,ix)
        r=np.array(cfg['knots'])
        S=BSpline(np.r_[[0.]*5,r,[1.]*5],np.eye(len(r)+4)[:,3:-3],5)
        self.B=B=S(y)
        self.k=k=B.shape[1]
        self.nu=3+2*k
        self.J0=np.pi/4*(rim.C*piece(y,0)+rim.q*L*piece(y,1)-rim.C*cfg['start_K']*L*L*piece(y,2)+L*piece(1.-y,1))
        self.D0=np.full(len(y),L)
        self.ops=[];self.sizes=[];self.jac=jac
        self.BB=sp.csr_matrix(B.repeat(len(ix),axis=0))
        for d in range(3):
            h=angular(ix*8./rim.n,cfg['na'],d)
            m=[sp.kron(sp.csr_matrix(S(y,j)),h[i],format='csr') for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
            self.ops.append(m)
            self.sizes.append(m[0].shape[1])
        self.total=self.nu+sum(self.sizes)
    def jets(self,x):
        Y=self.Q+np.einsum('kgip,p->kgi',self.P,x[:3])
        J=self.J0+self.B@x[3:3+self.k]
        D=self.D0+self.B@x[3+self.k:self.nu]
        ptr=self.nu
        for j,l in enumerate(self.sizes):
            c=x[ptr:ptr+l];ptr+=l
            for i,m in enumerate(self.ops[j]):Y[i,:,j]+=m@c
        return Y,J.repeat(len(self.ix)),D.repeat(len(self.ix))
    def assemble(self,coeff,dJ,dD):
        cg=np.zeros((self.n,3))
        for i,q in coeff.items():
            cg+=np.einsum('ni,nip->np',q,self.P[i])
        out=[sp.csr_matrix(cg)]
        for q in [dJ,dD]:out.append(weighted(self.BB,q) if q is not None else sp.csr_matrix(self.BB.shape))
        for d in range(3):
            L=self.ops[d]
            out.append(sum(weighted(L[i],q[:,d]) for i,q in coeff.items()) if coeff else sp.csr_matrix(L[0].shape))
        return sp.hstack(out,format="csr")
    def evaluate(self,x,jac=False,info=False,points=False):
        cfg=self.cfg;L=cfg["scale"];n=self.n;R=cfg["R"]
        if not .18<x[0]<2.7:raise ValueError("height")
        Y,J,D=self.jets(x)
        if J.min()<=0 or D.min()<=0:raise ValueError("polar chart")
        X,Xx,Xy,H11,H12,H22=Y
        E=Xx/J[:,None];F=Xy/D[:,None]
        ca=proj(E,E);cb=proj(E,F);cc=proj(F,F);NN=np.cross(E,F)
        det=norm(NN)
        if det.min()<1.e-5:raise ValueError("degenerate")
        N=NN/det[:,None]
        if points:return X,N
        head=X.copy();head[:,2]=0.
        rad=norm(head)
        flow=proj(X,N)
        # E/e and (e F - b E/e)/det are orthonormal.
        ee=np.sqrt(ca)
        lx=1./(J*ee);mx=-cb/(J*ee*det);my=ee/(D*det)
        k11=-R*proj(N,H11);k12=-R*proj(N,H12);k22=-R*proj(N,H22)
        u=k11*lx**2;v=lx*(k11*mx+k12*my);w=mx*mx*k11+2*mx*my*k12+my*my*k22
        lmax=.5*(u+w+np.hypot(u-w,2*v))
        lmin=u+w-lmax
        gr=.5*(abs(ca+cc-2)+np.hypot(ca-cc,2*cb))
        focus=np.maximum(abs(lmax),abs(lmin))
        if info:
            def hit(q):
                at=q.argmax();i,j=divmod(at,len(self.ix))
                return [float(q[at]),float(self.y[i]),float(8*self.ix[j]/self.rim.n),X[at].tolist()]
            return dict(spec=hit(gr),focal=hit(focus),radius=hit(rad),area=float(det.min()),
                 rms=float(np.mean(gr*gr)**.5),flow=float(flow.min()),n=n,pole=x[:3].tolist(),
                 pole_focal=float(R*np.max(abs(x[1:3]))),Jmin=float(J.min()),Dmin=float(D.min()),
                 high_D=float(D.max()),Jmax=float(J.max()),low_focus=float(lmin.min()),
                 vertical=float(N[:,2].min()))
        f=[];M=[]
        def push(val,coeff,dJ=None,dD=None,fac=None):
            f.append(val)
            if jac:
                A=self.assemble(coeff,dJ,dD)
                if fac is not None:A=weighted(A,fac)
                M.append(A)
        def soft(t,weight,s=.01):
            return weight*s*np.logaddexp(t/s,0.),weight*np.exp(-np.logaddexp(-t/s,0.))
        # Gram tensor in the diagonal material frame
        t=cfg['metric'];rt=np.sqrt(2.)
        push(t*(ca-1),{1:(2*E/J[:,None])},-2*ca/J,None,np.full(n,t))
        push(t*rt*cb,{1:F/J[:,None],2:E/D[:,None]},-cb/J,-cb/D,np.full(n,t*rt))
        push(t*(cc-1),{2:(2*F/D[:,None])},None,-2*cc/D,np.full(n,t))
        if cfg['excess']>0:
            q=.5*np.arctan2(2*cb,ca-cc)
            for sign in (1,-1):
                a,b=np.cos(q),np.sin(q)
                if sign<0:a,b=-b,a
                W=E*a[:,None]+F*b[:,None]
                dist=sign*(proj(W,W)-1)
                cost,scale=soft(dist-cfg['limit'],cfg['excess'],.02)
                push(cost,{1:2*(a/J)[:,None]*W,2:2*(b/D)[:,None]*W},
                        -2*proj(E,W)*a/J,-2*proj(F,W)*b/D,sign*scale)
        # Curvature differential from the physical generalized eigenproblem.
        dx=(lx*lx+mx*mx)[:,None]*Xx+(mx*my)[:,None]*Xy
        dy=(mx*my)[:,None]*Xx+(my*my)[:,None]*Xy
        q=.5*np.arctan2(2*v,u-w)
        for sign,ell in [(1,lmax),(-1,lmin)]:
            a,b=np.cos(q),np.sin(q)
            if sign<0:a,b=-b,a
            val,fac=soft(sign*ell-cfg['focus'],cfg['bend'],.012)
            if not jac:f.append(val);continue
            t1=lx*a+mx*b;t2=my*b
            T=Xx*t1[:,None]+Xy*t2[:,None]
            H=H11*(t1*t1)[:,None]+H12*(2*t1*t2)[:,None]+H22*(t2*t2)[:,None]
            coeff={1:(R*proj(H,dx))[:,None]*N-2*(ell*t1)[:,None]*T,
                   2:(R*proj(H,dy))[:,None]*N-2*(ell*t2)[:,None]*T,
                   3:-R*(t1*t1)[:,None]*N,4:-2*R*(t1*t2)[:,None]*N,5:-R*(t2*t2)[:,None]*N}
            push(val,coeff,fac=sign*fac)
        val,fac=soft(rad-cfg['radius'],cfg['outer'],.005)
        push(val,{0:head/np.maximum(rad[:,None],1.e-12)},fac=fac)
        # The upper limit of distance to any entrance label or opposite pole stays below D0.
        for Q in cfg['anchors']:
            G=X-np.asarray(Q)[None,:]
            length=norm(G)
            val,fac=soft(length-cfg['cap_diam'],cfg['outer'],.006)
            push(val,{0:G/np.maximum(length[:,None],1.e-12)},fac=fac)
        val,fac=soft(cfg['flow']-flow,cfg['star'],.014)
        push(val,{0:N,1:-proj(X,dx)[:,None]*N,2:-proj(X,dy)[:,None]*N},fac=-fac)
        val,fac=soft(cfg['min_area']-det,cfg['area'],.018)
        push(val,{1:det[:,None]*dx,2:det[:,None]*dy},-det/J,-det/D,-fac)
        # Interior coordinate rates and height of the actual pole
        val,fac=soft(.58-D,2.5,.035)
        push(val,{},None,-np.ones(n),fac)
        val,fac=soft(self.J0.repeat(len(self.ix))*.38-J,2.5,.018)
        push(val,{},-np.ones(n),None,fac)
        val,fac=soft(np.array([cfg["min_height"]-x[0],R*abs(x[1])-.966,R*abs(x[2])-.966]),
                     np.sqrt(n)*np.array([4.,.16,.16]),.006)
        f.append(val)
        if jac:
            M.append(sp.hstack([sp.diags(fac*[-1.,R*np.sign(x[1]),R*np.sign(x[2])]),
                         sp.csr_matrix((3,self.total-3))],format='csr'))
        r=np.concatenate(f)
        if jac:
            A=sp.vstack(M,format='csr');A.eliminate_zeros()
            return r,A
        return r


def check(rim,cfg,x):
    n=rim.n
    y=hits(np.array(cfg['knots']),[.015,.158,.371,.528,.715,.873,.98])
    y=np.unique(np.r_[y,np.geomspace(2.e-6,.006,16),1.-np.geomspace(2.e-5,.012,15)])
    checks=[]
    for i,yy in enumerate(np.array_split(y,16)):
        ix=np.unique(np.r_[0,n//4,np.arange((3*i+1)%(n//2048),n//4,n//2048),np.arange(n//200),n//4-np.arange(n//200)])
        obj=Grid(rim,cfg,yy,ix,False)
        checks.append(obj.evaluate(x,info=True))
        del obj
    joint={}
    for key in checks[0]:
        a=[v[key] for v in checks]
        if key=='n':joint[key]=sum(a)
        elif key in ('area','flow','low_focus','Jmin','Dmin','vertical'):joint[key]=min(a)
        else:joint[key]=max(a)
    yy=np.linspace(.0001,.9999,57)
    obj=Grid(rim,cfg,yy,np.linspace(0,n//4,49).astype(int),False)
    X,N=obj.evaluate(x,points=True)
    del obj
    X=X.reshape(len(yy),49,3);N=N.reshape(len(yy),49,3)
    def mirror(Z):
        hemi=np.concatenate([Z[:,:-1],Z[:,1:][:,::-1]*[-1.,1.,1.]],axis=1)
        return np.concatenate([hemi,-hemi*[1.,1.,-1.]],axis=1).reshape(-1,3)
    X=mirror(X);N=mirror(N)
    X=np.vstack([X[::2],rim.X[::8],[[0.,0.,x[0]]]])
    N=np.vstack([N[::2],rim.N[::8],[[0.,0.,1.]]])
    joint["contacts"]=exposure(X,N,cfg["R"])
    joint["full_count"]=len(X)
    joint["diameter"]=max(float(cdist(X[i:i+128],X).max()) for i in range(0,len(X),128))
    nodes,weights=np.polynomial.legendre.leggauss(6)
    r=np.array(cfg['knots'])
    y=.5*(r[1:]+r[:-1])[:,None]+.5*np.diff(r)[:,None]*nodes
    yy=.5*np.diff(r)[:,None]*weights
    obj=Grid(rim,cfg,y.ravel(),np.arange(2),False)
    joint["length"]=float(yy.ravel()@obj.jets(x)[2][::2])
    joint["rms_max_block"]=joint.pop("rms")
    return joint


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    rim=Rim(cfg)
    n=rim.n
    x=None;report=[]
    for k,level in enumerate(cfg["schedule"]):
        cfg.update(level)
        y=hits(np.array(cfg["knots"]),cfg["off"])
        y=np.unique(np.r_[y,cfg['ys']])
        ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
                 np.arange(0,n//100,n//2048),n//4-np.arange(0,n//100,n//2048)]).astype(int)
        obj=Grid(rim,cfg,y,ix,True)
        if x is None:x=np.r_[cfg['pole'],np.zeros(obj.total-3)]
        log("TWO_MOUTHS_INIT",stage=k,**obj.evaluate(x,info=True))
        x=solve(obj,x,cfg)
        training=obj.evaluate(x,info=True)
        del obj
        f=dest/f'tilted-physical-chart-{k}.npz'
        np.savez_compressed(f,x=x,angles=cfg['na'],knots=cfg['knots'],scale=cfg["scale"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        log("TWO_MOUTHS_SAVE",stage=k,sha=sha)
        test=check(rim,cfg,x)
        for key in ["spec","focal","radius"]:
            _,v,t,_=test[key]
            cfg["ys"].append(v);cfg["xs"].append(t)
        row=dict(stage=k,train=training,independent=test,sha=sha)
        report.append(row)
        (dest/'actual-tilted-side.json').write_text(json.dumps(report,indent=2))
        log("TWO_MOUTHS_HOLDOUT",**row)
if __name__=='__main__':main()
