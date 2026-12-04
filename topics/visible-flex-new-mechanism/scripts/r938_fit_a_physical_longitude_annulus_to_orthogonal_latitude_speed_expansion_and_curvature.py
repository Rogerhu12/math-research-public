"""A physical longitude graph, two intrinsic expansion rates, and its two angular flows."""
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly, CubicSpline
from scipy.optimize import linprog
from scipy.special import roots_legendre

from r938_turn_the_complete_smyth_and_rolled_polar_rims_toward_vertical_rulings_and_join_the_two_space_curves import evaluate_columns
from r938_measure_full_two_ended_spatial_turns_and_the_horizontally_ruled_bridge_on_the_single_smyth_carrier import RegisteredPatch
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic

TAU=2*np.pi

def norm(x):
    return np.linalg.norm(x,axis=-1)

def dot(a,b):
    return np.sum(a*b,axis=-1)

def pack(a,b,c):
    return np.stack(np.broadcast_arrays(a,b,c),axis=-1)

class Ring:
    def __init__(self,curve):
        angle=np.unwrap(np.arctan2(curve[:,1],curve[:,0]))
        self.start=angle
        seam=angle[0]+TAU
        turns=np.diff(np.r_[angle,seam])
        if turns.min()<=0:
            raise ValueError('A stored terminal ring is not a degree-one physical-longitude graph')
        R=norm(curve[:,:2])
        data=np.column_stack((np.log(R),curve[:,2]))
        self.spline=CubicSpline(np.r_[angle,seam],np.vstack((data,data[0])),bc_type='periodic')
        self.min_radius=R.min()
        self.min_angle_speed=turns.min()*len(R)/TAU

class LongitudeSurface:
    def __init__(self,north,south):
        self.upper=Ring(north.terminal)
        self.lower=Ring(south.terminal)
        # Every control vanishes through order two at both complete spatial mouths.
        q=Polynomial([0.,1.])
        common=64*q**3*(1-q)**3
        self.radials=[[(common*g).deriv(n) for n in range(3)] for g in [1,2*q-1]]
        self.frequencies=np.array([0,2,2,4,4,6,6])
        self.phase=np.array([0.,0.,-np.pi/2,0.,-np.pi/2,0.,-np.pi/2])
        self.coefficients=np.zeros((2,2,7))
        self.knots=np.linspace(0,1,97)

    def scalar_jets(self,q,phi):
        q,phi=np.broadcast_arrays(q,phi)
        w,wp,wpp=quintic(q)
        upper=self.upper.spline(phi);lower=self.lower.spline(phi)
        upper_phi=self.upper.spline(phi,1);lower_phi=self.lower.spline(phi,1)
        upper_pp=self.upper.spline(phi,2);lower_pp=self.lower.spline(phi,2)
        U,Z=upper[...,0],upper[...,1]
        D,G=(lower-upper)[...,0],(lower-upper)[...,1]
        dU,dZ=upper_phi[...,0],upper_phi[...,1]
        dD,dG=(lower_phi-upper_phi)[...,0],(lower_phi-upper_phi)[...,1]
        ddU,ddZ=upper_pp[...,0],upper_pp[...,1]
        ddD,ddG=(lower_pp-upper_pp)[...,0],(lower_pp-upper_pp)[...,1]
        L=[U+w*D,wp*D,dU+w*dD,wpp*D,wp*dD,ddU+w*ddD]
        z=[Z+q*G,G.copy(),dZ+q*dG,np.zeros_like(q),dG.copy(),ddZ+q*ddG]
        if np.any(self.coefficients):
            f=self.frequencies
            # Process one radial and one harmonic contribution at a time on the large inversion arrays.
            for i,d in enumerate(self.radials):
                rows=[p(q) for p in d]
                for k in range(len(f)):
                    cs=self.coefficients[:,i,k]
                    if not np.any(cs):
                        continue
                    a=f[k]*phi+self.phase[k]
                    ca=np.cos(a);da=-f[k]*np.sin(a);dda=-f[k]**2*ca
                    for out,c in zip([L,z],cs):
                        if c!=0:
                            out[0]=out[0]+c*rows[0]*ca
                            out[1]=out[1]+c*rows[1]*ca
                            out[2]=out[2]+c*rows[0]*da
                            out[3]=out[3]+c*rows[2]*ca
                            out[4]=out[4]+c*rows[1]*da
                            out[5]=out[5]+c*rows[0]*dda
        R=np.exp(L[0])
        radial=[R,R*L[1],R*L[2],R*(L[3]+L[1]**2),R*(L[4]+L[1]*L[2]),R*(L[5]+L[2]**2)]
        return radial,z

    def local(self,q,phi):
        R,z=self.scalar_jets(q,phi)
        Xq=pack(R[1],0,z[1])
        Xu=pack(R[2],R[0],z[2])
        Xqq=pack(R[3],0,z[3])
        Xqu=pack(R[4],R[1],z[4])
        Xuu=pack(R[5]-R[0],2*R[2],z[5])
        return pack(R[0],0,z[0]),Xq,Xu,Xqq,Xqu,Xuu

    def diagnostics(self,q,phi):
        X,Xq,Xu,Xqq,Xqu,Xuu=self.local(q,phi)
        G=dot(Xu,Xu)
        F=dot(Xq,Xu)
        V=-F/G
        W=Xq+V[...,None]*Xu
        A=norm(W)
        B=-dot(W,Xuu)/G
        N=np.cross(Xq,Xu);N/=norm(N)[...,None]
        II=[dot(N,z) for z in [Xqq,Xqu,Xuu]]
        curv=[]
        for t in np.arange(8)*np.pi/8:
            c=np.cos(t)/A
            d=np.sin(t)/np.sqrt(G)+c*V
            curv.append(c*c*II[0]+2*c*d*II[1]+d*d*II[2])
        return np.log(A),B,np.stack(curv,axis=-1),Xq[...,2],X,Xu,N

    def velocity(self,q,phi):
        _,a,b,aa,ab,bb=self.local(q,phi)
        G=dot(b,b);F=dot(a,b)
        V=-F/G
        Gq=2*dot(b,ab);Gp=2*dot(b,bb)
        Fq=dot(aa,b)+dot(a,ab);Fp=dot(ab,b)+dot(a,bb)
        Vq=-(Fq+V*Gq)/G
        Vp=-(Fp+V*Gp)/G
        h=.16
        a,ap,_=quintic(np.clip(q/h,0,1))
        b,bp,_=quintic(np.clip((1-q)/h,0,1))
        weight=a*b
        slope=(ap*b-a*bp)/h
        return weight*V, slope*V+weight*Vq+weight**2*Vp*V

    def rates(self,q,phi,Blimit):
        A,B,curv,zq,X,Xu,N=self.diagnostics(q,phi)
        # The mean is a free scalar on each entire latitude.
        dA=A-A.mean(axis=1,keepdims=True)
        dB=B-B.mean(axis=1,keepdims=True)
        return [dA.ravel(),dB.ravel(),curv.ravel()/Blimit],zq.ravel()

    def fit(self,steps,Blimit):
        shape=self.coefficients.shape
        q=np.unique(np.r_[np.linspace(.015,.985,22),.045,.08,.12,.88,.92,.955])[:,None]
        phi=(TAU*(np.arange(56)+.17)/56)[None,:]
        q2=np.unique(np.r_[q.ravel(),np.linspace(.006,.994,36)])[:,None]
        phi2=(TAU*(np.arange(91)+.43)/91)[None,:]
        weights=np.array([1.,.34,2.4])
        def cost(r):
            a=[np.max(abs(v)) for v in r]
            return float(np.dot(weights,[a[0],a[1],max(0.,a[2]-1)])),a
        history=[]
        for step in range(steps):
            old=self.coefficients.copy()
            residual,zq=self.rates(q,phi,Blimit)
            base=zq.copy()
            mats=[np.empty((len(v),old.size)) for v in residual]
            dz=np.empty((len(zq),old.size))
            for k in range(old.size):
                self.coefficients=old.copy()
                self.coefficients.flat[k]+=1e-5
                new,zz=self.rates(q,phi,Blimit)
                for J,first,last in zip(mats,residual,new):
                    J[:,k]=(last-first)/1e-5
                dz[:,k]=(zz-base)/1e-5
            self.coefficients=old.copy()
            stack=[];right=[]
            def constraints(matrix,bound,group=None):
                ext=np.pad(matrix,((0,0),(0,3)))
                if group is not None:
                    ext[:,old.size+group]=-1
                stack.append(ext)
                right.append(bound)
            for g,(J,v) in enumerate(zip(mats,residual)):
                floor=float(g==2)
                for sign in [-1,1]:
                    constraints(sign*J,floor-sign*v,g)
            constraints(dz,-.12-base)
            bounds=[(-.047,.047)]*old.size+[(0,None)]*3
            result=linprog(np.r_[np.zeros(old.size),weights],A_ub=np.vstack(stack),
                           b_ub=np.concatenate(right),bounds=bounds,method='highs')
            if not result.success:
                history.append(dict(step=step,linear_status=result.message));break
            previous,zq2=self.rates(q2,phi2,Blimit)
            costs,stats=cost(previous)
            update=result.x[:old.size].reshape(shape)
            choices=[]
            for scale in [1.,.5,.25,.125]:
                self.coefficients=old+scale*update
                test,vel=self.rates(q2,phi2,Blimit)
                objective,read=cost(test)
                if np.max(vel)<-.10 and objective<costs-1e-6:
                    choices.append((objective,scale,read))
            if not choices:
                self.coefficients=old
                history.append(dict(step=step,old=stats,accepted=0.))
                break
            objective,scale,read=min(choices)
            self.coefficients=old+scale*update
            history.append(dict(step=step,accepted=scale,old=stats,new=read,cost=objective))
        return history


class FlowBridge(RegisteredPatch):
    def __init__(self,north,south,surface,angles,flow):
        self.north=north;self.south=south;self.surface=surface
        self.angles=angles;self.n=len(angles)
        self.a=north.terminal;self.b=south.terminal
        a=surface.upper.start;b=surface.lower.start.copy()
        b+=TAU*np.round(np.mean(a-b)/TAU)
        s=surface.knots
        w,wp,wpp=quintic(s[:,None])
        if flow:
            paths=[]
            for initial,start,end in [(a,0,1),(b,1,0)]:
                sol=solve_ivp(lambda q,t:surface.velocity(q,t)[0],(start,end),initial,
                    method='DOP853',t_eval=s if start==0 else s[::-1],rtol=3e-9,atol=2e-10,max_step=.045)
                if not sol.success:
                    raise ValueError(sol.message)
                t=sol.y.T if start==0 else sol.y.T[::-1]
                paths.append((t,*surface.velocity(s[:,None],t)))
            (x,x1,x2),(y,y1,y2)=paths
            self.flow_mismatch=float(np.max(abs(x[-1]-b)))
        else:
            x=a[None,:];y=b[None,:]
            x1=y1=x2=y2=0
            self.flow_mismatch=None
        theta=x+(y-x)*w
        d=x1+(y1-x1)*w+(y-x)*wp
        dd=x2+(y2-x2)*w+2*(y1-x1)*wp+(y-x)*wpp
        self.angle=BPoly.from_derivatives(s,np.stack((theta,d,dd),axis=1)[...,None])
        self.minimum_angle_speed=float(np.diff(np.c_[theta,theta[:,0]+TAU],axis=1).min()*self.n/TAU)
        if self.minimum_angle_speed<=0:
            raise ValueError('The angle lifts lose their original order')
        self.mid_knots=np.linspace(0,1,193)
        nodes,weights=roots_legendre(9);g=self.mid_knots
        self.mid_arc=np.zeros((len(g),self.n))
        # Chunk the two-coordinate compositions used for the arclength quadrature.
        for i in range(0,len(g)-1,8):
            block=g[i:min(i+9,len(g))]
            width=np.diff(block)
            t=(block[:-1,None]+block[1:,None]+width[:,None]*nodes)/2
            v=norm(self.middle(t[:,:,None])[1])
            inc=np.einsum('iju,j,i->iu',v,weights,width/2)
            self.mid_arc[i+1:i+len(block)]=self.mid_arc[i]+np.cumsum(inc,axis=0)
        self.total=north.length+self.mid_arc[-1]+south.length
        self.L=float((self.total.max()+self.total.min())/2)
        if np.min(self.L+1.875*(self.total-self.L))<.12:
            raise ValueError('Nonpositive material meridian speed')

    def middle(self,q):
        q=np.broadcast_to(q,q.shape[:-1]+(self.n,))
        theta,d,dd=[evaluate_columns(self.angle,q,j)[...,0] for j in range(3)]
        X,a,b,aa,ab,bb=self.surface.local(q,theta)
        T=a+d[...,None]*b
        A=aa+2*d[...,None]*ab+(d*d)[...,None]*bb+dd[...,None]*b
        c=np.cos(theta);s=np.sin(theta)
        def world(a):
            return pack(c*a[...,0]-s*a[...,1],s*a[...,0]+c*a[...,1],a[...,2])
        return world(X),world(T),world(A)
