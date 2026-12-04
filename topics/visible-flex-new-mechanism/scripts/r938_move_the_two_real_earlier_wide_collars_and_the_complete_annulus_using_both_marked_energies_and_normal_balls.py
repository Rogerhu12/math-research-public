"""Select actual spatial amplitudes with the two marked energy stresses, measured short chords and both thin collars."""
import numpy as np
from scipy.linalg import lstsq
from scipy.spatial import cKDTree
import r938_compute_the_two_marked_annular_trial_energies_their_exact_boundary_pairing_and_their_physical_stresses as trial
import r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric as shape
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as iso

def pick_patches(W,x,u,L,limit,tag):
    x,u=np.broadcast_arrays(x,u)
    data=shape.curvature(W)
    k=data[3]
    ranked=np.argsort(-np.max(abs(k),axis=1))
    selected=[]
    for i in ranked:
        r,c=np.unravel_index(i,x.shape);xx=float(x[r,c]);vv=float(u[r,c])
        if xx<=2e-5 or xx>=1-2e-5:continue
        width=min(.81*xx,.81*(1-xx),(.035 if tag=='main' else .014))
        arc=.58
        if any(abs(xx-w[0])<.65*max(w[2],width) and abs((vv-w[1]+np.pi)%(2*np.pi)-np.pi)<.5*arc for w in selected):continue
        N=data[1][i]
        selected.append([xx,vv,width,arc,*N])
        if len(selected)>=limit:break
    return selected

def columns(x,v,o,patches,paired=False):
    B=shape.basis_values(x,v,o['breaks'],o['modes'],paired)
    # Each global scalar displaces in one of the three fixed Cartesian directions.
    base=(B[...,None,None]*np.eye(3)).reshape(B.shape[:-1]+(-1,3))
    local=[trial.patch(x,v,*p[:4],paired)[...,None]*np.asarray(p[4:]) for p in patches]
    if not local:return base
    return np.concatenate((base,np.stack(local,axis=-2)),axis=-2)

def add(W,C,z,L):
    delta=np.einsum('i...jc,j->i...c',C,z,optimize=True)
    delta[[1,4]]/=L;delta[3]/=L*L
    return W+delta

def contacts(W,fixed,r,count):
    X,N,_,_,_=shape.curvature(W);p=X[0]
    mx=np.vstack((p,fixed[0]));mn=np.vstack((N,fixed[1]))
    ref=np.array([1.,1.,-1.]);xx=np.vstack((mx,mx*ref));nn=np.vstack((mn,mn*ref));n=len(mx)
    tree=cKDTree(xx)
    rows=[]
    for sign in (-1,1):
        c=xx+sign*r*nn
        d,j=tree.query(c,k=2)
        use=np.where(j[:,0]!=np.arange(len(xx)),0,1)
        jj=j[np.arange(len(xx)),use];dd=d[np.arange(len(xx)),use]
        pen=1-dd/r
        for i in np.argsort(-pen)[:count]:
            rows.append((sign,int(i),int(jj[i]),(xx[jj[i]]-c[i])/max(dd[i],1e-13),float(pen[i])))
    def variation(dW):
        D=dW.reshape(6,-1,3)
        n0=np.cross(D[2],X[1])+np.cross(X[2],D[1])
        dN=(n0-iso.dot(n0,N)[:,None]*N)/np.linalg.norm(np.cross(X[2],X[1]),axis=1)[:,None]
        def gather(field,i):
            j=i%n
            if j>=len(field):return np.zeros(3)
            return field[j]*(ref if i>=n else 1.)
        return np.array([-unit@(gather(D[0],j)-gather(D[0],i)-sg*r*gather(dN,i))/r for sg,i,j,unit,_ in rows])
    return np.array([v[-1] for v in rows]),variation

def direction(grids,cols,chain,L,fixed,r,path_r,o,b):
    W=grids[0]
    model=trial.Pair(W,L,b,trial.UnitInterval())
    body=[shape.curvature(g) for g in grids]
    sides=[]
    for data in body:
        k=data[3];ids=np.argsort(-abs(k).max(axis=1))[:o['bend_sites']]
        sides.append((ids,np.argmax(abs(k[ids]),axis=1)))
    def curvdata():
        return np.concatenate([g[3][ix,j] for g,(ix,j) in zip(body,sides)])
    ks=curvdata()
    pp,vcontact=contacts(W,fixed,r,o['ball_sites'])
    ix=np.array(chain['indices']);xp=W[0,ix[:,0],ix[:,1]];edge=np.diff(xp,axis=0)
    length=np.linalg.norm(edge,axis=1)
    denom=length*np.sqrt(np.maximum(1-(length/(2*path_r))**2,1e-12))
    units=edge/np.maximum(denom[:,None],1e-13)
    report=model.report
    loggap=np.log(max(1e-12,report['product_ratio']))
    fv=model.values[0,:,1].reshape(b.shape)-b.v[None,:]
    fvr=fv[[0,-1]];fvr=fvr-fvr.mean(axis=1,keepdims=True)
    R=np.r_[o['energy']*loggap,o['mark']*fvr.ravel()/np.sqrt(fvr.size),
        o['bend']*np.maximum(abs(ks)*r-.96,0)/np.sqrt(len(ks)),
        o['balls']*np.maximum(pp,0)/np.sqrt(len(pp)),o['path']*min(0.,chain['value']/L-1)]
    jac=[]
    P,I,inv,A=model.h.info
    for j in range(cols[0].shape[-2]):
        delta=[c[...,j,:].copy() for c in cols]
        dP=np.stack((delta[0][1],delta[0][2]),axis=-2).reshape(-1,2,3)
        _,dA=iso.tensor_variation(P,inv,A,dP)
        dc,_=model.h.response(dA)
        da=(b.mats[0]@dc[:,1]).reshape(b.shape)[[0,-1]]
        da-=da.mean(axis=1,keepdims=True)
        for d in delta:d[[1,4]]/=L;d[3]/=L*L
        dk=np.concatenate([shape.dcurv(d,z)[ix,jj] for d,z,(ix,jj) in zip(body,delta,sides)])
        dl=np.sum(units*np.diff(delta[0][0,ix[:,0],ix[:,1]],axis=0))
        jac.append(np.r_[o['energy']*model.logproduct_gradient(dP),o['mark']*da.ravel()/np.sqrt(da.size),
            o['bend']*r*np.sign(ks)*dk/np.sqrt(len(ks)),o['balls']*vcontact(delta[0])/np.sqrt(len(pp)),o['path']*dl/L])
    M=np.array(jac).T
    reg=o['ridge']*(.025+np.linalg.norm(M,axis=0))
    step=lstsq(np.vstack((M,np.diag(reg))),np.r_[-R,np.zeros(len(reg))],lapack_driver='gelsy')[0]
    maxima=np.max([np.linalg.norm(add(np.zeros_like(g),c,step,L).reshape(6,-1,3),axis=2).max(axis=1) for g,c in zip(grids,cols)],axis=0)
    fac=min(1.,float(np.min(np.asarray(o['trust'])/np.maximum(maxima,1e-15))))
    return step*fac,dict(pre=report,score=float(np.linalg.norm(R)),trust_scale=fac,maxima=maxima.tolist(),columns=int(len(step)))
