"""Compact acceleration fields on the actual support chart and their signed curvature rows."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack
import r939_correct_three_actual_intermediate_wide_spindles_with_new_meridian_and_section_shapes_against_the_complete_initial_area_and_registered_metric as prev

mix=prev.mix;old=prev.old;p=prev.p;yaw=prev.yaw;B=1/.598

class Field:
    def __init__(self,source,station):
        self.source=source;self.src=source.src
        for key in ('zl','zr','L','r','left','right','body','angle','time','settings','receiver'):
            setattr(self,key,getattr(source,key))
        phase=(station-self.zl)/self.L
        nodes=np.unique(np.r_[.00055,.0027,.006,.012,.020,.044,.075,
            np.linspace(.085,.94,33),phase+np.array([-.010,-.005,-.0025,0,.0025,.005,.010]),
            .957,.975,.987,.995,.99945])
        nodes=nodes[(nodes>=.00055)&(nodes<=.99945)]
        self.t=np.r_[np.repeat(nodes[0],3),nodes,np.repeat(nodes[-1],3)]
        self.knots=np.unique(np.r_[source.knots,nodes])
        n=len(self.t)-4;self.basis=BSpline(self.t,np.eye(n)[:,3:-3],3)
        # The acceleration is piecewise affine, so its largest absolute
        # value occurs at one of these radial breakpoints.
        sp=np.abs(self.basis(nodes,2)).max(axis=0)/self.L**2
        self.scale=1/sp
        self.co=np.zeros((n-6,9));self.size=self.co.size

    def radial(self,z):
        x=(np.asarray(z)-self.zl)/self.L;inside=(x>self.t[0])&(x<self.t[-1])
        x=np.clip(x,self.t[0],self.t[-1])
        return [self.basis(x,i)*inside[:,None]*self.scale/self.L**i for i in range(3)]

    @staticmethod
    def angles(u):
        v=np.ones(len(u));h=[v];t=[0*v];r=[v]
        for freq,amp in ((1,.88),(2,.30)):
            for phase in (0.,np.pi/(2*freq)):
                c=np.cos(freq*(u-phase));s=np.sin(freq*(u-phase))
                for sign in (-1.,1.):
                    h.append(v+sign*amp*c);t.append(-sign*amp*freq*s)
                    r.append(v+sign*(1-freq**2)*amp*c)
        return [np.stack(a,axis=1) for a in (h,t,r)]

    def cols(self,z,u):
        a,d,k=self.radial(z);h,t,r=self.angles(u)
        return np.stack([(A[:,:,None]*E[:,None,:]).reshape(len(z),-1)
                         for A,E in ((a,h),(d,h),(k,h),(a,t),(d,t),(a,r))])

    def table(self,z,u):
        z,u=np.broadcast_arrays(z,u);z=z.ravel();u=u.ravel()
        return self.source.center(z,u),self.cols(z,u)

    def center(self,z,u):
        z,u=np.broadcast_arrays(z,u);z=z.ravel();u=u.ravel();H=self.source.center(z,u)
        if not np.any(self.co):return H
        a,d,k=self.radial(z);h,t,r=self.angles(u)
        for j,(A,E) in enumerate(((a,h),(d,h),(k,h),(a,t),(d,t),(a,r))):
            H[j]+=np.einsum('nj,nj->n',A@self.co,E)
        return H

class Grid:
    def __init__(self,law,order,angles,phase):
        self.q=p.Quadrature(law,order,angles,phase)
        self.base=self.q.H.copy();s=law.source
        self.a=s.radial(self.q.z);self.f=s.angles(self.q.phi)
        self.z,self.u=np.meshgrid(self.q.z,self.q.phi,indexing='ij')
    def update(self,law):
        a,d,k=self.a;h,t,r=self.f
        for i,(A,E) in enumerate(((a,h),(d,h),(k,h),(a,t),(d,t),(a,r))):
            self.q.H[i]=self.base[i]+A@law.source.co@E.T
    def sites(self,law):
        q=self.q
        H=law.transform(q.H,(q.B@law.c)[:,None],(q.D@law.c)[:,None])
        _,p0,k,_,b,r=H;a=np.hypot(1.,p0)
        y=np.clip(b/(1/a+B*r),-5.88,5.88)
        excess=k-B*(a**3+2*y*b-y*y/a-B*r*y*y)
        j=np.argsort(excess,axis=1)[:,-3:];row=np.arange(len(self.a[0]))[:,None]
        idx=np.unique(np.r_[np.ravel_multi_index((np.broadcast_to(row,j.shape),j),excess.shape).ravel(),
                           np.argsort(excess.ravel())[-96:]])
        return self.z.ravel()[idx],self.u.ravel()[idx]
    def area_row(self,law):
        q=self.q;h,pv,k,v,b,rho=q.H;l=(q.B@law.c)[:,None];T=np.hypot(l,pv)
        ratio=pv/T
        D=[T,h*ratio-v*b*l*l/T**3+law.r*(np.arctan(pv/l)+pv*l/T**2),
           -ratio*b,-ratio*v]
        a,d,_=self.a;h,t,_=self.f
        wt=yaw.PER*q.weights[:,None]/len(q.phi)
        return sum(A.T@(wt*C)@E for A,C,E in zip((a,d,a,d),D,(h,h,t,t))).ravel()

def physical_rows(law,z,u):
    s=law.source;blocks=[];rhs=[]
    for i in range(0,len(z),96):
        zz=z[i:i+96];uu=u[i:i+96]
        base,col=s.table(zz,uu);H=base+np.einsum('knj,j->kn',col,s.co.ravel())
        blend,der,_=law.tables(zz);l=blend@law.c;lp=der@law.c
        h,pv,k,v,b,rho=law.transform(H,l,lp);a=np.hypot(1.,pv)
        y=np.clip(b/(1/a+B*rho),-5.88,5.88)
        upper=B*(a**3-y*y/a+2*y*b-B*rho*y*y)
        K=(col[2]*l[:,None]-col[1]*lp[:,None])/l[:,None]**3
        DP=col[1]/l[:,None];DM=col[4]/l[:,None]
        # For |y|<5.9, p -> (1+p^2)^(3/2)-y^2/sqrt(1+p^2)
        # is convex on R. The tangent is a finite lower bound.
        J=K-B*((3*a*pv+y*y*pv/a**3)[:,None]*DP
                +2*y[:,None]*DM-B*y[:,None]**2*col[5])
        blocks.append(csr_matrix(J));rhs.extend(upper-k)
    return vstack(blocks,format='csr'),np.array(rhs)

def direction(law,work,other,anchors,wide,n,target):
    s=law.source;stations=[q.sites(law) for q in (work,other)]
    z,u=[np.concatenate([row[k] for row in stations]+[np.array(anchors)[:,k]]) for k in (0,1)]
    rows,rhs=physical_rows(law,z,u);N=s.size
    def slack(A,k):
        S=np.zeros((A.shape[0],3));S[:,k]=-1
        return hstack([csr_matrix(A),csr_matrix(S)],format='csr')
    blocks=[slack(rows,0)];bound=[rhs]
    area=work.q.area(law.c,'parts');ag=work.area_row(law)/target
    for sg in (-1.,1.):
        blocks.append(slack((sg*ag)[None,:],1));bound.append([sg*(1-area/target)])
    C,D,base=old.contacts(law,wide,n,True)
    blocks.append(slack(C[:,:N],2));bound.append(-D)
    bounds=[(-min(v,2.),min(5.-v,2.1)) for v in s.co.ravel()]
    cost=np.r_[.00002*np.ones(N),1.,5.,7.]
    result=linprog(cost,A_ub=vstack(blocks),b_ub=np.concatenate(bound),
                   bounds=bounds+[(0,None)]*3,method='highs-ipm')
    if not result.success:raise ArithmeticError(result.message)
    return result.x[:N].reshape(s.co.shape),dict(rows=len(rhs),lp_slacks=result.x[N:].tolist(),contact=base)
