"""Enclose the Cauchy data, both Codazzi defects and a terminal curvature witness."""
import json
from pathlib import Path
from polar_polynomial_certificate import (R,F,Z,O,T,BASE,G,LAM,Slab,hi,lo,absup,box,arb,np)

OUT=Path("directed_polar_native");OUT.mkdir(exist_ok=True)
H=R(F(4,5));BOOT=R(F(1,1000));HYP=R(F(1,50));C=R(F(5000,5693))


def upward(x):return float(x.upper())
def downward(x):return float(x.lower())


def addpoly(a,b,fac=O):
    z=dict(a)
    for k,v in b.items():z[k]=z.get(k,Z)+fac*v
    return z


def product(a,b):
    z={}
    for i,v in a.items():
        for j,w in b.items():z[i+j]=z.get(i+j,Z)+v*w
    return z


def power_series(base,power,M):
    out={0:O};last={0:O};coeff=O
    for j in range(1,M+1):
        coeff*=R(power-j+1)/j
        last=product(last,base);out=addpoly(out,last,coeff)
    return out


def wn(poly,rho):
    return hi(sum((absup(v)*(rho*abs(k)).exp() for k,v in poly.items()),Z))


def initial(slab,rho):
    lr=R(LAM);z=R((G*BASE)**2);p=1/(1+z).sqrt()
    co={0:O/2,-2:O/4,2:O/4};si={0:O/2,-2:-O/4,2:-O/4}
    sc={2:-O/4,-2:O/4}  # imaginary positive-mode entries of sin(q)cos(q)
    va={k:(1-lr**2)*z*v for k,v in co.items()}
    vb={k:(1-lr**-2)*z*v for k,v in si.items()}
    M=30;wa=wn(va,rho);wb=wn(vb,rho)
    assert wa<1 and wb<1
    ea=wa**(M+1)/(1-wa);eb=wb**(M+1)/(1-wb)
    # All generalized binomial coefficients of exponents +/-1/2 have modulus at most one.
    er=hi(ea/(1-wb)+eb/(1-wa))
    ratio=product(power_series(vb,F(1,2),M),power_series(va,F(-1,2),M))
    inv=product(power_series(va,F(1,2),M),power_series(vb,F(-1,2),M))
    n={k:R(G)*p*v for k,v in addpoly(product({k:lr*v for k,v in si.items()},ratio),
                                    product(co,inv),1/lr).items()}
    m={k:R(G)*p*p*v for k,v in product(sc,addpoly({k:v/lr for k,v in inv.items()},ratio,-lr)).items()}
    bar=slab.endpoint(-1)
    for i,d in enumerate((n,m)):
        for k,v in enumerate(bar[i]):d[k-slab.J]=d.get(k-slab.J,Z)-v
    return hi(wn(n,rho)+wn(m,rho)/H+
              er*R(G)*(p*(lr*wn(si,rho)+wn(co,rho)/lr)+p*p*wn(sc,rho)*(lr+1/lr)/H))


def jump(left,right,rho):
    a=left.endpoint(1);b=right.endpoint(-1);err=Z
    for row1,row2,w in zip(a,b,(O,1/H)):
        for j,(u,v) in enumerate(zip(row1,row2)):
            err+=w*absup(u-v)*(rho*abs(j-left.J)).exp()
    return hi(err)


def rates(cell,rho):
    N,M,Nq,Mq,f,g,nlo=cell.values(rho)
    p,K,_,_=cell.geom;iv=lo(nlo-BOOT)
    if iv<=R(F(1,10000)):return None
    v=hi(1/iv);M=hi(M+H*BOOT);ak=absup(K)
    ln=hi((M*M+ak)*v*v);lm=hi(2*M*v)
    t=hi(1/(R(cell.a)*lo(p)))
    transport=hi(t*max(hi(ln/H),hi(H+lm)))
    growth=hi((2*(M*M+ak)*v**3+2*H*M*v*v)*Nq+(2*M*v*v+2*H*v)*Mq)
    growth=hi(t*growth/H+(max(hi(1+ln),hi(H*lm))+2)/R(cell.a))
    defect=hi(t*(f*v+g*v*v/H))
    return transport,growth,defect,v


def boxforms(cell,angular):
    # Semiperiod [0,pi] suffices by even angular frequencies. The model
    # fields are real even / real odd after dividing out i.
    pi=arb.pi()
    for ix in range(angular):
        q=box(R(ix)*pi/angular,R(ix+1)*pi/angular)
        values=[cell.qrange[i][0] for i in range(4)]
        for j in range(2,cell.J+1,2):
            ang=j*q;c=2*ang.cos();s=-2*ang.sin()
            for i,k in enumerate((c,s,s,c)):values[i]+=cell.qrange[i][j]*k
        yield values


def hyper_rates(cell,angular):
    p,K,_,_=cell.geom
    if not hi(K)<0:return None
    eta=(-K).sqrt();M=Z;D=Z;nlow=R(1000)
    for n,m,dn,dm in boxforms(cell,angular):
        if lo(n)<=0:return None
        nlow=min(nlow,lo(n))
        for j in (-1,1):
            u=(m+j*eta)/n
            M=max(M,absup(u));D=max(D,absup((dm-u*dn)/n))
    *_,f,g,_=cell.values(Z)
    factor=hi(1/(R(cell.a)*lo(p)))
    rate=hi(factor*(hi(p)*(1+3*(M+HYP)**2)+D)+cell.Krad/(-2*hi(K)))
    defect=hi(factor*(g/nlow**2+M*f/nlow)/nlow)
    return rate,defect,nlow,M


def witness(cell,error):
    p,K,_,_=cell.geom;eta=(-K).sqrt()
    vals=cell.endpoint(1)
    for label in (0,1):
        # cos(j*pi/2) for even j on the second axis.
        n=sum((v*((-1)**((j-cell.J)//2) if label else 1)
               for j,v in enumerate(vals[0]) if (j-cell.J)%2==0),Z)
        # m=0 for the finite model on both axes. Allow the whole error
        # ball in both characteristic invariants of the putative true map.
        u=eta/n
        rplus=box(u-error,u+error);rminus=box(-u-error,-u+error)
        nn=2*eta/(rplus-rminus)
        ell=nn*rplus*rminus
        if hi(ell)<-C:return label,downward(-hi(ell)),downward(eta),upward(n)
    return None


def run(tag,num,M,angular):
    z=np.load(Path("first_drop_fields")/f"model_{tag}.npz")
    cells=[];parents=[]
    for (u,v),coef in zip(z["bounds"],z["coeffs"]):
        a=F(float(u)).limit_denominator(10**7)
        b=F(float(v)).limit_denominator(10**7)
        assert abs(float(a)-float(u))<1e-13 and abs(float(b)-float(v))<1e-13
        if parents:assert a==parents[-1][1]
        parents.append((a,b))
        for sub in range(num):cells.append(Slab(a,b,coef,sub,num,M))
    split=next(i for i,c in enumerate(cells) if c.a==F(9,10))
    assert all(lo(c.geom[1])>0 for c in cells if c.b<=F(159,200))
    assert hi(cells[split].geom[1])<0
    rho=R(F(1,500));parts=[]
    result=dict(tag=tag,subdivisions=num,geometryDegree=M,angularBoxes=angular,
                sourceAngularDegree=cells[0].J,totalBoxes=len(cells),initialCells=split)
    for i in range(split-1,-1,-1):
        cell=cells[i];base=rho;trial=base
        for _ in range(32):
            b=rates(cell,trial)
            if b is None:break
            delta=hi(cell.h*b[0]);needed=hi(base+delta)
            if needed<=trial:break
            trial=hi(base+R(F(1001,1000))*delta+R(F(1,10**9)))
        b=rates(cell,trial)
        if b is None or not (base+hi(cell.h*b[0])<=trial):
            return dict(result,status="analytic width inconclusive",at=float(cell.a),rho=upward(trial))
        rho=trial;parts.append((i,rho,b[1],b[2]))
    e=initial(cells[0],rho);start=upward(e);af=Z
    for i,rho,B,defect in reversed(parts):
        cell=cells[i]
        if i:e=hi(e+jump(cells[i-1],cell,rho))
        e=hi((cell.h*B).exp()*(e+cell.h*defect));af+=hi(cell.h*B)
        if not e<BOOT:
            return dict(result,status="analytic error inconclusive",initial=start,at=float(cell.b),error=upward(e))
    # Bound the nonlinear invariant discrepancy at the hyperbolic interface.
    c=cells[split];n0=min(lo(v[0]) for v in boxforms(c,angular))
    eta=(-c.geom[1]).sqrt();M0=max(hi((abs(v[1])+hi(eta))/lo(v[0])) for v in boxforms(c,angular))
    e=hi((e+jump(cells[split-1],c,Z))*(H+M0)/(n0-e-jump(cells[split-1],c,Z)))
    result.update(initial=start,analyticRho=upward(parts[-1][1]),analyticLog=upward(af),hyperStart=upward(e))
    amp=Z;witnesses=[]
    for i in range(split,len(cells)):
        c=cells[i];rates2=hyper_rates(c,angular)
        if rates2 is None:return dict(result,status="hyperbolic interval inconclusive",at=float(c.a))
        rate,defect,n0,M0=rates2
        if i>split:
            j=jump(cells[i-1],c,Z)
            e=hi(e+j*(H+M0)/(n0-j))
        e=hi((rate*c.h).exp()*(e+c.h*defect));amp+=rate*c.h
        if not e<HYP:return dict(result,status="hyperbolic error inconclusive",at=float(c.b),
                                 error=upward(e),witnesses=witnesses)
        w=witness(c,e)
        if w:witnesses.append([str(c.b),*w,upward(e)])
    return dict(result,status="strict witness" if witnesses else "no witness",witnesses=witnesses,
                finalError=upward(e),hyperLog=upward(amp))


if __name__=="__main__":
    rows=[]
    for tag,num,deg,ang in (("U24",2,30,48),("U40",2,30,48),("U40",4,36,96)):
        row=run(tag,num,deg,ang);rows.append(row)
        (OUT/"result.json").write_text(json.dumps(rows,indent=2))
        print("DIRECTED-FIRST-DROP",json.dumps(row),flush=True)
