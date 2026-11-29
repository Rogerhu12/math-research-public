"""Propose directions using the two actual shell objectives and all fourteen freshly selected limits."""
import numpy as np
from scipy.optimize import linprog
from r851_native_paid_book import aid
from r862_full_closed_shape_and_independent_jacobian import both
from r898_complete_transferred_columns_and_real_shell_trials import old_verdict


def observables(pair):
    if not all(z['regular'] for z in pair):return None
    ans=np.asarray([z['summary']['score']+[z['summary']['merit']] for z in pair],dtype=float)
    if ans.shape!=(2,8) or not np.isfinite(ans).all():return None
    return ans


def basis(J,obs,centers,maxrank):
    # The original weighted rows and the augmented rows have different lengths.
    n0=[len(z['rows']) for z in obs]
    nx=[len(c.rows) for c in centers]
    boundaries=np.cumsum([0,*n0,*nx])
    if J.shape[0]!=boundaries[-1]:raise ValueError('original two physical row partitions differ')
    diag=np.linalg.norm(J,axis=0);floor=max(np.max(diag)*1.e-8,1.e-15)
    inverse=1/np.maximum(diag,floor)**2
    candidates=[[],[]]
    for i in range(2):
        r=obs[i]['rows'];A=J[boundaries[i]:boundaries[i+1]];N=J[boundaries[i+2]:boundaries[i+3]]
        c=centers[i];n=c.block;result=candidates[i]
        if not np.array_equal(c.base_rows,r):raise ValueError('changed material residual at basis selection')
        def add(name,gradient):
            result.append((name+str(i),-inverse*gradient))
        add('complete merit ',A.T@r)
        add('original Gram ',A[:n].T@r[:n])
        add('original curvature ',A[n:3*n].T@r[n:3*n])
        add('observed curvature ',N.T@c.rows)
        # Diameter, separation, both ordered nodes and every revolved contact remain distinct.
        extra=A[3*n:];features=r[3*n:]
        for j in range(len(extra)):add('geometry '+str(j)+' grid ',extra[j]*features[j])
        # Include the maximally violated cell of each whole numerical slab.
        for name,arr,jac in (('Gram',r[:n],A[:n]),('observed curvature',c.rows,N)):
            k=int(np.argmax(abs(arr)));add('peak '+name+' ',jac[k]*arr[k])
    rows=[];names=[]
    for j in range(max(map(len,candidates))):
        for family in candidates:
            if j>=len(family):continue
            label,v=family[j];n=np.linalg.norm(v)
            if n==0 or not np.isfinite(n):continue
            v=v/n
            for _ in range(2):
                for w in rows:v-=w@v*w
            n=np.linalg.norm(v)
            if n<1.e-7:continue
            rows.append(v/n);names.append(label)
            if len(rows)==maxrank:break
        if len(rows)==maxrank:break
    return dict(labels=names,vectors=np.asarray(rows).reshape(-1,J.shape[1]),column_scaling=diag)


def pose(book,readers,x):
    # Reopen the actual R901 observation directly if available; every fresh q reselects all contacts.
    key=[[r.key for r in readers],aid(x)]
    return book.unit('r913_measured_two_complete_shells_at_one_parameter_vector',key,lambda:both(readers,x))


def physical_proposal(grad,base,trust,slack_fraction):
    # grad[scale,ray,grid,entry] already contains true finite differences per unit parameter length.
    # The optimization variables are nonnegative ray lengths and one shared relative decrease.
    cols=grad.shape[1];A=[];b=[]
    normal=np.maximum(1.,abs(base));normal[:,7]=np.maximum(1.e-30,abs(base[:,7]))
    score_slack=np.maximum(5.e-12,.025*base[:,:7])
    for sample in grad:
        for i in range(2):
            for j in range(8):
                A.append(np.r_[sample[:,i,j]/normal[i,j],float(j==7)])
                b.append(0. if j==7 else slack_fraction*score_slack[i,j]/normal[i,j])
    A.append(np.r_[np.ones(cols),0.]);b.append(trust)
    mat=np.asarray(A);rhs=np.asarray(b)
    d=linprog(np.r_[np.zeros(cols),-1.],A_ub=mat,b_ub=rhs,
              bounds=[(0.,trust)]*cols+[(0.,None)],method='highs')
    if not d.success:
        return dict(feasible=False,status=int(d.status),message=d.message)
    t=float(d.x[-1]);w=d.x[:-1]
    slack=rhs-mat@d.x
    return dict(feasible=True,claimed_fraction=t,weights=w,linear_constraints_slack=slack,
                dual=np.asarray(d.ineqlin.marginals),max_violation=float(np.max(-slack)),
                weighted_motion_length=float(np.sum(w)))


def attempt(book,readers,q,active,key,J,obs,centers,trust,cfg,old_trials):
    base=both(readers,q);vector=observables(base)
    if vector is None:return None,dict(reason='irregular complete center')
    bn=book.unit('r913_subset_of_directions_built_from_the_entire_two_grid_matrix',
                 [key,cfg['maximum_basis_rank']],lambda:basis(J,obs,centers,cfg['maximum_basis_rank']))
    st=dict(input=aid(q),basis=bn['labels'],rays=[],proposals=[],actual_trials=[])
    rays=[];slopes=[]
    for j,v in enumerate(bn['vectors']):
        for sign in (-1,1):
            direction=v*sign;parts=[];labels=[]
            for h in cfg['physical_probe_radii']:
                x=q.copy();x[active]+=h*direction
                p=pose(book,readers,x);w=observables(p)
                labels.append(dict(step=h,q=aid(x),regular=w is not None,observed=w))
                if w is None:break
                parts.append((w-vector)/h)
            st['rays'].append(dict(index=j,sign=sign,samples=labels))
            if len(parts)==len(cfg['physical_probe_radii']):
                rays.append(direction);slopes.append(parts)
    if not rays:return None,dict(st,reason='no two-scale regular actual rays')
    slopes=np.moveaxis(np.asarray(slopes),1,0);rays=np.asarray(rays)
    seen={aid(np.asarray(t['q'],float))['sha256'] for t in old_trials}
    for fraction in cfg['physical_slack_fractions']:
        for radius in cfg['trust_factors']:
            cap=trust*radius
            p=book.unit('r913_bounded_two_merit_all_fourteen_score_step',[key,cfg,fraction,radius],
                        lambda:physical_proposal(slopes,vector,cap,fraction))
            st['proposals'].append(dict(fraction=fraction,radius=cap,result=p))
            if not p['feasible'] or p['claimed_fraction']<=0. or p['max_violation']>1.e-8:continue
            d=p['weights']@rays;length=np.linalg.norm(d)
            if length>cap*(1+1.e-7) or not np.isfinite(length):raise ValueError('incorrect physical proposal bound')
            for factor in cfg['physical_backtracks']:
                x=q.copy();x[active]+=factor*d;tag=aid(x)['sha256']
                if tag in seen or np.array_equal(x,q):continue
                seen.add(tag);actual=pose(book,readers,x)
                result=old_verdict(base,actual)
                st['actual_trials'].append(dict(q=x,source=aid(x),factor=factor,limits=fraction,
                                              radius=cap,actual=actual,**result))
                if result['accepted']:return x,dict(st,reason='bounded simultaneous step passed both full physical gates')
    return None,dict(st,reason='complete empirical feasible directions and true trials exhausted')
