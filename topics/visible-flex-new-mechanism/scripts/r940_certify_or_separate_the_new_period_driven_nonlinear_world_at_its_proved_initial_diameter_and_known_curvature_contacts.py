"""Check the frozen-metric 128/256 world's all-time geometric radius.

Normalizing every raw section to the same frozen area cancels from the
ratio of the true required radius to each physical scale. A strict
between-sample negative ends this input. Otherwise cover every raw slab,
saving all unresolved focal and two-foot addresses for continuation.
"""
from pathlib import Path
import subprocess,json
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from reprice_specific_failed_trial_contacts_and_area import known,ab
from direct_positive_harmonic_torus import DEN,SH,direct_diameter
from integrated_area_bernstein_movie import enclose
from certify_complete_areas_and_material_motion import moments,gauss10
from actual_between_site_two_contacts import dlower,foc,pair,directed
from eight_actual_world_and_one_full_tensor import Stage,TARGET
from joint_after_post_parallel import compiled
from certify_dynamic_full_step import strings,NET,MAIN
from forward_bounds import I
from constant_area_parallel_repair import report
from period_world_trial import actual as actual_trial
def area_range(table,j,h):
    x=ab(h);w=((1-x)**2,2*x*(1-x),x*x)
    return sum(v*ab(z) for v,z in zip(w,table[j,1::2])),sum(v*ab(z) for v,z in zip(w,table[j,2::2]))
def find_contacts(K,f,J,table,A0,dlo):
    q=points((55,61),.483);B=Basis(q,*SH,2);fun=compiled();ts=f['time'];pool=[[],[]]
    for t in np.unique(np.r_[ts[::4],ts[:9],J['checked'][::2],1.]):
        u=int(np.clip(ts.searchsorted(t,'right')-1,0,len(ts)-2));h=(t-ts[u])/(ts[u+1]-ts[u]);h=h*h*(3-2*h)
        W=B.jets(mix(ts,t,K)/DEN);G=W[:,1:3]@W[:,1:3].swapaxes(1,2);s=Stage(W,None,q,q,G,np.zeros((*TARGET,3)),1.,fun)
        for kind,values in enumerate((abs(s.k),abs(s.edge))):
            L,S=np.unravel_index(np.argsort(-values.ravel())[:8],values.shape)
            for i,l in zip(L,S):
                z=q[i] if kind==0 else np.r_[q[i],q[s.ids[i,l]]]
                if kind and np.linalg.norm((z[:2]-z[2:]+.5)%1.-.5)<.0002:continue
                pool[kind].append((float(values[i,l]),u,float(h),z))
    out=[]
    for kind,lists in enumerate(pool):
        kept=[];seen=set();fun=foc if kind==0 else pair
        for value,j,h,z in sorted(lists,key=lambda row:-row[0]):
            key=(j,*np.rint(z*38).astype(int))
            if key in seen:continue
            seen.add(key);x=np.r_[h,z]
            def obj(y):return -fun(K,j,y)*np.sqrt((1-y[0])**2*table[j,1]+2*y[0]*(1-y[0])*table[j,3]+y[0]**2*table[j,5])
            if not np.isfinite(obj(x)):continue
            res=minimize(obj,x,method='L-BFGS-B',bounds=[(0.,1.),*zip(z-.015,z+.015)],options={'maxiter':65,'ftol':2.e-13})
            if np.isfinite(res.fun) and res.fun<obj(x):x=res.x
            val,loc=directed(K,j,x,kind);L,U=area_range(table,j,loc[1]);bound=(dlo*val*(L/A0[1]).sqrt()/10).lower()
            kept.append(dict(kind=kind,ratio=str(bound),coordinates=loc))
            if len(kept)>=28 or bound>1:break
        if not kept:raise ArithmeticError('no actual contact retained')
        kept.sort(key=lambda e:-float(arb(e['ratio']).mid()));out+=kept
        print('directed actual ratio on frozen-reference changed world',kind,kept[0],flush=True)
    return out
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,parent0,K,frame,idx,D=actual_trial(lambda n:np.load(p/n));j=dict(checked=frame['held'],step=24)
    L,sites=dlower(K[0]);gs=gauss10()
    A=moments(I(K[0]/DEN),gs,2);fixed=moments(I(K0[0]/DEN),gs,2);table,lo,up=enclose(K,A,o)
    np.savez_compressed(o/'complete_physical_area_scales_of_the_second_twenty_four_over_256_period_driven_world.npz',
        area=table,lower=lo,upper=up,denominator=2**32,raw_D=D,raw_A0=np.array(list(map(str,A))),frozen_A=np.array(list(map(str,fixed))),times=f['time'])
    rows=find_contacts(K,f,j,table,A,L)
    previous=json.loads((p/'actual_spline_initial_diameter_and_curvature_at_the_persistent_cell_centers_of_the_full_physical_step.json').read_text())
    for rec in previous['sites'][:6]:
        start=np.asarray(rec['coordinates'][1:4],float)
        def loss(w):return -foc(K,0,w)
        fit=minimize(loss,start,method='L-BFGS-B',bounds=[(0.,1.),(start[1]-.022,start[1]+.022),(start[2]-.022,start[2]+.022)],options=dict(maxiter=72,ftol=1.e-14))
        w=fit.x if fit.fun<loss(start) else start
        val,loc=directed(K,0,w,0);h=loc[1]
        if h==0.:lower_scale=arb(1)
        else:
            net=I(K[0]/DEN)*(I(1.)-I(h))+I(K[1]/DEN)*I(h)
            lower_scale=(moments(net,gs,3)[0]/A[1]).sqrt().lower()
        rows.append(dict(kind=0,coordinates=loc,ratio=str((L*val*lower_scale/10).lower())))
        if arb(rows[-1]['ratio'])>1:break
    bad=any(arb(rec['ratio'])>1 for rec in rows)
    summary=dict(step=int(j['step']),raw_D=list(map(int,D)),raw_diameter_lower=str(L),diameter_sites=sites,
        physical_diameter_upper=str((arb(int(D[0]))/int(D[1])*(fixed[1]/A[0]).sqrt()).upper()),strict_obstruction=bad,contacts=rows)
    if not bad:
        (o/'world-time-spline-sites.bin').write_bytes((K.astype('<f8')/DEN).tobytes())
        Path('chosen-full-step-slabs.txt').write_text(''.join(f'{i} {int(x)}\n' for i,x in enumerate(lo)))
        Path('cover.cpp').write_text(''.join(strings())+NET+MAIN)
        subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','cover.cpp','-o','cover'],check=True)
        try:subprocess.run(['./cover',str(D[0]),str(D[1])],check=True)
        finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
        C=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
        if not np.array_equal(C[:,1],lo) or not np.array_equal(C[:,0],np.arange(len(K)-1)):raise ArithmeticError('wrong coverage')
        summary.update(counts=C.sum(0).tolist(),focal_remaining=int(C[:,5].sum()),pairs_remaining=int(C[:,-1].sum()))
    print('whole full Cartesian 24 of 256 physical movie thickness status',bad,summary.get('focal_remaining'),summary.get('pairs_remaining'),flush=True)
    report(o,'the_actual_all_time_geometric_status_of_the_period_driven_second_twenty_four_over_256_world.json',summary)
if __name__=='__main__':main()
