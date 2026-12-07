"""Pointwise true coefficient prices on the two exterior regular polar collars."""
import decimal,json,math,struct,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Scalar,AngleField,Ball
from broad_phase_mean import poly
D=decimal.Decimal
E=Ball.endpoints
def dec(q):
    return E(np.nextafter(float(q),-np.inf),np.nextafter(float(q),np.inf))
def exp(x):
    ct=decimal.Context(prec=70);l,h=x.hull()
    a=ct.next_minus(ct.exp(D.from_float(float(l))))
    b=ct.next_plus(ct.exp(D.from_float(float(h))))
    return E(np.nextafter(float(a),-np.inf),np.nextafter(float(b),np.inf))
def u(x):return float(np.nextafter(np.max(x.mag()),np.inf))
def lower(x):return float(np.nextafter(np.min(x.hull()[0]),-np.inf))

def metric(lr,side,end):
    if side=='south':
        H=dec('.998'); wc=exp(Ball(-4.));uc=(1-H*H*wc*wc).sqrt();z=exp(lr)
        plus=1+uc;minus=(1-uc)*z*z
        w=2*wc*z/(plus+minus);o=(plus-minus)/(plus+minus)
        return w,o,H*H
    t=lr-end;z=exp(2*t);iz=z.recip()
    A=dec('.4175');B=dec('.66625');C=dec('-.08375')
    dp=B*z-C*iz;sm=B*z+C*iz;den=A+sm
    log=E(124121207676191685627191281327867724821/2**128,
          124122228731494936069839269886789397783/2**128)+Ball(0.,1e-15)
    scale=exp(log)
    w=scale/den.sqrt();o=-dp/den;K=2*(A*sm+4*B*C)/(den*scale*scale)
    return w,o,K

def jets(AF,i,lr,side):
    Z=AF.Z;dt=lr-Ball(Z.times[i]);x=dt/(Ball(Z.times[i+1])-Ball(Z.times[i]))
    width=Ball(6.)-Ball(5.05);r=[]
    for f,z in enumerate(AF.base(i)):
        c=[z.at(j+2) for j in range(6)]
        v=(dt*poly([a/((j+1)*(j+2)) for j,a in enumerate(c)],x)+z.at(1))*dt+z.at(0)
        p=dt*poly([a/(j+1) for j,a in enumerate(c)],x)+z.at(1);q=poly(c,x)
        if side=='north':
            aa,bb=AF.bubbles[f].at(0),AF.bubbles[f].at(1);p=p+aa*width/140
            v=v+aa*(width*width/280+(lr-6)*width/140)-bb*width*width/2520
        r.append((v,p,q))
    return r

def proof(folder):
    Z=Scalar(folder/'meta.json',folder/'jets.bin');AF=AngleField(Z,128,arcs=True)
    frozen=json.loads((Path(__file__).parent.parent/'2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json').read_text())
    end=E(4.63176731631272,4.63176731631274)+Ball(struct.unpack('>d',bytes.fromhex(frozen['knots'][-1][0]))[0])
    T=Z.times[-1];res=[]
    groups={'south':[.75,1.25,1.6,2.,2.4],'north':[1.,1.8,2.25,2.8,3.06]}
    for side,widths in groups.items():
        lower_t,upper_t=(0,widths[-1]) if side=='south' else (T-widths[-1],T)
        edges=np.unique(np.r_[lower_t,upper_t,Z.times[(Z.times>lower_t)&(Z.times<upper_t)],
                              (np.array(widths) if side=='south' else T-np.array(widths)),
                              np.linspace(lower_t,upper_t,math.ceil((upper_t-lower_t)*2400)+1)])
        bounds=np.zeros((len(widths),9));counts=np.zeros(len(widths),int)
        for l,r in zip(edges,edges[1:]):
            mid=(l+r)/2;i=np.searchsorted(Z.times,mid)-1
            if not Z.times[i]<=l<=r<=Z.times[i+1]:raise ValueError('clock crossing')
            lr=E(l,r); w,ut,K=metric(lr,side,end); w2=w*w
            (v,p,q),(aa,pa,_),(aaa,_,_)=jets(AF,i,lr,side)
            # q_m is retained in the field and the two moderate bumps vanish on these collars.
            C=(aaa+ut*p)/w2-1+Ball(0.,1.002831e-9)
            M=(pa-ut*aa)/w2+Ball(0.,1.001742e-9)
            diff=(q-2*ut*p-aaa)/w2+Ball(0.,2.008301e-9)
            assert u(K)<3
            p=p+w*Ball(0.,2.047814e-11);aa=aa+w*Ball(0.,2.436718e-12);v=v+Ball(0.,2.849424e-12)
            W=2*v-(p*p+aa*aa)/w2
            J=(W*W.sqrt()).recip();Dmin=lower(-C*J)
            # R536 source |F_x-F_b|<1.825e-8 where the shell vanishes.
            F=Ball(0.,2.02e-8);V=2*K+3*F/W
            vcoef=[u(J*diff),2*u(J*M),u(J*(ut*diff+V*p)),u(J*(2*ut*M+V*aa)),u(J*V),1.]
            if min(Dmin,lower(W),lower(w))<=0:raise ArithmeticError('type')
            values=np.r_[np.array(vcoef)/Dmin, u(w),1/lower(w),1/lower(ut if side=='south' else -ut)]*(1+2e-13)+1e-250
            take=(np.array(widths)>=mid if side=='south' else np.array(widths)>=T-mid)
            bounds[take]=np.maximum(bounds[take],values);counts[take]+=1
        for d,row,n in zip(widths,bounds,counts):
            res.append(dict(side=side,length=d,radialCells=int(n),ellipticCoefficients=row[:6].tolist(),
                            wUpper=float(row[6]),inverseWUpper=float(row[7]),inverseOutwardUUpper=float(row[8])))
    return dict(state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
       metric='true outer metric, R540 controls vanish; true q_m Hessian retained',
       angularClosedCells=128,rows=res)
if __name__=='__main__':
    print(json.dumps(proof(Path(sys.argv[1])),separators=(',',':')),flush=True)
