"""Endpoint and chart bounds from the accepted dyadic normal/label controls of run 47503768811."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx


def a(v):
    q=F(v)
    return arb(q.numerator)/q.denominator


def f(x):return F.from_float(float(x))


def upper(v):
    q=F(int(np.ceil(1e11*float(v.upper())))+1,10**11)
    assert v<a(q)
    return q


def run(out):
    ctx.prec=144
    with np.load('input/movie-0.npz') as z:bound=f(z['pole'])-f(z['inner'])*f(z['S'])
    with np.load('group/accepted-controls.npz') as z:ctrl=z['coefficients']
    nr=17;na=13
    assert ctrl.shape==(4,(nr+3)*na,5)
    q=np.vectorize(f,otypes=[object])(ctrl).reshape(4,nr+3,na,5)
    q=np.concatenate((q,np.full((1,nr+3,na,5),F(0),object)))
    q=q-(q[1]+2*q[2]+q[3])[None]/4
    sizes=[max(upper(sum(a(v)**2 for v in row).sqrt()) for row in q[k,:,:,2:].reshape(-1,3)) for k in (0,-1)]
    knots=[-bound]*4+[-bound+2*bound*F(i,nr) for i in range(1,nr)]+[bound]*4
    den=np.array([knots[i+4]-knots[i+1] for i in range(nr+2)],object)
    old=.35
    rs=max(abs(3*np.diff(q[:,:,:,0],axis=1)/den[None,:,None]).flat)+F(15,8)/f(old)*max(abs(q[:,:,:,0]).flat)
    au=upper(a(na*max(abs(q[:,:,:,1]-np.roll(q[:,:,:,1],1,axis=2)).flat))/(2*arb.pi()))
    if max(rs,au)>=1:raise ArithmeticError('a triangular coordinate derivative is not certified')
    D0=F('7.142619065')+2*sizes[0];D1=F('8.2849839831')-2*sizes[1];mat=F('2.288903163')
    report=dict(endpoint_shape_change_upper=list(map(str,map(a,sizes))),new_radial_derivative=str(a(rs)),
            new_angular_derivative=str(a(au)),new_layer_det_lower=str(a((1-rs)*(1-au))),
            D0_upper=str(a(D0)),D1_lower=str(a(D1)),reach_target='0.716',
            diameter_margin=str(a(F('7.16')-D0)),deltaE_lower=str(a((D1-D0)/2)),
            material_lower=str(a(mat)),material_margin=str(a(mat-F(3,10)*D0)))
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('SPINDLE_NORMAL_STEP_CERTIFICATE',json.dumps(report),flush=True)

if __name__=='__main__':run(Path(sys.argv[2]))
