"""Continuous principal curvature and horizontal embedding of the two-harmonic R395 shoulder."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from mpmath import iv

HERE=Path(__file__).resolve().parent
R=Q(51,50)
RB=Q(28,25)
PI=Q(22,7)
PARENT='8d08883e0ca2e91a6539eaf9acd70863ccd681b90003b3fbc02ea814d80e32a5'
COMBOS=((1,0),(0,1),(2,0),(1,1),(0,2))


def load(name,digest):
    path=HERE/(name+'.py')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError('Changed shoulder verifier')
    spec=importlib.util.spec_from_file_location(name,path)
    z=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(z)
    return z


class Jet:
    def __init__(self,x,d=0,dd=0):
        self.x,self.d,self.dd=x,d,dd
    @staticmethod
    def jet(x):
        return x if isinstance(x,Jet) else Jet(x)
    def __add__(self,other):
        a=self.jet(other)
        return Jet(self.x+a.x,self.d+a.d,self.dd+a.dd)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.x,-self.d,-self.dd)
    def __sub__(self,a):
        return self+(-self.jet(a))
    def __rsub__(self,a):
        return self.jet(a)-self
    def __mul__(self,other):
        a=self.jet(other)
        return Jet(self.x*a.x,self.d*a.x+self.x*a.d,
                   self.dd*a.x+2*self.d*a.d+self.x*a.dd)
    __rmul__=__mul__
    def inverse(self):
        a=1/self.x
        d=-a*a
        return Jet(a,d*self.d,d*self.dd+2*a*a*a*self.d*self.d)
    def __truediv__(self,a):
        return self*self.jet(a).inverse()
    def __rtruediv__(self,a):
        return self.inverse()*a
    def sin(self):
        s,c=iv.sin(self.x),iv.cos(self.x)
        return Jet(s,c*self.d,c*self.dd-s*self.d*self.d)
    def cos(self):
        s,c=iv.sin(self.x),iv.cos(self.x)
        return Jet(c,-s*self.d,-s*self.dd-c*self.d*self.d)
    def sqrt(self):
        s=iv.sqrt(self.x)
        d=self.d/(2*s)
        return Jet(s,d,(self.dd-2*d*d)/(2*s))


def frames(ang,n):
    I=ang.as_iv
    k,coef,rem=ang.primitive()
    lam=iv.sqrt(k*k-1)
    a,b=I(Q(3,10)),I(Q(3,400))
    u=np.arange(n)*(2*np.pi/n)
    xi=u.copy()
    km=ang.pair(k)[0]
    coeff={j:ang.pair(c)[0] for j,c in coef.items()}
    for _ in range(32):
        xi=u-sum(c*np.sin(4*j*xi) for j,c in coeff.items())/km
    table=np.empty((8,n,3))
    radii=np.zeros(8)
    root=np.empty(n,dtype=complex)
    root_error=0.
    for i,x0 in enumerate(xi):
        material=2*iv.pi*i/n
        rc,dc=ang.pair(iv.cos(material));rs,ds=ang.pair(iv.sin(material))
        root[i]=rc+1j*rs
        root_error=max(root_error,np.nextafter(dc+ds,np.inf))
        y=iv.mpf(float(x0))
        residual=y+(sum(c*iv.sin(4*j*y) for j,c in coef.items())+rem)/k-material
        inv=np.nextafter(float(abs(residual).b)/.87,np.inf)
        x=Jet(y+iv.mpf([-inv,inv]),1)
        s2,c2,s6,c6=(2*x).sin(),(2*x).cos(),(6*x).sin(),(6*x).cos()
        v=s2*a+s6*b
        d=c2*(2*a)+c6*(6*b)
        dd=s2*(-4*a)+s6*(-36*b)
        h,c=v.sin(),v.cos()
        w=(c*c+d*d).sqrt()
        sx,cx=x.sin(),x.cos()
        T=[-c*sx,c*cx,h]
        N=[(-c*cx+d*h*sx)/w,(-c*sx-d*h*cx)/w,d*c/w]
        binormal=ang.cross(T,N)
        e=[(-v0+b0*lam)/k for v0,b0 in zip(N,binormal)]
        normal=ang.cross(e,T)
        beta=((c*c+2*d*d)*h+c*dd)*(-k/lam)/(w*w*w)
        A=[p*beta*beta*(lam/I(R)) for p in normal]
        rate=k/w.x
        def component(p,j):
            if j==0:return p.x
            if j==1:return p.d*rate
            return (p.dd-p.d*w.d/w.x)*rate**2
        for j,(vec,order) in enumerate(((T,0),(e,0),(A,0),(e,1),(A,1),(T,1),(e,2),(A,2))):
            for h0,z in enumerate(vec):
                mid,error=ang.pair(component(z,order))
                table[j,i,h0]=mid
                radii[j]=max(radii[j],error)
    if max(radii)>5e-9 or root_error>1e-15 or np.max(abs(table))>1000:
        raise ArithmeticError(('Angular second frame uncertainty',radii.tolist(),root_error))
    return table,root,radii,root_error


def derivative(c,a):
    for _ in range(a):
        c=[j*v for j,v in enumerate(c) if j]
    return c


def geom(path,receipt,n=16384,order=32):
    src=load('3f95_r262_waist_dual_harmonic_gram',PARENT)
    g,meta,_=src.make()
    data=json.loads(receipt.read_text())
    hsh=hashlib.sha256(path.read_bytes()).hexdigest()
    gap=Q(data['exact_upper'])
    if (data['field']!=hsh or gap<=0 or gap>=Q(1,10**6) or
            data['integration_sites']!=[144,21,8192] or data['angular_cutoff']!=2048 or
            data['sample_budget']!='1/2500000000' or data['material_strip']!='9/100'):
        raise ValueError('Geometry requires its own complete Gram enclosure')
    I,ang=g.ang.as_iv,g.ang
    table,root,frad,rerr=frames(ang,n)
    T,e,A,eu,Au,Tu,euu,Auu=table
    with np.load(path,allow_pickle=False) as f:
        coeff=f['coeff']
        rr=[Q(float(r)) for r in f['radii']]
        tag=f['source']
    if coeff.shape!=(145,3,73,3) or not np.all(np.isfinite(coeff)) or np.any(coeff[0]) or np.max(abs(coeff))>=.9:
        raise ValueError('Unexpected physical coefficients')
    k0,_,_=ang.primitive()
    if abs(float(k0.a)-tag[0])>2e-14 or abs(float(iv.sqrt(k0*k0-1).a)-tag[1])>2e-13:
        raise ValueError('Different physical inlet')
    if (float(rr[0]),float(rr[-1]))!=(float(R),float(RB)):
        raise ValueError('Wrong radial endpoints')
    rr[0],rr[-1]=R,RB
    if min(b-a for a,b in zip(rr,rr[1:]))<=Q(1,2500):
        raise ValueError('Physical span width')
    modes=np.arange(73)
    roots=root[(np.arange(n)[:,None]*modes[None,:])%n].copy()
    roots[:,1:]*=2
    stations=[]
    for j in range(order+1):
        t=(1+iv.cos(iv.pi*j/order))/2
        stations.append((t,[[g.base.poly(derivative(h,a),t) for h in g.base.H] for a in range(3)]))
    # Complex T,e,A are bounded on the .09 material strip by the preceding
    # Frenet bounds: native=max(e+.1*A,1.02*T+.1*eu+.005*Au)<10000
    # for the sum of absolute majorants. In particular T,e,A<100000;
    # on .08 Cauchy's estimate gives 2!*100000/.01^2 for two derivatives.
    # Bound every Fourier-Hermite correction of total derivative order <=2,
    # including the coarser 72^2 * 2500^2 bound that treats the two separately.
    # exp(.08*72)<1000 follows already from the checked .09-strip exponential bound.
    component=Q(2*10**10)+145*6*600*2500**2*72**2*1000
    if 12*(10*component)**2>=10**60:raise ArithmeticError('Complex geometry tail')
    cut=2304;tail=Q(1,10**16)
    if 2*I(10**60)*iv.exp(-I(Q(8,100))*(cut+1))/(1-iv.exp(-I(Q(8,100))))>=I(tail):
        raise ArithmeticError('Angular geometry truncation')
    br=1/(1-(10*PI/(2*order))**2/2)
    bu=1/(1-(cut*PI/n)**2/2)
    def norm_squared(x):
        # Sums of up to twelve squared components, each below 40 at the sites.
        return iv.sqrt(I(br)*(I(bu)*((iv.sqrt(I(Q(float(x))+Q(4,10**10)))+I(Q(5,10000)))**2+I(tail))+I(tail)))
    def scalar(x):
        return I(br)*(I(bu)*(I(Q(float(x))+Q(5,10000))+I(tail))+I(tail))
    def up(x):return np.nextafter(float(x.b),np.inf)
    kappa=turn=jacdiff=dP=maxU=0.
    largest=serr=0.
    for i,(rlo,rhi) in enumerate(zip(rr,rr[1:])):
        H=I(rhi-rlo)
        block=coeff[i:i+2].copy().reshape(6,73,3)
        block[3]-=block[0]
        abscoeff=abs(block.real)+abs(block.imag)
        sums=[2*np.max(np.sum(abscoeff*modes[None,:,None]**b,axis=1),axis=1)*(1+1e-12)+1e-280 for b in range(3)]
        W=[[] for ab in COMBOS];rlist=[];llist=[]
        for t,shapes in stations:
            r=I(rlo)+t*H;rf,re=ang.pair(r);l,le=ang.pair(r-I(R))
            if max(re,le)>1e-14:raise ArithmeticError('Radial rounding')
            rlist.append(rf);llist.append(l)
            for h,(a,b) in enumerate(COMBOS):
                weights=list(shapes[a]);weights[0]=iv.mpf(int(a==0))
                w=np.array([ang.pair(z*H**(j%3-a)) for j,z in enumerate(weights)])
                size=(abs(w[:,0])+w[:,1])@sums[b]*(1+1e-12)+1e-280
                err=(w[:,1]+3e-15*(abs(w[:,0])+w[:,1]))@sums[b]*(1+1e-12)+1e-280
                # Actual products use <=12 complex terms per partial, then
                # pairwise summation. Root+all subsequent error is below 5e-14.
                total_error=err+5e-14*size+1e-12
                largest=max(largest,size);serr=max(serr,total_error)
                if total_error>=1e-5:raise ArithmeticError(('Correction evaluation budget',a,b,total_error))
                W[h].append(w[:,0])
        C=np.concatenate([((np.einsum('tj,jmc->tmc',np.array(w),block,optimize=False)*
                (1j*modes[None,:,None])**b).transpose(1,0,2)).reshape(73,-1)
                for w,(a,b) in zip(W,COMBOS)],axis=1)
        r=np.array(rlist)[None,:,None];l=np.array(llist)[None,:,None]
        mx=np.zeros(3)
        for p in range(0,n,128):
            sl=slice(p,p+128)
            corrections=g.base.distributed_product(roots[sl],C).reshape(128,5,order+1,3)
            cv,cu,ca,cb,cc=corrections.transpose(1,0,2,3)
            T0,e0,A0,E1,A1,T1,E2,A2=[z[sl,None,:] for z in table]
            V=e0+l*A0+cv
            U=float(R)*T0+l*E1+.5*l*l*A1+cu
            Xrr=A0+ca
            Xru=E1+l*A1+cb
            Xuu=float(R)*T1+l*E2+.5*l*l*A2+cc
            f1=r*r*Xrr;f2=r*Xru-U;f3=Xuu+r*V
            if max(np.max(abs(V)),np.max(abs(U)))>=3 or max(np.max(abs(f1)),np.max(abs(f2)),np.max(abs(f3)))>=40:
                raise ArithmeticError('Floating frame evaluation budget')
            val=np.sum(f1*f1+2*f2*f2+f3*f3,axis=-1)
            d=U-float(R)*T0
            j=(V[:,:,0]*U[:,:,1]-V[:,:,1]*U[:,:,0])-float(R)*(e0[:,:,0]*T0[:,:,1]-e0[:,:,1]*T0[:,:,0])
            mx=np.maximum(mx,[np.max(val),np.max(np.sum(d*d,axis=-1)),np.max(abs(j))])
        kappa=max(kappa,up(norm_squared(mx[0])/(I(rlo)**2*(1-I(gap)))))
        turn=max(turn,up(norm_squared(mx[1])))
        jacdiff=max(jacdiff,up(scalar(mx[2])))
        evalE,evalG=g.base.metric(iv.mpf([I(rlo).a,I(rhi).b]))
        dP=max(dP,up(I(Q(1,10))*iv.sqrt((1+I(gap))*evalE)))
        maxU=max(maxU,up(iv.sqrt((1+I(gap))*evalG)))
    nz=I(R*Q('.54859'))-I(Q(jacdiff))
    polar=I(R*Q('.95')*Q('.87967'))-I(Q('1.603'))*I(Q(turn))-I(Q(dP))*I(Q(maxU))
    return dict(field=hsh,source_gram_receipt=hashlib.sha256(receipt.read_bytes()).hexdigest(),
        arch_type='one real dual harmonic 72-mode full shoulder',panels=144,angle_nodes=n,
        radial_cosine_sites=order+1,true_angular_cutoff=cut,curvature_upper=kappa,
        xy_jacobian_lower=float(np.nextafter(float(nz.a),-np.inf)),
        polar_tangent_determinant_lower=float(np.nextafter(float(polar.a),-np.inf)),
        radius_error=dP,angle_tangent_change=turn,xy_jacobian_change=jacdiff,
        projection_injective=bool(nz.a>0 and polar.a>0 and dP<.87967),
        native_angular_frame_error=frad.tolist(),angular_root_error=rerr,
        correction_weight_envelope=largest,all_component_roundoff=serr,
        radial_norming=str(br),angular_norming=str(bu),**meta)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('field',type=Path)
    ap.add_argument('gram',type=Path)
    a=ap.parse_args()
    print(json.dumps(geom(a.field,a.gram)),flush=True)
