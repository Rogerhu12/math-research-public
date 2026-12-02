"""Evaluate the full functional Gauss correction, its conditioning, and the enclosing waist.

The circle formula itself uses continuum averages. FFT and off-ring observations
here are numerical, including the comparison of resolutions before interpolation.
"""
from pathlib import Path
import argparse
import importlib
import numpy as np

M=importlib.import_module('2f975-structure-mean-gauss-arclength')
A=M.A;P=M.P


def functional(f,s,phy,c,n):
    u=2*np.pi*np.arange(n)/n
    raw=f._jets(0,[0.],u,0.,None,False)[0]
    d=f._data(0,np.array([0.]))
    speed=np.hypot(d[4],d[5])[0]
    sp=(d[4]*d[8]+d[5]*d[9])[0]/speed
    qv=speed/s.L
    rad=[s.bs(.5),s.bs(.5,1)*qv,s.bs(.5,2)*qv**2+s.bs(.5,1)*sp/s.L]
    H=[phy.angular(u,k) for k in range(3)]
    Y=[raw[:,i,:]+np.einsum('k,ukd->ud',rad[a]@c,H[b],optimize=True)
       for i,(a,b) in enumerate(A.W.JET)]
    _,V,U,A0,M0,L=Y
    ee=A.dd(V,V);gg=A.dd(U,U);F=A.dd(U,V);E=ee.mean();G=gg.mean()
    ep=2*A.dd(V,A0).mean();gp=2*A.dd(U,M0).mean()
    gpp=2*(A.dd(M0,M0)-A.dd(A0,L)).mean()
    kg=-gpp/(2*E*G)+gp**2/(4*E*G**2)+ep*gp/(4*E**2*G)
    normal=-np.cross(V,U);det=A.dd(normal,normal);normal/=np.sqrt(det)[:,None]
    k_uu=A.dd(normal,L);k_vu=A.dd(normal,M0)
    phys=(A.dd(normal,A0)*k_uu-k_vu**2)/det
    h1=A.dd(V,L)+gp/(2*E)*ee
    h2=A.dd(U,L)+gp/(2*E)*F
    tang=h1[:,None]*V+h2[:,None]*U;norm_sq=np.mean(h1*h1+h2*h2)
    numer=np.mean((kg-phys)*det)
    small_denom=np.mean(F**2-(ee-E)*(gg-G))
    pure_target=kg+numer/small_denom
    normal_step=(kg-phys)*det/k_uu
    tangent_scale=-numer/norm_sq
    delta=normal_step[:,None]*normal+tangent_scale*tang
    # The displacement's curvature and mean effect are exactly affine.
    dK=A.dd(normal,delta)*k_uu/det
    new_mean=kg+(A.dd(L,delta)+gp/(2*E)*A.dd(V,delta)).mean()/(E*G)
    coef=np.fft.rfft(delta/qv**2,axis=0)/n
    def norm(Z):return float(np.linalg.norm(Z,axis=-1).max())
    stats=dict(Kmean=float(kg),Kphys_range=[float(phys.min()),float(phys.max())],
               normal_coefficient_range=[float(k_uu.min()),float(k_uu.max())],mean_tangent_norm2=float(norm_sq),
               pure_normal_denominator=float(small_denom),pure_normal_target=float(pure_target),
               pure_normal_secondjet_peak=float(abs((pure_target-phys)*det/k_uu).max()),
               pure_normal_numerator=float(numer),tangent_scale=float(tangent_scale),
               combined_normal_peak=float(abs(normal_step).max()),combined_tangent_peak=norm(tangent_scale*tang),
               combined_total_peak=norm(delta),affine_residual=float(abs(phys+dK-new_mean).max()),
               Fourier_derivative_peaks=[norm(np.fft.irfft((1j*np.arange(len(coef))[:,None])**i*coef*n,n=n,axis=0)) for i in (0,1,2)])
    return coef,stats


def at_angles(co,u):
    k=np.arange(len(co)); w=np.exp(1j*u[:,None]*k);w[:,1:]*=2;w[:,-1]*=.5
    return [np.real((w*(1j*k)**i)@co) for i in (0,1,2)]


def main():
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path);p.add_argument('ref',type=Path)
    p.add_argument('field',type=Path);p.add_argument('--n',type=int,default=4096)
    p.add_argument('--field-grid',type=int,nargs=2,default=(731,123));a=p.parse_args()
    f=A.W.Waist(a.parent,a.ref);s=A.N.Eq.space(A.N.A,f.m,256,np.arange(1,92),3);phy=A.N.Physical(s)
    c=A.unpack(phy,A.N.Eq.load(a.field,s));ident=P.digest(phy.pack(c))
    if ident!='efd135564447985747a10f379d8add68095672b5ca86d47de148ddc9fd35765a':raise ValueError('efd required')
    co1,s1=functional(f,s,phy,c,a.n//2);co,s2=functional(f,s,phy,c,a.n)
    if s2['affine_residual']>1e-12:raise ArithmeticError('inconsistent exact functional correction')
    b=np.zeros(len(c));mid=len(c)//2;b[mid-1:mid+2]=np.array([2.,-1.,2.])/(20*s.spans**2)
    grid=A.Grid(f,s,phy,*a.field_grid,.5)
    h=at_angles(co,grid.u);h2=at_angles(co1,grid.u)
    fine=[];displacement=0.;derror=float(np.max(np.abs(h2[0]-h[0])))
    for j,t,rb,base,E,G in grid.records:
        dy=np.stack([(rb[d]@b)[:,None,None]*h[k][None,:,:] for d,k in A.W.JET],axis=-2)
        fine.append((j,t,rb,base+dy,E,G));displacement=max(displacement,np.linalg.norm(dy[...,0,:],axis=-1).max())
    before=P.score(grid,c);grid.records=fine
    P.emit(field=ident,n=a.n,coarse=s1,fine=s2,physical_displacement_sample=float(displacement),
           angular_check=derror,free_Gram_before=before,free_Gram_after=P.score(grid,c),geometry=grid.score(c)[0])


if __name__=='__main__':main()
