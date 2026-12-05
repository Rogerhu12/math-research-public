"""Local fixed-label lower bounds leaving one or two spatial components free, with spherical direction covers."""
from pathlib import Path
import hashlib,json,sys,time

import numpy as np


def fields(path):
    with np.load(path) as z:
        T=z['T'];G0=z['reference_G'];x=z['x'];u=z['u']
    white=np.linalg.inv(np.linalg.cholesky(G0));P=white@T
    H=P@P.transpose(0,2,1)
    return P,P.transpose(0,2,1)@P,np.linalg.eigvalsh(H),x,u


def scalar_floor(P,e):
    H=P@P.transpose(0,2,1)
    v=P@e
    W=H-v[:,:,None]*v[:,None,:]
    right=(W[:,0,0]+W[:,1,1]+np.hypot(W[:,0,0]-W[:,1,1],2*W[:,0,1]))/2
    return abs(right-1)


def directions():
    phi=(1+np.sqrt(5.))/2
    verts=np.array([(0,i,j*phi) for i in (-1,1) for j in (-1,1)]+[(i,j*phi,0) for i in (-1,1) for j in (-1,1)]+[(j*phi,0,i) for i in (-1,1) for j in (-1,1)])
    verts/=np.linalg.norm(verts,axis=1)[:,None]
    a=verts@verts.T;faces=[]
    for i in range(len(verts)):
        for j in range(i):
            for k in range(j):
                if min(a[i,j],a[i,k],a[j,k])>.4:faces.append(verts[[i,j,k]])
    return np.asarray(faces)


def cover(P,depth):
    # Choose finite material sites only. Any of their lower bounds applies to the full labeled map.
    base=directions();best=0.;hist=[];eps=np.finfo(float).eps
    # Normalized positive convex hulls of the vertices cover the spherical triangles.
    # For their normalized mean c, c dot x >= min_j c dot v_j > 0 anywhere on that triangle.
    energy=np.linalg.norm(P,ord=2,axis=(1,2))**2
    faces=base
    for level in range(depth+1):
        centers=faces.mean(axis=1);centers/=np.linalg.norm(centers,axis=1)[:,None]
        rho=np.sqrt(np.maximum(0.,2-2*np.einsum('nki,ni->nk',faces,centers).min(axis=1)))+64*eps
        worst=[];upper=[]
        for c,r in zip(centers,rho):
            diff=scalar_floor(P,c)
            # The difference of the two rank-one unit projectors has norm sin(angle)<=Euclidean chord.
            worst.append(float(np.max(diff-energy*r)));upper.append(float(diff.max()))
        lb=np.array(worst);ub=np.array(upper)
        if level==0:high=ub.min();at=centers[ub.argmin()]
        elif ub.min()<high:high=ub.min();at=centers[ub.argmin()]
        # Branches discarded earlier already have certified-in-real-arithmetic lower limits above that incumbent.
        low=float(min(lb.min(),high)) if len(lb) else float(high)
        best=max(best,low)
        hist.append(dict(level=level,faces=len(faces),lower=best,upper=float(high)))
        if level==depth:break
        live=faces[lb<=high+1e-11]
        if len(live)==0:break
        p,q,r=live[:,0],live[:,1],live[:,2]
        def unit(v):return v/np.linalg.norm(v,axis=1)[:,None]
        mid1,mid2,mid3=unit(p+q),unit(q+r),unit(r+p)
        faces=np.concatenate([np.stack(t,axis=1) for t in ((p,mid1,mid3),(q,mid2,mid1),(r,mid3,mid2),(mid1,mid2,mid3))])
    return dict(lower=float(best),direction_witness_upper=float(high),direction=at.tolist(),history=hist)


def plane(A,depth=5):
    # The dual SDP: max lambda_min(sum w_j A_j); nonnegative normalized weights supply valid lower bounds.
    # Optimize the equivalent min_{S PSD,tr S=1} max tr(A_j S) by a cutting-plane LP in five coordinates.
    from scipy.optimize import linprog
    aa=A
    flat=lambda v:np.column_stack((v[:,0,0]-v[:,2,2],v[:,1,1]-v[:,2,2],2*v[:,0,1],2*v[:,0,2],2*v[:,1,2]))
    H=flat(aa);off=aa[:,2,2];rows=list(np.c_[H,-np.ones(len(H))]);b=list(-off)
    for n in np.r_[np.eye(3),np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]])]:
        w=np.outer(n,n)[None];rows.append(np.r_[-flat(w)[0],0.]);b.append(w[0,2,2])
    best=-np.inf;bestw=None;ev=None
    for _ in range(32):
        opt=linprog([0,0,0,0,0,1],A_ub=rows,b_ub=b,bounds=[(None,None)]*6,method='highs')
        if not opt.success:raise ArithmeticError(opt.message)
        w=np.maximum(0,-opt.ineqlin.marginals[:len(aa)]);w/=sum(w)
        M=np.einsum('i,ijk->jk',w,aa);d=np.linalg.eigvalsh(M)
        if d[0]>best:best=d[0];bestw=w.copy();ev=d
        p,q,j,k,l,_=opt.x;S=np.array([[p,j,k],[j,q,l],[k,l,1-p-q]])
        dd,V=np.linalg.eigh(S)
        if dd[0]>=-1e-9:break
        n=V[:,0];a=np.outer(n,n)[None];rows.append(np.r_[-flat(a)[0],0.]);b.append(a[0,2,2])
    live=np.flatnonzero(bestw>0)
    return dict(mean_eigenvalues=ev.tolist(),epsilon_lower=max(0.,float(best-1)),
                selected=live.tolist(),weights=bestw[live].tolist())


def rational_certificate(A,weights,built):
    from fractions import Fraction as Q
    w=[Q.from_float(float(x)) for x in weights];sw=sum(w);w=[x/sw for x in w]
    M=[[sum(ww*m[i][j] for ww,m in zip(w,A)) for j in range(3)] for i in range(3)]
    def good(L):
        a,b,c=M[0];d,e=M[1][1:];f=M[2][2]
        a-=L;d-=L;f-=L
        return a>0 and a*d>b*b and a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b>0
    left=Q(-1);right=Q(1+int(max(1.,np.ceil(built))))
    for _ in range(42):
        m=(left+right)/2
        if good(m):left=m
        else:right=m
    return dict(lower_rational=str(left),epsilon_lower=float(left-1),weight_mass_rational=str(sum(w)),
                matrix=[[str(x) for x in row] for row in M])


def exact_witnesses(T,G,P,idx):
    from fractions import Fraction as Q
    H=P@P.transpose(0,2,1);h,V=np.linalg.eigh(H)
    L=np.linalg.inv(np.linalg.cholesky(G));ray=(L.transpose(0,2,1)@V)[:,:,1]
    # Use a dyadic ray at each point, then divide its exact tensor by its exact reference length squared.
    t=np.einsum('ni,nij->nj',ray,T);mass=np.einsum('ni,nij,nj->n',ray,G,ray)
    pp=t[:,:,None]*t[:,None,:]/mass[:,None,None]
    one=np.trace(pp,axis1=1,axis2=2)[:,None,None]*np.eye(3)-pp
    two=P.transpose(0,2,1)@P
    out={}
    for label,mat in (('one',one),('two',two)):
        w=plane(mat);ids=w['selected'];mats=[]
        for k in ids:
            qi=Q.from_float
            A=[[qi(float(T[k,i,j])) for j in range(3)] for i in range(2)]
            a,b,d=(qi(float(G[k,0,0])),qi(float(G[k,0,1])),qi(float(G[k,1,1])))
            if G[k,0,1]!=G[k,1,0] or a<=0 or a*d<=b*b:raise ArithmeticError('Reference rational Gram not symmetric positive')
            if label=='two':
                mats.append([[(d*A[0][i]*A[0][j]-b*(A[1][i]*A[0][j]+A[0][i]*A[1][j])+a*A[1][i]*A[1][j])/(a*d-b*b)
                               for j in range(3)] for i in range(3)])
            else:
                v0,v1=map(lambda t:qi(float(t)),ray[k])
                den=a*v0*v0+2*b*v0*v1+d*v1*v1
                c=[v0*A[0][i]+v1*A[1][i] for i in range(3)];tr=sum(t*t for t in c)
                mats.append([[((tr if i==j else 0)-c[i]*c[j])/den for j in range(3)] for i in range(3)])
        exact=rational_certificate(mats,w['weights'],w['mean_eigenvalues'][0])
        out[label]=dict(indices=idx[ids].tolist(),weights=w['weights'],rays=ray[ids].tolist(),**exact)
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['physical_plane'];rows=[];clock=time.perf_counter()
    def emit(kind,data):
        rows.append(dict(kind=kind,**data));(out/'summary.json').write_text(json.dumps(dict(rows=rows)))
        print('FIXED_SPATIAL_PLANE',kind,json.dumps(data),flush=True)
    with np.load(folder/'whole-time-angular-scalar-world.npz') as z:e=z['direction']
    selected=[]
    for lev in op['levels']:
        for j in op['times']:
            P,A,lam,x,u=fields(folder/f'angular-scalar-world-{lev}-{j}.npz')
            E=scalar_floor(P,e);peak=np.max(abs(lam-1),axis=1);source=peak.argmax()
            rng=np.random.default_rng(2405+j);idx=set(rng.choice(len(P),min(220,len(P)),replace=False).tolist())
            for c in np.r_[np.eye(3),directions().mean(axis=1)]:
                c=c/np.linalg.norm(c)
                for q in (scalar_floor(P,c),np.einsum('i,nij,j->n',c,A,c)):
                    idx.update(np.argsort(q)[-12:].tolist())
            idx=np.asarray(sorted(idx));a=plane(A[idx]);b=cover(P[idx],op['depth'])
            a['selected']=idx[np.asarray(a['selected'])].tolist()
            with np.load(folder/f'angular-scalar-world-{lev}-{j}.npz') as zz:Tex=zz['T'][idx];Gex=zz['reference_G'][idx]
            rat=exact_witnesses(Tex,Gex,P[idx],idx)
            (out/f'exact-stress-{lev}-{j}.json').write_text(json.dumps(rat))
            emit('rational',dict(level=lev,step=j,**{tag:dict(epsilon_lower=d['epsilon_lower'],lower_rational=d['lower_rational'],terms=len(d['weights'])) for tag,d in rat.items()}))
            emit('per_frame',dict(level=lev,step=j,n=len(x),sites=len(idx),direction=e.tolist(),native_peak=float(peak[source]),
                     current_direction_floor=float(E.max()),native_worst_zfree_floor=float(E[source]),current_direction_worst=dict(
                     x=float(x[E.argmax()]),u=float((u[E.argmax()]-j*np.pi/32)%(2*np.pi))),plane=a,all_one_direction=b))
            np.savez_compressed(out/f'fixed-plane-witness-{lev}-{j}.npz',local_index=idx,x=x[idx],u=u[idx],P=P[idx],A=A[idx],current_e=e,
                eig=lam[idx],plane_weights=a['weights'],plane_witness_indices=a['selected'])
            if lev==op['levels'][-1]:selected.append((P[idx],A[idx],Tex,Gex,1000000*j+idx))
    P=np.concatenate([f[0] for f in selected]);A=np.concatenate([f[1] for f in selected])
    rat=exact_witnesses(np.concatenate([t[2] for t in selected]),np.concatenate([t[3] for t in selected]),P,np.concatenate([t[4] for t in selected]))
    (out/'exact-stress-all-selected-times.json').write_text(json.dumps(rat))
    emit('one_direction_for_all_retained_times',dict(plane=plane(A),one=cover(P,op['depth']),
         exact={k:dict(epsilon_lower=x['epsilon_lower'],lower_rational=x['lower_rational'],terms=len(x['weights'])) for k,x in rat.items()}))
    emit('complete',dict(seconds=time.perf_counter()-clock,files=[dict(name=p.name,bytes=p.stat().st_size,
       sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))


if __name__=='__main__':main()
