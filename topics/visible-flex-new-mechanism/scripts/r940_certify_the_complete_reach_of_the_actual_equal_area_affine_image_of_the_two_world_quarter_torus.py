"""Verify the actual equal-area affine image at its own initial diameter throughout the full 332-slab movie."""
from fractions import Fraction
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx

import directed_equal_area_post_affinities as affine
import reopen_the_true_two_world_quarter_and_certify_its_five_periods_and_tube as init
import covariant_focal_and_normal_chords_after_a_positive_world_affinity as kernel
import selected_actual_equal_area_affine_torus_for_continuous_coverage as selected

OUT='continuous_curvature_and_normal_chords_of_the_area_normalized_affine_torus.json'


def signed_float(x,up):
    ans=np.nextafter(float(x.upper() if up else x.lower()),np.inf if up else -np.inf)
    if not (arb(float(ans))>x if up else arb(float(ans))<x):raise ArithmeticError('outward conversion')
    return float(ans)


def frac(x):return arb(x.numerator)/x.denominator


def outer(a,b):
    u,v=sorted((a,b))
    return frac((u+v)/2)+arb(0,frac((v-u)/2).upper())


def inverse3(M):
    a,b,c=M[0];_,d,e=M[1];_,_,f=M[2]
    C=np.array([[d*f-e*e,c*e-b*f,b*e-c*d],[c*e-b*f,a*f-c*c,b*c-a*e],[b*e-c*d,b*c-a*e,a*d-b*b]],object)
    det=M[0]@C[0]
    if not det>0:raise ArithmeticError('post-affine determinant')
    return C/det


def state(P0,P1):
    eye=np.eye(3,dtype=int)
    M=np.array([[outer(i,j) for i,j in zip(a,b)] for a,b in zip(P0,P1)],object)
    D=M-eye;inv=inverse3(M)-eye;L=affine.directed_cholesky(M).T
    v,w=np.linalg.eigh(np.array([[float(x.mid()) for x in row] for row in D]))
    W=np.array([[arb(float(x)) for x in row] for row in w],object)
    diag=np.diag([arb(float(x)) for x in v]);err=D-W@diag@W.T;orth=W.T@W-eye
    norm=lambda B:sum((abs(x) for x in B.flat),arb(0)).upper()
    o=norm(orth)
    if not o<1:raise ArithmeticError('singular approximate eigenframe')
    # Bound its distance from its exactly orthogonal polar factor before applying Weyl.
    dist=o/(1+(1-o).sqrt());rr=norm(err)+(2+dist)*dist*norm(diag)
    lo=[1+arb(float(x))-rr for x in v];hi=[1+arb(float(x))+rr for x in v]
    if not lo[0]>0:raise ArithmeticError('post-affine eigenvalues')
    return L,D,inv,(lo[0]*lo[1]).sqrt(),(hi[1]*hi[2]).sqrt(),hi[-1].sqrt()


def main():
    ctx.prec=190;prev=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda name:json.loads((prev/name).read_text())
    bind=read('bound_complete_physical_parent.json');s=read(selected.REPORT);src=read(init.OUT);proof=read(init.REPORT)['endpoint']
    if bind['run']!=selected.ID or bind['sha256']!=selected.ZIP or not s['finished'] or s['selected'] is None or not src['finished']:
        raise ArithmeticError('an accepted post-affinity and its complete original area table are required')
    model,view=init.portable.load(prev/init.PAR);K,ts=model.K,model.ts
    if init.prior.step.fit.digest(K)!=src['world'] or src['world']!=init.CHANGED:raise ArithmeticError('physical world mismatch')
    with np.load(prev/selected.COEFFICIENTS) as z:
        ticks=z['coefficients'].copy();times=z['knots'].copy();den=int(z['denominator']);DI=z['atom_deltas_times_sixteen'].copy()
        if str(z['source'])!=src['world'] or str(z['target'])!=view['reference_sha']:raise ArithmeticError('wrong field')
    if ticks[0].any() or not np.all(np.isin(times,ts)) or times[0]!=ts[0] or times[-1]!=ts[-1]:raise ArithmeticError('matrix breaks')
    mats=np.einsum('ta,aij->tij',ticks,DI)+16*den*np.eye(3,dtype=np.int64)
    def at(t):
        k=min(len(times)-2,max(0,int(np.searchsorted(times,t,side='right'))-1))
        a,b=map(lambda y:Fraction(float(y)),times[k:k+2]);v=(Fraction(float(t))-a)/(b-a)
        return ((1-v)*mats[k].astype(object)+v*mats[k+1].astype(object))/(16*den)
    mm=[at(t) for t in ts]
    groups=src['groups'];ids=[j for row in groups for j in range(row['first'],row['stop'])]
    if ids!=list(range(len(ts)-1)):raise ArithmeticError('original time partition')
    line=lambda x:' '.join(format(signed_float(f,up),'.17g') for f in x.flat for up in (False,True))
    tree=proof['diameter_tree'];raw=arb(proof['raw_diameter'])
    rawlo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    if not 0<rawlo<=raw:raise ArithmeticError('true raw initial chord')
    rec=s[selected.ROWS][s['selected']]
    result=dict(world=src['world'],selected=s['selected'],marks=rec['marks'],comparison={k:rec[k] for k in ('true_sides','error','independent_error') if k in rec},
                spans=rec.get('independent_all_knot_period_ranges',rec.get('actual_period_ranges')),groups=[],finished=False)
    save=lambda:affine.fit.report(o,OUT,result)
    save();Path('world-affine-cover.cpp').write_text(kernel.source())
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','world-affine-cover.cpp','-o','world-affine-cover'],check=True)
    original_closed=read('last_continuous_normal_cells_of_the_two_world_quarter_step_torus.json')
    if original_closed['world']!=src['world'] or not original_closed['all_332_proved']:raise ArithmeticError('missing complete original tube')
    scalar=lambda P:all(P[i,j]==(P[0,0] if i==j else 0) for i in range(3) for j in range(3))
    for group in groups:
        a,b=group['first'],group['stop'];prefix='all-knot-%03d-%03d-'%(a,b)
        use=[k for k in range(b-a) if not (scalar(mm[a+k]) and scalar(mm[a+k+1]))]
        if not use:
            result['groups'].append(dict(first=a,stop=b,focal=0,pair=0,identical=b-a));save();continue
        with np.load(prev/(prefix+'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')) as z:
            dn,dd=map(int,z['raw_cap']);low=z['lower'];high=z['upper'];bs=z['b_boxes'];wm=z['wmin']
            if len(low)!=b-a or not arb(dn)/dd>raw:raise ArithmeticError('slab data')
            inputs=[]
            for k in use:
                L,D,J,amin,amax,lip=state(mm[a+k],mm[a+k+1]);lower=arb(int(low[k]))/amax.sqrt()
                tick=int(float(lower.lower()))-2;pathr=rawlo*2**32*amin.sqrt()/(10*int(high[k]))
                if not 0<arb(tick)<lower or not pathr>0:raise ArithmeticError('area or path radius')
                inputs.append(' '.join([str(k),str(tick),*map(str,bs[k]),format(float(wm[k]),'.17g'),
                    line(L),line(D),line(J),format(signed_float(pathr,False),'.17g'),format(signed_float(lip,True),'.17g')]))
        Path('chosen-full-step-slabs.txt').write_text('\n'.join(inputs)+'\n')
        rawfile=o/'world-time-spline-sites.bin';(K[a:b+1].astype('<f8')/affine.reg.DEN).tofile(rawfile)
        try:subprocess.run(['./world-affine-cover',str(dn),str(dd)],check=True)
        finally:rawfile.unlink(missing_ok=True)
        counts=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',ndmin=2,dtype=np.int64)
        if not np.array_equal(counts[:,0],use):raise ArithmeticError('incomplete world coverage')
        for name in ('continuous-new-full-step-slab-counts.txt','remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt'):
            (o/name).replace(o/(prefix+name))
        row=dict(first=a,stop=b,identical=b-a-len(use),counts=counts.sum(axis=0).tolist(),focal=int(counts[:,5].sum()),pair=int(counts[:,-1].sum()))
        result['groups'].append(row);save();print('complete area-normalized affine torus interval group',row,flush=True)
    result.update(finished=True,all_332_certified=all(k['focal']==0 and k['pair']==0 for k in result['groups']))
    save();print('complete normal cover of the actually attained area-normalized affine torus',result,flush=True)


if __name__=='__main__':main()
