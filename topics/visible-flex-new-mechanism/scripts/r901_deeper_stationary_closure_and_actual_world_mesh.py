"""R901. A radius-.068 marked 3:4 stationary taper and full physical observations."""
import numpy as np
from scipy.spatial import Delaunay,cKDTree
from r851_marked_closed_shell import marks,MARKS
from r860_full_cartesian_trial_and_material_forms import forms
from r860_marked_shell_and_world_constraints import core,ordered,diameter,triangle_distance,correction,RB,RIM,ZTOP,TAU,A,C

BOTTOM=-.96
CW=-3/5
SW=4/5
TW=float(np.arctan2(4.,-3.))
CLOSURE='R901-marked-3-to-4-taper-floor-negative-binary-.96-v1'


def profile(order,steps):
    if steps<4:raise ValueError('too few true stationary meridian nodes')
    # The two exact end roots and the whole wall are in the same world coordinates.
    a1=np.linspace(0,TW,steps+1);a2=np.linspace(TW,np.pi,steps+1)
    z0=np.array([RIM,ZTOP])
    def bend(start,stop,t):
        raw=np.column_stack((np.sin(t)-np.sin(start),np.cos(t)-np.cos(start)))
        return A*raw+C*correction(start,stop,t,order)
    c1=bend(0,TW,a1);c2=bend(TW,np.pi,a2)
    l=(ZTOP+c1[-1,1]+c2[-1,1]-BOTTOM)/SW
    if l<=0:raise ValueError('the actual stationary cone has no positive wall length')
    y=np.linspace(0,1,steps+1)[:,None]*l*np.array([CW,-SW])
    p=np.concatenate((z0+c1,z0+c1[-1]+y[1:],z0+c1[-1]+y[-1]+c2[1:]))
    p[-1,1]=BOTTOM
    th=np.r_[a1,np.full(steps,TW),a2[1:]]
    def k(t,left,right):
        f=np.sqrt(np.maximum(0.,np.sin(np.pi*(t-left)/(right-left))))
        f[(t==left)|(t==right)]=0.
        return f/(A*f+C)
    km=np.r_[k(a1,0,TW),np.zeros(steps),k(a2,TW,np.pi)[1:]]
    return dict(radial=p[:,0],height=p[:,1],nr=np.sin(th),nz=np.cos(th),
                meridian_curvature=km,circle_curvature=np.sin(th)/p[:,0],
                wall=float(l),end_quadrature_order=order)


def complete_mesh(physical,phi,trial_t,*,order,core_count,static_count,phase=0.,core_template=None):
    phi=np.asarray(phi)
    n=len(phi)
    if min(core_count,static_count)<4 or n<9 or trial_t[0]!=0 or trial_t[-1]!=1:
        raise ValueError('closed source requires the actual core and outer material interfaces')
    a=np.cos(phase);b=np.sin(phase)
    def rotated(v):
        p=v.copy();p[...,0]=a*v[...,0]-b*v[...,1];p[...,1]=b*v[...,0]+a*v[...,1]
        return p
    if core_template is None:
        base=core(phi,core_count)
    else:
        original=core_template;n_old=1+(core_count-1)*n
        if (original['phase']!=0. or phase!=0. or original['active_offset']!=n_old or
            not np.array_equal(phi,original['material_phi']) or not np.all(original['label'][:n_old]==0)):
            raise ValueError('different retained hard Enneper disk or material lattice')
        base=tuple(original[k][1:n_old].reshape((core_count-1,n)+original[k].shape[1:])
                   for k in ('points','normals','curvature'))
    surf=forms(physical,np.ones(len(trial_t)),np.ones(len(trial_t)),TAU)
    P=[np.array([[0.,0.,0.]])];N=[np.array([[0.,0.,1.]])]
    K=[np.array([2.])];labels=[np.array([0])];faces=[];last=None;total=1
    def rings(X,V,k,code):
        nonlocal last,total
        first=total
        for r,nrm,kk in zip(X,V,k,strict=True):
            row=np.arange(total,total+n);nxt=np.roll(row,-1)
            if last is None:faces.extend(zip(np.zeros(n,int),row,nxt))
            else:
                old=np.roll(last,-1)
                faces.extend(zip(last,row,nxt));faces.extend(zip(last,nxt,old))
            total+=n;last=row
            P.append(r);N.append(nrm);K.append(kk);labels.append(np.full(n,code))
        return first
    rings(rotated(base[0]),rotated(base[1]),base[2],0)
    start=rings(rotated(physical[0]),rotated(surf['n']),np.maximum(-surf['klo'],surf['khi']),1)
    prof=profile(order,static_count)
    angles=phi+phase
    ray=np.column_stack((np.cos(angles),np.sin(angles)))
    if np.max(abs(P[-1]-np.column_stack((RB*ray,np.full(n,ZTOP)))))>1e-10:
        raise ValueError('the true fixed circular seam moved')
    rr,zz=prof['radial'],prof['height']
    side=np.concatenate((rr[:,None,None]*ray[None,:,:],np.broadcast_to(zz[:,None,None],(len(rr),n,1))),axis=2)
    normal=np.concatenate((prof['nr'][:,None,None]*ray[None,:,:],np.broadcast_to(prof['nz'][:,None,None],(len(rr),n,1))),axis=2)
    k=np.maximum(abs(prof['meridian_curvature']),abs(prof['circle_curvature']))
    rings(side,normal,np.broadcast_to(k[:,None],(len(rr),n)),2)
    extra=[r*ray for r in np.linspace(0,rr[-1],max(core_count,12)+1)[1:-1]]
    extra.append(np.zeros((1,2)));hp=2*np.pi*np.arange(40)/40
    disk=np.stack((np.cos(hp),np.sin(hp)),axis=1)
    for x,y,r in MARKS:
        extra.append(np.array([[x,y]]))
        for scale in (.45,.82,1.,1.16):extra.append([x,y]+scale*r*disk)
    xy=np.unique(np.round(np.vstack(extra),14),axis=0)
    hull=np.vstack((side[-1,:,:2],xy))
    cell=Delaunay(hull).simplices.copy()
    d=hull[cell[:,1]]-hull[cell[:,0]];e=hull[cell[:,2]]-hull[cell[:,0]]
    rev=d[:,0]*e[:,1]-d[:,1]*e[:,0]>0
    cell[rev]=cell[rev,::-1]
    faces.extend(np.r_[last,np.arange(total,total+len(xy))][cell])
    h,hx,hy,hxx,hxy,hyy=marks(*xy.T)
    P.append(np.column_stack((xy,BOTTOM-h)))
    W=np.column_stack((-hx,-hy,-np.ones(len(xy))));W/=np.linalg.norm(W,axis=1)[:,None]
    N.append(W);K.append(np.maximum(abs(hxx)+abs(hxy),abs(hyy)+abs(hxy)))
    labels.append(np.where(h>0,4,3))
    return dict(points=np.concatenate(P),normals=np.concatenate(N),curvature=np.concatenate(K),
                label=np.concatenate(labels),faces=np.asarray(faces,int),profile=prof,
                active_offset=start,active_shape=[len(trial_t),len(phi)],material_t=np.asarray(trial_t),material_phi=phi,phase=phase,stationary_identity=CLOSURE)


def ordered_revolved(mesh,tau,block=256):
    P,N=mesh['points'],mesh['normals'];active=np.flatnonzero(mesh['label']==1)
    pr=mesh['profile'];rr=np.r_[RB,pr['radial']];zz=np.r_[ZTOP,pr['height']]
    hr=np.r_[0.,pr['nr']];hz=np.r_[1.,pr['nz']]
    best={}
    def remember(name,val,idx,info):
        v=float(val[idx])
        if name not in best or v<best[name]['squared_gap']:
            best[name]=dict(squared_gap=v,**info)
    for f in range(0,len(active),block):
        ids=active[f:f+block];x=P[ids];n=N[ids];rad=np.linalg.norm(x[:,:2],axis=1)
        for sg in (-1.,1.):
            ctr=x+sg*tau*n
            a=(np.linalg.norm(ctr[:,:2],axis=1)[:,None]-rr)**2+(ctr[:,2,None]-zz)**2-tau**2
            b=(rad[:,None]-np.abs(rr+sg*tau*hr))**2+(x[:,2,None]-zz-sg*tau*hz)**2-tau**2
            for lab,data in [('active_to_circle',a),('circle_to_active',b)]:
                i,j=np.unravel_index(np.argmin(data),data.shape)
                remember(lab+str(sg),data,(i,j),dict(active=int(ids[i]),circle=int(j),sign=sg))
            # Same geometry at every azimuth of the flat material annulus.
            for center,nom,z,limits,which in ((ctr,np.zeros(len(x)),ZTOP,(RB,RIM),'active_top'),
                (x,np.full(len(x),sg*tau),ZTOP,(RB,RIM),'top_active'),
                (ctr,np.zeros(len(x)),BOTTOM,(.25,pr['radial'][-1]),'active_bottom'),
                (x,np.full(len(x),-sg*tau),BOTTOM,(.25,pr['radial'][-1]),'bottom_active')):
                r=np.linalg.norm(center[:,:2],axis=1)
                delta=r-np.clip(r,*limits)
                value=delta**2+(center[:,2]-z-nom)**2-tau**2
                i=int(np.argmin(value))
                remember(which+str(sg),value,i,dict(active=int(ids[i]),sign=sg))
        # All possible azimuths of the entire central bottom region with marks.
        # This conservative distance is sufficient for both signs when positive.
        delta=np.maximum(rad-.25,0.);dz=x[:,2]-np.clip(x[:,2],BOTTOM-.000025,BOTTOM)
        value=delta**2+dz**2-4*tau*tau;i=int(np.argmin(value))
        remember('central_marked_disk_sufficient',value,i,dict(active=int(ids[i])))
    return best


def physical_read(physical,t,phi,order=32,core_count=20,static_count=18,template=None,unchanged=False):
    if template is not None and template.get('stationary_identity')!=CLOSURE:
        raise ValueError('different stationary closure in proposed geometry template')
    if template is None:
        m0=complete_mesh(physical,phi,t,order=order,core_count=core_count,static_count=static_count)
    else:
        if not (np.array_equal(t,template['material_t']) and np.array_equal(phi,template['material_phi'])):
            raise ValueError('different actual template mesh material coordinates')
        m0=template
        if not unchanged:
            m0=dict(template)
            surf=forms(physical,np.ones(len(t)),np.ones(len(t)),TAU)
            sl=slice(template['active_offset'],template['active_offset']+len(t)*len(phi))
            for k,val in [('points',physical[0]),('normals',surf['n']),
                          ('curvature',np.maximum(-surf['klo'],surf['khi']))]:
                m0[k]=template[k].copy();m0[k][sl]=val.reshape(m0[k][sl].shape)
    # Both endpoint phases use exactly the same material triangles, static
    # vertices, and labels. Reindex the rotating patch before quarter turn.
    n=len(phi)
    if n%4 or not np.allclose(np.diff(np.unwrap(np.r_[phi,phi[0]+2*np.pi])),2*np.pi/n,rtol=0,atol=1e-12):
        raise ValueError('uniform full material circle with an actual quarter of its nodes required')
    chosen=np.flatnonzero(m0['label']<=1)
    perm=np.arange(len(m0['points']))
    rings=chosen[1:].reshape(-1,n)
    perm[chosen[1:]]=np.roll(rings,n//4,axis=1).ravel()
    m1=dict(m0,phase=float(np.pi/2),permutation=perm)
    for name in ('points','normals'):
        data=m0[name][perm].copy()
        data[chosen,:2]=np.column_stack((-data[chosen,1],data[chosen,0]))
        m1[name]=data
    m1['curvature']=m0['curvature'][perm]
    if np.max(abs(m1['points'][rings[-1]]-m0['points'][rings[-1]]))>1e-10:
        raise ValueError('opposite endpoint failed its same-material fixed seam')
    samples=[]
    for u,v in ((m0,m1),(m1,m0)):
        xyz=v['points'][v['faces']]
        active=np.flatnonzero(u['label']<=1);p=u['points'][active]
        index=cKDTree(v['points']).query(p)[0]
        chosen=active[np.argsort(index)[-8:]]
        for k in np.unique(np.r_[chosen,active[np.argmax(p[:,2])]]):
            dist,upper,face,bary=triangle_distance(u['points'][k],xyz)
            samples.append(dict(phase=u['phase'],index=int(k),position=u['points'][k],distance=dist,
                                opposite_face=face,bary=bary,attained_distance_upper=upper))
    D=diameter(m0);dmax=max(row[0][0] for row in D.values())
    best=max(samples,key=lambda r:r['distance'])
    return dict(mesh=m0,opposite_mesh=m1,diameter=D,finite_all_azimuth_diameter_upper=dmax,
                quarter_witnesses=samples,finite_PL_distance_lower=best['distance'],
                diameter_normalized_finite_PL_lower=best['distance']/dmax,
                ordered_nodes=ordered(m0,TAU),revolved=ordered_revolved(m0,TAU),
                maximum_abs_surface_curvature=float(m0['curvature'].max()),
                curvature_witness=int(np.argmax(m0['curvature'])),
                stationary_mark_samples=[dict(center=[x,y],radius=r,nodes=int(np.sum(
                    (m0['label']==4)&(np.linalg.norm(m0['points'][:,:2]-np.array([x,y]),axis=1)<r))))
                    for x,y,r in MARKS],
                continuous_global_qualification=False)
