"""Directed two-sign test on the actual n=3,6 annulus; no fitted coefficients."""
import hashlib
import json
import os
from pathlib import Path
from flint import arb,acb,ctx

def evaluate(bits):
    ctx.prec=bits
    Q=lambda n,d=1:arb(n)/d
    om2=(27+18*Q(30).sqrt())/10
    om=om2.sqrt()
    alpha=Q(37,10)-om2
    tau=2
    def slope(radius,n,k):
        lam=n*n-1
        B=tau*(alpha+1+2*lam)/(2*om)
        h=B/(tau+k)
        coeff={0:acb(1)}
        for j in range(tau+k-1,tau-1,-1):
            out={}
            for ell,c in coeff.items():
                for sign in (-1,1):
                    fac=-sign*(acb(0,ell)+h+B/j)/acb(0,2)-Q(2*j+1,2)
                    out[ell+sign]=out.get(ell+sign,acb(0))+c*fac
            coeff=out
        normal=sum(coeff.values(),acb(0)).real
        if normal.contains(0) or not normal.is_finite():raise ValueError("singular normalization")
        rs=radius.log();J=acb(0)
        for ell,v in coeff.items():
            e=1+om*(acb(h,ell)-(alpha+1)/(2*om))
            J+=v*(e-n*n)*((e-1)*rs).exp()
        return J.real/normal
    r0=Q(81,50);r1=Q(41,25)
    J=[slope(r,3,1)+Q(7,20)*slope(r,6,4) for r in (r0,r1)]
    R=(arb.pi()/om).exp();y0=om*r0.log();y1=om*r1.log()
    deriv=alpha+4*om*y0.cos()/y0.sin()
    finite=all(z.is_finite() for z in (J[0],J[1],R,y0,y1,deriv))
    if not finite or not (R>r1 and y0>0 and y1<arb.pi() and J[0]*J[1]<0 and deriv<0):
        raise ArithmeticError("Directed test inconclusive: "+str([J[0],J[1],deriv]))
    return dict(bits=bits,J_left=str(J[0]),J_right=str(J[1]),log_derivative_left=str(deriv),
                R=str(R),y_left=str(y0),y_right=str(y1),both_finite=True)
rows=[evaluate(bits) for bits in (96,160)]
for a in rows:print('DIRECTED_POLAR',a,flush=True)
o=dict(input='tau=2; n,k=(3,1),(6,4); second amplitude 7/20; q=0',interval=['81/50','41/25'],
       identity='J=F_r+F_qq/r; L_f a=0; all mixed angular derivatives vanish at q=0',
       consequence='One genuine initial flat point has negative nonzero det Hess a. No twice time differentiable isometric extension with this first field.',
       rows=rows)
Path(os.environ['GLOBAL_RETURN']).write_text(json.dumps(o,separators=(',',':'))+'\n')
