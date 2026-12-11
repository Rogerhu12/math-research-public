"""Certify an unmarked invariant directly on the retained affine physical world after its actual Mobius map."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
from scipy.ndimage import spline_filter
import cover_the_complete_accepted_area_normalized_affine_quarter_torus as first
from geometry import Basis
from exact_periods import Periods
from registered_harmonic_balanced import points
from direct_positive_harmonic_torus import SH,DEN
from certify_complete_areas_and_material_motion import fr
from affine_conformal_rows import rational_jets
import actual_postchange_marked_energy_bounds as transfer
import directed_energy_pairs as periods
import directed_affinity_area_and_trial_lengths as cells
import portable_registered_integer_world as portable

PARENT='the_complete_registered_integer_torus_after_the_quarter_step_between_the_two_closed_worlds.npz'
PRIOR='directed_coverage_and_independent_full_metric_of_the_attained_two_world_quarter_step.json'
CTRL='retained_signed_fractional_affinity_on_the_actual_combined_quarter_torus.npz'
REC='new_signed_fractional_equal_area_world_affinities_and_the_best_shared_scale.json'
OLDER='certified_marked_energy_bounds_for_four_actual_postchanges.json'
OUT='unmarked_flat_area_affinity_on_the_genuinely_post_affine_and_conformal_quarter_torus.json'
DIGEST='d4eba49e43369dd52dc0d97b43d61a96d9be4e78f9ed474542d22af0287d7816'


def interval(q):
    q=Fraction(q);x=float(q)
    a=np.nextafter(x,-np.inf);b=np.nextafter(x,np.inf)
    if not Fraction(a)<=q<=Fraction(b):raise ArithmeticError('rational coefficient enclosure')
    return [a,b]


def fit_potential(basis,T):
    o=Periods(T);N,M=SH;raw=np.stack(np.meshgrid(np.arange(N)/N+.125,np.arange(M)/M,indexing='ij'),axis=-1)
    z=o.U-raw
    potential=np.stack([spline_filter(z[...,j],order=5,mode='grid-wrap') for j in range(2)]+[np.zeros(SH)],axis=-1)
    potential=np.rint(potential*2**35)/2**35
    if np.max(abs(basis.jets(potential)[:,0,:2].reshape(*SH,2)-z))>1.e-6:raise ArithmeticError('wrong trial cell coordinates')
    w=o.D[...,0];num=np.linalg.norm(w[...,0,None]*T[...,1,:]-w[...,1,None]*T[...,0,:],axis=-1).mean()
    return potential,num/np.sqrt(o.density.mean()*o.H[0,0])


def coeffs(m,z,t):
    b=transfer.interpolate(t,m['knots'],m['centers'],int(m['denominator']))
    p=transfer.interpolate(t,z['knots'],transfer.matrix(z),16*int(z['denominator']))
    P=np.array([[transfer.arbq(x) for x in row] for row in p],object)
    L=first.affine.directed_cholesky(P)
    if not all(L[i,i]>0 for i in range(3)) or not all((L@L.T-P)[i,j].contains(0) for i,j in np.ndindex(3,3)):
        raise ArithmeticError('directed Cholesky factor must reproduce the actual world Gram')
    # World points and tangent rows are right-multiplied by L. The C++ map acts on columns.
    column=L.T
    enclosure=[]
    for x in column.flat:
        low=np.nextafter(float(x.lower()),-np.inf);hi=np.nextafter(float(x.upper()),np.inf)
        if not (arb(low)<=x.lower() and arb(hi)>=x.upper()):raise ArithmeticError('rounded Cholesky enclosure')
        enclosure.append([low,hi])
    approx=np.linalg.cholesky(p.astype(float))
    if np.max(abs(np.array(column,float).T-approx))>3.e-14:raise ArithmeticError('inconsistent true right factor')
    return b,approx,enclosure


def theorem_window(e):
    # Algebraic evaluation avoids subtracting almost equal positive numbers.
    k=(1+e)/(1-e);s=k.sqrt()
    return 2*(s-1)*(2/(k+1)).sqrt() + (k-1)*(2/(k*k+1)).sqrt()


def measured(line):
    vals=line.split()
    if len(vals)!=15:raise ArithmeticError('truncated cell integration')
    bounds=[]
    for a,b in zip(vals[:12:2],vals[1:12:2]):
        lo=fr(Fraction(float.fromhex(a)));hi=fr(Fraction(float.fromhex(b)))
        bounds.append(arb((lo+hi)/2,(hi-lo)/2))
    A,n1,n2,*M=bounds
    det=M[0]*M[2]-M[1]**2
    if not det>0:raise ArithmeticError('invalid trial coercivity')
    # H <= M and det H=1 imply H >= M/det M.  The relative energy
    # error of either projected trial is at most 1-1/det M.
    h=max(arb(1),det.upper())
    delta=(2*(h-1)/(h+h.sqrt())).sqrt().upper()
    candidates=[n1/(A*M[0]).sqrt(),n2/(A*M[2]).sqrt()]
    lo=max((b-delta).lower() for b in candidates);hi=min((b+delta).upper() for b in candidates)
    if lo>hi:raise ArithmeticError('inconsistent independent cohomology trial windows')
    return M,lo,hi,dict(A=str(A),numerators=list(map(str,(n1,n2))),trial_energy=list(map(str,M)),
                         determinant=str(det),form_error=str(delta),affinity=[str(lo),str(hi)],work=list(map(int,vals[12:])))


def main():
    ctx.prec=175;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda f:json.loads((p/f).read_text())
    prior=read(PRIOR);selected=read(REC);old=read(OLDER)
    if prior['world']!=DIGEST or not prior['finished'] or selected['selected']!=134:raise ArithmeticError('unexpected quarter world')
    model,view=portable.load(p/PARENT);ts,K=model.ts,model.K
    if first.init.prior.step.fit.digest(K)!=DIGEST:raise ArithmeticError('world coefficient digest')
    q=points(SH);basis=Basis(q,*SH,1);all_states={};rough={}
    with np.load(p/CTRL) as z:
        if str(z['source'])!=DIGEST or str(z['target'])!=view['reference_sha']:raise ArithmeticError('different affine or target')
        for i in [0,164,315,327,332]:
            b,L,ai=coeffs(model.g['maps'],z,ts[i]);raw=basis.jets(K[i]/DEN)
            t=(rational_jets(raw[:,:3],b.astype(float))[:,1:3]@L).reshape(*SH,2,3)
            u,rough[i]=fit_potential(basis,t)
            all_states[i]=(K[i],u,[interval(x) for x in b]+ai)
    ks=[0,315,332]
    print('changed-world unmarked invariant at five genuine stations',rough,'selected',ks,flush=True)
    # Each scalar area normalization cancels from the normalized invariant 
    # and from the conformally invariant Dirichlet matrix.
    (o/'world-time-spline-sites.bin').write_bytes(np.stack([all_states[k][0]/DEN for k in ks]).astype('<f8').tobytes())
    (o/'registered-chart-spline-sites.bin').write_bytes(np.stack([all_states[k][1] for k in ks]).astype('<f8').tobytes())
    Path('affinity-world-parameters.bin').write_bytes(np.array([all_states[k][2] for k in ks],dtype='<f8').tobytes())
    S=dict(finished=False,source=DIGEST,selected_affine=134,physical_map='right Cholesky(P)',rough=rough,stations=ks,measurements={},
           transferred_bound=old['area_normalized_affine']['best'],comparisons=[])
    save=lambda:(o/OUT).write_text(json.dumps(S,default=float))
    save();cells.build(SH);done={}
    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            from concurrent.futures import as_completed
            jobs={pool.submit(subprocess.run,['./affinity_cells',str(i)],check=True):i for i in range(len(ks))}
            for job in as_completed(jobs):
                job.result();i=jobs[job];k=ks[i]
                M,low,high,report=measured((o/f'intrinsic-flat-affinity-{i}.txt').read_text())
                S['measurements'][str(k)]=report;save()
                for j,(N,lo,hi) in done.items():
                    gap=max(arb(0),low-hi,lo-high).lower();Hlower,_=periods.distance(M,N)
                    lower=arb(0);upper=arb('0.2')
                    for _ in range(54):
                        mid=(lower+upper)/2
                        if gap>theorem_window(mid):lower=mid
                        else:upper=mid
                    r=dict(phases=[j,k],unmarked_gap=str(gap),arbitrary_registration_epsilon_lower=str(lower.lower()),
                           marked_epsilon_lower=str(((Hlower-1)/(Hlower+1)).lower()))
                    S['comparisons'].append(r);print('complete changed-world invariant comparison',r,flush=True);save()
                done[k]=(M,low,high)
    finally:
        for name in ['world-time-spline-sites.bin','registered-chart-spline-sites.bin']:(o/name).unlink(missing_ok=True)
    S['finished']=True;save()


if __name__=='__main__':main()
