"""Continue from the three-sixteenths four-field prefix, preserving each accepted physical state."""
import json
from pathlib import Path
from shutil import copyfile
from joint_period_physical_torus_step import main as fit

def main():
    original=Path('previous')
    output=Path('world')
    tag='accepted_full_period_step_'
    prefix=[tag+f'{i:04d}' for i in range(1,5)]
    source=json.loads((original/(prefix[-1]+'_receipt.json')).read_text())
    if (source['checkpoint_run']!=48466367215 or source['checkpoint_artifact']!=16375823735 or
            source['direction_hash']!='41fcbaa1a19cb521aeeba9a675ab8c344523ca0d2cabd528cb0f6d3cf3f15485' or
            source['target_sha']!='2353fd2469e0447f7a060568b11c1a94804e910af6f20f5b3f63ea7bb431edfd' or
            source['trials'][source['chosen']]['gain']!=3/16):
        raise ArithmeticError('different actual fourth prefix')
    for j in range(5,8):
        fit(prefix,continue_frozen=True)
        memo=output/'the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json'
        raw=output/'complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz'
        returned=json.loads(memo.read_text())
        if returned['accepted_history']!=prefix or returned['target_sha']!=source['target_sha']:
            raise ArithmeticError('continuation switched a physical prefix or its tensor')
        if returned['chosen'] is None:
            print('stopped at actual accepted physical prefix',prefix[-1],flush=True)
            break
        name=tag+f'{j:04d}'
        for path,ending in ((memo,'_receipt.json'),(raw,'_directions.npz')):
            copyfile(path,output/(name+ending))
            copyfile(path,original/(name+ending))
        prefix.append(name)
        row=returned['trials'][returned['chosen']]
        print('new integrated finite physical prefix',name,row['gain'],row['held'],row['geometry'],row['period'],flush=True)

if __name__=='__main__':main()
