"""A nonplanar closed material geodesic carries the whole original variable-width flat side.

The input station s is frozen arclength of the original closed stadium. The
primitive defining the exact object is an integral; the Gaussian evaluation
below supplies numerical traces. The independent rational inequalities cover
the entire parameter domain and do not use the numerical traces.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import cumulative_trapezoid
import belt

def certificate():
    a=Q(2,1000); b=2*a; c=4*a; e=8*a
    co=1-a*a/2
    om=1+b*b/2
    q=(c+a+2*a*b*b)/co**3
    qt=(e+(1+2*a*a)*b+2*b**3+3*a*b*c)/co**3+3*q*b*(c+a)/co**2
    P=2*Q(22,7)*(1+22*Q(comb(64,32),2**64))
    W=Q(251,100)
    nose=b/co+b*b/(2*co*co)
    coerr=a+nose
    dy=1-(a*a/2+b*b/(2*co*co)+q*a)
    r=Q(94,100)
    heightdiff=a*P/2
    vext=(W*(1+q*a)+2*heightdiff+2*r*b/co)/dy
    jac=1-vext*qt-r*om*(1+q*q)
    twist=1-(c*a/co+b*b/co**2)
    side=heightdiff+W*(coerr+q*a)+(W*q)**2/2
    normal=nose+W*q
    hmin=Q(11,10)-Q(15,100)*Q(95,100)
    sep=hmin-Q(3,10)
    herror=Q(1674,10**6);nerror=Q(164,10**4)
    ordinary=side+herror+r*max(normal,nerror)
    opposing=side+herror+r*(normal+nerror)
    lower=2*hmin
    assert co>0 and dy>Q(99995,100000) and vext<Q(262,100) and jac>Q(7,1000)
    assert twist>0 and ordinary+r>0 and (ordinary+r)**2<r*r+sep*sep
    assert (2*r+opposing+Q(25,1000))**2<4*r*r+sep*sep
    assert (2*r+2*side+2*r*normal)**2<4*r*r+lower*lower
    assert 2*Q(1,1000)*7/22>0
    return {k:[str(v),float(v)] for k,v in locals().items() if isinstance(v,Q)}

class Side:
    def __init__(self, phase):
        self.phase=phase
        self.a=.002*phase/.95
        self.height=1.10-.15*phase
        self.cf=22*belt.COEFF[1:]*(1-phase+phase*(-1.)**belt.J)
        self.halfx=1+22*np.prod(np.arange(2,65,2)/np.arange(3,66,2))
        self.halfz=1+22/65
        self.grid=np.linspace(0,2*np.pi,4097)
        self.gx,self.gw=leggauss(8)
        cell=np.diff(self.grid)
        nodes=self.grid[:-1,None]+cell[:,None]*(1+self.gx)/2
        delta=cell[:,None]/2*np.einsum('ijk,j->ik',self.velocity(nodes),self.gw)
        self.primitive=np.vstack([np.zeros(3),np.cumsum(delta,axis=0)])
        self.seed=self.clock(self.grid)
    def clock(self,t):
        out=belt.MEAN_RADIUS*t
        for n,z in zip(belt.ORDER,self.cf):
            out=out+z*np.sin(n*t)/n
        return out
    def angles(self,t,derivatives=False):
        co=np.cos(t);si=np.sin(t);a=self.a
        p=a*np.sin(2*t);d=2*a*np.cos(2*t);dd=-4*p;ddd=-4*d
        C=np.cos(p);S=np.sin(p);w=np.hypot(C,d)
        g=C*dd+S*C*C+2*S*d*d
        gp=C*ddd+(C**3-2*S*S*C)*d+2*C*d**3+3*S*d*dd
        q=g/w**3
        qt=gp/w**3-3*g*d*(dd-C*S)/w**5
        rho=1+22*((1-self.phase)*co**64+self.phase*si**64)
        if not derivatives:return q,qt,rho
        H=np.stack([co,np.zeros_like(co),si],axis=-1)
        E=np.stack([-si,np.zeros_like(co),co],axis=-1)
        J=np.zeros_like(H);J[...,1]=1
        T=C[...,None]*H+S[...,None]*J;M=-S[...,None]*H+C[...,None]*J
        N=(C[...,None]*E+d[...,None]*M)/w[...,None]
        B=(C[...,None]*M-d[...,None]*E)/w[...,None]
        return T,N,B,q,qt/rho,w/rho
    def velocity(self,t):
        co=np.cos(t);si=np.sin(t);p=self.a*np.sin(2*t)
        rho=1+22*((1-self.phase)*co**64+self.phase*si**64)
        return rho[...,None]*np.stack([np.cos(p)*co,np.sin(p),np.cos(p)*si],axis=-1)
    def curve(self,t):
        ind=np.clip(np.searchsorted(self.grid,t,side='right')-1,0,len(self.grid)-2)
        left=self.grid[ind];dt=t-left;z=left[...,None]+dt[...,None]*(1+self.gx)/2
        delta=dt[...,None]*np.einsum('...jk,j->...k',self.velocity(z),self.gw)/2
        return self.primitive[ind]+delta+[0,self.height,-(1-self.phase)*self.halfz-self.phase*self.halfx]
    def field(self, s, v):
        s,v=np.broadcast_arrays(s,v);s=s%belt.PERIOD
        t=np.interp(s,self.seed,self.grid)
        for _ in range(5):
            q,qt,rho=self.angles(t);t-=(self.clock(t)+v*q-s)/(rho+v*qt)
        T,N,B,q,qs,k=self.angles(t,True);J=1+v*qs
        X=self.curve(t)+v[...,None]*(B+q[...,None]*T)
        II=(k/J)[...,None]*N
        six=np.stack([X,T,B,II,-q[...,None]*II,(q*q)[...,None]*II],axis=-2)
        return six,-N,np.abs((1+q*q)*k/J),J,np.max(np.abs(self.clock(t)+v*q-s))
    def width(self,s):
        if self.phase:raise ValueError('the initial material width is frozen')
        Y,n,_,_,_=self.field(s,0.)
        x=(Y[...,0,:]-.996*n)[...,0]
        rho=1/np.linalg.norm(Y[...,3,:],axis=-1)
        ang=np.arctan2(Y[...,1,2],Y[...,1,0])
        rhos=-22*64*np.cos(ang)**63*np.sin(ang)/rho
        Xs=(1-.996/rho)*np.cos(ang)
        Xss=.996*rhos*np.cos(ang)/rho**2-(1-.996/rho)*np.sin(ang)/rho
        y=np.sqrt(3.61**2*(1-1.e-5)-x*x)
        w1=-x*Xs/y;w2=-(Xs*Xs+x*Xss+w1*w1)/y
        return y-1.10,w1,w2

def run():
    from scipy.spatial import cKDTree
    rows=[]
    initial=Side(0)
    path=Path('payload');path.mkdir(exist_ok=True)
    (path/'global-rational-bounds.json').write_text(json.dumps(certificate(),indent=2))
    for i,phase in enumerate([0.,.25,.5,.75,.95]):
        f=Side(phase);prior=np.load(f'hard/negative-whole-circle-{i}.npz')
        ids=np.arange(0,len(prior['s']),2);s=prior['s'][ids];W,U,UU=initial.width(s)
        v=np.linspace(0,1,33)[:,None]*W
        j,n,k,jac,clk=f.field(s,v)
        out=j[-1];c1=out[:,1]+U[:,None]*out[:,2]
        c2=out[:,3]+2*U[:,None]*out[:,4]+U[:,None]**2*out[:,5]+UU[:,None]*out[:,2]
        corner=np.stack([out[:,0],c1,c2,out[:,2],out[:,4]+U[:,None]*out[:,5],out[:,5]],axis=1)
        fixed=prior['jets'][:,:,0,:];nh=-prior['N']
        circle0=initial.field(s,0)[0][:,0]
        if i==0:basechord=np.linalg.norm(fixed[-1,ids]-circle0,axis=1)
        gap=np.linalg.norm(fixed[-1,ids]-j[0,:,0],axis=1)-basechord
        xy=j[...,0,:].reshape(-1,3);nn=n.reshape(-1,3)
        hh=fixed.reshape(-1,3);hn=nh.reshape(-1,3)
        r=.94;balls=[]
        for sign in [-1,1]:
            balls.append(cKDTree(xy).query(hh+sign*r*hn)[0].min()-r)
            balls.append(cKDTree(hh).query(xy+sign*r*nn)[0].min()-r)
            balls.append(cKDTree(xy-sign*r*nn).query(hh+sign*r*hn)[0].min()-2*r)
        J=j[...,1:3,:]
        gram=np.matmul(J,np.swapaxes(J,-1,-2))-np.eye(2)
        marks=f.curve(np.arange(4)*np.pi/2)
        w=np.linalg.norm(j[0,len(s)//4,0]-j[0,3*len(s)//4,0])
        diag=dict(phase=phase,max_gram=float(np.max(abs(gram))),kmax=float(k.max()),
          min_jac=float(jac.min()),matched_return_chord_minus_initial_chord_max=float(gap.max()),
          x_axis_chord=float(w),four_height_difference=float(marks[1,1]-marks[0,1]),
          closed_primitive=float(np.linalg.norm(f.primitive[-1])),material_inverse_residual=float(clk),
          six_cross_min=[float(x) for x in balls])
        assert diag['closed_primitive']<1e-10 and diag['max_gram']<1e-12 and min(balls)>0
        np.savez_compressed(path/f'complete-nonplanar-side-{i}.npz',phase=phase,s=s,v=v,jets=j,
          outward=n,k=k,jac=jac,upper_edge_s_s2_v_sv_vv=corner,lower_edge=j[0],W=W,Ws=U,Wss=UU,
          matched_return=gap,nonplanar_marks=marks)
        rows.append(diag);print(json.dumps(diag),flush=True)
    (path/'five-stadium-sides.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':run()
