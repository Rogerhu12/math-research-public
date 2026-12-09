"""Separate the whole-area normalized tube from the previous scaled tube.

Re-use complete old slab proofs only under exact radius inclusion. Every
lower obstruction uses the true initial chord and the area upper scale at
one exact time blend. All material candidate locations are reevaluated.
"""
from pathlib import Path
from fractions import Fraction
import json,subprocess
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from actual_between_site_two_contacts import foc,pair,directed,dy
from certify_dynamic_full_step import new_controls,scale_lower,strings,NET,MAIN
from full_physical_mixture_simplex import sb
from direct_positive_harmonic_torus import DEN
from constant_area_parallel_repair import report

def ab(x):
    v=Fraction(float(x));return arb(v.numerator)/v.denominator

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,c,a,K,oldn,oldd=new_controls();ts=f['time']
    ar=np.load(p/'equal_area_continuous_time_scalings_from_true_material_area_vectors.npz')
    info=json.loads((p/'directed_reference_and_equal_area_endpoint_for_the_actual_full_step_harmonic_torus.json').read_text())
    dd=json.loads((p/'actual_common_initial_torus_diameter_within_one_micro_unit.json').read_text())
    n,d=dd['upper'];dl=arb(dd['lower']);A0=info['records'][-1]['initial'];Q=int(ar['denominator'])
    if not np.array_equal(ts,ar['time']) or Q!=2**32:raise ArithmeticError('unbound area path')
    if np.any(np.array(f['D'])!=[oldn,oldd]):raise ArithmeticError('wrong old diameter')
    # The old directed proof on each raw slab was at raw radius
    # (oldn/oldd)*Q/(10*old_scale_num), and is monotone in that radius.
    transfer=[];pending=[]
    for j,(t,u) in enumerate(zip(ts[:-1],ts[1:])):
        oldq=scale_lower(t,u,c['scale_time'],c['squared_scale'])
        if int(n)*int(oldd)*int(oldq)<=int(oldn)*int(d)*int(ar['numerator_lower'][j]):transfer.append(j)
        else:pending.append(j)
    old_result=json.loads((p/'directed_full_step_dynamic_slabs_of_the_harmonic_material_torus.json').read_text())
    closed=set(old_result['windows'])
    if closed!={j for j in range(len(ts)-1) if j not in {0,23,74,105,271,327,331}}:
        raise ArithmeticError('wrong prior dynamic complement')
    if old_result['remaining_focal'] or old_result['remaining_pairs']:raise ArithmeticError('old world incomplete')
    A=np.asarray(ar['area'])
    if not np.array_equal(A[:,0],np.arange(len(ts)-1)):raise ArithmeticError('area indices')
    def scaleb(j,h):
        h=ab(h);weights=[(1-h)**2,2*h*(1-h),h*h]
        y=sum(v*ab(x) for v,x in zip(weights,A[j,2::2]))
        z=sum(v*ab(x) for v,x in zip(weights,A[j,1::2]))
        return (arb(A0[0])/y).sqrt().lower(),(arb(A0[1])/z).sqrt().upper()
    tcheck=a['checks'];val=a['prices'][-1];feet=a['feet'][-1]
    guess=np.zeros((len(tcheck),2));indices=[];blends=[]
    for ii,t in enumerate(tcheck):
        j=int(np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2))
        h=(t-ts[j])/(ts[j+1]-ts[j]);h=h*h*(3-2*h)
        sl,su=scaleb(j,h);guess[ii]=val[ii,2:4]*sb(t,c)*n*oldd/(float(sl)*d*oldn)
        indices.append(j);blends.append(h)
    stages=[];selected=[];seen=set()
    for kind in (0,1):
        records=[];count=0
        for ii in np.argsort(-guess[:,kind]):
            j=indices[ii]
            if (kind,j) in seen or j in transfer:continue
            seen.add((kind,j));count+=1
            if count>14:break
            initial=feet[ii,2] if kind==0 else feet[ii,3:5].ravel()
            z=np.r_[blends[ii],initial];fun=foc if kind==0 else pair
            bounds=[(0.,1.)]+list(zip(initial-.057,initial+.057))
            bnds=[float(x) for x in A0]
            def cost(v):
                h=v[0];weights=np.array([(1-h)**2,2*h*(1-h),h*h])
                area=weights@A[j,1::2]
                return -fun(K,j,v)*np.sqrt(area/bnds[1])
            opt=minimize(cost,z,bounds=bounds,method='L-BFGS-B',options={'maxiter':55,'ftol':1e-13})
            x=opt.x
            if kind==1 and np.linalg.norm((x[1:3]-x[3:]+.5)%1-.5)<.00015:continue
            v,loc=directed(K,j,x,kind);h=loc[1];sl,su=scaleb(j,h)
            lo=(dl*v/(10*su)).lower();records.append([float(lo),j,loc,str(lo),str(sl),str(su)])
            selected.append(j)
        records.sort(reverse=True);stages.append(records)
    impossible=any(r and arb(r[0][3])>1 for r in stages)
    print('true area-normalized time-specific probe',len(transfer),len(pending),guess.max(axis=0).tolist(),
          [r[0] if r else None for r in stages],impossible,flush=True)
    cert=[]
    if not impossible:
        # The windows with the largest scaled sampled ratios and a large
        # complete-area interval receive the first new directed all-pair pass.
        choose=[indices[i] for i in np.argsort(-guess.max(axis=1))[:12]]
        for l in (0,len(ts)//4,len(ts)//2,3*len(ts)//4,len(ts)-2):
            near=[j for j in pending if abs(j-l)<=5]
            if near:choose.append(min(near,key=lambda j:abs(j-l)))
        choose=np.unique([j for j in choose if j in pending])
        if len(choose):
            (o/'world-time-spline-sites.bin').write_bytes((K.astype('<f8')/DEN).tobytes())
            Path('chosen-full-step-slabs.txt').write_text(''.join(f'{j} {ar["numerator_lower"][j]}\n' for j in choose))
            Path('equal-area-geometry.cpp').write_text(''.join(strings())+NET+MAIN)
            subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','equal-area-geometry.cpp','-o','area-geometry'],check=True)
            try:subprocess.run(['./area-geometry',str(n),str(d)],check=True)
            finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
            r=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',ndmin=2,dtype=np.int64)
            if not np.array_equal(r[:,0],choose):raise ArithmeticError('wrong new proof')
            cert=r.tolist()
    report(o,'true_exact_area_geometric_probe_and_reuse_of_genuine_previous_radii.json',
        dict(excluded=bool(impossible),geometry_witnesses=stages,diameter=[n,d],reused=transfer,
             new_interval_counts=cert,pending_before_new_probe=pending))
if __name__=='__main__':main()
