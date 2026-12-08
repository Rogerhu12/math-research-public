"""Price the actual two-foot density on angular rectangles against the original signed centers."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import material_terminal_actual_field_phase as previous
from material_terminal_actual_field_phase import (
    ARAD, COEFF_ORDER, IDX, N, PI, RI, T, UP, Ball, I, clip, digest, ex, fit, frow,
    grow, inverse_grid, location, lpol, mesh, only, radial_file, shape_fields, sqrtpos, sq, zvar,
)


def spatial_coefficients(l,r,state,calibration,offset,radius,scale):
    f,ts,B,bc,cg,mt,cm,_=state
    i,ib,im=[location(m,l) for m in (ts,bc,cm)]
    if r>min(ts[i+1],bc[ib+1],cm[im+1]):raise ValueError('crossed a coefficient model')
    U=shape_fields(f,i,ts,l,r)
    u=frow(U,IDX,offset,radius);ux=1+frow(U*(1j*np.arange(257)),IDX,offset,radius)
    ux=clip(ux,.542227,5.254634)
    g=T+offset+u.c;nearest=np.rint(g*N/(2*PI)).astype(int)
    d0=abs(g-nearest*(2*PI/N))+u.r+radius
    H0=Ball(calibration[nearest%N],.184295*d0*UP+4e-11)
    # The independent true real density theorem already includes both
    # root motions and both exact conjugacies at the locked field.
    weight=sq(H0*ux)*scale*(3/PI)
    raw=B.data(ib);child=B.rows[ib][0];xb=zvar(l,r,bc[ib],bc[ib+1])
    def get(ch,odd=False,ang=False):
        c=fit(raw[:,ch],xb)
        if odd:c=c*(-1j)
        if ang:c=c*(3j*COEFF_ORDER)
        err=(8.63*child[2+ch]+2e-16)*(2124 if ang else 1)+1e-14
        return frow(c,IDX,offset,radius,err)
    Z=clip(get(4),-1.30,-.37);Jb=-Z*Z*Z
    Cb=clip(get(0)/Jb,-7.63,-.399);Mb=clip(-get(1,True)/Jb,-1.54,1.54);Xb=get(2)/Jb
    Zt=get(4,ang=True)/(Z*Z*Z);Tp=-get(6)/Jb
    den=clip(sq(Cb)+sq(Mb),.399**2,61.)
    p=clip(grow((Cb*Tp+Mb*Zt)/den,4e-7),-2.65,2.65)
    a=clip(grow((-Mb*Tp+Cb*Zt)/den,4e-7),-.91,.91)
    W=clip(grow(sq(Z.recip()),1e-5),.609,7.11)
    C=clip(grow(Cb,3e-6),-7.63,-.399);M=clip(grow(Mb,3e-6),-1.54,1.54)
    X=grow(Xb,.0002)
    x=zvar(l,r,cm[im],cm[im+1]);row=mt[im];rem=row['remainder']
    w=ex(grow(lpol(np.asarray(row['lw']),x),rem[2]+5e-12))
    met_u=grow(lpol(np.asarray(row['u']),x),rem[0]+1e-8)
    shell=l<ts[-1]-1/1024 and r>ts[-1]-31/2048
    k=grow(lpol(np.asarray(row['k']),x),rem[1]+1.3541e-8+(1.70e-7 if shell else 0))
    n=sqrtpos(-k);iw=w.recip();t=n*W.sqrt()*iw;speed=(-M+t)/C
    bp=weight*(-speed*met_u-t*p/W)*sq(iw)/C
    ba=weight*(-met_u*X/C-t*speed*p/W)*sq(iw)/C
    bv=weight*t/(W*C)
    return bp,ba,bv

def measure(options):
    charts,clock,bank,bank_clock,cg,metric,metric_clock,grid=mesh(options.inputs)
    knots=radial_file(only(options.inputs,'penalties.bin'))
    nodes=np.r_[knots[:,0],knots[-1,1]]
    label_bytes=options.label.read_bytes()
    key=hashlib.sha1(b'blob '+str(len(label_bytes)).encode()+b'\0'+label_bytes).hexdigest()
    if key!='d0db2a1c37be000451ba94a42602060570dc381b':
        raise ValueError('different northern calibration')
    label=json.loads(label_bytes)['phase']['physicalOutputLabel']
    reference=1+inverse_grid(np.r_[0.,1.5*np.arange(1,77)*label])
    chart={k:charts[k] for k in ('p','l','r')}
    state=chart,clock,bank,bank_clock,cg,metric,metric_clock,grid
    a=np.searchsorted(nodes,clock[0])-1
    b=np.searchsorted(nodes,clock[-1])
    if (a,b)!=(1216,3160):
        raise ValueError('turn clock changed')
    first=a+options.part*(b-a)//4
    end=a+(options.part+1)*(b-a)//4
    old=I(.966,1.034)
    # Both numbers widen the exact Q160 certificate for representation as binary64.
    actual=I(.98627999999999,1.01392000000001)
    subdivisions=4
    radius=PI/(N*subdivisions)+4e-13
    offsets=[((2*k+1)/subdivisions-1)*PI/N for k in range(subdivisions)]
    wp=only(options.weights,'installed-weights.npz')
    with np.load(wp,allow_pickle=False) as tape:
        if not np.array_equal(tape['nodes'],nodes) or tape['principal'].shape!=(4119,3):
            raise ValueError('installed energy uses a different clock')
        coefficient=tape['principal'][first:end]
        if float(tape['comparisonFactor'])!=34 or float(tape['reserve'])!=4.79154174e-10:
            raise ValueError('different common type comparison')
        rho=float(tape['reserve'])
        weight=(coefficient/34+rho)*(1-2e-12)
        old_ledger=tape['actualPhaseSquared'][first:end]
    if not np.all(np.isfinite(weight)) or min(weight.flat)<=0:
        raise ValueError('invalid common weight')
    old_cost=np.zeros((end-first,3))
    refined=np.zeros_like(old_cost)
    segments=0
    for i in range(first,end):
        l,r=nodes[i:i+2]
        breaks=np.r_[l,grid[(grid>l)&(grid<r)],r]
        for left,right in zip(breaks[:-1],breaks[1:]):
            if not grid[0]<=left<right<=grid[-1]:
                continue
            coarse=spatial_coefficients(left,right,state,reference,RI,ARAD,old)
            mid=np.stack([v.c for v in coarse])
            orig=np.stack([v.r for v in coarse])
            if segments%499==0:
                rP,rV,_=previous.coefficients(left,right,state,reference)
                p,v,_=previous.projected(*coarse)
                if not np.array_equal(rP.c,p.c) or not np.array_equal(rV.c,v.c):
                    raise ArithmeticError('signed reference centers changed')
            length=Ball(right)-left
            old_cost[i-first]+=length.mag()*np.mean(orig**2,axis=1)
            actual_square=np.zeros(3)
            center=left+(right-left)/2
            times=((left,center),(center,right)) if left<center<right else ((left,right),)
            for lo,hi in times:
                dt=(Ball(hi)-lo).mag()
                for offset in offsets:
                    rows=spatial_coefficients(lo,hi,state,reference,offset,radius,actual)
                    fees=np.stack([(v-mid[q]).mag() for q,v in enumerate(rows)])
                    actual_square+=dt*np.mean(fees**2,axis=1)/subdivisions
            refined[i-first]+=np.minimum(actual_square,length.mag()*np.mean(orig**2,axis=1))
            segments+=1
        if i in (1216,3159):
            # The actual intervals excluded by the root enclosure are unchanged.
            lam=36.0
            root=np.array([lam*(3.87*.52+.000052*2.65/.609)*1.12**2/.399,
                           lam*(.52*9/.399+.000052*3.87*2.65/.609)*1.12**2/.399,
                           lam*.000052/(.609*.399)])
            old_cost[i-first]+=1.31e-11*root**2
            refined[i-first]+=1.31e-11*root**2
    refined=refined*UP+1e-130
    old_cost=old_cost*UP+1e-130
    if not np.all(np.isfinite(refined)) or np.any(refined<0):
        raise ArithmeticError('nonfinite phase comparison')
    options.out.mkdir(exist_ok=True,parents=True)
    # Original signed Fourier centers and the radial polynomial complement stay fixed.
    # Either complete physical enclosure may be used separately on each component.
    if np.any(abs(old_cost-old_ledger)>3e-8*np.maximum(old_ledger,1e-80)+1e-123):
        raise ArithmeticError('original phase cost verification failed')
    refined=np.minimum(refined,old_ledger)
    total=float(np.sum(refined/weight)*UP+1e-125)
    target=options.out/'recentered-phase-squares.npz'
    np.savez_compressed(target,first=first,end=end,nodes=nodes[first:end+1],coefficientL2Squared=refined,
                        previousSquared=old_cost)
    print('TRUE_LOCKED_PHASE_SQUARES',json.dumps(dict(first=int(first),end=int(end),segments=segments,
          weightTape=digest(wp),rho=rho,weightedSquare=total,oldSums=old_cost.sum(axis=0).tolist(),newSums=(refined.sum(axis=0)*UP).tolist(),sha=digest(target))),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for arg in ('inputs','label','weights','out'):
        parser.add_argument('--'+arg,type=Path,required=True)
    parser.add_argument('--part',type=int,choices=range(4),required=True)
    measure(parser.parse_args())
