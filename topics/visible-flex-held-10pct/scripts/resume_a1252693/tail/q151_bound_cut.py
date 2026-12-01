"""Verify the complete native nonlinear physical cut packet independently of the interior trajectory sampler."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from q151_annulus import R, digest


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','root','jets','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();work=a.work.resolve();source=a.jets.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    read=lambda p:json.loads(p.read_text())
    bind=read(work/'binding.json');final=read(a.root/'history.json')[-1];m=len(bind['normalized_U'])
    state=a.root/'verified-state.npz';s=np.load(state);raw=read(source/'state.json')
    assert final['fresh_jacobian'] and final['norm']==max(final['blocks'].values())<1e-9 and min(final['A'],final['D'])>0
    assert float(s['linear_backward_error'])<1e-11 and np.array_equal(raw['states'],s['states']) and np.array_equal(raw['graph'],s['graph'].ravel())
    assert s['states'].shape==(1+144*read(work/'runtime.json')['depth'],2*m)
    model=(work/'native').resolve();driver=model/'scripts/q151-verified-cut.mjs';ref=model/'repro/source-root';Jfile=source/'jets.json'
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(ref),CLOSING_TAIL_CACHE=str(ref/'topics/large-amplitude-twist-flex/scripts'),M3_FULL_GRAPH=str(work/'graph.json'),M3_FULL_GRAPH_SHA256=digest(work/'graph.json'),VISIBLE_FLEX_NATIVE_MANIFEST=str(model/'native-manifest.json'),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(model/'native-manifest.json'),VISIBLE_FLEX_NATIVE_RUN_DIR=str(out/'unused-native'))
    # The original native manifest forbids unreviewed loader overrides.
    # Keep that guard; do not inject the parent Python toolchain into Node.
    for key in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(key,None)
    with tempfile.TemporaryDirectory() as tmp:
        fresh=Path(tmp)/'cut.json'
        subprocess.run(['node','--max-old-space-size=300','--max-semi-space-size=4',driver,work/'runtime.json',source/'state.json',fresh,Path(tmp)/'first-audit.json','0','1'],env=env,check=True)
        assert fresh.read_bytes()==Jfile.read_bytes()
    j=read(Jfile);j0=j['jets'];J=np.asarray(j['J']['matrix']).reshape(3*m+2,m)
    P=np.r_[j0['meanSlopeCorrection'],j0['slope']]/bind['physical_w'];G=R*np.vstack((J[2*m],J[:m]));second=np.r_[j0['meanSecondCorrection'],j0['second']]/bind['h']
    assert min(j0['minLeading'],j0['minD'])>0 and np.isfinite(J).all() and np.isfinite(P).all() and np.isfinite(second).all()
    dest=out/'boundary.npz';np.savez_compressed(dest,U=np.asarray(bind['normalized_U']),P=P,J=G,physical_second=second,geometry=bind['annulus_geometry'],source_field=bind['annulus_sha256'])
    report=dict(verified=True,verified_nonlinear_deep=True,saved_root=digest(state),field=bind['annulus_sha256'],metric=bind['annulus_geometry'],scale=bind['annulus_scale'],root_blocks=final['blocks'],min_A=final['A'],min_D=final['D'],
                J_shape=list(J.shape),bound_native_J=digest(Jfile),verified_source=digest(driver),source_input=digest(source/'state.json'),boundary_sha256=digest(dest),full_trajectory_audit='independent separate return',
                scope='Actual complete nonlinear all-node root and its fresh full physical cut Jacobian, reproduced on the original physical kernel. All-sample interior trajectory metrics are recorded separately.')
    (out/'return.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)
if __name__=='__main__':main()
