"""Uniform curvature and injectivity of an R419 annular Cartesian field."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from mpmath import iv

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    out=importlib.util.module_from_spec(spec);spec.loader.exec_module(out)
    return out

proof=module('3f95_r262_waist_rolled_continuous_gram')
angular=proof.angular
I=angular.as_iv
PI=Q(22,7)
FRACTIONAL_GRAM_LIMITS={
    'baf860e7d6f9bb4c6b387867c4a9957bd87814aace95455fd486eaf99fb90529':Q(841,10**8),
    'f533172f2903bf3b11910d45698b4f23e83dabfbd95aa750dd0f81f21820a4d6':Q(316,10**9),
    '8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42':Q(192,10**10),
}

def derivative(c,order):
    for _ in range(order):
        c=[i*w for i,w in enumerate(c) if i]
    return c

def stations(count):
    out=[]
    for i in range(count+1):
        t=(1+iv.cos(iv.pi*i/count))/2
        out.append((t,[[proof.poly(derivative(h,d),t) for h in proof.H] for d in range(3)]))
    return out

def bound(path,base,st,n,m):
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    gram=FRACTIONAL_GRAM_LIMITS[sha]
    frame,un,radii,unit_error,inverse_error=base
    if max(radii)>1e-12 or unit_error>1e-15:raise ValueError('Inexact angular anchors')
    with np.load(path,allow_pickle=False) as f:
        coeff=f['coeff'];rr=[Q(float(z)) for z in f['radii']]
    r0=Q(51,50)
    rr[0],rr[-1]=r0,Q(267,250)
    if min(b-a for a,b in zip(rr,rr[1:]))<=Q(1,2500) or np.max(abs(coeff))>=.9:
        raise ValueError('R419 strip coefficient gates')
    k=np.arange(coeff.shape[2]);rad=np.array([un.real,un.imag,0*un.real]).T
    tan=np.array([-un.imag,un.real,0*un.real]).T
    roots=un[(np.arange(n)[:,None]*k[None,:])%n].copy();roots[:,1:]*=2
    T,e,A,eu,Au=frame
    du=(2*np.pi/n)
    deriv=[(np.roll(x,-1,axis=0)-np.roll(x,1,axis=0))/(2*du) for x in (T,eu,Au)]
    # Bound the errors of the three centered angular derivatives using the
    # holomorphic bound 10 on the .18 strip, Cauchy radius .15 and step 2pi/N.
    step=2*PI/n
    third=Q(60)/Q(15,100)**3
    fourth=Q(240)/Q(15,100)**4
    ell=rr[-1]-r0
    frame_cost=step**2/6*(r0*third+(ell+ell*ell/2)*fourth)
    if frame_cost+Q(1,10**7)>=Q(43,10000):raise ValueError('Frame differentiation remainder')
    maxima=np.zeros(5)
    largest=0.;roundoff=0.;tangent_max=0.;shape_max=0.
    for i in range(len(rr)-1):
        left,right=rr[i:i+2];h=I(right-left)
        ctr=coeff[i:i+2].reshape(6,len(k),3)
        mag=abs(ctr.real)+abs(ctr.imag)
        sums=[2*np.max(np.sum(mag*k[None,:,None]**b,axis=1),axis=1)*(1+1e-12)+1e-250 for b in range(3)]
        for t,shapes in st:
            r=I(left)+t*h
            l,le=angular.pair(r-I(r0));rf,re=angular.pair(r)
            if max(le,re)>1e-14:raise ValueError('Radial station')
            tab={}
            for a,b in ((1,0),(0,1),(2,0),(1,1),(0,2)):
                w=np.asarray([angular.pair(v*h**(j%3-a)) for j,v in enumerate(shapes[a])])
                size=(abs(w[:,0])+w[:,1])@sums[b]
                err=(w[:,1]+3e-15*abs(w[:,0]))@sums[b]
                largest=max(largest,size);roundoff=max(roundoff,err)
                if not size<1e7 or not err<5e-7:raise ValueError('Derivative accumulation cap')
                c=np.einsum('i,ikc->kc',w[:,0],ctr,optimize=False)*(1j*k[:,None])**b
                tab[a,b]=(roots@c).real
            V=e+l*A+tab[1,0];U=float(r0)*T+l*eu+.5*l*l*Au+tab[0,1]
            B=eu+l*Au+tab[1,1]
            D=float(r0)*deriv[0]+l*deriv[1]+.5*l*l*deriv[2]+tab[0,2]
            vectors=(V-rad,U-rf*tan,A+tab[2,0],rf*B-U,D+rf*V)
            tangent_max=max(tangent_max,np.max(abs(V)),np.max(abs(U)))
            shape_max=max(shape_max,*[np.max(abs(x)) for x in vectors])
            if not max(tangent_max,shape_max)<10:raise ValueError('Six-jet box cap')
            for j,x in enumerate(vectors):
                maxima[j]=max(maxima[j],np.max(np.sum(x*x,axis=1)))
    # Angular tail for the exact squared norms on the .12 strip. Each radial
    # span has width>1/2500, <=109 complex modes, Hermite weight |H''|<600,
    # abs(C)<.9, |exp(iku)|<500000, hence each corrected component is <1e19.
    tail=Q(1,10**12);kcut=1024
    if 2*I(10**39)*iv.exp(-I(Q(3,25))*(kcut+1))/(1-iv.exp(-I(Q(3,25))))>=I(tail):
        raise ValueError('Angular geometry tail')
    bu=1/(1-(kcut*PI/n)**2/2);br=1/(1-(10*PI/(2*m))**2/2)
    # All components except D+rf*V have total error <1e-5. D also pays
    # the separately enclosed true angular differentiation remainder .0043.
    upper=[]
    for j,mx in enumerate(maxima):
        delta=Q(1,100000)+(Q(43,10000) if j==4 else Q(0))
        low=iv.sqrt(I(Q(float(mx))+Q(1,10**12)))+2*I(delta)
        upper.append(iv.sqrt(I(br)*(I(bu)*(low**2+I(tail))+I(tail))))
    # ||D(X_xy - identity)|| bounds injectivity on this annulus. Outside
    # the excluded disk a straight chord needs detours of length <=pi/2 times
    # the original chord section. This proves global injectivity of X_xy.
    d1,d2,c1,c2,c3=upper
    derivative=iv.sqrt(d1*d1+(d2/I(r0))**2)
    lipschitz=I(PI)/2*derivative
    if lipschitz>=1:raise ValueError('Projection injectivity unresolved')
    # Yij - Gamma^k_ij Yk has the exact same normal component as Yij.
    # Polar orthonormal basis uses 1/r and 1/r^2. R419 gives I>=
    # (1-gram)*diag(1,r^2), since the target E>=1 and G>=r^2.
    row1=c1+c2/I(r0)**2
    row2=(c2+c3)/I(r0)**2
    curvature=max(float(row1.b),float(row2.b))
    curvature_iv=I(Q(float(np.nextafter(curvature,np.inf))))/(1-I(gram))
    def up(q):return float(np.nextafter(float(q.b),np.inf))
    return dict(field=sha,radial_cells=len(rr)-1,angular=n,radial_cosine=m+1,max_squared=maxima.tolist(),
                arrays_upper=[up(x) for x in upper],projection_chord_factor_upper=up(lipschitz),
                principal_curvature_upper=up(curvature_iv),cartesian_max=shape_max,
                largest_abs_weighted_coeff=largest,weight_error=roundoff,frame_remainder_upper=str(frame_cost),
                radial_factor=str(br),angular_factor=str(bu),tail=str(tail))

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('files',nargs='+',type=Path)
    args=a.parse_args();n,m=8192,20
    base=angular.angular(n);st=stations(m)
    for file in args.files:print(json.dumps(bound(file,base,st,n,m)),flush=True)
