"""Transfer stored energy trials to periodic integer Bernstein controls and test a full phase interpolant."""
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial import Legendre
from scipy.optimize import brentq

import high_order as HO
import parameters

P=7
DEN=2**44


def lagrange_grid_to_bernstein(ids,field,B):
    inv=np.linalg.inv(B)
    elt=field[ids].reshape(len(ids),P+1,P+1,2)
    controls=np.einsum('ij,ejkc,lk->eilc',inv,elt,inv)
    rounded=np.rint(DEN*controls).astype(np.int64).reshape(len(ids),-1,2)
    num=len(field)
    global_controls=np.zeros((num,2),dtype=np.int64)
    # Rounding can differ by one integer on an identified edge. Assign its
    # single periodic value to both elements before evaluating any trial.
    global_controls[ids.ravel()]=rounded.reshape(-1,2)
    mismatch=np.max(np.abs(rounded-global_controls[ids]))
    if mismatch>1000:
        raise ArithmeticError(('incompatible periodic trace',int(mismatch)))
    return global_controls,int(mismatch)


def nodal_values(ids,ctrl,B):
    local=ctrl[ids].reshape(len(ids),P+1,P+1,2)/DEN
    nodal=np.einsum('ij,ejkc,lk->eilc',B,local,B)
    field=np.zeros((len(ctrl),2))
    field[ids.reshape(-1)]=nodal.reshape(-1,2)
    return field


def actual_field(B,t,target):
    a=HO.F.BaseArea(t*HO.S.BETA,1024)
    scale=HO.S.L/a.P
    half=target/(2*scale**2)-a.bend(B)
    side=brentq(lambda s:a.side(s)-half,.31,.54,xtol=1e-14)
    return HO.HighOrderEnergy(B,side,t*HO.S.BETA,P,1)


def main():
    parameters.report()
    out=Path('result')
    source=np.load('retained.npz',allow_pickle=False)
    q=(np.r_[-1.,Legendre.basis(P).deriv().roots(),1.]+1)/2
    B=np.stack([math.comb(P,j)*q**j*(1-q)**(P-j) for j in range(P+1)],axis=-1)
    a0=HO.F.BaseArea(0.,1024)
    target=2*(a0.side(HO.F.SIDE0)+a0.bend(HO.F.BASE_B))
    ref=actual_field(HO.F.BASE_B,0.,target)
    fields={}
    report={}
    for key in ['base_p7']+[f'p7_t{t:.2f}_B{b:.3f}' for b in (2.106,2.151) for t in (0.,1.)]:
        c,edge=lagrange_grid_to_bernstein(ref.ids,source[key],B)
        field=nodal_values(ref.ids,c,B)
        maxerr=np.max(np.abs(field-source[key]))
        if maxerr>5e-11:raise ArithmeticError(('change in positional values',float(maxerr)))
        fields[key]=c
        report[key]=dict(max_adjustment_integer=edge,reconstructed_maxerr=float(maxerr))
    np.savez_compressed(out/'periodic-integer-degree-seven-Bernstein-trials.npz',den=DEN,p=P,nx=ref.nx,ny=ref.ny,**fields)
    modes=np.empty((0,2),int)
    EH=ref.audit(nodal_values(ref.ids,fields['base_p7'],B),21,modes)[0]
    print('REFERENCE',EH.tolist(),report,flush=True)
    margins=[]
    for radius in (2.106,2.151):
        f0=fields[f'p7_t0.00_B{radius:.3f}']
        f1=fields[f'p7_t1.00_B{radius:.3f}']
        for ii in range(33):
            t=ii/32
            # The trial coefficients themselves are exactly rational at these
            # phases. The element boundaries follow the actual physical pieces.
            field=actual_field(radius,t,target)
            co=(1.-t)*f0+t*f1
            values=nodal_values(field.ids,co,B)
            E=field.audit(values,13,modes)[0]
            orientation=1 if radius<2.14 else 0
            m=1/EH[1-orientation,1-orientation]-E[orientation,orientation]
            difference=None
            if ii in (0,8,16,24,32):
                E_hi=field.audit(values,20,modes)[0]
                difference=float(np.max(abs(E-E_hi)))
                m=1/EH[1-orientation,1-orientation]-E_hi[orientation,orientation]
            margins.append(dict(radius=radius,t=t,positive_margin=float(m),order_agreement=difference))
        print('FIXED_TRIAL_FACE',radius,min(x['positive_margin'] for x in margins if x['radius']==radius),flush=True)
    (out/'fixed-trial-signed-faces.json').write_text(json.dumps(dict(quantized=report,reference=EH.tolist(),faces=margins),indent=2)+'\n')


if __name__=='__main__':main()
