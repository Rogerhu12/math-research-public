"""Price all signed Green columns and separate all inequalities on the full candidate."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
from time import monotonic

import numpy as np
from scipy.optimize import linprog


def solve(lp, radius, seconds=60., rounds=60, batch=16, gap_tolerance=1e-8):
    module = importlib.import_module('3f95_r262_green_column_generation')
    n=len(lp.rhs); soft=lp.epigraph>0; hard=~soft
    zero=np.zeros(n)
    if np.max(-lp.rhs[hard],initial=0.)>5e-10:
        return lp.full_row_fallback(radius,seconds,rounds,batch,gap_tolerance)
    def candidate(z,theta):
        norm=float(np.sum(np.abs(z)))
        if norm>radius:
            z=z*(radius/norm)*(1.-2e-14)
            norm=float(np.sum(np.abs(z)))
        theta=float(np.clip(theta,-1.,1.))
        v=lp.green.multiply(z)+lp.newton*theta-lp.rhs
        e=max(0.,float(np.max(v[soft]/lp.epigraph[soft])))
        violation=max(0.,float(np.max(v[hard],initial=0.)))
        data=dict(weights=z,theta=theta,epigraph=e,objective=module.PENALTY*norm+e,
                  hard_violation=violation,l1=norm)
        return data,v
    best,_=candidate(zero,0.)
    low=0.;history=[];start=monotonic();lp.dual=None
    eligible=np.arange(n)
    active=np.union1d(np.flatnonzero(soft),np.argsort(lp.rhs,kind='stable')[:16])
    kept=np.union1d(lp.warm,np.argsort(lp.rhs,kind='stable')[:8])
    for it in range(rounds):
        left=seconds-(monotonic()-start)
        if left<=.01:break
        k=len(kept)
        restricted=lp.columns(kept)[active]
        a=np.column_stack((restricted,-restricted,lp.newton[active],-lp.epigraph[active]))
        a=np.vstack((a,np.r_[np.ones(2*k),0.,0.]))
        result=linprog(np.r_[np.full(2*k,module.PENALTY),0.,1.],A_ub=a,
                b_ub=np.r_[lp.rhs[active],radius],
                bounds=[(0.,None)]*(2*k)+[(-1.,1.),(0.,None)],method='highs',
                options=dict(threads=1,time_limit=min(12.,left),primal_feasibility_tolerance=1e-9,
                             dual_feasibility_tolerance=1e-9))
        report=dict(iteration=it+1,all_rows=n,working_rows=len(active),selected_pairs=k,
                    restricted_status=int(result.status))
        history.append(report)
        if not result.success or result.x is None or result.ineqlin.marginals is None:break
        z=np.zeros(n);z[kept]=result.x[:k]-result.x[k:2*k]
        actual,v=candidate(z,result.x[2*k])
        if actual['hard_violation']<=5e-10 and actual['objective']<best['objective']:
            best=actual
        # Extend the working multipliers by zero and check the dual on every column.
        lam=np.zeros(n);lam[active]=np.maximum(-result.ineqlin.marginals[:-1],0.)
        lam/=max(1.,lam@lp.epigraph)
        products=lp.green.transpose_multiply(lam)
        mu=max(0.,np.max(abs(products))-module.PENALTY)
        lower=float(-lam@lp.rhs-radius*mu-abs(lam@lp.newton))
        if lower>low:low=lower;lp.dual=lam.copy()
        inactive=np.setdiff1d(eligible,active,assume_unique=True)
        residual=v-lp.epigraph*max(0.,float(result.x[-1]))
        order=inactive[np.argsort(-residual[inactive],kind='stable')]
        newrows=order[:batch][residual[order[:batch]]>2e-10]
        unused=np.setdiff1d(eligible,kept,assume_unique=True)
        scores=np.abs(products[unused])-module.PENALTY-max(0.,-result.ineqlin.marginals[-1])
        order=np.argsort(-scores,kind='stable')[:batch]
        newcols=unused[order[scores[order]>1e-12]]
        report.update(all_rows_tested=n,all_signed_columns_priced=2*n,
                      restricted_objective=float(result.fun),full_dual_estimate=lower,
                      max_full_hard_violation=actual['hard_violation'],
                      added_rows=len(newrows),added_pairs=len(newcols))
        if abs(best['objective']-low)<=gap_tolerance:break
        if not len(newrows) and not len(newcols):break
        active=np.union1d(active,newrows);kept=np.union1d(kept,newcols)
    lp.warm=kept
    return best,dict(all_rows=n,possible_signed_columns=2*n,selected_pairs=len(kept),
        active_inequalities=len(active),feasible=True,
        priced_gap_within_tolerance=abs(best['objective']-low)<=gap_tolerance,
        full_dual_estimate=low,primal=best['objective'],gap=best['objective']-low,
        largest_hard_violation=best['hard_violation'],l1=best['l1'],elapsed=monotonic()-start,
        iterations=history,rigorous_optimization_certificate=False,
        all_inequalities_retained_for_full_feasibility_and_separation=True)


def fixture(d):
    from scipy.sparse import csr_matrix
    s=importlib.import_module('3f95_r262_near_physical_stage')
    g=importlib.import_module('3f95_r262_green_column_generation')
    e=importlib.import_module('3f95_r262_corotating_compact_edge').base(object,None)
    m=s.header(d);get=lambda n:s.array(d,m,n)
    fact=e.__new__(e)
    for name in ('order','cross','edge_rows','factor_i'):setattr(fact,name,get(name))
    fact.nb=m['nb'];fact.factor_b=(get('factor_b'),m['lower'])
    j=csr_matrix((get('data'),get('indices'),get('indptr')),shape=m['matrix'])
    nmetric=m['nmetric'];er=get('epigraph');rhs=get('rhs')
    ids=np.unique(np.r_[np.flatnonzero(er),np.argsort(rhs[:nmetric])[:12],nmetric+np.argsort(rhs[nmetric:])[:12],
                               np.linspace(0,len(rhs)-1,31,dtype=int)])
    jj=j[ids];c=get('c');scale=np.broadcast_to(get('scale')[...,None],c.shape).ravel()
    jjw=jj.multiply(scale).tocsr()
    a=jjw@fact(jjw.T.toarray());norm=np.sqrt(np.maximum(np.diag(a),1e-22))
    a=a/np.median(norm[ids<nmetric])/norm[None,:]
    lp=g.GreenLP(a,jj@get('newton').ravel(),er[ids],rhs[ids])
    lp.full_row_fallback=lp.solve
    out=[]
    for radius in (2.,12.,48.):
     dense=lp.dense(radius);small,st=solve(lp,radius)
     assert dense.success and abs(dense.fun-small['objective'])<1e-7
     assert st['full_dual_estimate']<=dense.fun+1e-8
     out.append(dict(radius=radius,original=dense.fun,new=small['objective'],lower=st['full_dual_estimate'],working_rows=st['active_inequalities'],signed=st['possible_signed_columns']))
    print(json.dumps(dict(field=m['field'],packet=s.digest(d/'manifest.json'),actual_original_unknowns=c.size,actual_contact_subset=len(ids),runs=out)))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('radius',type=float,nargs='?')
    p.add_argument('--small-physical-fixture',action='store_true')
    a=p.parse_args()
    if a.small_physical_fixture:
        return fixture(a.folder)
    if a.radius is None or not np.isfinite(a.radius) or a.radius <= 0:
        p.error('a positive finite physical pricing radius is required')
    direct=importlib.import_module('3f95_r262_near_physical_stage')
    green=importlib.import_module('3f95_r262_green_column_generation')
    green.GreenLP.full_row_fallback=green.GreenLP.solve
    green.GreenLP.solve=solve
    actual_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(dict(stage='complete-inequality-and-column-pricing',source=actual_sha,
                         packet=direct.digest(a.folder/'manifest.json'))),flush=True)
    direct.price(a.folder,a.radius)


if __name__=='__main__':main()
