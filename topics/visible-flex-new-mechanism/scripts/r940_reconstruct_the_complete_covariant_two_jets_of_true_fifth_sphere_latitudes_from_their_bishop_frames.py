"""Match actual closed spatial latitude shapes to the frozen first form and Gauss curvature of the initial cap."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import diags,vstack
from scipy.sparse.linalg import lsmr


def dot(a,b):
    return np.sum(a*b,axis=-1)


def unit(a):
    n=np.linalg.norm(a,axis=-1)
    return a/np.maximum(n,1e-18)[...,None],n


def bishop_rates(T,W,ell):
    """Turn of the actual conormal after parallel transport on each approximate tangent indicatrix arc."""
    T1=np.roll(T,-1,axis=1);W1=np.roll(W,-1,axis=1);v=np.cross(T,T1)
    denom=1+dot(T,T1)
    if np.min(denom)<.02:raise ArithmeticError('unresolved antipodal tangents on a material ring')
    PW=W+np.cross(v,W)+np.cross(v,np.cross(v,W))/denom[...,None]
    angles=np.arctan2(dot(T1,np.cross(PW,W1)),dot(PW,W1))
    ds=(ell+np.roll(ell,-1,axis=1))/(2*ell.shape[1])
    return (angles+np.roll(angles,1,axis=1))/(ds+np.roll(ds,1,axis=1)),angles


def initial_geometry(z):
    A=z[...,1:3,:];G=A@A.swapaxes(-1,-2);whiten=np.linalg.inv(np.linalg.cholesky(G))
    N,_=unit(np.cross(A[...,1,:],A[...,0,:]))
    T,ell=unit(A[...,1,:]);al=dot(A[...,0,:],T);W,be=unit(A[...,0,:]-al[...,None]*T)
    h=z[...,3:,:]@N[...,None];h=h[...,0]
    K=(h[...,0]*h[...,2]-h[...,1]**2)/np.linalg.det(G)
    kg=dot(z[...,5,:],W)/ell**2
    gamma=z[...,3:,:]@A.swapaxes(-1,-2)@np.linalg.inv(G)
    return A,whiten,al,be,ell,kg,K,gamma,N


def radial_targets(z,z0,r):
    A,H,al,be,ell,kg,K,gamma,N0=initial_geometry(z0)
    T,speed=unit(z[...,2,:]);Aw=z[...,1,:];Wold,_=unit(Aw-dot(Aw,T)[...,None]*T)
    Nold=np.cross(T,Wold);S=z[...,5,:]/speed[...,None]**2
    P,raw_curv=unit(S-dot(S,T)[...,None]*T)
    P=np.where((raw_curv>1e-6)[...,None],P,Wold)
    # Target speed ell on the current tangent indicatrix. Its primitive may fail to close:
    # that deficit is recorded and only the global, integrable fitted field is used as a surface.
    curv=raw_curv*speed/ell
    B=np.cross(T,P);c=1/r
    orig=dot(S,Nold);nmin=r*np.maximum(K,0)
    gap=curv**2-kg**2
    # Read the actual nearby oriented normal to choose a physical search direction.
    # Possible changes of the exact sign at zero and unresolved grid cells are kept as such.
    sign=np.where(orig<0,-1.,1.)
    scaled=np.minimum(c,np.maximum(np.sqrt(np.maximum(gap,0)),np.maximum(nmin,.018*c)))
    n=sign*scaled;kappa=np.hypot(kg,n)
    W=(kg[...,None]*P-n[...,None]*B)/kappa[...,None];N=np.cross(T,W)
    q,angles=bishop_rates(T,W,ell)
    # Outside the exact Gauss budget, clip K for the proposed field only and retain the original failed amount.
    Kuse=np.clip(K,-c*c,c*c);lo=np.maximum(0.,-(c+scaled)*(scaled+Kuse/c))
    hi=np.maximum(lo,(c-scaled)*(scaled-Kuse/c));qa=np.sign(q)*np.sqrt(np.clip(q*q,lo,hi))
    p=(Kuse+qa*qa)/n
    d1=np.stack([al[...,None]*T+be[...,None]*W,ell[...,None]*T],axis=-2)
    h=np.stack((al**2*n+2*al*be*qa+be**2*p,ell*(al*n+be*qa),ell**2*n),axis=-1)
    target2=h[...,None]*N[...,None,:]
    G=A@A.swapaxes(-1,-2);test=H@(d1@d1.swapaxes(-1,-2)-G)@H.swapaxes(-1,-2)
    gauss=(h[...,0]*h[...,2]-h[...,1]**2)/np.linalg.det(G)
    gerr=np.max(abs(test));kerr=np.max(abs(gauss-Kuse)/(1+abs(Kuse)))
    if max(gerr,kerr)>3e-7:raise ArithmeticError(('target material jets algebra',gerr,kerr))
    phases=np.arange(64)/64
    screens=[]
    for rr in range(len(ell)):
        p0=np.r_[0.,np.cumsum((ell[rr]+np.roll(ell[rr],-1))*.5)]
        p1=np.r_[0.,np.cumsum((speed[rr]+np.roll(speed[rr],-1))*.5)]
        length_scale=p0[-1]/p1[-1];a0=p0[:-1]/p0[-1];a1=p1/p1[-1]
        kk=np.interp((a0[:,None]+phases)%1,a1,np.r_[raw_curv[rr],raw_curv[rr,0]])/length_scale
        squared_n=kk**2-kg[rr,:,None]**2
        lower=(r*np.maximum(K[rr],0.))**2
        error=np.maximum(lower[:,None]-squared_n,squared_n-c*c).max(axis=0)/(c*c)
        jj=int(np.argmin(error));screens.append([float(phases[jj]),float(error[jj])])
    report=dict(raw_similarity_phase_focal_screen=screens,
        primitive_closure_error=float(np.linalg.norm(np.mean(ell[...,None]*T,axis=1),axis=-1).max()),
        max_unit_tangent_turn=float(np.max(abs(angles))),relative_gram_identity=float(gerr),
        relative_gauss_identity=float(kerr),over_target_curvature=float(np.max(abs(K))*r*r),
        strictly_imaginary_normal_curvature=int((gap<0).sum()),wrong_principal_cap=int((gap>c*c).sum()),
        positive_gauss_magnitude_gap=int(((K>0)&(gap<nmin**2)).sum()),twist_budget_fail=int(((q*q>hi)|(q*q<lo)).sum()),
        singular_sample=int((curv<=1e-6).sum()),maximum_bishop_twist=float(abs(q).max()))
    return d1,target2,H,gamma,report


def compatible_field(z,z0,basis,r):
    d1,h,H,gamma,report=radial_targets(z,z0,r)
    rows=z.shape[0]*z.shape[1];z=z.reshape(rows,6,3);d1=d1.reshape(rows,2,3);h=h.reshape(rows,3,3)
    H=H.reshape(rows,2,2);gamma=gamma.reshape(rows,3,2)
    pos,*diff=basis;d1mat=diff[:2];d2mat=diff[2:]
    cov=[d2mat[i]-diags(gamma[:,i,0])@d1mat[0]-diags(gamma[:,i,1])@d1mat[1] for i in range(3)]
    xyz2=z[:,3:]-np.einsum('nji,nik->njk',gamma,z[:,1:3])
    m1=[sum(diags(H[:,i,a])@d1mat[a] for a in range(2)) for i in range(2)]
    rhs1=H@(d1-z[:,1:3]);m2=[];rhs2=[]
    for i,j in ((0,0),(0,1),(1,1)):
        w=np.stack((H[:,i,0]*H[:,j,0],H[:,i,0]*H[:,j,1]+H[:,i,1]*H[:,j,0],H[:,i,1]*H[:,j,1]),axis=1)
        fac=np.sqrt(2.) if i!=j else 1.
        m2.append(fac*sum(diags(w[:,i0])@cov[i0] for i0 in range(3)))
        rhs2.append(fac*np.einsum('ni,nij->nj',w,h-xyz2))
    ctr=[];iterations=[]
    for curvature_weight in (.24,.85):
        alpha=curvature_weight*r
        matrix=vstack([.6*pos,*m1,*[alpha*x for x in m2]],format='csr')
        rhs=np.concatenate([np.zeros((rows,3)),rhs1[:,0],rhs1[:,1],*[alpha*v for v in rhs2]],axis=0)
        scale=np.maximum(np.sqrt(np.asarray(matrix.power(2).sum(axis=0)).ravel()),.002);op=matrix@diags(1/scale)
        sol=[lsmr(op,rhs[:,j],atol=2e-7,btol=2e-7,maxiter=280) for j in range(3)]
        ctr.append(np.stack([w[0]/scale for w in sol],axis=1));iterations.append([w[2] for w in sol])
    report['krylov_iterations']=iterations
    return ctr,report


def interpolate(times,coef,t):
    j=min(len(times)-2,max(0,np.searchsorted(times,t,'right')-1))
    s=(t-times[j])/(times[j+1]-times[j]);return (1-s)*coef[j]+s*coef[j+1]


def solve(actual,grid,cylinder,r,output,archive,times,contact,basis):
    saved=np.load(archive);times=np.asarray(times)
    if not np.array_equal(saved['times'],times):raise ValueError('physical continuation clock differs')
    previous=json.loads((archive.parent/'simultaneous-physical-lorentz-windows-on-the-recovered-nonrigid-latitudes.json').read_text())
    if not previous['fresh']:raise ValueError('actual independent parent unavailable')
    baseline=np.max([q['base'] for q in previous['fresh']],axis=0)
    selected=np.max([q['candidate'] for q in previous['fresh']],axis=0)
    def merit(m):return m[0]+1.6*max(0.,m[1]-1.)+1.4*max(0.,m[2]-1.)+3.*max(0.,m[3])
    hot=[]
    for row in previous['fresh']:hot.extend(row['material'])
    probe=grid(13,29,.417,hot);BB=basis.matrix(probe);fixed_probe=actual(0.,probe)
    co=saved['coefficients'];levels=(0.,.5,1.);edges=[]
    # The selected knot controls are real Cartesian coefficients.
    # Price both directions of every edge with the actual interpolated positions and teeth.
    node=np.zeros((len(times),len(levels)))
    for j,t in enumerate(times):
        z=actual(float(t),probe);cy=cylinder(float(t),probe);dz=np.stack([v@co[j] for v in BB],axis=1)
        for a,gain in enumerate(levels):node[j,a]=merit(contact(z+gain*dz,fixed_probe,r,cy)[0])
    for j in range(len(times)-1):
        peak=np.maximum(node[j,:,None],node[j+1,None,:]);avg=(node[j,:,None]+node[j+1,None,:])/2
        for u in (.25,.5,.75):
            t=(1-u)*times[j]+u*times[j+1];z=actual(float(t),probe);cy=cylinder(float(t),probe)
            dd0=np.stack([v@co[j] for v in BB],axis=1);dd1=np.stack([v@co[j+1] for v in BB],axis=1)
            for a,first in enumerate(levels):
                for b,last in enumerate(levels):
                    value=merit(contact(z+(1-u)*first*dd0+u*last*dd1,fixed_probe,r,cy)[0])
                    peak[a,b]=max(peak[a,b],value);avg[a,b]+=value
        edges.append((peak,avg*(times[j+1]-times[j])/4))
    bottleneck=np.array([0.,np.inf,np.inf])
    for peak,avg in edges:bottleneck=np.min(np.maximum(bottleneck[:,None],peak),axis=0)
    opt=float(np.min(bottleneck));cost=np.array([0.,np.inf,np.inf]);prev=[]
    for peak,avg in edges:
        total=np.where(peak<=np.nextafter(opt,np.inf),cost[:,None]+avg,np.inf)
        prev.append(total.argmin(axis=0));cost=total.min(axis=0)
    last=int(np.argmin(cost));chain=[last]
    if not np.isfinite(cost[last]):raise ArithmeticError('no continuation through the measured bottleneck')
    for ptr in prev[::-1]:last=int(ptr[last]);chain.append(last)
    gains=np.asarray(levels)[chain[::-1]];adopted=co*gains[:,None,None]
    def restore(t,q):
        z=actual(float(t),q)
        if t==0:return z
        c=interpolate(times,adopted,t)
        return z+np.stack([m@c for m in basis.matrix(q)],axis=1)
    print('ACTUAL TIME-SLAB PATH OF THE ATTAINED NONRIGID COEFFICIENTS',gains,opt,flush=True)
    y=np.unique(np.r_[.013,.021,.027,.039,.054,.073,.097,.937,.956,.979,(np.arange(34)+.37)/34]);u=(np.arange(107)+.23)/107
    Y,U=np.meshgrid(y,u,indexing='ij');qfit=np.c_[Y.ravel(),U.ravel()]
    B=[basis.product(y,u,d,e) for d,e in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    z0=restore(0.,qfit).reshape(len(y),len(u),6,3);out=Path(output)
    controls=np.zeros((2,len(times),len(basis.keep),3))
    rec=dict(parent_knot_gains=gains.tolist(),parent_space_time_bottleneck=opt,parent_base=baseline.tolist(),parent_candidate=selected.tolist(),fits=[],work=[],fresh=[])
    target=out/'physical-bishop-latitudes-and-simultaneously-fitted-full-covariant-jets.json'
    def save():
        tmp=target.with_suffix('.partial');tmp.write_text(json.dumps(rec,separators=(',',':')));tmp.replace(target)
        np.savez_compressed(out/'two-global-bishop-covariant-latitude-fields.npz',times=times,coefficients=controls,
                            adopted_parent_knot_gains=gains,knots=basis.knots)
    for j,t in enumerate(times):
        raw=restore(t,qfit).reshape(z0.shape) if t else z0
        if t:
            c,report=compatible_field(raw,z0,B,r);controls[:,j]=c
        else:report=radial_targets(raw,z0,r)[-1]
        rec['fits'].append(dict(t=float(t),**report));save()
    hot=[]
    for row in previous['fresh']:hot.extend(row['material'])
    def scan(q,tt,models,key):
        spans=basis.matrix(q);first=restore(0.,q)
        ans={m:dict(model=m,rows=[],feet=[]) for m in models}
        for t in tt:
            world=restore(t,q);cy=cylinder(float(t),q)
            changes=[np.stack([s@interpolate(times,c,t) for s in spans],axis=1) for c in controls]
            for i,gain in models:
                m,info=contact(world+gain*changes[i],first,r,cy)
                ix=int(np.argmax(info['dscore']));jx=int(info['endpoint'][ix])%len(q)
                ans[i,gain]['rows'].append([float(t),*m.tolist()])
                ans[i,gain]['feet'].append([q[np.argmax(info['gram_error'])].tolist(),q[np.argmax(info['focal'])].tolist(),
                                            q[ix].tolist(),q[jx].tolist(),np.asarray(info['where']['material']).tolist()])
        for v in ans.values():v['peak']=np.max(np.asarray(v['rows'])[:,1:],axis=0).tolist()
        rec[key]=list(ans.values());save();return ans
    models=[(0,0.),*[(k,a) for k in range(2) for a in (.0625,.1875,.375,.625,1.)]]
    tw=np.unique(np.r_[times,.92534722222,.99305555556]);work=scan(grid(20,41,.245,hot),tw,models,'work')
    best=sorted(models[1:],key=lambda item:merit(work[item]['peak']))[:3]
    for v in work.values():
        for q in v['feet']:hot.extend(q)
    tt=np.unique(np.r_[tw,(tw[1:]+tw[:-1])/2,.131,.284,.598,.848,.976]);results=scan(grid(29,59,.648,hot),tt,[(0,0.),*best],'fresh')
    ix=min(best,key=lambda item:merit(results[item]['peak']));rec['best_nonzero']=ix;save()
    print('FRESH FULL COVARIANT LATITUDE TWO-JETS AND TRUE FOCAL AND BOTH MATERIAL FEET',gains,ix,results[0,0.]['peak'],results[ix]['peak'],flush=True)
