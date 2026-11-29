"""R860 physical tapered body and world-space observations on the complete marked surface."""
from functools import lru_cache
import numpy as np
from scipy.spatial import ConvexHull,Delaunay,cKDTree
from scipy.spatial.distance import cdist,pdist
from r860_shared_exact_hard_seam import disk_six
from r851_marked_closed_shell import marks,MARKS
from r860_all_angle_plane_meridians import RB,T,ZTOP,BOTTOM
from r860_full_cartesian_trial_and_material_forms import forms

RIM=RB+.001
TAU=.068
A=.070
C=.0003
TW=3*np.pi/4


@lru_cache(maxsize=8)
def gauss(n):
    if not 6<=n<=128:raise ValueError('unsupported real meridian quadrature')
    return np.polynomial.legendre.leggauss(n)


def correction(start,stop,theta,order):
    """Theta integral of (cos theta,-sin theta)/sqrt(sin(pi*u)), with both tips resolved."""
    width=stop-start
    if np.any((theta<start)|(theta>stop)):
        raise ValueError('outside the chosen real meridian bend')
    end=2*np.arcsin(np.sqrt(np.clip((theta-start)/width,0,1)))/np.pi
    g,w=gauss(order)
    y=end[:,None]*(1+g[None,:])/2
    small=np.sin((np.pi/2)*np.minimum(y,1-y))**2
    t=start+width*np.where(y<=.5,small,1-small)
    denom=np.sqrt(np.sin(np.pi*small))
    ratio=np.divide(np.sin(np.pi*y),denom,out=np.ones_like(y)*2/np.sqrt(np.pi),where=denom>0)
    weight=width*np.pi/2*ratio*end[:,None]*w/2
    return np.column_stack((np.sum(weight*np.cos(t),axis=1),-np.sum(weight*np.sin(t),axis=1)))


def profile(order,steps):
    if steps<4:raise ValueError('too few true stationary meridian nodes')
    # The two exact end roots and the whole wall are in the same world coordinates.
    a1=np.linspace(0,TW,steps+1);a2=np.linspace(TW,np.pi,steps+1)
    z0=np.array([RIM,ZTOP])
    def bend(start,stop,t):
        raw=np.column_stack((np.sin(t)-np.sin(start),np.cos(t)-np.cos(start)))
        return A*raw+C*correction(start,stop,t,order)
    c1=bend(0,TW,a1);c2=bend(TW,np.pi,a2)
    l=(ZTOP+c1[-1,1]+c2[-1,1]-BOTTOM)/np.sin(TW)
    if l<=0:raise ValueError('the actual stationary cone has no positive wall length')
    y=np.linspace(0,1,steps+1)[:,None]*l*np.array([np.cos(TW),-np.sin(TW)])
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


def core(phi,n):
    radii=np.linspace(0,T,n+1)[1:-1,None]
    world=disk_six(radii,phi)
    obs=forms(world,np.ones(len(radii)),np.ones(len(radii)),TAU)
    return world[0],obs['n'],np.maximum(-obs['klo'],obs['khi'])


def complete_mesh(physical,phi,trial_t,*,order,core_count,static_count,phase=0.):
    phi=np.asarray(phi)
    n=len(phi)
    if min(core_count,static_count)<4 or n<9 or trial_t[0]!=0 or trial_t[-1]!=1:
        raise ValueError('closed source requires the actual core and outer material interfaces')
    a=np.cos(phase);b=np.sin(phase)
    def rotated(v):
        p=v.copy();p[...,0]=a*v[...,0]-b*v[...,1];p[...,1]=b*v[...,0]+a*v[...,1]
        return p
    base=core(phi,core_count)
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
                active_offset=start,active_shape=[len(trial_t),len(phi)],material_t=np.asarray(trial_t),material_phi=phi,phase=phase)


def ordered(mesh,tau,block=512):
    P=mesh['points'];N=mesh['normals'];tree=cKDTree(P)
    peak=[None,None];bad=[0,0];number=0
    for start in range(0,len(P),block):
        lists=tree.query_ball_point(P[start:start+block],2*tau*(1+1e-12))
        for i,near in enumerate(lists,start):
            j=np.asarray(near,int);j=j[j!=i]
            if len(j)==0:continue
            d=P[j]-P[i];den=np.sum(d*d,axis=1)
            if den.min()<1e-25:raise ValueError('two true material sites coincide on the complete mesh')
            ratio=2*tau*(d@N[i])/den
            for k,sg in enumerate((1.,-1.)):
                a=sg*ratio;m=int(np.argmax(a));bad[k]+=int(np.count_nonzero(a>1))
                if peak[k] is None or peak[k][0]<a[m]:peak[k]=[float(a[m]),i,int(j[m]),sg]
            number+=len(j)
    return dict(peak=peak,violations=bad,candidate_pairs=number)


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


def diameter(mesh):
    P=mesh['points'];l=mesh['label']
    def vertices(p,ids):
        q=ConvexHull(p).vertices
        return p[q],ids[q]
    ia=np.flatnonzero(l<=1);ib=np.flatnonzero(l>1)
    a=P[ia];b=P[ib]
    A=vertices(a,ia);B=vertices(b,ib)
    # Evaluate the largest actual Euclidean chord on each convex hull without
    # allocating their complete quadratic distance tables.
    def peak(X,Y):
        U,iu=X;V,iv=Y
        best=[0.,0,0]
        for i in range(0,len(U),256):
            rows=cdist(U[i:i+256],V)
            p,q=np.unravel_index(np.argmax(rows),rows.shape)
            if rows[p,q]>best[0]:best=[float(rows[p,q]),i+int(p),int(q)]
        return [best[0],int(iu[best[1]]),int(iv[best[2]])],U[best[1]],V[best[2]]
    ar=np.column_stack((np.linalg.norm(a[:,:2],axis=1),a[:,2]))
    br=np.column_stack((-np.linalg.norm(b[:,:2],axis=1),b[:,2]))
    return dict(active=peak(A,A),stationary=peak(B,B),mixed_all_azimuth=peak(vertices(ar,ia),vertices(br,ib)))


def triangle_distance(p,xyz):
    a=xyz[:,0];d=xyz[:,1]-a;e=xyz[:,2]-a;x=p-a
    dot=lambda x,y:np.einsum('ij,ij->i',x,y)
    dd=dot(d,d);ee=dot(e,e);de=dot(d,e);px=dot(x,d);py=dot(x,e)
    det=dd*ee-de*de
    st=np.divide(px*ee-py*de,det,out=np.zeros_like(det),where=det>0)
    uv=np.divide(py*dd-px*de,det,out=np.zeros_like(det),where=det>0)
    inside=(det>0)&(st>=0)&(uv>=0)&(st+uv<=1)
    closest=a+st[:,None]*d+uv[:,None]*e
    dist=np.where(inside,dot(p-closest,p-closest),np.inf)
    bary=np.stack((1-st-uv,st,uv),axis=1)
    for i,j in ((0,1),(1,2),(2,0)):
        vel=xyz[:,j]-xyz[:,i];den=dot(vel,vel)
        t=np.clip(np.divide(dot(p-xyz[:,i],vel),den,out=np.zeros_like(den),where=den>0),0,1)
        delta=p-xyz[:,i]-t[:,None]*vel
        val=dot(delta,delta);hit=val<dist
        bary[hit]=0.;bary[hit,i]=1-t[hit];bary[hit,j]=t[hit];dist[hit]=val[hit]
    # Every clipped barycentric point belongs to its triangle. The support
    # plane through its nearest vertex in the direction towards p gives a
    # lower estimate even when the Gram determinant has lost precision.
    bary=np.maximum(0.,bary);bary/=np.sum(bary,axis=1)[:,None]
    closest=np.einsum('ij,ijk->ik',bary,xyz)
    off=p[None,:]-closest
    norm=np.linalg.norm(off,axis=1)
    normal=np.divide(off,norm[:,None],out=np.zeros_like(off),where=norm[:,None]>0)
    support=np.min(np.einsum('ijk,ik->ij',p[None,None,:]-xyz,normal),axis=1)
    scale=np.max(abs(xyz),axis=(1,2))+np.max(abs(p))+1.
    margin=128*np.finfo(float).eps*scale
    i=int(np.argmin(norm))
    return float(max(0.,np.min(support-margin))),float(norm[i]+margin[i]),i,bary[i]


def physical_read(physical,t,phi,order=32,core_count=20,static_count=18,template=None,unchanged=False):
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
