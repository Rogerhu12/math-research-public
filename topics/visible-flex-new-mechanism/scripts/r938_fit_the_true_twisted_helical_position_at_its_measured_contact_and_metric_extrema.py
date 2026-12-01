"""Fit actual nonlinear helical time arcs at the existing geometric and contact extrema."""
import numpy as np
from scipy.optimize import least_squares
from r938_nonlinear_helical_time_with_two_exact_endpoint_fields import position

def stages(controls,pivot,width):
    # A signed angle, an axis-dependent spin, two transient differential spins,
    # and a transverse-dependent dilation with drift. All are genuine global
    # ambient maps. The final three coordinates describe a positive material clock.
    v=np.asarray(controls)
    if v.shape!=(17,):raise ValueError('unexpected space-time control packet')
    z=0.
    return [
        ('twist',0,pivot,width,(v[0],v[1],z,v[2])),
        ('twist',2,pivot,width,(v[3],v[4],v[5],z)),
        ('twist_pulse',1,pivot,width,(v[6],v[7],v[8],z)),
        ('dilation_pulse',0,pivot,width,(v[9],v[10],v[11],z,z,v[12],v[13],z))
    ],v[14:17]

def marked_sites(mesh,rows,number=68):
    look={tuple(k):i for i,k in enumerate(mesh.labels)}
    active=set();pairs=set()
    for row in rows:
        for label in (row['gram_peak'][0],row['minimum'][0],row['curvature'][1],
                      row['component'][0],*row['balls'][1:3]):
            if tuple(label) in look:active.add(look[tuple(label)])
        a,b=[tuple(v) for v in row['balls'][1:3]]
        if a in look and b in look:
            p,q=look[a],look[b]
            # Both directions have independent normals. Numerically coincident
            # labels use the integrated full observation after the proposed step.
            if (p,q) not in mesh.short.index and (q,p) not in mesh.short.index and (p,q) not in mesh.short.same and (q,p) not in mesh.short.same:
                pairs.add((p,q));pairs.add((q,p))
    active.update(np.linspace(0,len(mesh.s)-1,min(number,len(mesh.s)),dtype=int).tolist())
    ids=np.asarray(sorted(active),int);loc={i:k for k,i in enumerate(ids)}
    return ids,[(loc[i],loc[j]) for i,j in sorted(pairs)]

def pack_cover(shells,edge,records,anchors):
    bundles=[]
    for shell in shells:
        m=shell.mesh
        left,_=shell.fetch_node(edge);right,_=shell.fetch_node(edge+1)
        ids,pairs=marked_sites(m,records)
        W=m.W[ids];old=m.f[ids]
        dual=np.linalg.solve(m.g[ids],old[:,1:3]);gamma=old[:,3:]@dual.transpose(0,2,1)
        bundles.append((m.material[ids],left[ids],right[ids],W,gamma,pairs))
    # The same spatial origin and scale are used for ALL material charts/grids.
    aa,bb=anchors
    pivot=.5*(aa[:,0].mean(axis=0)+bb[:,0].mean(axis=0))
    cloud=np.r_[aa[:,0],bb[:,0]]-pivot
    width=max(.06,float(np.sqrt(np.mean(np.sum(cloud*cloud,axis=1)))))
    return bundles,pivot,width

def residual(coeff,bundles,pivot,width,rad,penalty,origin):
    params,clock=stages(coeff,pivot,width)
    pieces=[]
    for raw,left,right,W,gamma,pairs in bundles:
        for h in (.19,.5,.81):
            Y=position(left,right,raw,h,params,clock)
            T=W@Y[:,1:3];G=T@T.transpose(0,2,1)
            gram=G-np.eye(2)
            scale=1./np.sqrt(len(Y))
            pieces.append(scale*gram[:,[0,0,1],[0,1,1]].ravel())
            S,V=np.linalg.eigh(G)
            pieces.append(.7*scale*np.maximum(.55-S[:,0],0.))
            n=np.cross(T[:,0],T[:,1])
            size=np.linalg.norm(n,axis=1)
            # This is a regularized proposal only. Singularities are measured by
            # the original complete field on both nets before any accepted step.
            n/=np.maximum(size,1.e-11)[:,None]
            H=Y[:,3:]-gamma@Y[:,1:3]
            h3=np.einsum('nkd,nd->nk',H,n)
            II=W@h3[:,[0,1,1,2]].reshape(-1,2,2)@W.transpose(0,2,1)
            inv=(V*np.maximum(S,1.e-8)[:,None,:]**-.5)@V.transpose(0,2,1)
            curv=np.linalg.eigvalsh(inv@II@inv)
            pieces.append(.75*scale*(np.sign(curv)*np.maximum(rad*abs(curv)-.83,0)).ravel())
            for i,j in pairs:
                d=Y[j,0]-Y[i,0];l2=d@d
                ratio=2*rad*(n[i]@d)/max(l2,1.e-12)
                pieces.append(np.array([.85*np.sign(ratio)*max(0.,abs(ratio)-.86)]))
    pieces.append(penalty*(coeff-origin))
    return np.concatenate(pieces)

def propose(shells,edge,records,seed,radius,trust,frozen_frame=None):
    L,_=shells[-1].fetch_node(edge);R,_=shells[-1].fetch_node(edge+1)
    bundles,pivot,width=pack_cover(shells,edge,records,(L,R))
    if frozen_frame is not None:pivot,width=frozen_frame
    origin=np.asarray(seed,dtype=float)
    lower=np.maximum(-1.25,origin-trust);upper=np.minimum(1.25,origin+trust)
    fun=lambda c:residual(c,bundles,pivot,width,radius,.045,origin)
    result=least_squares(fun,origin,bounds=(lower,upper),max_nfev=8,ftol=1.e-6,xtol=1.e-7,gtol=1.e-7)
    return result.x,pivot,width,dict(cost=float(result.cost),initial_half_squared_residual=float(np.dot(fun(origin),fun(origin))/2),
        nfev=int(result.nfev),status=int(result.status),message=result.message,
        material_sites=[len(b[0]) for b in bundles],directed_partner_rows=[len(b[-1]) for b in bundles],
        fractions=[.19,.5,.81],maximum_coordinate_change=float(max(abs(result.x-origin))))
