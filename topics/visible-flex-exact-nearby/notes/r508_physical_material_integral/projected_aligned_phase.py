"""Root-aligned finite difference of the entire signed material phase."""
import json,math,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField
from projected_root_third import T,Pair,lo,mag,bp
def sqrt_p(x):
    b=x.a.sqrt();d=x.b/((x.a+x.b).sqrt()+b);return Pair(b,d)
def vh(z):return Ball.endpoints(np.minimum.reduce([a.c-a.r for a in z]),np.maximum.reduce([a.c+a.r for a in z]))
def inflate(x):return float(x)*(1+2e-12)+1e-18
def fbase(af,interval,side):
    z=af.Z;indexes=np.flatnonzero((z.times[:-1]<=interval[1])&(z.times[1:]>=interval[0]));out=[]
    for i in indexes:
        il=max(interval[0],z.times[i]);ih=min(interval[1],z.times[i+1]);ot=Ball.endpoints(il,ih)-Ball(z.times[i]);h=Ball(z.times[i+1])-Ball(z.times[i]);dt=T([ot,1.,0.,0.]);x=dt*(h.recip())
        def ev(cf):
            ret=T([cf[-1],0,0,0])
            for a in reversed(cf[:-1]):ret=ret*x+a
            return ret
        rows=[]
        for j,cs in enumerate(af.base(i)):
            cf=[cs.at(n+2) for n in range(6)]
            v=(ev([k/((n+1)*(n+2)) for n,k in enumerate(cf)])*dt+cs.at(1))*dt+cs.at(0)
            p=ev([k/(n+1) for n,k in enumerate(cf)])*dt+cs.at(1)
            if side:
                le=Ball(6.)-Ball(5.05);c,d=(af.bubbles[j].at(n) for n in range(2))
                v=v+(dt+(Ball(z.times[i])-6.))*(le*c/140)+le*le*(c/280-d/2520)
                p=p+le*c/140
            rows.append((v,p,ev(cf)))
        out.append(rows)
    assert len(out)>0
    return [[T([vh([z[a][b].a[n] for z in out]) for n in range(4)]) for b in range(3)] for a in range(3)]
def endpoint(af,r,side,zin,t0,t1,core,center=False):
    e=(-1)**side;S=r['rootShift'];root=r['root'];lr=bp(root)+e*Ball.endpoints(t0,t1)+Ball(0.,S+1e-14)
    F=fbase(af,[lo(lr),float(max(lr.hull()))+1e-14],side)
    w0=bp(r['w']);u0=bp(r['u'][0]);wmax=mag(w0)*(1+2e-10);umax=mag(u0)+2e-8
    zv,zp,za,zx,zm,zc=zin
    pmax=inflate(wmax*zp);amax=inflate(wmax*za)
    qmax=inflate(wmax*wmax*zx+umax*pmax)
    pamax=inflate(wmax*wmax*zm+umax*amax)
    aam=inflate(wmax*wmax*zc+umax*pmax)
    z3=(.006914,.015769)[side] if core else 0.
    z0=[[zv,amax,aam],[pmax,pamax,9*pamax],[qmax,9*qmax,81*qmax],[z3,9*z3,81*z3]]
    # q3 globally C2 and piecewise quintic. Its first five real derivative
    # suprema come from R536. Split every crossing of a q3 third-jet jump
    # if one is ever needed. Only core (entirely on one piece) uses it.
    q0=[2.85e-12,3.54e-11,3.07e-9,.000141,1.9391,10088.]
    def field(a,b,N):
        base=F[a][b];A=[];D=[]
        for n in range(N):
            m=b+n
            A.append(base.a[n]*(e**n)+Ball(0.,q0[m]*9**a/math.factorial(n)+1e-16))
            movement=inflate((mag(base.a[n+1])*(n+1)+q0[m+1]*9**a/math.factorial(n))*S)
            D.append(Ball(0.,movement+z0[m][a]/math.factorial(n)+1e-17))
        return Pair(T(A),T(D))
    def mt(A,D,N,sgn=True):
        return Pair(T([bp(A[n])*(e**n if sgn else 1.) for n in range(N)]),T([bp(D[n])*(e**n if sgn else 1.) for n in range(N)]))
    def power_fields(N,lower):
        v,p,a,aa=[field(j,k,N) for j,k in [(0,0),(0,1),(1,0),(2,0)]]
        u=mt(r['u'],r['deltaU'],N);k=mt(r['k'],r['deltaK'],N)
        xx=bp(r['w']);du=[bp(x) for x in r['deltaU']];uu=[bp(x) for x in r['u']];dw=Ball(0.,inflate(wmax*r['dlogW']*(1+2*r['dlogW'])))
        we=[xx];dwj=[dw]
        for i in range(1,N):
            we.append(sum([we[n]*uu[i-1-n] for n in range(i)],Ball(0.))/i)
            dwj.append(sum([dwj[n]*(uu[i-1-n]+du[i-1-n])+we[n]*du[i-1-n] for n in range(i)],Ball(0.))/i)
        w=Pair(T([s*e**n for n,s in enumerate(we)]),T([s*e**n for n,s in enumerate(dwj)]))
        kap=mt(r['kap'],r['deltaKap'],N,False)
        kp=mt([[a*(j+1) for a in r['kap'][j+1]] for j in range(N)],[[a*(j+1) for a in r['deltaKap'][j+1]] for j in range(N)],N,False)
        time=Pair(T([Ball.endpoints(t0,t1)]+([1.] if N>=2 else [])+([0.] if N>=3 else [])),T([0.]*N))
        rt=sqrt_p(kap);R=(1+time*kp/kap)*(.5*e)
        W=2*v-(p*p+a*a)/(w*w);sW=sqrt_p(W)
        C=(aa+u*p)/(w*w)-1;Q=-w*C/sW
        if not lower:return Q*R*R/(8*rt)
        pt,pa=field(0,2,N),field(1,1,N);X=(pt-u*p)/(w*w)-1;M=(pa-u*a)/(w*w);det=X*C-M*M
        g=2*p*det/(W*C)-u;ell=-2*(p*M+a*C)/W;WV=3*det/(W*sW)-k/(w*w*sW)
        B=Q*R*g/(4*rt)+time*(Q*g*g/(8*rt)-w*w*w*WV/(2*rt))-time*time*rt*ell*ell/(8*Q)
        return B
    NA=3 if core else 2;NB=2 if core else 1
    A=power_fields(NA,False).b;B=power_fields(NB,True).b
    def mean(x):
        # Full material angular moment, Jacobian from the actual R497 map.
        return float(((x/af.jac).sum()/af.N).mag())*(1+2e-12)+1e-17
    return [mean(a)*math.factorial(n) for n,a in enumerate(A.a)], [mean(a)*math.factorial(n) for n,a in enumerate(B.a)]
def main():
    folder,physical=map(Path,sys.argv[1:3]);af=AngleField(Scalar(physical/'meta.json',physical/'jets.bin'),int(sys.argv[3]) if len(sys.argv)>3 else 256,arcs=True)
    rays=json.loads((folder/'aligned-collars.json').read_text())
    z=json.loads((folder/'actual-rows.json').read_text());res=[]
    for s,actual in enumerate(rays):
        ref=4.671418214845624 if not s else 6.230920331077978
        cut=ref+(-1)**s*.0009
        # Old and new lengths differ only by r_new-r_old, so first compare
        # at a common length .0009 and then charge the exact end adjustment.
        j=np.searchsorted(z['groups'],ref)-1; zz=z['rows'][j]
        aa,bb=endpoint(af,actual[0],s,zz,0.,0.,True);a0,a1=aa[:2];b0=bb[0]
        # Extend slightly beyond the chosen fixed outer cut to cover both true roots.
        L=.0009
        total=a0*2/(3*L**1.5)+2*(a1+b0)/math.sqrt(L);head=total;core=outer=0.;endTerm=None
        for n,r in enumerate(actual):
            if n>=180:break
            t0=n*.000005;t1=(n+1)*.000005
            assert min(z['groups'][j+1]-ref,ref-z['groups'][j])>.001
            coreRange=t1<=.000020000001
            A,B=endpoint(af,r,s,zz,t0,t1,coreRange)
            if coreRange:
                v=(A[2]+2*B[1])*(math.sqrt(t1)-math.sqrt(t0));core+=v
            else:
                v=(A[1]+a1+B[0]+b0)*2*(1/math.sqrt(t0)-1/math.sqrt(t1));outer+=v
            total+=v
        # At the common material cut use the absolute physical integrand.
        # Q<=1.723*7.56/sqrt(.629); w^3 WV bounded via |det|<=|K|*7.03+.0004.
        # The established endpoint collar k/t provides its denominator.
        r=actual[-1];kmin=r['kap'][0][0]-max(abs(a) for a in r['deltaKap'][0]);kmax=r['kap'][0][1]+max(abs(a) for a in r['deltaKap'][0]);tmin=L-4.0e-10
        Q=1.723*7.56/math.sqrt(.629);Qlo=.998*.386/math.sqrt(7.03);W=.629
        kk=tmin*kmin; kpmax=max(abs(i) for i in r['k'][1])+max(abs(i) for i in r['deltaK'][1])
        detW=(L+4e-10)*kmax/.998**2+.0004/W;g=.4+2*1.514*1.723*detW/.386
        ell=2*1.723*(1.514*1.16+.515*7.56)/W
        D=Q*(kpmax/(2*kk)+g)**2/(8*math.sqrt(kk))+1.723**3*(3*detW/math.sqrt(W)+kmax*(L+4e-10)/(.998**2*math.sqrt(W)))/(2*math.sqrt(kk))+math.sqrt(kmax*(L+4e-10))*ell*ell/(8*Qlo)
        fee=(r['rootShift']+2.0e-14)*D
        # Original and new roots to the same cut contribute two small residual
        # segments. The original binary choice costs <=5e-15 on its own.
        value=(total+fee)*(1+1e-9)/9.42477796076937+1e-12
        res.append(dict(side=s,head=head,core=core,outer=outer,boundary=fee,price=value))
    print(json.dumps(res,indent=2))
if __name__=='__main__':main()
