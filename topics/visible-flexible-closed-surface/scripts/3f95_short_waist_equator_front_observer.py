"""Evaluate the actual finite Fourier/quintic position between its stored radial stations."""
import argparse
import importlib.util
import json
import hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly

s=importlib.util.spec_from_file_location('parent',Path(__file__).with_name('3f95_short_waist_equator_codazzi_front.py'))
C=importlib.util.module_from_spec(s);s.loader.exec_module(C)


def evaluate(body,path,nrad,nu,shift):
    with np.load(path,allow_pickle=False) as f:
        if str(f['parent'])!=C.F.R.sha(body.coeff) or str(f['angular_registration'])!='constant speed material u':
            raise ValueError('material field/arc registration')
        v=f['v'];co=f['coef'];keys=np.arange(co.shape[2])
    if nu<2*keys[-1]+2:raise ValueError('physical Fourier band')
    p=BPoly.from_derivatives(v,list(co))
    flow=C.equator.Flow(body,72,21)
    x=np.unique(np.r_[v,v[0]+(v[-1]-v[0])*(np.arange(nrad)+shift)/nrad])
    au=(2*np.pi/nu)*shift
    exponential=np.exp(1j*keys*au)
    def table(c,order):
        return np.fft.irfft(c*(exponential*(1j*keys)**order)[:,None],n=nu,axis=0)*nu
    worst=dict(gram=(0,None),K=(0,None),support=(1e3,None),radius=(0,None))
    for v0 in x:
        e,ev,f,_,_=flow.metric(v0)
        c=p(v0);d=p(v0,1)
        P,V,U,A,B,D=[table(z,j) for z,j in [(c,0),(d,0),(c,1),(p(v0,2),0),(d,1),(c,2)]]
        N=np.cross(V,U)
        N/=np.linalg.norm(N,axis=1)[:,None]
        dot=lambda a,b:np.sum(a*b,axis=-1)
        E,F,G=dot(V,V),dot(V,U),dot(U,U)
        l,m,n=dot(N,A),dot(N,B),dot(N,D)
        det=E*G-F*F
        tr=(G*l+E*n-2*F*m)/det
        k=.5*(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(l*n-m*m)/det)))
        a,b,c=E/e-1,F/(np.sqrt(e)*f),G/f**2-1
        gram=.5*(abs(a+c)+np.hypot(a-c,2*b))
        rad=np.linalg.norm(P,axis=1)
        rho=np.linalg.norm(P[:,:2],axis=1)
        # Outward radial support is measured relative to the original waist reference radius 69/80.
        normal=-N
        W=P.copy();W[:,:2]-=(69/80)*P[:,:2]/rho[:,None]
        vals=[('gram',gram),('K',k),('radius',rad),('support',dot(normal,W))]
        for key,arr in vals:
            ii=np.argmin(arr) if key=='support' else np.argmax(arr)
            cur=arr[ii]
            if (cur<worst[key][0]) if key=='support' else (cur>worst[key][0]):
                worst[key]=(float(cur),[float(v0),float(au+2*np.pi*ii/nu)])
    return dict(archive=hashlib.sha256(path.read_bytes()).hexdigest(),rows=len(x),angles=nu,extrema=worst)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('parent',type=Path);p.add_argument('field',type=Path);p.add_argument('--expected',required=True)
    p.add_argument('--angles',type=int,default=769);p.add_argument('--rad',type=int,default=233)
    p.add_argument('--offset',type=float,default=.483)
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        co=f['c']
        if C.F.R.sha(co)!=o.expected or str(f['basis'])!=C.F.LAYOUT:raise ValueError('wrong parent/target')
        body=C.F.Outer(int(f['spans']),co)
    print(json.dumps(evaluate(body,o.field,o.rad,o.angles,o.offset)))
