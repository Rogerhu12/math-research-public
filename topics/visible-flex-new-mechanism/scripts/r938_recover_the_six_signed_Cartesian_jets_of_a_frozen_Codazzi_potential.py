"""Freeze F,F_t at the actual material knots and develop its physical map.

One set of binary64 cosine coefficients defines each C1 Hermite field.
H and J are integrated from that F. The signed curvature equations recover
the six Cartesian jets. The sampled absolute-curvature budget is diagnostic.
The independent enclosure routine accepts the same frozen definition.
"""
import io
import zipfile
from pathlib import Path
import numpy as np
import r938_develop_the_broadened_waist_with_one_physical_Codazzi_flux as solve

old=solve.old
bal=solve.bal
dot=bal.dot
norm=bal.norm
mul=solve.mul


def freeze(parent,record):
    """Use every contiguous actually archived ring of this potential solve."""
    n=record["settings"]["angular"];K=record["settings"]["cosine_cutoff"]
    times=[];values=[];slopes=[];data_errors=[]
    meta=record["checkpoint"];file=Path(parent)/meta["name"]
    if bal.metadata(file)!=meta:raise ValueError("The signed physical potential archive differs")
    with zipfile.ZipFile(file) as z:
        expected=[f"ring-{j:04d}.npz" for j in range(len(record["rings"]))]
        if z.namelist()!=expected or len(expected)<2:raise ValueError("Unusable material prefix")
        controls=None
        for j,name in enumerate(expected):
            with np.load(io.BytesIO(z.read(name)),allow_pickle=False) as a:
                if (float(a["t"])!=record["rings"][j]["t"] or len(a["u"])!=n or
                    not np.array_equal(a["waist_parameters"],np.array([.31,.21,.15,.01]))):
                    raise ValueError("True angles, width, or physical knots differ")
                if j==0:controls=a["controls"].copy()
                times.append(float(a["t"]))
                pair=np.stack((a["F"],a["Q"]))
                four=np.fft.rfft(pair,axis=1)[:,0:K+1:2].real*(2/n)
                four[:,0]/=2
                values.append(four[0]);slopes.append(four[1])
                restored=np.zeros((2,n//2+1),complex)
                restored[:,0:K+1:2]=four*n/2;restored[:,0]*=2
                data_errors.append(np.max(abs(np.fft.irfft(restored,n=n,axis=1)-pair),axis=1))
    if (times[0]!=0. or np.any(np.diff(times)<=0) or np.any(values[0]!=0.)
        or np.any(slopes[0]!=0.)):raise ValueError("The frozen potential must begin on the true cylinder")
    return dict(t=np.array(times),mode=np.arange(0,K+1,2),F=np.array(values),Q=np.array(slopes),
                controls=np.asarray(controls)[:2],waist_parameters=np.array([.31,.21,.15,.01]),
                coefficient_freezing_error=np.asarray(data_errors),native_angles=np.array(n))


class Field:
    def __init__(self,definition,size,waist_order,profile=None):
        self.t=definition["t"];self.mode=definition["mode"]
        self.profile=old.NegativeMaterial(definition["controls"],order=waist_order) if profile is None else profile
        if (not np.array_equal(definition["waist_parameters"],[.31,.21,.15,.01])
            or self.mode[-1]>=size//2 or self.mode[0]!=0 or np.any(np.diff(self.mode)!=2)):
            raise ValueError("Different potential, waist or work grid")
        self.size=size
        with solve.wide_waist(.15):self.bg=bal.CircleBackground(size,waist_order,self.profile)
        dt=np.diff(self.t)[:,None]
        F=definition["F"];Q=definition["Q"]
        jump=F[1:]-F[:-1];q0=dt*Q[:-1];q1=dt*Q[1:]
        self.cell=np.stack((F[:-1],q0,3*jump-2*q0-q1,-2*jump+q0+q1),axis=1)
        self.bubbles=definition.get("bubble_coefficients")
        if self.bubbles is not None:
            if self.bubbles.ndim!=3 or self.bubbles.shape[::2]!=(len(self.t)-1,len(self.mode)):
                raise ValueError("Wrong clamped interior time controls")

    def material(self,j,z):
        h=self.t[j+1]-self.t[j]
        p=self.profile.at(self.t[j]+z*h)
        c0,c1,c2,c3=self.cell[j]
        F=c0+z*(c1+z*(c2+z*c3));Q=(c1+z*(2*c2+3*z*c3))/h
        if self.bubbles is not None:
            c=self.bubbles[j]
            val=c[-1].copy();der=np.zeros_like(val)
            for row in c[-2::-1]:
                der=der*z+val;val=val*z+row
            a=z*(1-z);F=F+a*a*val
            Q=Q+(2*a*(1-2*z)*val+a*a*der)/h
        return F,Q,p

    def sample(self,rows):
        bank=np.asarray(rows,complex)*self.size/2
        freq=np.zeros((len(bank),self.size//2+1),complex)
        freq[:,self.mode]=bank;freq[:,0]*=2
        return np.fft.irfft(freq,n=self.size,axis=1)

    def coefficients(self,j,z,hj):
        F,Q,pr=self.material(j,z);p,v,pp=pr
        H,J=hj;m=self.mode
        Fu,Fuu,Qt,Qu,deltaL,deltaLu=self.sample((1j*m*F,-m*m*F,Q,1j*m*Q,
                                                 -m*m*H+J,1j*m*(-m*m*H+J)))
        L=self.bg.k+deltaL;Lu=self.bg.d+deltaLu
        n=Qt/p;mix=Fu/p**2
        # w=Ln-pm²+p'' in full material coordinates.
        w=L*n-p*mix**2+pp
        wu=(Lu*Qt+L*Qu)/p-2*Fu*Fuu/p**3
        dhj=np.stack((F/p**2,(v/p)*Q))
        return pr,L,mix,n,w,wu,dhj

    def evaluate(self,j,z,hj,state,with_jets=False):
        pr,L,m,n,w,wu,hjp=self.coefficients(j,z,hj)
        p,v,pp=pr
        e,T,N,X,a,b,au,bu=state[:,:24].reshape(self.size,8,3).transpose(1,0,2)
        # b=Delta. The genuine ordered basis (e,T,N=T cross e) has det -1.
        Tu=v*e+mul(p*m,N)+np.cross(a,T)
        Nu=-mul(L,e)-mul(p*m,T)+np.cross(a,N)
        rhs=np.empty_like(state)
        ds=rhs[:,:24].reshape(self.size,8,3)
        ds[:,0]=mul(m,N);ds[:,1]=mul(n,N);ds[:,2]=-mul(m,e)-mul(n,T)
        ds[:,3]=T;ds[:,4]=-mul(w,N);ds[:,5]=np.cross(a,T)
        ds[:,6]=-mul(wu,N)-mul(w,Nu);ds[:,7]=np.cross(au,T)+np.cross(a,Tu)
        rhs[:,24]=abs(w);rhs[:,25]=state[:,24]
        if not with_jets:return hjp,rhs
        eu=-v*T+mul(L,N)+np.cross(a,e)
        jets=np.stack((X,T,p*e+b,mul(n,N),Tu,p*eu+bu))
        read=solve.read_jets(jets,p,self.bg.u,T,N)
        # The radial map is integrated directly; these checks differentiate its
        # smooth true waist analytically and its displacement numerically.
        deltaX=X-self.bg.X0
        read.update(t=float(self.t[j]+z*(self.t[j+1]-self.t[j])),
                    signed_scalar_Gauss_density=float(np.max(abs(w))),signed_wu_max=float(np.max(abs(wu))),
                    actual_Delta_over_p=float(np.max(norm(b))/p),
                    sampled_absolute_double_integral_over_p=float(np.max(state[:,25])/p),
                    transported_frame_orthogonality=float(np.max(abs(np.stack((e,T,N),axis=1)@
                        np.stack((e,T,N),axis=2)-np.eye(3)))),
                    independent_Xu_minus_signed_Xu=float(np.max(norm(self.bg.e0+old.old.derivative(deltaX)-jets[2]))),
                    independent_Xuu_minus_signed_Xuu=float(np.max(norm(mul(self.bg.k,self.bg.N0)+
                        old.second_angular(deltaX)-jets[5]))))
        d=read["sampled_absolute_double_integral_over_p"];read["sampled_Gram_budget"]=2*d+d*d
        return jets,read,np.column_stack((L/p,m,n)),w,wu


def recover(definition,size,waist_order,substeps,on_ring=None,*,profile=None):
    """Integrate only ordinary material meridians and time-only coefficients.

    Call twice with different quadrature/work grids on the same definition.
    No evolution of F, no fit, no new metric, and no artificial center motion.
    """
    if substeps<2:raise ValueError("Need an independent radial accuracy")
    fld=Field(definition,size,waist_order,profile=profile)
    hj=np.zeros((2,len(fld.mode)))
    state=np.zeros((size,26));state[:,:12]=np.column_stack((fld.bg.e0,fld.bg.z,fld.bg.N0,fld.bg.X0))
    reads=[]
    def record(i,j,z):
        jets,diag,shape,w,wu=fld.evaluate(j,z,hj,state,True)
        reads.append(diag)
        if on_ring is not None:on_ring(i,dict(t=fld.t[i],u=fld.bg.u,jets=jets,shape=shape,HJ_coeff=hj.copy(),
                    signed_Gauss_density=w,signed_angular_derivative=wu,
                    axial_error=state[:,12:15].copy(),Delta=state[:,15:18].copy(),
                    cumulative_abs_integral=state[:,24:].copy(),
                    e=state[:,:3].copy(),T=state[:,3:6].copy(),N=state[:,6:9].copy()),diag)
    record(0,0,0.)
    for j,h in enumerate(np.diff(fld.t)):
        dt=h/substeps
        for a in range(substeps):
            z=a/substeps
            h1,k1=fld.evaluate(j,z,hj,state)
            h2,k2=fld.evaluate(j,z+.5/substeps,hj+.5*dt*h1,state+.5*dt*k1)
            h3,k3=fld.evaluate(j,z+.5/substeps,hj+.5*dt*h2,state+.5*dt*k2)
            h4,k4=fld.evaluate(j,(a+1)/substeps,hj+dt*h3,state+dt*k3)
            hj+=dt*(h1+2*h2+2*h3+h4)/6;state+=dt*(k1+2*k2+2*k3+k4)/6
        record(j+1,j,1.)
    return reads
