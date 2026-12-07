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

def observe(AF,i,side,row,col,t0,t1):
    eps=1-2*side;root=Ball.endpoints(*row['root'])
    get=lambda k:[Ball.endpoints(*a) for a in row[k]]
    K=get('kap');kap=J(*K[:3]);kp=J(K[1],2*K[2],3*K[3]);zk=kap.sqrt()
    w,u,k=[J(*get(a)) for a in ('w','u','k')]
    t=J(Ball.endpoints(t0,t1),1);R=(t*kp/kap+1)*(.5*eps)
    Z=AF.Z;h=Ball(Z.times[i+1])-Ball(Z.times[i]);tau=t*eps+root;X=tau-Z.times[i];x=X/h
    if lo(x.a[0])<=0 or hi(x.a[0])>=1:raise ArithmeticError('root panel')
    vv=[];pp=[];qq=[];qqp=[]
    for j,f in enumerate(AF.base(i)):
        cf=[f.at(n+2) for n in range(6)]
        v=(pol([a/((n+1)*(n+2)) for n,a in enumerate(cf)],x)*X+f.at(1))*X+f.at(0)
        p=pol([a/(n+1) for n,a in enumerate(cf)],x)*X+f.at(1)
        if side:
            l=Ball(6.)-Ball(5.05);a,b=(AF.bubbles[j].at(n) for n in range(2))
            v=v+((tau-6.)*l/140+(l*l)/280)*a-(l*l)*b/2520
            p=p+l*a/140
        vv.append(v);pp.append(p);qq.append(pol(cf,x));qqp.append(pol([cf[j]*j/h for j in range(1,6)],x))
    v=vv[0]+Ball(0.,CSTAR);a=vv[1];p=pp[0];w2=w*w;W=v*2-(p*p+a*a)/w2;rt=W.sqrt()
    C=(vv[2]+u*p)/w2-1;S=(qq[0]-u*p)/w2-1;M=(pp[1]-u*a)/w2
    de=S*C-M*M;F=de-k*W/w2;Q=-w*C/rt;G=p*de*2/(W*C)-u;Hh=(p*M+a*C)*(-2)/W;T=R+t*G

    sh=Ball.endpoints(*col['rootMotion'])
    au=[Ball.endpoints(*r) for r in col['alignedU']]
    ak=[Ball.endpoints(*r) for r in col['alignedKap']]
    du=J(*au);dkap=J(*ak[:3]);dkp=J(ak[1],2*ak[2],3*ak[3])
    dk=-t*dkap;Le=J(Ball(0.,1.235)+sh*u.a[0],eps*au[0],eps*au[1]/2)
    dv=pp[0]*sh;da=pp[1]*sh;daa=pp[2]*sh;dp=qq[0]*sh;dpa=qq[1]*sh;dpp=qqp[0]*sh
    dW=dv*2+(Le*(p*p+a*a)-p*dp-a*da)*2/w2
    dC=(daa+du*p+u*dp)/w2-Le*2*(C+1)
    dS=(dpp-du*p-u*dp)/w2-Le*2*(S+1)
    dM=(dpa-du*a-u*da)/w2-Le*2*M
    dd=dS*C+S*dC-M*dM*2
    dQ=Q*(Le+dC/C-dW/(W*2))
    dG=-du+(dp*de+p*dd)*2/(W*C)-(G+u)*(dW/W+dC/C)
    dH=(dp*M+p*dM+da*C+a*dC)*(-2)/W-Hh*dW/W
    # WV=3detB/W^(3/2)-k/(w² sqrt W). This avoids any differentiation of a fitted residual.
    WV=de*3/(W*rt)-k/(w2*rt)
    dWV=dd*3/(W*rt)-de*dW*4.5/(W*W*rt)-(dk-k*(Le*2+dW/(W*2)))/(w2*rt)
    dR=t*(dkp/kap-kp*dkap/(kap*kap))*(.5*eps)
    dT=dR+t*dG
    db=(dQ*T*T+Q*T*(dT*2-T*dkap/(kap*2)))/(zk*8)
    db=db-t*t*w*w2*(dWV+WV*(Le*3-dkap/(kap*2)))/(zk*2)
    db=db-t*t*t*zk*(Hh*dH*2+Hh*Hh*(dkap/(kap*2)-dQ/Q))/(Q*8)
    D=Q*T*T/(zk*8)-t*t*w*w2*WV/(zk*2)-t*t*t*zk*Hh*Hh/(Q*8)
    return [float((r/AF.jac).sum().mag())*(1+1e-13)/AF.N for r in [*db.a,D.a[0]]]

def main():
    p=argparse.ArgumentParser();p.add_argument('physical',type=Path);p.add_argument('optical',type=Path);p.add_argument('--angles',default=512,type=int);arg=p.parse_args()
    if digest(arg.optical/'roots.json')!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418':raise ValueError('root data')
    rows=json.loads((arg.optical/'roots.json').read_text());etas=json.loads((arg.optical/'eta-root-jets.json').read_text())
    z=Scalar(arg.physical/'meta.json',arg.physical/'jets.bin');af=AngleField(z,arg.angles,arcs=True);out=[]
    for side,(row,col) in enumerate(zip(rows,etas)):
        root=Ball.endpoints(*row['root']);eps=1-2*side;end=root.c+eps*1.99e-5
        L=(Ball(end)-root)*eps;l,h=lo(L),hi(L);i=int(np.searchsorted(z.times,root.c)-1)
        c0,c1,_,_=observe(af,i,side,row,col,0.,0.)
        c2=max(observe(af,i,side,row,col,max(0.,np.nextafter(j*2e-5/16,-np.inf)),np.nextafter((j+1)*2e-5/16,np.inf))[2] for j in range(16))
        dc=observe(af,i,side,row,col,l,h)[3]*Ball.endpoints(*col['rootMotion']).mag()/l**2.5
        # 2*c2 bounds |db''|. Integrating the nonnegative exact Taylor kernel gives 2 sqrt(L).
        ans=(2*c0/(3*l**1.5)+2*c1/math.sqrt(l)+2*c2*math.sqrt(h)+dc)/(3*math.pi)
        out.append({'rootMotion':col['rootMotion'],'value':c0,'first':c1,'secondHalf':c2,'movingBoundaryCost':float(dc),'meanUpper':float(ans*(1+2e-11)+1e-5)})
    print(json.dumps({'angles':arg.angles,'directAmplitudeColumnsAtBothRoots':out},indent=2))
if __name__=='__main__':main()
