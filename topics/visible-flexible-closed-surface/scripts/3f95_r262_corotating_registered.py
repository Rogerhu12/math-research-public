"""Run the registered full-field solver in a physical co-rotating correction basis."""
import importlib.util
from pathlib import Path
import sys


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
    require_fixture='--physical-fixture' in sys.argv
    grouped='--grouped-normal' in sys.argv
    if grouped:
        sys.argv.remove('--grouped-normal')
    original=driver.module
    runtime={}
    def module(name):
        value=original(name)
        if name=='3f95_root_complete_spacetime_curvature_contacts':
            runtime['contacts']=value
        elif name=='3f95_root_complete_spacetime_banded_normal':
            runtime['normal']=value
        elif name=='3f95_root_complete_spacetime_time_sliced_grid':
            C,N=runtime['contacts'],runtime['normal']
            world_class=N.CompleteNormal
            adapter.install(C,N,value)
            if grouped:
                load('3f95_r262_corotating_grouped_normal').install(N,world_class,compare=require_fixture)
            if require_fixture:
                underlying=C.Contacts
                class WithPhysicalCheck(underlying):
                    def __init__(self,gs,c,*args,**kwargs):
                        super().__init__(gs,c,*args,**kwargs)
                        C.R.emit('actual-corotating-all-couplings-fixture',
                                 **checks.run(C,N,gs[0],c))
                C.Contacts=WithPhysicalCheck
        return value
    driver.module=module
    driver.main()


if __name__=='__main__':main()
