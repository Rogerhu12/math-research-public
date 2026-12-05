"""Construct two triangulations of each complete actual object from retained hard and free vertices."""
import sys,json,time,hashlib
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from r939_bracket_closed_surface_eigenvalues_by_conforming_and_edge_mean_functions_on_one_entire_projected_triangle_mesh import band

def direction_offset(A,B):
    # Register the cyclic ordering of vertex samples of two adjoining physical rings.
    _,nearest=cKDTree(B).query(A);n,m=len(A),len(B)
    fit=np.mean(np.exp(2j*np.pi*(nearest/m-np.arange(n)/n)))
    rev=np.mean(np.exp(2j*np.pi*(nearest/m+np.arange(n)/n)))
    reverse=bool(abs(rev)>abs(fit))
    if reverse:
        _,nearest=cKDTree(B[::-1]).query(A);fit=np.mean(np.exp(2j*np.pi*(nearest/m-np.arange(n)/n)))
    shift=int(np.rint(np.angle(fit)*m/(2*np.pi)))
    return reverse,shift,float(abs(fit))

def zipper(A,B):
    # Time-proportional ordered advance gives exactly n+m triangles on the cyclic strip.
    n,m=len(A),len(B);i=j=0;tri=[]
    while i<n or j<m:
        if j==m or (i<n and (i+1)*m<=(j+1)*n):
            tri.append((A[i%n],A[(i+1)%n],B[j%m]));i+=1
        else:
            tri.append((A[i%n],B[(j+1)%m],B[j%m]));j+=1
    return tri

def build(F,H,na,nr,thinning=1):
    W,x,u,N=F['W'],F['x'],F['u'],F['N'];C=H['X'];V=H['N'];radial=np.unique(x);na0=len(x)//len(radial)
    if len(C)!=2*na*nr+1 or len(x)!=len(radial)*na0:raise ValueError('Input point order')
    lower=C[:na*nr].reshape(nr,na,3);upper=C[na*nr:-1].reshape(nr,na,3)
    ln=V[:na*nr].reshape(nr,na,3);un=V[na*nr:-1].reshape(nr,na,3)
    W=W[0].reshape(len(radial),na0,3);NN=N.reshape(W.shape)
    # Endpoint samples on the hard disks and the free rim overlap geometrically.
    # Keep exactly the hard copy, and avoid near-zero radial widths inserted for other curvature audits.
    use=np.r_[True,np.diff(radial)>.007]& (radial>.009)&(radial<.991)
    rings=[(a[::thinning],n[::thinning],'lower') for a,n in zip(lower,ln)]
    rings +=[(a,n,'free') for a,n in zip(W[use],NN[use])]
    rings +=[(a[::thinning],n[::thinning],'upper') for a,n in zip(upper,un)]
    seams=[];points=[];normals=[];faces=[];old=None;first=0;previous_tag=None
    for a,n,tag in rings:
        ids=np.arange(first,first+len(a));first+=len(a);points.extend(a);normals.extend(n)
        if old is not None:
            if previous_tag!=tag:
                rev,shift,cons=direction_offset(np.asarray(points)[old],a);ids=ids[::-1] if rev else ids
                ids=np.roll(ids,-shift);seams.append([previous_tag,tag,rev,shift,cons]);adjust=(rev,shift)
            else:
                if previous_tag=='lower':adjust=(False,0)
                rev,shift=adjust
                if rev:ids=ids[::-1]
                ids=np.roll(ids,-shift)
            faces.extend(zipper(old,ids))
        else:adjust=(False,0)
        old=ids;previous_tag=tag
    top=len(points);points.append(C[-1]);normals.append(V[-1])
    faces.extend([(a,b,top) for a,b in zip(old,np.roll(old,-1))])
    upper_size=len(points);waist=len(rings[0][0]);mirror=np.array([1.,1.,-1.])
    X=np.asarray(points);n=np.asarray(normals);f=np.asarray(faces,dtype=np.int64)
    waist_residual=float(abs(X[:waist,2]).max())
    if waist_residual>1e-12:raise ArithmeticError(('Reflection axis disagrees with the waist positions',waist_residual))
    X=np.vstack((X,X[waist:]*mirror));n=np.vstack((n,n[waist:]*mirror))
    mapping=np.r_[np.arange(waist),np.arange(upper_size,2*upper_size-waist)]
    f=np.vstack((f,mapping[f[:,::-1]]))
    raw=X[f];normal=np.cross(raw[:,1]-raw[:,0],raw[:,2]-raw[:,0]);mag=np.linalg.norm(normal,axis=1)
    dot=np.einsum('ni,nji->nj',normal,n[f])/mag[:,None]
    if np.median(dot)<0:f=f[:,::-1];dot=-dot
    edges=np.sort(np.vstack((f[:,[0,1]],f[:,[1,2]],f[:,[0,2]])),axis=1)
    unique,multiplicity=np.unique(edges,axis=0,return_counts=True)
    ch=len(X)-len(unique)+len(f)
    if not np.all(multiplicity==2) or ch!=2:raise ArithmeticError(('Closed sphere connectivity',ch))
    return X,n,f,dict(vertices=len(X),faces=len(f),euler_characteristic=ch,
        assumed_waist_reflection_error=waist_residual,triangle_area=float(mag.sum()/2),
        triangle_signed_volume=float(np.einsum('ni,ni->n',X[f[:,0]],np.cross(X[f[:,1]],X[f[:,2]])).sum()/6),
        nonpositive_vertex_cosines=int(np.count_nonzero(dot.min(axis=1)<=0)),
        min_vertex_face_cosine=float(dot.min()),seam_correlations=seams,
        max_edge=float(np.linalg.norm(X[unique[:,1]]-X[unique[:,0]],axis=1).max()))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);start=time.perf_counter();book=[];reference={}
    ns=cfg['closed_mesh']
    def emit(kind,**kw):
        rec=dict(kind=kind,seconds=time.perf_counter()-start,**kw);book.append(rec);(out/'summary.json').write_text(json.dumps(book,allow_nan=False))
        print('REGISTERED_CLOSED_INTRINSIC',kind,json.dumps(rec,allow_nan=False),flush=True)
    for j in ns['times']:
        with np.load(folder/f'shared-hard-{j}.npz') as H:
            for k in ns['layouts']:
                if not j and k==0 and cfg.get('retained_initial_pencil'):
                    with np.load(folder/cfg['retained_initial_pencil']) as r:
                        lo,up=r['lower'],r['upper'];reference[k]=(lo.copy(),up.copy())
                        emit('restored_initial_pencil',frame=j,layout=k,lower=lo.tolist(),upper=up.tolist(),vertices=len(r['X']),
                             triangles=len(r['F']),parity=r['parity'].tolist(),complete_surface_projection_distortion_certified=False)
                    continue
                name=f'shared-reference-{k}.npz' if not j else f'shared-actual-{j}-{k}.npz'
                with np.load(folder/name) as F:X,n,f,shape=build(F,H,192,29,ns['hard_angular_stride'])
                r=band(X,f,1.,1.,1.,ns['eigen_count']);up=r['upper'];lo=r['lower']
                if not j:reference[k]=(lo.copy(),up.copy())
                lo0,up0=reference[k];near=np.maximum(lo[1:]/up0[1:],lo0[1:]/up[1:])
                vals=r['p1_vectors'];valscr=r['cr_vectors']
                # Reflection at the waist permutes vertices and edges, so its parity in each actual approximate eigenspace can be checked.
                waist=192//ns['hard_angular_stride'];upper=(len(X)+waist)//2
                inds=np.r_[np.arange(waist),np.arange(upper,len(X)),np.arange(waist,upper)]
                parity=np.einsum('ij,ij->j',vals,vals[inds])/np.einsum('ij,ij->j',vals,vals)
                fn=f'closed-spectrum-{j}-{k}.npz'
                np.savez_compressed(out/fn,X=X,N=n,F=f,parity=parity,**r)
                emit('closed_mesh',frame=j,layout=k,**shape,lower=lo.tolist(),upper=up.tolist(),parity=parity.tolist(),
                     largest_quotient=float(near.max()),mode=1+int(near.argmax()),ordered_ratios=near.tolist(),
                     max_eigensystem_residual=float(max(np.max(r['cr_residual']),np.max(r['p1_residual']))),
                     complete_surface_projection_distortion_certified=False,finite_physical_eigenvalue_bound=False)
    emit('complete',new_physical_evaluations=0,new_weak_spectral_pencils=2*(len(ns['times'])*len(ns['layouts'])-int(bool(cfg.get('retained_initial_pencil')))))
if __name__=='__main__':main()
