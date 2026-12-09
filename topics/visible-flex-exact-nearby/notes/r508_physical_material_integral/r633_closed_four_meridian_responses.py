"""Condense the four new closed-direction loads on the previously factored physical meridian."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

import material_terminal_bk_physical_responses as solver
from r623_two_material_responses import MESH_SHA,VOLUME,checked
from r623_native_reference_material_defects import only
from r633_closed_trial_meridian_changes import FLAT,NEG,POS,CORE,KBRIDGE
from r633_turn_collar_negative_forms import LABEL

N=355
NAMES=['normal closed forward','normal closed reverse','transpose closed forward','transpose closed reverse']
KIND=['normal','normal','transpose','transpose']


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def assemble(base,out):
    out.mkdir(parents=True,exist_ok=True)
    rec=json.loads(only(base/'joined','four-true-turn-collars.json',KBRIDGE).read_text())
    bad='coefficient and full zero-node errors are recorded separately; the signed interior coalescence is not set to zero'
    with np.load(only(base/'volume','two-negative-material-loads.npz',VOLUME)) as f:
        nodes=f['nodes'];vol=f['negativeResidual'];ports=f['innerPressures']
        if vol.shape!=(4119,7,N,2) or ports.shape!=vol.shape:raise ValueError('incomplete negative material source')
        for j in (1216,3159):
            if not np.any(ports[j]):raise ValueError('missing physical endpoint pressure')
        if np.any(ports[:1216]) or np.any(ports[1217:3159]) or np.any(ports[3160:]):
            raise ValueError('an inner pressure was applied at another element')
        body=np.asarray(vol+ports,dtype='<f8');rounds=np.max(abs(vol)+abs(ports),axis=2)
    proofs={}
    for i,side in enumerate(('south','north')):
        names=[('flat',side+'-closed-positive-seven-and-forms.npz',FLAT[i],'body','momentRadius'),
               ('pos',side+'-joined-positive-change.npz',POS[i],'body','arithmetic'),
               ('neg',side+'-cross-group-endpoint-forms.npz',NEG[i],'body'+LABEL,'radius'+LABEL)]
        for k,nm,sha,slot,err in names:
            with np.load(only(base/k,nm,sha)) as f:
                ids=f['cells'];a=f[slot]
                if (np.any(np.diff(ids)<=0) or ids.min()<0 or ids.max()>=4119 or
                        not np.array_equal(nodes,f['nodes']) or a.shape!=(len(ids),7,N,2)):
                    raise ValueError('changed original ordered seven weak moments')
                body[ids]+=a
                rounds[ids]+=np.max(abs(a),axis=2)
                proofs[side+'_'+k]=dict(file=sha,cells=len(ids),first=int(ids.min()),last=int(ids.max()),
                                       momentArithmeticMax=float(np.max(f[err])))
        if side+'-cross-group-endpoint-forms' not in rec['regions']:
            raise ValueError('unattested turning region')
    if not np.isfinite(body).all():raise ArithmeticError('nonfinite material moments')
    np.save(out/'nodes.npy',nodes,allow_pickle=False)
    np.save(out/'body.npy',body,allow_pickle=False)
    np.save(out/'assembly-radius.npy',np.nextafter(1e-13*rounds+1e-100,np.inf))
    if digest(out/'nodes.npy')!=MESH_SHA:raise ValueError('changed material mesh')
    a=dict(names=NAMES,orientation=KIND,files={k:digest(out/k) for k in ('nodes.npy','body.npy','assembly-radius.npy')},
           inputs=proofs,negativeSource=VOLUME,negativeRootPressure='south minus and north plus in physical time',
           internalDifferenceH1Slots=CORE.astype(float).tolist(),scope=bad,
           material='two entire normal and two transposed scalar field loads; four previous unit border responses stay independent')
    (out/'manifest.json').write_text(json.dumps(a,sort_keys=True)+'\n')
    print('CLOSED_SIGNED_BK_SOURCES',json.dumps(a,sort_keys=True),flush=True)


class Closed:
    def __init__(self,root,nodes):
        meta=json.loads((root/'manifest.json').read_text());self.names=NAMES;self.kind=KIND
        for f,h in meta['files'].items():
            if digest(root/f)!=h:raise ValueError('different input to the physical responses')
        if meta['orientation']!=KIND or meta['names']!=NAMES or not np.array_equal(nodes,np.load(root/'nodes.npy')):
            raise ValueError('different source basis')
        self.data=np.load(root/'body.npy',mmap_mode='r')
        if self.data.shape!=(4119,7,N,2):raise ValueError('different number of material equations')
        self.k=self.cols=4;self.scale=np.ones(4);self.normal=np.array(KIND)=='normal'
        self.cut=np.zeros((2,N,4));self.ports=np.zeros((2,4))
    def __getitem__(self,key):
        i,j=key if isinstance(key,tuple) else (key,slice(None))
        return np.concatenate((self.data[i],self.data[i]),axis=2)[j]


def measure(out,loads):
    row=json.loads((out/'part.json').read_text());first,end=row['first'],row['end']
    for f in ('values.npy','interiors.npy','parameters.npy'):
        if digest(out/f)!=row['files'][f]:raise ValueError('different recovered physical field')
    values=np.load(out/'values.npy',mmap_mode='r');bub=np.load(out/'interiors.npy',mmap_mode='r')
    meta=json.loads((loads/'manifest.json').read_text())
    body=np.load(checked(loads,'body.npy',meta['files']['body.npy']),mmap_mode='r')
    c=np.zeros((2,4),dtype=np.longdouble);total=np.zeros_like(c)
    for lo in range(0,end-first,16):
        hi=min(lo+16,end-first)
        X=np.concatenate((values[lo:hi,None],values[lo+1:hi+1,None],bub[lo:hi]),axis=1)
        f=body[first+lo:first+hi]
        c+=np.einsum('ejna,ejnb->ab',f,X,optimize=True)
        total+=np.einsum('ejna,ejnb->ab',abs(f),abs(X),optimize=True)
    out.joinpath('signed-native-reactions.json').write_text(json.dumps(dict(first=first,end=end,
           center=np.asarray(c,dtype=float).tolist(),radius=np.asarray(3e-9*total+1e-100,dtype=float).tolist(),
           source=meta['files']['body.npy'],names=NAMES))+'\n')


def combine(args):
    solver.merge(args)
    meta=json.loads((args.out/'summary.json').read_text())
    r=[json.loads((d/'signed-native-reactions.json').read_text()) for d in (args.south,args.north)]
    if r[0]['first']!=0 or r[0]['end']!=r[1]['first'] or r[1]['end']!=4119 or r[0]['source']!=r[1]['source']:
        raise ValueError('inconsistent full material pair')
    M=sum(np.array(z['center']) for z in r);E=sum(np.array(z['radius']) for z in r)+1e-14*abs(M)+1e-100
    result=dict(center=M.tolist(),arithmetic=E.tolist(),borderResidual=meta['borderResidual'],
                fieldH1Squared=meta['fieldH1SquaredUpper'],parameters=meta['parameters'],source=r[0]['source'],
                scope='four physical reference responses with zero explicit active RHS; combine earlier four exact unit-border trials, physical coefficient and radial errors and the genuine fifth-phase elimination separately')
    p=args.out/'closed-material-reference-reactions.json'
    p.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('FOUR_CLOSED_REFERENCE_RESPONSES',p.read_text(),digest(p),flush=True)


if __name__=='__main__':
    solver.Loads=Closed
    ap=argparse.ArgumentParser(description=__doc__);subs=ap.add_subparsers(dest='action',required=True)
    p=subs.add_parser('assemble');p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    for mode in ('forward','backward','merge','join'):
        p=subs.add_parser(mode)
        if mode in ('forward','backward'):
            p.add_argument('--side',choices=('north','south'),required=True)
            names=('input','bk','loads','out')+(('solution','forward') if mode=='backward' else ())
        else:names=('south','north','out')+(('meeting',) if mode=='join' else ())
        for v in names:p.add_argument('--'+v,type=Path,required=True)
    a=ap.parse_args()
    if a.action=='assemble':assemble(a.base,a.out)
    elif a.action=='forward':solver.forward(a)
    elif a.action=='backward':
        solver.backward(a);measure(a.out,a.loads)
    elif a.action=='merge':combine(a)
    else:solver.join(a)
