"""Rebuild and recheck the shared changed two-jet and the strict fixed-metric cap improvement from frozen controls."""
import argparse,json,os,subprocess,sys
from pathlib import Path
import numpy as np
from arc_port_jet import sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('old-shoulder','old-cap','field','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--deep',type=Path,help='Required for certification; unused by --build-only')
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--build-only',action='store_true',help='Restore the frozen fields and enforce their original SHA-256 identities, without repeating the registered certificates.')
    a=p.parse_args()
    if not a.build_only and a.deep is None:p.error('--deep is required unless --build-only')
    here=Path(__file__).resolve().parent;scripts=a.scripts.resolve()
    out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    par=here/'parameters/keep-arc-port';frozen=json.loads((par/'controls.json').read_bytes())
    assert sha(a.old_shoulder)==frozen['old_shoulder'] and sha(a.old_cap)==frozen['old_cap'] and sha(a.field)==frozen['field']
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,[here,scripts/'resume_980f70e5',scripts,scripts/'resume_a1252693/geometry',scripts/'resume_a1252693/twofold',scripts/'resume_605683e0/regular_prefix',scripts/'resume_closed'])),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(name,*options):
        file=here/(name+'.py')
        if not file.exists():file=scripts/'resume_980f70e5'/file.name
        subprocess.run([sys.executable,file,*map(str,options)],check=True,env=env)
    def arr(x):return np.asarray([float.fromhex(v) for v in x],dtype='<f8')
    port=out/'port.npz';q=frozen['preliminary_shoulder_control'];small=out/'preliminary-control.npz'
    np.savez_compressed(port,odd=frozen['odd'],even=frozen['even'],jets=np.stack([arr(v) for v in frozen['jet_hex']]),
        radius=float.fromhex(frozen['R_hex']),radius_s=float.fromhex(frozen['rs_hex']),slope=float.fromhex(frozen['W_hex']))
    assert sha(port)==frozen['arc_array']
    np.savez_compressed(small,coefficients=np.stack([arr(row) for row in q['coefficients']]),
        cap_amplitudes=arr(q['amplitudes']),knots=arr(q['knots']),radial_degree=q['radial_degree'],angular_modes=q['angular_modes'],
        vertical=q['vertical'],max_original_grid=q['training_max'],shoulder_band=q['band'],cap_source='',shoulder_source='')
    assert sha(small)==q['optimizer_npz']
    pre=out/'preliminary.npz'
    run('apply_tensor_spline','--tensor',a.old_shoulder,'--controls',small,'--out',pre.with_suffix('.json'))
    assert sha(pre)=='bb6cc01e7ea9a0157aa4b5d72db9f366b2754cc4ccc32baa2557fab19708b6cb'
    keys={}
    for side in ('cap','shoulder'):
        keys[side]=out/(side+'-widths.json')
        spec=dict(side=side,projection=sha(port),cap=sha(a.old_cap),physical_widths=arr(frozen['width_hex'][side]).tolist(),origin=sha(par/'controls.json'))
        keys[side].write_text(json.dumps(spec,indent=2)+'\n')
    run('install_arc_port','--shoulder',pre,'--cap',a.old_cap,'--port',port,'--shoulder-lift',keys['shoulder'],'--cap-lift',keys['cap'],'--out',out/'level')
    sh=out/'level/shoulder.npz';cap=out/'level/cap.npz'
    assert sha(sh)=='f0c62bd83baa3c9c2025e11565d9375d58546e4cb20202e8c46cbf28b68736bb' and sha(cap)=='2c46e522806619fe278b7ab6961e95538f6b80e6f76552a15bf42cc3493941ef'
    if a.build_only:
        print(json.dumps(dict(shoulder=str(sh),shoulder_sha256=sha(sh),cap=str(cap),cap_sha256=sha(cap),certificates='previously registered; not repeated')),flush=True)
        return
    common=['--shoulder',sh,'--cap',cap,'--field',a.field];proof=out/'cap-proof.json';spec=out/'cap-spectrum.json';comp=out/'comparison.json'
    run('arc_port_gram',*common,'--out',out/'seam.json')
    run('refined_cap_certificate',*common,'--geometry',a.geometry,'--deep',a.deep,'--out',proof)
    run('arc_cap_spectrum',*common,'--geometry',a.geometry,'--proof',proof,'--out',spec)
    run('arc_cap_comparison','--old-shoulder',a.old_shoulder,'--old-cap',a.old_cap,'--new-cap',cap,'--field',a.field,'--spectrum',spec,'--out',comp)
    frozen_hash=json.loads((par/'checks.json').read_bytes())
    for name,ref in frozen_hash['outputs'].items():assert sha(out/name)==ref,(name,sha(out/name),ref)

if __name__=='__main__':main()
