"""Price physical Green columns in the subspace with unchanged initial position."""
import argparse
import importlib
import json
from pathlib import Path
import shutil

import numpy as np
from scipy.sparse import csr_matrix


class ZeroInitial:
    def __init__(self, shape):
        self.shape = tuple(shape)
        n = shape[0]
        self.signs = (-1.)**np.arange(n)
        self.weights = self.signs*(2*np.arange(n)+1)/n**2

    def apply(self, x, transpose=False):
        data=np.asarray(x)
        flat=data.reshape(self.shape[0],-1)
        w,s=(self.signs,self.weights) if transpose else (self.weights,self.signs)
        return (flat-w[:,None]*np.sum(s[:,None]*flat,axis=0)).reshape(data.shape)


def run(packet, out, radius):
    stage=importlib.import_module('3f95_r262_near_physical_stage')
    g=importlib.import_module('3f95_r262_green_column_generation')
    exchange=importlib.import_module('3f95_r262_full_green_row_exchange')
    compact=importlib.import_module('3f95_r262_corotating_compact_edge').base(object,None)
    m=stage.header(packet)
    get=lambda key:stage.array(packet,m,key)
    ident=stage.digest(packet/'manifest.json')
    meta=json.loads((packet/'column-norms.json').read_text())
    lengths=packet/'column-norms.npy'
    if meta['packet']!=ident or stage.digest(lengths)!=meta['sha256']:
        raise ValueError('the original column scaling and physical packet differ')
    c=get('c')
    if stage.sha(c)!=m['field']: raise ValueError('changed native field')
    j=csr_matrix(tuple(get(k) for k in ('data','indices','indptr')),shape=m['matrix'],copy=False)
    factor=compact.__new__(compact)
    for key in ('order','cross','edge_rows','factor_i'):
        setattr(factor,key,get(key))
    factor.nb=m['nb']
    factor.factor_b=get('factor_b'),m['lower']
    scale=np.broadcast_to(get('scale')[...,None],c.shape).ravel()
    projection=ZeroInitial(c.shape)
    def kernel(x):
        d=scale if x.ndim==1 else scale[:,None]
        return projection.apply(d*factor(d*projection.apply(x,True)))
    # Use every original finite positive column multiplier. This defines
    # J P D H^-1 D P^T J^T diag(multiplier), including initial-only zero columns.
    bank=g.BANK.ImplicitGreen.__new__(g.BANK.ImplicitGreen)
    bank.white=j
    bank.inverse=kernel
    bank.shape=(j.shape[0],)*2
    bank.unit=1.
    bank.normalizer=np.load(lengths,allow_pickle=False)
    bank.cached={}
    bank.batch=6
    newton=projection.apply(get('newton').ravel())
    lp=g.GreenLP(bank,j@newton,get('epigraph'),get('rhs'))
    lp.full_row_fallback=lp.solve
    # Off-diagonal real material sites, the whole mean, and the final physical wall.
    soft_ids=np.flatnonzero(lp.epigraph)
    if soft_ids.size>17:
        soft_ids=soft_ids[np.linspace(0,soft_ids.size-1,17,dtype=int)]
    ids=np.unique(np.r_[np.linspace(0,j.shape[0]-1,13,dtype=int),soft_ids])
    dense_source=j[ids].T.toarray()
    scale_columns=scale[:,None]*projection.apply(dense_source,True)
    expected=scale_columns.T@factor(scale_columns)
    restricted=bank.columns(ids)[ids]
    error=float(np.max(abs(restricted-expected*bank.normalizer[ids]))/
                max(1.,np.max(abs(restricted))))
    left=np.zeros(j.shape[0]);left[ids]=np.sin(np.arange(len(ids))+.3)
    right=np.zeros(j.shape[0]);right[ids]=np.cos(np.arange(len(ids))+.7)
    bilinear=float(left@bank.multiply(right))
    trans=float(bank.transpose_multiply(left)@right)
    if error>5e-9 or abs(bilinear-trans)>5e-9*max(1.,abs(bilinear),abs(trans)):
        raise ArithmeticError(('nonzero projected physical matrix mismatch',error,bilinear,trans))
    print(json.dumps(dict(stage='physical-fixed-initial-projected-Green-fixture',
           field=m['field'],packet=ident,rows=j.shape[0],full_variables=c.size,
           fixed_initial_subspace_dimension=c.size-c[0].size,sampled_rows=len(ids),
           original_metric_column_scales=meta['sha256'],column_error=error,
           transpose_error=abs(bilinear-trans))),flush=True)
    item,report=exchange.solve(lp,radius,seconds=70.,rounds=60)
    print(json.dumps(dict(stage='fixed-initial-physical-pricing',field=m['field'],report=report)),flush=True)
    if item is None or not (np.any(item['weights']) or item['theta']):return
    z=item['weights']
    physical=kernel(j.T@(bank.normalizer*z))+item['theta']*newton
    v=j@physical
    predicted=bank.multiply(z)+item['theta']*lp.newton
    relative=float(np.max(abs(v-predicted))/max(1.,np.max(abs(v))))
    hard=float(np.max((v-lp.rhs)[lp.epigraph==0],initial=0.))
    if relative>3e-8 or hard>5e-8:raise ArithmeticError((relative,hard))
    d=physical.reshape(c.shape)
    out.mkdir(parents=True,exist_ok=True)
    for name in ('manifest.json','retained.npy'):
        shutil.copyfile(packet/name,out/name)
    path=out/f'priced-{radius:g}.npz'
    np.savez(path,direction=d,base=m['field'],direction_sha=stage.sha(d),packet=ident,
             algorithm='projected physical Green using both P and its transpose',
             radius=radius,retained=get('retained'),grid_sha=m['grid'],relative=relative,hard_violation=hard)
    print(json.dumps(dict(stage='full-fixed-initial-projected-direction',direction=stage.sha(d),
           archive=stage.digest(path),full_hard_violation=hard,full_jacobian_error=relative)),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('packet',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--radius',type=float,default=2.)
    opt=parser.parse_args()
    if opt.output.resolve()==opt.packet.resolve() or not np.isfinite(opt.radius) or opt.radius<=0:
        parser.error('a separate output and positive finite radius are required')
    run(opt.packet,opt.output,opt.radius)
