"""Continue the accepted physical step and publish each subsequent accepted state."""
import json
from pathlib import Path
from shutil import copyfile
import subprocess
import sys

stem='accepted_full_period_step_'
received='the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json'
directions='complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz'

if __name__=='__main__':
    if len(sys.argv)>1:
        if sys.argv[1]!='--one' or len(sys.argv)<3:
            raise ValueError('expected one accepted prefix')
        from joint_period_physical_torus_step import main
        main(tuple(sys.argv[2:]))
        raise SystemExit(0)
    source=Path('previous')
    out=Path('world')
    tags=[p.name[:-len('_receipt.json')] for p in sorted(source.glob(stem+'????_receipt.json'))]
    if not tags or tags!=[stem+f'{i:04d}' for i in range(1,len(tags)+1)]:
        raise ValueError('a contiguous authenticated series of accepted fields is required')
    for _ in range(3):
        subprocess.run([sys.executable,__file__,'--one',*tags],check=True)
        receipt=json.loads((out/received).read_text())
        if receipt['accepted_history']!=tags:
            raise ArithmeticError('unknown physical prefix')
        if receipt['chosen'] is None:
            print('No new field accepted; keeping the last verified input.',flush=True)
            break
        tag=stem+f'{len(tags)+1:04d}'
        for name,suffix in ((received,'_receipt.json'),(directions,'_directions.npz')):
            for dest in (out,source):
                copyfile(out/name,dest/(tag+suffix))
        tags.append(tag)
        print('Accepted and archived actual new physical prefix',tags[-1],flush=True)
