"""Enclose only the actual finalized signed_3 cap, both physical belt widths.

Every bound uses the published 112-bit outward interval flow. One set of
columns serves the two widths, the compact-shoulder exterior and the mixed
Codazzi window. The original zero-control certificates are not recomputed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np

from r938_rigorous_normal_tube_on_the_actual_inverse_materials import (
    Canonical, F, I, S, P, ONE, ZERO, SUPPORTS, flow, iv, polyval
)


RECEIPT='7792413fdebdd140ae59700037e09c299c74bd59092854aececf48df11754d13'
CHECKPOINT='e957ae63ca10a249e990077b90d84eeaba0c933954ef5b7fab484a153a78373f'
WIDTHS=(F(47,400),F(1,200))


def checksum(raw):
    return hashlib.sha256(raw).hexdigest()


def reading(x):
    return dict(dyadic=x.dump(),approx=[x.l/S,x.h/S])


def spanmax(x,y):
    return I(max(x.l,y.l),max(x.h,y.h))


def compute(profile,n):
    start=profile.pieces[1][0]
    shoulder=profile.pieces[1][1]
    cut=start+(shoulder-start)/5
    edges=sorted(set(profile.edges+[cut]))
    init=(ONE,ZERO,ZERO,ONE)
    cells=[]
    def step(a,b,z):
        try:
            end,whole,q=flow(profile,a,b,z)
        except OverflowError:
            mid=(a+b)/2
            return step(mid,b,step(a,mid,z))
        cells.append((a,b,end,whole,q))
        return end
    state=init
    for a,b in zip(edges[:-1],edges[1:]):
        for j in range(n):
            state=step(a+(b-a)*j/n,a+(b-a)*(j+1)/n,state)
    y,v,u,_=state
    d=y.square()-v.square()
    if y.l<=0 or d.l<=0:
        return dict(status='tail not enclosed',n=n,D0=reading(d))
    chi=d.root()
    b2=spanmax(ONE,d);external_b2=b2
    r2={};external_r2={};witness_curv=('belt or sphere',b2.l)
    witness_external=('belt or sphere',b2.l)
    for h in WIDTHS:
        rad=spanmax(ONE+iv(h).square(),(iv(h)+chi*u/y+(ONE-v/y)/chi).square())
        r2[h]=rad;external_r2[h]=rad
    duration=ZERO;variation=ZERO;p_lo=S;p_hi=S;at_cut=None
    for a,b,end,z,q in cells:
        Y,V,U,_=z
        if Y.l<=0:return dict(status='core positivity not enclosed',n=n)
        p=ONE/Y
        if start<=a and b<=cut:
            duration+=iv(b-a)*(d+V.square()).root()/Y.square()
            variation+=iv(b-a)*I(0,V.absmax())/Y.square()
            p_lo=min(p_lo,p.l);p_hi=max(p_hi,p.h)
        qe=polyval(profile.local(a,b),ONE)
        for state_i,qi,location in ((z,q,'cell'),(end,qe,'endpoint')):
            Y,V,U,_=state_i;den=d+V.square();Y2=Y.square()
            kc=d*Y2/den
            kn=d*qi.square()*Y2*Y2*Y2/(den*den*den)
            bound=spanmax(kc,kn)
            label=[str(a),str(b),location,'circumferential' if kc.l>=kn.l else 'meridional']
            if bound.l>witness_curv[1]:witness_curv=(label,bound.l)
            b2=spanmax(b2,bound)
            exterior=(b<=start or a>=shoulder or (location=='endpoint' and b==shoulder))
            if exterior:
                external_b2=spanmax(external_b2,bound)
                if bound.l>witness_external[1]:witness_external=(label,bound.l)
            if b==cut and location=='endpoint':
                at_cut=(d*qi*Y2*Y/(5*den.square()),qi)
            for h in WIDTHS:
                rad=ONE/Y2+(iv(h)+chi*U/Y).square()
                r2[h]=spanmax(r2[h],rad)
                if exterior:external_r2[h]=spanmax(external_r2[h],rad)
    left,q_end=at_cut
    pmin=I(p_lo,p_lo);pmax=I(p_hi,p_hi)
    xi=pmax*duration.square()/(2*pmin.square())
    right=iv(F('.040625'))+5*variation+20*xi/iv(F('.60')).square()
    rows=[]
    for h in WIDTHS:
        D2=4*r2[h];E2=4*external_r2[h]
        prod=D2*b2;outprod=E2*external_b2
        good=prod.h<100*S;fails=prod.l>100*S
        rows.append(dict(halfwidth=str(h),D=reading(D2.root()),abs_principal_max=reading(b2.root()),
            curvature_times_D_over_ten=reading(prod.root()/10),
            initial_closed_tube_strict=good,initial_curvature_excludes_target_tube=fails,
            conditional_macro_above_point_three=bool(iv(F('.718175')).l>(iv(F(3,10))*D2.root()).h),
            outside_shoulder_D_lower=reading(E2.root()),outside_shoulder_curvature=reading(external_b2.root()),
            exterior_curvature_D_over_ten=reading(outprod.root()/10),
            full_transfer_fixed_exterior_already_precludes_tube=bool(outprod.l>100*S)))
    return dict(status='directed enclosures',n=n,actual_cells=len(cells),dyadic_shift=P,
        D0=reading(d),chi=reading(chi),whole_curvature_lower_witness=witness_curv[0],
        exterior_curvature_lower_witness=witness_external[0],geometries=rows,
        weak_window=dict(canonical_start=str(start),canonical_end=str(cut),q_end=reading(q_end),
            actual_arclength=reading(duration),radius_variation_upper=reading(variation),
            Xi_upper=reading(xi),true_pK_over_5=reading(left),terminal_window_rhs_upper=reading(right),
            excludes_original_marked_planar_belt_on_a_target_thick_continuous_path=bool(q_end.l>0 and left.l>right.h)))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary',required=True);ap.add_argument('--state-dir',required=True)
    ap.add_argument('--output',required=True)
    args=ap.parse_args();raw=Path(args.summary).read_bytes()
    if checksum(raw)!=RECEIPT:raise ValueError('wrong signed receipt')
    branch,=[r for r in json.loads(raw)['branches'] if r['name']=='2336']
    meta=branch['checkpoint'];file=Path(args.state_dir)/'signed_3.npz'
    if (branch['status']!='complete' or meta['name']!=file.name or meta['sha256']!=CHECKPOINT
            or checksum(file.read_bytes())!=CHECKPOINT):
        raise ValueError('different signed material state')
    with np.load(file,allow_pickle=False) as f:
        for key,data in (('parameters',branch['parameters']),('controls',branch['fixed_controls']),('supports',SUPPORTS)):
            if not np.array_equal(f[key],np.asarray(data)):raise ValueError(key+' mismatch')
    profile=Canonical(branch['parameters'],branch['fixed_controls'])
    dest=Path(args.output);dest.parent.mkdir(parents=True,exist_ok=True)
    clock=time.perf_counter_ns()
    out=dict(status='entered',source_sha256=checksum(Path(__file__).read_bytes()),signed_summary=RECEIPT,
        checkpoint=meta,parameter_hex=[float(x).hex() for x in branch['parameters']],
        control_hex=[float(x).hex() for x in branch['fixed_controls']],levels=[])
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-clock
        tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(out,allow_nan=False)+'\n');tmp.replace(dest)
    save()
    for n in (32,64,128):
        level=compute(profile,n);out['levels'].append(level);save()
        if level['status']=='directed enclosures' and n>=64:
            rows=level['geometries']
            decided=all(r['initial_closed_tube_strict'] or r['initial_curvature_excludes_target_tube'] for r in rows)
            exterior_clear=all((int(r['exterior_curvature_D_over_ten']['dyadic'][0])>S or
                int(r['exterior_curvature_D_over_ten']['dyadic'][1])<S) for r in rows)
            ww=level['weak_window']
            separated=(int(ww['true_pK_over_5']['dyadic'][0])>int(ww['terminal_window_rhs_upper']['dyadic'][1]) or
                       int(ww['true_pK_over_5']['dyadic'][1])<int(ww['terminal_window_rhs_upper']['dyadic'][0]))
            if decided and exterior_clear and separated:break
    out['status']='returned directed levels';save()


if __name__=='__main__':
    main()
