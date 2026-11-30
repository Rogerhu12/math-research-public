"""Reconstruct the actual nonzero M3 joint design as a finite C2 two-cap sphere."""
import argparse
import json
import math
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist

import reach10_m3_native_dn as dn
from reach10_m3_disk_joint import SCRIPTS
from reach10_m3_join_disk import control,series,values
from resume_f9f458c8_newton import make_model
from audit_full_relative_metric import load_physical


def prefix_arrays(model,sol,radial,n=768):
    flow=model.flow(sol.p[0])
    # Preserve every piece boundary, including the short flat ramp shoulders.
    # Split each genuine physical interval evenly; no nearly coincident knot is added.
    cuts=np.unique(np.r_[sol.x[0],flow.breaks,sol.x[-1]])
    cuts=cuts[(cuts>=sol.x[0])&(cuts<=sol.x[-1])]
    tol=1e-13
    cuts=np.r_[cuts[:-1][np.diff(cuts)>tol],cuts[-1]]
    nominal=sol.x[-1]/radial
    parts=[np.linspace(a,b,max(1,int(np.ceil((b-a)/nominal)))+1)[:-1] for a,b in zip(cuts[:-1],cuts[1:])]
    knots=np.r_[np.concatenate(parts),cuts[-1]]
    psi=2*np.pi*np.arange(n)/n
    B,B1,B2=flow.basis(n);_,M1,M2=flow.basis(1168)
    C=np.empty((3,len(knots),161,3),complex);means=np.empty((len(knots),2))
    for first in range(0,len(knots),6):
        sl=slice(first,first+6);s=knots[sl];Y,Yp,Ypp=(sol.sol(s,order) for order in range(3))
        fr,sp,dW=flow.velocity_s(s,Y,Yp,B1,B2);g=fr['geo'];m,_,mp=flow.velocity_s(s,Y,Yp,M1,M2)
        means[sl]=np.stack([np.mean(m['V'][:,:,2],axis=1),np.mean(mp[:,:,2],axis=1)],axis=1)
        X=g['pos']+model.q*flow.values(Y,B)
        Xs=g['s1']+model.q*flow.values(Yp,B);Xs[:,:,2]+=means[sl,0,None]
        Xss=g['s2']+model.q*flow.values(Ypp,B);Xss[:,:,2]+=means[sl,1,None]
        v=g['v'][:,:,None]
        data=np.concatenate((X,Xs-v*fr['d'],
            Xss-2*v*sp+v*v*fr['dd']+(v*g['vp'][:,:,None]-g['vs'][:,:,None])*fr['d']),axis=2)
        for j,theta in enumerate(g['theta']):
            interp=make_interp_spline(np.r_[theta,2*np.pi],np.vstack((data[j],data[j,0])),
                                     k=7,bc_type='periodic',axis=0)
            q=interp(psi).reshape(n,3,3).transpose(1,0,2)
            C[:,first+j]=series(q)
    # Integrate the vertical finite mean using the exact integral of its cubic Hermite data.
    h=np.diff(knots);height=np.r_[0.,np.cumsum(h*((means[:-1,0]+means[1:,0])/2+
                                                         h*(means[:-1,1]-means[1:,1])/12))]
    C[0,:,0,2]+=height
    return flow,knots,C,height[-1]


def bern_poly(c,u):
    return sum(math.comb(len(c)-1,j)*u**j*(1-u)**(len(c)-1-j)*v for j,v in enumerate(c))


def sample(data,i,u,N):
    r,pos,d1,d2=data;h=r[i+1]-r[i];c=control(pos,d1,d2,i,h)
    d=np.diff(c,axis=0)*5/h;dd=np.diff(d,axis=0)*4/h
    a=bern_poly(c,u);b=bern_poly(d,u);c2=bern_poly(dd,u)
    return values(a,N),values(b,N),values(a,N,1),values(c2,N),values(b,N,1),values(a,N,2)


def audit(data,metric,N,pole_xy,orientation):
    r=data[0];sup=0.;curve=0.;worst=None;worst_metric=None;minct=1.;azmin=np.inf;zmin=np.inf
    for i in range(len(r)-1):
        for u in (.1127016653792583,.5,.8872983346207417):
            x=(1-u)*r[i]+u*r[i+1];E,radius=metric(x)
            xyz,p,t,pp,pt,tt=sample(data,i,u,N)
            ax=xyz[:,0]-pole_xy[0];ay=xyz[:,1]-pole_xy[1]
            at=ax*t[:,1]-ay*t[:,0];ar=ax*p[:,1]-ay*p[:,0]
            azmin=min(azmin,float(np.min(at/radius**2)))
            z_fixed=orientation*(p[:,2]-ar*t[:,2]/at)
            zmin=min(zmin,float(z_fixed.min()))
            p=p/np.sqrt(E);t=t/radius
            norm=lambda a,b:np.sum(a*b,axis=1)
            e=norm(p,p);f=norm(p,t);g=norm(t,t);det=e*g-f*f
            err=(abs(e+g-2)+np.hypot(e-g,2*f))/2
            n=np.cross(p,t);n/=np.sqrt(det)[:,None]
            L=norm(pp,n)/E;M=norm(pt,n)/(np.sqrt(E)*radius);Q=norm(tt,n)/radius**2
            trace=(L*g+Q*e-2*M*f)/det;kg=(L*Q-M*M)/det
            k=(abs(trace)+np.sqrt(np.maximum(0,trace*trace-4*kg)))/2
            if abs(err).max()>sup:sup=float(abs(err).max());worst_metric=[i,float(x),int(np.argmax(err))]
            if k.max()>curve:curve=float(k.max());worst=[i,float(x),int(np.argmax(k))]
            minct=min(minct,float(det.min()))
    return dict(relative_metric=sup,max_principal_curvature=curve,worst_curvature=worst,
                worst_metric=worst_metric,min_normalized_metric_det=minct,min_horizontal_angular_area_over_radius2=azmin,
                min_oriented_height_speed_at_fixed_azimuth=zmin,angles=N,radial_samples=3*(len(r)-1))


def disk_metric(r):
    x=r/.3;w=.04*x*(15-24*x*x+10*x**4)
    return 1+w*w,r


def rings(data,coords,N):
    knots=data[0];result=[]
    for x in coords:
        i=np.clip(np.searchsorted(knots,x)-1,0,len(knots)-2);h=knots[i+1]-knots[i]
        c=control(*data[1:],i,h);result.append(values(bern_poly(c,(x-knots[i])/h),N))
    return np.stack(result)


def mesh(prefix,cap,filename):
    N=144
    upper=np.concatenate((rings(prefix,np.linspace(0,prefix[0][-1],137),N),
                          rings(cap,np.linspace(.3,0.,73)[1:-1],N)))
    mirror=np.array([1.,1.,-1.])
    top=rings(cap,[0.],N)[0,0];allrings=np.concatenate((upper[-1:0:-1]*mirror,upper))
    vertices=np.vstack((top*mirror,allrings.reshape(-1,3),top));faces=[];last=len(vertices)-1
    for j in range(N):
        jp=(j+1)%N;faces.append([0,1+jp,1+j])
        for i in range(len(allrings)-1):
            p=1+i*N;faces.extend(([p+j,p+jp,p+N+j],[p+jp,p+N+jp,p+N+j]))
        p=1+(len(allrings)-1)*N;faces.append([last,p+j,p+jp])
    faces=np.asarray(faces,dtype=np.int32);edges=np.sort(np.concatenate((faces[:,:2],faces[:,1:],faces[:,[2,0]])),axis=1)
    e,multiplicity=np.unique(edges,axis=0,return_counts=True)
    if np.any(multiplicity!=2) or len(vertices)-len(e)+len(faces)!=2:raise ValueError('Mesh is not a closed sphere')
    np.savez_compressed(filename,vertices=vertices,faces=faces)
    hull=vertices[ConvexHull(vertices).vertices];diam=0.
    for start in range(0,len(hull),90):diam=max(diam,float(cdist(hull[start:start+90],hull).max()))
    return dict(vertices=len(vertices),triangles=len(faces),Euler=2,edges_two_incident=True,
        sample_hull_diameter=diam,sample_origin_ball_diameter=float(2*np.linalg.norm(vertices,axis=1).max()),
        bytes=filename.stat().st_size,sha256=dn.hashfile(filename))


def main(a):
    joint=dn.unique(a.joint,'run.json').parent;rec=dn.read(joint/'run.json');jr=dn.read(joint/'return.json')
    capfile=dn.unique(a.cap,'polar-quintic.npz')
    if (dn.hashfile(capfile)!='f7821d3f9bdac0f47d597d3772c372aaf6a170c497b5a11f674d233e1682d485'
            or not jr['finite_prefix_and_disk_BC_pass'] or jr['G']!=.0023908762500000004
            or dn.hashfile(joint/'physical.npz')!='799e7ba310da6457f76121a2322c8dbb0e0c994474b9b5ca12219c832a2c13c9'
            or any(dn.hashfile(joint/k)!=v for k,v in jr['sha256'].items())):
        raise ValueError('Different actual prefix or C2 regular disk')
    src=a.physics
    cfg={'source-topic':src/'multistage-source',
         'short-bridge':src/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
         'profile':joint/'reach10-m3-profile.json','port':joint/'regular-port.json','chart':joint/'resonant-reference-chart.json',
         'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json'}
    opt=[v for k,x in cfg.items() for v in ('--'+k,str(x))];cmd=rec['command']
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):
        opt+=['--'+k,cmd[cmd.index('--'+k)+1]]
    model=make_model(opt);sol=load_physical(joint/'physical.npz');model.initial(sol.p)

    flow,s,C,z0=prefix_arrays(model,sol,a.radial)
    with np.load(capfile) as f:cap=(f['r'].copy(),*[f[k].copy() for k in ('position','first','second')])
    cap[1][:,0,2]+=z0
    F,Fs,Fss=C
    equator=[float(abs(F[0,:,2]).sum()),float(abs(Fs[0,:,:2]).sum()),float(abs(Fss[0,:,2]).sum())]
    F[0,:,2]=0;Fs[0,:,:2]=0;Fss[0,:,2]=0
    # Match the very same endpoint coefficient functions. Continue inward using
    # meridian arclength in the cap, dr/ds=-1/sqrt(E), d2r/ds2=-Ep/(2E^2).
    jets=rec['tail_seam']['tail_jets'];E=jets['E'];rs=-1/np.sqrt(E);rss=-jets['Ep']/(2*E*E)
    rim_target=[cap[1][-1],cap[2][-1]*rs,cap[3][-1]*rs*rs+cap[2][-1]*rss]
    rim=[float(abs(col[-1]-t).sum()) for col,t in zip(C,rim_target)]
    for col,t in zip(C,rim_target):col[-1]=t
    pre=(s,F,Fs,Fss);a.out.mkdir();field=a.out/'prefix-cartesian-quintic.npz'
    np.savez_compressed(field,s=s,position=F,first=Fs,second=Fss,cap_vertical_translation=z0)
    mesh_report=mesh(pre,cap,a.out/'closed-threefold-G5.npz')
    print(json.dumps(dict(event='closed_mesh',mesh=mesh_report)),flush=True)
    pole=cap[1][0,0,:2].real
    p=audit(pre,lambda x:(1.,float(flow.profile(np.array([x]))[0][0])),384,pole,1);d=audit(cap,disk_metric,384,pole,-1)
    result=dict(G=jr['G'],delta=jr['frozen_profile']['delta'],cap=dn.hashfile(capfile),prefix=sol.source_sha256,
        whole_prefix_field_sha256=dn.hashfile(field),prefix_nodes=len(s),metric_breaks=flow.breaks.tolist(),equatorial_parity_adjustments=equator,
        rim_arclength_adjustments=rim,cap_vertical_translation=z0,prefix_metric=p,disk_metric=d,mesh=mesh_report,
        exact_finite_C2_conditions='Common trigonometric rim value and first two radial jets, fixed reflection parity at the equator, smooth Cartesian two-jet at either pole.',
        fixed_open_marker=False,continuous_noncongruent_family=False,reach_lower_bound_certified=False,
        scope='A single finite closed parametrized sphere; sampled immersivity, metric and principal curvature.')
    dn.dump(a.out/'return.json',result);print(json.dumps(result),flush=True)
    if min(p['min_normalized_metric_det'],d['min_normalized_metric_det'])<=0 or mesh_report['bytes']>=5_000_000:
        raise RuntimeError('Finite closed mesh/immersion gate failed')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('joint','cap','physics','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--radial',type=int,default=2048)
    main(p.parse_args())
