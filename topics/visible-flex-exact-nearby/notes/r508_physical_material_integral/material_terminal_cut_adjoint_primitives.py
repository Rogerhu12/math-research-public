"""Full continuous test defect of a physical positive-collar transpose trial."""
import argparse
import json
import numpy as np
from pathlib import Path
from material_terminal_physical_cut_adjoints import N,FIRST,M,NTHETA,EXP,UP,digest,observations
from material_two_turn_meridian_center import inputs
from r508_material_scalar import Ball, ballstack
from r596_selected_meridian_adjoint import dot,gauss10
from r596_full_wave_low_adjoints import legendre_transform
from r596_p6_low_adjoint_primitives import connection,response


def transform(t,v):
    a=v.c.shape
    tr=dot(t,Ball(v.c.reshape(a[0],-1),np.broadcast_to(v.r,a).reshape(a[0],-1)))
    sh=(tr.c.shape[0],*a[1:])
    return Ball(tr.c.reshape(sh),tr.r.reshape(sh))


def primitive(p,v,ds,base):
    first=v.at(0)*ds/2
    slots=[base+first,first]+[Ball(np.zeros_like(first.c)) for _ in range(9)]
    for k in range(1,10):
        x=v.at(k)*ds/(2*(2*k+1))
        slots[k+1]+=x
        slots[k-1]-=x
    f=ballstack([(p.at(k) if k<10 else Ball(0.))-t for k,t in enumerate(slots)])
    return f,base+2*first


def piece(bank,idx,coef,l,r,sa,sb,left,right,parent,rule,q,at):
    h=Ball(r)-l
    ds=Ball(right)-left
    def local(a,b):
        return ((Ball(left)-a)+(Ball(right)-b)+ds*q)/(Ball(b)-a)
    p,v=response(bank,idx,coef,local,q,at,at,
                 at[:,None]+at,abs(at[None,:]-at[:,None]),
                 np.sign(at[None,:]-at[:,None]),sa,sb)
    f,term=primitive(transform(rule,p),transform(rule,v),ds,parent)
    link=connection(rule,local(l,r))
    moment=transform(Ball(link.c.T,link.r.T),f.at(slice(0,6))/(2*np.arange(6)[:,None,None]+1))
    return f,term,link,moment*(ds/h),ds


def process(root,data,group,groups,out,fine=None,oldz=None):
    nodes,bank=inputs(root)
    summary=json.loads((data/'summary.json').read_text())
    refined=json.loads((fine/'refined.json').read_text()) if fine is not None else None
    if refined and digest(data/'summary.json')!=refined['baseSummarySha']:
        raise ValueError('different original adjoint')
    cells=list(map(int,summary['cells']))
    south=summary['side']=='south'
    orders=np.array_split(np.arange(FIRST,N),groups)[group]
    q,w=gauss10()
    rule=legendre_transform(q,w)
    at=np.arange(N)
    sz=(N,len(orders))
    force=observations()[:,orders-FIRST]
    trace=np.zeros((len(cells)+1,N))
    bubbles=np.zeros((len(cells),5,N))
    comple=np.zeros((len(cells),N))
    old=np.load(oldz,allow_pickle=False) if oldz is not None else None
    if refined and (old is None or str(old['trialSummarySha'])!=digest(data/'summary.json') or
                    not np.array_equal(old['order'],orders)):
        raise ValueError('different frozen complementary action')
    first=min(cells);active=set(cells[:len(refined['counts'])] if refined else cells)
    changed_nodes={i+side for i in active for side in (0,1)}
    addnode=[Ball(np.zeros(sz)) for _ in range(len(cells)+1)]
    for i in sorted(cells):
        if i not in changed_nodes and i+1 not in changed_nodes:
            continue
        l,r=map(float,nodes[i:i+2]);left=l
        idx=np.searchsorted(bank.starts,l,side='right')-1
        parent=Ball(np.zeros(sz));mm=Ball(np.zeros((6,*sz)));pieces=[]
        segments=refined['segments'][str(i)] if refined else [(l,r,f'physical-collar-{i}.npy')]
        for sa,sb,name in segments:
            changed=refined and name in refined['fieldSha']
            path=(fine if changed else data)/name
            expected=(refined if changed else summary)['fieldSha'][name]
            if digest(path)!=expected or sa!=left:raise ValueError('different physical subcell')
            x=np.ascontiguousarray(np.load(path,mmap_mode='r')[:,:,orders-FIRST])
            while left<sb:
                a,b=bank.rows[idx][0][:2]
                right=min(sb,b)
                if not a<=left<right<=b:raise ArithmeticError('invalid physical clock')
                f,parent,t,change,ds=piece(bank,idx,x,l,r,sa,sb,left,right,parent,rule,q,at)
                mm+=change;pieces.append((f,t,ds));left=right
                if right==b:idx+=1
        if left!=r:raise ArithmeticError('uncovered original cell')
        d=i-first
        addnode[d]-=mm.at(0)
        addnode[d+1]+=mm.at(0)+parent
        if i not in active:
            continue
        selected=Ball(mm.c*(2*np.arange(6)[:,None,None]+1))
        for f,t,ds in pieces:
            trial=transform(t,selected)
            dif=np.concatenate(((f.at(slice(0,6))-trial).mag(),f.at(slice(6,None)).mag()),axis=0)
            env=np.sum(dif,axis=2)*(1+1e-12)
            comple[d]+=ds.mag()*np.sum(env**2/(2*np.arange(11)[:,None]+1),axis=0)/M
        for k in range(2,7):
            bubbles[d,k-2]=2*np.sum(mm.at(k-1).mag(),axis=1)*(1+1e-12)
        print('DIRECTED_CONTINUOUS_CUT_ADJOINT',summary['side'],group,i,len(pieces),flush=True)
    # Directional test loads are the dyadic target itself, also on the outermost cut.
    k=0 if south else len(cells)
    endpoint=cells[0]
    ix=0 if south else -1
    cutpath=(fine/refined['segments'][str(endpoint)][ix][2] if refined else
             data/f'physical-collar-{endpoint}.npy')
    x=np.asarray(np.load(cutpath,mmap_mode='r')[0 if south else 1,:,orders-FIRST]).T
    # np advanced indexing moves the observation axis forward at this indexing site.
    if x.shape!=sz:raise ValueError(('trace coordinates',x.shape,sz))
    a=.225620999 if south else .143429934
    addnode[k]+=(Ball(a)*NTHETA*M).at((slice(None),None))*x-force
    for k,row in enumerate(addnode):
        trace[k]=np.sum(row.mag(),axis=1)*(1+1e-12)
    scale=lambda v:np.ldexp(np.asarray(v)*UP,EXP)
    newtrace=scale(trace);newbubble=scale(bubbles);newzero=np.ldexp(comple*UP,2*EXP)
    for i in sorted(cells):
        if i not in active:
            newbubble[i-first]=old['bubbles'][i-first];newzero[i-first]=old['complementMass2'][i-first]
    for k in range(len(newtrace)):
        if first+k not in changed_nodes:newtrace[k]=old['trace'][k]
    np.savez_compressed(out,side=summary['side'],cells=np.sort(cells),order=orders,
                        trace=newtrace,bubbles=newbubble,complementMass2=newzero,
                        trialSummarySha=digest(fine/'refined.json' if refined else data/'summary.json'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('trial',type=Path)
    p.add_argument('--fine',type=Path);p.add_argument('--oldz',type=Path)
    p.add_argument('group',type=int)
    p.add_argument('groups',type=int)
    p.add_argument('output',type=Path)
    o=p.parse_args();process(o.root,o.trial,o.group,o.groups,o.output,o.fine,o.oldz)
