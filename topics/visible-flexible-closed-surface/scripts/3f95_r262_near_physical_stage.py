"""Split complete Green pricing from field evaluation at an authenticated disk boundary."""
import argparse
import gc
import mmap
import os
import hashlib
import importlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.sparse import csr_matrix


def release_mapped_inputs(grids):
    # The full Jacobian and inverse have already been built. The independent
    # nonlinear phase will reopen the physical fields in its own process.
    for grid in grids:
        for value in vars(grid).values():
            if isinstance(value,np.memmap) and hasattr(value._mmap,'madvise'):
                value._mmap.madvise(mmap.MADV_DONTNEED)
    gc.collect()


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def sha(x):
    return hashlib.sha256(np.asarray(x, dtype='<f8').tobytes()).hexdigest()


def write_json(path, value):
    temp = path.with_suffix('.partial')
    temp.write_text(json.dumps(value, sort_keys=True, allow_nan=False)+'\n')
    temp.replace(path)


def produce(folder, C, contacts, jac, newton, scale, inverse, bias, soft, nmetric,
            old, retained, signature, ceiling, exchange):
    folder.mkdir(parents=True, exist_ok=True)
    if (folder/'manifest.json').exists():
        raise ValueError('packet already exists')
    s = contacts.gs[0].s
    factor = inverse.inverse
    diagonal=np.broadcast_to(scale[...,None],contacts.c.shape).ravel()
    if (inverse.shape!=contacts.c.shape or inverse.field!=C.R.sha(contacts.c) or
            not np.array_equal(inverse.scale,diagonal)):
        raise ValueError('foreign factored normal or column scaling')
    arrays = dict(c=contacts.c, newton=newton, scale=scale, 
                  data=jac.data, indices=jac.indices, indptr=jac.indptr,
                  rhs=-np.asarray(bias), epigraph=np.asarray(soft),
                  order=factor.order, cross=factor.cross, edge_rows=factor.edge_rows,
                  factor_i=factor.factor_i, factor_b=factor.factor_b[0],
                  retained=np.array([[ig,*at,sign,*pq,floor] for ig,at,sign,pq,floor in retained.values()],dtype=float).reshape(-1,8))
    hashes = {}
    for key, array in arrays.items():
        path = folder / (key+'.npy')
        temp = path.with_suffix('.partial')
        with temp.open('wb') as f:
            np.save(f,array,allow_pickle=False)
            f.flush()
            os.fsync(f.fileno())
        temp.replace(path)
        hashes[key]=digest(path)
        if hasattr(os,'posix_fadvise'):
            with path.open('rb') as f:
                os.posix_fadvise(f.fileno(),0,0,os.POSIX_FADV_DONTNEED)
    manifest=dict(schema=1,hashes=hashes,identity=s.identity(),field=C.R.sha(contacts.c),
                  grid=signature,old=old,ceiling=ceiling,exchange=int(exchange),
                  shape=list(contacts.c.shape),matrix=list(jac.shape),nmetric=int(nmetric),
                  nb=int(factor.nb),lower=bool(factor.factor_b[1]),sources=sources())
    write_json(folder/'manifest.json', manifest)
    C.R.emit('complete-physical-Green-packet',manifest=digest(folder/'manifest.json'),
             field=manifest['field'],grid=signature,rows=jac.shape[0],unknowns=jac.shape[1],
             retained=len(retained),exchange=exchange)


def sources():
    names=('3f95_r262_near_physical_stage','3f95_r262_near_metric_discovery',
           '3f95_r262_bounded_contact_csr','3f95_r262_implicit_green',
           '3f95_r262_green_column_generation','3f95_r262_corotating_compact_edge',
           '3f95_r262_branch_mask_events','3f95_r262_positive_branch_mean')
    return {n:digest(Path(__file__).with_name(n+'.py')) for n in names}


def header(folder):
    m=json.loads((folder/'manifest.json').read_text())
    if m['schema']!=1 or m['sources']!=sources(): raise ValueError('packet source mismatch')
    return m


def array(folder,m,key):
    path=folder/(key+'.npy')
    if digest(path)!=m['hashes'][key]:raise ValueError('changed '+key)
    return np.load(path,mmap_mode='r',allow_pickle=False)


def price(folder,radius):
    m=header(folder);get=lambda key:array(folder,m,key)
    green=importlib.import_module('3f95_r262_green_column_generation')
    sparse=importlib.import_module('3f95_r262_bounded_contact_csr')
    edge=importlib.import_module('3f95_r262_corotating_compact_edge').base(object,None)
    factor=edge.__new__(edge)
    for name in ('order','cross','edge_rows','factor_i'):setattr(factor,name,get(name))
    factor.factor_b=(get('factor_b'),m['lower']);factor.nb=m['nb']
    c,scale=get('c'),get('scale')
    if sha(c)!=m['field'] or list(c.shape)!=m['shape']:raise ValueError('coefficient identity')
    diagonal=np.broadcast_to(scale[...,None],c.shape).ravel()
    ctx=SimpleNamespace(shape=c.shape,scale=diagonal,field=sha(c),inverse=factor)
    jac=csr_matrix((get('data'),get('indices'),get('indptr')),shape=m['matrix'],copy=False)
    # Every radius on this packet uses the same complete scaled Jacobian and
    # inverse. Reuse only the fully evaluated and hashed diagonal norms.
    identity=digest(folder/'manifest.json')
    record=folder/'column-norms.json'
    npy=folder/'column-norms.npy'
    cached=None
    if record.exists():
        meta=json.loads(record.read_bytes())
        if meta['packet']!=identity or meta['sha256']!=digest(npy):
            raise ValueError('changed column scales or physical packet')
        cached=np.load(npy,allow_pickle=False)
    bank=green.BANK.ImplicitGreen(SimpleNamespace(B=SimpleNamespace(sha=sha)),ctx,jac,c,
                                  scale,1.,m['nmetric'],batch=8,compact=sparse,saved_normalizer=cached)
    if cached is None:
        tmp=npy.with_suffix('.partial')
        with tmp.open('wb') as f:
            np.save(f,bank.normalizer,allow_pickle=False)
        tmp.replace(npy)
        write_json(record,dict(packet=identity,sha256=digest(npy)))
    print(json.dumps(dict(stage='authenticated-complete-column-scales',packet=identity,
                          reused=cached is not None,rows=jac.shape[0],sha256=digest(npy))),flush=True)
    newton=get('newton')
    lp=green.GreenLP(bank,jac@newton.ravel(),get('epigraph'),get('rhs'))
    proposal,report=lp.solve(radius)
    print(json.dumps(dict(stage='staged-complete-Green-pricing',field=sha(c),
                          radius=radius,report=report)),flush=True)
    if proposal is None or not (np.any(proposal['weights']) or proposal['theta']):
        return
    z=proposal['weights']
    d=(diagonal*factor(diagonal*(jac.T@(z*bank.normalizer)))).reshape(c.shape)+proposal['theta']*newton
    p=lp.green.multiply(z)+proposal['theta']*lp.newton
    q=jac@d.ravel()
    relative=float(np.max(abs(p-q))/max(1.,np.max(abs(q))))
    hard=float(np.max((q-lp.rhs)[lp.epigraph==0],initial=0.))
    if relative>3e-8 or hard>5e-8:raise ArithmeticError((relative,hard))
    path=folder/f'priced-{radius:g}.npz'
    temp=path.with_suffix('.partial')
    with temp.open('wb') as f:
        np.savez(f,direction=d,base=m['field'],direction_sha=sha(d),
                 packet=digest(folder/'manifest.json'),radius=radius,retained=get('retained'),
                 grid_sha=m['grid'],relative=relative,hard_violation=hard)
    temp.replace(path)
    print(json.dumps(dict(stage='staged-complete-physical-direction',field=sha(c),direction=sha(d),
                          byte_sha=digest(path),relative=relative,hard_violation=hard)),flush=True)


def physical_candidate(folder,C,gs,c,old,ceiling,signature,radius):
    m=header(folder)
    if (m['identity']!=gs[0].s.identity() or m['field']!=C.R.sha(c) or
            m['grid']!=signature or m['ceiling']!=ceiling or
            not np.allclose(m['old'],old,rtol=1e-13,atol=1e-15)):
        raise ValueError('foreign physical domain, budget, field, grids or objective')
    with np.load(folder/f'priced-{radius:g}.npz',allow_pickle=False) as z:
        d=z['direction']
        if (str(z['base'])!=m['field'] or str(z['grid_sha'])!=signature or
               str(z['packet'])!=digest(folder/'manifest.json') or
               str(z['direction_sha'])!=sha(d) or d.shape!=c.shape or float(z['radius'])!=radius or
               not np.array_equal(z['retained'],array(folder,m,'retained'))):
            raise ValueError('foreign priced physical direction')
        rays={}
        for ig,ih,ix,iu,sign,p,q,floor in z['retained']:
            key=(int(ig),int(ih),int(ix),int(iu),sign,p,q,floor)
            rays[key]=(key[0],key[1:4],sign,np.array((p,q)),floor)
    return d,rays


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('radius',type=float)
    a=p.parse_args()
    if a.radius<=0 or not np.isfinite(a.radius):raise ValueError('positive radius required')
    price(a.folder,a.radius)
