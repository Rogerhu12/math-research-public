"""Finite physical compression normal to a retained tangent plane with exact directional polynomial transport."""
from fractions import Fraction
import numpy as np
from r938_bounded_spatial_coordinates_and_two_normalized_short_chord_moments import clip
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import compose,prod
GL,WEIGHT=np.polynomial.legendre.leggauss(8)


def lateral(v):
    a=np.abs(v);z=np.clip(a-1.,0.,1.)
    f=1.-z**3*(10.-15.*z+6.*z*z)
    return f,-np.sign(v)*30.*z*z*(1.-z)**2,-60.*z*(1.-z)*(1.-2*z)


def axes(direction):
    # Powers of two make the stored direction and both lateral covectors
    # exactly orthogonal in real arithmetic. The deflation leaves |n|<1.
    d=np.asarray(direction)/np.linalg.norm(direction);den=1<<14
    n=np.rint(den*d).astype(np.int64);a=np.eye(3,dtype=np.int64)[np.argmin(abs(n))]
    e=np.cross(n,a);f=np.cross(n,e)
    if not np.any(n) or not np.any(e) or any((n@e,n@f,e@f)):raise ArithmeticError('invalid orthogonal frame')
    v=(63./64.)*n/den;axis=np.stack((e/den,f/(den*den),v))
    if not np.linalg.norm(v)<1.:raise ArithmeticError('normal-speed bound exceeded')
    return axis


def temporal(t,spec):
    c=spec['phase'];r=spec['time_radius']
    if c==1.:
        z=np.clip((t-1.+r)/r,0.,1.);return float(z**3*(10.-15.*z+6.*z*z))
    x=(t-c)/r
    return float(max(0.,1.-x*x)**3)


def factors(x):
    return lateral(x[:,0]),lateral(x[:,1]),clip(x[:,2])


def dvalue(at,vec,n2=False):
    fs=factors(at)
    if not n2:
        return sum(fs[i][1]*vec[:,i]*fs[(i+1)%3][0]*fs[(i+2)%3][0] for i in range(3))
    res=sum(fs[i][2]*vec[:,i]**2*fs[(i+1)%3][0]*fs[(i+2)%3][0] for i in range(3))
    return res+2*sum(fs[i][1]*fs[j][1]*fs[3-i-j][0]*vec[:,i]*vec[:,j] for i,j in ((0,1),(0,2),(1,2)))


def delta_jet(Y,spec):
    axis=np.asarray(spec['axes']);S=np.array([*spec['lateral'],spec['normal_scale']])
    z=(Y@axis.T)/S
    z[:,0]-=(np.asarray(spec['center'])@axis.T)/S
    attrs=factors(z[:,0])
    A=[compose(z[:,:,i],*attrs[i]) for i in range(3)]
    return (-spec['normal_scale']*prod(prod(A[0],A[1]),A[2]))[:,:,None]*axis[2]


def moment_delta(P1,P2,length,M,spec):
    axis=np.asarray(spec['axes']);S=np.array([*spec['lateral'],spec['normal_scale']])
    U,F,B=np.moveaxis(M,1,0)
    a=((P1-spec['center'])@axis.T)/S
    b=((P2-spec['center'])@axis.T)/S
    v=(U@axis.T)/S;dx=length[:,None]*v
    d0=dvalue(a,v);front=dvalue(a,(F@axis.T)/S);back=dvalue(b,(B@axis.T)/S)
    f=np.zeros(len(M));g=f.copy()
    lo=np.minimum(a,a+dx);hi=np.maximum(a,a+dx)
    lateral_live=np.all((lo[:,:2]<2.)&(hi[:,:2]>-2.),axis=1)
    transition=np.any(((hi>1.)&(lo<2.))|((hi>-2.)&(lo<-1.)),axis=1)
    ids=np.flatnonzero(lateral_live&transition)
    if len(ids):
        a0=a[ids];dz=dx[ids];v0=v[ids];knots=[np.zeros(len(ids)),np.ones(len(ids))]
        for k in range(3):
            for cut in (-2.,-1.,1.,2.):
                cross=(lo[ids,k]<cut)&(cut<hi[ids,k])
                s=np.zeros(len(ids));s[cross]=(cut-a0[cross,k])/dz[cross,k];knots.append(np.clip(s,0.,1.))
        knots=np.sort(np.stack(knots,axis=1),axis=1)
        for l,r in zip(knots.T[:-1],knots.T[1:],strict=True):
            active=np.flatnonzero(r>l)
            if not len(active):continue
            mid=(r[active]+l[active])/2;half=(r[active]-l[active])/2
            for s,w in zip(GL,WEIGHT,strict=True):
                t=mid+s*half
                h=dvalue(a0[active]+t[:,None]*dz[active],v0[active],True)
                f[ids[active]]+=half*w*(1.-t)*h;g[ids[active]]+=half*w*t*h
    return (-spec['normal_scale']*np.stack((d0+length*f,front+f,back+g),axis=1))[:,:,None]*axis[2]


def changed_table(mesh,Y,M,spec):
    P=Y[mesh.short.starts,0];Q=Y[mesh.short.ends,0]
    h=np.asarray([v[-1] for v in mesh.short.edges])
    return delta_jet(Y,spec),[moment_delta(P,Q,h,m,spec) for m in M]


class StoredMoments:
    def __init__(self,M):self.M=M
    def moments(self,phase,seed,angles,coef):return tuple(np.moveaxis(self.M,1,0))


def observe(mesh,t,Y,ms,tau):
    mesh.phase=t;mesh.primitives={t:Y};mesh.b=np.zeros((len(Y),6,1));mesh.nvar=1
    mesh.short.tables=[StoredMoments(m) for m in ms];mesh.cache=None;mesh.reg_key=None
    row,packet=mesh.sample(np.zeros((2,1,3)),1.,tau)
    return dict(row,time=t),packet


def witness_budget(previous,steps):
    e=sum((Fraction(3,2)*abs(Fraction(s['amplitude']))*Fraction(s['normal_scale'])
           for s in steps if s['phase']==1.),Fraction(0))
    a=Fraction(previous['material_lower'])-e;b=Fraction(previous['image_lower'])-e
    return dict(terminal_displacement_upper=str(e),material_lower=str(a),image_lower=str(b),
        initial_diameter_upper=previous['initial_diameter_upper'],material_proved=a>=Fraction(9,50),
        image_proved=b>0)
