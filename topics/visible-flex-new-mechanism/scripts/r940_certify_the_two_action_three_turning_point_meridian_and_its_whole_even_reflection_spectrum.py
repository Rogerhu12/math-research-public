"""Directed common physical meridian and two action barriers through all three turns."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_certify_the_complete_third_order_reflection_load_and_both_nonresonant_modes_of_a_thick_closed_base as original
from r940_certify_the_complete_third_order_reflection_load_and_both_nonresonant_modes_of_a_thick_closed_base import polar,exact_polar_integrals,step,box
from r940_certify_the_piecewise_airy_meridian_and_its_fixed_high_frequency_action import Dual,field,bounds
Q=arb

def actions(knots,q):
    positive=[]
    curr=Q(0)
    for j,(a,b) in enumerate(zip(q,q[1:])):
        h=knots[j+1]-knots[j]
        aa=a.v if isinstance(a,Dual) else a
        bb=b.v if isinstance(b,Dual) else b
        if aa>0 and bb>0:
            sa,sb=a.sqrt(),b.sqrt()
            curr=curr+(a+sa*sb+b)*h*2/((sa+sb)*3)
        elif aa<0 and bb>0:curr=curr+b*b.sqrt()*h*2/((b-a)*3)
        elif aa>0 and bb<0:
            curr=curr+a*a.sqrt()*h*2/((a-b)*3)
            positive.append(curr);curr=Q(0)
        elif not (aa<0 and bb<0):raise ArithmeticError('unclear sign')
    return positive[0],curr

def shoot(knots,q,ids,variation,steps,order):
    po=polar(a)
    g=(1-2*a*a).sqrt()
    x=[R,(1-3*a*a)/(2*a*g),po[0],po[1],po[2],po[3],po[4],po[5],*exact_polar_integrals(a)]
    if variation:x.extend([Q(0)]*50)
    qd=[Dual(y,[Q(int(i==j)) for j in ids]) for i,y in enumerate(q)] if variation else q
    for i in range(len(knots)-1):
        width=knots[i+1]-knots[i]
        h=width/steps
        def rhs(v,state,unused,unused2):
            if variation:
                u=[Dual(state[j],[state[10+10*k+j] for k in range(5)]) for j in range(10)]
                left,right=qd[i],qd[i+1]
                f=field(u,left+(right-left)*(v/width))
                return [n.v for n in f]+[n.d[k] for k in range(5) for n in f]
            return field(state,q[i]+(q[i+1]-q[i])*(v/width))
        for j in range(steps):
            x=step(rhs,j*h,x,None,None,h,order)
    if variation:
        x=[Dual(x[j],[x[10+10*k+j] for k in range(5)]) for j in range(10)]
    I=x[8]-x[5]*x[9]/x[7]
    s1,s2=actions(knots,qd)
    ans=[x[1],x[3],I/100,s1-Q.pi()/10,s2-Q.pi()/20]
    return ans

def physical(knots,q,cfg):
    f=R
    slope=(1-3*a*a)/(2*a*(1-2*a*a).sqrt())
    height=knots[-1]
    maxima=[Q(0),Q(0)]
    support=Q(100)
    def take(norm,K,s):
        nonlocal maxima,support
        maxima[0]=max(maxima[0],norm.abs_upper())
        maxima[1]=max(maxima[1],K.abs_upper())
        support=min(support,s.lower())
    for i in range(len(q)-1):
        width=knots[i+1]-knots[i]
        n=96
        h=width/n
        def rhs(t,x,y,z):
            return [x[1],(q[i]+(q[i+1]-q[i])*(t/width))*x[0]]
        for j in range(n):
            v=box(j*h,(j+1)*h)
            Qcell=q[i]+(q[i+1]-q[i])*(v/width)
            # A constant second-order Picard box for true f and f' inside this cell.
            ff=f+Q(0,2*h*(1+slope.abs_upper()))
            DD=slope+Q(0,h*(Qcell*ff).abs_upper())
            if not ff.contains(f+box(0,h)*DD):
                raise ArithmeticError('geometric cell tube')
            den=(1+DD*DD).sqrt()
            y=height-knots[i]-v
            take((ff*ff+y*y).sqrt(),Qcell*ff/den**3,(ff+y*DD)/den)
            take(Q(0),1/(ff*den),(ff+y*DD)/den)
            f,slope=step(rhs,j*h,[f,slope],None,None,h,5)
    hp=2*(1-(1-2*a*a)**Q('1.5'))/(3*B)
    for i in range(2048):
        rr=box(a*i/2048,a*(i+1)/2048)
        t=rr*rr;g=(1-2*t).sqrt();f=2*rr*(1-t)/B
        y=height+hp-2*(1-g**3)/(3*B)
        take((f*f+y*y).sqrt(),B/((1-t)**2*g),(2*rr*g*f+(1-3*t)*y)/(1-t))
    return {'world_norm_upper':str(maxima[0]),'absolute_curvature_upper':str(maxima[1]),'support_lower':str(support),
            'passes':bool(2*maxima[0]<Q('6.82') and maxima[1]*Q('.73')<1 and support>Q('.73'))}

def spectrum(x,q,cfg):
    slope=[(b-a)/(r-l) for l,r,a,b in zip(x,x[1:],q,q[1:])]
    turns=[j for j in range(len(slope)) if q[j]*q[j+1]<0]
    if len(turns)!=3:raise ValueError('expected three simple turns')
    i1,i2,i3=turns
    # Use interval-valued end values, not upper endpoints, for every lower denominator.
    Z=[2*(q[i] if q[i]>0 else q[i+1])**Q('1.5')/(3*abs(slope[i])) for i in turns]
    def pos(start,end):
        E=Q(0)
        for j in range(start,end):
            E+=5*abs(slope[j])*abs(q[j]**Q('-1.5')-q[j+1]**Q('-1.5'))/24
        return E
    def jumps(start,end):
        return sum(abs(slope[j]-slope[j-1])/(4*q[j]**Q('1.5')) for j in range(start,end+1))
    E1=5/(36*Z[0])+5/(36*Z[1])+pos(i1+1,i2)+jumps(i1+1,i2)
    E2=5/(36*Z[2])+pos(i3+1,len(slope))+jumps(i3+1,len(slope)-1)+abs(slope[-1])/(4*q[-1]**Q('1.5'))
    S1=Q.pi()/10;S2=Q.pi()/20
    def admixture(j,nu):
        i=turns[j];X=-(q[i] if q[i]<0 else q[i+1])*(nu/abs(slope[i]))**(Q(2)/3)
        a,ad,b,bd=X.airy()
        return max((a/b).abs_upper(),(ad/bd).abs_upper())*(5/(36*nu*Z[j])).exp()
    for N in range(32,20002,2):
        nu=Q(N*N-1).sqrt()
        u=admixture(0,nu);v=admixture(2,nu)
        if not(u<1 and v<1):continue
        e1=u.asin()+E1/nu+S1/(N+nu)
        e2=v.asin()+E2/nu+S2/(N+nu)
        if not(e1<S1 and e2<S2):continue
        gap=(S1-e1).sin()-admixture(1,nu)
        if gap>0:break
    else:raise ArithmeticError('cutoff beyond search range')
    print('UNIFORM_THREE_TURN_TAIL',N,bounds(gap),bounds(S2-e2),flush=True)
    def riccati(r,k2,dt,nu):
        k=k2.sqrt();z=(nu*k*dt).tanh()
        return k/z if r is None else k*(r+k*z)/(k+r*z)
    def trace(n,ref,exactinitial):
        nu=Q(n*n-1).sqrt()
        lo=Q(0);hi=None
        if exactinitial:
            xx=2*a*a;aa=Q(n+1)/2;bb=Q(n-2)/2;cc=Q(n+1)
            term=Q(1);F=Q(1);Fp=Q(0);cap=4*n+96
            for j in range(1,cap+1):
                term*=xx*(aa+j-1)*(bb+j-1)/((cc+j-1)*j);F+=term;Fp+=j*term/xx
            nxt=term*xx*(aa+cap)*(bb+cap)/((cc+cap)*(cap+1))
            if not xx*(1+Q(n+1)/(2*cap))**2*(1+Q(1)/cap)<Q('.8'):raise ArithmeticError('hypergeometric tail')
            F+=Q(0,5*nxt.abs_upper());Fp+=Q(0,5*(cap+1)*nxt.abs_upper()/xx)
            init=((n+1)/a+4*a*Fp/F)*B/(4*a*(1-2*a*a).sqrt()*nu)
            lo,hi=init.lower(),init.upper()
        for j in range(i1):
            h=(x[j+1]-x[j])/ref
            for l in range(ref):
                left=-q[j]-(q[j+1]-q[j])*l/ref;right=-q[j]-(q[j+1]-q[j])*(l+1)/ref
                lo=riccati(lo,min(left.lower(),right.lower()),h,nu).lower()
                hi=riccati(hi,max(left.upper(),right.upper()),h,nu).upper()
        C,D,A,BB=Q(1),Q(0),Q(0),Q(1)
        for j in range(i1,len(slope)):
            m=slope[j]
            sg=1 if m>0 else -1 if m<0 else 0
            if not sg:raise ArithmeticError('uncertain affine slope')
            fac=-(nu/abs(m))**(Q(2)/3);vel=-sg*(abs(m)/nu)**(Q(1)/3)
            z,zd,t,td=(fac*q[j]).airy();w,wd,v,vd=(fac*q[j+1]).airy()
            ca=Q.pi()*(w*td-v*zd);cb=Q.pi()*(v*z-w*t)/vel
            da=Q.pi()*vel*(wd*td-vd*zd);db=Q.pi()*(vd*z-wd*t)
            C,D,A,BB=ca*C+cb*A,ca*D+cb*BB,da*C+db*A,da*D+db*BB
        ex=(A+BB*lo).union(A+BB*hi);val=(C+D*lo).union(C+D*hi)
        return ex.abs_lower()/(ex.abs_upper()+val.abs_upper())
    misses=[];worst=Q(1);arg=None
    for n in range(4,N,2):
        rg=trace(n,12,False)
        if not rg>0:rg=trace(n,96,True)
        if not rg>0:misses.append(n)
        elif rg<worst:worst=rg;arg=n
    return dict(cutoff=N,finite_misses=misses,finite_worst=[arg,str(worst)],gap=bounds(gap),terminal=bounds(S2-e2))


def main():
    global R,a,B
    cfg=json.loads(Path(sys.argv[1]).read_text(),parse_float=str)
    x=list(map(Q,cfg['d']));q=list(map(Q,cfg['q']));ids=cfg['ids']
    ctx.prec=192;a=Q(cfg['a']);R=Q(cfg['R']);B=2*a*(1-a*a)/R
    original.a=a;original.R=R;original.B=B
    q[0]=-B*(1-a*a)/(8*a**3*(1-2*a*a)**2*R)
    out={};path=Path('two-action-meridian-certificate.json')
    st=cfg['steps'];order=cfg['order']
    raw=shoot(x,q,ids,True,st,order)
    mid=np.array([[float(z.mid()) for z in y.d] for y in raw]);C=[[Q(str(t)) for t in row] for row in np.linalg.inv(mid)]
    center=[x.v for x in raw];out['center']=[bounds(v) for v in center]
    print('TRUE_FIVE_ROOT_CENTER',out['center'],flush=True);path.write_text(json.dumps(out))
    for er in cfg['radii']:
        eps=Q(er);th=q.copy()
        for i in ids:th[i]+=Q(0,eps)
        F=shoot(x,th,ids,True,st,order)
        corr=[-sum(C[i][k]*center[k] for k in range(5)) for i in range(5)]
        mat=[[Q(int(i==j))-sum(C[i][k]*F[k].d[j] for k in range(5)) for j in range(5)] for i in range(5)]
        dlt=[u+Q(0,eps*sum(v.abs_upper() for v in row)) for u,row in zip(corr,mat)]
        print('FIVE_DIMENSIONAL_FIXED_POINT',er,[bounds(d) for d in dlt],flush=True)
        if all(v.abs_upper()<eps for v in dlt):
            th=q.copy()
            for i,t in zip(ids,dlt):th[i]+=t
            out.update(radius=er,coordinates=[bounds(th[i]) for i in ids])
            path.write_text(json.dumps(out));break
    else:
        out['unresolved_root']=True;path.write_text(json.dumps(out));return
    G=physical(x,th,cfg);out['geometry']=G
    print('DIRECTED_TWO_ACTION_BASE_GEOMETRY',G,flush=True);path.write_text(json.dumps(out))
    if not G['passes']:return
    ctx.prec=384
    out['spectrum']=spectrum(x,th,cfg);path.write_text(json.dumps(out))
    print('TRUE_ALL_EVEN_THREE_TURN_REFLECTION',out['spectrum'],flush=True)

if __name__=='__main__':main()
