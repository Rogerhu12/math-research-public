"""Finite support steps on the actual interpolated center and the two hard material maps."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r939_fit_the_outer_curvature_area_and_two_material_spectra_of_the_translated_enlarged_wide_spindle_with_positive_new_angular_curvature_fields as old

mix=old.mix;yaw=old.yaw;p=old.p
B=1/.598


class Added:
    def __init__(self,source):
        self.source=source;self.src=source.src
        for k in ('zl','zr','L','r','body','left','right','angle','time','settings','receiver'):
            setattr(self,k,getattr(source,k))
        self.t=np.r_[np.repeat(.004,6),[.027,.065,.12,.19,.27,.36,.45,.54,.63,.71,.78,.85,.914,.96,.983],np.repeat(.996,6)]
        self.knots=np.unique(np.r_[self.t,source.knots])
        n=len(self.t)-6
        self.spline=BSpline(self.t,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.co=np.zeros((n-6,7));self.size=self.co.size
    def table(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel();H=self.source.center(z,phi)
        x=np.clip((z-self.zl)/self.L,self.t[0],self.t[-1])
        bs=[self.spline(x,nu=i)/self.L**i for i in range(3)]
        active=(z>self.zl+self.L*self.t[0])&(z<self.zl+self.L*self.t[-1])
        b,d,k=[v*active[:,None] for v in bs];one=np.ones_like(phi)
        hs=[one];ds=[0*one];rs=[one]
        # Three centrally symmetric ellipses and two translated ellipses free
        # both mirror widths and allow a genuine non-common center across height.
        for alpha,aspect,offset in ((0.,.37,0.),(np.pi/2,.37,0.),(.71,.38,0.),(-.60,.48,.20),(1.07,.51,-.19)):
            c=np.cos(phi-alpha);s=np.sin(phi-alpha);w=np.hypot(c,aspect*s)
            hs.append(w+offset*c);ds.append((aspect**2-1)*s*c/w-offset*s);rs.append(aspect**2/w**3)
        h=np.stack([*hs,-H[0]],axis=1);hp=np.stack([*ds,-H[3]],axis=1);r=np.stack([*rs,-H[5]],axis=1)
        def prod(a,v):return a[:,:,None]*v[:,None,:]
        cols=[prod(b,h),prod(d,h),prod(k,h),prod(b,hp),prod(d,hp),prod(b,r)]
        cols[1][:,:,-1]-=b*H[1,:,None]
        cols[2][:,:,-1]-=2*d*H[1,:,None]+b*H[2,:,None]
        cols[4][:,:,-1]-=b*H[4,:,None]
        return H,np.stack(cols).reshape(6,len(z),self.size)
    def center(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        if len(z)>650:
            return np.concatenate([self.center(z[i:i+650],phi[i:i+650]) for i in range(0,len(z),650)],axis=1)
        H,D=self.table(z,phi);return H+np.einsum('kni,i->kn',D,self.co.ravel())


def signed_rows(law,pool):
    s=law.source;H=pool.q.H.reshape(6,-1);nz,na=pool.q.H.shape[1:]
    l=pool.q.B@law.c;v=pool.q.D@law.c
    H=law.transform(H,np.repeat(l,na),np.repeat(v,na))
    h,pv,k,t,b,r=H;a=np.hypot(1.,pv)
    y=np.clip(b/(1/a+B*r),-5.88,5.88)
    score=k-B*(a**3-y*y/a+2*y*b-B*r*y*y)
    val=score.reshape(nz,na);row=np.arange(nz)[:,None]
    ang=np.argsort(val,axis=1)[:,-8:]
    ids=np.unique(np.r_[np.ravel_multi_index((np.broadcast_to(row,ang.shape),ang),val.shape).ravel(),
                        np.argsort(score)[-320:],np.arange(0,len(k),89)])
    z=pool.z[ids];phi=pool.u[ids]
    a,pv,b,r,y=(v[ids] for v in (a,pv,b,r,y))
    dH=[]
    for i in range(0,len(ids),400):
        F,D,_=mix.center_columns(law,z[i:i+400],phi[i:i+400]);dH.append(D[:,:,:s.size])
    D=np.concatenate(dH,axis=1)
    derivative=D[2]-B*((3*pv*a+y*y*pv/a**3)[:,None]*D[1]+2*y[:,None]*D[4]-B*y[:,None]**2*D[5])
    return derivative,-score[ids],float(score.max())


def solve(law,lab,work,held,x,u,ref,goal,wide,n):
    s=law.source;ns=s.size;nl=lab.size;nv=ns+nl
    rows=[];rhs=[]
    def add(A,b,slot):
        extra=np.zeros((len(A),4))
        if slot is not None:extra[:,slot]=-1.
        rows.append(np.c_[A,extra]);rhs.append(np.broadcast_to(b,len(A)))
    peak=[]
    for pool in (work,held):
        A,b,m=signed_rows(law,pool);peak.append(m);add(np.pad(A,((0,0),(0,nl))),b,0)
    area,da=work.area(law);ar=np.r_[da[:ns],np.zeros(nl)]/goal
    for sig in (-1,1):add(sig*ar[None,:],-sig*(area/goal-1),1)
    Y,G,info,dG=mix.material(law,wide,lab,x,u,True);mu,V=yaw.metric_row(ref,G)
    ds=np.r_[np.arange(ns),np.arange(dG.shape[-1]-nl,dG.shape[-1])]
    for j in (0,1):
        v=V[:,:,j];dg=np.einsum('ni,nijk,nj->nk',v,dG,v)[:,ds]/mu[:,j,None]
        for sig in (-1,1):add(sig*dg,-sig*np.log(mu[:,j]),2)
    ball,depth,orig=old.contacts(law,wide,n,True)
    add(np.pad(ball[:,:ns],((0,0),(0,nl))),-depth,3)
    bounds=[]
    for row in s.co:
        for j,v in enumerate(row):
            lim=.18 if j==6 else .068
            bounds.append((-min(v,.05),min(lim-v,.026 if j<6 else .055)))
    bounds+=[(-.007,.007)]*nl
    target=np.r_[np.repeat(.00013,ns),np.zeros(nl),1.,9.,.16,14.]
    lp=linprog(target,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds+[(0.,None)]*4,method='highs-ipm')
    if not lp.success:raise ArithmeticError(lp.message)
    return lp.x[:ns],lp.x[ns:nv],dict(physical_schur_before=peak,slacks=lp.x[nv:].tolist(),old_contacts=orig)
