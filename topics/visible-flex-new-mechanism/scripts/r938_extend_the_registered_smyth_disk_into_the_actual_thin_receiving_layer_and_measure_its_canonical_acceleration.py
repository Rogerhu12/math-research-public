"""Use the archived disk itself and independently recover the canonical cubic acceleration on each true span."""
from fractions import Fraction as F
from math import comb
import numpy as np
from flint import arb,acb
from scipy.interpolate import BPoly
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound
from r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors import ref


def coeffs(X,x,der):
    return (X.re(x,nu=der)+1j*X.im(x,nu=der))/float(X.L)**der


class Disk:
    def __init__(self,D,Y,a,H):
        Dco=D['coefficients'];self.arc=D['arc'];self.terminal=float(a);self.L=float(Y.L)
        self.modes=Y.modes;self.height=float(H);self.raw_height=float(D['height'])
        # Build exactly the same nodal quintic as the archived producer in
        # increasing pole distance, then change pose and meridian orientation.
        n=np.zeros((len(self.arc),3,len(self.modes),3),dtype=complex)
        if Dco.shape[2]>len(self.modes):raise ValueError('Unexpected larger archived angular register')
        n[:,:,:Dco.shape[2]]=Dco
        n[:,0,0,2]+=H-self.raw_height
        self.x0=float(self.arc[-1]);self.raw=bound.Position(self.arc/self.x0,F(self.x0),n)
        self.target=Y.nodes[-1];tests=[]
        for idx in (0,1):
            val=self.evaluate_raw([1.],idx)[0]
            diff=self.target-val
            budget=np.sum(abs(diff.real)+abs(diff.imag),axis=1)
            tests.append((float(np.max(budget)),idx,diff,budget))
        _,self.pose,self.delta,budget=min(tests,key=lambda q:q[0])
        self.paid_pose_read=[dict(quarter=q[1],max_primary_coefficient_l1=q[0]) for q in tests]
        self.primary_gap=budget.max(axis=1).tolist()
        if max(self.primary_gap)>.01:raise ValueError('The composed physical disk does not recover the archived receiving primary traces')
    def evaluate_raw(self,x,idx):
        a=self.terminal+self.L*(1-np.array(x));r=a/self.x0
        if a.min()<0 or a.max()>self.arc[-1]:raise ValueError('Extrapolation beyond archived disk')
        # Exact combined quarter rotation around z and shift of its material angle.
        angle=(np.array([1,-1j,-1,1j])[self.modes%4] if idx else np.ones(len(self.modes)))[:,None]
        vals=[]
        for d in range(3):
            co=coeffs(self.raw,r,d)*(-1)**d*angle
            if idx:co=co[:,:,[1,0,2]]*np.array([-1,1,1])
            vals.append(co)
        return np.stack(vals,axis=1)
    def at(self,x):
        value=self.evaluate_raw(x,self.pose);t=self.L*(np.asarray(x)-1)
        value[:,0]+=self.delta[0]+t[:,None,None]*self.delta[1]+.5*t[:,None,None]**2*self.delta[2]
        value[:,1]+=self.delta[1]+t[:,None,None]*self.delta[2];value[:,2]+=self.delta[2]
        return value


def replace_field(Y,disk,i0,i1,atten):
    x=Y.x;a=x[i0];b=x[i1]
    if not (0<a<b<1):raise ValueError('Invalid disk collar')
    # Common breaks retain every previous radial coefficient node. Add disk
    # nodes on the honest receiving collar so its piecewise quintic is resolved.
    dnodes=1-(disk.arc-disk.terminal)/float(Y.L)
    add=dnodes[(dnodes>b+1e-8)&(dnodes<1-1e-8)]
    keep=add[np.min(abs(add[:,None]-x[None,:]),axis=1)>1e-8] if len(add) else add
    newx=np.unique(np.r_[x,keep]);N=np.stack([coeffs(Y,newx,j) for j in range(3)],axis=1)
    N[np.searchsorted(newx,x)]=Y.nodes
    right=np.flatnonzero(newx>=b);N[right]=disk.at(newx[right]);N[-1]=Y.nodes[-1]
    end=disk.at([b])[0]
    for mode in Y.modes:
        # Shorter left joins only for high angular frequencies. Snap each
        # beginning to a real old knot rather than inventing tiny cells.
        ideal=b-(b-a)/np.sqrt(1+(mode/atten)**2)
        j0=min(i1-1,max(i0,int(np.searchsorted(x,ideal,side='right')-1)))
        start=x[j0];sel=(newx>start)&(newx<b)
        if not np.any(sel):continue
        data=[Y.nodes[j0,:,mode],end[:,mode]]
        z=np.stack([[(float(Y.L)**j)*y[j] for j in range(3)] for y in data])
        for part,into in ((z.real,N.real),(z.imag,N.imag)):
            B=BPoly.from_derivatives([start,b],[list(v) for v in part])
            for j in range(3):into[sel,j,mode]=B(newx[sel],nu=j)/float(Y.L)**j
    N[0]=Y.nodes[0]
    return bound.Position(newx,Y.L,N)


def exact_acceleration(Y,x,u):
    # Prove each angular evaluation of the curvature-defining second jet
    # from the original dyadic primary nodal triples, without subtracting
    # two rounded Cartesian quintic control rows.
    r=ref.ar;xx=F(float(x));i=min(len(Y.x)-2,max(0,np.searchsorted(Y.x,float(x),side='right')-1))
    lo,hi=map(lambda v:F(float(v)),Y.x[i:i+2]);h=(hi-lo)*Y.L;z=r((xx-lo)/(hi-lo));hh=r(h)
    def ac(v):return acb(r(F(float(v.real))),r(F(float(v.imag))))
    def bezier(C,t):
        return sum(comb(len(C)-1,i)*t**i*(1-t)**(len(C)-1-i)*v for i,v in enumerate(C))
    wave=(acb(0,r(F(float(u))))).exp();w=acb(1);jet=[[arb(0) for c in range(3)] for k in range(6)]
    for m in range(len(Y.modes)):
        for c in range(3):
            P,V,A=(ac(t) for t in Y.nodes[i,:,m,c]);Q,W,B=(ac(t) for t in Y.nodes[i+1,:,m,c])
            S=4*(W-V)/hh-A-B;M=20*((Q-P)/hh-V)/hh-4*A-B
            acc=[A,M-2*S,3*S-M,B];vel=[V]
            for a in acc:vel.append(vel[-1]+hh*a/4)
            pos=[P]
            for a in vel:pos.append(pos[-1]+hh*a/5)
            vals=[bezier(t,z) for t in (pos,vel,acc)]
            for j,(k,l) in enumerate(bound.ORD):jet[j][c]+=(w*vals[k]*acb(0,m)**l).real
        w*=wave
    f=Y.field([float(x)], [float(u)])[:,0,0]
    vals=np.array([[float(v.mid()) for v in row] for row in jet]);err=np.max(abs(vals-f),axis=1)
    T,U=jet[1:3]
    def dot(v,w):return sum(a*b for a,b in zip(v,w,strict=True))
    def cross(v,w):return [v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3] for i in range(3)]
    N=cross(U,T);area=dot(N,N).sqrt();N=[q/area for q in N]
    a,c,b=dot(T,T),dot(T,U),dot(U,U);l,m,n=[dot(N,row) for row in jet[3:]]
    den=a*b-c*c;H=(l*b-2*m*c+n*a)/(2*den);K=(l*n-m*m)/den
    disc=H*H-K
    if not (den>0 and disc>0):raise ArithmeticError('Unresolved exact curvature directions')
    kk=[H-disc.sqrt(),H+disc.sqrt()]
    return dict(x=float(x),u=float(u),span=int(i),span_bounds=[float(lo),float(hi)],true_principal=[[float(bound.down(float(q.lower()))),float(bound.up(float(q.upper())))] for q in kk],
        maximum_Fourier_evaluation_gaps=err.tolist(),exact_second_derivative=[str(v) for v in jet[3]])
