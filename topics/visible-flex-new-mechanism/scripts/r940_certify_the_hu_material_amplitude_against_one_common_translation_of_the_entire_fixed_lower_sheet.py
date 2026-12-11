"""Optimize one vertical comparison translation for the complete material sphere against the same fixed lower cap."""
from fractions import Fraction as Q
from pathlib import Path
import math,sys,json
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
import r940_eliminate_the_full_sphere_of_terminal_displacement_directions_for_every_attained_initial_hu_cap_station as bound

ctx.prec=100
M=1<<25;D=1<<16;ETA=Q(21,10**7)
def a(x):
    x=Q(x);return arb(x.numerator)/x.denominator
def make_table():
    R=a(Q(27,100));K=a(bound.K2).sqrt()
    if not 2*(a(Q(29,100))**2+a(Q(315,1000))**2).sqrt()>arb.pi()*R:raise ArithmeticError('intervening fixed annulus is too short')
    last=math.ceil(.86*D);out=np.zeros(last+1,dtype=int)
    for j in range(last+1):
        u=a(Q(j,D))/(2*R*K)
        if u>arb.pi()/2:z=2*R
        elif u<arb.pi()/2:z=2*R*u.sin()
        else:raise ArithmeticError('unresolved chord-to-arc switch')
        z-=2*a(ETA);i=math.floor(float((z*M).lower()))-1
        if not a(Q(i,M))<z:raise ArithmeticError('outward complement-ball rounding')
        out[j]=max(0,i)
    return out
def directed_lower_rows(original,center,points,indices,b,table,opposite):
    rows=[];rhs=[]
    for j in indices:
        p=points[int(j)]
        v=[int(z) for z in center-p]
        d=[int(z) for z in original-p]
        length=max(0,math.isqrt(sum(z*z for z in d))-math.ceil(2*ETA*M))
        index=min(len(table)-1,(length*D)//M)
        radius=int(table[-1] if opposite else table[index])
        coef=[(-2*b*z)//1000000 for z in v]
        upper=Q(sum(z*z for z in v)-radius*radius,M)+M*Q(b,1000000)**2
        rows.append(coef);rhs.append(-((-upper.numerator)//upper.denominator)+3)
    return list(zip(rows,rhs))
def main(src,cert,out):
    data=np.load(next(Path(src).rglob('initial-hu-cap-net-and-all-hard-rim-distance-bounds.npz')))
    faces=np.load(next(Path(cert).rglob('projected-hu-cap-faces-and-unresolved-nodes-270.npz')))
    accuracy=json.loads(next(Path(cert).rglob('closed-surface-material-displacements-through-the-nearest-point-projection.json')).read_text())
    add=Q(676,10**6)
    if any(Q(float(v['maximum_reconstructed_path_inflation']))>=add-Q(1,10**7) for v in accuracy):raise ArithmeticError('stored path upper correction not valid')
    q=data['material'];X=data['xyz'];ids=data['anchors'];A=[[Q(float(z)) for z in p] for p in X[ids]]
    if max(np.linalg.norm(X-X.round(12),axis=1))>2e-12:raise ArithmeticError('Cartesian data')
    XI=np.rint(M*X).astype(np.int64);face=faces['faces'];limits=faces['threshold_per_node']
    rim=XI[q[:,0]==q[:,0].max()]
    side=[]
    for j in range(80):
        t=2*arb.pi()*j/80;cx=a(Q(135,100))*t.cos();sy=a(Q(135,100))*t.sin()
        m=[round(float(cx.mid())*M),round(float(sy.mid())*M),0]
        if not (cx-a(Q(m[0],M)))**2+(sy-a(Q(m[1],M)))**2<a(ETA)**2:raise ArithmeticError('hard side')
        side.append(m)
    top=np.vstack((rim,np.asarray(side,np.int64)));bottom_rim=rim*np.array([1,1,-1],np.int64)
    lower=[XI*np.array([1,1,-1],np.int64),-XI]
    trees=[cKDTree(t/M) for t in lower];tree0=cKDTree(top/M);tree1=cKDTree(bottom_rim/M)
    from collections import defaultdict
    tab=make_table();out=Path(out);out.mkdir(exist_ok=True,parents=True)
    names=('fixed lower mirror','fixed lower central inversion')
    shifts=(1,3,5,7,10,14,19,25,32,40,44)
    floors=(None,Q(225,1000))
    coarse=np.unique(np.r_[0,np.linspace(0,len(X)-1,191).astype(int),np.arange(20,len(X),321)])
    counts={};preview=[];full=[]
    def check(i,k,f,model):
        original=XI[i];center=original.copy();center[2]-=k*(M//64)
        shift=Q(k,64);original_fraction=list(map(Q,map(float,X[i])))
        center_float=X[i].copy();center_float[2]-=float(shift)
        center_error=abs(Q(float(center_float[2]))-(original_fraction[2]-shift))
        if center_error>Q(1,10**12):raise ArithmeticError('comparison center rounding')
        b=int(limits[i]);delta=Q(b,1000000)
        if not shift<delta or shift+Q(83350,10**6)>=Q(81,100):raise ArithmeticError('uncovered fixed surface or rim ribbon')
        upper=data['distances'][i]+float(add+Q(5,10**6))+2**-40
        floor=Q(-5) if f is None else f-ETA
        C,H=bound.halfspaces(center_float,A,upper,delta,floor)
        cc=list(C);hh=list(H);seen=[set(),set(),set()]
        choices=((top,tree0,False),(bottom_rim,tree1,True),(lower[model],trees[model],True))
        def append(z,indices):
            fresh=sorted(set(map(int,indices))-seen[z]);seen[z].update(fresh)
            pts,tr,op=choices[z]
            for row,h in directed_lower_rows(original,center,pts,fresh,b,tab,op):
                cc.append(row);hh.append(h)
        append(0,range(0,len(top),12));append(1,range(0,len(bottom_rim),12))
        boxes=0;e=None
        for it in range(12):
            ok,n,e=bound.exclude(np.asarray(cc,np.int64),np.asarray(hh,np.int64));boxes+=n
            if ok or e is None:return ok,boxes,e
            at=center/M+float(delta)*np.asarray(e);oldn=len(hh)
            for z,(pts,tree,op) in enumerate(choices):
                sel=tree.query(at,k=min(16,len(pts)))[1];append(z,np.atleast_1d(sel))
            if len(hh)==oldn:break
        return False,boxes,e
    def record():
        p=out/'one-common-translation-of-both-hu-caps-and-the-entire-fixed-exterior.json'
        tmp=p.with_suffix('.partial');tmp.write_text(json.dumps(dict(preview=preview,full=full),separators=(',',':')));tmp.replace(p)
    for f in floors:
        for model,name in enumerate(names):
            for k in shifts:
                stats=[check(i,k,f,model)[0] for i in coarse];cnt=sum(stats)
                counts[f,model,k]=cnt
                preview.append(dict(floor=None if f is None else float(f),model=name,k=k,n=len(coarse),passed=cnt))
            record();print('ONE SHARED HEIGHT TRANSLATION PREVIEW',name,f,[(k,counts[f,model,k]) for k in shifts],flush=True)
    # A single winning translation must work at every vertex, throughout the motion.
    # Keep the two lower sheets and the two hypotheses entirely separate.
    for f in reversed(floors):
        for model,name in enumerate(names):
            k=max(shifts,key=lambda z:(counts[f,model,z],-z))
            bad=[];examples=[];visited=0
            for i in range(len(X)):
                ok,boxes,e=check(i,k,f,model);visited+=boxes
                if not ok:
                    bad.append(i)
                    if len(examples)<6:examples.append([i,q[i].tolist(),e])
                if (i+1)%3200==0:print('COMMON HORIZONTAL-PLANE COMPENSATION AT EVERY LABEL',name,f,k,i+1,len(bad),flush=True)
            nface=int(np.isin(face,bad).any(axis=1).sum())
            rec=dict(floor=None if f is None else float(f),model=name,vertical_shift=-k/64,vertices=len(X),
                     excluded=len(X)-len(bad),unresolved_faces=nface,boxes=visited,examples=examples)
            full.append(rec);record()
            np.savez_compressed(out/('unresolved-%d-%s.npz'%(model,str(f).replace('/','_'))),vertices=bad,translation=np.array([0,0,-k/64]))
            print('GLOBAL TRANSLATION ON THE WHOLE REGISTERED MATERIAL SPHERE',rec,flush=True)
if __name__=='__main__':main(*sys.argv[1:])
