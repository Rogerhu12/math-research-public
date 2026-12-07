"""Evaluate moderate physical shells using the common exact quadratic north germ."""
import sys,decimal,json,math,struct
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField,digest
import broad_phase_mean as b
def E(x,y):return Ball.endpoints(x,y)
R=E(6.230920331077977,6.23092033107798)
UN=E(.3895506599545687,.389550659954569)
WN=E(1.592792518350447,1.592792518350454)
K1=E(2.273511263543081,2.273511263543083)
K2=E(47.85963066403657,47.85963066403661)
PI=E(3.141592653589792,3.141592653589795)
H=1/64;L=7/32; EW=1/32
design=(1/16,float(sys.argv[5]) if len(sys.argv)>5 else 1/4)
shapes=[design[int(sys.argv[3])]] if len(sys.argv)>3 else list(design);jumps=(1,-2,2,-1)
controls=(2e-6,1e-5) if len(sys.argv)<5 else tuple(float(i) for i in sys.argv[4].split(','))
nsh=64
def exp(v):
    lo,hi=v.hull();ct=decimal.Context(prec=60)
    return E(np.nextafter(float(ct.next_minus(ct.exp(decimal.Decimal.from_float(float(lo))))),-np.inf),
             np.nextafter(float(ct.next_plus(ct.exp(decimal.Decimal.from_float(float(hi))))),np.inf))
def base_metric(row,lr):
    t=R-lr
    u=UN-K1*t*t/2+K2*t*t*t/3
    w=WN*exp(-UN*t+K1*t*t*t/6-K2*t*t*t*t/12)
    return u,-K1*t+K2*t*t,K1-2*K2*t,w
def increments(lr):
    t=(R-lr)/H
    u0=float(np.nextafter(t.hull()[0],-np.inf));u1=float(np.nextafter(t.hull()[1],np.inf))
    dv=du=dk=dkp=0.
    for a,extent in zip(design,controls):
        if u1<a or u0>a+4*L+EW:continue
        dv+=extent*H**2*L**2
        du+=extent*H*L
        dk+=extent
        for at,j in zip((a,a+L,a+3*L,a+4*L),jumps):
            if u1>=at and u0<=at+EW:
                dkp+=extent*abs(j)*2.65/(H*EW)
    return tuple(Ball(0.,i*(1+1e-13)+1e-240) for i in (dv,du,dk,dkp))

def metric(row,lr):
    u,k,kp,w=base_metric(row,lr)
    dv,du,dk,dkp=increments(lr)
    return u+du,k+dk,kp+dkp,w*exp(dv)

b.estimate_metric=metric
old_fields=b.scalar_fields
def finite_fields(AF,i,lr):
    v,p,q=old_fields(AF,i,lr)
    dv,du,dk,dkp=increments(lr)
    qt=2.047815e-11*1.723;qa=2.436719e-12*1.723
    v=[v[0]+Ball(0.,2.849425e-12)+2.319475*dv,
       v[1]+Ball(0.,qa)+.788364*dv,
       v[2]+Ball(0.,21*qa)+3.131726*dv]
    p=[p[0]+Ball(0.,qt)+2.319475*du,
       p[1]+Ball(0.,21*qt)+.788364*du,p[2]+Ball(0.,21**2*qt)+3.131726*du]
    q=[q[0]+Ball(0.,3.02e-9+qt)+2.319475*dk,q[1],q[2]]
    return v,p,q
b.scalar_fields=finite_fields
base=Path(b.__file__).resolve().parent.parent
frozen=json.loads((base/'2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json').read_text())
unpack=lambda v:struct.unpack('>d',bytes.fromhex(v))[0]
for spec in (frozen,frozen['amplitude']['minus'],frozen['amplitude']['plus']):
    knot=[[unpack(z) for z in v] for v in spec['knots']]
    seam=spec['seam']
    assert spec['weakLeft']
    assert knot[seam-1][0]+knot[seam-1][3]<1.566-1e-12 and knot[seam][0]+knot[seam][3]/5>1.59918+1e-12
    assert unpack(spec['bump'][0])>1.59919
# Thus the three actual Hermite u charts use a single cubic at every
# selected point; both positive and negative compact controls vanish here.
physical=Path(sys.argv[1]);N=int(sys.argv[2]) if len(sys.argv)>2 else 512
Z=Scalar(physical/'meta.json',physical/'jets.bin');AF=AngleField(Z,N,arcs=True)
def mag(x):return float(np.nextafter(np.max(x.mag()),np.inf))
def lower(x):return np.nextafter(float(np.min(x.hull()[0])),-np.inf)
def upper(x):return np.nextafter(float(np.max(x.hull()[1])),np.inf)
def report(x):return [lower(x),upper(x)]
def bump(x):
    if x==0 or x==1:return Ball(0.)
    y=Ball(x);return exp(Ball(4.)-(y*(1-y)).recip())
bump_mass=sum((E(min(lower(bump(i/512)),lower(bump((i+1)/512))),1.)/512
               for i in range(512)),Ball(0.))
assert lower(bump_mass)>1/2.65
south_join=E(4.631767316312725,4.631767316312727)
whole=(R-south_join)-E(0.,H*(max(design)+4*L+EW))
assert lower(whole)>1.567971 and upper(whole)<1.59918
def max_drift():
    l=R.c-H*(max(design)+4*L+EW)-2e-14;r=float(R.hull()[1])+2e-14
    edges=sorted(set([l,r,*[t for t in Z.times if l<t<r],*np.linspace(l,r,301)]))
    d=0.
    for a,c in zip(edges,edges[1:]):
        t=E(a,c);i=int(np.searchsorted(Z.times,(a+c)/2)-1)
        if not Z.times[i]<=a<=c<=Z.times[i+1]:raise ValueError('drift panel gap')
        (v,va,vaa),(p,pa,_),(pp,_,_)=finite_fields(AF,i,t)
        u,k,kp,w=metric(None,t);w2=w*w
        W=2*v-(p*p+va*va)/w2;C=(vaa+u*p)/w2-1;M=(pa-u*va)/w2;S=(pp-u*p)/w2-1
        F=S*C-M*M-k*W/w2
        d=max(d,mag(u*S/C+F*p/(C*W)))
    return d
def phase_prices():
    commonDrift=max_drift()
    info=[]
    for a in shapes:
        s0=np.asarray([a,a+L,a+3*L,a+4*L]);sh=np.arange(1+nsh)*EW/nsh
        l=R.c-H*(s0[-1]+EW)-2e-14;r=R.c-H*a+2e-14
        edges=sorted(set([l,r,*[t for t in Z.times if l<t<r]] +
            [x for start in s0 for j in sh for x in [R.c-H*(start+j)-2e-14,R.c-H*(start+j)+2e-14] if l<x<r]+
            list(np.linspace(l,r,201))))
        qsum=[Ball(0.) for _ in range(nsh)];pos=[Ball(0.) for _ in range(nsh)];neg=[Ball(0.) for _ in range(nsh)]
        breg=Ball(0.);a0=0.;nonphase=Ball(0.);zlow=Ball(0.);other=Ball(0.)
        dlo=np.full((nsh,4),np.inf);dhi=-dlo.copy()
        for ll,rr in zip(edges[:-1],edges[1:]):
            if ll>=rr:continue
            t=Ball.endpoints(ll,rr);y=(R-t)/H;dz=Ball(rr)-Ball(ll);i=int(np.searchsorted(Z.times,(ll+rr)/2)-1)
            if not Z.times[i]<=ll<=rr<=Z.times[i+1]:raise ValueError('panel gap')
            dq,dkp,dg,dgt=b.field_price(AF,i,None,t)
            u,k,kp,w=metric(None,t);(v,va,vaa),(p,pa,_),(pp,_,_)=b.scalar_fields(AF,i,t)
            w2=w*w; W=2*v-(p*p+va*va)/w2;C=(vaa+u*p)/w2-1;M=(pa-u*va)/w2;S=(pp-u*p)/w2-1
            det=S*C-M*M; F=det-k*W/w2
            hh=H**2*L**2; hp=H*L; A=2.319475;AD=.788364;ADD=3.131726
            # Scalar z=d*a for the genuine physical control.
            sv=Ball(0.,hh*A);sp=Ball(0.,hp*A);svth=Ball(0.,AD*hh)
            svthth=Ball(0.,ADD*hh);spth=Ball(0.,hp*AD);spp=Ball(0.,A)
            DC=(svthth+u*sp)/w2;DM=(spth-u*svth)/w2
            DS=(spp-u*sp)/w2;DW=2*sv-2*(p*sp+va*svth)/w2
            DD=DS*C+S*DC-2*M*DM
            rt=W.sqrt();Q=-w*C/rt;g=-u+2*p*det/(W*C);ell=-2*(p*M+va*C)/W
            DQ=Q*(DC/C-.5*DW/W)
            DG=2*(sp*det+p*DD)/(W*C)-(g+u)*(DW/W+DC/C)
            DL=-2*(sp*M+p*DM+svth*C+va*DC)/W-ell*DW/W
            ca=DQ/32;cb=-(DQ*g+Q*DG)/8
            cc=(DQ*g*g+2*Q*g*DG)/8-3*w*w2/(2*W*rt)*(DD-1.5*det*DW/W)
            cd=w*DW/(4*W*rt)-ell*DL/(4*Q)+ell*ell*DQ/(8*Q*Q)
            q=-k;sq=q.sqrt()
            body=ca*kp*kp/(q*q*sq)+cb*kp/(q*sq)+cc/sq+cd*sq
            zlow+=Ball(0.,mag((body/AF.jac).sum()/AF.N))*dz
            a0=max(a0,mag(u*S/C+F*p/(C*W)))
            bb=Ball(0.,hh);bprime=Ball(0.,hp)
            DC+=-2*bb*(C+1)+bprime*p/w2
            DM+=-2*bb*M-bprime*va/w2
            DW+=2*bb*(2*v-W)
            nonphase+=Ball(0.,mag(w/rt*(DM-M/C*DC)+sq*(-bb-DC/C+DW/(2*W))))*dz
            breg+=Ball(0.,mag(dg))*hh*dz+Ball(0.,mag(dgt))*hp*dz
            yl,yr=lower(y),upper(y)
            for j,(sl,sr) in enumerate(zip(sh,sh[1:])):
                jl=0;jr=0
                for kidx,(base,jmp) in enumerate(zip(s0,jumps)):
                    if yl>=base+sr:jl+=jmp;jr+=jmp
                    elif yr>=base+sl:jl+=min(0,jmp);jr+=max(0,jmp)
                    if rr>R.c-H*(base+sr)-2e-14 and ll<R.c-H*(base+sl)+2e-14:
                        dlo[j,kidx]=min(dlo[j,kidx],lower(dkp));dhi[j,kidx]=max(dhi[j,kidx],upper(dkp))
                eff=E(max(-1,jl),min(1,jr))
                qsum[j]+=dq*eff*dz
                pos[j]+=E(max(0,lower(eff)),max(0,upper(eff)))*dz/sq
                neg[j]+=E(min(0,lower(eff)),min(0,upper(eff)))*dz/sq
        if np.any(~np.isfinite(dlo+dhi)):raise ValueError('unpriced stage')
        B=[]
        for j in range(nsh):
            st=sum((E(dlo[j,k],dhi[j,k])*jumps[k] for k in range(4)),Ball(0.))
            B.append((qsum[j]+st+breg+zlow)/(3*PI))
        gExp=exp(Ball(0.,(R.c-l+2e-14)*max(commonDrift,a0)*(1+1e-12)))
        feet=[(gExp*pos[j]+gExp*neg[j])*.5+gExp*nonphase for j in range(nsh)]
        # The common positive 1/Q_N(f) cancels between the two parameter columns.
        # Normalize by the very same positive smooth convolution density as R536.
        # exp(4 - 1/[x(1-x)]) is increasing up to 1/2 and then decreasing.
        # The translated step response is enclosed simultaneously on each subinterval.
        mass=[]
        def bump(x):
            if x==0 or x==1:return Ball(0.)
            y=Ball(x);return exp(Ball(4.)-(y*(1-y)).recip())
        for j in range(nsh):
            x=j/nsh;y=(j+1)/nsh
            vals=[bump(x),bump(y)]+([Ball(1.)] if x<=.5<=y else [])
            mass.append(E(min(lower(z) for z in vals),max(upper(z) for z in vals))/nsh)
        def average(rows):
            mid=Ball(.5*(min(lower(z) for z in rows)+max(upper(z) for z in rows)))
            den=sum(mass,Ball(0.))
            return mid+sum((v*(r-mid) for v,r in zip(mass,rows)),Ball(0.))/den
        row=dict(a=a,h=H,controls=controls,commonDrift=commonDrift,smoothing=EW,ell=L,leaves=len(edges)-1,
                 maxAbsAOnSupport=a0,weakExponent=gExp.hull(),fieldB=report(zlow/(3*PI)),fixedB=report(average(B)),fixedFootTimesNorthQ=report(average(feet)),
                 b=[min(lower(z) for z in B),max(upper(z) for z in B)],
                 regularFoot=report(nonphase),
                 footTimesNorthQ=[min(lower(z) for z in feet),max(upper(z) for z in feet)])
        print(json.dumps(row),flush=True); info.append(row)

if __name__=="__main__":
    phase_prices()
