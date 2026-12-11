"""Apply all actual lower-sheet feet on the eighteen retained Hu material stations; comparison translation remains fixed."""
from fractions import Fraction as Q
from pathlib import Path
import math,json,sys
import numpy as np
from scipy.spatial import cKDTree
from flint import arb
from r940_certify_the_hu_material_amplitude_against_one_common_translation_of_the_entire_fixed_lower_sheet import a,make_table,directed_lower_rows,ETA,M,bound

def all_directions(C,H):
    D=1<<20
    # Drop only rows automatically true on the exact unit sphere.
    use=(H<0)|(H*H<np.einsum('ij,ij->i',C,C))
    C=C[use];H=H[use];norm=np.sum(abs(C),axis=1)
    if np.max(abs(C))*6*D>=2**61 or np.max(abs(H))*D>=2**61:raise OverflowError('directed angular coefficients')
    centres=np.zeros((1,3),np.int64);rad=D;seen=0
    tight=np.argsort(H/np.maximum(np.linalg.norm(C,axis=1),1.))
    C,H,norm=C[tight],H[tight],norm[tight]
    for depth in range(22):
        seen+=len(centres);v=abs(centres);lo=np.maximum(0,v-rad);hi=v+rad
        centres=centres[(np.sum(lo*lo,axis=1)<=D*D)&(np.sum(hi*hi,axis=1)>=D*D)]
        live=[]
        for j in range(0,len(centres),400):
            c=centres[j:j+400]
            for k in range(0,len(H),96):
                if not len(c):break
                C0=C[k:k+96];H0=H[k:k+96];s=norm[k:k+96]
                c=c[(C0@c.T<=(D*H0+rad*s)[:,None]).all(axis=0)]
            if len(c):live.append(c)
        if not live:return True,seen,depth,None
        centres=np.concatenate(live)
        if depth>=5:
            c=centres[::max(1,len(centres)//23)]
            norms=np.linalg.norm(c,axis=1);e=c[norms>0]/norms[norms>0,None]
            if len(e):
                gap=np.min(H[:,None]-C@e.T,axis=0);k=np.argmax(gap)
                if gap[k]>8:return False,seen,depth,e[k].tolist()
        if rad<=1 or len(centres)>60000:return False,seen,depth,None
        rad//=2;centres=(centres[:,None]+rad*bound.CHILD).reshape(-1,3)
    raise ArithmeticError('angular depth')

def main(src,cert,last,out):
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
    report=json.loads(next(Path(last).rglob('one-common-translation-of-both-hu-caps-and-the-entire-fixed-exterior.json')).read_text())
    parent=next(v for v in report['full'] if v['floor'] is None and v['model']=='fixed lower central inversion')
    if parent['vertical_shift']!=-.5 or parent['vertices']!=len(X) or parent['excluded']!=15823 or parent['unresolved_faces']!=102:
        raise ValueError('wrong retained hemisphere or comparison')
    todo=np.load(next(Path(last).rglob('unresolved-1-None.npz')))['vertices']
    if len(todo)!=18 or len(np.unique(todo))!=18:raise ValueError('retained physical vertices')
    tab=make_table();out=Path(out);out.mkdir(exist_ok=True,parents=True);record=[];bad=[]
    fixed=np.vstack([top,bottom_rim,lower[1]]);allids=np.arange(len(fixed));where=len(top)
    for i in todo:
        center=XI[i].copy();center[2]-=M//2
        shifted=X[i].copy();shifted[2]-=.5
        b=int(limits[i]);upper=data['distances'][i]+float(add+Q(5,10**6))+2**-40
        C,H=bound.halfspaces(shifted,A,upper,Q(b,1000000),Q(-5))
        f1=directed_lower_rows(XI[i],center,fixed,allids[:where],b,tab,False)
        f2=directed_lower_rows(XI[i],center,fixed,allids[where:],b,tab,True)
        extra=f1+f2
        C=np.concatenate((C,np.asarray([x[0] for x in extra],np.int64)));H=np.r_[H,np.asarray([x[1] for x in extra],np.int64)]
        ok,cost,level,wit=all_directions(C,H)
        if not ok:bad.append(int(i))
        rec=dict(vertex=int(i),material=q[i].tolist(),excluded=ok,boxes=cost,depth=level,witness=wit)
        record.append(rec);print('ALL FIXED CENTRAL-LOWER FEET ON A PREVIOUSLY RETAINED HU STATION',rec,flush=True)
    remaining=int(np.isin(face,bad).any(axis=1).sum())
    output=dict(parent=parent,remaining_vertices=bad,remaining_faces=remaining,total_excluded=len(X)-len(bad),detail=record)
    (out/'last-central-inversion-stations-against-the-same-common-translation.json').write_text(json.dumps(output,separators=(',',':')))
    print('WHOLE HU CAP COMPARED WITH ONE HALF-UNIT GLOBAL TRANSLATION',len(X)-len(bad),remaining,bad,flush=True)
if __name__=='__main__':main(*sys.argv[1:])
