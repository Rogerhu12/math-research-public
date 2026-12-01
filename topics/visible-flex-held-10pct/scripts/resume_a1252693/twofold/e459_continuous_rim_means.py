"""Certify the two continuous Frenet means of the signed M32 shoulder at its material rim."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

import flint
import numpy as np
from flint import acb,arb,ctx,fmpq

from e459_exact_scalar_rim import JOINT,METRIC,decimal_end,digest,evaluate,fq,read


def ball(x):
    return arb(fmpq(x.numerator,x.denominator))


def bounds(z):
    m,r,e=map(int,z.mid_rad_10exp(36))
    return (m-r)*Q(10)**e,(m+r)*Q(10)**e


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def coefficients(a,R):
    """Coefficients of d=X_theta, dd=X_thetatheta in the rotating cylindrical basis."""
    rows=[]
    for i in range(32):
        m=2*(i+1);u,v,h=a[1+i],a[33+i],a[65+i]
        rows.append(tuple(map(ball,(-(m*u+v),u+m*v,-m*h,
                                    -((m*m+1)*u+2*m*v),-(2*m*u+(m*m+1)*v),-m*m*h))))
    return R+ball(a[0]),rows


def angular_vectors(model,sn,cs):
    a,rows=model;zero=sn[0]*0
    vec=[zero,zero+a,zero,zero-a,zero,zero]
    for r,s,c in zip(rows,sn,cs,strict=True):
        for i,value in enumerate((s,c,s,c,s,c)):
            vec[i]+=r[i]*value
    return vec[:3],vec[3:]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--joint-artifact',type=Path,required=True)
    p.add_argument('--endpoint-return',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--precision',type=int,default=150);p.add_argument('--panels',type=int,default=16)
    a=p.parse_args();ctx.prec=a.precision
    if a.precision<100 or a.panels<1:raise ValueError('Require at least 100 bits and positive panel count')
    root=a.joint_artifact;shoulder=root/'coupled-target-002';packet=shoulder/'dirichlet-001'
    jp=shoulder/'joint-readback.json';j=read(jp);meta=read(packet/'summary.json');prev=read(a.endpoint_return)
    R=ball(fq(.295));W=ball(fq(.06395095586840946));E=1+W*W;sqrtE=E.sqrt();rs=-1/sqrtE;c=rs/R;cp=-c*c
    if not (digest(jp)==JOINT==prev['joint_sha256'] and j['complete_metric']==prev['metric']==METRIC
            and digest(packet/'physical.npz')==meta['quintic_sha256']==j['new_physical']==prev['physical']
            and digest(packet/'state.npz')==meta['raw_sha256']==j['new_shoulder']==prev['shoulder']):
        raise ValueError('Different exact finite endpoint or physical quintic')
    with np.load(packet/'physical.npz') as f:
        knots=f['s'];poly=f['coeff'];h=fq(knots[-1])-fq(knots[-2]);q=fq(meta['requested_q'])
        jets=[[q*evaluate(tuple(map(fq,poly[:,-1,j])),h,d) for j in range(97)] for d in (0,1)]
    source=coefficients(jets[0],R);variation=coefficients(jets[1],rs)
    pi=arb.pi()
    def terms(t,analytic=None):
        # t = 2 theta/pi on the fundamental real reflection quadrant.
        sc=[(t*(pi*(k+1))).sin_cos() for k in range(32)]
        sn,cs=zip(*sc,strict=True)
        d,dd=angular_vectors(source,sn,cs);C=cross(d,dd);P=dot(d,d);Qn=dot(C,C);S=Qn-c*c*P**3
        if analytic is None:return Qn,S
        ds,dds=angular_vectors(variation,sn,cs);Csa=cross(ds,dd);Csb=cross(d,dds)
        Cs=tuple(x+y for x,y in zip(Csa,Csb,strict=True));Ps=2*dot(d,ds);Qs=2*dot(C,Cs)
        Ss=Qs-2*c*cp*P**3-3*c*c*P**2*Ps
        L=C[0]*d[1]-C[1]*d[0]
        Ls=Cs[0]*d[1]-Cs[1]*d[0]+C[0]*ds[1]-C[1]*ds[0]
        sq=S.sqrt(analytic=analytic)
        N=-c*P*L+sq*C[2]
        Ns=-(cp*P+c*Ps)*L-c*P*Ls+Ss*C[2]/(2*sq)+sq*Cs[2]
        V=N/Qn;Vs=(Ns-V*Qs)/Qn
        return V+acb(0,1)*Vs

    stack=[(0,0)];pieces=0;max_depth=0;minQ=None;minS=None
    while stack:
        n,k=stack.pop();unit=2**k
        interval=arb(ball(Q(2*n+1,2*unit)),ball(Q(1,2*unit)))
        qbox,sbox=terms(interval)
        if qbox>0 and sbox>0:
            qlo,_=bounds(qbox);slo,_=bounds(sbox)
            if qlo>0 and slo>0:
                pieces+=1;max_depth=max(max_depth,k)
                minQ=qlo if minQ is None else min(minQ,qlo)
                minS=slo if minS is None else min(minS,slo)
                continue
        if k>=24:raise ArithmeticError('Could not certify the physical real Frenet branch')
        stack.extend(((2*n,k+1),(2*n+1,k+1)))
    total=acb(0);tol=arb('1e-28')
    for i in range(a.panels):
        left,right=(ball(Q(k,a.panels)) for k in (i,i+1))
        val=acb.integral(terms,left,right,rel_tol=tol,abs_tol=tol/a.panels,deg_limit=128,
                         eval_limit=25000,depth_limit=35,use_heap=True)
        if not val.is_finite():raise ArithmeticError(f'Unresolved validated analytic panel {i}')
        total+=val
    slope=sqrtE*total.real-W;second=-E*total.imag
    if not (slope.rad()<arb('1e-21') and second.rad()<arb('1e-21')):
        raise ArithmeticError('The continuous-mean enclosure is too wide')
    ds=slope-ball(fq(meta['physical_slope'][0]));dd=second-ball(fq(meta['physical_second'][0]))
    def enclosure(v):
        lo,hi=bounds(v)
        return [decimal_end(lo,False),decimal_end(hi,True)]
    er=[max(map(abs,bounds(ds))),Q(0),max(map(abs,bounds(dd)))]
    def transfer(v):
        out={}
        for name,e in zip(('slope','mixed','second'),er,strict=True):
            lo=Q(v[name]['continuous_sup_lower']);hi=Q(v[name]['continuous_sup_upper'])
            out[name]=[decimal_end(max(Q(0),lo-e),False),decimal_end(hi+e,True)]
        return out
    res={'joint_sha256':JOINT,'metric':METRIC,'physical':j['new_physical'],'endpoint_return_sha256':digest(a.endpoint_return),
         'python_flint':flint.__version__,'precision_bits':ctx.prec,'quadrature_panels':a.panels,
         'real_branch':{'intervals':pieces,'maximum_dyadic_depth':max_depth,'Q_lower':decimal_end(minQ,False),'S_lower':decimal_end(minS,False)},
         'mean_correction_slope':enclosure(slope),'mean_second':enclosure(second),
         'continuous_minus_recorded_shoulder_mean_slope':enclosure(ds),'continuous_minus_recorded_shoulder_mean_second':enclosure(dd),
         'integrated_P_continuous_mean':transfer(prev['integrated_P_collar']),
         'literal_U_Hermite_continuous_mean':transfer(prev['literal_U_Hermite_collar']),
         'scope':'Continuous angular means of the finite physical shoulder on the fixed terminal metric germ. Frenet denominator branch independently certified over all real angles. Common Cartesian gluing and a continuous radial metric bound are separate.'}
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(res,indent=2,allow_nan=False)+'\n')
    print(json.dumps(res,allow_nan=False))


if __name__=='__main__':
    main()
