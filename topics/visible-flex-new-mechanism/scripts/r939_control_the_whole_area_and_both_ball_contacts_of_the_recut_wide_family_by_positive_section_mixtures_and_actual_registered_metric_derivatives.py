"""Finite shape changes of the recut wide sphere under its physical area and two normal-ball constraints."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
import r939_fit_the_induced_initial_metric_and_two_material_maps_by_true_shape_derivatives_of_the_outer_flow_graph_and_both_rolling_ball_contacts as registered

PER=2*np.pi

class SectionMixture:
    def __init__(self,body):
        self.body=body;self.r=body.r;self.zl=body.zl;self.zr=body.zr;self.L=self.zr-self.zl
        knots=np.r_[np.zeros(6),[.04,.10,.17,.25,.34,.44,.54,.64,.74,.83,.90,.96],np.ones(6)]
        self.keep=np.arange(3,len(knots)-9);n=len(knots)-6
        self.spline=BSpline(knots,np.eye(n)[:,self.keep],5)
        self.knots=knots
        z=self.zl+self.L*np.array([knots[i+1:i+6].mean() for i in self.keep]);zero=np.zeros_like(z)
        radii=np.stack([body.center(z,zero+a)[0] for a in (0,np.pi/2,np.pi,1.5*np.pi)])
        rx=.5*(radii[0]+radii[2]);ry=.5*(radii[1]+radii[3])
        self.scales=np.array([[.83,.83],[1.13,.82],[.84,1.16],[1.18,1.16],[1.,1.],[1.,1.],[1.,1.],[.97,.73]])
        self.ax=rx[:,None]*self.scales[:,0];self.ay=ry[:,None]*self.scales[:,1]
        self.phase=np.array([0,0,0,0,0,.145,-.145,0])
        self.shape=self.ax.shape;self.size=self.ax.size;self.coeff=np.zeros(self.size)
        self.bounds=np.tile([0.,.96],(self.size,1))
    def design(self,z,phi,baseline):
        x=(z-self.zl)/self.L;inside=((x>=0)&(x<=1))[:,None,None];x=np.clip(x,0.,1.)
        B,Bz,Bzz=[self.spline(x,nu=j)[:,:,None]*inside/self.L**j for j in range(3)]
        c=np.cos(phi[:,None,None]-self.phase);s=np.sin(phi[:,None,None]-self.phase)
        h=np.hypot(self.ax*c,self.ay*s)
        p=(self.ay**2-self.ax**2)*c*s/h
        rho=(self.ax*self.ay)**2/h**3
        h0,p0,k0,u0,b0,rho0=baseline[:,:,None,None]
        d=h-h0;e=p-u0
        values=[B*d,Bz*d-B*p0,Bzz*d-2*Bz*p0-B*k0,B*e,Bz*e-B*b0,B*(rho-rho0)]
        return np.stack(values).reshape(6,len(z),self.size)
    def center(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        if len(z)>320:return np.concatenate([self.center(z[i:i+320],phi[i:i+320]) for i in range(0,len(z),320)],axis=1)
        base=self.body.center(z,phi)
        return base+np.einsum('kni,i->kn',self.design(z,phi,base),self.coeff)
    def table(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        base=self.body.center(z,phi)
        return z,phi,base,self.design(z,phi,base)
    def read(self,row):
        return row[2]+np.einsum('kni,i->kn',row[3],self.coeff)
    def curvature(self,row):
        h,p,k,_,b,rho=self.read(row);a=np.hypot(1.,p);q=k/a**3
        D=1/(a*rho);m=b/a
        return .5*(D+D*m*m-q-np.hypot(D-D*m*m+q,2*D*m))
    def global_weights(self):
        return self.coeff.reshape(self.shape).sum(axis=1)

def area_grid(shape):
    # The whole angular integral is periodic. Each physical spline interval receives its own Gauss nodes.
    nodes,weights=leggauss(5);k=np.unique(shape.knots)
    x=(k[:-1,None]+.5*np.diff(k)[:,None]*(1+nodes)).ravel()
    wz=(.5*shape.L*np.diff(k)[:,None]*weights).ravel()
    u=PER*(np.arange(80)+.241)/80
    X,U=np.meshgrid(x,u,indexing='ij');w=np.repeat(wz,len(u))*PER/len(u)
    return shape.table(shape.zl+shape.L*X,U),w

def area(shape,quadrature):
    tab,weights=quadrature;H=shape.read(tab);P=tab[2];r=shape.r
    def integrand(V):
        p=V[1];return np.hypot(1.,p)*V[5]+r*(1+p*np.arctan(p))
    p=H[1];a=np.hypot(1.,p);D=tab[3]
    d=weights@(a[:,None]*D[5]+(H[5]*p/a+r*(np.arctan(p)+p/a**2))[:,None]*D[1])
    return float(weights@(integrand(H)-integrand(P))),d

def proposal(frame,curv_table,quadrature,base_area,target,material,G0,dt=.15):
    shape=frame.var;ns=shape.size;size=frame.size
    rows=[];rhs=[]
    def with_labels(M):return np.pad(M,((0,0),(0,size-ns)))
    def add(M,b,col,scale=1.):
        sl=np.zeros((len(M),4))
        if col>=0:sl[:,col]=-1.
        rows.append(np.hstack((scale*M,sl)));rhs.append(np.broadcast_to(scale*b,(len(M),)))
    H=shape.read(curv_table);D=curv_table[3];p,k,b,rho=H[[1,2,4,5]]
    B=1/(2*shape.r);a=np.hypot(1.,p);y=np.clip(b/(1/a+B*rho),-5.82,5.82)
    bound=B*(a**3-y*y/a+2*b*y-B*rho*y*y)
    change=D[2]-B*((3*a*p+y*y*p/a**3)[:,None]*D[1]+2*y[:,None]*D[4]-B*y[:,None]**2*D[5])
    residual=(k-bound)/a**3
    uses=np.unique(np.r_[np.argsort(residual)[-320:],np.arange(len(p))[::13]])
    add(with_labels(change[uses]/a[uses,None]**3),-residual[uses],0)
    ptr=np.eye(shape.shape[0]).repeat(shape.shape[1],axis=1)
    add(with_labels(ptr),.96-shape.global_weights(),-1)
    # Whole signed area. The base_area is an independently sampled physical material annulus.
    da,g=area(shape,quadrature);ar=base_area+da-target
    for sign in (-1,1):add(with_labels(sign*g[None,:]),-sign*ar,1,1/target)
    G,dG=material[1],material[3];mu,V=registered.eigen_rays(G0,G)
    for j in (0,1):
        v=V[:,:,j];log=np.log(mu[:,j]);grad=np.einsum('ni,nijk,nj->nk',v,dG,v,optimize=True)/mu[:,j,None]
        for sign in (-1,1):
            ids=np.argsort(sign*log)[-64:]
            add(sign*grad[ids],-sign*log[ids],2)
    _,_,_,pairs,dBall,val=frame.physical()
    for ids in (np.argsort(val)[-64:],):add(with_labels(dBall[ids]),-val[ids],3,40.)
    c=frame.coef();limits=[]
    for v in c[:ns]:limits.append((-min(dt,v),min(dt,.96-v)))
    for _ in c[ns:]:limits.append((-.012,.012))
    sol=linprog(np.r_[np.zeros(size),1.,4.,.12,3.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                bounds=limits+[(0.,None)]*4,method='highs-ds',options={'time_limit':18.})
    if not sol.success:raise ValueError(sol.message)
    return sol.x[:size],sol.x[size:].tolist()

def evaluate(frame,tab,area_table,base_area,goal,material,G0):
    K=frame.var.curvature(tab);area_value=base_area+area(frame.var,area_table)[0]
    mu=registered.eigen_rays(G0,material[1])[0]
    _,_,_,pairs,_,_=frame.physical()
    penetration=np.array([c[4].max() for c in pairs])
    cost=max(0.,-1/(2*frame.src.r)-K.min())+4*abs(area_value/goal-1)+.12*np.max(abs(np.log(mu)))+3*40*max(0.,penetration.max())
    return dict(cost=float(cost),minimum_center_curvature=float(K.min()),minimum_focal=float(1+frame.src.r*K.min()),
                area=area_value,area_ratio=area_value/goal,metric=[float(mu.min()),float(mu.max())],contacts=penetration.tolist())
