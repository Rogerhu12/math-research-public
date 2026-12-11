"""First-crossing displacement shells with both lower-chord and path upper bounds, on the attained Hu sphere."""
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
def rows(x,points,indices,b,table,different_cap):
    c=[];h=[];diam=Q(b,1000000)
    for j in indices:
        v=[int(y) for y in x-points[int(j)]];n=sum(z*z for z in v)
        s=max(0,math.isqrt(n)-math.ceil(2*ETA*M))
        k=min(len(table)-1,(s*D)//M)
        radius=int(table[-1] if different_cap else table[k])
        row=[(-2*b*w)//1000000 for w in v]
        u=M*diam*diam+Q(n-radius*radius,M)
        c.append(row);h.append(-((-u.numerator)//u.denominator)+3)
    return np.asarray(c,np.int64).reshape(-1,3),np.array(h,np.int64)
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
    tab=make_table();names=('fixed exterior','fixed lower mirror','fixed lower central inversion')
    floors=(None,Q(225,1000))
    statistics={(n,f):dict(failed=[],examples=[],boxes=0,added=0) for n in names for f in floors}
    for i in range(len(X)):
        b=int(limits[i]);delta=Q(b,10**6);upper=data['distances'][i]+float(add+Q(5,10**6))+2**-40
        C,H=bound.halfspaces(X[i],A,upper,delta,Q(-5));cache0={};cache1={}
        def expand(picked,pts,kind,cache):
            need=[j for j in picked if j not in cache]
            if need:
                cc,hh=rows(XI[i],pts,need,b,tab,kind)
                for j,x,y in zip(need,cc,hh):cache[j]=(x,y)
            return [cache[j] for j in picked]
        fixed=list(expand(range(0,len(top),8),top,False,cache0))+list(expand(range(0,len(bottom_rim),8),bottom_rim,True,cache1))
        for f in floors:
            for ni,name in enumerate(names):
                state=statistics[name,f];seen=[set(range(0,len(top),8)),set(range(0,len(bottom_rim),8)),set()]
                cc=[*C,*[a[0] for a in fixed]];hh=[*H,*[a[1] for a in fixed]]
                if f is not None:
                    f0=min(f,Q(float(X[i,2]))-ETA)
                    lim=M*(Q(float(X[i,2]))+bound.TOL-f0+ETA)
                    cc.append([0,0,-int(M*delta)]);hh.append(-((-lim.numerator)//lim.denominator)+1)
                examples=[];cache2={}
                for k in range(18):
                    ok,cost,e=bound.exclude(np.asarray(cc,np.int64),np.asarray(hh,np.int64));state['boxes']+=cost
                    if ok:break
                    if e is None:break
                    site=X[i]+float(delta)*np.asarray(e);todo=[]
                    arr=[(top,tree0,False,cache0),(bottom_rim,tree1,True,cache1)]
                    if ni:arr.append((lower[ni-1],trees[ni-1],True,cache2))
                    for z,(point,tree,isbottom,cache) in enumerate(arr):
                        new=tree.query(site,k=min(20,len(point)))[1]
                        cand=[int(j) for j in np.atleast_1d(new) if int(j) not in seen[z]]
                        if not cand:continue
                        ext=expand(cand,point,isbottom,cache)
                        extra=[j for j,(co,hi) in zip(cand,ext) if np.dot(co,e)>hi-5000]
                        if extra:
                            seen[z].update(extra);todo+=expand(extra,point,isbottom,cache)
                    if not todo:break
                    state['added']+=len(todo);cc.extend(v[0] for v in todo);hh.extend(v[1] for v in todo)
                if not ok:
                    state['failed'].append(i)
                    if len(state['examples'])<9:state['examples'].append([int(i),q[i].tolist(),None if e is None else list(e)])
        if i%1600==1599:print('BOTH SIDES OF EVERY TRUE WAIST PATH',i+1,[len(v['failed']) for v in statistics.values()],flush=True)
    out=Path(out);out.mkdir(parents=True,exist_ok=True);report=[]
    for (name,f),state in statistics.items():
        bad=state.pop('failed');row=dict(model=name,floor=None if f is None else float(f),vertices=len(X),
            excluded_vertices=len(X)-len(bad),unresolved_faces=int(np.isin(face,bad).any(axis=1).sum()),**state)
        report.append(row);print('FIRST CROSSING OF THE ACTUAL CLOSED HU MATERIAL FIELD',name,row['floor'],row['excluded_vertices'],row['unresolved_faces'],row['examples'][:1],flush=True)
        np.savez_compressed(out/(name.replace(' ','-')+'-'+str(row['floor'])+'.npz'),unresolved=np.array(bad,int))
    (out/'both-sides-of-every-actual-hu-displacement-shell-and-the-opposite-cap.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
