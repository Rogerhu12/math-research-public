"""Measure the retained assembled residual after the same two incident loads cancel."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

MESH = '83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
WEIGHT = '3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'
EXTRA = '1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3'
RHO = (4.79154174e-10,2.43e-10)
RAYS = ((1.,0.),(0.,1.),(33/64,1.),(1.,-5/8))
TINY = 1.e-100
UP = 1.00000002
DOWN = .99999998

def digest(path):
    return hashlib.file_digest(path.open('rb'),'sha256').hexdigest()

def only(folder,filename):
    q=list(folder.rglob(filename))
    if len(q)!=1:
        raise ValueError(('missing or duplicate original member',filename))
    return q[0]

def read_side(folder):
    meta=json.loads(only(folder,'part.json').read_text())
    paths={name:only(folder,name) for name in ('nodes.npy','weak-actions.npz','parameters.npy','values.npy')}
    for name,path in paths.items():
        if digest(path)!=meta['files'][name]:
            raise ValueError(('different weak action',name))
    with np.load(paths['weak-actions.npz'],allow_pickle=False) as data:
        values={k:data[k] for k in ('endpoints','endpointSum','bubble','energy','physicalBorder','ports')}
    # Uploads contain the compact uncondensed actions saved prior to meet merging.
    values['nodes']=np.load(paths['nodes.npy'],allow_pickle=False)
    values['parameter']=np.load(paths['parameters.npy'],allow_pickle=False)
    traces=np.load(paths['values.npy'],mmap_mode='r',allow_pickle=False)
    values['firstTrace']=traces[0].copy();values['lastTrace']=traces[-1].copy()
    values['meta']=meta
    return values

def cost(nodes,weights,er,absolute,bubble,ray,cols):
    h=np.diff(nodes)
    m=np.r_[1.,np.full(354,.5)]
    n=3*np.arange(355,dtype=float)
    each=h[:,None]*m[None,:]*(weights[:,2,None]+n**2*weights[:,1,None])/56
    tw=np.zeros((len(nodes),355));tw[:-1]+=each;tw[1:]+=each
    w=np.array(ray)
    e=np.einsum('ejk,k->ej',er[:,:,cols],w,optimize=False)
    ae=np.einsum('ejk,k->ej',absolute[:,:,cols],abs(w),optimize=False)
    # The old reader adds two spatial endpoints, up to two physical borders
    # and the independent ring value at the meet. Bound just these stored
    # operations and the new two-column contraction.
    point=np.sum((abs(e)+2.e-14*ae+TINY)**2/(tw*DOWN))*UP+TINY
    z=np.sqrt(np.maximum(bubble[:,cols],0.))@abs(w)
    inside=np.sum(z*z/(weights[:,0]*DOWN))*UP+TINY
    norm2=float(w@w)
    return dict(ray=list(ray),endpointSquared=point,bubbleSquared=inside,
                normalizedSquared=UP*(point+inside)/norm2+TINY,
                maximumSharedEndpoint=float(np.max(abs(e))))

def run(base,out):
    wp=only(base/'weights','installed-weights.npz')
    xp=only(base/'extra','extra-physical-principal-weights.npz')
    if digest(wp)!=WEIGHT or digest(xp)!=EXTRA:
        raise ValueError('different original physical reserve')
    with np.load(wp,allow_pickle=False) as z:
        nodes=z['nodes'];principal=z['principal']
    with np.load(xp,allow_pickle=False) as z:
        if not np.array_equal(nodes,z['nodes']):raise ValueError('different physical reserve mesh')
        names=z['key'].tolist();extra=z['extra']
    s=read_side(base/'south');n=read_side(base/'north')
    if (s['meta']['side']!='south' or n['meta']['side']!='north' or
        s['meta']['originalMesh']!=MESH or n['meta']['originalMesh']!=MESH or
        s['meta']['first']!=0 or s['meta']['end']!=n['meta']['first'] or n['meta']['end']!=4119 or
        s['nodes'][-1]!=n['nodes'][0] or
        not np.array_equal(np.r_[s['nodes'][:-1],n['nodes']],nodes) or
        s['meta']['names']!=n['meta']['names'] or s['meta']['kind'][:4]!=['normal','normal','transpose','transpose']):
        raise ValueError('mismatched true material halves')
    if not np.array_equal(s['parameter'],n['parameter']) or not np.array_equal(s['ports'],n['ports']):
        raise ValueError('differing fixed response parameter')
    er=np.concatenate((s['endpoints'][:-1],n['endpoints']))
    ab=np.concatenate((s['endpointSum'][:-1],n['endpointSum']))
    meet=s['meta']['end']
    er[meet]+=s['endpoints'][-1];ab[meet]+=s['endpointSum'][-1]
    bub=np.concatenate((s['bubble'],n['bubble']))
    if er.shape!=(4120,355,8) or bub.shape!=(4119,8) or not np.isfinite(er).all() or np.min(bub)<0:
        raise ValueError('malformed raw original field action')
    if not np.array_equal(s['lastTrace'],n['firstTrace']):
        raise ValueError('distinct meeting traces')
    normal=np.array(s['meta']['kind'])=='normal'
    border=-s['ports'].copy()
    border[0,normal]+=s['firstTrace'][0,normal]-n['lastTrace'][0,normal]
    mode=np.arange(355);amp=(1-.43**2)*mode*.43**np.maximum(0,mode-1)
    border[1,normal]+=amp@s['lastTrace'][:,normal]
    for h in (s,n):
        border+=h['physicalBorder'].sum(axis=0)
    results={}
    for rho in RHO:
        w=(principal/34+rho)*(1-2e-12)
        cases={}
        for name,ori in (('normal',[0,1]),('transpose',[2,3])):
            cases[name+'Base']=[cost(nodes,w,er,ab,bub,ray,ori) for ray in RAYS]
            cases[name+'Principal']=[]
            for ray,ix in zip(RAYS[2:],(4,9)):
                key='%g:%g:%d:%g:%g'%(rho,2.1e-6,ix,.90,.065)
                mu=(principal/(2*(1+1/.90))+rho)*(1-2e-12)
                mu[:,:2]+=.25*extra[names.index(key)]*.99999999
                cases[name+'Principal'].append(cost(nodes,mu,er,ab,bub,ray,ori))
        cases['fourUnitPortFields']=[cost(nodes,w,er,ab,bub,(1.,0.),[i,i]) for i in range(4,8)]
        results[str(rho)]=cases
    doc=dict(basis=s['meta']['names'],nodes=MESH,
             inputs={side:val['meta']['files'] for side,val in (('south',s),('north',n))},
             parameters=s['parameter'].tolist(),assembledBorderCenters=border.tolist(),bothPublicCaps=True,results=results,
             scope='Assembled uncondensed reference arithmetic on the retained material P6 rows after the two represented turning loads cancel. The true continuous cubic and their radial complement require separate rounding and projection.')
    out.mkdir(exist_ok=True,parents=True)
    target=out/'assembled-defects-of-the-two-material-trials.json'
    target.write_text(json.dumps(doc,sort_keys=True)+'\n')
    print('RETAINED_MATERIAL_REFERENCE_DEFECT',digest(target),json.dumps(results,sort_keys=True),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('base',type=Path);a.add_argument('out',type=Path);run(**vars(a.parse_args()))
