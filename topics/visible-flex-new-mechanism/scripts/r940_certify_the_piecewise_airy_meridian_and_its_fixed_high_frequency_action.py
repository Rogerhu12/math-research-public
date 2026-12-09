"""Validated full-meridian coefficients and the complete homogeneous angular spectrum."""
import json
import sys
from pathlib import Path
from flint import arb,ctx
from r940_certify_the_complete_third_order_reflection_load_and_both_nonresonant_modes_of_a_thick_closed_base import R,a,B,polar,exact_polar_integrals,step,box
ctx.prec=192
Q=arb

class Dual:
    def __init__(self,value,gradient):
        self.v=value
        self.d=gradient
    def __add__(self,b):
        if isinstance(b,Dual):return Dual(self.v+b.v,[x+y for x,y in zip(self.d,b.d)])
        return Dual(self.v+b,self.d)
    __radd__=__add__
    def __neg__(self):
        return Dual(-self.v,[-x for x in self.d])
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return -self+b
    def __mul__(self,b):
        if isinstance(b,Dual):
            return Dual(self.v*b.v,[x*b.v+self.v*y for x,y in zip(self.d,b.d)])
        return Dual(self.v*b,[x*b for x in self.d])
    __rmul__=__mul__
    def inverse(self):
        inv=1/self.v
        return Dual(inv,[-x*inv*inv for x in self.d])
    def __truediv__(self,b):
        return self*(b.inverse() if isinstance(b,Dual) else Q(1)/b)
    def __rtruediv__(self,b):
        return self.inverse()*b
    def sqrt(self):
        r=self.v.sqrt()
        return Dual(r,[x/(2*r) for x in self.d])

def field(x,q):
    f,D,A,U,b,p,bh,ph,Ib,Ih=x
    inv=f.inverse() if isinstance(f,Dual) else 1/f
    fdd=q*f
    W=-(D*A*3+f*U)/4
    aa=(A*A*Q(9)/4+W*W*4)*inv/4
    ad=(A*U*Q(9)/2-W*D*U*8)*inv/4-aa*D*inv
    c0=U*U*(D*D+Q(5)/4)/2
    c4=U*U*(D*D+Q(3)/4)/2
    b4=U*(-A*Q(3)/2+D*W*2)/2
    def lower(b,p,hom):
        u0=0 if hom else -aa
        u0d=0 if hom else -ad
        w0d=0 if hom else -D*u0d-c0/2
        u4=b if hom else b+aa
        v4=-b/4
        w4=p-D*u4
        bd=(D*b-p*16+(0 if hom else b4*4))*inv
        pd=fdd*u4-(0 if hom else c4/2)
        ud=bd if hom else bd+ad
        vd=-bd/4
        wd=-D*ud-(0 if hom else c4/2)
        rt=-A*Q(3)/2
        zt=-W*2
        rt4=-u4*4-v4
        zt4=-w4*4
        aq=rt*rt4+zt*zt4
        cq=U*2*(u0d+ud/2-vd/4-D*(w0d+wd/2))
        bq=U*(rt4-u0+(u4+v4*4)/2-D*zt4)/2+rt*(u0d-ud/2)+zt*(w0d-wd/2)
        di=A*inv*2*(cq+q*aq)-(U*inv-A*D*inv*inv)*2*bq
        return bd,pd,di
    db,dp,di=lower(b,p,False)
    dh,dq,dj=lower(bh,ph,True)
    return [D,fdd,U,-q*A*3,db,dp,dh,dq,di,dj]

def action(knots,values):
    total=0
    for j,(a,b) in enumerate(zip(values,values[1:])):
        aa=a.v if isinstance(a,Dual) else a
        bb=b.v if isinstance(b,Dual) else b
        h=knots[j+1]-knots[j]
        if aa<0 and bb<0:continue
        if aa<0 and bb>0:
            total+=b*b.sqrt()*h*2/((b-a)*3)
        elif aa>0 and bb>0:
            sa,sb=a.sqrt(),b.sqrt()
            total+=(a+sa*sb+b)*h*2/((sa+sb)*3)
        else:raise ArithmeticError('uncertain or additional turning point')
    return total

def shoot(knots,q,ids,variation,steps,order):
    po=polar(a)
    g=(1-2*a*a).sqrt()
    x=[R,(1-3*a*a)/(2*a*g),po[0],po[1],po[2],po[3],po[4],po[5],*exact_polar_integrals(a)]
    if variation:x.extend([Q(0)]*40)
    qd=[Dual(y,[Q(int(i==j)) for j in ids]) for i,y in enumerate(q)] if variation else q
    for i in range(len(knots)-1):
        width=knots[i+1]-knots[i]
        h=width/steps
        def rhs(v,state,unused,unused2):
            if variation:
                u=[Dual(state[j],[state[10+10*k+j] for k in range(4)]) for j in range(10)]
                left,right=qd[i],qd[i+1]
                f=field(u,left+(right-left)*(v/width))
                return [n.v for n in f]+[n.d[k] for k in range(4) for n in f]
            return field(state,q[i]+(q[i+1]-q[i])*(v/width))
        for j in range(steps):
            x=step(rhs,j*h,x,None,None,h,order)
    if variation:
        x=[Dual(x[j],[x[10+10*k+j] for k in range(4)]) for j in range(10)]
    I=x[8]-x[5]*x[9]/x[7]
    ans=[x[1],x[3],I/100,action(knots,qd)-2*Q.pi()/15]
    return ans

def bounds(v):
    return [str(v.lower()),str(v.upper())]

def certificate(cfg,knots,values,ids,out):
    C=[[Q(x) for x in row] for row in cfg['inverse']]
    center=shoot(knots,values,ids,False,cfg['steps'],cfg['order'])
    out['center']=[bounds(x) for x in center]
    print('TRUE_FOUR_CENTER_RESIDUALS',out['center'],flush=True)
    checkpoint=Path('piecewise-reflection-certificate.json')
    checkpoint.write_text(json.dumps(out,indent=2))
    for radius in cfg['radii']:
        e=Q(radius)
        thick=values.copy()
        for j in ids:thick[j]+=Q(0,e)
        g=shoot(knots,thick,ids,True,cfg['steps'],cfg['order'])
        d=[[-sum(C[i][k]*g[k].d[j] for k in range(4))+int(i==j) for j in range(4)] for i in range(4)]
        correction=[-sum(C[i][k]*center[k] for k in range(4)) for i in range(4)]
        bound=[(correction[i].abs_upper()+e*sum(t.abs_upper() for t in d[i])).abs_upper() for i in range(4)]
        print('DIRECTED_FOUR_PARAMETER_FIXED_POINT',radius,[str(x) for x in bound],flush=True)
        if all(x<e for x in bound):
            out['certified_parameter_radius']=radius
            out['actual_offsets']=[bounds(correction[i]+Q(0,e*sum(t.abs_upper() for t in d[i]))) for i in range(4)]
            for j,rad in zip(ids,bound):thick[j]=values[j]+Q(0,rad)
            checkpoint.write_text(json.dumps(out,indent=2))
            return thick
    return None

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
            'passes':bool(maxima[0]<Q('3.35') and maxima[1]*Q('.67')<1 and support>Q('.67'))}

def spectrum(x,q,cfg):
    crossing=next(j for j in range(len(q)-1) if q[j]<0 and q[j+1]>0)
    c=crossing+1
    slope=[(q[j+1]-q[j])/(x[j+1]-x[j]) for j in range(len(q)-1)]
    m=slope[crossing]
    S1=2*q[c]*q[c].sqrt()/(3*m)
    E=5/(36*S1)
    for i in range(c,len(slope)):
        a,b=q[i],q[i+1]
        E+=5*abs(slope[i])*abs(1/(a*a.sqrt())-1/(b*b.sqrt()))/24
        E+=abs(slope[i]-slope[i-1])/(4*a*a.sqrt())
    E+=abs(slope[-1])/(4*q[-1]*q[-1].sqrt())
    target=2*Q.pi()/15
    prior=cfg.get('restored_spectrum')
    cutoff=prior['all_modes_above'] if prior else None
    for n in ([] if prior else range(80,1002,2)):
        nu=Q(n*n-1).sqrt()
        X=-q[crossing]*(nu/m)**(Q(2)/3)
        ai,aip,bi,bip=X.airy()
        r=max((ai/bi).abs_upper(),(aip/bip).abs_upper())
        s=r*(5/(36*nu*S1)).exp()
        if s>=1:continue
        err=target/(n+nu)+E/nu+s.asin()
        if err<Q.pi()/60:
            cutoff=n
            break
    if cutoff is None:raise ArithmeticError('the global high-mode error bound does not close')
    if not prior:print('UNIFORM_ANGULAR_TAIL',cutoff,'error',str(err),'pi/60',str(Q.pi()/60),flush=True)
    def riccati(r,w,dt,nu):
        k=w.sqrt()
        z=(nu*k*dt).tanh()
        if r is None:return k/z
        return k*(r+k*z)/(k+r*z)
    def trace(n,ref):
        nu=Q(n*n-1).sqrt()
        lo=Q(0);hi=None
        for j in range(crossing):
            width=x[j+1]-x[j]
            for it in range(ref):
                left=-q[j]-(q[j+1]-q[j])*it/ref
                right=-q[j]-(q[j+1]-q[j])*(it+1)/ref
                kl=min(left.lower(),right.lower());kh=max(left.upper(),right.upper())
                lo=riccati(lo,kl,width/ref,nu).lower()
                hi=riccati(hi,kh,width/ref,nu).upper()
        C,D,A,B=Q(1),Q(0),Q(0),Q(1)
        for j in range(crossing,len(slope)):
            m=slope[j]
            if m>0:sg=1
            elif m<0:sg=-1
            else:raise ArithmeticError('affine potential slope interval crosses zero')
            factor=-(nu/abs(m))**(Q(2)/3)
            velocity=-sg*(abs(m)/nu)**(Q(1)/3)
            a0,a0p,b0,b0p=(factor*q[j]).airy()
            a1,a1p,b1,b1p=(factor*q[j+1]).airy()
            # Fundamental matrices use (u,u'/nu); their determinant is velocity/pi.
            l=Q.pi()*(a1*b0p-b1*a0p)
            m01=Q.pi()*(b1*a0-a1*b0)/velocity
            l10=Q.pi()*velocity*(a1p*b0p-b1p*a0p)
            l11=Q.pi()*(b1p*a0-a1p*b0)
            C,D,A,B=l*C+m01*A,l*D+m01*B,l10*C+l11*A,l10*D+l11*B
        slope_exit=(A+B*lo).union(A+B*hi)
        val_exit=(C+D*lo).union(C+D*hi)
        return slope_exit.abs_lower()/(slope_exit.abs_upper()+val_exit.abs_upper())
    misses=[]
    worst=(Q(1),None)
    for n in (prior['finite_misses'] if prior else range(4,cutoff,2)):
        out=trace(n,16)
        if not out>0:out=trace(n,128)
        if not out>0 and prior:out=trace(n,1024)
        if not out>0:misses.append(n)
        elif out.lower()<worst[0]:worst=(out.lower(),n)
    return {'all_modes_above':cutoff,'tail_angle_error_upper':(prior['tail_angle_error_upper'] if prior else str(err.upper())),'strict_tail_gap_lower':(prior['strict_tail_gap_lower'] if prior else str((Q.pi()/60-err).lower())),'finite_misses':misses,'finite_minimum_normalized_derivative':[str(worst[0]),worst[1]]}

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    path=Path('piecewise-reflection-certificate.json')
    x=list(map(Q,cfg['knots']))
    q=list(map(Q,cfg['potential']))
    q[0]=-B*(1-a*a)/(8*a**3*(1-2*a*a)**2*R)
    ids=cfg['indices']
    prior=None
    if cfg.get('only_finite_misses'):
        prior=json.loads(Path('prior/piecewise-reflection-certificate.json').read_text())
        if len(prior['spectrum']['finite_misses'])!=32 or not prior['physical']['passes']:
            raise ValueError('unexpected first-stage certificate')
        cfg['restored_spectrum']=prior['spectrum']
    out={}
    thick=certificate(cfg,x,q,ids,out)
    path.write_text(json.dumps(out,indent=2))
    if thick is None:
        print('FOUR_PARAMETER_CERTIFICATE_UNRESOLVED',flush=True)
        return
    geo=prior['physical'] if prior else physical(x,thick,cfg)
    out['physical']=geo
    path.write_text(json.dumps(out,indent=2))
    print('WHOLE_AIRY_MERIDIAN_GEOMETRY',geo,flush=True)
    out['spectrum']=spectrum(x,thick,cfg)
    path.write_text(json.dumps(out,indent=2))
    if prior:out['prior_finite_positive']=prior['spectrum']['finite_minimum_normalized_derivative']
    path.write_text(json.dumps(out,indent=2))
    print('ALL_INTEGER_EVEN_HOMOGENEOUS_MODES',out['spectrum'],flush=True)

if __name__=='__main__':main()
