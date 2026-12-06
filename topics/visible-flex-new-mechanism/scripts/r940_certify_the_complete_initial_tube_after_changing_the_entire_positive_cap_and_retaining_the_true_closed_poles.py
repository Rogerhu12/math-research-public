"""Whole meridian of a changed positive shoulder, original quintic and genuine ellipsoidal poles."""
import json
import sys
from pathlib import Path
from flint import arb,ctx
import r939_certify_the_complete_initial_normal_tubes_and_second_harmonic_closure_of_four_short_ellipsoidal_cap_spheres as core


def horner(c,x):
    v=arb(0)
    for k in c[::-1]:v=v*x+k
    return v


def run(cfg,out):
    ctx.prec=160;out.mkdir(exist_ok=True,parents=True);items=[]
    for p in cfg['shapes']:
        tau,lam,x,bulge,skew=map(core.binary,[p[k] for k in ('tau','aspect','seam','bulge','skew')])
        old=core.Reference(tau,lam,x,core.binary(cfg['width']))
        # Core's conservative ellipsoid diameter is not used for the altered cap.
        l=old.v;end=old.zc+core.binary(.68)*old.H;scale=end-l
        base=[arb(0),arb(0),arb(0),arb(16)/3,-arb(16),arb(16),-arb(16)/3]
        c=[arb(0)]*8
        for k,v in enumerate(base):c[k]+=v*(1-skew);c[k+1]+=v*(2*skew)
        C=[c]
        for i in (1,2):C.append([j*z for j,z in enumerate(C[-1]) if j])
        waistK=max(tau.upper(),(1/tau).upper())
        K=waistK
        maxnorm=((tau*old.base)**2+old.z**2).sqrt().upper()
        minrho=old.c[0][0].lower()
        def visit(row,lo,hi,n):
            nonlocal K,maxnorm,minrho
            if n>0:
                sides=[old.split(q) for q in row];mid=(lo+hi)/2
                left,right=zip(*sides);visit(left,lo,mid,n-1);visit(right,mid,hi,n-1);return
            R=min(x.lower() for x in row[0]).union(max(x.upper() for x in row[0]))
            v=min(x.lower() for x in row[1]).union(max(x.upper() for x in row[1]))/old.L
            d=max(abs(x).upper() for x in row[2])/old.L**2
            den=(1+abs(v).lower()**2).sqrt()
            K=max(K,(1/(R.lower()*den)).upper(),(d/den**3).upper())
            minrho=min(minrho,R.lower());maxnorm=max(maxnorm,(hi**2+R.upper()**2).sqrt().upper())
        visit(old.c[:3],old.z,old.v,cfg['core_depth'])
        startK=K;startD=2*maxnorm
        B=[arb(0)]*3;D=[arb(0)]*3
        # Evaluate the bulge and both derivatives in a centered Taylor form on each
        # individual interval to avoid dependency blow-up from the endpoint zeros.
        derivs=[c]
        for i in range(7):derivs.append([j*z for j,z in enumerate(derivs[-1]) if j])
        from math import factorial
        N=cfg['meridian_intervals']
        for j in range(N):
            a=arb(j)/N;b=arb(j+1)/N;t=a.union(b);m=(a+b)/2;dt=t-m
            vals=[]
            for k in range(3):
                f=[horner(derivs[k+i],m)/factorial(i) for i in range(8-k)]
                vals.append(horner(f,dt)*bulge*scale**(2-k))
            z=l+scale*t
            ca=(z-old.zc)/old.H
            sr=(1-ca**2).sqrt()
            R=old.S*sr+vals[0];v=-ca/(lam*sr)+vals[1];d=-1/(old.S*lam**2*sr**3)+vals[2]
            q=(1+abs(v).lower()**2).sqrt()
            K=max(K,(1/(R.lower()*q)).upper(),(abs(d).upper()/q**3).upper())
            minrho=min(minrho,R.lower());maxnorm=max(maxnorm,(z.upper()**2+R.upper()**2).sqrt().upper())
        shoulderK=K
        # The remaining genuine cap has cosine in [.68,1]. A subdivided quadratic
        # norm bound handles endpoints and an interior farthest point uniformly.
        cb=core.binary(.68)
        for j in range(128):
            a=cb+(1-cb)*j/128;b=cb+(1-cb)*(j+1)/128
            mx=(old.S**2*(1-a*a)+(old.zc+old.H*b)**2).sqrt().upper()
            maxnorm=max(maxnorm,mx)
        K=max(K,(lam/old.S).upper(),(1/(lam**2*old.S)).upper())
        D=2*maxnorm;r=(1/K).lower()
        record=dict(params=p,intervals=N,positive_min_core_and_changed_segment=str(minrho),
                    curvature_to_splice_end=str(startK),diameter_to_splice_end=str(startD),
                    curvature_through_changed_segment=str(shoulderK),whole_curvature=str(K),
                    complete_D_upper=str(D),complete_reach_lower=str(r),excess=str((r-D/10).lower()),
                    passes=bool(minrho>0 and 10*r>D))
        items.append(record);(out/'continuation.json').write_text(json.dumps(items,indent=2)+'\n')
        print('DIRECTED_CHANGED_CAP_WHOLE_INITIAL_GEOMETRY',json.dumps(record),flush=True)
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
