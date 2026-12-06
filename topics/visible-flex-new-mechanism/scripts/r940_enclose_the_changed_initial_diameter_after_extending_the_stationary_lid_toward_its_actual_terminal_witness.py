"""Reprice only the directional diameter term on the old certified partition."""
import hashlib
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_certify_a_thinner_eccentric_lid_with_a_wider_actual_core_and_keep_the_original_motion_witnesses import rat,box,root,finite,upper


def main(cfg,parent,out):
    ctx.prec=120;out=Path(out);out.mkdir(parents=True,exist_ok=True)
    content=Path(parent).read_bytes()
    assert hashlib.sha256(content).hexdigest()==cfg['member_sha256']
    with np.load(parent,allow_pickle=False) as original:
        assert not len(original['unresolved']);previous=original['passed']
    c={k:rat(v) for k,v in cfg['geometry'].items()}
    q,r,H,ell,rs,tau,e,cc,sm=(c[k] for k in ('q','r','H','top_radius','roll','ramp','cylinder','eccentricity','smoothing'))
    limit=c['diameter_cap'];change=cc-c['old_eccentricity']
    assert change>0
    static=root((2*(ell+tau+sm)+cc)**2+(e+2*tau)**2)+2*rs
    def genuine(row):
        i,dp,j,dv=row;p=q*box(i,dp);v=2*box(j,dv)-1;p2=p*p
        C=p*p2/3;x=p-C;A=p+C;sn=root((1-v)/2);vals=[static]
        for order in (-1,0):
            h=-order*r*2*p/(1+p2);z=p2*v+order*r*(1-p2)/(1+p2)
            rho2=(h+x*v)**2+A*A*(1-v*v).max(arb(0))
            yy=(p-h+C*(1+2*v))*sn
            shifted=root(rho2+cc*cc+2*cc*abs(yy))
            vals.append(rs+abs(order)*r+root((ell+sm+tau+shifted)**2+(H+z+rs+e+2*tau)**2))
        if not all(finite(x) for x in vals):raise ArithmeticError('Nonfinite new directional enclosure')
        # All quantities in the initial diameter formula except the static
        # width and these two cross terms have precisely their original bound.
        return max(upper(x) for x in vals)
    good=[];todo=[];test=0;left=[]
    for i,dp,j,dv,D,_clear in previous:
        row=tuple(map(int,(i,dp,j,dv)))
        oldbound=arb(float(D))
        if oldbound+change<limit:good.append([*row,upper(oldbound+change),'old-lipschitz'])
        else:todo.append((row,float(D)))
    init=len(todo)
    while todo:
        row,oldbound=todo.pop();test+=1;v=max(oldbound,genuine(row))
        if arb(v)<limit:good.append([*row,v,'new-interval']);continue
        i,dp,j,dv=row
        if max(dp,dv)>=26 or test>=600000:left.append([*row,v]);continue
        if dp<=dv:
            todo.extend([((2*i,dp+1,j,dv),oldbound),((2*i+1,dp+1,j,dv),oldbound)])
        else:
            todo.extend([((i,dp,2*j,dv+1),oldbound),((i,dp,2*j+1,dv+1),oldbound)])
    area=lambda rows:sum((Q(1,1<<(r[1]+r[3])) for r in rows),Q(0))
    assert area(good)+area(left)==1
    g=cfg['geometry'];v=lambda k:Q(str(g[k]));q0=v('marked_radius');r0=v('r')
    X=q0-q0**3/3+2*r0*q0/(1+q0*q0);Z=v('H')+q0*q0-r0*(1-q0*q0)/(1+q0*q0)
    centers2=(X+v('top_radius')+v('eccentricity'))**2+(Z+r0)**2
    term=Q(str(cfg['terminal_diameter_lower']))
    assert centers2>(term-2*r0)**2 and term>2*r0
    full=v('diameter_cap')+4*(v('R')-r0)
    assert full<10*r0 and 3*full/10<2*q0*q0
    result=dict(inherited=len(previous),repriced_parent_cells=init,tested=test,passed=len(good),unresolved=len(left),
                certified_area=str(area(good)),remaining_area=str(area(left)),
                hard_upper=max(x[4] for x in good),full_budget=str(full),terminal_lower=str(term),
                unmarked_quotient_lower=str((term-full)/2),terminal_squared_margin=str(centers2-(term-2*r0)**2),
                parent=cfg['member_sha256'])
    (out/'all-diameter-rectangles.json').write_text(json.dumps(dict(summary=result,passed=good,unresolved=left),separators=(',',':'),allow_nan=False))
    print('DIRECTIONAL_DIAMETER',json.dumps(result),flush=True)
    print('DIRECTIONAL_MEMBER_SHA',hashlib.sha256((out/'all-diameter-rectangles.json').read_bytes()).hexdigest())


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2],sys.argv[3])
