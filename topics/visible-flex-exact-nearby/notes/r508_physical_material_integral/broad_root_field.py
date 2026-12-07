"""Finite part of the true six-component field response on the two root collars."""
import argparse,base64,json,math
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField,digest
from r508_material_inner import J,pol
from broad_phase_mean import H,A,L,E,CSTAR

def mag(z):return float(np.max(z.mag()))
def lo(z):return float(np.min(np.nextafter(z.c-z.r,-np.inf)))
def hi(z):return float(np.max(np.nextafter(z.c+z.r,np.inf)))
def coeff(z):return [mag(z.a[0]),mag(z.a[1]),2*mag(z.a[2])]

def kw_derivative(checkpoint):
    tt=np.array(checkpoint['time'])
    a=np.frombuffer(base64.b64decode(checkpoint['HBinary64LE']),dtype='<f8').reshape(checkpoint['HRows'],checkpoint['HCols'])
    # C9 convolution with a nonnegative integral-one kernel preserves this global slope bound.
    h0=Ball(a[0],0.)
    out=0.
    for i in range(len(tt)-1):
        n=Ball(a[i+1],0.);s=(n-h0)/(Ball(tt[i+1])-Ball(tt[i]))
        out=max(out,float(s.mag().sum())*(1+1e-10)+1e-12);h0=n
    # |chi|=1, chi'=0 at both turning neighborhoods.
    return 2.001*out

def observe(AF,i,side,row,t0,t1,with_forcing=False,background=None):
    eps=1-2*side;root=Ball.endpoints(*row['root'])
    get=lambda k:[Ball.endpoints(*a) for a in row[k]]
    K=get('kap');kap=J(*K[:3]);kp=J(K[1],2*K[2],3*K[3]);zk=kap.sqrt()
    w,u,k=[J(*get(a)) for a in ('w','u','k')]
    t=J(Ball.endpoints(t0,t1),1);R=(t*kp/kap+1)*(.5*eps)
    Z=AF.Z;h=Ball(Z.times[i+1])-Ball(Z.times[i]);tau=t*eps+root;X=tau-Z.times[i];x=X/h
    if lo(x.a[0])<=0 or hi(x.a[0])>=1:raise ArithmeticError('root panel')
    vv=[];pp=[];qq=[]
    for j,f in enumerate(AF.base(i)):
        cf=[f.at(n+2) for n in range(6)]
        v=(pol([a/((n+1)*(n+2)) for n,a in enumerate(cf)],x)*X+f.at(1))*X+f.at(0)
        p=pol([a/(n+1) for n,a in enumerate(cf)],x)*X+f.at(1)
        if side:
            l=Ball(6.)-Ball(5.05);a,b=(AF.bubbles[j].at(n) for n in range(2))
            v=v+((tau-6.)*l/140+(l*l)/280)*a-(l*l)*b/2520
            p=p+l*a/140
        vv.append(v);pp.append(p);qq.append(pol(cf,x))
    if background:
        vv=[f+background(0,j) for j,f in enumerate(vv)]
        pp=[f+background(1,j) for j,f in enumerate(pp)]
        qq=[f+background(2,j) for j,f in enumerate(qq)]
    v=vv[0]+Ball(0.,CSTAR);a=vv[1];p=pp[0];w2=w*w;W=v*2-(p*p+a*a)/w2;rt=W.sqrt()
    C=(vv[2]+u*p)/w2-1;S=(qq[0]-u*p)/w2-1;M=(pp[1]-u*a)/w2
    de=S*C-M*M;F=de-k*W/w2;Q=-w*C/rt;G=p*de*2/(W*C)-u;Hh=(p*M+a*C)*(-2)/W;T=R+t*G
    def df(z,za,zaa,zp,zpa,zpp):
        dW=J(z*2)-(p*zp+a*za)*2/w2
        dC=(J(zaa)+u*zp)/w2;dS=(J(zpp)-u*zp)/w2;dM=(J(zpa)-u*za)/w2
        dd=dS*C+S*dC-M*dM*2;dQ=Q*(dC/C-dW/(W*2))
        dG=(J(zp)*de+p*dd)*2/(W*C)-(G+u)*(dW/W+dC/C)
        dh=(J(zp)*M+p*dM+J(za)*C+a*dC)*(-2)/W-Hh*dW/W
        dWV=k*dW/(w2*W*rt*2)+dd*3/(W*rt)-de*dW*4.5/(W*W*rt)
        return (dQ*T*T+Q*T*t*dG*2)/(zk*8)-t*t*w*w2*dWV/(zk*2)-t*t*t*zk*(Hh*dh*2-Hh*Hh*dQ/Q)/(Q*8)
    entries=[df(*v) for v in np.eye(6)[:5]]
    # The time-time coefficient is t times this smooth function exactly.
    j6=Q*T*p/(zk*w2*W*2)-t*w*C*3/(zk*W*rt*2)
    # Congruent weak divergence coefficients and all actual frozen columns.
    D=-C/(W*rt);Sx=M/(W*rt);Gx=(-S+F/C)/(W*rt);V=(k*2+w2*F*3/W)/(W*rt)
    f2=rt.recip();f1=(p*(S-C)+a*M*2-F*p/C)/(W*rt)
    f0=(w2*F*(-4)-w2*(S+C)*2-k*v*4+w2*F*(2-(p*p+a*a)*3/(w2*W)+(C+1)*2/C))/(W*rt)
    kw=w2*rt/(v*v*4)
    if lo(D.a[0])<=0:raise ArithmeticError('time mass')
    fields=[*entries,j6,D,Sx,Gx,V,f2,f1,f0,kw]
    if with_forcing: fields.append(w2*F/(W*rt))
    return np.array([coeff(x) for x in fields]),lo(D.a[0])

def half(AF,side,rr,eta_data,dt,kwd,particular=False):
    root=Ball.endpoints(*rr['root']);endpoint=root.c+(1-2*side)*dt
    length=(Ball(endpoint)-root)*(1-2*side);l=lo(length);h=hi(length)
    i=int(np.searchsorted(AF.Z.times,root.c)-1)
    vals=[];Dmin=1000.
    for j in range(16):
        v,d=observe(AF,i,side,rr,max(0.,np.nextafter(j*2.e-5/16,-np.inf)),np.nextafter((j+1)*2.e-5/16,np.inf),with_forcing=particular)
        vals.append(v);Dmin=min(Dmin,d)
    a=np.max(vals,axis=0)
    aroot,_=observe(AF,i,side,rr,0.,0.)
    du=[Ball.endpoints(*x).mag() for x in eta_data['du']]
    # Bounds on ordinary derivatives of log w's physical parameter column.
    et=[1.235,*du];scale=1+2e-11
    out=[]
    for m,E0,Res in [(3,.000781874,1.538362e-7),(7,.000615376,1.795445e-7)]:
        n=m*3;weight=lambda b,j: b[0,j]+n*b[1,j]+n*n*b[2,j]
        bw=lambda b,j:b[3,j]+n*b[4,j]
        d,s,g,v,f2,f1,f0,kw=a[6:14]
        if particular:
            E0,eta,xi=((1.48270e-8,8.489715e-10,2.896101e-6) if m==3 else (1.01614e-8,5.624951e-10,1.984776e-6))
            ka=E0+5.020e-14
            # Exact baseline -w^2 F/W^(3/2); R520 gives the better zeroth-order bound.
            base0=min(a[14,0],1.40e-8)
            base1=a[14,1]
        else:
            correction=min(E0,Res*(4690.576 if m==3 else 3091.614))
            eta,xi,ka,base0,base1=correction/16,1.,correction,0.,0.
        t0=(n*s[1]+n*n*g[0]+v[0])/Dmin;t1=(d[1]+2*n*s[0])/Dmin
        z=1.415*E0
        # eta and kappa occur only in the residual of the explicit field trial.
        # Only the first jump of d'' can intersect the north root cell.
        active=bool(side)
        b0=(H*H*L*L if active else 0);b1=(H*L if active else 0);b2=float(active)
        fwide=f0[0]*b0+f1[0]*b1+f2[0]*b2
        ee=lambda j:et[j]
        fe=f0[0]*ee(0)+f1[0]*ee(1)+f2[0]*ee(2)
        fk=2*kw[0];f=xi*fwide+eta*fe+ka*fk+base0
        # Poincare averaging at an adjacent interval of length l.
        zp=E0/math.sqrt(l)+t0*z*h+t1*E0*math.sqrt(h)+f*h/Dmin
        zpp=t0*z+t1*zp+f/Dmin
        fw1=f0[1]*b0+(f1[1]+f0[0])*b1+(f2[1]+f1[0])*b2
        fe1=f0[1]*ee(0)+(f1[1]+f0[0])*ee(1)+(f2[1]+f1[0])*ee(2)+f2[0]*ee(3)
        fk1=2*kw[1]+kw[0]*kwd
        f1w=xi*fw1+eta*fe1+ka*fk1+base1
        zpp2w=((2*d[1]+2*n*s[0])*zpp+(d[2]+3*n*s[1]+n*n*g[0]+v[0])*zp+(n*s[2]+n*n*g[1]+v[1])*z+f1w)/Dmin
        zppp_weight=2*math.sqrt(h)*zpp2w
        if active:zppp_weight+=xi*f2[0]/(math.sqrt(H*A)*Dmin)
        # Zero jet of fwide vanishes at the center of both turning circles.
        zpp0=t0*z+t1*zp+(eta*fe+ka*fk+base0)/Dmin
        b0face=weight(aroot,0)*z+bw(aroot,0)*zp
        b1face=weight(aroot,1)*z+weight(aroot,0)*zp+bw(aroot,1)*zp+bw(aroot,0)*zpp0
        int2=2*math.sqrt(h)*(weight(a,2)*z+2*weight(a,1)*zp+weight(a,0)*zpp+bw(a,2)*zp+2*bw(a,1)*zpp)+bw(a,0)*zppp_weight
        int1=2*math.sqrt(h)*a[5,1]*zpp+a[5,0]*zppp_weight
        ans=(2*b0face/(3*l**1.5)+2*(b1face+aroot[5,0]*zpp0)/math.sqrt(l)+4*int2/3+2*int1)/(3*math.pi)
        out.append({'m':m,'fieldH1':E0,'dMin':Dmin,'baselineForcing':base0,'baselineForcingDerivative':base1,'vTauNorm':zp,'vTauTauNorm':zpp,'weightedThird':zppp_weight,'meanUpper':float(ans*scale+1e-6)})
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('physical',type=Path);p.add_argument('optical',type=Path);p.add_argument('harmonic',type=Path);p.add_argument('--angles',default=512,type=int);p.add_argument('--particular',action='store_true');a=p.parse_args()
    if digest(a.optical/'roots.json')!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418':raise ValueError('root data')
    rows=json.loads((a.optical/'roots.json').read_text());eta=json.loads((a.optical/'eta-root-jets.json').read_text())
    z=Scalar(a.physical/'meta.json',a.physical/'jets.bin');af=AngleField(z,a.angles,arcs=True)
    kwd=kw_derivative(json.loads(a.harmonic.read_text()))
    print(json.dumps({'angles':a.angles,'kwDerivative':kwd,'caps':[half(af,i,r,eta[i],1.99e-5,kwd,a.particular) for i,r in enumerate(rows)]},indent=2))
if __name__=='__main__':main()
