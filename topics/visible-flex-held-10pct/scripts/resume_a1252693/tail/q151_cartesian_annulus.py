"""Develop and measure the Cartesian twofold annulus in a stated inner frame.

At the current inner endpoint use X+iY=r_i exp(i theta), radial phase zero.
The microscopic solution supplies the final common inner frame separately.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,PPoly
from q151_annulus import Annulus,Q,R,fl,digest,SOURCES
from threefold_micro_development import integ,spectral


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('field','history','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--angles',type=int,default=512);parser.add_argument('--per-span',type=int,default=4)
    parser.add_argument('--outer',default='.00001');a=parser.parse_args()
    h=json.loads(a.history.read_text());assert tuple(h['source_sha256'])==SOURCES
    sha=digest(a.field);rec=next(v for v in h['history'] if v.get('accepted') and v['field_sha256']==sha)
    f=np.load(a.field);t=f['x'];y=f['y'];M=len(f['Hphysical']);pp=PPoly(f['c'],t);yp=pp(t,1).T
    fl.RO=Q(a.outer);c=[(Q(i),Q(j),list(map(Q,v))) for i,j,v in h['geometry']];mesh=fl.numerical(c)
    assert abs(t[-1]-mesh[1])<1e-12 and len(y)==2*M+1
    model=Annulus(mesh,f['Hphysical'],np.zeros(M),a.angles)
    r0,w,A=model.background(t);r0[-1]=R
    # Define a C2 scalar height from one value and two physical radial derivatives at every knot.
    H=(r0*w)[:,None]*y[:M].T;Hr=w[:,None]*y[M+1:].T;Hrr=(w/r0)[:,None]*(yp[M+1:]+A*y[M+1:]).T
    height=BPoly.from_derivatives(r0,np.stack([H,Hr,Hrr],axis=1));mean=BPoly.from_derivatives(r0,np.stack([w*y[M],(w/r0)*(yp[M]+A*y[M])],axis=1))
    theta=2*np.pi*np.arange(a.angles)/a.angles;m=2*np.arange(1,M+1)[:,None];co=np.cos(m*theta);dt=-m*np.sin(m*theta);dtt=-m*m*co
    ts=np.r_[np.ravel(t[:-1,None]+np.diff(t)[:,None]*np.arange(a.per_span)[None,:]/a.per_span),t[-1]]
    rad,w,A=model.background(ts);rad[-1]=R;wp=w*A/rad
    H,Hr,Hrr=[height(rad,i) for i in range(3)];mp=mean(rad);mpp=mean(rad,1)
    # For numerically tiny radii retain the horizontal perturbation C rather than subtracting r after integration.
    C=np.empty((3,len(rad),a.angles),dtype=complex)
    for start in range(0,a.angles,16):
        sl=slice(start,min(start+16,a.angles));wb=w[:,None];E=1+wb**2
        p=mp[:,None]+Hr@co[:,sl];fr=wb+p;frr=wp[:,None]+mpp[:,None]+Hrr@co[:,sl];P=(H@dt[:,sl])/rad[:,None]
        g=-(2*wb*p+p*p);speed=np.sqrt(1+g);D=1-P*P-fr*fr/E
        if D.min()<=0 or speed.min()<=0:raise ValueError('The horizontal projection is singular')
        phir=-P*np.sqrt(E)*(frr-wb*wp[:,None]*fr/E)/(speed**2*np.sqrt(D));phi=integ(phir,rad)
        ei=np.exp(1j*phi);v=(g/(speed+1))*ei+np.expm1(1j*phi)
        C[0,:,sl]=integ(v,rad);C[1,:,sl]=v;C[2,:,sl]=((wb*wp[:,None]-fr*frr)/speed+1j*speed*phir)*ei
    phase=np.exp(1j*theta);maxK=maxmetric=0.;minjac=np.inf;worst=None
    def stack(x,z):return np.stack([x.real,x.imag,z],axis=-1)
    def dot(x,y):return np.einsum('ijk,ijk->ij',x,y)
    for start in range(0,len(rad),32):
        sl=slice(start,min(start+32,len(rad)));r=rad[sl,None];v,vr,vrr=C[:,sl];vt=spectral(v,1);vtt=spectral(v,2);vrt=spectral(vr,1)
        ur=phase*(1+vr);ut=phase*(1j*(1+v/r)+vt/r);zr=w[sl,None]+mp[sl,None]+Hr[sl]@co;zt=(H[sl]@dt)/r
        Xr=stack(ur,zr);Xt=stack(ut,zt);normal=np.cross(Xr,Xt);normal/=np.linalg.norm(normal,axis=-1)[:,:,None]
        Xrr=stack(phase*vrr,wp[sl,None]+mpp[sl,None]+Hrr[sl]@co)
        # Subtract the planar Cartesian background algebraically before dividing by r.
        Xrt=stack(phase*(1j*(vr-v/r)+vrt-vt/r)/r,(Hr[sl]@dt-zt)/r)
        Xtt=stack(phase*(vr+(-v+2j*vt+vtt)/r)/r,((H[sl]@dtt)/r+zr)/r)
        g11,g12,g22=dot(Xr,Xr),dot(Xr,Xt),dot(Xt,Xt);b11,b12,b22=dot(normal,Xrr),dot(normal,Xrt),dot(normal,Xtt)
        det=g11*g22-g12*g12;tr=(b11*g22+b22*g11-2*b12*g12)/det;kg=(b11*b22-b12*b12)/det
        K=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kg)))/2;idx=np.unravel_index(np.argmax(K),K.shape)
        if K[idx]>maxK:maxK=float(K[idx]);worst=[float(r[idx[0],0]),float(theta[idx[1]])]
        E=1+w[sl,None]**2;x=g11/E-1;y1=g22-1;F=g12/np.sqrt(E);maxmetric=max(maxmetric,float(np.max((abs(x+y1)+np.hypot(x-y1,2*F))/2)));minjac=min(minjac,float(np.min((ur.conj()*ut).imag)))
    result=dict(field_sha256=sha,geometry=rec['metric'],scale=rec['scale'],angles=a.angles,radial=len(rad),inner_frame='X+iY=ri exp(i theta), phi=0',
                sampled_cartesian_principal=maxK,worst_r_theta=worst,sampled_cartesian_relative_metric=maxmetric,minimum_horizontal_jacobian=minjac,
                span_definition='C2 quintic Hermite for nonconstant height and cubic Hermite for physical mean slope. The raw deep frame and seam require separate binding.')
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)

if __name__=='__main__':main()
