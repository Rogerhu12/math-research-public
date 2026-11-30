"""Affine area, second-form and two-sided ordered-ball maps of one common spatial direction."""
import numpy as np
from scipy.linalg import eigh
from r938_actual_four_grid_curvatures_and_ordered_ball_pairs_at_retained_marks import six_columns
from r938_postregistered_cartesian_fields_on_both_complete_bridges import M


def row_jets(port,mark):
    if mark['piece']==1:
        return six_columns(port,mark['material_time'],mark['material_phi'])[:,0,::3]
    return np.zeros((6,2*M))


def curvature_operand(mark,coeff,u):
    y=np.asarray(mark['raw_six']);B=y[1:3].T
    Z=np.linalg.cholesky(B.T@B);R=np.linalg.solve(Z,np.eye(2)).T
    B=B@R;W=np.cross(B[:,0],B[:,1]);g=R.T@coeff[1:3]
    dw=np.outer(np.cross(u,B[:,1]),g[0])+np.outer(np.cross(B[:,0],u),g[1])
    H=y[[3,4,4,5]].reshape(2,2,3)
    ff=coeff[[3,4,4,5]].reshape(2,2,-1)
    H=np.einsum('ri,qj,rqm->ijm',R,R,H);ff=np.einsum('ri,qj,rqn->ijn',R,R,ff)
    h=H@W;jh=H@dw+(W@u)*ff;bu=B.T@u
    jg=np.einsum('i,jn->ijn',bu,g)+np.einsum('j,in->ijn',bu,g)
    return dict(B=B,W=W,wj=dw,g=g,h=h,hj=jh,G=B.T@B,gj=jg,
                k0=float(np.max(abs(eigh(h,B.T@B,eigvals_only=True))))/np.linalg.norm(W),
                time=mark['material_time'],phi=mark['material_phi'])


def sphere_operands(port,rows,u,tau):
    all_rows=[]
    for row in rows:
        phase=row['phase'];c,s=np.cos(phase),np.sin(phase)
        R=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        for rec in row['ordered_balls']:
            i,j=rec['source'],rec['target']
            w=R.T@np.asarray(i['normal']);d=R.T@(np.asarray(j['xyz'])-i['xyz'])
            sq=d@d
            if sq<=0:raise ArithmeticError('distinct retained ordered marks have zero chord: '+str([i['native_address'],j['native_address']]))
            first=row_jets(port,i);df=row_jets(port,j)[0]-first[0]
            jw=np.zeros((3,len(df)))
            if i['piece']==1:
                t,p=np.array(i['raw_six'])[1:3];cross=np.cross(t,p);length=np.linalg.norm(cross)
                if length<=0:raise ArithmeticError('zero tangent area at retained ordered source')
                # Common fixed scale; no variable normalization of the candidate's area vector.
                orientation=1. if cross@w>=0 else -1.
                w=cross*(orientation/length)
                jw=orientation/length*(np.outer(np.cross(u,p),first[1])+np.outer(np.cross(t,u),first[2]))
            else:
                w=w/np.linalg.norm(w)
            b=2*tau*(w@d)/sq
            jb=2*tau*(d@jw+(w@u)*df)/sq
            jl=2*(d@u)*df/sq
            all_rows.append(dict(w=w,jw=jw,b=b,jb=jb,jl=jl,old=max(1.,abs(b)),
                source=i['native_address'],target=j['native_address'],
                movable_source=bool(np.any(jw)),movable_pair=bool(np.any(jb) or np.any(jl))))
    return all_rows


def area_normal(record,u,tilt):
    old=record['W'];n=old/np.linalg.norm(old)
    off=u-n*(n@u);size=np.linalg.norm(off)
    if size<1.e-10 or tilt==0:return n
    return np.cos(tilt)*n+np.sin(tilt)*off/size


def directions(frames,data,settings):
    m=max(frames,key=lambda f:f['scale'])['source']
    t,p=np.asarray(m['raw_six'])[1:3];w=np.cross(t,p);w=w/np.linalg.norm(w)
    candidates=list(np.eye(3))+[w,np.cross(p,w)/np.linalg.norm(p),np.cross(t,w)/np.linalg.norm(t)]
    all_A=np.concatenate([g['A'] for g in data],axis=0)
    G=all_A.transpose(0,2,1)@all_A
    U,S,Vh=np.linalg.svd(all_A,full_matrices=False)
    severe=np.argsort(-S[:,0],kind='stable')[:12]
    principal=U[severe,:,0].T@U[severe,:,0]
    V=np.linalg.eigh(principal)[1]
    probes=list(candidates)+[V[:,2],V[:,1],V[:,0]]+[U[i,:,0] for i in severe]
    # A deterministic hemispherical grid; the projected metric is unchanged under u -> -u.
    count=settings['direction_probe_count']
    for k in range(count):
        z=(k+.5)/count;theta=k*np.pi*(3-np.sqrt(5.));r=np.sqrt(1-z*z)
        probes.append(np.array([r*np.cos(theta),r*np.sin(theta),z]))
    observations=[]
    for v in probes:
        v=v/np.linalg.norm(v);f=np.einsum('nki,k->ni',all_A,v)
        g=G-f[:,:,None]*f[:,None,:]
        lam=(g[:,0,0]+g[:,1,1])/2+np.hypot((g[:,0,0]-g[:,1,1])/2,g[:,0,1])
        observations.append((float(np.max(abs(lam-1.))),v))
    observations.sort(key=lambda item:item[0])
    kept=[]
    for error,v in observations:
        if all(abs(v@p)<.96 for p in kept):kept.append(v)
        if len(kept)>=settings['selected_projected_axes']:break
    used=[]
    for v in kept+[candidates[i] for i in settings['axis_indices']]:
        v=np.asarray(v);v=v/np.linalg.norm(v)
        if any(abs(v@x)>1.-2.e-6 for x in used):continue
        used.append(v)
    return used
