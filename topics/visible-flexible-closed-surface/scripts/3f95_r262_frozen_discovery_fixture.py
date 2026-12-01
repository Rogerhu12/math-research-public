"""Test the fixed induced reference against every physical phase of a nonzero candidate."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np


def run(load,C,g,c,arguments):
    parser=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for key in ('reference','parent','family-factory'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--family-inputs',required=True,type=Path,nargs='+')
    options,_=parser.parse_known_args(arguments)
    references=[options.family_factory,options.reference,options.parent,*options.family_inputs]
    factory=load('3f95_r262_frozen_discovery_family')
    with TemporaryDirectory() as scratch:
        archive=Path(scratch)/'nonzero-discovery.npz'
        saved=C.R.save(archive,g.s,c)
        restored=C.R.load_field(archive,g.s,True)
        if not np.array_equal(restored,c):
            raise ArithmeticError('warm and observer readback changed the actual field')
        inputs=[references[0],archive,*references[1:]]
        family=factory.load_family(*inputs)
        driver=load('3f95_root_registered_family_spacetime')
        D=driver.module('3f95_root_complete_spacetime_curvature_contacts')
        driver.install(D.R,archive,archive,Path(factory.__file__),inputs,family,
                       'triangle' if g.s.material_witness['kind'].endswith('triangle') else 'opposite-chord')
        N=load('3f95_root_complete_spacetime_banded_normal')
        sliced=load('3f95_root_complete_spacetime_time_sliced_grid')
        load('3f95_r262_corotating_spacetime').install(D,N,sliced)
        load('3f95_r262_corotating_rate').install(D,sliced,family.rate)
        fixed=D.R.Space(archive,archive,g.s.spans,g.s.modes,g.s.time_degree)
        for key in ('material_floor','material_headroom','curvature_search','diameter_search','offset_search'):
            setattr(fixed,key,getattr(g.s,key))
        unknown=np.zeros(fixed.shape)
        new=sliced.Grid(fixed,11,29,5,.317,'fixed-discovery-round-trip')
        if (g.labels!=new.labels or not np.array_equal(g.h,new.h) or not np.array_equal(g.u,new.u)
                or fixed.identity()['metric']!=family.original.metric_id
                or fixed.identity()['metric']==g.s.parent.original.metric_id):
            raise ArithmeticError('new fixed problem lost its material grid or metric identity')
        error=0.
        for ih,h in enumerate(g.h):
            for j in range(6):
                choices=[i for i,(chart,x) in enumerate(g.labels) if chart==j]
                ix=choices[(3+ih*7)%len(choices)]
                iu=(13*ih+j*3+4)%len(g.u)
                at=ih,ix,iu
                src=C.actual_six(g,c,at)
                dst=D.actual_six(new,unknown,at)
                error=max(error,float(np.max(abs(src-dst))))
        rng=np.random.default_rng(202612010655)
        direction=rng.normal(size=unknown.shape)*1e-4
        z=new.evaluate(unknown,True)
        true_initial=float(np.max(z[4][0]))
        j=new.tangent(direction,z[2],z[3])
        step=2e-5
        plus=new.evaluate(unknown+step*direction,True)[1]
        minus=new.evaluate(unknown-step*direction,True)[1]
        fd=float(np.max(abs((plus-minus)/(2*step)-j)))
        j0=float(np.max(abs(j[0])))
        test=rng.normal(size=j.shape)
        adj=float(abs(np.sum(j*test)-np.sum(new.tangent_adjoint(test,z[2],z[3])*direction)))
        mats=g.s.material(c)
        fixedm=fixed.material(unknown)
        material_error=abs(mats['material_lower']-fixedm['material_lower'])
        if max(error,true_initial,material_error)>3e-10 or fd>3e-7 or adj>3e-9 or j0<1e-6:
            raise ArithmeticError(('new fixed target differs from actual source',error,true_initial,j0,fd,adj,material_error))
        return dict(source_archive=saved,field=C.R.sha(c),rate=family.rate,
            physical=family.physical,reference=family.original.metric_id,
            source_whitening_metric=g.s.parent.original.metric_id,shape=list(g.s.shape),
            phase_count=len(g.h),six_endpoint_and_interior_chart_checks=6*len(g.h),
            maximum_physical_sixjet_difference=error,phase_zero_fixed_residual=true_initial,
            phase_zero_fixed_tangent_signal=j0,fixed_Jh_true_FD=fd,fixed_adjoint=adj,
            material_lower=fixedm['material_lower'],material_agreement=material_error,
            fixed_grid_peak=z[0]['peak'],fixed_grid_K=z[0]['K'],
            literal_warm_archive_checked=True,new_solver_steps=0)
