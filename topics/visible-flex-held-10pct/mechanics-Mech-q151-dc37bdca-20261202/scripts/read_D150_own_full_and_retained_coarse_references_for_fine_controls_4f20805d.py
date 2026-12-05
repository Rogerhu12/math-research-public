"""Inventory the D150 history using the two reference labels recorded by that source."""
import inspect
from pathlib import Path

import read_remaining_three_own_wall_coarse_histories_for_fine_controls_4f20805d as inventory


def diameter_inspector():
    original = inspect.getsource(inventory.inspect_archive)
    declaration = "        for key,ref in expected.items():"
    old_label = "            label={'full':'full_F5','retained':'retained_canonical_F15'}[key]"
    inventory.require(original.count(old_label) == original.count(declaration) == 1,
                      'Changed coarse natural-reference reader')
    check = """        require((p['label'],p['size'],p['h_mm'])==('D060','D150',.6)
                and material['scale']==.8268001397202 and material['own_D150_natural_A_ancestry']
                and mat['sha256']=='f878a34aa3446cac033803f994abf6ec2654cb9026df9b14161d9c17edae0156'
                and set(expected)=={'full','retained'},'Different measured diameter reference source')
"""
    choose = """            label=ref['identity']['label']
            wanted,dim={'full':('full_F5_D150',3009),'retained':('retained_canonical_F15_D150',2985)}[key]
            require((label,ref['identity']['dimension'],ref['identity']['h_mm'])==(wanted,dim,.6),
                    'Different D150 target reference identity')"""
    text = original.replace(declaration,check + declaration).replace(old_label,choose)
    env = dict(inventory.inspect_archive.__globals__)
    exec(compile(text, str(Path(__file__))+'::original_D150_archive','exec'),env)
    return env['inspect_archive']


if __name__=='__main__':
    inventory.inspect_archive = diameter_inspector()
    inventory.main()
