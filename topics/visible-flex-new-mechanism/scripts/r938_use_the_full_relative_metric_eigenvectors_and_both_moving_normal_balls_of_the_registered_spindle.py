"""Exchange full-grid geometric witnesses on the fixed registered spindle."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog

import r938_fit_a_single_tilted_spindle_receiver_and_both_material_labels_with_the_complete_free_cartesian_annulus as parent

joint=parent.joint


def extremal_subset(full,x,shape,opt,escalation):
    """Keep a background grid, all families' peaks and actual endpoints of closest normal balls."""
    state=full.state(x)
    _,_,N,_,E,_,K,_=joint.ex.features(state['W'],state['p'],state['lam'])
    idx=np.arange(len(full.t))
    row,col=np.unravel_index(idx,shape)
    selected=set(idx[(row%opt['sample_radial']==0)&(col%opt['sample_angular']==0)].tolist())
    count=opt['peak_sites']*(1+escalation)
    bins=(np.floor(10*full.t/full.m.L).astype(int)*12
          +np.floor(12*(full.u%(2*np.pi))/(2*np.pi)).astype(int))
    bins=np.minimum(10,np.floor(10*full.t/full.m.L).astype(int))*12+bins%12
    centers=[]
    for field in (1-E[:,0],E[:,1]-1,-K[:,0],K[:,1]):
        ids=np.argsort(-field)
        selected.update(ids[:count].tolist())
        # Independent sectors keep the next peak from appearing on an omitted meridian.
        _,pos=np.unique(bins[ids],return_index=True)
        selected.update(ids[pos].tolist());centers.append(int(ids[0]))
    r=state['pole']/5
    _,pairs=joint.sp.balls(state['W'][0],N,state['hard'],r)
    half=len(full.t)+len(state['hard'][0])
    for a,b,_ in pairs:
        for j in (a%half,b%half):
            if j<len(idx):centers.append(int(j));selected.add(int(j))
    for j in centers:
        ds=(full.t-full.t[j])/(.02*full.m.L)
        du=np.angle(np.exp(1j*(full.u-full.u[j])))/.10
        selected.update(np.argsort(ds*ds+du*du)[:opt['neighbours']].tolist())
    return np.array(sorted(selected),int),dict(sites=centers,normal_pairs=pairs)


def spectral_rows(g,x,opt):
    raw,values,tags=g.derivative_rows(x,opt)
    st=g.state(x);n=len(g.t);blocks=raw[:3*n].reshape(3,n,g.m.n)
    if not np.array_equal(tags[:3*n],np.repeat(np.arange(3),n)):raise RuntimeError('Mixed preliminary metric row order')
    _,_,_,_,E,V,_,_=joint.ex.features(st['W'],st['p'],st['lam'])
    direction=np.linalg.solve(st['J'],V/np.stack((st['lam'],st['p']),axis=1)[:,:,None])
    add=[];res=[]
    for k,sign in ((0,-1),(1,1)):
        a=g.lam0*direction[:,0,k];b=g.p0*direction[:,1,k]
        row=a[:,None]**2*blocks[0]+(2*a*b)[:,None]*blocks[1]+b[:,None]**2*blocks[2]
        # The coordinate-only columns are precisely minus the target-form variation.
        # The world-only columns are the variation of the first form.
        row[:,6:7+2*g.m.block]*=E[:,k,None]
        add.append(sign*row);res.append(sign*(E[:,k]-1))
    return np.vstack([raw,*add]),np.concatenate([values,*res]),np.r_[tags,np.repeat([6,7],n)]


def differential_check(g,x,D,F):
    v=np.sin(.447*(np.arange(len(x))+1));v[:7]=0;eps=1e-7
    def ev(y):
        st=g.state(y);return joint.ex.features(st['W'],st['p'],st['lam'])[4]
    E=ev(x);pick=(E[:,1]-E[:,0])>.015
    if not np.any(pick):raise ValueError('No resolved principal metric rays')
    fd=(ev(x+eps*v)-ev(x-eps*v))/(2*eps)
    return [float(np.max(np.abs(sg*fd[pick,k]-(D[F==6+k]@v)[pick]))) for k,sg in ((0,-1),(1,1))]


def directions(m,D,r,tags,S,op,trust):
    """One target-specific Newton column per family, followed by a small common-descent LP."""
    D=D[:,7:];reg=S[:,7:];groups=8;weights=np.zeros(len(r));R=np.zeros((len(r),groups))
    upper=np.zeros(groups);active=[]
    for f in range(groups):
        ids=np.flatnonzero(tags==f)
        if not len(ids):continue
        vals=np.abs(r[ids]) if f<3 else np.maximum(r[ids],0)
        upper[f]=max(vals);den=max(upper[f],.008)
        weights[ids]=op['family_weight'][f]*(.12+(vals/den)**2)/np.sqrt(len(ids))
        R[ids,f]=r[ids] if f<3 else vals
        active.extend(ids[np.argsort(-vals)[:op['active_per_family']]].tolist())
    A=D*weights[:,None];C=cho_factor(A.T@A+reg.T@reg+op['ridge']*np.eye(D.shape[1]),check_finite=False)
    d=cho_solve(C,-A.T@(weights[:,None]*R),check_finite=False)
    bounds=np.repeat(op['field_steps'],m.block)*trust
    normalize=np.max(abs(d)/bounds[:,None],axis=0)
    d/=np.maximum(1.,normalize)[None,:]
    candidates=[('weighted_eight_family_newton',d@np.ones(groups))]
    # Retain the projected gradients and a second, less regularized descent of each actual extremum.
    for f in (3,4,5,6,7):
        ix=np.flatnonzero(tags==f)
        if len(ix):
            top=ix[np.argsort(-r[ix])[:op['subgradient_sites']]]
            g=cho_solve(C,-np.mean(D[top],axis=0),check_finite=False)
            g/=max(1.,float(max(abs(g)/bounds)))
            d=np.c_[d,g]
    active=np.array(active,int);ix=tags[active];signed=np.where(ix<3,np.where(r[active]<0,-1,1),1)
    a=(D[active]@d)*signed[:,None];rr=r[active]*signed
    # Each of the four full-geometry families has its own present bound.
    # The two eigenvalues share the same current spectral norm.
    cap=upper.copy();cap[6:]=max(upper[6:]);priority=op['common_descent_priority']
    charge=np.array([priority[k] for k in ix])*np.maximum(cap[ix],.004)
    both=ix<3
    ub=np.vstack((np.c_[a,charge],np.c_[-a[both],charge[both]],np.c_[d,np.zeros(len(d))],np.c_[-d,np.zeros(len(d))]))
    rhs=np.r_[cap[ix]-rr,cap[ix[both]]+rr[both],bounds,bounds]
    lim=[(-4,4)]*d.shape[1]+[(0,1)]
    sol=linprog(np.r_[np.zeros(d.shape[1]),-1.],A_ub=ub,b_ub=rhs,bounds=lim,method='highs')
    if sol.success:candidates.append(('projected_common_descent',d@sol.x[:-1]))
    vectors=[]
    for name,z in candidates:
        z=z/max(1.,float(max(abs(z)/bounds)))
        if np.max(abs(z))>1e-15:vectors.append((name,np.r_[np.zeros(7),z]))
    return vectors,dict(success=bool(sol.success),message=str(sol.message),finite_descent=float(sol.x[-1]) if sol.success else None,
        peaks=upper.tolist(),lp_rows=len(rhs),basis_columns=d.shape[1])


def measures(reps):
    return np.asarray([[w['gram'],w['k_diameter_lower']/10-1,
        5*w['penetration'][0]/w['pole_height'],5*w['penetration'][1]/w['pole_height']] for w in reps])


def summarize(g,x):
    v=g.read(x)
    for k in ('gram','curvature','min_area','maximum_center_radius'):
        if not np.isfinite(v[k]):raise ValueError('Nonfinite physical diagnostic')
    return v
