"""A continuum of literal moving rim jets and a single affine-time free correction, with adaptive full-tensor and curvature hinges."""
from math import comb
from scipy.sparse.linalg import splu
import numpy as np
from scipy import sparse as sp
from scipy.integrate import cumulative_simpson
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree
from pathlib import Path
import sys,json,hashlib
from r940_lift_the_two_positive_winding_mouth_and_its_reverse_side_to_separate_signed_physical_disks_with_a_common_first_ring import Grid as BaseGrid,solve,hits,check,log,norm,parent,proj,weighted
from r940_jointly_move_both_poles_and_all_physical_caps_of_the_space_waist_using_cross_diameter_supports import Supports,directions
W=np.pi/4

def mul(x,Y):return x[:,None]*Y
def flip(Y):return Y*[1,1,-1]
class Grid(BaseGrid):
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
                cost,scale=soft(dist-cfg['limit'],cfg['excess'],cfg['spec_soft'])
                push(cost,{1:2*(a/J)[:,None]*W,2:2*(b/D)[:,None]*W},
                        -2*proj(E,W)*a/J,-2*proj(F,W)*b/D,sign*scale)
        # Curvature differential from the physical generalized eigenproblem.
        dx=(lx*lx+mx*mx)[:,None]*Xx+(mx*my)[:,None]*Xy
        dy=(mx*my)[:,None]*Xx+(my*my)[:,None]*Xy
        q=.5*np.arctan2(2*v,u-w)
        for sign,ell in [(1,lmax),(-1,lmin)]:
            a,b=np.cos(q),np.sin(q)
            if sign<0:a,b=-b,a
            val,fac=soft(sign*ell-cfg['focus'],cfg['bend'],cfg['focus_soft'])
            if not jac:f.append(val);continue
            t1=lx*a+mx*b;t2=my*b
            T=Xx*t1[:,None]+Xy*t2[:,None]
            H=H11*(t1*t1)[:,None]+H12*(2*t1*t2)[:,None]+H22*(t2*t2)[:,None]
            coeff={1:(R*proj(H,dx))[:,None]*N-2*(ell*t1)[:,None]*T,
                   2:(R*proj(H,dy))[:,None]*N-2*(ell*t2)[:,None]*T,
                   3:-R*(t1*t1)[:,None]*N,4:-2*R*(t1*t2)[:,None]*N,5:-R*(t2*t2)[:,None]*N}
            push(val,coeff,fac=sign*fac)
        val,fac=soft(rad-cfg['radius'],cfg['outer'] if cfg.get('initial',True) else 0.,.005)
        push(val,{0:head/np.maximum(rad[:,None],1.e-12)},fac=fac)
        # The upper limit of distance to any entrance label or opposite pole stays below D0.
        for Q in cfg['anchors']:
            G=X-np.asarray(Q)[None,:]
            length=norm(G)
            val,fac=soft(length-cfg['cap_diam'],cfg['outer'] if cfg.get('initial',True) else 0.,.006)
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



class Rim(parent.Rim):
    def __init__(self,cfg,time):
        n=self.n=cfg['nodes'];self.cfg=cfg;self.q=0.
        r=cfg["base"];b=cfg["gap"];p=cfg["power"]
        I=np.prod([2*i/(2*i+1) for i in range(1,p+1)])
        M=b/(I-1/(2*p+1))
        coeff={2*i:M*(-1.)**i*comb(2*p,p+i)/4**p for i in range(-p,p+1)}
        coeff[0]+=r
        for j,y in zip([4,8,12],[25,-168,143]):
            for g in [-j,j]:coeff[g]+=cfg["motion"]*time*y/672
        C=self.C=coeff[0];J=W*C
        u=np.arange(n)*(2*np.pi/n)
        a=u.copy()
        def at(a):
            rho=r+M*np.sin(a)**(2*p)
            for j,y in zip([4,8,12],[25,-168,143]):
                rho+=cfg["motion"]*time*y*np.cos(j*a)/336
            S=C*a
            for j,v in coeff.items():
                if j>0:S+=2*v*np.sin(j*a)/j
            return rho,S
        lo=np.zeros_like(a);hi=np.full_like(a,2*np.pi)
        for _ in range(56):
            a=.5*(lo+hi);rho,S=at(a)
            lo=np.where(S<C*u,a,lo);hi=np.where(S<C*u,hi,a)
        rho,S=at(a)
        assert np.max(abs(S-C*u))<2.e-13
        z=sum(v*np.exp(1j*(j+1)*a)/(j+1) for j,v in coeff.items())
        z1=sum(v*j*1j*np.exp(1j*j*a) for j,v in coeff.items()).real
        z2=sum(-v*j*j*np.exp(1j*j*a) for j,v in coeff.items()).real
        X=np.c_[z.real,z.imag,0*a]
        T=np.c_[-np.sin(a),np.cos(a),0*a]
        N=np.c_[np.cos(a),np.sin(a),0*a]
        V=np.cross(N,T)
        K=cfg["start_K"];l=K*rho
        ap=J/rho;app=-ap**2*z1/rho
        lx=K*z1*ap;lxx=K*(z2*ap**2+z1*app)
        Nx=mul(ap,T);Nxx=mul(app,T)-mul(ap**2,N)
        self.Z=np.stack([[X,V,-mul(l,N)],
                 [J*T,0*N,-mul(lx,N)-mul(l,Nx)],
                 [-mul(J*ap,N),0*N,-mul(lxx,N)-2*mul(lx,Nx)-mul(l,Nxx)]])
        self.X=X[:n//4+1];self.N=N[:n//4+1]
        self.k=(np.fft.rfftfreq(n)*n*W)[:,None]
        self.f=f=np.fft.rfft(self.Z[0],axis=1)
        self.s=(cfg['filter']*self.k)**2
        self.f[2]+=self.s*f[0]
        assert abs(X[0,0]-X[n//4,1]-b)<5.e-13
        log("ANALYTIC_OVAL",time=float(time),clock=float(C),low=float(min(rho)),high=float(max(rho)),
            axes=[float(X[0,0]),float(X[n//4,1])],tail=np.max(abs(self.tail(np.arange(0,n//4+1,5))),axis=(2,3)).tolist())
    def physical(self,ix):return self.Z[:,:,ix].copy()

class Contact:
    def __init__(self,rim,cfg,y,ix):
        self.rim=rim
        self.grid=Grid(rim,cfg,y,ix,True)
        self.cfg=cfg
    def value(self,x,jac,sites):
        o=self.grid
        cfg=self.cfg
        X,E,F=o.jets(x)[0][:3]
        V=np.cross(E,F);n2=(V*V).sum(axis=1)
        N=V/np.sqrt(n2[:,None])
        if jac:
            dx=np.cross(F,V)/n2[:,None];dy=np.cross(V,E)/n2[:,None]
        R=cfg["R"]
        weight=cfg["contact"]*np.sqrt(sites/len(X))
        f=np.zeros(2*len(X));J=[];which_rows=[]
        for sign,h in enumerate((R,-R)):
            P=X+h*N;Q=X-h*N
            tree=cKDTree(Q)
            choices=[]
            for s in [[1,1,1],[-1,1,1],[1,-1,1],[-1,-1,1]]:
                for rotor in [False]:
                    Z=flip(P*s) if rotor else P*s
                    d,i=tree.query(Z)
                    choices.append((d,i,s,rotor))
            which=np.argmin([a[0] for a in choices],axis=0)
            index=np.arange(len(P))
            for p,(d,i,s,rotor) in enumerate(choices):
                mask=(which==p)&(d<2*R-1.e-10)
                if not mask.any():continue
                I=index[mask];B=i[mask]
                L=P[I]-(flip(Q[B]) if rotor else Q[B])*s
                frame=I+sign*len(X);f[frame]=(R-(L*L).sum(axis=1)/(4*R))*weight
                which_rows.append(frame)
                if not jac:continue
                def at(I,g,r):
                    # Allow repeated indices at the other foot.
                    a=-r*(g*dx[I]).sum(axis=1);b=-r*(g*dy[I]).sum(axis=1)
                    coeff=(g,mul(a,N[I]),mul(b,N[I]))
                    C=sum(np.einsum('ni,nip->np',u,o.P[j,I]) for j,u in enumerate(coeff))
                    rows=[sp.csr_matrix(C),sp.csr_matrix((len(I),o.nu-3))]
                    for ell in range(3):
                        rows.append(sum(o.ops[ell][j][I].multiply(u[:,ell,None]) for j,u in enumerate(coeff)))
                    return sp.hstack(rows,format="csr")
                A=at(I,L,h)-at(B,flip(L*s) if rotor else L*s,-h)
                J.append(A*(-weight/(2*R)))
        if not jac:return f
        if not J:return f,sp.csr_matrix((len(f),len(x)))
        rows=np.concatenate(which_rows)
        S=sp.csr_matrix((np.ones(len(rows)),(rows,np.arange(len(rows)))),shape=(len(f),len(rows)))
        return f,S@sp.vstack(J,format="csr")

class Domain:
    def __init__(self,rim,cfg,y,ix):
        self.obj=Grid(rim,cfg,y,ix,True)
        self.support=Supports(rim,cfg,np.unique(np.r_[.0025,y[::2],.996]),np.unique(np.r_[ix[::2],rim.n//4]))
        self.n=self.obj.n
        self.touch=Contact(rim,cfg,np.unique(np.r_[.00011,y[::2],.998]),np.unique(np.r_[ix[::2],rim.n//4]))
        D=directions()
        d=np.vstack([D,D*[1,1,-1]])
        self.u=np.vstack([d,flip(d)]);self.cfg=cfg
    def evaluate(self,x,jac=False,info=False):
        raw=self.obj.evaluate(x,jac,info)
        if info:return raw
        X,E,F=self.obj.jets(x)[0][:3]
        V=np.cross(E,F);n2=(V*V).sum(axis=1)
        N=V/np.sqrt(n2[:,None]);R=self.cfg["R"]
        if jac:
            dx=np.cross(F,V)/n2[:,None];dy=np.cross(V,E)/n2[:,None]
        def support(L,r,bound,price):
            nonlocal raw
            # Normal projection and enclosing sphere of inward centers.
            P=X+r*N
            val=(L*P).sum(axis=1)-bound
            mask=val>0
            y=np.maximum(val,0.)*price
            if not jac:raw=np.r_[raw,y];return
            a=-r*(L*dx).sum(axis=1);b=-r*(L*dy).sum(axis=1)
            J=self.obj.assemble({0:L,1:mul(a,N),2:mul(b,N)},None,None)
            raw=(np.r_[raw[0],y],sp.vstack([raw[1],J.multiply((price*mask)[:,None])],format="csr"))
        for s in (R,-R):
            support(np.tile([0.,0.,-1.],(len(X),1)),s,0.,self.cfg["opposite"])
        if self.cfg["initial"]:
            P=X-R*N
            support(P/norm(P)[:,None],-R,self.cfg["cap_diam"]/2-R,self.cfg["center"])
        contact=self.touch.value(x,jac,self.n)
        if contact is not None:
            if jac:raw=(np.r_[raw[0],contact[0]],sp.vstack([raw[1],contact[1]],format="csr"))
            else:raw=np.r_[raw,contact]
        if not self.cfg["initial"]:return raw
        h,G=self.support.trace(x,self.u,jac)
        a,b=np.split(h,2);m=len(a)//2
        w=np.maximum(a,b)
        z=(w[:m]+w[m:]-self.cfg["cap_diam"])/.004
        rate=self.cfg["span_price"]*np.sqrt(self.n/m)
        r=.004*rate*np.logaddexp(z,0.)
        if not jac:return np.r_[raw,r]
        i=np.arange(2*m)+2*m*(a<b)
        A=G[i[:m]]+G[i[m:]]
        return np.r_[raw[0],r],sp.vstack([raw[1],A.multiply((rate*np.exp(-np.logaddexp(-z,0.)))[:,None])],format="csr")

def across(rim,cfg,x):
    y=np.unique(np.r_[np.linspace(.00021,.9999,65),.00001,.002,.006,.015,.023,.041])
    g=Grid(rim,cfg,y,np.linspace(0,rim.n//4,75).astype(int),False)
    X,N=g.evaluate(x,points=True)
    X=np.vstack([X,rim.X[::7],[[0.,0.,x[0]]]])
    N=np.vstack([N,rim.N[::7],[[0.,0.,1.]]])
    diameter=0.;ratio=0.;witness=[]
    for z in ([1,1,1],[-1,1,1],[1,-1,1],[-1,-1,1]):
        Y=flip(X)*z
        for i in range(0,len(X),256):
            T=X[i:i+256];U=N[i:i+256]
            d=cdist(T,Y,'sqeuclidean')
            diameter=max(float(np.sqrt(np.max(d))),diameter)
            
            Q=2*cfg["R"]*abs(U@Y.T-np.sum(T*U,axis=1)[:,None])/np.maximum(d,1.e-18)
            Q[d<1.e-13]=0
            a,b=np.unravel_index(int(np.argmax(Q)),Q.shape)
            if Q[a,b]>ratio:
                ratio=float(Q[a,b]);witness=[T[a].tolist(),Y[b].tolist()]
    return dict(cross_diameter=diameter,cross_ratio=ratio,feet=witness)

class Family:
    def __init__(self,cfg,phases):
        self.dom=[]
        n=cfg["nodes"]
        y=hits(np.array(cfg['knots']),cfg['off'])
        y=np.unique(np.r_[y,cfg['ys']])
        ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
                 np.arange(0,n//100,n//2048),n//4-np.arange(0,n//100,n//2048)]).astype(int)
        for t in phases:
            q=dict(cfg,initial=t==0.)
            rim=Rim(q,t)
            self.dom.append(Domain(rim,q,y,ix))
        self.n=sum(o.n for o in self.dom)
        o=self.dom[0].obj
        self.k=o.nu-3;self.d=o.total-self.k
        self.maps=[]
        nvar=self.k+2*self.d
        for t in phases:
            def selector(cut):
                indices=np.r_[cut:cut+3,0:self.k,cut+3:cut+self.d]
                return sp.csr_matrix((np.ones(o.total),(np.arange(o.total),indices)),shape=(o.total,nvar))
            m=(1-t)*selector(self.k)+t*selector(self.k+self.d)
            self.maps.append(m.tocsr())
    def pack(self,X):
        return np.r_[X[0,3:3+self.k],np.column_stack((X[:,:3],X[:,3+self.k:])).ravel()]
    def fields(self,x):return np.stack([M@x for M in self.maps])
    def evaluate(self,x,jac=False,info=False):
        data=[]
        for d,M in zip(self.dom,self.maps):
            t=d.evaluate(M@x,jac,info)
            if jac:t=(t[0],t[1]@M)
            data.append(t)
        if info:return [[q["spec"][0],q["focal"][0],q["area"],q["pole"][0]] for q in data]
        if jac:return np.concatenate([t[0] for t in data]),sp.vstack([t[1] for t in data],format="csr")
        return np.concatenate(data)

def review(cfg,time,x):
    rim=Rim(cfg,time)
    result=check(rim,cfg,x)
    result.update(across(rim,cfg,x))
    y=np.linspace(.00012,.9998,95)
    g=Grid(rim,cfg,y,np.linspace(0,rim.n//4,103).astype(int),False)
    X,N=g.evaluate(x,points=True)
    ratio=cfg["R"]*abs(N[:,2])/np.maximum(1.e-25,X[:,2])
    result.update(vertical_ratio=float(ratio.max()),height=float(X[:,2].min()),
        inward=float(norm(X-cfg['R']*N).max()+cfg['R']),half_diameter=float(norm(X).max()))
    return result

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input']);assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    V=np.load(f,allow_pickle=False)
    X=V["X"][[0,-1]].copy()
    assert int(V['na'])==cfg['na'] and np.all(V['knots']==cfg['knots'])
    out=[]
    for stage,level in enumerate(cfg['schedule']):
        cfg.update(level)
        times=cfg["phases"]
        F=Family(cfg,times)
        a=F.pack(X)
        log("OVAL_INITIAL",stage=stage,sites=F.n,before=F.evaluate(a,info=True))
        a=solve(F,a,cfg);X=F.fields(a)[[0,-1]]
        k=F.k
        del F
        assert np.max(abs(X[:,3:3+k]-X[0,3:3+k]))==0
        f=dest/f'peak-oval-{stage}.npz'
        np.savez_compressed(f,X=X,times=[0.,1.],knots=cfg['knots'],na=cfg['na'],k=k)
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        row=[]
        selected=set(times)
        for t in [0.,1.,.5,.25,.75,.125,.375,.625,.875]:
            x=(1-t)*X[0]+t*X[1];x[3:3+k]=X[0,3:3+k]
            rep=review(cfg,t,x)
            row.append(rep)
            log("OVAL_FIT" if t in selected else "OVAL_MIDDLE",stage=stage,sha=sha,t=t,result=rep)
        for key in ["spec","focal"]:
            for _,y,p,_ in sorted([a[key] for a in row],reverse=True):
                if not np.any(np.isclose(np.array(cfg['ys']),y,atol=.0002)):
                    cfg['ys'].append(y)
                if not np.any(np.isclose(np.array(cfg['xs']),p,atol=.002)):
                    cfg['xs'].append(p)
        out.append(row)
        (dest/'ovals.json').write_text(json.dumps(out))
if __name__=='__main__':main()
