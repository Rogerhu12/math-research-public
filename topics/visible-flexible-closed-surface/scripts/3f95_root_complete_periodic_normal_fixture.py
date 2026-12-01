"""Verify the full periodic matrix and inverse against actual complete jets."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
from scipy.sparse import vstack


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
    return value


def main():
    p=argparse.ArgumentParser()
    for name in ('reference','parent','overlay','out'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args()
    D=load('3f95_root_compatible_rich_spacetime')
    N=load('3f95_root_complete_spacetime_banded_normal')
    C=D.module('3f95_root_complete_spacetime_curvature_contacts');R=C.R
    physical,_=D.install(R,a.reference,a.parent,a.overlay)
    s=R.Space(a.reference,a.parent,12,3,2)
    s.material_floor,s.material_headroom,s.diameter_search=.1851,.00003,3.70
    rng=np.random.default_rng(1201261541)
    c=rng.normal(size=s.shape)*2e-5
    gs=[N.S.OriginalGrid(s,8,23,4,.231,'complete-matrix-fixture-0'),
        N.S.OriginalGrid(s,11,29,5,.437,'complete-matrix-fixture-1')]
    obs=[g.evaluate(c,True) for g in gs]
    regularization,hot=.001,24.
    weights,scale=N.P.weights_and_scale(gs,obs,regularization,hot)
    normal=N.P.normal_operator(gs,obs,weights,scale,regularization)
    full=N.CompleteNormal(gs,obs,weights,scale,regularization)
    errors=full.verify(normal)
    full.factor()
    b=np.zeros(s.shape)
    for g,z,w in zip(gs,obs,weights,strict=True):
        b-=g.tangent_adjoint(z[1]*w[...,None],z[2],z[3])
    b=(b*scale[...,None]).ravel()
    delta,gradient=s.optimization_material(c,True)
    ell=(gradient*scale[...,None]).ravel()
    raw=full(b)
    raw_relative=float(np.linalg.norm(normal(raw)-b)/np.linalg.norm(b))
    target=float(ell@raw)+.001
    x,report=N.constrained_solve(full,normal,b,ell,target)
    both=full(np.column_stack((b,ell)))
    batch_error=max(float(np.max(abs(both[:,k]-full(v)))) for k,v in enumerate((b,ell)))
    if raw_relative>2e-9 or batch_error>3e-10 or not report['constrained']:
        raise ArithmeticError(('actual complete inverse fixture',raw_relative,batch_error,report))
    rows=[]
    g=gs[0]
    for j in range(6):
        available=[i for i,label in enumerate(g.labels) if label[0]==j]
        at=(j%len(g.h),available[len(available)//2],(3*j+1)%len(g.u))
        y=C.actual_six(g,c,at)
        w=np.array([np.cos(.17+j),np.sin(.17+j)])
        cov,_=C.metric_covectors(y,g,at,w,1. if j%2 else -1.)
        rows.append(C.coefficient_row(g,at,cov))
    jac=vstack(rows,format='csr')
    context=N.CompletePhysicalRiesz(s,c,scale,full)
    gram,combine=context.contact_map(jac,c,scale)
    independent=np.column_stack([jac@context.apply(row.toarray().ravel()) for row in rows])
    gram_error=float(np.max(abs(gram-independent))/max(1.,float(np.max(abs(independent)))))
    coefficients=rng.normal(size=len(rows))
    direction=combine(coefficients)
    representer_error=float(np.max(abs(jac@direction-gram@coefficients)) /
                            max(1.,float(np.max(abs(gram@coefficients)))))
    if max(gram_error,representer_error)>3e-9 or float(coefficients@gram@coefficients)<=0:
        raise ArithmeticError(('actual complete contact inverse',gram_error,representer_error))
    R.emit('actual-complete-periodic-normal-physical-fixture',field=R.sha(c),
           parent=physical.physical,metric=physical.original.metric_id,
           unknowns=s.size,actual_points=sum(g.npoints for g in gs),
           complete_matvec_relative=errors,raw_normal_relative=raw_relative,
           batch_rhs_maximum_error=batch_error,material_before=delta,
           forced_active_material_test=report,material_equality_error=abs(float(ell@x)-target),
           actual_contact_rows=len(rows),contact_gram_relative_error=gram_error,
           physical_combination_relative_error=representer_error,
           full_unknowns_and_all_couplings=True,whole_continuous_proof=False)


if __name__=='__main__':main()
