"""Balance both moduli and restore actual curvature and ball margin first, including new time midpoints and the endpoint marks."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
import geometry as E
from joint_all import signed_witness
from parallel_affine import Physical,matrix,root

def interpolate(knots,coeff,t):
    return np.array([np.interp(t,knots,coeff[:,j]) for j in range(6)])

def peak(q):return max(q['focal'],q['ball'])
def motion(first,last):
    return [signed_witness(first,last,k)['lower']/2.66478 for k in (1,-1)]

def improve(st,c,H,A0,first=None):
    q,pr,gr,_,_=st.spectrum(c,A0)
    best=peak(q)
    if best<.992:return c,None
    # L1 cost selects a small correction within the three independent period-null directions and the offset.
    n=6;M=np.column_stack((gr,-np.ones(len(gr)),np.zeros((len(gr),n))))
    pos=np.column_stack((np.eye(n),np.zeros(n),-np.eye(n)))
    neg=np.column_stack((-np.eye(n),np.zeros(n),-np.eye(n)))
    bounded=[(max(-.013,-.055-u),min(.013,.055-u)) for u in c[:5]]
    bounded+=[(max(-.010,-.022-c[5]),min(.010,.022-c[5])),(.94,1.1)]+[(0.,.02)]*n
    cons=np.column_stack((q['J'][:2],np.zeros((2,7))))
    sol=linprog(np.r_[np.zeros(6),1.,np.full(6,.035)],A_ub=np.vstack((M,pos,neg)),
        b_ub=np.r_[-pr,np.zeros(12)],A_eq=cons,b_eq=H-q['H'],bounds=bounded,method='highs')
    if not sol.success:return c,None
    for alpha in (1.,.5,.25,.125,.0625):
        z=root(st,c+alpha*sol.x[:6],H);v=st.spectrum(z,A0,False)
        if peak(v)>=best-2e-7 or max(abs(v['H']-H))>1e-9:continue
        if first is not None and min(motion(first,v['marks']))<.303:continue
        return z,[alpha,peak(v),v['metric']]
    return c,None

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    g=np.fromfile(p/'actual-single-quintic-common-metric-controls.bin','<f8').reshape(81,73,3)
    prior=np.load(p/'parallel-affine-equal-area-and-periods.npz')
    ts=prior['times'];ref=prior['coeff'];tall=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2])
    grids=(E.grid(121,131,.143),E.grid(127,139,.215),E.grid(47,53,.177))
    controls=[];rows=[];first=None;zero=np.zeros(6)
    for i,t in enumerate(tall):
        st=Physical(w,C,g,t,*grids)
        if not i:
            H0,A0=st.invariants(zero,False);first=st.spectrum(zero,A0,False)['marks'];c=zero;steps=[]
        else:
            c0=interpolate(ts,ref,t)
            starts=[root(st,v,H0) for v in (controls[-1],c0)]
            def quality(c):
                q=st.spectrum(c,A0,False);m=peak(q)
                if abs(q['H']-H0).max()>1e-9:return (2,m)
                if t==1 and min(motion(first,q['marks']))<.303:return (1,m)
                # Once safely inside, retain the same side of the physical branch when possible.
                return (0,max(.994,m)+.012*np.linalg.norm(c-controls[-1]))
            c=min(starts,key=quality);steps=[]
            for j in range(6):
                v,r=improve(st,c,H0,A0,first if t==1 else None)
                if r is None:break
                c=v;steps.append(r)
        q=st.spectrum(c,A0,False)
        controls.append(c);rows.append([float(t),*q['H'],q['focal'],q['ball'],q['metric'],q['s'],len(steps)])
        if i%24==0:print('restored shape-first complete physical station',i,rows[-1],steps,flush=True)
        np.savez_compressed(o/'complete-shape-first-offset-affinities.npz',times=tall[:i+1],coeff=controls)
    coeff=np.array(controls);held_times=np.unique(np.r_[tall,(tall[:-1]+tall[1:])/2]);held=[]
    grids=(E.grid(153,163,.219),E.grid(151,157,.289),E.grid(59,67,.223))
    for t in held_times:
        st=Physical(w,C,g,t,*grids);c=interpolate(tall,coeff,t)
        if t==0:H1,A1=st.invariants(c,False)
        q=st.spectrum(c,A1,False)
        held.append([float(t),*q['H'],q['focal'],q['ball'],q['metric'],q['s']])
        if t==0:start=q['marks']
        if t==1:end=q['marks']
    independent=np.array(held);work=np.array(rows)
    summary=dict(work_ranges=np.ptp(work[:,1:3],axis=0).tolist(),work_geometry=work[:,3:5].max(0).tolist(),
                 independent_ranges=np.ptp(independent[:,1:3],axis=0).tolist(),independent_curvature_and_balls=independent[:,3:5].max(0).tolist(),
                 endpoint_signed_motion=motion(start,end),ordinary_metric=float(max(independent[:,5])),independent_worst_times=independent[independent[:,3:5].argmax(0),0].tolist(),
                 steps=int(work[:,7].sum()),largest_dcoeff=np.max(np.abs(np.diff(coeff,axis=0)),axis=0).tolist(),work=rows,held=held)
    (o/'complete-geometry-first-period-and-area-physical-stations.json').write_text(json.dumps(summary,indent=1))
    print('all independent geometry-first complete tori', {k:v for k,v in summary.items() if k not in ('work','held')},flush=True)
if __name__=='__main__':main()
