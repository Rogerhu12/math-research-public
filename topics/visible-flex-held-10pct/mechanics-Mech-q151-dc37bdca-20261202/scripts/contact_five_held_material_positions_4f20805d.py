"""Reconstruct five archived held shell position fields on their material nodes."""
import hashlib
import io
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import q151_ritz


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with open(path,'rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def raw(array):
    return sha(np.ascontiguousarray(array).tobytes())


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def geometry_inputs(z, record):
    origin = json.loads(z.read('captured_native/capture.json'))
    require(sha(z.read('captured_native/capture.json'))==record['geometry_capture_sha256'] and
            origin['owner']['source_geometry']==record['canonical_geometry'],'Different native geometry capture')
    def array(key):
        r=origin['arrays'][key]
        data=z.read(r['path'])
        require(sha(data)==r['npz_sha256'],'Different observation '+key)
        with np.load(io.BytesIO(data),allow_pickle=False) as a:
            v=a['values'].copy()
        require(list(v.shape)==r['shape'] and raw(v)==r['raw_sha256'],'Different native array '+key)
        return v
    keys=('u','q','dq','side','polar','polq','polqq')
    grid=SimpleNamespace(**{k:array('grid_'+k) for k in keys})
    grid.y0=array('grid_y0')[0].copy()
    grid.samples=array('grid_samples')[0].copy()
    grid.weight=array('weights')
    grid.weight/=grid.weight.sum()
    grid.B=array('basis_B_0')
    grid.H=array('basis_H_0')
    grid.extra=[array('extra_'+str(i))[0].copy() for i in range(27)]
    return grid,origin


def endpoint(row,root,z,original):
    manifest_path=root/row['manifest']
    require(file_sha(manifest_path)==row['manifest_sha256'],'Different producer manifest')
    archive=json.loads(manifest_path.read_bytes())
    label=row['terminal_member']
    endpoint=row['endpoint_member']
    data=z.read(label)
    require(archive['outputs'][label]['sha256']==sha(data)==row['sha256'] and
            archive['case']==row['case'] and int(archive['run_id'])==int(row['run']),
            'Different physical terminal')
    t=json.loads(data)
    d=z.read(endpoint)
    require(t['stage']=='complete' and t['final']['projected_inf']<=2e-5 and
            str(Path(label).parent/t['endpoint'])==endpoint and
            archive['outputs'][endpoint]['sha256']==sha(d)==t['endpoint_sha256']==row['endpoint_sha256'],
            'Different actual state at registered phase')
    with np.load(io.BytesIO(d),allow_pickle=False) as a:
        x,travel=a['x'].copy(),a['d'].copy()
    require(raw(x)==row['x_sha256']==t['final']['x_sha256'] and
            raw(travel)==row['d_sha256']==t['final']['d_sha256'], 'Different coefficients or pad travel')
    if 'phase_frame.json' in z.namelist():
        owner=json.loads(z.read('phase_frame.json'))['owner']
        require(owner['grid']==original['owner']['coordinates'] and
                owner['coefficients']==original['owner']['phase']['native_coefficients'],
                'Different high-order field coordinates')
    if row['run']=='47387579401':
        own=json.loads(z.read('frame.json'))['owner']
        require(own['new_triangles']==original['owner']['phase']['native_coefficients'],
                'Different 0.4 mm enriched material field coordinates')
    return t,x


def actual_positions(grid,x):
    if len(x)==639:
        B,H=grid.B,grid.H
    else:
        require(len(x)==4131,'Unknown measured field layout')
        one=np.ones_like(grid.q);zero=np.zeros_like(one)
        basis=q151_ritz.Basis(grid,(one,zero,zero),24,28)
        B,H=basis.B[0],basis.H[0]
    m,k=B.shape[1:]
    bulk=3*m*k
    require(len(x)==bulk+len(grid.extra),'Wrong material column count')
    mer=np.einsum('rmk,mkc->rmc',B,x[:bulk].reshape(m,k,3))
    displacements=np.einsum('rmc,um->ruc',mer,H,optimize=True)
    for c,v in zip(x[bulk:],grid.extra,strict=True):
        displacements+=c*v
    return grid.y0+displacements


def archive_path(row,folder):
    p=folder/(str(row['id'])+'.zip')
    require(p.stat().st_size==row['zip_bytes'] and file_sha(p)==row['sha'],'Different Actions ZIP')
    return p
