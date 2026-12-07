"""Restoration-only audit of the released position and normal tracks on the whole donor."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json,math
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import base as b
import release as a
import marks
R=a.R
C=a.P
Q=b.Q


def interval_trajectory(track,t):
    j=min(5,int(math.floor(t*20+1e-12)));s=max(0.,min(1.,20*t-j))
    p=np.array(track[j]['positions'])*(1-s)+s*np.array(track[j+1]['positions'])
    n=a.unit(np.array(track[j]['normals'])*(1-s)+s*np.array(track[j+1]['normals']))
    return p,n


def source_diameter(out):
    a=np.load(next(Path('source').rglob('true-new-physical-source-integers.npz')))
    A=a['A'];ids=ConvexHull(A).vertices;H=A[ids].astype(float)/Q
    best=(0,0,0)
    for j in range(0,len(ids),400):
        d=cdist(H[j:j+400],H);i,k=np.unravel_index(np.argmax(d),d.shape)
        v=A[ids[i+j]]-A[ids[k]];true2=sum(int(z)**2 for z in v)
        if true2>best[0]:best=(true2,int(ids[i+j]),int(ids[k]))
    n,i,j=best;eta=int(a['eta']);low=F(1)+F(isqrt(n)-2*eta,Q)-F(2,10**6)
    result=dict(pair=[i,j],centers=A[[i,j]].tolist(),Q=Q,source_error=eta,integer_squared=n,smoothing_hausdorff=1e-6,lower=str(low))
    print('TWO_TRUE_INSIDE_SUPPORT_BALLS_FOR_DIAMETER',float(low),result,flush=True)
    (out/'two-true-initial-balls-diameter.json').write_text(json.dumps(result,indent=2))


def material_audit(uv,track,initial,old=None):
    # Extra hard radii and angles only read the analytic donor. All times use
    # the very same material label in the standard world frame.
    hard_chords=[]
    for j,v in enumerate(track):
        h,n=a.hard(uv,j/20);x=np.asarray(v['positions'])
        hard_chords.append(np.linalg.norm(x[:,None,:]-h[None,:,:],axis=2))
    # On each knot interval the position of a free point is affine, while
    # sup |hard''_t| <= sqrt((16p^3/3)^2+(4p^2)^2).
    p=uv[:,0];curv=np.hypot(16*p**3/3,4*p**2);adjust=np.array([x[9]/Q+3e-6 for x in initial.values()])
    L=(np.max(hard_chords,axis=0)+curv[None,:]*.05**2/8+adjust[:,None])/C
    U=np.full_like(L,100.)
    if old is not None:
        u,pre=old;U=u;L=np.maximum(L,pre)
    records=[]
    for t in np.linspace(0.,.30,97):
        y,n=interval_trajectory(track,t);h,m=a.hard(uv,t)
        slacks=[a.pair_slacks(y[i],n[i],h,m,U[i],L[i]) for i in range(2)]
        data=np.stack(slacks);collect=[]
        for j in range(6):
            q,k=np.unravel_index(np.argmin(data[:,:,j]),data[:,:,j].shape)
            collect.append(dict(v=float(data[q,k,j]),mark=int(q),hard=uv[k].tolist(),t=float(t)))
        s0=np.linalg.norm(np.array(track[0]['positions'])[1]-np.array(track[0]['positions'])[0])+adjust.sum()
        bf=np.max([np.linalg.norm(np.array(z['positions'])[1]-np.array(z['positions'])[0]) for z in track[1:]])
        pc=a.pair_slacks(y[0],n[0],y[1:],n[1:],np.array([100.]),np.array([max(s0,bf)/C]))
        records.append((collect,pc.ravel().tolist()))
    worst=[min([w[0][k] for w in records],key=lambda v:v['v']) for k in range(6)]
    pair=np.min([w[1] for w in records],axis=0).tolist()
    return dict(all_gates=worst,pair_min=pair,angles_and_radii=len(uv),times=len(records))


def main():
    group=int(json.loads(Path('input.json').read_text())['group']);out=Path('out');out.mkdir(exist_ok=True)
    if group==0:source_diameter(out)
    item=json.loads(next(Path(f'pair{group}').rglob(f'released-complete-surface-mark-track-{group}.json')).read_text())
    table={int(row[0]):list(map(int,row[1:])) for row in np.loadtxt(next(Path('normals').rglob('sharper-initial-four.txt')),dtype=np.int64)}
    tra=item['track'];ids=item['pair'];initial={id:table[id] for id in ids}
    answers=[]
    for j in range(6):
        segs=[]
        for k,id in enumerate(ids):
            row=table[id];y0=[F(v,Q) for v in row[:3]] if j==0 else tra[j]['positions'][k];n0=row[3:6] if j==0 else tra[j]['normals'][k]
            seg=b.make_segment(y0,n0,tra[j+1]['positions'][k],tra[j+1]['normals'][k],F(j,20),F(j+1,20),
                F(row[9],Q)+F(3,10**6) if j==0 else F(0), F(2*row[10],row[11])+F(3,10**6) if j==0 else F(0))
            segs.append(seg)
        rec=dict(j=j,hard=[b.certify(s) for s in segs],mutual=b.compare_free(*segs));answers.append(rec)
        print('RELEASED_DIRECTED_CONTINUOUS_ROLLING',group,rec,flush=True)
    p,u=np.meshgrid(np.linspace(0,float(b.q),49),2*np.pi*np.arange(288)/288,indexing='ij')
    uv=np.c_[p.ravel(),u.ravel()];dense=material_audit(uv,tra,initial)
    print('FULLY_INDEPENDENT_BARE_AND_PURSUIT_AUDIT',group,json.dumps(dense),flush=True)
    raw=np.load(next(Path('old').rglob('complete-new-thick-cap-material-distance-audit.npz')));uv=raw['uv'];idx=item['rows']
    U=C*(raw['path_upper'][idx]+3e-6);far=marks.far_chords(uv,.30)
    L=np.linalg.norm(raw['physical'][idx,None,:]-raw['h0'][None,:,:],axis=2)
    for k in range(2): L[k]=np.maximum(L[k],(far/C-U[k][None,:]/C).max(axis=1))
    paths=material_audit(uv,tra,initial,(U,L));print('ACTUAL_OLD_PATHS_CHECKED_ON_NEW_TRACKS',group,json.dumps(paths),flush=True)
    x=[np.array(table[id][:3],dtype=float)/Q for id in ids]
    length0=b.norm([b.av(F(p-q,Q)) for p,q in zip(table[ids[0]][:3],table[ids[1]][:3])])-b.av(F(sum(table[i][9] for i in ids),Q)+F(6,10**6))
    d1=b.norm([b.av(t)-b.av(s) for t,s in zip(*tra[-1]['positions'])]);price=(length0-d1)/2
    print('FINAL_RELEASED_X_N',group,json.dumps(tra[-1]),'true_conditional_marked',str(price),flush=True)
    (out/f'whole-disk-and-material-release-check-{group}.json').write_text(json.dumps(dict(tracks=tra,ids=ids,directed=answers,dense=dense,registered=paths,marked_lower=str(price)),indent=2))

if __name__=='__main__':main()
