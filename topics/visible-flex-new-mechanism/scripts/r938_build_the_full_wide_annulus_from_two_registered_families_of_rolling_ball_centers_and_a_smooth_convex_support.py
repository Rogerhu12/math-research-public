"""Build a complete new Cartesian annulus from a convex support and restore the true two hard spatial jets."""
import numpy as np
from math import pi
from scipy.special import logsumexp
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound
from r938_develop_the_actual_wide_negative_shoulder_into_its_frozen_rotational_metric_from_the_whole_registered_left_rim import spectrum


def dot(a,b):
    return np.sum(a*b,axis=-1)


def array_derivative(a):
    n=len(a);k=np.arange(n//2+1,dtype=float)
    if n%2==0:k[-1]=0
    shape=(len(k),)+(1,)*(a.ndim-1)
    return np.fft.irfft(np.fft.rfft(a,axis=0)*(1j*k.reshape(shape)),n=n,axis=0)


def unit_jet(q,qt,qtt):
    h=np.linalg.norm(q,axis=-1)
    if h.min()<1e-7:raise ArithmeticError('The normal interpolation crosses zero')
    unit=q/h[:,None];ht=dot(unit,qt)
    ut=(qt-unit*ht[:,None])/h[:,None]
    htt=dot(unit,qtt)+h*dot(ut,ut)
    utt=(qtt-unit*htt[:,None]-2*ut*ht[:,None])/h[:,None]
    return unit,ut,utt


def cutoff(distance,width):
    z=distance/width
    if z<=0:return 1.,0.,0.
    if z>=1:return 0.,0.,0.
    return 1-z**3*(10-15*z+6*z*z),-30*z*z*(1-z)**2/width,-60*z*(1-z)*(1-2*z)/width**2


def cardinal(t,extent,side):
    # t is physical time from that rim, signed in the common forward direction.
    sgn=1 if side==0 else -1
    chi,first,second=cutoff(sgn*t,extent);first*=sgn
    return np.array([[chi,t*chi,t*t*chi/2],
                     [first,chi+t*first,t*chi+t*t*first/2],
                     [second,2*first+t*second,chi+2*t*first+t*t*second/2]])


class Rim:
    def __init__(self,Y,side,u,ball,turn):
        self.side=side;self.u=u;self.L=float(Y.L)
        X,T,U,A,M,D=Y.field([float(side)],u)[:,0]
        self.X,self.T,self.U,self.A,self.M,self.D=X,T,U,A,M,D
        e=U/np.linalg.norm(U,axis=1)[:,None];shift=dot(T,e);lvec=T-e*shift[:,None];a=np.linalg.norm(lvec,axis=-1)
        radial=lvec/a[:,None];N=np.cross(e,radial);h=np.linalg.norm(U,axis=1)
        n=-(dot(A,N)-2*(shift/h)*dot(M,N)+(shift/h)**2*dot(D,N))/a**2
        m=-(dot(M,N)-(shift/h)*dot(D,N))/(a*h);ell=-dot(D,N)/h**2
        B=1/ball
        valid=(ell>0)&(ell<B)
        if not np.all(valid):
            lower=np.full(len(e),np.nan);upper=np.full(len(e),np.nan)
            offset=np.full(len(e),turn) if side==0 else np.zeros(len(e))
        else:
            lower=m*m/ell-n;upper=B-n-m*m/(B-ell)
            # Near a positive pole-side rim retain the original two-jet.
            offset=(np.maximum(0.,lower+turn*(upper-lower)) if side==0 else np.zeros(len(e)))
        self.N=N;self.Aaux=A-a[:,None]**2*offset[:,None]*N
        self.Aaux_u=array_derivative(self.Aaux)
        self.normal=self.normal_at(0.)
        self.report=dict(minimum_transverse_curvature=float(ell.min()),maximum_transverse_curvature=float(ell.max()),
            initial_mixed=float(np.max(abs(m))),original_extreme_curvatures=[float(np.min((n+ell)/2-np.hypot((n-ell)/2,m))),
                float(np.max((n+ell)/2+np.hypot((n-ell)/2,m)))],
            auxiliary_room=(float(np.min(upper-lower)) if valid.all() else None),
            auxiliary_ss_correction_range=[float(offset.min()),float(offset.max())])
    def sample(self,t):
        return self.X+t*self.T+.5*t*t*self.Aaux
    def normal_at(self,t):
        u=self.U+t*self.M+.5*t*t*self.Aaux_u;tang=self.T+t*self.Aaux
        ut=self.M+t*self.Aaux_u;q=np.cross(u,tang)
        qt=np.cross(ut,tang)+np.cross(u,self.Aaux)
        qtt=np.cross(self.Aaux_u,tang)+2*np.cross(ut,self.Aaux)
        return unit_jet(q,qt,qtt)
    def samples(self,time,stride):
        return [(self.sample(t)[::stride],self.normal_at(t)[0][::stride]) for t in time]


def support_read(rims,radius,near_angle):
    # Discrete support deficits, separated from the local and full-chart hypotheses of the theorem.
    result=[]
    for i,a in enumerate(rims):
        for j,b in enumerate(rims):
            C=a.X-radius*a.N;D=b.X-radius*b.N;n=len(C)
            maxi=(-np.inf,-1,-1);near=(-np.inf,-1,-1)
            for k in range(0,n,96):
                h=np.arange(k,min(n,k+96));v=a.N[h]@D.T-dot(a.N[h],C[h])[:,None]
                if i==j:
                    g=abs(h[:,None]-np.arange(n)[None,:])*2*pi/n
                    is_near=np.minimum(g,2*pi-g)<near_angle
                    z=np.where(is_near&(g>0),v,-np.inf);q=np.unravel_index(np.argmax(z),z.shape)
                    if z[q]>near[0]:near=float(z[q]),int(h[q[0]]),int(q[1])
                    v=np.where(is_near,-np.inf,v)
                q=np.unravel_index(np.argmax(v),v.shape)
                if v[q]>maxi[0]:maxi=float(v[q]),int(h[q[0]]),int(q[1])
            result.append(dict(source=i,target=j,distant_maximum=list(maxi),near_maximum=(list(near) if i==j else None)))
    return result


class ConvexSource:
    def __init__(self,Y,u,radius,temperature,turn,opts,previous=None):
        self.L=float(Y.L);self.r=radius;self.tau=temperature;self.u=u
        self.stored={}
        self.width=opts['normal_window']
        if previous is not None:
            if previous.r!=radius or previous.u is not u or previous.turn!=turn:raise ValueError('Different rolling centers')
            self.turn=turn;self.rims=previous.rims;self.centers=previous.centers
            self.sr={k:v for k,v in previous.sr.items() if k!='unclamped_rim_six_discrepancies'}
            self.sr['temperature']=temperature
            return
        self.turn=turn
        n=len(u);self.rims=[Rim(Y,side,u,radius,turn) for side in range(2)]
        if n%opts['center_angles']:raise ValueError('Center angular table must nest the full hard grid')
        stride=n//opts['center_angles']
        source=[]
        for i,a in enumerate(self.rims):
            # These are specified polynomial collar models. The physical donor
            # beyond the joined circles uses its original saved continuation.
            for x,nv in a.samples(np.array(opts['center_offsets'])*(1 if i==0 else -1),stride):
                source.append(x-radius*nv)
        self.centers=np.vstack(source)
        self.width=opts['normal_window'];self.sr=dict(centers=len(self.centers),radius=radius,temperature=temperature,
            maximum_center_norm=float(np.linalg.norm(self.centers,axis=1).max()),rims=[a.report for a in self.rims],
            on_rim_support_only=support_read(self.rims,radius,opts['separated_angle']))
    def normal(self,t):
        a,d=self.rims[0].normal,self.rims[1].normal
        f=t/self.L
        v=(1-f)*a[0]+f*d[0];slope=(d[0]-a[0])/self.L
        q=np.stack([v,slope,np.zeros_like(v)])
        for side,j in enumerate((a,d)):
            card=cardinal(t-side*self.L,self.width,side)
            shift=np.stack([np.zeros_like(slope),j[1]-slope,j[2]])
            q+=np.einsum('ij,juk->iuk',card,shift)
        return unit_jet(*q)
    def world(self,t):
        n,v,a=self.normal(t);C=self.centers;b=self.tau
        out=np.empty((3,len(n),3))
        for i in range(0,len(n),48):
            sl=slice(i,i+48);x=n[sl];q=v[sl];f=a[sl]
            D=x@C.T/b;log=logsumexp(D,axis=1);w=np.exp(D-log[:,None])
            raw=q@C.T;av=(w*raw).sum(axis=1);du=raw-av[:,None]
            ds=f@C.T;v1=w*du/b
            v2=w*((du/b)**2+(ds-(w*ds).sum(axis=1)[:,None]-(w*du**2).sum(axis=1)[:,None]/b)/b)
            c=w@C;c1=v1@C;c2=v2@C
            gap=self.r+b*log-dot(x,c);g1=-dot(c1,x);g2=-dot(c2,x)-dot(c1,q)
            out[:,sl]=[c+gap[:,None]*x,c1+g1[:,None]*x+gap[:,None]*q,
                       c2+g2[:,None]*x+2*g1[:,None]*q+gap[:,None]*f]
        return out
    def position(self,Y,width,keep,options):
        nm=len(Y.modes);L=float(Y.L)
        if 2*keep>=len(self.u) or keep>=nm:raise ValueError('Unresolved support frequency')
        # Smooth body is defined by its true centers. The retained output is
        # one finite Cartesian map whose own metric and curvature are measured.
        if keep not in self.stored:
            raw=np.zeros_like(Y.nodes)
            for ix,t in enumerate(Y.x*L):
                p=self.world(t)
                raw[ix,:,:keep+1]=np.array([spectrum(row,keep+1) for row in p])
            self.stored[keep]=raw
        nodes=self.stored[keep].copy()
        base=[Y.nodes[0].copy(),Y.nodes[-1].copy()]
        delta=[base[0]-nodes[0],base[1]-nodes[-1]]
        raw_discrepancy=np.stack([[np.max(np.linalg.norm(np.sum(abs(v[i])*Y.modes[:,None]**j,axis=0)))
                                    for i,j in bound.ORD] for v in delta])
        # The three discrepancies are extended mode by mode. Positions that
        # change fast in angle receive a shorter radial transport length.
        for ix,t in enumerate(Y.x*L):
            for side,v in enumerate(delta):
                dt=t-side*L
                for k in range(nm):
                    extent=max(options['minimum_extension'],width/(1+options['bandwidth_decay']*k))
                    if abs(dt)<extent:
                        nodes[ix,:,k]+=cardinal(dt,extent,side)@v[:,k]
        nodes[[0,-1]]=base
        self.sr['unclamped_rim_six_discrepancies']=raw_discrepancy.tolist()
        return bound.Position(Y.x,Y.L,nodes)
