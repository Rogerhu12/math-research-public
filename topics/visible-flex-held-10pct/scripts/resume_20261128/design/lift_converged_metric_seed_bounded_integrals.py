#!/usr/bin/env python3
"""Use complete row-batched material integrals in the original full mode lift.

The previous metric-failed-source validator, complete nodal transfer and all
finite six-jet checks are unchanged.  Only the two independent material Gauss
integrals receive an explicitly pinned storage adapter.  Original Base.initial
calls are observed and unused allocator pages are released after each call.
"""
import argparse
import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import sys
import time

HERE=Path(__file__).resolve().parent
PREVIOUS_SHA='9e8327cf8e1fe97fec95a912fa04f07ddb7ea5ac23476a46f92d4be9a22feb66'
TRIM_SHA='12c18e96f333b588c9e8ac8db423976d2210f36c705b40c467f144d9a06994eb'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec)
    sys.modules[name]=value
    spec.loader.exec_module(value)
    return value


def save(path,value):
    temporary=path.with_suffix(path.suffix+'.tmp')
    temporary.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
    temporary.replace(path)


def main():
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--material-integral-adapter',type=Path)
    parser.add_argument('--material-integral-adapter-sha256')
    options,arguments=parser.parse_known_args()
    previous_path=HERE/'lift_converged_metric_seed.py'
    if sha(previous_path)!=PREVIOUS_SHA:
        raise ValueError('The complete metric-failed-source lift changed')
    previous=module('_held10_complete_lift_before_integral_storage',previous_path)
    if '--help' in arguments or '-h' in arguments:
        sys.argv=[str(previous_path),*arguments]
        return previous.main()
    if options.material_integral_adapter is None or not options.material_integral_adapter_sha256:
        raise ValueError('The explicitly reviewed material integral adapter must be pinned')
    adapter_path=options.material_integral_adapter.resolve()
    if sha(adapter_path)!=options.material_integral_adapter_sha256:
        raise ValueError('The complete integral storage adapter changed')
    adapter=module('_held10_complete_material_integral_storage',adapter_path)
    trim_path=HERE/'complete_factor_mmap.py'
    if sha(trim_path)!=TRIM_SHA:
        raise ValueError('The existing unused-allocator release source changed')
    trim=module('_held10_complete_lift_allocator_release',trim_path)
    if arguments.count('--outdir')!=1:
        raise ValueError('One new complete-lift outdir is required')
    out=Path(arguments[arguments.index('--outdir')+1]).resolve()
    receipt=out.with_name(out.name+'-integral-storage-execution.json')
    journal=out.with_name(out.name+'-integral-storage-phases.jsonl')
    if receipt.exists() or journal.exists():
        raise FileExistsError('Complete integral-storage execution records must be new')
    started=time.monotonic()
    record=dict(kind='complete_original_mode_lift_with_row_batched_material_integrals',
        status='starting_complete_integral_storage_entry',
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        command=sys.argv,
        source_hashes={str(Path(__file__).resolve()):sha(__file__),
            str(previous_path):sha(previous_path),str(adapter_path):sha(adapter_path),
            str(trim_path):sha(trim_path)},
        position_integral_rows=64,weighted_integral_rows=64,
        original_complete_source_gate_nodal_transfer_and_six_jets_retained=True,
        original_all_angle_nodes_Gauss_nodes_weights_parameter_columns_retained=True,
        original_outer_center_cumsum_mean_and_complete_evaluate_cache_retained=True,
        source_accepted=False,output_accepted=False,new_BVP_or_Jacobian=False,
        constructor_calls=0,constructor_returns=0,
        initial_calls=0,initial_returns=0,integral_installations=0)
    save(receipt,record)

    def phase(event_name,**fields):
        row=dict(event=event_name,
            utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            seconds=time.monotonic()-started,memory=trim.memory(),**fields)
        with journal.open('a') as stream:
            stream.write(json.dumps(row,allow_nan=False)+'\n')
            stream.flush()
        record['last_observed_phase']=row
        save(receipt,record)

    previous_module=previous.module
    restorers=[]
    def intercept_module(name,path):
        value=previous_module(name,path)
        if name!='_metric_seed_original_complete_lift':
            return value
        original_load=value.module
        def load_original(name,path):
            loaded=original_load(name,path)
            if name=='resize_core':
                actual=sys.modules[loaded.MaterialFlattenedSupportCore.__module__]
                installation,restore=adapter.install(actual,position_rows=64,weighted_rows=64)
                restorers.append(restore)
                record['integral_installations']+=1
                record['actual_integral_storage_installation']=installation
                phase('complete_material_integral_storage_installed',
                      actual_material_module=str(Path(actual.__file__).resolve()))
            if name=='resize_coupler':
                original_build=loaded.adaptive.build_classes
                def build_classes(*args,**kwargs):
                    Flow,Base=original_build(*args,**kwargs)
                    original_constructor=Base.__init__
                    def constructor(self,*args,**kwargs):
                        record['constructor_calls']+=1
                        ordinal=record['constructor_calls']
                        requested_modes=(args[3] if len(args)>3 else kwargs.get('M'))
                        phase('original_complete_BVP_constructor_enter',ordinal=ordinal,
                              requested_modes=requested_modes)
                        try:
                            result=original_constructor(self,*args,**kwargs)
                            record['constructor_returns']+=1
                            phase('original_complete_BVP_constructor_return',ordinal=ordinal,
                                  modes=self.M)
                            return result
                        except BaseException as error:
                            phase('original_complete_BVP_constructor_exception',ordinal=ordinal,
                                  original_exception=type(error).__name__+': '+str(error))
                            raise
                    Base.__init__=constructor
                    restorers.append(lambda: setattr(Base,'__init__',original_constructor))
                    original_initial=Base.initial
                    def initial(self,*args,**kwargs):
                        record['initial_calls']+=1
                        ordinal=record['initial_calls']
                        phase('original_complete_initial_enter',ordinal=ordinal,modes=self.M,
                              original_projection_angular=max(2048,128*self.M))
                        try:
                            result=original_initial(self,*args,**kwargs)
                            record['initial_returns']+=1
                            phase('original_complete_initial_return',ordinal=ordinal,modes=self.M)
                            return result
                        except BaseException as error:
                            phase('original_complete_initial_exception',ordinal=ordinal,modes=self.M,
                                  original_exception=type(error).__name__+': '+str(error))
                            raise
                        finally:
                            phase('unused_allocator_release_after_original_initial',ordinal=ordinal,
                                  release=trim.collect_and_trim())
                    Base.initial=initial
                    restorers.append(lambda: setattr(Base,'initial',original_initial))
                    return Flow,Base
                loaded.adaptive.build_classes=build_classes
                restorers.append(lambda: setattr(loaded.adaptive,'build_classes',original_build))
            return loaded
        value.module=load_original
        restorers.append(lambda: setattr(value,'module',original_load))
        return value
    previous.module=intercept_module
    sys.argv=[str(previous_path),*arguments]
    try:
        result=previous.main()
        if record['integral_installations']!=1:
            raise ValueError('Expected one actual complete material integral installation')
        record['status']='original_complete_lift_with_bounded_integrals_returned'
        return result
    except BaseException as error:
        record.update(status='complete_integral_storage_lift_interrupted_or_failed',
                      actual_exception=type(error).__name__+': '+str(error))
        raise
    finally:
        previous.module=previous_module
        for restore in reversed(restorers):
            restore()
        record.update(seconds=time.monotonic()-started,
            maximum_process_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        save(receipt,record)
        print(json.dumps(dict(status=record['status'],receipt=str(receipt),
                              sha256=sha(receipt))),flush=True)


if __name__=='__main__':
    main()
