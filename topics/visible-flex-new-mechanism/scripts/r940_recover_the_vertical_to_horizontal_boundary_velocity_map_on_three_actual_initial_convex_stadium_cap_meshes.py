"""Recover admissible first-order rim motions on actual initial PL caps.

The unknowns are Cartesian velocities at all original cap vertices. A face is
tested using its original two Gram directions, not its projection into a plane.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import svd
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

def maximum(a):
    return float(np.max(abs(a),initial=0.))

def basis_inverse(a, relative=1.e-10):
    u,s,v=svd(a,full_matrices=True,lapack_driver='gesvd')
    rank=int(np.sum(s>relative*s[0])) if len(s) and s[0]>0 else 0
    inv=(v[:rank].T/s[:rank])@u[:,:rank].T if rank else np.zeros(a.T.shape)
    return inv,v[rank:].T,s,rank

def material(n):
    if n<64:
        p=next(Path('meshes').rglob(f'n{n}-actual-initial-material.npz'))
        with np.load(p) as z:
            return z['original_xyz'],z['original_faces'],z['rim'],z['material_tags']
    p=next(Path('original').rglob('original-hull-n64-*-s16-h0-source.npz'))
    with np.load(p) as z:
        ref=z['reference_xyz'].copy(); tags=z['upper_tags']
    ref[:,1]+=1.34
    hull=ConvexHull(ref); faces=[]; y0=np.median(ref[:n,1])
    for ids,plane in zip(hull.simplices,hull.equations):
        if np.max(abs(ref[ids,1]-y0))<1.e-8:
            continue
        a,b,c=ref[ids]
        faces.append(ids if np.dot(np.cross(b-a,c-a),plane[:3])>=0 else ids[[0,2,1]])
    faces=np.array(faces); ids=np.unique(faces); inv=np.full(len(ref),-1,dtype=int);inv[ids]=np.arange(len(ids))
    if min(inv[:n])<0:raise ValueError('missing a physical rim vertex')
    return ref[ids],inv[faces],inv[:n],tags[ids]

def operator(x,faces,rim):
    nv=len(x);n=len(rim)
    edges=np.unique(np.sort(np.vstack([faces[:,[i,(i+1)%3]] for i in range(3)]),axis=1),axis=0)
    i,j=edges.T; chords=x[i]-x[j]; length=np.linalg.norm(chords,axis=1)
    S=np.zeros((len(edges),nv,3))
    S[np.arange(len(edges)),i]=chords/length[:,None];S[np.arange(len(edges)),j]=-chords/length[:,None]
    R=np.eye(3*nv).reshape(nv,3,-1)[rim]
    H=R[:,[0,2]].reshape(2*n,-1);B=R[:,1];gauge=np.zeros((3,2*n))
    pos=x[rim][:,[0,2]];pos-=pos.mean(axis=0)
    gauge[0,::2]=1;gauge[1,1::2]=1
    gauge[2,::2]=pos[:,1];gauge[2,1::2]=-pos[:,0]
    gauge/=np.linalg.norm(gauge,axis=1)[:,None]
    S=S.reshape(len(edges),-1)
    pin=np.vstack((S,gauge@H))
    _,K,se,rank=basis_inverse(pin)
    C=B@K
    invC,unknown,sb,rB=basis_inverse(C)
    transfer=K@invC
    uncontrolled=K@unknown
    return dict(x=x,faces=faces,rim=rim,S=S,edges=edges,length=length,H=H,B=B,Q=gauge,
                K=K,transfer=transfer,uncontrolled=uncontrolled,se=se,sb=sb,rank=rank,rB=rB)

def check_faces(o,v):
    x=o['x'];f=o['faces'];V=v.reshape(len(x),3,-1)
    T=x[f[:,1:]]-x[f[:,0,None]]; D=V[f[:,1:]]-V[f[:,0,None]]
    q1=T[:,0]/np.linalg.norm(T[:,0],axis=1)[:,None];nc=np.cross(T[:,0],T[:,1])
    q2=np.cross(nc/np.linalg.norm(nc,axis=1)[:,None],q1)
    q=np.stack((q1,q2),axis=1);co=np.linalg.inv(T@q.transpose(0,2,1))
    G=np.einsum('fij,fjck,flc->filk',co,D,q,optimize=True)
    return maximum(G+G.swapaxes(1,2))

def run(n,init,Z,period):
    x,faces,rim,tags=material(n);o=operator(x,faces,rim);K=o['K'];tr=o['transfer']
    B,H,Q=o['B'],o['H'],o['Q'];Dg=np.eye(2*n)-Q.T@Q
    T=Dg@H@tr; unknown=H@o['uncontrolled']
    si=np.arange(n)*period/n
    if np.max(abs(si-tags[rim,1]))>1.e-7:raise ValueError('source arclength registration')
    n0=len(init);ids=np.arange(n)*(n0//n)
    if n0%n:raise ValueError('unresampled true initial waist required')
    anchor=maximum(x[rim]-(init[ids,2:5]+[0.,1.34,0.]))
    if anchor>1.e-7:raise ValueError(('source waist differs',anchor))
    # All traces refer to the literal old cylinder at its true receiving end.
    # Releasing the return changes these traces and is a separate experiment.
    requested=Z[ids,2:5,:]+1.34*Z[ids,8:11,:]
    wantedH=Dg@requested[:,[0,2]].reshape(2*n,-1)
    b=requested[:,1,:]; error=T@b-wantedH
    pairmarks=np.arange(4)*n//4
    weak=np.zeros(2*n);d=x[rim[0],[0,2]]-x[rim[n//2],[0,2]]
    weak[:2]=d/(2*np.linalg.norm(d));weak[n:n+2]=-weak[:2]
    rows={};aux={}
    rec=dict(n=n,nv=len(x),triangles=len(faces),edges=len(o['edges']),
        source_world_position_error=anchor,rank_edge_with_gauge=o['rank'],kernel_dim=K.shape[1],
        vertical_trace_rank=o['rB'],vertical_trace_projector_error=maximum(B@tr-np.eye(n)),
        zero_vertical_kernel_dim=unknown.shape[1],zero_vertical_horizontal_norm=maximum(unknown),
        source_edge_speed_residual=maximum(o['S']@tr),all_face_gram_response_error=check_faces(o,tr),
        singular_values_vertical=o['sb'].tolist(),naturally_forced_half_diameter=float(weak@wantedH[:,0]),
        independent_wanted_Bpeak=np.max(abs(b),axis=0).tolist(),
        independent_unmatched_horiz=np.max(abs(error.reshape(n,2,-1)),axis=(0,1)).tolist())
    # A horizontal change and its SE(2) registration obey the actual edge
    # constraints of the finite initial rim polygon. Its chords need not have
    # fixed derivative when a smooth unit-speed boundary is sampled sparsely.
    chords=x[rim][:,[0,2]]-np.roll(x[rim][:,[0,2]],-1,axis=0)
    chords/=np.linalg.norm(chords,axis=1)[:,None];J=np.zeros((n,n,2))
    J[np.arange(n),np.arange(n)]=chords;J[np.arange(n),(np.arange(n)+1)%n]=-chords
    J=J.reshape(n,-1); invJ,_,_,_=basis_inverse(J);Pro=np.eye(2*n)-invJ@J
    rec['natural_polygon_edge_speed']=maximum(J@wantedH[:,0])
    rec['raw_vs_polygon_compatible_target']=maximum((np.eye(2*n)-Pro)@wantedH[:,0])
    # First recover homogeneous waist perturbations by their actual coupled
    # horizontal and vertical load, then test an unrestricted vertical rim.
    for mode in ('nine-waist','unrestricted-vertical','unrestricted-projected','four-axial-points'):
        rhs=wantedH[:,0];M=T;h0=rhs.copy()
        if mode=='nine-waist':
            M=error[:,1:];rhs=-error[:,0];h0=-error[:,0]
        if mode=='unrestricted-projected':
            rhs=Pro@rhs;h0=rhs.copy()
        if mode=='four-axial-points':
            subset=(2*pairmarks[:,None]+np.arange(2)).ravel()
            M=np.c_[T,Q.T][subset];rhs=rhs[subset];h0=rhs.copy()
        invM,_,sv,rankM=basis_inverse(M);coef=invM@rhs
        diff=M@coef-rhs
        curr=dict(rank=rankM,rms=float(np.sqrt(np.mean(diff**2))),max_component=maximum(diff),
                 original_target_peak=maximum(h0),coeff_peak=maximum(coef))
        if mode=='nine-waist':
            weights=np.r_[1.,coef];B0=b@weights;world=tr@B0
            curr['waist']=weights.tolist();curr['true_B_peak']=maximum(B0)
        else:
            B0=coef[:n];world=tr@B0
            if mode=='four-axial-points':
                # The extra three columns are a world rigid registration.
                curr['free_rigid_rim']=coef[n:].tolist()
            curr['true_B_peak']=maximum(B0)
        curr['max_face_first_gram']=check_faces(o,world[:,None])
        rows[mode]=curr;aux[mode+'_B']=B0;aux[mode+'_world_velocity']=world.reshape(-1,3)
    response=weak@T
    rec['weak_radius_response_l1']=float(np.sum(abs(response)))
    rec['minimum_B_for_natural_half_diameter']=abs(rec['naturally_forced_half_diameter'])/max(1e-30,np.sum(abs(response)))
    # One minimax solve with all finite independent B coefficients. It also
    # gives the real price of matching the whole projected horizontal rim.
    y=Pro@wantedH[:,0]
    # Epi for both signs plus fixed B offset removed by minimum-norm recovery.
    lp=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack((np.c_[T,-np.ones(2*n)],np.c_[-T,-np.ones(2*n)])),
               b_ub=np.r_[y,-y],bounds=[(None,None)]*n+[(0,None)],method='highs')
    if lp.success:
        rows['projected-Linf']=dict(peak=maximum(T@lp.x[:-1]-y),true_B_peak=maximum(lp.x[:-1]))
        aux['projected-Linf_B']=lp.x[:-1]
    rec['fits']=rows
    # Rigid fields: all vertical/horizontal translations and all rotations.
    rigid=[]
    for v in np.eye(3):
        rigid.extend([np.tile(v,(len(x),1)),np.cross(np.broadcast_to(v,x.shape),x)])
    rb=[]
    for w in rigid:
        w=w.ravel();rb.append(maximum(Dg@H@w-T@(B@w)))
    rec['rigid_horizontal_reproduction']=rb
    np.savez_compressed(f'out/n{n}-true-cap-dirichlet-rim-map.npz',xyz=x,faces=faces,rim=rim,
        arc=si,all_edge_matrix=o['S'],kernel=K,transfer_all=tr,transfer_horizontal=T,
        homogeneous_zero_vertical=o['uncontrolled'],horizontal_gauge=Q,original_waist_six_input=requested,
        wanted_horizontal=wantedH,actual_vertical=b,each_waist_residual=error,
        vertical_spectrum=o['sb'],weak_diameter_row=response,polygon_projector=Pro,**aux)
    return rec

if __name__=='__main__':
    out=Path('out');out.mkdir(exist_ok=True)
    z=np.load('hard.npz');s=z['waist_s'];L=s[-1]*len(s)/(len(s)-1)
    init=z['initial_state'];Z=z['initial_state_variations']
    report={}
    for n in (16,32,64):
        report[n]=run(n,init,Z,L);(out/'whole-cap-dirichlet-comparison.json').write_text(json.dumps(report,indent=2))
        print('WHOLE_ORIGINAL_CAP_RIM_MAP',json.dumps(report[n]),flush=True)
