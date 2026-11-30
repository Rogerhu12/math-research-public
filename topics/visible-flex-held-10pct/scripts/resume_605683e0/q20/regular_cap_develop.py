"""Recover the actual Cartesian disk, endpoint jets, and implicit nonlinear DN of a finite polar cap."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.linalg import solve
from regular_cap_darboux import Discretization, METRIC, R, W, digest, gauss, write

def theta_derivative(q,order=1):
    n=q.shape[1];mult=(1j*np.fft.fftfreq(n)*n)**order
    return np.fft.ifft(np.fft.fft(q,axis=1)*mult,axis=1)
def stack(q,z):return np.stack([q.real,q.imag,z],axis=-1)

def cartesian(b,H,nr,na,*,radial_grid=Discretization,radius=R,height_primitive=None):
    R=radius
    m,n=b.shape;m-=1
    x=np.linspace(0.,1.,nr);r=R*x;th=2*np.pi*np.arange(na)/na
    # The center is smooth analytically. Evaluate its exact limiting frame after the positive-radius rows.
    dis=radial_grid(x[1:]**2,np.ones(nr-1),m,n,na)
    F,fields,h=dis.fields(b,H);a,_,_,fr,P,D=fields
    E=dis.E;w=dis.w;wp=dis.wp
    hrr=np.sqrt(E-fr**2);angle_r=-P*np.sqrt(E)*a/((E-fr**2)*np.sqrt(D))
    hrr_r=(w*wp-fr*(a+w*wp*fr/E))/hrr
    angle=np.vstack([np.zeros_like(th),angle_r])
    angle=th+ cumulative_simpson(angle,x=r,axis=0,initial=0.)
    e=np.exp(1j*angle);speed=np.vstack([np.ones_like(th),hrr])
    xy_r=speed*e;xy=cumulative_simpson(xy_r.real,x=r,axis=0,initial=0.)+1j*cumulative_simpson(xy_r.imag,x=r,axis=0,initial=0.)
    xy_rr=(hrr_r+1j*hrr*angle_r)*e[1:]
    xy_t=theta_derivative(xy);xy_rt=theta_derivative(xy_r);xy_tt=theta_derivative(xy,2)
    h0=(R*W/8*(15*x*x/2-10*x**4/4+3*x**6/6) if height_primitive is None else height_primitive(x))
    z=h0[1:,None]-h0[-1]+h[0]@dis.co;zt=P*dis.r
    pos=stack(xy[1:],z);rr=stack(xy_r[1:],fr);rt=stack(xy_t[1:],zt)
    rrt=stack(xy_rt[1:],theta_derivative(fr).real);rtt=stack(xy_tt[1:],theta_derivative(zt).real)
    rrr=stack(xy_rr,a+w*wp*fr/E)
    dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
    g11=dot(rr,rr);g12=dot(rr,rt)/dis.r;g22=dot(rt,rt)/dis.r**2
    d11=g11/E-1;d12=g12/np.sqrt(E);d22=g22-1
    v=np.hypot(d11-d22,2*d12)
    metric=np.maximum(abs(d11+d22+v),abs(d11+d22-v))/2
    normal=np.cross(rr,rt);normal/=np.linalg.norm(normal,axis=2)[...,None]
    # Symmetric principal curvatures calculated from the actual reconstructed two-jets.
    i11=dot(rrr,normal);i12=dot(rrt,normal)/dis.r;i22=dot(rtt,normal)/dis.r**2
    det=g11*g22-g12*g12;tr=(i11*g22+i22*g11-2*i12*g12)/det;kg=(i11*i22-i12*i12)/det
    disc=np.sqrt(np.maximum(0,tr*tr-4*kg));curv=(abs(tr)+disc)/2
    projected_jacobian=(xy_r[1:].conj()*xy_t[1:]).imag/dis.r
    pos0=np.zeros((na,3));pole=radial_grid(np.array([0.]),np.ones(1),m,n,na)
    pos0[:,2]=-h0[-1]+pole.val[0,0]@b[0]+H[0]
    summary=dict(radial=nr,angles=na,metric_samples_max=float(metric.max()),physical_darboux_sample_max=float(abs(F).max()),
        physical_curvature_sample_max=float(curv.max()),horizontal_jacobian_sample_min=float(projected_jacobian.min()),
        boundary_radius_min=float(abs(xy[-1]).min()),boundary_radius_max=float(abs(xy[-1]).max()))
    ring=dict(theta=th,X=pos[-1],Xr=rr[-1],Xt=rt[-1],Xrr=rrr[-1],Xrt=rrt[-1],Xtt=rtt[-1])
    return summary,ring,np.vstack([pos0[None,:,:],pos])

def implicit(b,H):
    m,n=b.shape;m-=1
    d=gauss(m,n,max(2*n+2*m+16,80),8*m+8);res,_,fields,_=d.residual(b,H)
    A=d.jacobian(fields);B=d.jacobian(fields,boundary=True)[:,1:25]
    V=solve(A,-B);relative=float(np.max(abs(A@V+B))/np.max(abs(B)))
    V=V.reshape(m+1,n,24);e=Discretization(np.array([1.]),np.ones(1),m,n,8*m+8)
    direct=np.eye(m+1)[:,1:25]
    slopes=np.einsum('mj,mjh->mh',e.dr[:,0,:],V)+e.lift[:,1,0,None]*direct
    seconds=np.einsum('mj,mjh->mh',e.drr[:,0,:],V)+e.lift[:,2,0,None]*direct
    # The centered witness applies the full nonlinear Galerkin residual, whose dependence on the trial is quadratic.
    rng=np.random.default_rng(17);v=rng.normal(size=24);v/=np.linalg.norm(v);eps=1e-7
    vv=np.einsum('mjh,h->mj',V,v);dh=direct@v
    plus=d.residual(b+eps*vv,H+eps*dh)[0];minus=d.residual(b-eps*vv,H-eps*dh)[0]
    diff=np.max(abs(plus-minus))/(2*eps*np.max(abs(B@v)))
    return dict(rows=['mean',*range(2,2*m+1,2)],input_modes=list(range(2,49,2)),slope=slopes.tolist(),second=seconds.tolist(),
        implicit_system_relative_residual=relative,symmetric_full_map_relative=float(diff),projected_residual=float(abs(res).max()))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['field','port','out']:p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    with np.load(args.field) as z:
        b=z['b'];H=z['H'];assert z['metric'].item()==METRIC and z['scale'].item()==1.
        cut=z['cut'].item()
    meta=json.loads((args.port/'port.json').read_text());assert meta['cartesian_sha256']==cut
    dn=implicit(b,H);write(args.out/'nonlinear-DN.json',dn)
    parts=[];prev=None
    for nr,na in [(257,384),(513,768),(1025,768)]:
        summary,ring,field=cartesian(b,H,nr,na);parts.append(summary)
        if prev is not None:
            ratio1=(nr-1)//(prev.shape[0]-1);ratio2=na//prev.shape[1]
            summary['max_independent_position_difference']=float(np.max(np.linalg.norm(field[::ratio1,::ratio2]-prev,axis=2)))
        prev=field;np.savez_compressed(args.out/'disk-cartesian.npz',X=field,r=np.linspace(0,R,nr),theta=ring['theta'])
    np.savez_compressed(args.out/'ring-cartesian.npz',**ring)
    with np.load(args.port/'cut-cartesian.npz') as p:
        phase=np.exp(1j*2*np.pi*np.arange(768)/768)
        def resample(q):return np.fft.irfft(np.fft.rfft(q,axis=0)[:385],n=768,axis=0)*(768/4096)
        X=resample(p['X']);Z=ring['X'].copy();Z[:,2]*=-1
        xc=X-X.mean(axis=0);zc=Z-Z.mean(axis=0)
        # Best orthogonal horizontal alignment of the two physical cuts after their signed height conventions.
        U,S,V=np.linalg.svd(zc[:,:2].T@xc[:,:2]);Q=U@V
        Z[:,:2]=zc[:,:2]@Q+X[:,:2].mean(axis=0);Z[:,2]+=X[:,2].mean()-Z[:,2].mean()
        gaps={'X':float(np.max(np.linalg.norm(Z-X,axis=1)))}
        for k in ['Xr','Xt','Xrr','Xrt','Xtt']:
            actual=resample(p[k]);test=ring[k].copy();test[:,2]*=-1;test[:,:2]=test[:,:2]@Q
            gaps[k]=float(np.max(np.linalg.norm(actual-test,axis=1)))
    ret=dict(metric_sha256=METRIC,cut_sha256=cut,field_sha256=digest(args.field),samplings=parts,
        disk_sha256=digest(args.out/'disk-cartesian.npz'),ring_sha256=digest(args.out/'ring-cartesian.npz'),
        nonlinear_DN_sha256=digest(args.out/'nonlinear-DN.json'),DN_residual=dn['implicit_system_relative_residual'],
        DN_symmetric_test=dn['symmetric_full_map_relative'],unjoined_actual_rim_gaps=gaps)
    write(args.out/'return.json',ret);print(json.dumps(ret),flush=True)
if __name__=='__main__':main()
