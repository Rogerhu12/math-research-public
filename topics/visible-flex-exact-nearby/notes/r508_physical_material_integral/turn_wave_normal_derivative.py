"""Price the common normal derivative of the full potential at the two locked turns."""
import argparse
import json
from pathlib import Path
import numpy as np

from r508_material_scalar import Ball, Scalar, EPS, dot_matrix, root_table
from root_density_derivatives import derivs, polynomial, traced
from turn_wave_coefficient import decimal_box, q160
import turn_wave_angular_derivatives as jets


def side(Z,turn,means,index,cs,sn,N):
    root=q160([turn['lowerQ160'],turn['upperQ160']])
    k1,k2,k3,k4=[q160(p) for p in turn['kTaylor1Through6Q160'][:4]]
    eps=1-2*index
    kap=-eps*k1
    lk=-k2/kap
    kap2=-2*eps*k3/kap
    llk=kap2-lk*lk
    lllk=-6*k4/kap-3*kap2*lk+2*lk*lk*lk
    u=q160(turn['uIntervalQ160'])
    w=decimal_box(means['physicalW'])
    q0=q160(means['q0Integer'])*decimal_box((1-4.e-8,1+4.e-8))
    if index: hl,hu,h2,h3=.88092939,1.10505216,.324526,164.11543
    else: hl,hu,h2,h3=.65643044,1.22927531,2.097284,333.93424
    hp=decimal_box((hl,hu))
    ratio2=decimal_box((-h2,h2))/hp
    ratio3=decimal_box((-h3,h3))/hp
    schwarz=ratio3-1.5*ratio2*ratio2
    a=(Ball(1114.)-3*Ball(3.).sqrt())/1693
    omega=Ball(3.)/a
    J=jets.Series
    V,P=traced(Z,root,index)
    i=int(np.searchsorted(Z.times,root.c))-1
    _,_,dt,coef=Z.data(i); x=(root-Z.times[i])/dt
    radial=[V,P]
    for _ in range(4):
        radial.append(polynomial(coef,x))
        coef=[j*v/dt for j,v in enumerate(coef) if j]
    field=[derivs(z,j) for z,j in zip(radial,[5,5,5,5,4,3])]
    uj,wj,kj=J(u),J(w),J()
    uj.c[2][0]=-k1/2
    uj.c[3][0]=-k2/3
    wj.c[1][0]=u*w
    wj.c[2][0]=u*u*w/2
    wj.c[3][0]=w*(u*u*u-k1)/6
    kj.c[1][0],kj.c[2][0],kj.c[3][0]=k1,k2,k3
    w2=wj*wj
    bounds={}
    for start in range(0,N,128):
        cells=np.arange(start,min(start+128,N))
        rows=[]
        for vector in field:
            row=[]
            for derivative,c in enumerate(vector):
                harmonics=np.arange(len(c.c));ids=(harmonics[:,None]*cells)%N
                table=sn if derivative%2 else cs
                pt=dot_matrix(c,Ball(table.c[ids],table.r[ids]))
                rad=(Ball(c.mag())*Ball(harmonics)).sum()*(3.141592653589794/N)
                row.append(Ball(pt.c,(pt.r+rad.mag())*(1+EPS)))
            rows.append(row)
        v=jets.angular_jet(rows,0,0)+J(Ball(0.,8.95940e-11))
        vt=jets.angular_jet(rows,1,0); va=jets.angular_jet(rows,0,1)
        vta=jets.angular_jet(rows,1,1);vaa=jets.angular_jet(rows,0,2)
        qtt=jets.angular_jet(rows,2,0)
        W=2*v-(vt*vt+va*va)/w2
        C=(vaa+uj*vt)/w2-1
        M=(vta-uj*va)/w2
        ss=(qtt-uj*vt)/w2-1
        drift=-M/C
        def flow(z): return z.diff(0)+drift*z.diff(1)
        def zero(z): return z.c[0][0]
        wl=flow(W)/W; cl=flow(C)/C
        q1=uj+cl-wl/2+drift.diff(1)
        db=lk/2-eps*zero(q1)
        ddb=llk/2-zero(flow(q1))
        dddb=lllk/2-eps*zero(flow(flow(q1)))
        B2=ddb+db*db
        B3=dddb+3*db*ddb+db*db*db
        # Log derivatives of Phi, the t^(3/2) clock in curvature angle.
        es=3*db/5
        e2=3*B2/7-es*es
        e3=B3/3-3*(3*B2/7)*es+2*es*es*es
        C1=lk/4-eps*(u+zero(wl))/2
        C2=llk/4-zero(flow(wl))/2
        C3=lllk/4-eps*(-k1+zero(flow(flow(wl))))/2
        a1=C1-es/6; a2=C2-e2/6; a3=C3-e3/6
        scale2=4*es/3;scale3=2*e2+4*es*es/3
        f2=a2+a1*a1
        f3=a3+3*a1*a2+a1*a1*a1
        K=kj/w2
        F=ss*C-M*M-K*W
        F.c[0][0]=Ball(0.,1.88501e-9)
        potential=-w2*(2*K*W+3*F)/(C*W)
        v0=zero(potential)
        vt0=eps*zero(flow(potential))
        wl_y=W.diff(1)/W
        ql_y=C.diff(1)/C-wl_y/2
        q0overq=-q0*zero(W).sqrt()/(w*zero(C))
        wy=zero(wl_y)
        angular=q0overq*q0overq*(-zero(wl_y.diff(1))/2+wy*wy/4+zero(ql_y)*wy/2)
        radial=(vt0-2*scale2*v0-f3+3*scale2*f2-(3*scale2*scale2-scale3)*a1
                +(f2-scale2*a1)*a1)*(q0*q0/kap)
        curvature=radial+angular
        locked=(curvature-5*schwarz/6)/(hp*hp)
        constant=locked-5*omega*omega/108
        for name,val in [('curvatureAngleNormalDerivative',curvature),('physicalLockedNormalDerivative',locked),
                         ('regularOpticalConstant',constant)]:
            low,high=val.hull()
            r=bounds.setdefault(name,[np.inf,-np.inf])
            r[0]=min(r[0],float(np.nextafter(min(low),-np.inf)))
            r[1]=max(r[1],float(np.nextafter(max(high),np.inf)))
    return bounds


if __name__=='__main__':
    # The generic rectangular Taylor arithmetic reads these two per-process dimensions.
    jets.TDEG=3
    jets.ADEG=3
    p=argparse.ArgumentParser()
    p.add_argument('directory',type=Path);p.add_argument('turns',type=Path);p.add_argument('means',type=Path)
    p.add_argument('--cells',type=int,default=16384);args=p.parse_args()
    turns=json.loads(args.turns.read_text())['roots']; means=json.loads(args.means.read_text())['result']['bounds']
    Z=Scalar(args.directory/'meta.json',args.directory/'jets.bin')
    cs,sn=root_table(args.cells)
    print(json.dumps({'state':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
                      'cells':args.cells,'bounds':[side(Z,turns[i],means[i],i,cs,sn,args.cells) for i in range(2)]},indent=2))
