"""Directed all-angle transfer from the exact wide Goursat disk to the true small lid."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import thin as t
from flint import arb


def error_bounds(prad, v):
    """Upper bounds for the two radial integrals on one complete parameter cell."""
    p = prad.upper()
    cosine = t.root((1+t.root(1-v*v))/2)
    cc = cosine.upper()
    ss = t.root(1-cosine.lower()**2).upper()
    start = (t.rat('.60')/cc).lower()
    if p <= start:
        return arb(0), arb(0)
    step = (p-start)/16
    angle = arb(0)
    displacement = arb(0)
    for i in range(16):
        lo = start+i*step
        hi = lo+step
        ell = t.rat('1.044')*t.pp(hi*cc-t.rat('.60'))
        beta = hi*ss+t.rat('.031')*ell
        xi = (ell/t.rat('.18')).upper()
        if xi >= 1:
            smooth = arb(1)
        elif xi <= 0:
            smooth = arb(0)
        else:
            smooth = 1/(1+(1/xi-1/(1-xi)).exp())
        den = 1-t.rat('1.10')*ell
        assert den > 0
        total = t.rat('.006')*smooth*(t.rat('1.10')*beta/den).exp()/den
        angle += step*4*total/(t.rat('.971')*(1+lo*lo))
        displacement += step*(1+hi*hi)*angle
    return displacement.upper(), angle.upper()


def run(c):
    t.ctx.prec = 128
    c.update(q=.8352,core_gap_floor=.0002,clearance_floor=.0005,diameter_cap=4.6501)
    cover = t.Cover(c)
    z=cover.p
    q=z['q']; rad=z['R']; hole=z['hole']; rs=z['roll']; tau=z['ramp']
    h=z['H']; ell=z['top_radius']; ecc=z['eccentricity']; side=z['cylinder']
    dxlim = t.rat('4.6501')
    todo = [(i,3,j,4) for i in range(8) for j in range(16)]
    keep=[]; left=[]; seen=0
    while todo:
        ip,dp,iv,dv = d = todo.pop()
        seen += 1
        pp = q*t.box(ip,dp); v = 2*t.box(iv,dv)-1
        angle_radius = pp**2
        rr = angle_radius
        small = pp-pp*rr/3; large = pp+pp*rr/3
        sn = t.root((1-v)/2)
        poserr, norerr = error_bounds(pp,v)
        de=[cover.staticD]; gaps=[]; hinges=[]
        for i in [-1,0,1]:
            hh=-i*rad*2*pp/(1+rr)
            rho=t.root((hh+small*v)**2+large**2*t.pp(1-v*v))
            yy=(pp-hh+pp*rr*(1+2*v)/3)*sn
            zz=rr*v+i*rad*(1-rr)/(1+rr)
            err=poserr+abs(i)*rad*norerr
            if i<=0:
                de.append(2*(t.root(rho*rho+zz*zz)+abs(i)*rad+err))
                shifted=t.root(rho*rho+ecc*ecc+2*ecc*abs(yy))
                de.append(rs+abs(i)*rad+err+t.root((ell+z['smoothing']+tau+shifted)**2+(h+zz+rs+side+2*tau)**2))
            for ii,j,k in cover.orders:
                if ii != i:
                    continue
                gaps.extend([t.root(t.pp(hole-rho)**2+t.pp(h+zz-j*rad)**2)-k*rad-err,
                             h+zz+2*rs+side+j*rad-k*rad-err])
            if i==-1:
                ceiling=rs+2*tau+t.root((rs+rad)**2-t.pp(hole-rho-err-tau)**2)
                hinges.append(h+zz-err-ceiling)
        assert all(t.finite(x) for x in de+gaps+hinges)
        if all(x<dxlim for x in de) and all(x>z['clearance_floor'] for x in gaps) and all(x>z['core_gap_floor'] for x in hinges):
            keep.append([*d,max(map(t.upper,de)),min(map(t.lower,gaps)),min(map(t.lower,hinges))])
        elif max(dp,dv)>=24 or seen>150000:
            left.append(d)
        elif dp<=dv:
            todo.extend([(2*ip,dp+1,iv,dv),(2*ip+1,dp+1,iv,dv)])
        else:
            todo.extend([(ip,dp,2*iv,dv+1),(ip,dp,2*iv+1,dv+1)])
    area=lambda rows:sum(Fraction(1,1<<(v[1]+v[3])) for v in rows)
    assert area(keep)+area(left)==1
    out=Path('wide-directed');out.mkdir(exist_ok=True)
    (out/'partition.json').write_text(json.dumps(dict(passed=keep,remaining=left),separators=(',',':')))
    summary=dict(checked=seen,passed=len(keep),remaining=len(left),exact_area=str(area(keep)),
                 diameter=max(v[4] for v in keep),all_six=min(v[5] for v in keep),
                 reflected_floor=min(v[6] for v in keep),cap=q.str(),radius=rad.str())
    (out/'result.json').write_text(json.dumps(summary,indent=2))
    print('TRUE_WIDE_HARD_TRANSFER',json.dumps(summary),flush=True)
    assert not left and area(keep)==1


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()))
