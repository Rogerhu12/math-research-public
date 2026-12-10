"""Dyadic Taylor remainder and linear defect of the specified bordered response."""
import argparse,gzip,hashlib,json,math
from fractions import Fraction
from pathlib import Path

Q=1<<100
GEOM='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
SLOTS='d7c752bb33a6af11198b558fc1993a228d363768e218bac2d058c57633f33f6e'
def ceil(x,y):return (x+y-1)//y
def upper(x):
    f=Fraction(x);return ceil(f.numerator*Q,f.denominator)
def lower(x):
    f=Fraction(x);return (f.numerator*Q)//f.denominator
def mul(*xs):
    n=Q
    for x in xs:n=ceil(n*x,Q)
    return n
def quo(x,y):return ceil(x*Q,y)
def sq(x):return mul(x,x)
def sqrt(x):return math.isqrt(x*Q)+1
def pretty(x,n=18):
    m=ceil(x*10**n,Q)
    return f"{m//10**n}.{m%10**n:0{n}d}"
def expu(t):
    if t>upper('.005'):raise ValueError('large log metric')
    e=b=Q
    for k in range(1,15):
        b=ceil(mul(b,t),k);e+=b
    return e+2*ceil(mul(b,t),15)

def j(x,d=0,dd=0):return x,d,dd
def add(*jets):return tuple(map(sum,zip(*jets,strict=True)))
def times(a,b):
    x,d,e=a; y,f,g=b
    return mul(x,y),mul(x,f)+mul(d,y),mul(x,g)+2*mul(d,f)+mul(e,y)
def prod(*jets):
    x=j(Q)
    for a in jets:x=times(x,a)
    return x
def top(a,b):return b,a[1],a[2]
def inv(w,low,twice):
    if low<=0:raise ValueError('lost square-root branch')
    sqrtlow=math.isqrt(low*Q)
    y=quo(Q,low if twice==2 else sqrtlow)
    if twice==3:y=quo(y,low)
    d=ceil(twice*quo(y,low),2);dd=ceil((twice+2)*quo(d,low),2)
    return j(y,mul(d,w[1]),mul(d,w[2])+mul(dd,w[1],w[1]))

def cell(row,jet):
    G,B=row['G'],row['B']; w,iw=upper(G['w']),upper(G['iw']);w2=sq(w);iw2=sq(iw)
    hg,hp,ha,hs,hm,hc=map(upper,jet[:6])
    hp=min(hp,mul(w,upper(jet[6])));ha=min(ha,mul(w,upper(jet[7])))
    dhp=mul(w,hp);dha=mul(w,ha)
    eta=upper('6.844603e-14');xi=upper('1.879753e-8');lam=upper('0.00341796875')
    g=mul(eta,upper(G['g']))+mul(xi,lam,lam)*G['shell']
    gp=mul(eta,upper('24.2'))*G['active']+mul(xi,lam)*G['shell']
    g1=mul(iw,gp);g2=mul(eta,upper('2502'))*G['active']+mul(xi,iw2)*G['shell']
    x0=upper(B['X'])+upper('.010301');m0=upper(B['M'])+upper('.00001801');c0=upper(B['C'])+upper('.00001001')
    p0,a0,v0=map(upper,['1.54','.72','2.23']);k0=upper(G['K'])
    W0=upper('7.2781');wmin=lower(G['W']);f0=upper(row['F'][1]);j0=upper(G['J'])
    e=expu(2*g);change=mul(2*g,e)
    X0=j(x0+Q); C0=j(c0+Q); M0=j(m0)
    V=j(v0+hg,hg);P=j(p0+hp,hp);A=j(a0+ha,ha)
    E=j(e,mul(2*g,e),mul(4*g,g,e))
    def hess(start,increment,gradient,offset):
        dx=mul(change,start[0])+mul(e,increment+mul(g1,gradient[0]))
        H=prod(E,add(start,j(increment,increment),times(j(g1,g1),gradient)))
        return top(H,start[0]-offset+dx),dx
    X,dx=hess(X0,hs,P,Q);C,dc=hess(C0,hc,P,Q);M,dm=hess(M0,hm,A,0)
    dk=mul(change,k0)+mul(e,g2)
    K=top(prod(E,add(j(k0),j(g2,g2))),k0+dk)
    dw=2*hg+mul(change,sq(p0)+sq(a0))+mul(e,mul(hp,2*p0+hp)+mul(ha,2*a0+ha))
    W=top(add(times(j(2*Q),V),times(E,add(times(P,P),times(A,A)))),W0+dw)
    J=inv(W,wmin-dw,3);L=inv(W,wmin-dw,2)
    df=mul(c0,dx)+mul(x0,dc)+mul(dx,dc)+2*mul(m0,dm)+sq(dm)+mul(k0,dw)+mul(dk,W0+dw)
    F=top(add(times(X,C),times(M,M),times(K,W)),f0+df)
    area=times(j(w2),E);N=prod(area,J,F)
    r=add(prod(J,C,j(dhp)),prod(J,M,j(dha)),times(inv(W,wmin-dw,1),j(gp)))
    a=add(prod(J,M,j(dhp)),prod(J,X,j(dha)))
    metric_curvature=add(j(k0),j(g2,g2))
    z=add(prod(j(2*mul(hg,w2)),J,metric_curvature),prod(j(3*hg),N,L),
          prod(j(mul(gp,w)),J,add(times(P,C),times(A,M))),
          prod(j(2*g),area,J,add(X,C,prod(j(2*Q),K,V))),
          prod(j(g),N,add(j(Q),prod(j(6*Q),V,L))))
    # Complete first-order difference, at the anchor, between raw and type-corrected weak rows.
    chi=int(G['chi']);invC=quo(Q,lower('.242'))
    angle_type=mul(j0,f0,invC,dha)*chi
    value_type=mul(w2,j0,f0,2*mul(g,Q+invC)+mul(gp,iw,p0,invC))*chi
    # Reuse the single true material H1 norm of the entire selected field for
    # both gradient channels at once. Keep the weak value and metric terms local.
    c=times(J,C); mm=times(J,M); xx=times(J,X)
    slope=sqrt(sq(c[1])+2*sq(mm[1])+sq(xx[1]))
    linear_slope=sqrt(sq(c[0])+2*sq(mm[0])+sq(xx[0]))
    rm=times(inv(W,wmin-dw,1),j(gp))
    return [ceil(N[2],2),ceil(r[1],2),ceil(a[1],2),ceil(z[1],2),angle_type,value_type,N[1],r[0],a[0],z[0],ceil(slope,2),ceil(rm[1],2),linear_slope,rm[0],j0,invC,dha,w2,2*mul(g,Q+invC)+mul(gp,iw,p0,invC),chi,dx,dm,dc,dk,dw,wmin-dw,g]

def verify(path,sha):
    b=path.read_bytes()
    if hashlib.sha256(b).hexdigest()!=sha:raise ValueError('different physical input: '+path.name)
    return b

def angular_debt(data,T):
    # Differentiate the unprojected original Gauss distribution only in angle.
    # On the two complex feet, Parseval bounds the L2 mass of |j|>2600.
    n=3*2600; strip=lower('.005'); weak=upper('1.220e-15')
    length=upper(Fraction(data['nodes'][-1])-Fraction(data['nodes'][0]))
    pos=mul(n*Q,strip)-2  # integer lower bound suffices for the exponential tail
    term=es=Q
    for k in range(1,101):
        term=(term*pos)//(Q*k);es+=term
    deriv=n*weak+quo(mul(upper('.79'),sqrt(2*length)),es)
    high=upper('.000791965');width=lower('.00114')
    inv=quo(Q,lower('.242'));ia=quo(inv,strip);iaa=quo(2*ia,strip)
    kset=[]; budgets=[]
    if length>16*Q:raise ValueError('changed meridian length')
    for i,(row,r) in enumerate(zip(data['rows'],T,strict=True)):
        g=row['G']
        if not g['chi']: continue
        w=upper(g['w']); iw=upper(g['iw']); u=upper(g['u']);K=upper(g['K'])
        w2=sq(w); t=upper(r['physical'][7]);ttime=upper(r['physical'][6])
        st=upper(r['physical'][4]);tt=upper(r['physical'][5])
        td=st+mul(u,t);ta=tt+mul(u,ttime)
        # The high term is the entire stipulated two-direction scalar. The finite
        # low Hessian is bounded on the real axis by its measured total plus high.
        # For a genuine spatial angular derivative these are UNIFORM cell suprema.
        sa=1062*(st+high)+quo(high,width);aa=1062*(tt+high)+quo(high,width)
        tda=sa+mul(u,ta);taa=aa+mul(u,st+mul(u,t))
        X,C,M=map(upper,['8.217','12.252','1.476'])
        pt=mul(upper('1.54'),w)
        vta=mul(w2,M)+mul(u,w,upper('.72'))
        ct=quo(M,strip)+mul(u,X+C)+mul(K,pt)
        cta=quo(2*quo(M,strip),strip)+mul(u,quo(X+C,strip))+mul(K,vta)
        it=mul(inv,inv,ct)
        ita=2*mul(inv,ia,ct)+mul(inv,inv,cta)
        eta=upper('6.844603e-14');xi=upper('1.879753e-8');lam=upper('0.00341796875')
        gm=mul(eta,upper(g['g']))+mul(xi,lam,lam)*g['shell']
        gp=mul(eta,upper('24.2'))*g['active']+mul(xi,lam)*g['shell']
        gpp=mul(eta,upper('2502'),w2)*g['active']+xi*g['shell']
        v=mul(upper('1.54'),iw);vt=X+Q+mul(u,v);va=M+mul(u,upper('.72'),iw)
        ramp=upper('8.1')
        a=mul(t,inv);at=mul(ramp,t,inv)+mul(td,inv)+mul(t,it);ax=mul(ta,inv)+mul(t,ia)
        axt=mul(ramp,ax)+mul(tda,inv)+mul(td,ia)+mul(ta,it)+mul(t,ita)
        axx=mul(taa,inv)+2*mul(ta,ia)+mul(t,iaa)
        b=2*mul(gm,Q+inv)+mul(gp,v,inv)
        bt=mul(ramp,b)+2*mul(gp,Q+inv)+2*mul(gm,it)+mul(gpp,v,inv)+mul(gp,vt,inv)+mul(gp,v,it)
        bx=2*mul(gm,ia)+mul(gp,va,inv)+mul(gp,v,ia)
        # Multiplication by c acts on (z_t,z_theta,z); Frobenius dominates its norm.
        norm1=sqrt(3*sq(a)+sq(at)+sq(ax))
        norm0=sqrt(3*sq(b+ax)+sq(bt+axt)+sq(bx+axx))
        kset.append(i);budgets.append((norm1,norm0))
    return {'gaussAngularDerivativeDual':pretty(deriv),'cutoffCells':len(kset),
            'alphaMultiplicationOnH1':pretty(max(x[0] for x in budgets)),
            'betaMinusAngularAlphaMultiplicationOnH1':pretty(max(x[1] for x in budgets)),
            'wholeAngularRawTypedWeakDebt':pretty(mul(deriv,max(x[0] for x in budgets))+mul(weak,max(x[1] for x in budgets)))}

def physical_cap(north):
    # The piecewise-C2 radial Hermite sleeve is part of this field.
    # Use |h_t|,|h_theta| <= w^2 k from the last two published slots.
    k=upper('.000694849' if north else '.000213654')
    wc=upper('.0097334' if north else '.01831566')
    cutU=upper('.000184206648' if north else '.000035937466')
    mean=upper('6.153486e-12' if north else '1.098486e-12')
    cutscale=upper('.00012749' if north else '.000710')
    umin=lower('.9997')
    h=mul(sq(upper('2.12')),mean)+ceil(mul(cutscale,cutU),6)+quo(mul(k,sq(wc)),2*umin)
    g=upper('8.461e-14') if north else 0
    e=expu(2*g); E=j(e,mul(2*g,e),mul(4*g,g,e)); ch=mul(2*g,e)
    K0=sq(upper('1.021')); Z0=mul(upper('2.124'),upper('1.021'))
    v0=upper('2.27');gr0=upper('.147')
    hp=mul(wc,k)
    p=j(gr0+hp,hp);v=j(v0+h,h)
    def entry(base,off):
        delta=mul(ch,base+off)+mul(e,k)
        return top(prod(E,j(base+off+k,k)),base+delta),delta
    X,dx=entry(Z0,Q);M,dm=entry(Z0,0);C,dc=entry(Z0,Q)
    K=times(E,j(K0));dk=mul(ch,K0)
    dw=2*h+mul(ch,sq(gr0))+2*mul(e,hp,2*gr0+hp)
    W=top(add(prod(j(2*Q),v),prod(j(2*Q),E,p,p)),sq(upper('2.124'))+dw)
    lo=lower(Fraction('2.087')**2)-dw
    J=inv(W,lo,3);Wi=inv(W,lo,2)
    # F=0 identically on both original disks, before the change.
    dF=mul(Z0,dx+dc+2*dm)+mul(dx,dc)+sq(dm)+mul(K0,dw)+mul(dk,W[0])
    F=top(add(times(X,C),times(M,M),times(K,W)),dF)
    N=prod(E,J,F)
    cx,mx,xx=[times(J,a) for a in (C,M,X)]
    grad=mul(k,sqrt(2*Q),sqrt(sq(cx[1])+2*sq(mx[1])+sq(xx[1])))
    value=add(prod(j(2*mul(h,K0)),J),prod(j(3*h),N,Wi),
              prod(j(2*g),E,J,add(X,C,prod(j(2*Q),K,v))),
              prod(j(g),N,add(j(Q),prod(j(6*Q),v,Wi))))
    # sqrt integral w^4 and sqrt integral w^2 in actual outward conformal time.
    l4=quo(sq(wc),math.isqrt(4*umin*Q));l2=quo(wc,math.isqrt(2*umin*Q))
    weak=ceil(sqrt(sq(mul(l4,grad))+sq(mul(l2,value[1]))),2)
    lin=mul(k,sqrt(2*Q),sqrt(sq(cx[0])+2*sq(mx[0])+sq(xx[0])))
    pathweak=sqrt(sq(mul(l4,lin))+sq(mul(l2,value[0])))
    return {'height':pretty(h),'positiveWLower':pretty((lo*10**12//Q)*Q//10**12),
            'strongTaylorDensityPerPhysicalArea':pretty(ceil(N[2],2)),
            'strongTaylorPhysicalL2':pretty(ceil(mul(l2,N[2]),2)),
            'weakTaylorPhysicalH1Dual':pretty(weak),'weakPathIncrementPhysicalH1Dual':pretty(pathweak)},weak,pathweak
def run(geom,table):
    G=json.loads(gzip.decompress(verify(geom,GEOM)));T=json.loads(verify(table,SLOTS))
    if [r['cell'] for r in T]!=list(range(4119)) or len(G['nodes'])!=4120:raise ValueError('different physical grid')
    result=[cell(r,t['physical']) for r,t in zip(G['rows'],T,strict=True)]
    hs=[upper(Fraction(b)-Fraction(a)) for a,b in zip(G['nodes'],G['nodes'][1:])]
    def L2(ix):
        return sqrt(sum(mul(h,sum(sq(r[k]) for k in ix)) for h,r in zip(hs,result)))
    shape=[upper('.5'),upper('.5')]+[sqrt(quo(Q,upper(str(2*k+1)))+quo(Q,upper(str(2*k-3))))//(2*k-1)+1 for k in range(2,7)]
    moments=[max(mul(h,r[0],a) for h,r in zip(hs,result)) for a in shape]
    z=sqrt(sum(ceil(mul(h,h,h,sq(r[0])),12) for h,r in zip(hs,result)))
    H=upper('1.000970e-8')
    # Maximal common operator above a selected threshold is paid by the
    # local jet magnitudes. The below-threshold part uses H once.
    def gradient_energy(col):
        gains=[r[col] for r in result]; vals=[]
        local=[]
        for geo,tr in zip(G['rows'],T):
            w=upper(geo['G']['w']); u=tr['physical']
            local.append(sum(sq(min(mul(w,upper(u[k])),mul(w,w,upper(u[k+5])))) for k in (1,2)))
        for j in range(129):
            level=ceil(max(gains)*j,128)
            rem=sum(mul(h,max(0,sq(c)-((level*level)//Q)),v) for h,c,v in zip(hs,gains,local))
            vals.append(sqrt(mul(sq(level),sq(H))+rem))
        return min(vals)
    folded_grad=gradient_energy(10)
    nonlinear_joint=sqrt(sq(folded_grad+L2([11]))+sq(L2([3])))
    linear_grad=gradient_energy(12)
    linear_joint=sqrt(sq(linear_grad+L2([13]))+sq(L2([9])))
    typed2=0
    for geo,r,h in zip(G['rows'],result,hs):
        peak,area=map(upper,[geo['F'][1],geo['F'][0]])
        ja,ic,da,w2,mulval,chi=r[14:20]
        typed2+=mul(min(mul(h,peak,peak),mul(area,peak)),
                    sq(mul(ja,ic,da))+sq(mul(w2,ja,mulval)))*chi
    maxima=[max((r[k],i) for i,r in enumerate(result)) for k in range(10)]
    physical_z=lambda col: sqrt(sum(mul(h,sq(mul(upper(row['G']['iw']),r[col]))) for h,row,r in zip(hs,G['rows'],result)))
    phys=sqrt(sq(folded_grad+L2([11]))+sq(physical_z(3)))
    caps=[physical_cap(north) for north in (False,True)]
    path_body=sqrt(sq(linear_grad+L2([13]))+sq(physical_z(9)))
    base_price=mul(upper('1.220e-15'),max(Q,max(upper(row['G']['iw']) for row in G['rows'])))
    exactW=min(r[25] for r in result)
    if exactW<=lower('.6119'):raise ValueError('physical path loses W')
    mp=['radialHessian','mixedHessian','angularHessian','curvature','W','skip','logMetric']
    changes={n:[pretty(v),i] for idx,n in enumerate(mp,20) if n!='skip'
             for v,i in [max((r[idx],i) for i,r in enumerate(result))]}
    return {**angular_debt(G,T),'pathMetricChanges':changes,'physicalCapTaylor':[c[0] for c in caps],
            'wholeGluedUnprojectedRawPhysicalH1Dual':pretty(base_price+sqrt(sq(path_body)+sum(sq(c[2]) for c in caps))),
            'originalGaussPhysicalH1Dual':pretty(base_price),'wholeGluedTaylorPhysicalH1Dual':pretty(sqrt(sq(phys)+sum(sq(c[1]) for c in caps))),
            'annularTaylorPhysicalH1Dual':pretty(phys),'physicalPathWExceeds':'.6119','cells':4119,'geometry':GEOM,'specifiedSource':SLOTS,'scale':'2^-100, positive upper bounds',
        'columns':['Taylor strong','Taylor radial test','Taylor angular test','Taylor value test','typed difference angular','typed difference value','linear strong','path radial test','path angular test','path value test'],
        'maxima':[[pretty(v),i] for v,i in maxima],'taylorStrongL2':pretty(L2([0])),'H1WeightedTaylorWeakBody':pretty(nonlinear_joint),'H1WeightedFullWeakIncrementBody':pretty(linear_joint),'massWeightedRawTypedWeakBody':pretty(sqrt(typed2)),'taylorWeakBody':pretty(L2([1,2,3])),
        'taylorTwoCutFlux':[pretty(result[0][1]),pretty(result[-1][1])],'taylorPureDerivative':pretty(z),
        'taylorSevenPerElementMaxima':[pretty(v) for v in moments],
        'rawTypedDifferenceWeakBody':pretty(L2([4,5])),'linearStrongL2':pretty(L2([6])),
        'completeWeakIncrementBody':pretty(L2([7,8,9])),'completeWeakIncrementCutFlux':[pretty(result[0][7]),pretty(result[-1][7])]}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('geometry',type=Path);p.add_argument('table',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();r=run(a.geometry,a.table);s=json.dumps(r,sort_keys=True,separators=(',',':'))+'\n';a.out.write_text(s);print(s,hashlib.sha256(a.out.read_bytes()).hexdigest())
