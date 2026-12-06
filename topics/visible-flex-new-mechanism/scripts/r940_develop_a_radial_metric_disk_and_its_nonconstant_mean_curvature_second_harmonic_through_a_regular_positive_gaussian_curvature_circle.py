"""Actual two-harmonic Gauss-Codazzi disks through a circle of positive curvature.

All outputs use unscaled radial arclength, a north pole at the origin and the
positive vertical pole normal. Angles increase from +x towards +y.
"""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

def structure(C,d,c0,smax):
    v0=c0*c0-C*C
    eps=1e-7
    def value(s,y):
        P,p,c=y
        w=1/np.sqrt(1-d*P*P)
        return [p,P*(c*c-C*C*w**4),2*c*(w-p)/P]
    initial=[eps+v0*eps**3/6,1+v0*eps**2/2,c0*(1+(d-v0)*eps**2/2)]
    sol=solve_ivp(value,(eps,smax),initial,dense_output=True,rtol=2.4e-13,atol=6e-15,
                  method='DOP853',max_step=smax/80)
    if not sol.success:
        raise ArithmeticError(sol.message)
    def radial(s):
        s=np.asarray(s)
        y=sol.sol(np.maximum(s,eps))
        orig=s<eps
        values=(s+v0*s**3/6,1+v0*s**2/2,c0*(1+(d-v0)*s**2/2))
        P,p,c=[np.where(orig,values[k],y[k]) for k in range(3)]
        w=(1-d*P*P)**-.5
        K=C*C*w**4-c*c
        B=np.maximum(abs(C)*w**3+w*c,abs(C)*w+c/w)
        return P,p,c,w,K,B
    return radial

def cross(v):
    a=np.zeros(v.shape[:-1]+(3,3))
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        a[...,i,j]=-v[...,k];a[...,j,i]=v[...,k]
    return a

def field(C,d,c0,sgrid,u):
    sgrid=np.asarray(sgrid);u=np.asarray(u)
    rad=structure(C,d,c0,sgrid[-1])
    angle=np.array([u*0,u*0,u]).T
    E=Rotation.from_rotvec(angle).as_matrix();X=np.zeros((len(u),3))
    cos=np.cos(2*u);sin=np.sin(2*u)
    xyz=[];axes=[];coeff=[]
    for i,s in enumerate(sgrid):
        P,p,c,w,K,B=rad(s)
        n=C*w**3-w*c*cos;m=c*sin;k=C*w+c*cos/w
        xyz.append(X.copy());axes.append(E.copy());coeff.append(np.stack([n,m,k],axis=-1))
        if i+1==len(sgrid):break
        h=sgrid[i+1]-s
        pm,dm,cm,wm,km,bm=rad(s+h/2)
        mid=np.c_[cm*sin,-(C*wm**3-wm*cm*cos),np.zeros(len(u))]
        half=E@Rotation.from_rotvec(h*mid*.5).as_matrix()
        X+=h*half[:,:,0]
        E=E@Rotation.from_rotvec(h*mid).as_matrix()
    E=np.stack(axes);X=np.stack(xyz);S=np.stack(coeff)
    P,p,c,w,K,B=rad(sgrid);e=E[...,0];t=E[...,1];N=E[...,2]
    n,m,k=np.moveaxis(S,-1,0)
    sz=lambda a:a[:,None]
    omega=np.stack([sz(P)*k,-sz(P)*m,np.broadcast_to(sz(p),m.shape)],axis=-1)
    omega1=np.stack([-2*sz(P*c/w)*sin,-2*sz(P*c)*cos,np.zeros(m.shape)],axis=-1)
    omega2=np.stack([-4*sz(P*c/w)*cos,4*sz(P*c)*sin,np.zeros(m.shape)],axis=-1)
    W,W1,W2=map(cross,(omega,omega1,omega2))
    E1=E@W
    E2=E@(W@W+W1)
    E3=E@(W@W@W+2*W@W1+W1@W+W2)
    # These are derivatives in actual radial arclength and physical polar label.
    seis=np.stack([X,e,sz(P)[...,None]*t,n[...,None]*N,E1[...,0],sz(P)[...,None]*E1[...,1]],axis=1)
    return dict(s=sgrid,u=u,P=P,Ps=p,c=c,w=w,K=K,curvature_bound=B,S=S,frame=E,
                six=seis,Fu3=sz(P)[...,None]*E2[...,1],Nu=E1[...,2],Nuu=E2[...,2],Nuuu=E3[...,2])

def self_ball_and_phase(a,delta):
    s=a['s'];u=a['u'];ns=len(s);nu=len(u)
    B=float(a['curvature_bound'].max());r=delta/B
    xi=a['six'][:,0];ni=a['frame'][...,2]
    pos=np.concatenate([xi[:1,:1].reshape(1,3),xi[1:].reshape(-1,3)])
    nor=np.concatenate([ni[:1,:1].reshape(1,3),ni[1:].reshape(-1,3)])
    X=cKDTree(pos)
    vals=[float(X.query(pos+sg*r*nor)[0].min()-r) for sg in (-1,1)]
    opposite=float(cKDTree(pos-r*nor).query(pos+r*nor)[0].min()-2*r)
    # A maximal and minimal chord over all angular origins belong to the same
    # pair of material points at two phase values. Half-turn symmetry permits
    # either ordering to be represented in the allowed quarter-turn interval.
    worst=-1e9; witness=None
    ids=np.unique(np.round(np.linspace(0,ns-1,17)).astype(int))
    for i in ids:
        for j in ids[ids>=i]:
            for h in range(nu//2+1):
                ds=np.linalg.norm(xi[i]-np.roll(xi[j],-h,axis=0),axis=1)
                k=np.argmin(ds);l=np.argmax(ds)
                if ds[k]>=2*r or ds[k]<1e-7:continue
                excess=ds[l]-2*r*np.arcsin(ds[k]/(2*r))
                if excess>worst:
                    worst=float(excess);witness=[int(i),int(j),int(h),int(k),int(l),float(ds[k]),float(ds[l])]
    return dict(radius=r,scale_for_unit_radius=1/r,ordinary=vals,opposite=opposite,
                worst_short_chord=worst,witness=witness)

def main(cfg,destination):
    folder=Path(destination);folder.mkdir(exist_ok=True,parents=True)
    specs=json.loads(Path(cfg).read_text())
    for code,C,d,end in specs['inputs']:
        radial=structure(C,d,1.,end)
        from scipy.optimize import brentq
        turn=brentq(lambda s:float(radial(s)[4]),0,end,xtol=5e-15)
        tgrid=np.unique(np.r_[np.linspace(0,end,385),
                               turn*np.array([.97,1.0]),turn+.46*(end-turn),end])
        ug=np.arange(192)*2*np.pi/192
        # Use substeps in the radial development, then retain the actual named panels.
        fine=np.unique(np.r_[np.linspace(0,end,1537),tgrid])
        N=len(fine)
        # Work in angular slabs to bound peak storage for the full three angle derivatives.
        chunks=[]
        keep=np.searchsorted(fine,tgrid)
        for inds in np.array_split(np.arange(len(ug)),12):
            part=field(C,d,1.,fine,ug[inds])
            chunks.append({k:v[keep] for k,v in part.items()
                           if k in ('S','frame','six','Fu3','Nu','Nuu','Nuuu')})
        geometry={k:np.concatenate([v[k] for v in chunks],axis=(2 if k=='six' else 1))
                  for k in chunks[0]}
        P,p,c,w,K,B=radial(tgrid)
        geometry.update(s=tgrid,u=ug,P=P,Ps=p,c=c,w=w,K=K,curvature_bound=B)
        # Independently compare all radial/angle labels using half as many local steps.
        audits=np.unique(np.round(np.linspace(0,len(tgrid)-1,24)).astype(int))
        coarse=np.unique(np.r_[np.linspace(0,end,769),tgrid[audits]])
        cmp=field(C,d,1.,coarse,ug[::12])
        jj=np.searchsorted(coarse,tgrid[audits])
        diff=float(np.max(np.linalg.norm(cmp['six'][jj,0]-geometry['six'][audits,0,::12],axis=-1)))
        dn=float(np.max(np.linalg.norm(cmp['frame'][jj,...,2]-geometry['frame'][audits,::12,...,2],axis=-1)))
        cut=np.array([np.argmin(abs(tgrid-u)) for u in [turn*.97,turn,turn+.46*(end-turn),end]])
        # No finite differences in u enter the exported jets. Check with an independent
        # periodic spectral differentiation of the actual integrated positions and normals.
        freq=np.fft.fftfreq(len(ug),1/len(ug))
        au=lambda x:np.fft.ifft(np.fft.fft(x,axis=1)*1j*freq[None,:,None],axis=1).real
        fu_error=np.max(np.linalg.norm(au(geometry['six'][cut,0])-geometry['six'][cut,2],axis=-1))
        N3_error=np.max(np.linalg.norm(au(geometry['Nuu'][cut])-geometry['Nuuu'][cut],axis=-1))
        if max(diff,dn,fu_error,N3_error)>8e-5:raise ArithmeticError(('development check',diff,dn,fu_error,N3_error))
        np.savez_compressed(folder/(code+'-disk-and-jets.npz'),**geometry,C=C,d=d,c0=1.,turn=turn,selected_circles=cut)
        for j,ix in enumerate(cut):
            np.savez_compressed(folder/(code+f'-circle-{j}.npz'),**{k:(v if k=='u' else v[ix]) for k,v in geometry.items()},
                                C=C,d=d,c0=1.,turn=turn)
        mids=geometry['six'][-1,0,[0,len(ug)//4]]
        ball=self_ball_and_phase(geometry,specs['curvature_fraction'])
        principal_ratio=abs(mids[0,2]-mids[1,2])/ball['radius']
        record=dict(code=code,C=C,d=d,end=end,turn=turn,Krim=K[-1],Bmax=max(B),principal_points=mids.tolist(),
                   scaled_height_swap=principal_ratio,angular_Fu_error=float(fu_error),
                   angular_N3_error=float(N3_error),radial_xyz_refinement=diff,radial_N_refinement=dn,
                   pole_normal_z=geometry['frame'][-1,...,2][:,2].min(),self=ball,
                   remarks='Unscaled immersion. Selected circles are just inside K=0, K=0, beyond K=0 and the outer rim.')
        print('NEW_REAL_VARIABLE_MEAN_DISK',json.dumps(record,allow_nan=False),flush=True)
        (folder/(code+'-record.json')).write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    main(*sys.argv[1:])
