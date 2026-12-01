"""Run the original full normal/contact solver with the first actual parent's rays.

This entry is used only if discovery has no accepted step at the first level.
It constructs the physical initial-principal contacts at the literal zero
correction and unions them with every saved trial-bank ray on the same parent.
Normal accepted-step continuation uses the unmodified period solver.
"""
import hashlib
import importlib.util
from pathlib import Path
from types import SimpleNamespace
import argparse,sys
import numpy as np

def module(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value

def main():
    cli=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    cli.add_argument('--initial-trial-directory',type=Path,required=True)
    opts,rest=cli.parse_known_args()
    sys.argv=[sys.argv[0],*rest]
    full=module(Path(__file__).with_name('3f95_root_marked_period_full_riesz.py'))
    original_module=full.module

    def custom_module(path):
        entry=original_module(path)
        if Path(path).name!='3f95_root_c493_complementarity.py':
            return entry
        original_main=entry.main
        def no_prior_step():
            idx=sys.argv.index('--continuous-grid-bridge-start')
            warm=sys.argv[idx+1]
            del sys.argv[idx:idx+2]
            original_load=entry.load
            def load(name):
                helper=original_load(name)
                if name!='3f95_root_continuous_branch_discovery':
                    return helper
                old_install=helper.install
                def attach(C,restore,pricing,physical,ceiling,mean,*args,**kwargs):
                    result=old_install(C,restore,pricing,physical,ceiling,mean,*args,**kwargs)
                    def initial_rays(C,grids,c,_):
                        if np.any(c):raise ValueError('expected the genuine zero-correction native parent')
                        signature=mean.grid_signature(grids)
                        parent=C.R.sha(c)
                        rays=mean.retained_from_zero(C,grids,c)
                        records=0
                        for file in sorted(opts.initial_trial_directory.glob('*.npz')):
                            with np.load(file,allow_pickle=False) as z:
                                if str(z['base'])!=parent:continue
                                if str(z['grid_sha'])!=signature or str(z['direction_sha'])!=C.R.sha(z['direction']):
                                    raise ValueError('trial ray bank belongs to different physical data')
                                for ig,ih,ix,iu,sign,p,q,floor in z['retained']:
                                    at=tuple(map(int,(ih,ix,iu)));k=int(ig)
                                    if (ig!=k or not 0<=k<len(grids) or tuple((ih,ix,iu))!=at or ih!=0
                                            or not 0<=ix<len(grids[k].labels) or not 0<=iu<len(grids[k].u)
                                            or sign not in (-1.,1.) or not np.isfinite(floor) or floor<=0.
                                            or abs(np.hypot(p,q)-1.)>5e-15):
                                        raise ValueError('invalid literal initial material ray')
                                    key=(k,*at,sign,p,q,floor)
                                    rays[key]=(k,at,sign,np.array((p,q)),floor)
                            records+=1
                        C.R.emit('actual-current-native-principal-ray-bank',field=parent,grid=signature,
                                 rays=len(rays),trial_files=records,prior_accepted_steps=0)
                        return rays
                    proxy=SimpleNamespace(load_step=initial_rays,grid_signature=mean.grid_signature)
                    restore.main=lambda actual:full.run(actual,proxy,helper,physical,ceiling,None,warm)
                    return result
                helper.install=attach
                return helper
            entry.load=load
            original_main()
        entry.main=no_prior_step
        return entry
    full.module=custom_module
    full.main()

if __name__=='__main__':main()
