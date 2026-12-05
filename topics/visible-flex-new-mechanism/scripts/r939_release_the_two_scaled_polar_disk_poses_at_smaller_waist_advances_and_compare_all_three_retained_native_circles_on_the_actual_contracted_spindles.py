"""Use the contracted initial path tables, smaller true rim advances and independent poses of the two scaled disks."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

import r939_price_the_marked_paths_on_both_contracted_initial_spindles_at_the_first_waist_advance_which_pays_the_diameter as path
import r939_release_both_true_polar_cap_poses_independently_and_price_the_remaining_fractional_native_advances_on_the_certified_initial_body as old

v=old.v
I=old.I
SIG=old.SIG
op=old.first
SCALE=path.SCALE


def more_paths(L,H,marks,U,chains):
    half=len(L)//2
    maprows=np.r_[np.arange(144),marks[48:96],half+np.arange(144),marks[144:192]]
    oldrows={int(x):i for i,x in enumerate(marks)}
    g={}
    def install(a,b,c):
        if a!=b:
            key=tuple(sorted((int(a),int(b))));g[key]=min(g.get(key,2**52),int(c))
    for i,a in enumerate(marks):
        for j in range(i):
            install(a,marks[j],U[i,j])
    tails=set()
    for words in chains:
        for refl in (0,half):
            for sign in (-1,1):
                for rot in (0,24):
                    seq=[refl+48*(x//48)+(sign*(x%48)+rot)%48 for x in words]
                    for a,b in zip(seq,seq[1:]):
                        tails.add(tuple(sorted((a,b))))
    extra=set(np.r_[np.arange(96),half+np.arange(96)].tolist())
    nodes=set(maprows.tolist()).union(set(x for p in tails for x in p))
    tests=sorted(tails.union({tuple(sorted((a,b))) for a in extra for b in nodes if a!=b}))
    pairs=np.asarray(tests);a,b=pairs.T
    dif=np.maximum(np.abs(path.up(H[a]-L[b])),np.abs(path.down(L[a]-H[b])))
    sq=path.up(dif*dif);d=path.up(np.sqrt(path.up(path.up(sq[:,0]+sq[:,1])+sq[:,2])))
    ok=d<.525
    for A,B,c in zip(a[ok],b[ok],path.charges(d[ok])):install(A,B,c)
    ids=sorted(nodes);num={x:j for j,x in enumerate(ids)}
    aa=np.asarray([num[a] for a,b in g]);bb=np.asarray([num[b] for a,b in g]);w=np.asarray(list(g.values()))
    G=coo_matrix((np.r_[w,w],(np.r_[aa,bb],np.r_[bb,aa])),shape=(len(ids),len(ids))).tocsr()
    ix=np.array([num[k] for k in maprows])
    dist,pre=dijkstra(G,indices=ix,return_predecessors=True)
    if not np.isfinite(dist).all() or dist.max()>2**52:raise ArithmeticError('New hard-rim graph disconnected')
    for i,k in enumerate(ix):
        z=np.flatnonzero(np.arange(len(ids))!=k);p=pre[i,z]
        if not np.array_equal(dist[i,z],dist[i,p]+np.asarray(G[p,z]).ravel()):raise ArithmeticError('Integer path verification failed')
    info=dict(upper_paths_inherited=len(marks)*(len(marks)-1)//2,
              new_edge_tests=len(tests),new_edges_below_cut=int(ok.sum()),all_rim_entries=int(len(ix)**2))
    return dist[:,ix].astype(np.int64),maprows,info


def rings(wide,q):
    return [v.hard_native(wide,j,48,Q(int(q),240))[0] for j in (0,12,23)]


def prism(wide,q,W):
    A=rings(wide,q)
    B=old.rigid.cat(*A,*[p*I(SIG) for p in A])
    nodes=np.r_[np.arange(144),192+np.arange(144)]
    aux=op.w.distance(B,B,3).sq()-v.f.wrap(Q(1000001,999999))*(I(W[np.ix_(nodes,nodes)])/SCALE).sq()
    np.fill_diagonal(aux.l,-np.inf)
    def best(ids):
        sub=aux.l[np.ix_(ids,ids)];i,j=np.unravel_index(np.argmax(sub),sub.shape)
        return dict(excess=float(sub[i,j]),rows=[int(ids[i]),int(ids[j])])
    return dict(node=int(q),all=best(np.arange(288)),rings=[best(np.r_[48*k+np.arange(48),144+48*k+np.arange(48)]) for k in range(3)])


class Changed(old.Pair):
    def __init__(self,wide,qs,L,H,marks,W,kw):
        scale=arb(float(kw[0])).union(arb(float(kw[1])))*arb(float(1.10))
        op.S=float(scale.mid());op.RADIUS=.28384
        core=np.r_[96+np.arange(96),288+np.arange(96)]
        super().__init__(wide,W[np.ix_(core,core)]/SCALE,qs)
        self.c1,_=v.cap_sites(48,Q(0),scale,1.,0.,op.CUT,0.)
        self.z=self.c1.mid();n=len(L)//2;poles=[n-1,2*n-1]
        self.src=old.rigid.cat(self.wa,self.rim,self.rim*I(SIG),
                               I(L[marks[48:96]],H[marks[48:96]]),I(L[marks[144:192]],H[marks[144:192]]),
                               I(L[poles],H[poles]))
        self.xs=self.src.mid()
        rs=rings(wide,qs)
        self.sc=np.concatenate([p.mid() for p in rs]+[p.mid()*SIG for p in rs])
        sub=np.r_[np.arange(144),192+np.arange(144)]
        self.lim=[((W[np.ix_(sub,j+np.arange(48))]/SCALE)*np.sqrt(1.000001/.999999))**2 for j in (144,336)]

    def slacks(self,x):
        rows=super().slacks(x)
        out=[]
        for p,sign,bound in zip(x.reshape(2,6),(np.ones(3),SIG),self.lim):
            A=self.one(p)[2]*sign
            d=np.sum(self.sc*self.sc,axis=1)[:,None]+np.sum(A*A,axis=1)-2*self.sc@A.T
            out.append((bound-d).ravel())
        return rows+out


def run(a,c):
    t0=time.perf_counter();ctx.prec=160
    opcfg=c['smaller_disks'];raw=v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    doc=dict(status='running',bodies=[])
    def flush():
        doc['seconds']=time.perf_counter()-t0
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    rawpose=np.array(opcfg['former_pose'])
    for bb in opcfg['bodies']:
        data=np.load(a.input/'changed_paths'/bb['field'])
        L,H,marks,U=[data[k] for k in ('lo','hi','marks','upper')]
        W,rows,info=more_paths(L,H,marks,U,opcfg['trunks'])
        scan=[prism(wide,q,W) for q in opcfg['shifts']]
        rec=dict(paths=info,shifts=scan,states=[]);doc['bodies'].append(rec);flush()
        name='all-three-native-circles-'+bb['field']
        np.savez_compressed(a.out/name,upper=W,ids=rows,scale=SCALE)
        rec['matrix']=v.f.donor.digest(a.out/name)
        allowed=[entry['node'] for entry in scan if entry['all']['excess']<=0]
        if not allowed:continue
        qs=[max(allowed),allowed[max(0,len(allowed)-1-5)]]
        for q in sorted(set(qs),reverse=True):
            model=Changed(wide,q,L,H,marks,W,bb['cap_scale'])
            seed=rawpose.copy();seed[:,2]*=bb['height_ratio'];seed[:,:2]*=bb['height_ratio']
            seed[:,5]+=(q-170)*np.pi/480
            choices=[seed,seed*np.array([[-1,-1,1,-1,-1,1],[1,1,1,1,1,1]])]
            for pp in choices:
                x,hist=old.improve(model,pp.ravel())
                rows=model.slacks(x);ss=[float(w.min()) for w in rows]
                _,wg=model.pose_score(x,550)
                certified=old.rigid.certify_rms(model.src,model.target(x,True),wg)
                rec['states'].append(dict(shift=q,pose=x.reshape(2,6).tolist(),
                    hard_displacement=certified,target_macro=bb['target'],margin=min(ss),margins=ss,
                    steps=len(hist),history=hist));flush()
    doc['status']='complete';flush()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
