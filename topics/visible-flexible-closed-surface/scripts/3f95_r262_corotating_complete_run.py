"""Rebuild the physical D2 parent and run its co-rotating full-matrix fixture."""
import argparse
import importlib.util
import json
from pathlib import Path

p=Path(__file__).with_name('3f95_root_d2_complete_run.py')
spec=importlib.util.spec_from_file_location('native_d2_run',p)
native=importlib.util.module_from_spec(spec);spec.loader.exec_module(native)


class Run(native.Run):
    grouped_normal=False
    compact_edge=False
    discover_common=False

    def publish(self,title,summary):
        if self.discover_common and title=='Actual D2 full geometry fixture completed':
            summary={**summary,'component_coorientation':False,'old_metric_for_units':True,
                     'new_metric_frozen':False,'paired_initial_differential':True}
        # The accepted production roots and their full SHA are still written
        # by the native producer. This fixture only records bounded log rows.
        print(json.dumps(dict(stage='r262-corotating-D2-observation',title=title,
                              summary=summary),ensure_ascii=False),flush=True)

    def execute(self,label,argv,report=True):
        args=list(argv)
        for i,item in enumerate(args):
            if Path(str(item)).name=='3f95_root_registered_family_spacetime.py':
                args[i]=str(self.source/'3f95_r262_corotating_registered.py')
                if self.grouped_normal:args.append('--grouped-normal')
                if self.compact_edge:args.append('--compact-edge')
                if self.discover_common:
                    args[:]=[p for p in args if p not in ('--coorientation','--component-coorientation')]
                    args.extend(('--basis-rotation-rate','1.5','--discover-common-fixture'))
        result=super().execute(label,args,report=False)
        if label=='actual-full-physical-contact-fixture':
            records=[]
            separator=[]
            paired=[]
            with (self.directory/(label+'.log')).open() as f:
                for line in f:
                    if line.startswith('{'):
                        row=json.loads(line)
                        if row.get('stage')=='actual-corotating-all-couplings-fixture':
                            records.append(row)
                        if row.get('stage')=='actual-free-initial-complete-metric-fixture':
                            paired.append(row)
                        if row.get('stage')=='actual-compact-edge-nonempty-physical-fixture':
                            separator.append(row)
            if self.discover_common:
                if len(paired)!=1 or paired[0]['frozen_new_metric'] or not paired[0]['material_KKT']['constrained']:
                    raise ValueError('missing independent paired physical rows or active material solve')
                return result
            if len(records)!=1 or not records[0]['forced_material_KKT']['constrained']:
                raise ValueError('the independent co-rotating normal and active KKT were not run')
            if self.grouped_normal and not records[0].get('per_phase_reference_material_KKT'):
                raise ValueError('the grouped and literal matrices were not compared on the actual material constraint')
            if self.compact_edge and (len(separator)!=1 or not separator[0]['same_parent_and_g'] or
                                      not separator[0]['per_phase_reference_material_KKT']['KKT']['constrained']):
                raise ValueError('missing actual compact-edge comparison at 24 radial spans')
        return result


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--production',action='store_true')
    p.add_argument('--grouped-normal',action='store_true')
    p.add_argument('--compact-edge',action='store_true')
    p.add_argument('--discover-common-fixture',action='store_true')
    args=p.parse_args()
    if args.discover_common_fixture and args.production:
        p.error('discovery fixture is a separate experiment')
    run=Run(args.source,args.out)
    run.grouped_normal=args.grouped_normal or args.compact_edge
    run.compact_edge=args.compact_edge
    run.discover_common=args.discover_common_fixture
    run.fixture_only=not args.production
    run.component_geometry=True
    run.restore_feasibility=args.production
    try:run.main()
    finally:run.stop.set()
