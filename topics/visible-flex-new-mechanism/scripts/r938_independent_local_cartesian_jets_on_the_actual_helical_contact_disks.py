"""Independent material two-jets and finite Gauss-frame recovery on the actual 148-change helical surface."""
import numpy as np
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import chart,prod,compose
from r938_all_fraction_metric_minors_and_ordered_short_chords_of_the_moving_keyframes import physical_jets
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target

def real_centers(donor,count):
    rows=donor['selected']+donor['independent']
    score=lambda r:max(r['curvature'][0],r['balls'][0],r['operator'])
    order=[max(rows,key=lambda r:r['curvature'][0]),max(rows,key=lambda r:r['balls'][0]),
           max(rows,key=lambda r:r['operator']),*sorted(rows,key=score,reverse=True)]
    found=[];positions=[]
    for r in order:
        for key in (r['curvature'][1],*r['balls'][1:3],r['minimum'][0],r['gram_peak'][0]):
            label=tuple(key)
            if label in found:continue
            v=chart([label])[0,0]
            if any(np.linalg.norm(p-v)<.024 for p in positions):continue
            found.append(label);positions.append(v)
            if len(found)>=count:return found
    return found

def functions(material,frames,radius):
    cols=[]
    for c,e,f in frames:
        d=material.copy();d[:,0]-=c
        dd=sum(prod(z,z) for z in np.moveaxis(d,2,0))/radius**2
        t=np.maximum(0.,1.-dd[:,0])
        window=compose(dd,t**4,-4*t**3,12*t**2)
        v=(d@e)/radius;w=(d@f)/radius
        cols.extend((window,prod(window,v),prod(window,w),prod(window,prod(v,v))*.5,
                     prod(window,prod(v,w)),prod(window,prod(w,w))*.5))
    return np.stack(cols,axis=2)

def install(mesh,labels,radius):
    frames=[]
    for c in chart(labels):
        e=c[1]/np.linalg.norm(c[1])
        f=c[2]-np.dot(c[2],e)*e;f/=np.linalg.norm(f)
        frames.append((c[0],e,f))
    M=functions(mesh.material,frames,radius)
    mesh.old_spatial_count=mesh.parent_n;mesh.jet_centers=[r[0] for r in frames];mesh.jet_radius=radius
    mesh.b=np.concatenate((mesh.b[:,:,:-6],M,mesh.b[:,:,-6:]),axis=2)
    for tab in mesh.short.tables:
        extra=functions(tab.base.raw,frames,radius)
        tab.B=np.concatenate((tab.B,tab.base.reduce(extra)),axis=2)
    mesh.parent_n+=M.shape[2];mesh.nvar=mesh.parent_n+6
    mesh.phase=None;mesh.actual_key=None;mesh.frenet_key=None;mesh.cache=None;mesh.registration_key=None
    return dict(centers=[list(key) for key in labels],radius=radius,new_scalar_columns=M.shape[2],
                maximum_absolute_column_by_jet=np.max(abs(M),axis=(0,2)).tolist())

def covariant(mesh,Z,idx):
    W=mesh.W[idx];f=mesh.f[idx]
    dual=np.linalg.solve(mesh.g[idx],f[:,1:3])
    gamma=f[:,3:6]@dual.transpose(0,2,1)
    H=Z[:,3:6]-gamma@Z[:,1:3]
    square=H[:,[0,1,1,2]].reshape(len(idx),2,2,-1)
    h=np.einsum('nai,nbj,nijd->nabd',W,W,square,optimize=True)
    return h[:,[0,0,1],[0,1,1]]

def jet_step(meshes,c,nodes,k,tau,trust,reg,sweep):
    """Project spatial first/second derivatives at a true physical keyframe and fit common Cartesian coordinates."""
    if k<=0:return None,{'reason':'initial material is fixed'}
    start=meshes[0].old_spatial_count
    wide=np.roll(np.arange(start),-(11*sweep+7*k))[:20]
    kept=np.r_[wide,np.arange(start,meshes[0].parent_n)]
    L=len(kept);normal=np.zeros((L,L));rhs=np.zeros((L,3))
    extra=[];right=[];info=[]
    for mesh in meshes:
        t=float(nodes[k]);mesh.select(t)
        row,p=mesh.sample(np.stack((c[k],np.zeros_like(c[k]))),1.,tau)
        Y,N=p[:2];xyz=mesh.material[:,0]
        distance=np.min(np.linalg.norm(xyz[:,None]-np.asarray(mesh.jet_centers)[None,:],axis=2),axis=1)
        inside=np.flatnonzero(distance<1.08*mesh.jet_radius)
        background=np.linspace(0,len(xyz)-1,min(140,len(xyz)),dtype=int)
        idx=np.unique(np.r_[inside,background]);weights=np.where(distance[idx]<mesh.jet_radius,1.,.25)
        W=mesh.W[idx];yy=Y[idx];ff=mesh.f[idx];bb=mesh.b[idx][:,:,kept]
        T=W@yy[:,1:3];H=covariant(mesh,yy,idx);H0=covariant(mesh,ff,idx)
        n0=np.cross(ff[:,1],ff[:,2]);n0/=np.linalg.norm(n0,axis=1)[:,None]
        II0=np.einsum('njd,nd->nj',H0,n0)
        K=II0[:,0]*II0[:,2]-II0[:,1]**2
        cap=1./tau;feasible=(abs(K)<=cap**2)
        # Allow all measured sites to improve even if a reference site lies outside the bounded Gauss sheets.
        # The clipped target at such a site is a relaxation, identified explicitly in output.
        TT,HH,_,meta=frame_target(T,H,np.clip(K,-cap**2,cap**2),cap,.32*tau,2)
        def fit(B,d,scale):
            w=scale*weights/np.sqrt(len(idx));X=(B*w[:,None,None]).reshape(-1,L)
            normal[:]+=X.T@X;rhs[:]+=X.T@(d*w[:,None,None]).reshape(-1,3)
        fit(W@bb[:,1:3],TT-T,1.)
        fit(covariant(mesh,bb,idx),HH-H,.32*tau)
        fit(bb[:,0:1],np.zeros_like(yy[:,0:1]),.13/tau)
        lookup={tuple(v):j for j,v in enumerate(mesh.labels)}
        _,a,b,sg=row['balls'];i,j=lookup[tuple(a)],lookup[tuple(b)]
        d=Y[j,0]-Y[i,0];length2=float(d@d)
        if length2>1.e-13:
            normal0=N[i];direction=np.linalg.solve(Y[i,1:3]@Y[i,1:3].T,Y[i,1:3]@d)
            delta=(mesh.b[j,0,kept]-mesh.b[i,0,kept])[:,None]*(2*(d-tau*sg*normal0))
            basis=mesh.b[i,1:3][:,kept]
            delta+=2*tau*sg*(direction@basis)[:,None]*normal0
            value=length2-2*tau*sg*(normal0@d)
            if value<.06*length2:
                extra.append(.35*delta.ravel()/length2);right.append(.35*(.06-value/length2))
        info.append(dict(time=t,sites=len(idx),interior_sites=len(inside),bounded_gauss_sites=int(feasible.sum()),
                         relaxed_K_sites=int((~feasible).sum()),target=meta,worst_ordered_pair=row['balls']))
    lhs=np.kron(normal+max(.0004,reg*.25)**2*np.eye(L),np.eye(3))
    out=rhs.ravel()
    if extra:
        E=np.asarray(extra);lhs+=E.T@E;out+=E.T@np.asarray(right)
    scale=1./np.sqrt(np.maximum(1.e-6,np.diag(lhs)))
    delta=(scale*np.linalg.solve(scale[:,None]*lhs*scale[None,:],scale*out)).reshape(L,3)
    delta/=max(1.,np.linalg.norm(delta,axis=1).max()/trust)
    dz=np.zeros_like(c);dz[k,kept]=delta
    return dz,dict(node=k,spatial_columns=L,actual_local_observations=info,active_ordered_ball_rows=len(extra))
