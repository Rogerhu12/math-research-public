"""A path and reach test using only actual material vertices of the rounded Hu shell."""
from fractions import Fraction as Q
from pathlib import Path
from scipy.spatial import cKDTree
import numpy as np
import json,math,sys
from r940_certify_the_hu_material_amplitude_against_one_common_translation_of_the_entire_fixed_lower_sheet import a,make_table,directed_lower_rows,ETA,M,bound
from r940_certify_the_eighteen_remaining_material_stations_for_the_same_half_unit_translation_of_the_hu_sphere import all_directions

def radial_rows(original,b,margin):
    # At the material point x the first crossing is x+b e. Snapped x differs
    # by at most ETA, so changing each radius to a snapped radius costs 2 ETA.
    z=list(map(int,original));ss=sum(i*i for i in z);scale=Q(1,M)
    k=math.isqrt(ss);lo=max(Q(0),Q(k,M)-margin-2*ETA);hi=Q(k+1,M)+margin+2*ETA
    ans=[]
    for sign in (-1,1):
        co=[sign*2*b*v//1000000 for v in z]
        limit=M*(hi**2-Q(ss,M*M)-Q(b,1000000)**2 if sign==1 else Q(ss,M*M)+Q(b,1000000)**2-lo**2)
        ans.append((co,-((-limit.numerator)//limit.denominator)+3))
    return ans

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
    lower=[XI*np.array([1,1,-1],np.int64),-XI];bottom=rim*np.array([1,1,-1],np.int64)
    tab=make_table();out=Path(out);out.mkdir(exist_ok=True,parents=True);summaries=[]
    def save():
        f=out/'certified-rim-only-material-tests-on-the-two-hu-caps.json'
        p=f.with_suffix('.partial');p.write_text(json.dumps(summaries,separators=(',',':')));p.replace(f)
    for model,k,h,margin in ((0,40,None,None),(1,32,None,None),(0,3,.225,None),(1,3,.225,None),
                              (2,0,None,Q(0)),(2,0,None,Q(1,32)),(2,0,None,Q(1,8))):
        bad=[];nseen=0;nfull=0;examples=[];points=[rim,bottom]
        if model<2:points.append(lower[model])
        trees=[cKDTree(v/M) for v in points]
        for i in range(len(X)):
            b=int(limits[i]);delta=Q(b,10**6);shift=Q(k,64)
            center=XI[i].copy();center[2]-=k*(M//64)
            sf=X[i].copy();sf[2]-=float(shift)
            if abs(Q(float(sf[2]))-(Q(float(X[i,2]))-shift))>Q(1,10**12):raise ArithmeticError('comparison center rounding')
            upper=data['distances'][i]+float(add+Q(5,10**6))+2**-40
            C,H=bound.halfspaces(sf,A,upper,delta,Q(-5) if h is None else Q(225,1000)-ETA)
            cc=list(C);hh=list(H);used=[set() for _ in points]
            def extend(phase,raw):
                new=sorted(set(map(int,raw))-used[phase]);used[phase].update(new)
                for co,tol in directed_lower_rows(XI[i],center,points[phase],new,b,tab,phase>0):
                    cc.append(co);hh.append(tol)
            extend(0,range(0,len(rim),12));extend(1,range(0,len(bottom),12))
            if margin is not None:
                for co,tol in radial_rows(XI[i],b,margin):cc.append(co);hh.append(tol)
            ok=False;e=None
            for _ in range(14):
                ok,no,e=bound.exclude(np.asarray(cc,np.int64),np.asarray(hh,np.int64));nseen+=no
                if ok or e is None:break
                z=center/M+float(delta)*np.asarray(e);before=len(hh)
                for phase,tr in enumerate(trees):extend(phase,np.atleast_1d(tr.query(z,k=min(20,len(points[phase])))[1]))
                if len(hh)==before:break
            if not ok:
                nfull+=1
                for phase,pts in enumerate(points):extend(phase,range(len(pts)))
                ok,no,level,e=all_directions(np.asarray(cc,np.int64),np.asarray(hh,np.int64));nseen+=no
            if not ok:
                bad.append(i)
                if len(examples)<5:examples.append([i,q[i].tolist(),None if e is None else list(e)])
        row=dict(model=('mirror','central inversion','both caps movable')[model],height=h,radius_change=None if margin is None else float(margin),
                 translation=-k/64,excluded=len(X)-len(bad),size=len(X),unresolved_faces=int(np.isin(face,bad).any(axis=1).sum()),
                 all_feet_evaluations=nfull,angular_boxes=nseen,examples=examples)
        summaries.append(row);save();np.savez_compressed(out/('remaining-material-labels-%d.npz'%len(summaries)),vertices=np.asarray(bad,int))
        print('ONLY THE TRUE HARD RIMS AND MATERIAL LOWER FEET',row,flush=True)
        if margin is not None and bad:break
if __name__=='__main__':main(*sys.argv[1:])
