"""Read the K81/M13 local fold, its actual source cursor and its recorded natural matrix from one archive."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_K81_and_affine60_actual_M11_fold_source_sections_4f20805d as retained

archive, signed, require = retained.archive, retained.signed, retained.require


def collector():
    source = inspect.getsource(retained.collect)
    changes = [
        ("(30,81,4656,4648,5628,5620,.05), (60,65,3745,3736,4525,4516,.028)", "(30,81,5628,5620,6600,6592,.05),", 1),
        ("K=K,M=11", "K=K,M=13", 1),
        ("m['M']==11", "m['M']==13", 1),
        ("embedded_M9_fold_in_M11", "embedded_M11_fold_in_M13", 2),
        ("original_M9_and_initial_M11_sections.json", "original_K81_M11_and_initial_M13_sections.json", 1),
        ("initial['original_affine_chord']", "initial.get('original_affine_chord')", 1),
        ("initial['initial_M11_sections']", "initial['initial_M13_sections']", 1),
        ("step['source']['index_sha256']", "step['physical_source']['index_sha256']", 1),
        ("'adjacent_M9_M11'", "'adjacent_M11_M13'", 1),
    ]
    for before, after, count in changes:
        require(source.count(before) == count, 'Different K81 fold reader token '+before)
        source = source.replace(before, after)
    scope = dict(retained.collect.__globals__)
    exec(compile(source, __file__+'::K81_M13_original_fold', 'exec'), scope)
    return scope['collect']


def hash_member(z, name, target=None):
    sha = hashlib.sha256()
    with z.open(name) as stream:
        while chunk := stream.read(2**20):
            sha.update(chunk)
            if target is not None:
                target.write(chunk)
    return sha.hexdigest()


def array_hash(x):
    h=hashlib.sha256()
    for i in range(0, len(x), 64):
        h.update(memoryview(np.ascontiguousarray(x[i:i+64], dtype='<f8')).cast('B'))
    return h.hexdigest()


def native_frame(z, result, tmp):
    prefix = 'reference_matrices/'
    candidates = []
    for name in z.namelist():
        path = Path(name)
        if len(path.parts)!=3 or not name.startswith(prefix) or path.name!='index.json':
            continue
        rec = json.loads(z.read(name))
        matrix = rec.get('matrices',{}).get('direct',{})
        if matrix.get('dimension')==6600:
            candidates.append((path,matrix))
    require(len(candidates)<=1, 'Multiple natural K81/M13 matrices in the same archive')
    coord = Path(prefix)/result['contract']/'K81_M13_physical_coordinates.json'
    native = dict(matrix=None, coordinates=None, complete=False)
    if not candidates:
        require(coord.as_posix() not in z.namelist(),'Coordinates without their K81 natural metric')
        return native
    path,matrix = candidates[0]
    for part in matrix['upper_parts']:
        require(Path(part['file']).name==part['file'] and
                hash_member(z,(path.parent/part['file']).as_posix())==part['sha256'],
                'Changed archived upper matrix part')
    native['matrix']=dict(member=path.as_posix(),sha256=hash_member(z,path.as_posix()),
                           dimension=6600,matrix_sha256=matrix['matrix_sha256'])
    if coord.as_posix() not in z.namelist():
        return native
    rec=json.loads(z.read(coord.as_posix()))
    require(rec['contract']==result['contract'] and rec['natural_sha256']==matrix['matrix_sha256'],
            'The coordinate index and its measured natural matrix differ')
    target=tmp/'physical-coordinates.npz'
    with target.open('wb') as dst:
        coordinate_hash=hash_member(z,coord.with_suffix('.npz').as_posix(),dst)
    require(rec['sha256']==coordinate_hash,'Changed original coordinate array')
    with np.load(target,allow_pickle=False) as raw:
        D=raw['D']
        require(D.shape==(6600,6592),'Different physical K81/M13 section')
        native['D_sha256']=array_hash(D)
        del D
        L=raw['L']
        require(L.shape==(6600,2),'Different two-control lift')
        native['L_sha256']=array_hash(L)
        native['one_mm_radial_lift_sha256']=array_hash(L[:,0])
    native.update(coordinates=coord.as_posix(),coordinate_index_sha256=hash_member(z,coord.as_posix()),
                  coordinate_npz_sha256=coordinate_hash,complete=True)
    first='original_K81_M11_and_initial_M13_sections.json'
    if first in z.namelist():
        frame=json.loads(z.read(first))['native']
        require(frame['fixed_basis_sha256']==native['D_sha256'] and frame['lift_sha256']==native['L_sha256']
                and frame['natural_reference']['new_sha256']==matrix['matrix_sha256'] and
                frame['new_fixed_rank']==6592 and frame['added_rank']==972,'Different original frame witnesses')
        native['original_frame_witness']=frame
    return native


def run(a,p):
    archive.original(signed.BASE/p['producer_entry'][0],p['producer_entry'][1])
    original=signed.read_registered(p['producer_request'])
    job=signed.read_registered(p['producer_job'])
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as directory:
        root=Path(directory)
        src=root/'K81-M13-fold.zip'
        archive.archive_download(p,src)
        with ZipFile(src) as z:
            result=collector()(z,original,p,job)
            result['native_M13']=native_frame(z,result,root)
        archive.save(a.out/'actual_30_K81_M13_native_frame.json',result['native_M13'])
        for field in ('source_cursors','initial_sections','trials','measured_centers'):
            values=result.pop(field)
            if isinstance(values,list):
                values={str(i+1).zfill(2):v for i,v in enumerate(values)}
            folder=a.out/field
            folder.mkdir(exist_ok=True)
            index={}
            for label,value in values.items():
                dst=folder/(label.replace('/','_')+'.json')
                archive.save(dst,value)
                index[label]=dict(member=dst.relative_to(a.out).as_posix(),bytes=dst.stat().st_size,
                                  sha256=hashlib.sha256(dst.read_bytes()).hexdigest())
            result[field]=index
        result['native_M13']=dict(member='actual_30_K81_M13_native_frame.json',
            sha256=hashlib.sha256((a.out/'actual_30_K81_M13_native_frame.json').read_bytes()).hexdigest(),
            complete=result['native_M13']['complete'])
    archive.save(a.out/'actual_30_K81_M13_fold_and_measured_source_progress.json',result)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=signed.read_registered([a.registration,a.sha256])
    archive.original(Path(retained.__file__),p['retained_fold_reader'])
    run(a,p)


if __name__=='__main__':
    main()
