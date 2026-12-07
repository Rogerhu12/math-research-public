"""True material fields on two complete .0008 inward collars of R556."""
import json, sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar, root_table
from r508_material_inner import J, pol
from r518_pointwise_root_body import angular_matrix
from root_density_derivatives import diff
from material_positive_poisson import intersect

def mag(b): return float(np.max(b.mag()))
def low(b): return float(np.min(b.c-b.r))-1e-14
def hi(b): return float(np.max(b.c+b.r))+1e-14
def bp(a): return Ball.endpoints(*a)
def physical_fields(V,w,u,k,ex,whole=False):
    # Bandwidth nine. Scalar, meridional and mixed angular differences
    # on the full negative band relative to v_b from R556/R558.
    # Undo Hessian normalization using w<1.724 and |u|<1.1.
    qv,qp,qa=1.36e-8,6.7e-7,4.2e-8
    qpp,qpa,qaa=.00010,.00010,.00010
    e=[[qv,qa,qaa,9*qaa],[qp,qpa,9*qpa,81*qpa],[qpp,9*qpp,81*qpp,729*qpp]]
    def plus(f,v,d):return J(f.a[0]+Ball(0.,v),f.a[1]+Ball(0.,d))
    def pde(third):
        v,p,q=(plus(V[0][a],e[a][0],(qp,qpp,third)[a]) for a in range(3))
        a,pa,qa=(plus(V[1][j],e[j][1],(qpa,9*qpp,9*third)[j]) for j in range(3))
        aa,paa=(plus(V[2][j],e[j][2],(9*qpa,81*qpp)[j]) for j in range(2))
        aaa=plus(V[3][0],9*qaa,81*qpa)
        W=2*v-(p*p+a*a)/(w*w)
        if whole: W.a[0]=intersect(W.a[0],.630,4.426)
        S=(q-u*p)/(w*w)-1;M=(pa-u*a)/(w*w);C=(aa+u*p)/(w*w)-1
        if whole: C.a[0]=intersect(C.a[0],-7.61,-.386)
        st=(qa-u*pa)/(w*w);mt=(paa-u*aa)/(w*w);ct=(aaa+u*pa)/(w*w)
        Wt=-2*(p*M+a*C);Wtt=-2*(pa*M+p*mt+aa*C+a*ct)
        det=S*C-M*M;F=det-k*W/(w*w);fw=w*w/(W*W.sqrt())
        return locals()
    x=pde(0.); m=low((-x['C']/(x['W']*x['W'].sqrt())).a[0])
    if m<=.01:raise ValueError('mass')
    # w²F/W^1.5 frozen projected equation; an independent uniform
    # derivative price for the complete frozen column is supplied below.
    b0=w*w*x['W'].sqrt()/(4*x['v']*x['v'])
    cc=x['C']; frac=cc/cc
    # Independent copies of the enclosed positive-quintic, original
    # and varied backgrounds suffice for each fixed coefficient.
    frozen=b0*frac
    kwprime=2*mag(frozen.a[1])+10000*mag(frozen.a[0])
    if kwprime>=1.e6:raise ValueError('frozen profile derivative')
    ex['frozenPrime']=max(ex.get('frozenPrime',0.),kwprime)
    fprime=mag((x['fw']*x['F']).a[1]);third=(fprime+2.136e-9*1e6)*2.646/m
    ex['lowThird']=max(ex.get('lowThird',0.),third)
    x=pde(third);W,S,M,C,det,F,ct,st,mt,Wa,Waa,p,a,pa=(x[i] for i in ('W','S','M','C','det','F','ct','st','mt','Wt','Wtt','p','a','pa'))
    speed=-M/C
    F.a[0]=Ball(0.,.00061)
    det.a[0]=(k*W/(w*w)).a[0]+F.a[0]
    da=st*C+S*ct-2*M*mt;Fa=da-k*Wa/(w*w)
    H=u*S/C+p*F/(C*W);g=2*p*det/(C*W)-u
    denSlope=ct/C+Wa/W
    Ha=u*(st/C-S*ct/(C*C))+(pa*F+p*Fa)/(C*W)-p*F/(C*W)*denSlope
    ga=2*((pa*det+p*da)/(C*W)-p*det/(C*W)*denSlope)
    Q=-w*C/W.sqrt();Qlog=ct/C-Wa/(2*W)
    la=-Wa/(2*W);laa=-Waa/(2*W)+Wa*Wa/(2*W*W)
    L=(laa+la*la-Qlog*la)/(Q*Q)
    wv=w*w*w*(2*k/(w*w*W.sqrt())+3*F/(W*W.sqrt()))/Q

    return W,S,M,C,H,g,Ha,ga,L,wv,speed,Q

def cuts(Z,caps,side,n,observer=None):
    eps=1-2*side
    root=bp(caps[0]['root'])+Ball(0.,caps[0]['rootShift']+1e-14)
    tables=root_table(n)
    grid=np.arange(n)
    ang=np.nextafter(np.pi/n+1e-14,np.inf)
    cache={}
    ex={}
    def enclose(label,b):
        ex[label]=max(ex.get(label,0.),mag(b)*(1+1e-12)+1e-14)
    def lower(label,b):
        ex[label]=min(ex.get(label,1e30),low(b)-1e-13)
    def fields(i,lr):
        if i not in cache:
            v,p,h,acc=Z.data(i);mat=[v,p,*acc,Z.ca,Z.cb]
            ms=[]
            for j in range(5 if observer else 4):
                ms.append(angular_matrix(mat,j,grid,tables,n,ang))
                if j<(4 if observer else 3):mat=[diff(z,j%2==1) for z in mat]
            cache[i]=ms
        h=Ball(Z.times[i+1])-Ball(Z.times[i]);tau=J(lr,1.);dt=tau-Z.times[i];x=dt/h
        le=Ball(6.)-Ball(5.05)
        out=[]
        for z in cache[i]:
            co=[z.at(j+2) for j in range(6)]
            V=(pol([c/((j+1)*(j+2)) for j,c in enumerate(co)],x)*dt+z.at(1))*dt+z.at(0)
            P=pol([c/(j+1) for j,c in enumerate(co)],x)*dt+z.at(1)
            if side:
                V=V+(tau-6.)*(le*z.at(8)/140)+le*le*(z.at(8)/280-z.at(9)/2520)
                P=P+le*z.at(8)/140
            out.append([V,P,pol(co,x)])
        return out
    rows=0
    for r in caps[:160]:
        t=bp(r['t']);tau=root+eps*t
        def val(k,dk,i):return bp(r[k][i])+bp(r[dk][i])
        ww=bp(r['w'])*(1+Ball(0.,r['dlogW']*(1+1e-8)))
        u=J(val('u','deltaU',0),val('u','deltaU',1));k=J(val('k','deltaK',0),val('k','deltaK',1))
        w=J(ww,ww*u.a[0])
        if observer:
            u=J(*[val('u','deltaU',i) for i in range(3)])
            k=J(*[val('k','deltaK',i) for i in range(3)])
            w=J(ww,ww*u.a[0],ww*(u.a[0]*u.a[0]+u.a[1])/2)
        left,right=low(tau),hi(tau)
        for i in np.flatnonzero((Z.times[1:]>=left)&(Z.times[:-1]<=right)):
            lr=Ball.endpoints(max(left,Z.times[i]),min(right,Z.times[i+1])); rows+=1
            V=fields(i,lr)
            if observer:
                observer(V,w,u,k,ex,side,t)
                continue
            W,S,M,C,H,g,Ha,ga,L,wv,speed,Q=physical_fields(V,w,u,k,ex)
            for name,b in [('H',H.a[0]),('g',g.a[0]),('Ht',H.a[1]+speed.a[0]*Ha.a[0]),
                           ('gt',g.a[1]+speed.a[0]*ga.a[0]),('Htheta',Ha.a[0]),
                           ('L',L.a[0]),('WV',wv.a[0]),('Qupper',Q.a[0])]:enclose(name,b)
            lower('Qlower',Q.a[0]);lower('mass',(-C/(W*W.sqrt())).a[0])
    return dict(side=side,rows=rows,scalarPanels=len(cache),**ex)


def estimate(row,side):
    # Scalar interval prices below are widened before this positive arithmetic.
    # mu0, mu1, mu2 are the endpoint-accumulated Taylor boxes from
    # generateAlignedCaps, including the amplitude, normalized by factorial.
    h,g,ht,gt,ha,L,V,qu,ql=[row[k] for k in
        ('H','g','Ht','gt','Htheta','L','WV','Qupper','Qlower')]
    ml,mh,m1,m2,meanlo,meanhi,m,M,B,C=(
        (20.35,20.54,115.62,4.303,1.0069,1.0071,.6395,1.262,13.665,5535),
        (2.1964,2.27355,47.861,1e-9,.9194,.9196,.8583,1.134,9.635,3906))[side]
    b=lambda t:Ball(t,2e-13*(abs(t)+1e-5))
    t=b(.0008);yp=b(mh).sqrt();ym=b(ml).sqrt()
    # e^(3 h t) <= 1/(1-3 h t); the same wider bound works for two.
    E=(1-3*h*t).recip()
    lin=b(m1)/(2*b(ml));ld=b(m2)/b(ml)+2*lin*lin
    eps=yp/b(ql)*b(ha)*b(qu)/b(ql)*E
    drift=eps*E*.4
    ratio=yp/ym*E
    b1=lin+h
    b2=ld+ht+b1*(b1+eps*t*t.sqrt())
    en=(4/35)*ratio*b2+.4*ratio*eps*t.sqrt()
    dr=.4*b1+t*en; inv=(1-dr*t).recip();inv2=inv*inv
    fine=ld/2+lin*lin/4+h*lin/2+gt/2+b(g)*g/4+b(h)*g/2+b(mh)*t*L+V
    fine=fine+(5/16)*(2*en+3*dr*dr*inv2*inv2+drift*drift*t*t*t*inv2)
    rmin=(1-h*t)/b(meanhi);rmax=E/b(meanlo)
    # The curvature/true-label change acts on physical x of period 2 pi/3.
    diag=(5/36)*((b(4/3)*M*9*C+b(3*B)*(3*B))/(b(m)*m*m*m)+b(4.59)*4.59)
    bulk=2*t.sqrt()/ym*M*rmax*fine/(rmin*rmin*b(m)*m)
    face=(2/3)*t*t.sqrt()*yp*M*rmax*diag
    return [hi(bulk),hi(face),hi(bulk+face)]

if __name__=='__main__':
    p=Path(sys.argv[1]);Z=Scalar(p/'meta.json',p/'jets.bin')
    cs=json.loads(Path(sys.argv[2]).read_text())
    result=[cuts(Z,v,i,int(sys.argv[3])) for i,v in enumerate(cs)]
    for i,r in enumerate(result): r['curvatureLabelAndTotalMass']=estimate(r,i)
    print(json.dumps(result,indent=2))
