"""Run the registered full-field solver in a physical co-rotating correction basis."""
import argparse
import importlib.util
from pathlib import Path
import sys

import numpy as np


def load(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def main():
    driver=load('3f95_root_registered_family_spacetime')
    adapter=load('3f95_r262_corotating_spacetime')
    checks=load('3f95_r262_corotating_spacetime_fixture')
    original_arguments=sys.argv[1:]
    require_fixture='--physical-fixture' in sys.argv
    parser=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    parser.add_argument('--basis-rotation-rate',type=float,choices=(1.,1.5))
    parser.add_argument('--grouped-normal',action='store_true')
    parser.add_argument('--compact-edge',action='store_true')
    parser.add_argument('--green-column-pricing',action='store_true')
    parser.add_argument('--implicit-green',action='store_true')
    parser.add_argument('--near-metric-discovery',type=float,metavar='EPSILON')
    parser.add_argument('--positive-branch-mean',action='store_true')
    parser.add_argument('--branch-mask-exchange',action='store_true')
    parser.add_argument('--near-physical-stage',nargs=2,metavar=('produce-or-observe','FOLDER'))
    parser.add_argument('--bridge-from-field',type=Path)
    parser.add_argument('--near-physical-radius',type=float,default=2.)
    parser.add_argument('--near-physical-separate',action='append',nargs=2,metavar=('PRICED_DIRECTION','ALPHA'))
    parser.add_argument('--extend-initial-ray',nargs=2,metavar=('ACTUAL_FIELD','FRACTION'))
    parser.add_argument('--initial-ray-birth-probe',nargs=2,metavar=('DIRECTION','FRACTION'))
    parser.add_argument('--branch-mask-probe',nargs=2,metavar=('DIRECTION','FRACTION'))
    parser.add_argument('--positive-branch-probe',action='store_true')
    parser.add_argument('--previous-retained-field',type=Path)
    parser.add_argument('--retained-step',nargs=3,metavar=('PARENT','DIRECTION','FRACTION'))
    parser.add_argument('--near-metric-fixture',action='store_true')
    parser.add_argument('--fixed-r453-shoulders',action='store_true')
    parser.add_argument('--discover-common-fixture',action='store_true')
    parser.add_argument('--discover-common-metric',action='store_true')
    parser.add_argument('--discover-own-coorientation',action='store_true')
    parser.add_argument('--release-initial-curvature',action='store_true')
    options,rest=parser.parse_known_args()
    if options.near_physical_stage and (not options.branch_mask_exchange or options.near_physical_stage[0] not in ('produce','observe')):
        raise ValueError('staged near-metric pricing requires complete branch-mask pricing')
    if options.near_physical_separate and (not options.near_physical_stage or options.near_physical_stage[0]!='produce'):
        raise ValueError('a separated trial belongs to a new physical packet')
    sys.argv=[sys.argv[0],*rest]
    discovery=load('3f95_r262_discover_common_metric') if options.discover_common_fixture or options.discover_common_metric else None
    if options.discover_common_fixture and not require_fixture:
        raise ValueError('--discover-common-fixture requires --physical-fixture')
    if discovery and any(arg in rest for arg in ('--coorientation','--component-coorientation')):
        raise ValueError('discovery uses both actual surfaces and excludes fixed-reference curvature cones')
    if options.discover_own_coorientation and discovery is None:
        raise ValueError('own initial curvature branch requires free initial form discovery')
    if options.release_initial_curvature and not options.discover_own_coorientation:
        raise ValueError('initial curvature release requires the actual own-initial branch observer')
    near = load('3f95_r262_near_metric_discovery') if options.near_metric_discovery is not None else None
    if (options.positive_branch_mean or options.previous_retained_field is not None) and near is None:
        raise ValueError('positive branch mean requires near-metric discovery')
    if (options.branch_mask_exchange or options.branch_mask_probe or options.positive_branch_probe or options.retained_step) and not options.positive_branch_mean:
        raise ValueError('the probe and retained step require --positive-branch-mean')
    if sum(map(bool,(options.positive_branch_probe,options.branch_mask_probe,options.near_metric_fixture)))>1:
        raise ValueError('choose a single numerical fixture')
    if options.retained_step and options.previous_retained_field:
        raise ValueError('choose one source of retained principal directions')
    if options.near_metric_fixture and near is None:
        raise ValueError('the near-metric fixture requires an explicit common metric budget')
    if options.fixed_r453_shoulders and (discovery or options.basis_rotation_rate!=1. or '--normal-pose' not in rest):
        raise ValueError('R453 shoulder rays require a fixed metric, rate one and normal pose')
    if near and (not options.discover_common_metric or not options.release_initial_curvature or
                 '--normal-pose' not in rest or '--feasibility-restoration' not in rest or require_fixture):
        raise ValueError('near-metric discovery requires free initial branch/release, normal pose and restoration')
    own_branch=load('3f95_root_discovery_own_initial_branch') if options.discover_own_coorientation else None
    column_pricing=load('3f95_r262_green_column_generation') if options.green_column_pricing or options.implicit_green or near else None
    grouped=options.grouped_normal or options.compact_edge or discovery is not None
    def install_archive_reader(R):
        original_reader=R.load_field
        class TypedIdentityView:
            def __init__(self,space):
                self.space=space
            def identity(self):
                return {key:str(value) for key,value in self.space.identity().items()}
            def __getattr__(self,key):
                return getattr(self.space,key)
        def load_field(path,space,observe=False):
            return original_reader(path,TypedIdentityView(space),observe)
        R.load_field=load_field

    original=driver.module
    runtime={}
    def module(name):
        value=original(name)
        if name=='3f95_root_complete_spacetime_curvature_contacts':
            runtime['contacts']=value
        elif name=='3f95_root_full_feasibility_restoration' and column_pricing:
            if near:
                C=runtime['contacts']
                stage_args={} if options.near_physical_stage is None else dict(
                    physical_stage=options.near_physical_stage,physical_radius=options.near_physical_radius,
                    separate_trial=options.near_physical_separate)
                run_direction=near.install(C,value,column_pricing,runtime['physical_geometry'],options.near_metric_discovery,
                    load('3f95_r262_positive_branch_mean') if options.positive_branch_mean else None,
                    options.previous_retained_field,options.retained_step,
                    load('3f95_r262_branch_mask_events') if options.branch_mask_exchange else None,**stage_args)
                if options.positive_branch_probe:
                    value.main=lambda installed:load('3f95_r262_positive_branch_mean').probe(installed,near)
                if options.branch_mask_probe:
                    value.main=lambda installed:load('3f95_r262_branch_mask_events').probe(installed,*options.branch_mask_probe)
                if options.initial_ray_birth_probe:
                    if not options.branch_mask_exchange:raise ValueError('the birth probe needs actual initial surfaces')
                    value.main=lambda C:load('3f95_r262_initial_gaussian_ray').probe(C,load('3f95_r262_positive_branch_mean'),*options.initial_ray_birth_probe,extend=options.extend_initial_ray,
                        physical_geometry=runtime['physical_geometry'],ceiling=options.near_metric_discovery)
                if options.bridge_from_field:
                    if not options.retained_step or not options.positive_branch_mean:
                        raise ValueError('grid extension requires retained rays and the complete positive mean')
                    value.main=lambda C:load('3f95_r262_material_grid_bridge').run(C,load('3f95_r262_positive_branch_mean'),near,
                        runtime['physical_geometry'],options.near_metric_discovery,options.retained_step,options.bridge_from_field)
                if options.near_metric_fixture:
                    value.main=lambda C:near.fixture(C,run_direction,options.near_metric_discovery)
            else:
                column_pricing.install(runtime['contacts'],value,implicit=options.implicit_green)
        elif name=='3f95_root_complete_spacetime_banded_normal':
            runtime['normal']=value
        elif name=='3f95_root_complete_spacetime_time_sliced_grid':
            C,N=runtime['contacts'],runtime['normal']
            if options.basis_rotation_rate is not None or discovery:
                install_archive_reader(C.R)
            world_class=N.CompleteNormal
            adapter.install(C,N,value)
            if options.basis_rotation_rate is not None:
                load('3f95_r262_corotating_rate').install(C,value,options.basis_rotation_rate)
            if options.fixed_r453_shoulders:
                load('3f95_r262_fixed_waist_curvature_sites').install(C,value)
            if discovery:
                if near:
                    runtime['physical_geometry']=C.R.geometry_ok
                discovery.install(C,value)
                if own_branch:
                    own_branch.install(C,value)
                    if options.release_initial_curvature:
                        load('3f95_root_discovery_initial_curvature_release').install(C,value)
                if near:
                    near.observe(C,value)
            if grouped:
                edge=load('3f95_r262_corotating_compact_edge') if options.compact_edge else None
                load('3f95_r262_corotating_grouped_normal').install(N,world_class,compare=require_fixture and not discovery,compact_module=edge,phase_products=discovery)
            if column_pricing and not near:
                column_pricing.install(C,implicit=options.implicit_green)
            if require_fixture:
                underlying=C.Contacts
                class WithPhysicalCheck(underlying):
                    def check(self,g,at,row,function):
                        # The original physical fixture calls this only after all
                        # enclosing pose and branch constructors have completed.
                        if options.fixed_r453_shoulders and not runtime.get('checked_shoulder_fixture'):
                            runtime['checked_shoulder_fixture']=True
                            pattern=np.arange(np.prod(g.s.shape)).reshape(g.s.shape)
                            c=(((29*pattern+7)%101)-50)*2.**-23
                            report=load('3f95_r262_fixed_waist_curvature_sites').fixture(C,g.s,c)
                            C.R.emit('actual-fixed-shoulder-eigenray-fixture',**report)
                        if column_pricing and not runtime.get('checked_green_fixture'):
                            runtime['checked_green_fixture']=True
                            result=column_pricing.physical_fixture(C,N,self,g,self.c,options.implicit_green)
                            C.R.emit('actual-complete-Green-column-generation-fixture',**result)
                        return super().check(g,at,row,function)
                    def __init__(self,gs,c,*args,**kwargs):
                        super().__init__(gs,c,*args,**kwargs)
                        if discovery:
                            if runtime.get('checking_paired_physics'):
                                return
                            runtime['checking_paired_physics']=True
                            C.R.emit('actual-free-initial-complete-metric-fixture',
                                     **discovery.fixture(C,N,gs[0],c))
                            if own_branch:
                                C.R.emit('actual-discovery-own-initial-branch-fixture',
                                         **own_branch.fixture(C,gs[0],c))
                            fixed_check=load('3f95_r262_frozen_discovery_fixture')
                            C.R.emit('actual-separate-frozen-candidate-round-trip',
                                     **fixed_check.run(load,C,gs[0],c,original_arguments))
                            return
                        C.R.emit('actual-corotating-all-couplings-fixture',
                                 **checks.run(C,N,gs[0],c))
                        if options.compact_edge:
                            g=gs[0]
                            reference=Path(sys.argv[sys.argv.index('--shoulder')+1])
                            parent=Path(sys.argv[sys.argv.index('--parent')+1])
                            fine=type(g.s)(reference,parent,24,g.s.modes,g.s.time_degree)
                            for key in ('material_floor','material_headroom','diameter_search',
                                        'curvature_search','offset_search'):
                                setattr(fine,key,getattr(g.s,key))
                            child,transfer=C.R.P.prolong(c,24,fine.modes,fine.time_degree)
                            grid=type(g)(fine,11,29,5,.317,'actual-compact-edge-on-24-spans')
                            result=checks.run(C,N,grid,child,check_nesting=False)
                            C.R.emit('actual-compact-edge-nonempty-physical-fixture',
                                     same_parent_and_g=fine.identity()==g.s.identity(),
                                     prolongation=transfer,**result)
                C.Contacts=WithPhysicalCheck
        return value
    driver.module=module
    driver.main()


if __name__=='__main__':main()
