"""Differentiate the full exponential pullback metric, exit lengths and edge angles using the forced Jacobi equation."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.linalg import solve as solve_spd

from joined_material import member
from geodesic_step import Changed,sphere_controls,physical_report


def sample_view(W,fields,levels):
    s=fields['geodesic_state'];n=s.shape[1];R=fields['r'];w=fields['angle']
    js=np.empty((len(levels),n));jps=js.copy()
    for i in range(n):
        js[:,i]=np.interp(levels,s[:,i,2],s[:,i,3])
        jps[:,i]=np.interp(levels,s[:,i,2],s[:,i,4])
    ph=s[-1,:,0]-w;ph-=ph.mean()
    return dict(d=2*np.log(js/W.target_j(levels)[:,None]),j=js,jp=jps,
                L=s[-1,:,2]/W.target_length-1,phase=ph)


def local(W,r,s):
    u,angle=s[:,:2].T
    R,H,RR,RH,HH=W.jets(r,u)
    ca=np.cos(angle-u);sa=np.sin(angle-u);T=ca[:,None]*R+sa[:,None]*H
    speed=np.linalg.norm(T,axis=1);T/=speed[:,None]
    N=np.cross(R,H);N/=np.linalg.norm(N,axis=1)[:,None];S=np.cross(N,T)
    t0=ca/speed;t1=sa/speed
    g00=(R*R).sum(1);g11=(H*H).sum(1);g01=(R*H).sum(1);den=g00*g11-g01*g01
    def coeff(v):
        a=(v*R).sum(1);b=(v*H).sum(1)
        return (g11*a-g01*b)/den,(g00*b-g01*a)/den
    v0,v1=coeff(S)
    D=t0[:,None]**2*RR+2*(t0*t1)[:,None]*RH+t1[:,None]**2*HH
    c0,c1=coeff(D);II=(N*D).sum(1)
    K=((N*RR).sum(1)*(N*HH).sum(1)-(N*RH).sum(1)**2)/den
    _,d0,d1,d00,d01,d11=W.design(r,u)
    zt=t0[:,None]*d0+t1[:,None]*d1
    zs=v0[:,None]*d0+v1[:,None]*d1
    z2=t0[:,None]**2*d00+2*(t0*t1)[:,None]*d01+t1[:,None]**2*d11-c0[:,None]*d0-c1[:,None]*d1
    m=len(u)
    axial=-(zt[:,:,None]*T[:,None,:]).reshape(m,-1)
    transverse=-(z2[:,:,None]*S[:,None,:]+(II[:,None]*zs)[:,:,None]*N[:,None,:]).reshape(m,-1)
    hss=(zs[:,:,None]*S[:,None,:]).reshape(m,-1)
    return axial,transverse,hss,K[:,None],v0/t0,(v1-v0*t1/t0)/r


def tangent(W,fields,levels):
    arr=fields['geodesic_state'];radii=fields['r'];n=arr.shape[1];nv=W.count*3
    r0=.8e-4*512/768;u=fields['angle']
    initial_l=r0*np.linalg.norm(W.jets(r0,u)[0],axis=1)
    init=np.stack([u,u,initial_l,initial_l,np.ones(n)],axis=1)
    st=init
    old=local(W,r0,st)
    a=np.zeros((n,nv));b=a.copy();bp=a.copy()
    an=np.zeros((len(levels),n,nv));bn=an.copy();hn=an.copy();ok=np.zeros((len(levels),n),bool)
    for r,new in zip(radii,arr):
        current=local(W,r,new)
        h=(new[:,2]-st[:,2])[:,None]
        aa=a+h*(old[0]+current[0])/2
        bb=((1-h*h*old[3]/4)*b+h*bp+h*h*(old[1]+current[1])/4)/(1+h*h*current[3]/4)
        bpp=bp+h*(old[1]+current[1]-old[3]*b-current[3]*bb)/2
        valid=(st[None,:,2] < levels[:,None]) & (new[None,:,2]>=levels[:,None])
        ii,jj=np.nonzero(valid)
        if len(ii):
            f=((levels[ii]-st[jj,2])/h[jj,0])[:,None]
            an[ii,jj]=(1-f)*a[jj]+f*aa[jj];bn[ii,jj]=(1-f)*b[jj]+f*bb[jj]
            hn[ii,jj]=(1-f)*old[2][jj]+f*current[2][jj];ok[ii,jj]=True
        a,b,bp,st,old=aa,bb,bpp,new,current
    if not ok.all():raise ArithmeticError('a common Jacobi evaluation radius left the actual disk')
    base=sample_view(W,fields,levels)
    # This Fourier derivative uses a fixed intrinsic arclength level on every ray.
    freq=np.fft.rfftfreq(n,1/n)
    db=np.fft.irfft(1j*freq[None,:,None]*np.fft.rfft(bn,axis=1),n=n,axis=1)
    dj=2*(hn+(db+an*base['jp'][:,:,None])/base['j'][:,:,None])
    dl=(-a-old[4][:,None]*b)/W.target_length
    phase=old[5][:,None]*b
    return base,dict(d=dj,L=dl,phase=phase-phase.mean(axis=0))


def rms(v):
    return float(np.mean(v*v)**.5)


def stats(v):
    return {k:[rms(v[k]),float(abs(v[k]).max())] for k in ('d','L','phase')}


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    folder=root/str(cfg['parent_archive'])
    with np.load(member(folder,cfg['parent_member'])) as z:data={k:z[k] for k in z}
    with np.load(member(folder,'new-physical-disk-complete-geodesic-jacobi-fields.npz')) as z:field={k:z[k] for k in z}
    W=Changed(data);z0=data['new_ray_world_coefficients'].copy();W.delta=z0.copy()
    levels=W.target_length*np.r_[np.linspace(.055,.84,17),.88,.90,.92,.94,.95]
    base,J=tangent(W,field,levels);orig=physical_report(W,data,256);A,v,sc=sphere_controls(W,data)
    print('COMPLETE_CURRENT_JACOBI_RIM_AND_WORLD_BASE',json.dumps(dict(values=stats(base),original=orig,coefficients=len(sc))),flush=True)
    direction=np.random.default_rng(1349).standard_normal(len(sc))*sc
    direction/=np.linalg.norm(direction)
    diff=[]
    for a in (.0003,-.0003):
        W.delta=z0+a*direction.reshape(-1,3)
        _,fs=W.trace(192,768);diff.append(sample_view(W,fs,levels))
    W.delta=z0.copy()
    for k in ('d','L','phase'):
        fd=(diff[0][k]-diff[1][k])/.0006
        dp=J[k]@direction
        print('FORCED_JACOBI_INDEPENDENT_TWO_SIDED_FULL_GEODESIC_CHECK',k,json.dumps(
            dict(derivative_rms=rms(dp),fd_rms=rms(fd),difference_rms=rms(fd-dp),maximum_difference=float(abs(fd-dp).max()))),flush=True)
    rows=J['d'].reshape(-1,len(sc));vals=base['d'].ravel()
    target=np.r_[np.arange(0,len(vals),5),np.argsort(abs(vals))[-360:]]
    trials=[];best=None
    original_score=rms(base['d'])+1.2*rms(base['phase'])+4*rms(base['L'])
    for focal in (.38,1.1):
        ms=[];rhs=[]
        for m,e,weight in ((rows[target],vals[target],1.),(J['L'],base['L'],4.),(J['phase'],base['phase'],1.2),
                           (A['k'],v['k'],focal),(A['g'],v['g'],.25)):
            w=weight/np.sqrt(len(e));ms.append(w*m*sc);rhs.extend(w*e)
        M=np.vstack(ms);d=(sc*solve_spd(M.T@M+3.e-7*np.eye(len(sc)),-M.T@rhs,assume_a='pos')).reshape(-1,3)
        for a in (.5,.25,.125,.0625):
            W.delta=z0+a*d
            ph=physical_report(W,data,256)
            if ph['area_min']<.2 or ph['twice_radius']>9.66:continue
            rep,f=W.trace(96,384)
            if rep['complete']!=96 or rep['ray_lengths'][0]<=levels[-1]:continue
            z=sample_view(W,f,levels);report=stats(z)
            score=rms(z['d'])+1.2*rms(z['phase'])+4*rms(z['L'])
            info=dict(focal_weight=focal,factor=a,world=ph,values=report,
                      full_geodesic_chart_peak=rep['maximum_interior_relative_log'],
                      full_exit_lengths=rep['ray_lengths'],total=score)
            trials.append(info)
            if score<original_score and ph['curvature']<orig['curvature'] and rep['maximum_interior_relative_log']<.7310304:
                scalar=score/original_score+.5*ph['curvature']/orig['curvature']
                if best is None or scalar<best[0]:best=(scalar,W.delta.copy(),info)
    print('GENUINE_NONLINEAR_PULLBACK_AND_PRINCIPAL_CURVATURE_TRIALS',json.dumps(trials),flush=True)
    if best is not None:
        W.delta=best[1];ph=physical_report(W,data,4096);rep,fs=W.trace(192,768)
        print('SECOND_COMPLETE_RAY_FIELD_PHYSICAL_STEP',json.dumps(dict(full=ph,rays=rep,values=stats(sample_view(W,fs,levels)),selected=best[2])),flush=True)
        data['new_ray_world_coefficients']=W.delta
        np.savez_compressed(out/'new-physical-disk-from-all-rim-distance-and-focal-loads.npz',**data)
        np.savez_compressed(out/'new-physical-disk-complete-geodesic-jacobi-fields.npz',**fs)
    else:print('NO_COMMON_PHYSICAL_AND_GEODESIC_GAIN_ON_THE_TESTED_DIRECTIONS',flush=True)
    (out/'full-azimuth-and-interior-Jacobi-field-shape-step.json').write_text(json.dumps(trials))


if __name__=='__main__':
    main()
