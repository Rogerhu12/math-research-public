"""Evaluate both complete marked halves and every ordered nodal tangent ball in the actual phase flow."""
import numpy as np
from scipy.spatial import cKDTree
from r859_material_two_jets_with_variations import lift,variable
from r912_displaced_circular_meridian_and_folded_sheet import RIM,TOP,HARD
from r912_entire_displaced_and_folded_closed_shell_observations import MARKS
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import (
    IDENT,natural,cap_bend,mixed_support,waist_angle,A,C,R,ETA)
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push,run_phases

REFLECT=np.asarray([1.,1.,-1.])
TAU=.09005


def hard_cap(sign,n,angles):
    # A Cartesian grip including all four distinct marked neighborhoods and physical centers.
    rings=np.linspace(0.,HARD,n+1)[1:]
    rr,aa=np.meshgrid(rings,angles,indexing='ij')
    xy=[np.zeros((1,2)),np.stack([rr*np.cos(aa),rr*np.sin(aa)],axis=-1).reshape(-1,2)]
    for a,b,index in MARKS:
        if (index==4)!=(sign<0):continue
        xy.append(np.asarray([[a,b]]))
        for radius in (.001,.002):xy.append(np.column_stack([a+radius*np.cos(angles),b+radius*np.sin(angles)]))
    xy=np.unique(np.round(np.concatenate(xy),15),axis=0)
    x,y=xy.T;value=np.zeros_like(x);grad=np.zeros((len(x),2));hess=np.zeros((len(x),2,2))
    for a,b,index in MARKS:
        if (index==4)!=(sign<0):continue
        delta=xy-np.asarray([a,b]);v=np.maximum(1-np.sum(delta*delta,axis=1)/.002**2,0.)
        dv=-2*delta/.002**2;k=2+index/8
        value+=1.e-15*v**k;grad+=1.e-15*k*v[:,None]**(k-1)*dv
        hess+=1.e-15*k*((k-1)*v[:,None,None]**(k-2)*dv[:,:,None]*dv[:,None,:]
                          -2*v[:,None,None]**(k-1)*np.eye(2)/.002**2)
    Y=np.zeros((len(x),6,3));Y[:,0,:2]=xy;Y[:,0,2]=sign*(TOP+value)
    Y[:,1,0]=1.;Y[:,2,1]=1.;Y[:,1:3,2]=sign*grad
    Y[:,3:,2]=sign*np.stack([hess[:,0,0],hess[:,0,1],hess[:,1,1]],axis=1)
    return Y,sign*value


def known_fields(angles,n,beta):
    p=angles+beta
    z,pp=np.meshgrid(np.linspace(0.,.26,n+1)[:-1],p,indexing='ij')
    th=waist_angle(pp);sn,cs=th.sincos();h,hp=mixed_support(th)
    support=A+R+C*cs+ETA*h;tangent=-C*sn+ETA*hp
    G=six([support*cs-tangent*sn,support*sn+tangent*cs,variable(z,(1,0,0))],z.shape)
    # The annulus omits its two rims, supplied exactly once by the connector and grip.
    rho=np.unique(np.r_[np.linspace(HARD,RIM,n+2)[1:-1],.31,.53])[::-1]
    rr,pp=np.meshgrid(rho,p,indexing='ij')
    rad=-variable(-rr,(1,0,0));sn,cs=variable(pp,(0,1,0)).sincos()
    disk=six(cap_bend(rad*cs,rad*sn,lift(TOP)),rr.shape)
    def rotate(a):
        shape=a.shape;data=a.reshape(-1,6,3);N=len(data)
        I=np.broadcast_to(np.eye(2),(N,2,2));H=np.zeros((N,2,2,2))
        return push(data,I,H,beta).reshape(shape)
    return rotate(G),rotate(disk)


def ordered_ball_min(Y,tau):
    P=Y[:,0];cross=np.cross(Y[:,1],Y[:,2]);area=np.linalg.norm(cross,axis=1)
    if np.min(area)<=0:raise ValueError('singular complete material registration')
    N=cross/area[:,None];tree=cKDTree(P);ids=np.arange(len(P));rows=[]
    for sign in (-1,1):
        center=P+sign*tau*N;dist,selected=tree.query(center,k=2,workers=1)
        use=(selected[:,0]==ids).astype(int)
        j=selected[ids,use];v=dist[ids,use]**2-tau**2;i=int(np.argmin(v))
        rows.append(dict(sign=sign,source=i,target=int(j[i]),squared_clearance=float(v[i])))
    g=Y[:,1:3]@Y[:,1:3].swapaxes(1,2);L=np.linalg.cholesky(g)
    ii=np.sum(Y[:,3:]*N[:,None],axis=-1)
    M=np.stack([ii[:,0],ii[:,1],ii[:,1],ii[:,2]],axis=-1).reshape(-1,2,2)
    K=np.linalg.solve(L,M);K=np.linalg.solve(L,K.swapaxes(1,2)).swapaxes(1,2)
    return rows,float(tau*np.max(abs(np.linalg.eigvalsh((K+K.swapaxes(1,2))*.5))))


def antipodal_pl_lower(rings,source,grip):
    # Every triangle of two successive true ordered sampled rings lies in one
    # Cartesian bounding box; both reflected halves share x and |z|.
    q=rings
    corners=np.stack([q[:-1],q[1:],np.roll(q[:-1],-1,axis=1),np.roll(q[1:],-1,axis=1)])
    low,high=corners.min(axis=0),corners.max(axis=0)
    d=np.maximum(np.maximum(low-source,source-high),0.)
    return min(float(np.min(np.linalg.norm(d,axis=-1))),float(np.min(abs(grip[:,0,2]))))


def full_time_read(reader,q,obs,phases,steps,velocity=None):
    result=run_phases(reader,q,obs,phases,steps,velocity)
    angles=obs['angles'][:-1];n=max(4,reader.order+3)
    upper,umark=hard_cap(1,n,angles);lower,lmark=hard_cap(-1,n,angles)
    d=.07*float(np.sum(abs(q)));Dupper=2*(1.39348+.0001+.105+.000001)+2*d
    tau=max(TAU,.03*Dupper)
    pl_diameter=0.;waist=None
    for row in result['phases']:
        beta=row['beta'];G,disc=known_fields(angles,n,beta)
        center=row['physical_six'];D=disc.reshape(-1,6,3)
        # The single common waist z=0 is included only on its upper copy.
        cloud=np.concatenate([G.reshape(-1,6,3),center,D,upper,
                              G[1:].reshape(-1,6,3)*REFLECT,center*REFLECT,D*REFLECT,lower])
        row['ordered_positive_and_negative_balls'],row['curvature_times_radius']=ordered_ball_min(cloud,tau)
        pl_diameter=max(pl_diameter,2*float(np.max(np.linalg.norm(cloud[:,0],axis=-1))))
        if beta==0.:waist=G[0,0,0].copy()
        if beta==np.pi:
            edge=np.stack([HARD*np.cos(angles),HARD*np.sin(angles),np.full(len(angles),TOP)],axis=-1)
            rings=np.concatenate([G[:,:,0,:],center[:,0,:].reshape(-1,len(angles),3),
                                  disc[:,:,0,:],edge[None]])
            result['antipodal_pl_box_distance_lower']=antipodal_pl_lower(rings,waist,upper)
        row['complete_world_six']=cloud
        row['fixed_mark_height_offsets']=[umark,lmark]
        row['split_counts']=[G.size//18,len(center),len(D),len(upper),G[1:].size//18,len(center),len(D),len(lower)]
        # The entire known wings are structurally isometric in the analytic material.
        # Also measure the finite disk and waist relative forms against the same physical labels.
        G0,D0=known_fields(angles,n,0.)
        hard_eta=[]
        for ref,cur in ((G0,G),(D0,disc)):
            F=cur[...,1:3,:];F0=ref[...,1:3,:];g0=F0@F0.swapaxes(-1,-2);g=F@F.swapaxes(-1,-2)
            L=np.linalg.cholesky(g0);Z=np.linalg.solve(L,g-g0)
            Z=np.linalg.solve(L,Z.swapaxes(-1,-2)).swapaxes(-1,-2)
            hard_eta.append(float(np.max(abs(np.linalg.eigvalsh((Z+Z.swapaxes(-1,-2))*.5)))))
        row['hard_relative_metric_peaks']=hard_eta
    result['full_phase_eta']=max(max(r['eta'],*r['hard_relative_metric_peaks']) for r in result['phases'])
    result['minimum_sampled_ball_squared_clearance']=min(
        b['squared_clearance'] for r in result['phases'] for b in r['ordered_positive_and_negative_balls'])
    if 'antipodal_pl_box_distance_lower' not in result:
        raise ValueError('the entire realized antipodal phase is required')
    result['finite_pl_diameter_upper']=pl_diameter
    result['base_image_hausdorff_change_upper']=d
    result['continuous_diameter_upper']=Dupper
    result['continuous_held_witness_lower']=.904974-d
    result['tested_rolling_radius']=tau
    result['peak_sampled_principal_curvature_times_radius']=max(r['curvature_times_radius'] for r in result['phases'])
    result['world_closure_proved']=False
    return result
