"""Transfer the certified endpoint distances and cap tubes through two finite, specified deformations."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx

def f(x):return F.from_float(float(x))
def ar(x):
    p=F(x)
    return arb(p.numerator)/p.denominator

def norm(v):
    return sum(ar(x)**2 for x in v).sqrt()

def upper(x,den=10**10):
    n=int(np.ceil(float(x.upper())*den))+1
    assert x<ar(F(n,den))
    return F(n,den)

def maximum(xs):
    return max(upper(q) for q in xs)

def box_max(X,coeff):
    nr,na,nt=14,11,5
    assert coeff.shape==(nt-1,(nr+3)*na,5)
    c=np.vectorize(f,otypes=[object])(coeff).reshape(nt-1,nr+3,na,5)
    c=np.concatenate((c,np.full((1,nr+3,na,5),F(0),dtype=object)))
    # Exact value of cubic clamped temporal weights with interior knot 1/2.
    c=c-(c[1]+2*c[2]+c[3])[None]/4
    end=[maximum(norm(v) for v in c[k,:,:,2:].reshape(-1,3)) for k in (0,-1)]
    bound=f(X['pole'])-f(X['S'])*f(X['inner'])
    knots=[-bound]*4+[-bound+F(2*i,nr)*bound for i in range(1,nr)]+[bound]*4
    den=np.array([knots[i+4]-knots[i+1] for i in range(nr+2)],dtype=object)
    s=max(abs(3*np.diff(c[:,:,:,0],axis=1)/den[None,:,None]).flat)+F(15,8)/f(.35)*max(abs(c[:,:,:,0]).flat)
    u=upper(ar(na*max(abs(c[:,:,:,1]-np.roll(c[:,:,:,1],1,axis=2)).flat))/(2*arb.pi()))
    assert max(s,u)<1
    return end, (1-s)*(1-u),s,u

def radius_upper(x,idx,pole):
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:
        q=z['field_0'][0 if idx==0 else -1,0 if idx==0 else -1]
        err=z['error_0']
    # The Fourier tables enclose the true position over every radial cell.
    # All endpoint Bernstein controls are taken before the nonnegative radial blend.
    Q=2**28
    center=np.array([v*Q for v in pole],dtype=object)
    values=[]
    for control in q.reshape(-1,*q.shape[-3:]):
        low=control[0,:,0].astype(object)-center
        r=sum((abs(v)+int(e))**2 for v,e in zip(low,err[0,:,0]))
        b=ar(r).sqrt()/Q
        for a,er in zip(control[1:],err[1:]):
            n=sum((abs(int(v))+int(e))**2 for v,e in zip(a.ravel(),er.ravel()))
            b+=ar(n).sqrt()/Q
        values.append(b)
    p=[list(map(f,x[f'C_{k}'][idx])) for k in (0,1)]
    h=ar(f(x['S'])*f(x['outer']))
    values.extend(norm([x-y for x,y in zip(v,pole)])+h for v in p)
    return maximum(values)

def spindle_shift(alpha,hmin,hmax,S):
    a=ar(alpha);h=ar(hmax);low=ar(min(F(1),hmin));d=(1-h*h*a.sin()**2).sqrt()
    assert d>0 and a/low<arb.pi()/2 and hmin>0
    return ar(S)*((h*a**3/(3*d))**2+((a/low)**3/3)**2+((a/low)**2/2)**2).sqrt()

def local_bound(anchors,coef,t):
    # The maximum of y(1-y^2)^4 on [0,1] is (8/9)^4/3.
    return sum(abs(v)*max(F(0),1-((F(t)-row[0])/f(.43))**2)**4
               *sum(a*a for a in row[4:7])*row[7]*F(1,3)*F(8,9)**4 for v,row in zip(coef,anchors))

def solve(out):
    ctx.prec=148
    X=np.load('input/movie-0.npz')
    with np.load('retained/used-1.npz') as z:end,outer,s,u=box_max(X,z['coefficients'])
    D0=F('7.127096816')+2*end[0];D1=F('8.445166512')-2*end[1]
    polar_mark=F('2.288903163')
    result=dict(registered_474985=dict(xyz_ends=list(map(str,map(ar,end))),chart_slope=list(map(str,map(ar,(s,u)))),
        full_det=str(ar(outer*F('.940193838'))),D0=str(ar(D0)),D1=str(ar(D1)),deltaE=str(ar((D1-D0)/2)),
        material=str(ar(polar_mark))))
    with np.load('new/family-0-controls.npz') as z:
        assert len(z['cut'])==0
        anchors=np.vectorize(f,otypes=[object])(z['anchors']).tolist()
        c=list(map(f,z['coefficients']))
    r=F('.716');S=f(X['S'])
    shift=[F(0),F(0)];cap_move=[];curvs=[]
    body_source=[F('.00030'),F('.00075')]
    # 474956 shifts from the 474946 source are smaller than the above endpoint bounds.
    for side in (0,1):
        rvec=np.array(c[side*12:(side+1)*12],dtype=object).reshape(3,4)
        hmin=F('.9655')+min(F(0),*rvec[:,3]);hmax=F('1.0335')+max(F(0),*rvec[:,3])
        delta_h=max(abs(rvec[:,3]))
        wmax=maximum(norm(v[:3]) for v in rvec)
        cmax=ar(S*f(X['inner'])*wmax)+spindle_shift(f(X['inner']),hmin,hmax,S)*ar(delta_h)
        cap_move.append(upper(cmax))
        corner=[]
        for h in (hmin,hmax):
            for sn in (arb(0),ar(f(X['inner'])).sin()**2):
                k=ar(h/S)*((1-sn)/(1-ar(h)**2*sn)).sqrt()
                corner.extend([k,1/(ar(S)**2*k)])
        curvs.append(maximum(corner))
        for ti,ctrl in enumerate([rvec[0],rvec[-1]]):
            k=0 if ti==0 else -1
            pole=list(map(f,X[f'C_{side}'][k]))
            lever=radius_upper(X,k,pole)+body_source[ti]+end[ti]
            dh=spindle_shift(f(1.16),hmin,hmax,S)*ar(abs(ctrl[3]))
            # Rotate only the capped side; the finite taper remains in [0,1].
            dx=upper(dh+(ar(lever)+dh)*norm(ctrl[:3]))
            shift[ti]=max(shift[ti],dx)
    for i in (0,1):shift[i]+=local_bound(anchors,c[24:],i)
    DD0=D0+2*shift[0];DD1=D1-2*shift[1];cross=F(26405011,16777216)-sum(cap_move)
    report=json.loads(Path('new/summary.json').read_text())
    entry=report['families'][0]
    result['registered_475003']=dict(accepted=entry['accepted'],physical_controls=[list(map(float,c[12*i:12*(i+1)])) for i in (0,1)],
        local_coefficients=list(map(float,c[24:])),centers=len(anchors),assembly=entry['assembly'],
        tested_finite=len(entry['tests']),full_time_cap_curv=list(map(str,map(ar,curvs))),
        full_time_cap_position_delta=list(map(str,map(ar,cap_move))),cross_lower=str(ar(cross)),
        end_shifts=list(map(str,map(ar,shift))),D0=str(ar(DD0)),D1=str(ar(DD1)),deltaE=str(ar((DD1-DD0)/2)),
        material=str(ar(polar_mark)),nominal_r_margin=str(ar(10*r-DD0)),
        material_margin=str(ar(polar_mark-F(3,10)*DD0)))
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('SPINDLE_TRANSFER',json.dumps(result),flush=True)

if __name__=='__main__':
    solve(Path(sys.argv[2]))
