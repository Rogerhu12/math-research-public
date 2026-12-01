"""Whole spatial position columns with a bounded terminal displacement and analytic short-chord transport."""
from fractions import Fraction
import numpy as np

PAIRS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
LIMITS=(Fraction(3,2),)*3+tuple(Fraction(9,8) if i==j else Fraction(9,4) for i,j in PAIRS)
GL_X,GL_W=np.polynomial.legendre.leggauss(6)


def clip(x):
    a=np.abs(x);z=np.clip(a-1.,0.,1.);sg=np.sign(x)
    val=np.where(a<=1.,x,sg*(1.+z-2.5*z**4+3.*z**5-z**6))
    slope=np.where(a<=1.,1.,np.where(a>=2.,0.,1.-z**3*(10.-15.*z+6.*z*z)))
    second=-sg*30.*z*z*(1.-z)**2
    return val,slope,second


def features(X,center,scale):
    V=(X[:,0]-center)/scale
    s,d,h=clip(V)
    T=X[:,1:3]/scale;H=X[:,3:]/scale
    jac=T*d[:,None,:];hess=H*d[:,None,:]+h[:,None,:]*T[:,[0,0,1]]*T[:,[0,1,1]]
    Z=np.concatenate((s[:,None,:],jac,hess),axis=1)
    out=[Z]
    for i,j in PAIRS:
        a,b=Z[:,:,i],Z[:,:,j]
        v=a*b[:,0,None]+a[:,0,None]*b
        v[:,0]=a[:,0]*b[:,0]
        v[:,3:]+=a[:,[1,1,2]]*b[:,[1,2,2]]+a[:,[1,2,2]]*b[:,[1,1,2]]
        if i==j:v*=.5
        out.append(v[:,:,None])
    return np.concatenate(out,axis=2)


def directional(x,v):
    f,dp,hp=clip(x)
    j=dp*v
    h=hp*v*v
    first=[j];second=[h]
    for i,k in PAIRS:
        c=.5 if i==k else 1.
        first.append((c*(j[:,i]*f[:,k]+f[:,i]*j[:,k]))[:,None])
        second.append((c*(h[:,i]*f[:,k]+2*j[:,i]*j[:,k]+f[:,i]*h[:,k]))[:,None])
    return np.concatenate(first,axis=1),np.concatenate(second,axis=1)


def moment_features(p,q,length,mom,center,scale):
    U,F,B=np.moveaxis(mom,1,0)
    a=(p-center)/scale;b=(q-center)/scale;v=U/scale
    j,hess=directional(a,v)
    front=directional(a,F/scale)[0]
    back=directional(b,B/scale)[0]
    f0=hess*.5;f1=hess*.5
    dx=length[:,None]*v
    last=a+dx
    lo=np.minimum(a,last);hi=np.maximum(a,last)
    curved=np.any(((hi>1.)&(lo<2.))|((hi>-2.)&(lo<-1.)),axis=1)
    if np.any(curved):
        ids=np.flatnonzero(curved)
        x=a[ids];delta=dx[ids];u=v[ids]
        knots=[np.zeros(len(x)),np.ones(len(x))]
        for k in range(3):
            for cut in (-2.,-1.,1.,2.):
                # Only strict interior crossings divide the segment, avoiding
                # division by an arbitrarily small motion on other coordinates.
                mask=(np.minimum(x[:,k],x[:,k]+delta[:,k])<cut)&(cut<np.maximum(x[:,k],x[:,k]+delta[:,k]))
                t=np.zeros(len(x));t[mask]=(cut-x[mask,k])/delta[mask,k];knots.append(np.clip(t,0.,1.))
        knots=np.sort(np.stack(knots,axis=1),axis=1)
        ff=np.zeros((len(x),9));bb=ff.copy()
        for left,right in zip(knots.T[:-1],knots.T[1:],strict=True):
            use=np.flatnonzero(right>left)
            if not len(use):continue
            mid=(left[use]+right[use])/2.;rad=(right[use]-left[use])/2.
            for node,weight in zip(GL_X,GL_W,strict=True):
                t=mid+rad*node
                hn=directional(x[use]+t[:,None]*delta[use],u[use])[1]
                ff[use]+=((1.-t)*rad*weight)[:,None]*hn
                bb[use]+=(t*rad*weight)[:,None]*hn
        f0[ids]=ff;f1[ids]=bb
    return np.stack((j+length[:,None]*f0,front+f0,back+f1),axis=1)


def time_weights(t,windows,start):
    c,r=np.asarray(windows).T
    if np.any(c-r<=0.) or np.any(c+r>=1.) or not 0.<start<1.:raise ValueError('invalid time support')
    v=(t-c)/r
    z=np.clip((t-start)/(1.-start),0.,1.)
    return np.r_[np.maximum(1.-v*v,0.)**3,z**3*(10.-15.*z+6.*z*z)]


def position_receipt(terminal,end):
    b=np.asarray(terminal)
    if b.ndim!=2 or b.shape[1]!=3 or len(b)%9:raise ValueError('invalid bounded end coefficients')
    costs=[C*sum(abs(Fraction.from_float(float(x))) for x in row)
           for row,C in zip(b,LIMITS*(len(b)//9),strict=True)]
    error=sum(costs,Fraction(0))
    material=Fraction(end['material_lower_1e8'],10**8)-error
    image=Fraction(end['image_lower_1e8'],10**8)-error
    return dict(terminal_displacement_upper=str(error),material_lower=str(material),image_lower=str(image),
                initial_diameter_upper='3/5',allowed=error<=Fraction(27,1000),
                material_proved=material>=Fraction(9,50),image_proved=image>0)


class SpatialMoments:
    def __init__(self,old,columns):
        self.old=old
        self.coeff=columns

    def moments(self,phase,seed,angles,coef):
        value=self.old+self.coeff@coef
        return value[:,0],value[:,1],value[:,2]


class World:
    def __init__(self,mesh,reference,frames):
        self.mesh=mesh
        self.references=reference
        self.frames=frames
        self.cache={}
        self.length=np.asarray([r[-1] for r in mesh.short.edges])

    def tables(self,t):
        if t in self.cache:return self.cache[t]
        Y,M=self.references[t];m=self.mesh
        p,q=Y[m.short.starts,0],Y[m.short.ends,0]
        basis=np.concatenate([features(Y,np.asarray(f['center']),f['scale']) for f in self.frames],axis=2)
        tabs=[SpatialMoments(x,np.concatenate([moment_features(p,q,self.length,x,np.asarray(f['center']),f['scale'])
                                               for f in self.frames],axis=2)) for x in M]
        self.cache[t]=Y,basis,tabs
        return self.cache[t]

    def at(self,t,q,radius,count):
        from r938_interior_cartesian_tangent_corrections_for_the_global_translating_sphere_strain import constraints
        m=self.mesh;Y,B,tables=self.tables(t)
        m.phase=t;m.primitives={t:Y};m.b=B;m.nvar=B.shape[2];m.short.tables=tables;m.cache=None;m.reg_key=None
        row,packet=m.sample(np.stack((q,np.zeros_like(q))),1.,radius)
        row=dict(row)
        row['integrated_translating_sphere_contacts']=dict(row['integrated_translating_sphere_contacts'],
            integration='four/eight-node parent material moments transferred along the new spatial chord with both second-order weights')
        return row,constraints(m,packet,radius,count) if count else []


def clamp_terminal_step(current,step,receipt,with_budget):
    if with_budget(current[-1]+step[-1],receipt)['allowed']:return step
    lo,hi=0.,1.
    for _ in range(40):
        v=(lo+hi)/2
        if with_budget(current[-1]+v*step[-1],receipt)['allowed']:lo=v
        else:hi=v
    out=step.copy();out[-1]*=lo
    return out
