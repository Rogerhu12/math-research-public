"""Evaluate true physical midpoints of only the retained continuous
focal and pair boxes and optimize the most exposed new candidates.
Use prior certified sections and recorded dyadic trees without reruns."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from continuous_rational_high_points import Piece
from positive_aligned_rational_pairs import World
from new_actual_rational_time_torus import weightjets
from canonical_joint_normal import material
def cell1(ix,n):
    return [ix/n,(ix+1)/n]
def half(z,b):
    m=.5*(z[0]+z[1]);return [m,z[1]] if b else [z[0],m]
def decodef(a,n,m):
    t,ix,dep,addr=int(a[0]),int(a[1]),int(a[2]),int(a[3]);path=[(addr>>(3*h))&7 for h in range(dep-1,-1,-1)]
    path+=[] if a[4]=='-' else list(map(int,a[4]));X=[cell1(ix//m,n),cell1(ix%m,m),[0.,1.]]
    for d in path:X[d//2]=half(X[d//2],d%2)
    return t,X[2:]+X[:2]
def decodep(a,n,m):
    t,i,j=int(a[0]),int(a[1]),int(a[2]);X=[cell1(i//m,n),cell1(i%m,m),cell1(j//m,n),cell1(j%m,m),[0.,1.]]
    for d in ([] if a[3]=='-' else map(int,a[3])):X[d//2]=half(X[d//2],d%2)
    return t,X[4:]+X[:4]
def principal(W):
 u,v=W[:,1],W[:,2];n=np.cross(u,v);n/=np.linalg.norm(n,axis=1)[:,None];E=np.sum(u*u,axis=1);f=np.sum(u*v,axis=1);g=np.sum(v*v,axis=1);D=E*g-f*f
 l,m,b=np.einsum('ni,nji->nj',n,W[:,3:]).T;a=g*l-2*f*m+E*b;B=l*b-m*m
 disc=np.sqrt(np.maximum(0,a*a-4*D*B));return np.maximum(abs(a+disc),abs(a-disc))/(2*D),n
def subset(slabs,t,field):
 a=[]
 for l in slabs:
    if l[0]==t:a.append(np.asarray(l[1]))
 return np.array(a)
def main():
 p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=World(p);n,m=f.shape
 fr=[decodef(v.split(),n,m) for v in (p/'remaining-focal-boxes-after-tightening-the-actual-nodal-areas.txt').read_text().splitlines()]
 pr=[decodep(v.split(),n,m) for v in (p/'remaining-positive-rational-pair-addresses.txt').read_text().splitlines()]
 if len(fr)!=18820 or len(pr)!=3121:raise ArithmeticError('retained tree identity')
 phases=sorted({a[0] for a in fr+pr});q=material((103,111),.274);outdata=[];cap=f.cap/10
 for ph in phases:
    P=Piece(f,ph//4,ph%4,q);fields=[]
    for kind,records in enumerate((fr,pr)):
        boxes=subset(records,ph,kind)
        if not len(boxes):fields.append(None);continue
        cen=boxes.mean(axis=2);u=cen[:,0];a,b,e=P.fields(cen[:,1:3])
        def jet_at(aa,bb,ee,uu):
            # The pointwise scale u has to act on the jet slots as a scalar.
            w=uu*(1+ee[:,0])/(1+uu*ee[:,0]);g=uu*(1-uu)/(1+uu*ee[:,0])**2
            wx=g*ee[:,1];wy=g*ee[:,2];dg=-2*uu*g/(1+uu*ee[:,0]);h=bb-aa;W=aa+w[:,None,None]*h
            W[:,1]+=wx[:,None]*h[:,0];W[:,2]+=wy[:,None]*h[:,0]
            W[:,3]+=2*wx[:,None]*h[:,1]+(g*ee[:,3]+dg*ee[:,1]**2)[:,None]*h[:,0]
            W[:,4]+=wx[:,None]*h[:,2]+wy[:,None]*h[:,1]+(g*ee[:,4]+dg*ee[:,1]*ee[:,2])[:,None]*h[:,0]
            W[:,5]+=2*wy[:,None]*h[:,2]+(g*ee[:,5]+dg*ee[:,2]**2)[:,None]*h[:,0];return W
        w=jet_at(a,b,e,u);k,N=principal(w);rad=cap*np.sqrt(P.area(u)/f.A0)
        if kind:
            aa,bb,ee=P.fields(cen[:,3:5]);v=jet_at(aa,bb,ee,u)[:,0]-w[:,0];ds=np.sum(v*v,axis=1)
            score=2*rad*abs(np.sum(N*v,axis=1))/np.maximum(ds,1e-22);score[ds<1e-16]=0.
        else:score=rad*k
        best=int(np.argmax(score));candidate=[float(score[best]),cen[best].tolist(),boxes[best].tolist()]
        fields.append(dict(maximum=candidate,count=len(boxes),low=float(score.min()),count_above_one=int(np.sum(score>1)),count_above_9995=int(np.sum(score>.9995))))
    outdata.append(dict(piece=ph,focal=fields[0],pair=fields[1],area_fit_error=P.area_check))
 def high(kind):return sorted([dict(piece=a['piece'],**a[kind]) for a in outdata if a[kind]],key=lambda r:-r['maximum'][0])[:14]
 z=dict(total_focal=len(fr),total_pairs=len(pr),actual_intervals=len(phases),hottest_focal=high('focal'),hottest_pairs=high('pair'),per_piece=outdata)
 (out/'actual_midpoint_diagnostics_from_only_the_retained_true_rational_focal_and_remote_trees.json').write_text(json.dumps(z))
 print('retained-real-physical-centers',len(fr),len(pr),len(phases),'focal',z['hottest_focal'][:2],'pair',z['hottest_pairs'][:2],flush=True)
if __name__=='__main__':main()
