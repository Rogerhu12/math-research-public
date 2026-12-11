"""Reprice the actual pending focal witnesses of the one-thirty-second world and replay their saved bins."""
import inspect
import hashlib
import io
import json
import zipfile
from pathlib import Path

import numpy as np

import actual_remaining_successive_cells as pending
import whole_new_one_thirty_second as geom

ID=48692904724
ZIP='5d269bb515c1e3265bdb49f4222a5c1fe310475054531f143891bd8a2c102192'
EXPECTED='543129787d545947505276c236f9386a8203f2035899bce7922007f98b926e57'


def actual():
    bound=json.loads((Path('previous')/'bound_complete_physical_parent.json').read_text())
    if bound['run']!=ID or bound['sha256']!=ZIP:raise ArithmeticError('wrong complete continuous cover')
    code=inspect.getsource(geom.actual)
    a="namespace=dict(incoming.__dict__)"
    if code.count(a)!=1:raise ArithmeticError('world restoration changed')
    code=code.replace(a,"namespace={**incoming.__dict__,'ID':ID,'ZIP':ZIP}")
    env={**geom.__dict__,'ID':ID,'ZIP':ZIP}
    exec(compile(code,'restore-the-specific-covered-one-thirty-second-physical-world','exec'),env)
    data=env['actual']()
    if geom.incoming.fit.digest(data[0])!=EXPECTED:raise ArithmeticError('restored integer world mismatch')
    return data


def complete_archive():
    directory=Path('..')
    numbered=[(int(p.stem.split('-')[-1]),p) for p in directory.glob('saved-*.zip')]
    last=max(numbered,default=(0,directory/'saved.zip'))[1]
    with last.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=ZIP:raise ArithmeticError('wrong addressed cover archive')
    return last


def main():
    archive=complete_archive()
    with zipfile.ZipFile(archive) as z:
        paths={Path(n).name:n for n in z.namelist()}
        rec=json.loads(z.read(paths['continuous_geometry_of_the_saved_one_thirty_second_joint_physical_torus.json']))
        old=np.loadtxt(io.BytesIO(z.read(paths['remaining-full-step-focal.txt'])),dtype=np.int64,ndmin=2)
        if z.read(paths['remaining-full-step-doubly-normal.txt']).strip():raise ArithmeticError('unexpected unpriced pair')
        with np.load(io.BytesIO(z.read(paths['slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz']))) as data:
            counts=data['counts'].copy()
    if (rec['integer_world']!=EXPECTED or rec['focal_remaining']!=18718 or rec['pair_remaining']!=0 or
        counts.shape[0]!=332 or old.shape!=(18718,4) or sorted(set(old[:,0]))!=[0,1,328] or
        not np.array_equal(np.bincount(old[:,0],minlength=332),counts[:,5])):
        raise ArithmeticError('parent residual incidence counts mismatch')
    code=inspect.getsource(pending.main)
    reference="Path('..')/'saved.zip'"
    if code.count(reference)!=1:raise ArithmeticError('pending reader no longer has one parent archive')
    code=code.replace(reference,'VERIFIED_ARCHIVE')
    a=code.index("    check=json.loads(");b=code.index("    tr=proof['diameter_tree']",a)
    code=code[:a]+"    if CHECK(K)!=EXPECTED:raise ArithmeticError('different actual physical world')\n"+code[b:]
    env={**pending.__dict__,'actual_selected':actual,'CHECK':geom.incoming.fit.digest,'EXPECTED':EXPECTED,'VERIFIED_ARCHIVE':archive}
    exec(compile(code,'price-directed-focal-points-and-replay-only-three-residual-slabs','exec'),env)
    env['main']()


if __name__=='__main__':
    main()
