"""Restrict true shared space columns to measured physical directions, then score real second-moment extractions."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r935_finite_rigid_displacement_curvature_and_complete_cartesian_model import true_mesh,anchors
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest
from r935_joint_coefficient_moments_for_the_metric_and_both_material_registrations import solve,davenport


def directions(S,physical,c,warm,epoch):
    n=S.basis.count;per=S.basis.side_count;unit=np.tile(np.r_[np.full(3,c['cap_unit']),np.full(per-3,c['bulk_unit'])],2)
    pools={k:[] for k in ('metric','curvature','ball','inner_diameter','material_motion','material_chord')}
    for batch in physical:
        for kind,value,d in batch:
            if kind in pools:pools[kind].append((value,unit*d))
    for kind in pools:pools[kind].sort(key=lambda z:-z[0])
    basis=[];info=[]
    def add(v,label):
        if len(basis)>=c['dimensions']:return
        r=np.array(v,float);orig=np.linalg.norm(r)
        if not orig>1e-14:return
        for u in basis:r-=u*(u@r)
        if np.linalg.norm(r)<.055*orig:return
        r/=np.linalg.norm(r);basis.append(r);info.append(label)
    for w in warm[:1]:add(np.asarray(w).ravel()/unit,'previous accepted physical control')
    for name in ('metric','material_motion','ball','curvature','material_chord'):
        if pools[name]:add(pools[name][0][1],name+' peak')
    # Relative cap translations have the actual open-collar ramps and both sources in the registration.
    for k in np.roll(np.arange(3),epoch%3):
        v=np.zeros(n);v[k]=1.;v[per+k]=-1.;add(v,'relative cap translation '+str(k))
    for j in range(1,10):
        for name in ('metric','curvature','material_motion','ball','inner_diameter','material_chord'):
            if len(pools[name])>j:add(pools[name][j][1],name+' '+str(j))
    for j in range(n):
        v=np.zeros(n);v[(j+13*epoch)%n]=1.;add(v,'remaining world coordinate '+str((j+13*epoch)%n))
        if len(basis)>=c['dimensions']:break
    return unit[:,None]*np.asarray(basis).T,info


def features(C,ids,D,indices):
    # Complete spatiotemporal six-jet at the base and the exact coefficient columns in stationary body coordinates.
    ids=np.asarray(ids,int);m=C.basis.n;k=D.shape[1];q=D.reshape(2,m,3,k)
    F=np.empty((len(ids),len(indices),3,k+1))
    F[:,:,:,0]=C.Y[ids][:,indices]
    for side in (0,1):
        ai=np.flatnonzero(C.bottom[ids]==bool(side))
        for start in range(0,len(ai),192):
            a=ai[start:start+192];i=ids[a]
            v=C.basis.jet(C.y[i],C.p[i])[:,:,indices]
            F[a,:,:,1:]=np.einsum('nmj,mzx->njzx',v,q[side],optimize=True)
    return F


def physical_probe(section,u):
    F,T=section;z=np.r_[1.,u];X=F@z;J=X[:,1:3];G=J@J.swapaxes(1,2)
    U=T@z;E=U@U.swapaxes(1,2);eta=float(np.max(abs(np.linalg.eigvalsh(E)-1.)))
    W=np.cross(J[:,0],J[:,1]);det=np.einsum('nj,nj->n',W,W)
    if not np.all(det>0.):return eta,1e12
    II=np.einsum('njk,nk->nj',X[:,3:6],W/np.sqrt(det)[:,None])
    H=(G[:,1,1]*II[:,0]-2*G[:,0,1]*II[:,1]+G[:,0,0]*II[:,2])/(2*det)
    K=(II[:,0]*II[:,2]-II[:,1]**2)/det
    return eta,float(np.max(abs(H)+np.sqrt(np.maximum(0.,H*H-K))))


def support_probe(orb,u):
    z=np.r_[1.,u];X,Y,w=orb;A=X@z;B=Y@z;d=float(np.sqrt(farthest(A)[0]));sq=[]
    for comp in w['components']:
        ids=comp['vertices'];p=np.asarray(comp['weights'],float);p/=p.sum()
        a,b=A[ids],B[ids];a-=p@a;b-=p@b
        C=b.T@(p[:,None]*a);mm=np.einsum('i,ij,ij->',p,a,a)+np.einsum('i,ij,ij->',p,b,b)
        M=mm*np.eye(4)-2*davenport(C*np.array([1.,1.,comp['parity']]))
        sq.append(float(np.linalg.eigvalsh(M)[0]))
    return float(np.sqrt(max(0.,min(sq)))/d),d


def fit(S,grids,ph,physical,whole_cfg,anchor,warm,epoch):
    cfg=whole_cfg['joint_moments'];D,names=directions(S,physical,cfg,warm,epoch);k=D.shape[1]
    beta,old=anchors(anchor,grids,ph,whole_cfg['registered_motion'])
    orbits=[];sections=[];reshaped=[]
    for g,(_,_,w) in zip(grids,old):
        X=true_mesh(S,g,0.);Y=true_mesh(S,g,beta);ids=np.arange(len(X.Y))
        A=features(X,ids,D,[0])[:,0];B=features(Y,ids,D,[0])[:,0];orbits.append((A,B,w))
        ref=np.linalg.inv(np.linalg.cholesky(S.base.reference(g.y)['M']))
        L=np.tile(np.repeat(ref,len(g.p),axis=0),(2,1,1))
        for p in ph:
            C=true_mesh(S,g,p);F=features(C,np.r_[C.upper,C.lower],D,[0,1,2,3,4,5])
            T=np.einsum('nab,nbzm->nazm',L,F[:,1:3],optimize=True)
            sections.append((F,T));reshaped.append(T)
    pr=[(name,val,np.asarray(d)@D) for batch in physical for name,val,d in batch]
    bank,report=solve(reshaped,orbits,pr,np.ones(k),cfg)
    if not bank:return [],dict(directions=names,phase=beta,solver=report)
    rows=[];seen=[]
    for member,raw in bank:
        for t in cfg['scales']:
            v=t*raw
            if np.max(abs(v))>cfg['replay_limit'] or np.max(abs(v))<1e-9:continue
            if any(np.max(abs(v-p))<1e-8 for p in seen):continue
            seen.append(v)
            e,cur=map(max,zip(*(physical_probe(f,v) for f in sections)))
            motion,D0=zip(*(support_probe(o,v) for o in orbits))
            peak=dict(metric=e,rigid_component=max(0.,cfg['required_material_ratio']**2-min(motion)**2),
                curvature=max(0.,.1*max(D0)*cur-1.),ball=0.,inner_diameter=0.)
            for kind,off,d in pr:
                if kind in ('curvature','ball','inner_diameter'):peak[kind]=max(peak[kind],float(off+d@v))
            score=sum(p*w for p,w in zip(peak.values(),cfg['weights']))
            info=dict(member=member,scale=t,score=float(score),node_metric=e,node_raw_curvature=cur,
                      matched_fixed_weight_lower=list(motion),actual_finite_D=list(D0),peaks=peak)
            rows.append((float(score),info,v))
    if not rows:return [],dict(directions=names,phase=beta,solver=report,finite_members=[])
    rows.sort(key=lambda z:z[0]);spec=[]
    for candidate in [rows[0],max(rows,key=lambda z:min(z[1]['matched_fixed_weight_lower'])),
            min(rows,key=lambda z:z[1]['node_metric']),min(rows,key=lambda z:z[1]['node_raw_curvature'])]+rows:
        if any(candidate[1] is item[1] for item in spec):continue
        spec.append(candidate)
        if len(spec)>=cfg['true_candidates']:break
    return [(i,D@v) for _,i,v in spec],dict(directions=names,basis=aid(D),phase=beta,
            solver=report,previous_large_witness=anchor.tag(),finite_members=[i for _,i,_ in rows],
            finite_curvatures_and_material_replayed_for_each_retained_member=True)
