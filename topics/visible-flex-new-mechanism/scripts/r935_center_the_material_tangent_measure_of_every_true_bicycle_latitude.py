"""Radial two-jets of a centered, constant-speed target on the original material circles."""
import numpy as np
from r935_the_two_polar_regular_unit_tangent_generators_on_a_closed_quartic import prod,compose
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_material_six_jets_of_the_compact_bicycle_displacements import Dressed,Carrier
from r935_independent_bearings_and_a_globally_regular_zero_mean_latitude import PhaseBody


def power(x,e):
    a=x[0]
    return compose(x,a**e,e*a**(e-1),e*(e-1)*a**(e-2))


def dot(a,b):
    return prod(a,b).sum(axis=-1,keepdims=True)


def one(x):
    y=np.zeros_like(x)
    y[0]=1
    return y


def radial_jets(body,Y,rings,count):
    e=body.frame[:,:,0]
    v=np.einsum('ni,nid->nd',e,Y[:,1:3])
    h=e[:,0,None]**2*Y[:,3]+2*(e[:,0]*e[:,1])[:,None]*Y[:,4]+e[:,1,None]**2*Y[:,5]
    return np.stack((Y[:,0],v,h)).reshape(3,rings,count,3)


def derivative(A,k):
    return np.fft.ifft(np.fft.fft(A,axis=2)*(1j*k[None,None,:,None]),axis=2).real


def center_tangents(U,steps):
    for _ in range(steps):
        b=.5*U.mean(axis=2,keepdims=True)
        k=U-b
        U=prod(k,prod(one(dot(b,b))-dot(b,b),power(dot(k,k),-1)))-b
    return U


def cutoff(z,limit):
    t=one(z)-prod(z,z)/limit**2
    p=np.maximum(0.,t[0])
    return compose(t,p**4,4*p**3,12*p**2)


def turn_z(Y,z,angle):
    c=np.cos(angle[0]);s=np.sin(angle[0])
    co=compose(angle,c,-s,-c);si=compose(angle,s,c,-s)
    x=Y[...,0:1];y=Y[...,1:2]
    return np.concatenate((prod(co,x)-prod(si,y),prod(si,x)+prod(co,y),Y[...,2:3]),axis=-1)


class Samples:
    def __init__(self,z,model,stages,degree,rad,ph,fields,count):
        self.z=z
        self.count=count
        self.p=2*np.pi*np.arange(count)/count
        self.k=np.rint(np.fft.fftfreq(count)*count).astype(int)
        if count<2*max(1+2*sum(o*model['m'] for o,_ in stages),max(len(f['coeff'][0])-1 for f in fields))+1 or count%2!=1:
            raise ValueError('odd circle grid must resolve every parent spatial Fourier mode')
        s=np.sqrt(1-z*z)
        n=np.stack(np.broadcast_arrays(s[:,None]*np.cos(self.p),s[:,None]*np.sin(self.p),z[:,None]),axis=-1).reshape(-1,3)
        carrier=Carrier(n,np.ones(len(n)),model)
        self.original=Dressed(carrier,model,stages,degree,rad,ph,fields)
        self.circle=PhaseBody(carrier,model,stages,degree,rad,ph)
        self.radius=self.original.r[:,:,None,None]
        self.zjet=self.original.base[:,:,None,None]
        self.window=cutoff(self.zjet,.90)
        self.m=model['m']
        self.support=max([.90]+[max(abs(f['low']),abs(f['high'])) for f in fields])

    def prepare(self,powers,t):
        q=value(powers,t);B=self.original
        X=radial_jets(B,B.six(q),len(self.z),self.count)
        C=radial_jets(self.circle,self.circle.six(q[:B.before]),len(self.z),self.count)
        Xp=derivative(X,self.k)
        U=prod(derivative(C,self.k),power(self.radius,-1))
        return Xp,U,prod(Xp,power(self.radius,-1))-U


def coefficients(S,prepared,t,c,budget,steps):
    """Return Fourier coefficients of the actual position difference, not independently fitted jets."""
    Xp,U,A=prepared
    z=S.zjet;w=S.window*t*t;nv=len(S.z)
    p=S.p[None,:,None];m=S.m
    er=np.concatenate((np.cos(p),np.sin(p),np.zeros_like(p)),axis=-1)[None]
    ez=np.array([0.,0.,1.])[None,None,None,:]
    cp=np.cos(m*p)[None];sp=np.sin(m*p)[None]
    shift=(c[2]*cp+c[3]*sp)*er+(c[4]*cp+c[5]*sp)*ez
    steer=prod(w,one(z)*shift)+A*(1+c[1])
    T=U+steer-prod(U,dot(U,steer))
    T=prod(T,power(dot(T,T),-.5))
    T=center_tangents(T,steps)
    phase=prod(w,c[6]*one(z)+c[7]*z)
    T=turn_z(T,z,phase)
    v=prod(S.radius,T)
    diff=v-Xp
    # Subtracting the zero Fourier coefficient gives a genuinely closed finite ring.
    delta=diff-diff.mean(axis=2,keepdims=True)
    d=prod(w,one(z)*np.array([c[8],c[9],c[10]])+z*np.array([c[11],0.,c[12]]))
    magnitude2=4.3*(dot(d,d)+dot(delta,delta).mean(axis=2,keepdims=True))
    if budget is None:
        gain=one(z)
    else:
        a=magnitude2/budget**2
        a2=prod(a,a)
        gain=power(one(a)+prod(a2,a2),-.125)
    gain=gain*c[0]
    delta=prod(gain,delta);d=prod(gain,d)
    co=np.fft.fft(delta,axis=2)/S.count
    nz=S.k!=0
    co[:,:,nz,:]/=1j*S.k[None,None,nz,None]
    co[:,:,0,:]=d[:,:,0,:]
    co[:,abs(S.z)>=S.support,:,:]=0
    audit=dict(mean_defect=float(np.max(np.linalg.norm(T[0].mean(axis=1),axis=-1))),
               minimum_gain=float(gain[0].min()),maximum_gain=float(gain[0].max()))
    return co,audit


def correction(side,co,k,angle):
    ix=side.inside;s=side.sin[:,None];z=side.cos[:,None];rev=side.rev
    E=np.exp(1j*angle[:,None]*k[None,:]);ik=1j*k
    def evalrow(row,basis):
        return np.einsum('nk,nkc->nc',basis,co[row,rev]).real
    pos=evalrow(0,E);yt=evalrow(1,E);yp=evalrow(0,E*ik)
    tt=evalrow(2,E);tp=evalrow(1,E*ik)/s-z*yp/s**2
    pp=evalrow(0,E*(ik**2))/s**2+z*yt/s
    tangent=np.stack((yt,yp/s),axis=1)
    h=np.stack((tt,tp,tp,pp),axis=1).reshape(-1,2,2,3)
    hs=np.einsum('nai,nbj,nijd->nabd',side.frame,side.frame,h)
    out=np.zeros((len(side.labels),6,3))
    out[ix,0]=pos;out[ix,1:3]=side.frame@tangent
    out[ix,3]=hs[:,0,0];out[ix,4]=hs[:,0,1];out[ix,5]=hs[:,1,1]
    return out
