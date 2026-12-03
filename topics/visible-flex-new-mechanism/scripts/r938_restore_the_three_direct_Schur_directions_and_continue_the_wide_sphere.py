"""Damped whole-cap metric solve with physical worst-point and six-derivative trust constraints.

Start from the nine saved native-ball maps. The radial data used in the left
shoulder and the regular polar chart are unchanged. The small constrained
problem uses a shared damped Cartesian Hessian for each new nonlinear step.
"""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy import sparse as sp
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize

import r938_continue_the_actual_e36c_sphere_in_regular_native_ball_coordinates as native
from r938_continue_the_actual_e36c_sphere_in_regular_native_ball_coordinates import (
    mother,hard,cap,gn,old,prev,A,DOT,NORM,tangent,tangent_matrices,polar_native,pole_chart,read_pole,test_flow)

def assemble(d,j,b,pt,pre,r,field,floor,reg,L):
    M=tangent_matrices(j,b,L);P=prev.jmetric(d,j); nr,nu=len(d['t']),len(d['u']);nn=nr*nu
    p=d['p'][:,None,None];N,T,e=P['N'],P['T'],P['e'];area=P['area']
    diag,take,vec,combine,form=gn.diag,gn.take,gn.vecop,gn.combine,gn.form
    def dn(w):
        w=(w-N*DOT(w,N)[...,None])/area[...,None]
        return vec(M[2],np.cross(T,w)/p)+vec(M[1],np.cross(w,e))
    dG=(2*vec(M[1],T),vec(M[1],e)+vec(M[2],T/p),2*vec(M[2],e/p))
    dB=(dn(j[3])+vec(M[3],N),dn(j[4]/p)+vec(M[4],N/p),dn(j[5]/p**2)+vec(M[5],N/p**2))
    sites=np.arange(nn).reshape(nr,nu)[:,P['ids']]
    rep=sp.csr_matrix((np.ones(nn),(np.arange(nn),np.repeat(np.arange(nr),nu))),shape=(nn,nr))
    count=len(P['ids'])
    avg=sp.csr_matrix((np.repeat(P['mix']/count,count),(np.repeat(np.arange(nr),count),sites.ravel())),shape=(nr,nn))
    dlt=rep@diag(1/P['la'])@avg@dG[0];dlu=rep@diag(1/P['rad'])@avg@dG[2]
    rows=[];rhs=[];stats={}
    def put(name,J,y,w=1.):
        y=np.asarray(y,float).ravel()
        if not len(y):return
        w=np.broadcast_to(w,y.shape)
        rows.append(J.multiply(w[:,None]).tocsr());rhs.append(-w*y)
        stats[name]=stats.get(name,0)+len(y)
    # First integral covers all working material points. Upweight actual maxima;
    # changing the common clocks is accounted for with all 96 donor angles.
    wt=np.sqrt(np.clip(np.gradient(d['t'])/np.mean(np.gradient(d['t'])),.22,3))[:,None]
    wm=wt*(1+3.4*(P['op']/max(.01,P['op'].max()))**2)
    for i,inv,log in [(0,1/P['la'],dlt),(1,1/np.sqrt(P['la']*P['rad']),.5*(dlt+dlu)),(2,1/P['rad'],dlu)]:
        base=P['M'][...,i]
        jac=diag(np.repeat(inv,nu))@dG[i]-diag(base+int(i!=1))@log
        put('three_common_metric_components',jac,base,(wm*(np.sqrt(2.) if i==1 else 1.)).ravel())
    G=old.matrix_entries(P['g']);chol=np.linalg.inv(np.linalg.cholesky(G));pairs=[]
    for i in range(nr):
        K=chol[i,:,None]@G[i,None]@np.swapaxes(chol[i],-1,-2)[:,None]
        ev,evect=np.linalg.eigh(K);peak=ev[...,-1]
        # Retain all scales, not only the worst latitude; keep one extreme
        # from each octant of the first angular tag.
        for jj in np.array_split(np.arange(nu),8):
            z=peak[jj];l,k=np.unravel_index(z.argmax(),z.shape);h=jj[l]
            w=chol[i,h].T@evect[h,k,:,-1];pairs.append((z[l,k],i*nu+h,i*nu+k,form(w)))
    ev=np.array([v[0] for v in pairs]);i=np.array([v[1] for v in pairs]);k=np.array([v[2] for v in pairs])
    sep=np.array([v[3] for v in pairs]);J=combine(dG,sep,k)-diag(ev)@combine(dG,sep,i)
    put('true_ordered_phase',J,ev-1,2.5+2.3*(ev-1)/max(.02,ev.max()-1))
    for side in (0,1):
        v=P['eig'][...,side].ravel();ids=np.flatnonzero(abs(v)*r>.94)
        if len(ids):
            w=form(P['vec'][...,side]).reshape(nn,3)[ids];sg=np.sign(v[ids])
            jcur=combine(dB,w,ids)-diag(v[ids])@combine(dG,w,ids)
            dx=r*abs(v[ids])-.94
            put('physical_two_curvature_faces',diag(r*sg)@jcur,dx,2.0+12.*dx)
    # f is the same C1 function at every point, including the polar and fixed
    # pieces. The z derivative includes the change of true normal.
    X=P['X'];z=X[...,2]-r*N[...,2];f=field(z);fp=field(z,1)
    support=test_flow(X,N,r,field)
    active=np.flatnonzero(support.ravel()<floor+.008)
    if len(active):
        ux=N.copy();ux[...,2]=N[...,2]*fp
        un=X.copy()-2*r*N;un[...,2]=f-r*N[...,2]*fp
        J=vec(M[0],ux)+dn(un)
        put('common_axial_support',-take(J,active),floor+.008-support.ravel()[active],2.1)
    cols=[b.edges[ax]+len(b.use)*len(b.modes[ax])+gn.polar_modes(ax).index(k)
          for ax in range(3) for k in (((1,0),) if ax<2 else ((0,0),(0,1),(2,0)))]
    def polar_read(q):
        v=read_pole(q);s=v['stretch'];den=s@s/2
        return np.r_[(s[0]**2-s[1]**2)/den,np.maximum(r*abs(v['pk'])-.94,0.)]
    J=np.zeros((3,b.n))
    for ax in cols:
        xx=np.zeros(b.n);xx[ax]=1.e-6
        q=tangent(pt,polar_native(b,xx),L)
        J[:,ax]=(polar_read(pt+q)-polar_read(pt-q))/2e-6
    put('polar_cartesian',sp.csr_matrix(J),polar_read(pt),6.)
    # Retain radial reserve at sites closest to the globally imposed hard wall.
    rr=NORM(X);ids=np.flatnonzero(rr.ravel()>L-.014)
    if len(ids):
        radial=vec(M[0],X/rr[...,None])
        put('inner_radius_preference',take(radial,ids),rr.ravel()[ids]-(L-.014),4.3)
    for ax in range(3):
        for k,weight in enumerate((.35,.18,.15,.055,.039,.034)):
            ww=wt*np.ones((1,nu))
            if k in (2,4,5):ww=ww/np.maximum(d['p'][:,None],.15)**(2 if k==5 else 1)
            put('C2_step_trust',M[k][ax],np.zeros(nn),(weight*reg*ww).ravel())
    J=sp.vstack(rows,format='csr');rhs=np.concatenate(rhs)
    return J,rhs,dict(M=M,g=dG,h=dB,lt=dlt,lu=dlu,P=P,stats=stats)

def damped_kernel(J,rhs,mu,checkpoint):
    # No dense rows times the whole 1824-dimensional space. Individual material
    # stations involve only their active radial spans plus regular pole modes.
    n=J.shape[1]
    column_norm=np.zeros(n)
    for start in range(0,J.nnz,1000000):
        stop=min(J.nnz,start+1000000);v=J.data[start:stop]
        column_norm+=np.bincount(J.indices[start:stop],weights=v*v,minlength=n)
    scale=1/np.maximum(np.sqrt(column_norm),.001)
    for start in range(0,J.nnz,1000000):
        end=min(J.nnz,start+1000000)
        J.data[start:end]*=scale[J.indices[start:end]]
    H=np.eye(n)*mu**2
    blocks=0;rows=0;max_cols=0
    def add(a,b):
        nonlocal blocks,rows,max_cols
        idx=np.unique(J.indices[J.indptr[a]:J.indptr[b]])
        if len(idx)>430 and b-a>40:
            m=(a+b)//2;add(a,m);add(m,b);return
        xx=J[a:b][:,idx].toarray()
        H[np.ix_(idx,idx)]+=xx.T@xx
        blocks+=1;rows+=b-a;max_cols=max(max_cols,len(idx))
    for a in range(0,J.shape[0],384):add(a,min(J.shape[0],a+384))
    if rows!=J.shape[0]:raise ArithmeticError('incomplete normal kernel')
    diag=np.diag(H).copy()
    try:
        chol=cho_factor(H,lower=True,check_finite=True,overwrite_a=False)
    except (ValueError,np.linalg.LinAlgError) as exc:
        diagnostic=dict(mu=mu,columns=n,blocks=blocks,rows=rows,finite=np.isfinite(H).all(),
            diagonal=diag,symmetry_inf=np.nanmax(abs(H-H.T)),error=np.array(repr(exc)))
        if np.isfinite(H).all():diagnostic['eigenvalues']=np.linalg.eigvalsh((H+H.T)/2)
        checkpoint('failed-factor',diagnostic)
        raise
    b=J.T@rhs;z=cho_solve(chol,b)
    station=[]
    for it in range(3):
        residual=J@z-rhs
        grad=J.T@residual+mu**2*z
        size=float(np.linalg.norm(grad))
        station.append(dict(gradient=size,objective=.5*float(residual@residual+mu**2*(z@z)),
            model_gap_quadratic_bound=size**2/(2*mu**2)))
        if it==2 or size<=2e-12*(1+np.linalg.norm(b)):break
        z-=cho_solve(chol,grad)
    return scale,chol,z,dict(blocks=blocks,rows=rows,max_active_columns=max_cols,
        nnz=J.nnz,mu=mu,gradient_readings=station)

def rowdot(M,weights,ind):
    return sum(m.getrow(ind)*v for m,v in zip(M,weights,strict=True)).toarray()[0]

def select_peaks(value,ranges,angle_end):
    # One extreme per radial band and angular sector, with every material
    # station searched. Mirrored shape rows have equal scalar eigenvalues.
    items=[]
    for a,b in ranges:
        for ids in np.array_split(np.arange(angle_end),3):
            block=value[a:b][:,ids]
            ii,jj=np.unravel_index(block.argmax(),block.shape)
            items.append((int(a+ii),int(ids[jj])))
    return items

def peak_planes(sys,d,j_new,r,norm,groups=6):
    P=sys['P'];H=prev.jmetric(d,j_new);nr,nu=H['op'].shape
    g0=old.matrix_entries(P['g']);b0=old.matrix_entries(P['h'])
    gx=old.matrix_entries(H['g'])
    gw=r/np.maximum(norm[2],1e-10)
    cuts=[];names=[];values=[];tags=[]
    def append(name,loc,value,row):
        names.append(name);tags.append(loc);values.append(float(value));cuts.append(row)
    ix=np.array_split(np.arange(nr),groups);ranges=[(int(a[0]),int(a[-1])+1) for a in ix]
    D=1/np.sqrt(np.stack([H['la'],H['rad']],axis=-1))
    vals,ev=np.linalg.eigh(gx*D[:,None,:,None]*D[:,None,None,:])
    worst=abs(vals-1).max(axis=-1)
    for i,k in select_peaks(worst,ranges,nu//4+1):
        ind=i*nu+k;q=np.argmax(abs(vals[i,k]-1))
        f=D[i]*ev[i,k,:,q]
        c=np.array([P['la'][i],P['rad'][i]])
        f=f/np.sqrt((f*f)@c);v=f@g0[i,k]@f
        sign=1. if vals[i,k,q]>=1 else -1.
        dc=sum(m.getrow(ind)*x for m,x in zip((sys['lt'],sys['lu']),c*f*f))
        jac=rowdot(sys['g'],gn.form(f),ind)-v*dc.toarray()[0]
        append('common',[i,k,int(q)],sign*(v-1)/norm[0],sign*jac/norm[0])
    for i,k in select_peaks(H['k'],ranges,nu//4+1):
        ind=i*nu+k;q=np.argmax(abs(H['eig'][i,k]))
        f=H['vec'][i,k,:,q];f=f/np.sqrt(f@g0[i,k]@f)
        v=f@b0[i,k]@f; sign=1. if H['eig'][i,k,q]>=0 else -1.
        jac=rowdot(sys['h'],gn.form(f),ind)-v*rowdot(sys['g'],gn.form(f),ind)
        append('curvature',[i,k,int(q)],(r*sign*v-1)/norm[2],gw*sign*jac)
    vals0=np.empty((nr,nu));jj=np.empty((nr,nu),int);ws=np.empty((nr,nu,2))
    for i in range(nr):
        ch=np.linalg.inv(np.linalg.cholesky(gx[i]))
        g=ch[:,None]@gx[i,None]@np.swapaxes(ch,-1,-2)[:,None]
        q,f=np.linalg.eigh(g);v=q[...,-1];k=np.argmax(v,axis=1);ix=np.arange(nu)
        vals0[i]=v[ix,k];jj[i]=k
        ws[i]=np.einsum('nij,ni->nj',ch,f[ix,k,:,-1])
    for i,k in select_peaks(vals0,ranges,nu//4+1):
        h=int(jj[i,k]);f=ws[i,k];f=f/np.sqrt(f@g0[i,k]@f)
        v=f@g0[i,h]@f
        jac=rowdot(sys['g'],gn.form(f),i*nu+h)-v*rowdot(sys['g'],gn.form(f),i*nu+k)
        append('ordered_phase',[i,k,h],(v-1)/norm[1],jac/norm[1])
    return np.array(cuts),np.array(values),list(zip(names,tags,strict=True))

def trust_planes(b,sys,j,d,c,L,limits):
    delta=tangent(j,b.calc(c),L);nu=len(d['u']);rows=[];tags=[]
    den=[np.ones(len(d['t'])),np.ones(len(d['t'])),d['p'],np.ones(len(d['t'])),d['p'],d['p']**2]
    largest=[]
    for order,q in enumerate(delta):
        cover=limits[order]*np.maximum(den[order],.014)
        nn=NORM(q);v=nn/cover[:,None]
        largest.append(float(v.max()))
        # Distinct regions of the measured six-derivative physical increment.
        for ii in np.array_split(np.arange(len(d['t'])),7):
            jj,k=np.unravel_index(v[ii].argmax(),v[ii].shape);i=int(ii[jj])
            if v[i,k]>1.0005:
                f=q[i,k]/(nn[i,k]*cover[i])
                rows.append(rowdot(sys['M'][order],f,i*nu+k));tags.append([order,i,int(k)])
    return rows,tags,largest

def schur(ch,z0,scale,parts,hardrows,beta):
    S=np.vstack([g[0] for g in parts]);val=np.concatenate([g[1] for g in parts])
    # Parallel supporting planes may be selected at more than one radial pass.
    # Retain distinct float rows; all subsequent independent reads see every site.
    C=np.vstack([S,np.array(hardrows).reshape(-1,len(scale))])*scale
    offset=np.r_[val,-np.ones(len(hardrows))];ns=len(val)
    W=cho_solve(ch,C.T)
    G=C@W;G=(G+G.T)/2
    d=offset+C@z0
    # Dual weights for the worst physical spectrum add to beta; trust weights
    # are nonnegative Lagrange multipliers of inequalities with RHS one.
    init=np.zeros(len(d));init[np.argmax(d[:ns])]=beta
    eq=np.r_[np.ones(ns),np.zeros(len(hardrows))]
    def fun(v):
        a=G@v
        return .5*float(a@v)-float(v@d),a-d
    sol=minimize(fun,init,jac=True,method='SLSQP',bounds=[(0.,None)]*len(d),
        constraints=[dict(type='eq',fun=lambda v:float(eq@v-beta),jac=lambda v:eq)],
        options=dict(maxiter=350,ftol=2e-10,disp=False))
    dual=sol.x
    if not np.isfinite(dual).all():raise ArithmeticError('nonfinite constrained dual')
    dual=np.maximum(dual,0.)
    if dual[:ns].sum()<=0:raise ArithmeticError('vanishing dual peak weights')
    dual[:ns]*=beta/dual[:ns].sum()
    z=z0-W@dual
    physical=offset+C@z
    return z,dict(status=int(sol.status),message=str(sol.message),iterations=int(sol.nit),
        active_peak=len(val),active_trust=len(hardrows),simplex_error=abs(float(eq@dual-beta)),
        minimum_dual=float(dual.min()),worst_affine_after=float(physical[:ns].max()),
        largest_active_trust_violation=float(max(0.,physical[ns:].max(initial=0.))),
        worst_without_cuts=float(d[:ns].max()))

def directions(d,j,pt,b,pre,r,L,curve,norm,cfg,it,checkpoint):
    mu=cfg['damping_mu'][it]
    J,rhs,sys=assemble(d,j,b,pt,pre,r,curve,.04,cfg['regularizer'][it],L)
    scale,ch,z0,kr=damped_kernel(J,rhs,mu,checkpoint)
    kr['blocks_by_physical_kind']=sys['stats'];kr['variables']=b.n
    checkpoint('factor',dict(column_scale=scale,damped_L=np.tril(ch[0]),linear_minimum=z0,mu=mu))
    base_plane=peak_planes(sys,d,j,r,norm)
    limits=np.array(cfg['six_trust'],float);eta=cfg['native_eta'][it]
    d0=scale*z0
    _,_,tm=trust_planes(b,sys,j,d,d0,L,limits)
    raw_trust=tm.copy()
    alpha=min(1.,1/max(max(tm),1e-15))
    # A direct solution of the same damped weighted least squares provides a
    # comparison path. The two minimax alternatives internalize the trust faces.
    out=[('damped-LS',alpha*d0)]
    logs=[dict(name='damped-LS',trust_before=tm,fallback_scaling=alpha)]
    del J
    def get_planes(step):
        tent=native.advance(j,b.calc(step),L,eta)
        try:return peak_planes(sys,d,tent,r,norm)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError):
            return peak_planes(sys,d,native.advance(j,b.calc(.25*step),L,eta/4),r,norm)
    for weight in cfg['worst_weights']:
        planes=[base_plane,get_planes(alpha*d0)];hardrows=[];hardtags=[];hist=[]
        trust,tt,_=trust_planes(b,sys,j,d,d0,L,limits);hardrows.extend(trust);hardtags.extend(tt)
        for rep in range(cfg['exchanges']):
            z,read=schur(ch,z0,scale,planes,hardrows,weight);step=scale*z
            trust,tt,tm=trust_planes(b,sys,j,d,step,L,limits)
            factor=min(1.,1/max(max(tm),1e-15))
            read.update(max_physical_trust=tm)
            hist.append(read)
            if rep+1<cfg['exchanges']:
                planes.append(get_planes(factor*step))
                hardrows.extend(trust);hardtags.extend(tt)
        label='peak-'+str(weight);out.append((label,factor*step))
        logs.append(dict(name=label,exchanges=hist,all_trust_tags=hardtags,
                         all_peak_tags=[p[2] for p in planes],fallback_scaling=factor))
    return out,dict(damped_quadratic=kr,initial_six_trust=raw_trust,alternatives=logs)

def numpy_json(value):
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, np.ndarray):
        return value.tolist()
    raise TypeError(f'Unsupported report value of type {type(value).__name__}')


def prior_directions(folder, cfg, receipt, row, d, j, b, pt, pre, r, curve, L):
    # The plans member had been written before the parent JSON failure.
    # The caller verified the downloaded ZIP bytes before extracting it.
    parent = receipt['state']['sha256']
    factor = receipt['steps'][0]['checkpoints']['factor']
    if factor != cfg['paid']['factor']:
        raise ValueError('Different first direct factor')
    with np.load(old.checked(folder, factor), allow_pickle=False) as f:
        if str(f['parent']) != parent:
            raise ValueError('Different initial geometry for the factor')
        scale = f['column_scale'].copy()
        triangle = f['damped_L'].copy()
        z0 = f['linear_minimum'].copy()
        mu = float(f['mu'])
    path = folder / cfg['paid']['plans_name']
    raw = path.read_bytes()
    import hashlib
    plans_meta = dict(name=path.name, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    with np.load(path, allow_pickle=False) as p:
        names = list(map(str, p['names']))
        steps = p['native_coefficients'].copy()
        if str(p['parent']) != parent or names != ['damped-LS', 'peak-14', 'peak-48']:
            raise ValueError('Different first physical directions')
    n = b.n
    if (scale.shape != (n,) or z0.shape != (n,) or triangle.shape != (n,n)
        or steps.shape != (len(names),n) or mu != cfg['settings']['damping_mu'][0]
        or not all(np.isfinite(x).all() for x in (scale, z0, triangle, steps))
        or np.any(scale <= 0) or np.any(np.diag(triangle) <= 0)):
        raise ValueError('Invalid restored factor or directions')
    # The previous original-J diagnostics did not reach its atomic JSON.
    # Recover those readings by products only. No old normal kernel, direct
    # solve or small dual is repeated. Use the exact previous row scaling.
    J, rhs, sys = assemble(d, j, b, pt, pre, r, curve, .04, cfg['settings']['regularizer'][0], L)
    raw_direction = scale*z0
    residual = J@raw_direction - rhs
    gradient = scale*(J.T@residual) + mu**2*z0
    size = float(np.linalg.norm(gradient))
    alpha = float(steps[0]@raw_direction / (raw_direction@raw_direction))
    proportional = float(np.max(abs(steps[0] - alpha*raw_direction)))
    if not (0 < alpha <= 1+1e-12) or proportional > 1e-10:
        raise ValueError('The archived LS candidate is not its scaled direct solution')
    checks = []
    for vec in (z0, steps[2]/scale):
        v = vec/np.linalg.norm(vec)
        jh = scale*(J.T@(J@(scale*v))) + mu**2*v
        saved_h = triangle@(triangle.T@v)
        checks.append(float(np.linalg.norm(saved_h-jh)/max(np.linalg.norm(jh),1e-30)))
    report = dict(restored_all_three_directions=True,unsaved_parent_dual_history=True,
        original_kernel_assemblies=0,original_factorizations=0,original_dual_solves=0,
        original_J_action_recovery=1, prior_factor=factor, prior_physical_plans=plans_meta,
        damped_quadratic=dict(rows=J.shape[0],nnz=J.nnz,mu=mu,columns=n,
            gradient_readings=[dict(gradient=size,objective=.5*float(residual@residual+mu**2*(z0@z0)),
                model_gap_quadratic_bound=size**2/(2*mu**2))],
            two_original_operator_against_factor_relative_errors=checks,
            recovered_direct_scaling=alpha,direct_scaling_absolute_residual=proportional),
        alternatives=[dict(name=name,restored=True) for name in names])
    row['checkpoints']['factor']=factor
    row['checkpoints']['physical-plans']=plans_meta
    return list(zip(names,steps,strict=True)), report


def main():
    parser=argparse.ArgumentParser()
    for key in ('config','parent','normal','cuts','hard','flow','ball','native','paid','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',steps=[],held=[],old_fits=0,old_PDE=0,
        repeated_245_iteration_solves=0,continuous_metric_and_reach_verified=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic
        target=out/'summary.json';temp=target.with_suffix('.tmp')
        temp.write_text(json.dumps(doc,default=numpy_json,allow_nan=False)+'\n');temp.replace(target)
    save()
    try:
        pre,src,earlier=prev.read_inputs(a,cfg)
        q=cfg['native'];rr=json.loads(old.checked(a.native,q['summary']).read_bytes())
        if (rr['status']!='complete' or rr['state']!=q['state'] or rr['source']!=cfg['ball']['state']
            or [v['file'] for v in rr['held']]!=q['maps'] or rr['accepted']!=9):
            raise ValueError('different nine-step native sphere')
        with np.load(old.checked(a.native,q['state']),allow_pickle=False) as ff:
            oldsteps=ff['old_four'].copy();prior=ff['increments'].copy();etas=ff['etas'].copy()
            r=float(ff['radius']);L=float(ff['L']);oldr=float(ff['original_radius']);knots=ff['radial_knots'].copy()
            if (str(ff['parent'])!=cfg['ball']['state']['sha256'] or r!=.306 or L!=float(np.nextafter(5*r,0.))
                or oldsteps.shape!=(4,1824) or prior.shape!=(9,1824) or len(etas)!=9):
                raise ValueError('different native chart restoration')
        with np.load(old.checked(a.ball,cfg['ball']['state']),allow_pickle=False) as f:
            if (not np.array_equal(f['increments'],oldsteps) or oldr!=float(f['radius'])
                or str(f['source'])!=cfg['hard']['state']['sha256']):
                raise ValueError('unidentified four old maps')
        with np.load(old.checked(a.hard,cfg['hard']['state']),allow_pickle=False) as f:
            radial=f['coefficients'].copy()
            if float(f['radius'])!=oldr:raise ValueError('different original shell')
        with np.load(old.checked(a.cuts,cfg['cuts']['state']),allow_pickle=False) as f:
            controls=f['coefficients'].copy()
        flow=json.loads(old.checked(a.flow,cfg['flow']['summary']).read_bytes())
        if not flow['flow'][-1]['lambda_interval']['open_lower']<.23<flow['flow'][-1]['lambda_interval']['open_upper']:
            raise ValueError('unknown common transverse field')
        mo=[hard.read_map(a.native,f) for f in q['maps']]
        curve=mother.Axial(np.array([0.,2.]),np.array([0.,.46]))
        rec=old.physical(pre,pre['j'],protected=True)
        pre['fmin']=float(native.test_flow(rec['X'],rec['N'],r,curve).min())
        pre['sigma_min']=float(DOT(rec['X'],rec['N']).min())
        base=cap.Canonical(src[-1],pre,earlier['held'][-1]['pole_cartesian_stretches'],earlier['held'][-1]['pole_shape'])
        train=hard.clipped(mo[0],hard.prime_indices(mo[0]));hold=hard.clipped(mo[1],hard.prime_indices(mo[1]))
        b=cap.Basis(train['t'],train['u'],31,True);bc=cap.Basis(hold['t'],hold['u'],31,False)
        if not np.array_equal(knots,b.knots):raise ValueError('changed radial controls')
        j=train['j'];j1=hold['j'];pt=pole_chart(train);pt1=pole_chart(hold)
        paid=cfg['paid'];previous=json.loads(old.checked(a.paid,paid['summary']).read_bytes())
        if (previous['source']!=q['state'] or previous['state']!=paid['state']
            or previous['accepted']!=0 or len(previous['steps'])!=1
            or previous['steps'][0]['trials'] or previous['r']!=r or previous['L']!=L
            or previous['working_sites']!=[[len(train['t']),len(train['u'])],[len(hold['t']),len(hold['u'])]]):
            raise ValueError('Different interrupted first-stage geometry or run')
        with np.load(old.checked(a.paid,paid['state']),allow_pickle=False) as f:
            if (str(f['parent'])!=q['state']['sha256'] or not np.array_equal(f['increments'],prior)
                or not np.array_equal(f['etas'],etas) or not np.array_equal(f['old_four'],oldsteps)
                or not np.array_equal(f['radial_knots'],knots) or float(f['radius'])!=r
                or float(f['original_radius'])!=oldr or float(f['L'])!=L):
                raise ValueError('Changed 4+9 initial map')
        z,v=previous['initial']
        doc.update(recovered_from=paid['run'],prior_completed_nonzero_steps=0)
        n0=native.normalized(z);n1=native.normalized(v)
        def score(z,v):
            p=native.score(z,n0);q=native.score(v,n1)
            return max(p,q)+.12*(p+q)/2
        bank=[];caps=[];sett=cfg['settings']
        doc.update(source=q['state'],r=r,L=L,initial=[z,v],basis_variables=b.n,
            working_sites=[[len(w['t']),len(w['u'])] for w in (train,hold)],old_r=oldr)
        def commit():
            c=prior if not bank else np.concatenate((prior,np.stack(bank)))
            ee=np.r_[etas,np.asarray(caps)]
            doc['state']=old.save_npz(out/'direct-schur-native-ball-after-8e52.npz',increments=c,etas=ee,
                parent=np.array(q['state']['sha256']),old_four=oldsteps,radius=r,L=L,original_radius=oldr,radial_knots=knots)
            doc.update(accepted=len(bank),global_room=native.cap_room(oldr,r,ee));save()
        commit()
        if doc['global_room']!=rr['certified_global_room']:raise ValueError('the whole-ball mother bound changed')
        for it,eta0 in enumerate(sett['native_eta']):
            before=score(z,v)
            row=dict(index=it,source=doc['state'],score_before=before,trials=[],checkpoints={})
            doc['steps'].append(row);save()
            def checkpoint(tag,values):
                row['checkpoints'][tag]=old.save_npz(out/f'new-linear-{it}-{tag}.npz',
                    parent=np.array(row['source']['sha256']),**values);save()
            if it==0:
                if abs(before-previous['steps'][0]['score_before'])>1e-14:
                    raise ValueError('Different first trial score')
                plans,report=prior_directions(a.paid,cfg,previous,row,train,j,b,pt,pre,r,curve,L)
                row['linearization']=report;save()
            else:
                plans,report=directions(train,j,pt,b,pre,r,L,curve,n0,sett,it,checkpoint)
                row['linearization']=report
                checkpoint('physical-plans',dict(native_coefficients=np.stack([p[1] for p in plans]),
                    names=np.array([p[0] for p in plans])))
            best=None
            for name,c in plans:
                a0=b.calc(c);a1=bc.calc(c);pa=polar_native(b,c)
                for f in sett['fractions']:
                    try:
                        eta=eta0*f
                        room=native.cap_room(oldr,r,[*etas,*caps,eta])
                        nj=native.advance(j,f*a0,L,eta);npole=native.advance(pt,f*pa,L,eta)
                        hj=native.advance(j1,f*a1,L,eta);hp=native.advance(pt1,f*pa,L,eta)
                        zone,_=native.evaluate(train,pre,nj,npole,r,curve)
                        vone,_=native.evaluate(hold,pre,hj,hp,r,curve)
                        value=score(zone,vone)
                        rec=dict(name=name,f=f,score=value,room=room,train=zone,held=vone,
                            max_six=[float(NORM(ss).max()) for ss in nj-j])
                        if (room['h_lower']>.004 and min(zone['flow'],vone['flow'])>.025 and
                            not zone['duplicate'] and not vone['duplicate'] and value<before-1e-7 and
                            (best is None or value<best[0])):
                            best=(value,name,f,eta,f*c,nj,npole,hj,hp,zone,vone)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                        rec=dict(name=name,f=f,error=repr(err))
                    row['trials'].append(rec);save()
            if best is None:
                row.update(accepted=0.);save();break
            val,name,f,eta,c,j,pt,j1,pt1,z,v=best
            bank.append(c);caps.append(eta);row.update(accepted=f,name=name,score_after=val);commit()
        for k,d in enumerate(mo):
            bview=cap.Basis(d['t'],d['u'],31,False);j=d['j'];pt=pole_chart(d)
            for c,eta in zip(bank,caps,strict=True):
                j=native.advance(j,bview.calc(c),L,eta);pt=native.advance(pt,polar_native(bview,c),L,eta)
            vv,P=native.evaluate(d,pre,j,pt,r,curve,True);pp=read_pole(pt)
            vv.update(source=q['maps'][k],change_from_8e52=gn.motion(d,j),
                D_mathematical_upper=doc['global_room']['D_upper'],
                sampled_h_min=float((1-DOT(j[0]/L,j[0]/L)).min()))
            vv['file']=old.save_npz(out/f'direct-Schur-full-native-sphere-{k}.npz',t=d['t'],u=d['u'],p=d['p'][None],
                pole=pp['pole'],pole_shape=pp['pk'],pole_cartesian_stretches=pp['stretch'],
                clock_squared=P['la'],radius_squared=P['rad']*d['p']**2,
                X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5])
            doc['held'].append(vv);save()
        doc['independent_positions']=[]
        for n,h in ((1536,2e-4),(3072,1e-4),(3072,5e-5)):
            doc['independent_positions'].append(native.derivatives(base,controls,radial,oldr,oldsteps,
                [*prior,*bank],[*etas,*caps],n,h,L));save()
        doc['status']='complete';save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
