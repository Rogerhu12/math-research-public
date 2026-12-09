"""Record the original local pivots and propose physical nodal observations on two material segments."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from material_terminal_matched_segment import run as segment
from r623_ordered_turn_material_reactions import only, original_inputs
from r633_higher_material_shift import LocalBody, SCALE, SIGNATURE, packet
from r633_two_face_material_gap import SHIFT, face_name

CASES={9:(1677,1717),16:(2790,2834)}
COUNTS='11a619f716ffe1785a3e021da56482b1b4dfcfbf28583d9d3b9200cc2680ec0e'
TRACE='7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'
N=355

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):
            h.update(b)
    return h.hexdigest()

class LocalRecord:
    def __init__(self,out):
        self.out=out
        self.elements=[]
        self.joins=[]

    def element(self,i,state,charges):
        p=self.out/f'element-{i}.npz'
        np.savez_compressed(p,high=state[0],low=state[1],charges=charges)
        self.elements.append([i,p.name,digest(p)])

    def interface(self,l,m,r,left,right,negative,cert):
        # This is the doubled-word center of the same 355 dimensional pivot
        # for which the original dyadic routine just certified the inertia.
        # Retain a numerical center. The original directed counter is separate.
        lo=left[0][N:2*N,N:2*N];ll=left[1][N:2*N,N:2*N]
        ro=right[0][:N,:N];rl=right[1][:N,:N]
        center=(lo.astype(np.longdouble)+ro.astype(np.longdouble)+ll.astype(np.longdouble)+rl.astype(np.longdouble))
        p=self.out/f'interface-{m}.npz'
        np.savez_compressed(p,center=np.asarray(center,dtype=np.float64))
        self.joins.append([int(l),int(m),int(r),int(negative),float(cert),p.name,digest(p)])

def prior(root,l,r,side):
    p=only(root,'signed-material-segment-counts.json')
    if digest(p)!=COUNTS:raise ValueError('different confirmed local counts')
    record=json.loads(p.read_text())
    rows=[q for q in record['rows'] if q[:2]==[l,r]]
    if len(rows)!=1 or rows[0][2]-rows[0][3]!=1:raise ValueError('not one of the two changed segments')
    return rows[0][2 if side<0 else 3]

def produce(root,index,side,out):
    l,r=CASES[index];label=face_name(side)
    count=prior(root,l,r,side)
    a,b,nodes,body,unused=packet(only(root,'material-q-riesz-%02d.npz'%index),index)
    if not a<=l<r<=b:raise ValueError('wrong physical packet')
    out.mkdir(parents=True,exist_ok=True)
    np.save(out/'nodes.npy',nodes[l-a:r-a+1],allow_pickle=False)
    src=SimpleNamespace(body=LocalBody(a,body),cols=2,scale=SCALE,sha=SIGNATURE)
    opts=SimpleNamespace(**original_inputs(root,side),first=l,end=r,which=side,scale=6,
        slices=5,source_arrays=None,source_hashes=[],source_scale=SCALE,out=out/'whole.npz')
    rec=LocalRecord(out)
    segment(opts,source=src,directed_material_shift=SHIFT,observer=rec)
    if [v[0] for v in rec.elements]!=list(range(l,r)) or sorted(v[1] for v in rec.joins)!=list(range(l+1,r)):
        raise ValueError('incomplete local graph')
    if sum(x[3] for x in rec.joins)!=count:raise ValueError('local inertia differs from the signed receipt')
    if side<0:
        p=root/'trace'/'values.npy'
        if digest(p)!=TRACE:raise ValueError('different two original physical tests')
        q=np.take(np.load(p,mmap_mode='r',allow_pickle=False)[l:r+1], [1,3], axis=2)
        if q.shape!=(r-l+1,N,2):raise ValueError('wrong meridian trace ordering')
        np.save(out/'q-traces.npy',q,allow_pickle=False)
    m=dict(side=side,first=l,end=r,packet=index,count=count,shift=SHIFT.hex(),sourceHashes=SIGNATURE,
           whole=digest(opts.out),nodes=digest(out/'nodes.npy'),elements=rec.elements,joins=rec.joins)
    p=out/f'{label}-{l}-{r}.json'
    p.write_text(json.dumps(m,sort_keys=True,separators=(',',':'))+'\n')
    print('ORDERED_LOCAL_PIVOTS',label,l,r,count,digest(p),flush=True)

def split_directions(root,index,out):
    l,r=CASES[index];source=[];faces=[]
    for side in (-1,1):
        p=only(root,f'{face_name(side)}-{l}-{r}.json')
        m=json.loads(p.read_text());source.append([side,digest(p)])
        if [m['first'],m['end'],m['side'],m['shift'],m['sourceHashes']]!=[l,r,side,SHIFT.hex(),SIGNATURE]:
            raise ValueError('foreign local pivot')
        faces.append((p.parent,m,{a[1]:a for a in m['joins']}))
    south,low,lm=faces[0];north,up,um=faces[1]
    if low['nodes']!=up['nodes'] or low['nodes']!=digest(south/'nodes.npy') or digest(north/'nodes.npy')!=up['nodes']:
        raise ValueError('different physical nodes')
    nodes=np.load(south/'nodes.npy');trace=np.load(south/'q-traces.npy')
    mass=np.full(N,.5);mass[0]=1
    k=np.sqrt(1+(3*np.arange(N))**2)
    found=[];changes=[];arr={}
    for m in sorted(lm):
        x,y=lm[m],um[m]
        if x[:3]!=y[:3]:raise ValueError('different binary interfaces')
        dn=x[3]-y[3]
        if not dn:continue
        changes.append([*x[:3],x[3],y[3]])
        vneg=[];centers=[]
        a,z=x[0],x[2];tau=nodes[m-l]
        scale=np.sqrt(mass*k*(1/np.tanh(k*(tau-nodes[a-l]))+1/np.tanh(k*(nodes[z-l]-tau))))
        for directory,entry in ((south,x),(north,y)):
            p=directory/entry[5]
            if digest(p)!=entry[6]:raise ValueError('wrong interface center')
            with np.load(p) as f:b=f['center']/scale[:,None]/scale[None,:]
            b=(b+b.T)/2;ev,vec=np.linalg.eigh(b);n=entry[3]
            vneg.append((vec[:,:n],vec[:,n:]))
            centers.append(b)
        im=0 if dn>0 else 1;basis=vneg[im][0]
        comp=vneg[1-im][0].T@basis
        _,_,vt=np.linalg.svd(comp,full_matrices=True)
        for i in range(abs(dn)):
            zz=basis@vt[-1-i]
            zz/=np.linalg.norm(zz)
            height=zz/scale;obs=zz*scale
            key=f'n{m}v{i}'
            arr[key+'Height']=height;arr[key+'TraceCovector']=obs
            vals=[float(zz@b@zz) for b in centers]
            pairs=obs@trace[m-l]
            dominant=np.argsort(-abs(zz))[:10]
            found.append(dict(key=key,node=m,tau=float(tau),indexDifference=dn,
                conditionalCenters=vals,qTraceCenter=pairs.tolist(),heightNormScale=float(np.linalg.norm(zz)),
                dominantNormalizedOrders=dominant.tolist(),shape='literal binary64 tuple acting on nodal cosines'))
    if sum(a[3]-a[4] for a in changes)!=low['count']-up['count']:raise ValueError('changed pivots not accounted for')
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/f'local-trace-proposals-{l}-{r}.npz',**arr)
    report=dict(segment=[l,r],counts=[low['count'],up['count']],changed=changes,proposals=found,
                sources=source,scope='local directed pivot counts and numerical material trial covectors')
    p=out/f'local-trace-proposals-{l}-{r}.json'
    p.write_text(json.dumps(report,allow_nan=False,sort_keys=True)+'\n')
    print('LOCAL_TRACE_PROPOSALS',json.dumps(report,separators=(',',':')),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['produce','pair']);p.add_argument('root',type=Path)
    p.add_argument('packet',type=int);p.add_argument('output',type=Path);p.add_argument('--side',type=int,choices=(-1,1))
    a=p.parse_args()
    if a.command=='produce':produce(a.root,a.packet,a.side,a.output)
    else:split_directions(a.root,a.packet,a.output)
