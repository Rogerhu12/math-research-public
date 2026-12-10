"""Separate actual canonical-field arithmetic loss from the complete compact residual."""
import bisect,hashlib,json,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_correct_the_exact_0076_integral_background_with_local_complete_mode_spline_increments as prior
LD=prior.LD

def emit(k,v):print(k+" "+json.dumps(v,allow_nan=False),flush=True)
def exact_float(x):
    p,q=float(x).as_integer_ratio()
    return arb(p)/q
def norm(v):
    # Directed upper enclosure: squaring a zero-containing generic product ball
    # may have a negative lower endpoint. Bound each absolute value first.
    return sum((abs(x.mid())+x.rad())**2 for x in v).sqrt()

def chebval(c,x):
    a=arb(0);b=arb(0)
    for v in c[:0:-1]:a,b=2*x*a-b+v,a
    return x*a-b+c[0]
def multiply_y_squared(c):
    out=[arb(0) for _ in range(len(c)+2)]
    for i,v in enumerate(c):
        for j,w in enumerate((arb(3)/8,arb(1)/2,arb(1)/8)):
            out[i+j]+=v*w/2;out[abs(i-j)]+=v*w/2
    return out
def integrate_from_zero(c):
    out=[arb(0) for _ in range(len(c)+1)]
    for n,v in enumerate(c):
        if n==0:out[1]+=v/2
        elif n==1:out[2]+=v/8
        else:out[n+1]+=v/(4*(n+1));out[n-1]-=v/(4*(n-1))
    out[0]-=sum((1 if i%2==0 else -1)*v for i,v in enumerate(out))
    return out
def background_series(row):
    dd=multiply_y_squared(row[1:]);d=integrate_from_zero(dd);v=integrate_from_zero(d);v[0]+=row[0]
    return v,d,dd

def derivative_spline(c,kn,p):
    return [p*(c[i+1]-c[i])/(kn[i+p+1]-kn[i+1]) for i in range(len(c)-1)],kn[1:-1],p-1
def de_boor(c,kn,p,y,kf):
    index=min(len(c)-1,max(p,bisect.bisect_right(kf,float(y.mid()))-1))
    if not y>=kn[index] or not y<=kn[index+1]:raise ArithmeticError("ambiguous actual spline interval")
    v=list(c[index-p:index+1])
    for r in range(1,p+1):
        for j in range(p,r-1,-1):
            i=index-p+j;alpha=(y-kn[i])/(kn[i+p+1-r]-kn[i])
            v[j]=(1-alpha)*v[j-1]+alpha*v[j]
    return v[p]
def local_series(row,kn):
    c=[row[0]]*4+list(row[1:])
    if len(c)!=len(kn)-8:raise ArithmeticError("changed merged cubic trace convention")
    first=(c,kn,7);second=derivative_spline(*first);third=derivative_spline(*second)
    return [(c,k,p,list(map(lambda x:float(x.mid()),k))) for c,k,p in (first,second,third)]

def nonlinear(y,m,ms,V,D,DD):
    K=len(V)-1;s=(1-y)*(1+y)*(1+y*y)
    Z=[y**7*v for v in V]
    Zs=[-(7*y**3*v+y**4*d)/4 for v,d in zip(V,D)]
    Zss=[(21*v/y+11*d+y*dd)/16 for v,d,dd in zip(V,D,DD)]
    ans=[arb(0) for _ in range(2*K+1)]
    den=y**6+m*m*s
    Hm=m*m/den
    if y<arb(3)/5:
        inverse_E=y**6/den
        cr=s*Hm*(1+2*s*(ms+arb(3)/(4*y**4)))
        for a in range(K+1):
            Za,Zsa,Zssa=Z[a],Zs[a],Zss[a]
            Ba=a*Za+s*Zsa
            Ta=a*(2*a-1)*Za+(4*a+1)*s*Zsa+2*s*s*Zssa
            Ca=(2*a-1)*Za+2*s*Zsa
            for b in range(K+1):
                Wb,Wsb,Wssb=Z[b],Zs[b],Zss[b]
                Tb=b*(2*b-1)*Wb+(4*b+1)*s*Wsb+2*s*s*Wssb
                Cb=(2*b-1)*Wb+2*s*Wsb
                cosine=-8*b*b*Ta*Wb+4*inverse_E*Ba*Tb+8*b*b*cr*Ba*Wb
                sine=-4*a*b*Ca*Cb+4*a*b*cr*Za*Wb
                ans[a+b]+=s**(-1)*(cosine-sine)/2
                ans[abs(a-b)]+=s**(a+b-1-abs(a-b))*(cosine+sine)/2
        factor=4*(y**3/(m*s)+m/y**3)
    else:
        def zz(i):
            a=abs(i);n=2*a
            return (a-1,n*(n-1)*Z[a]+2*n*s*Zs[a]+s*s*Zss[a]) if i>=1 else (a+1,Zss[a])
        def bb(i):
            a=abs(i);n=2*a
            return (a-1,n*(n-1)*Z[a]+2*n*s*Zs[a]+s*s*Zss[a]) if i<=-1 else (a+1,Zss[a])
        for i in range(-K,K+1):
            a=abs(i);wi=arb(1) if i==0 else arb(1)/2
            ei,vi=zz(i);zi=(2*a+1)*Zs[a]+s*Zss[a]
            for j in range(max(-K,-i),K+1):
                b=abs(j);k=i+j;wj=arb(1) if j==0 else arb(1)/2
                ej,vj=bb(j);zj=(2*b+1)*Zs[b]+s*Zss[b]
                scale=4*wi*wj*(1 if k==0 else 2)
                if min(a+b-k,ei+ej-k)<0:raise ArithmeticError("uncancelled actual polar power")
                ans[k]+=scale*(s**(a+b-k)*zi*zj-s**(ei+ej-k)*vi*vj)
        Hd=2*Hm*(ms+arb(3)/(4*y**4));C=Hm+s*Hd
        for a in range(K+1):
            Za,Zsa=Z[a],Zs[a];Ba=a*Za+s*Zsa
            for b in range(K+1):
                Wb,Wsb,Wssb=Z[b],Zs[b],Zss[b]
                high=Hm*(2*b*Zsa*Wb-2*(4*b+1)*Ba*Wsb-4*s*Ba*Wssb)+Hd*(4*b*b*Ba*Wb-2*a*b*Za*Wb)
                if a*b==0:ans[a+b]+=2*high
                else:
                    ans[a+b]+=high
                    Tb=b*(2*b-1)*Wb+(4*b+1)*s*Wsb+2*s*s*Wssb
                    low=-2*Hm*Ba*Tb+4*b*b*C*Ba*Wb+2*a*b*C*Za*Wb
                    ans[abs(a-b)]+=s**(a+b-1-abs(a-b))*low
        factor=4*(y**3/m+m*s/y**3)
    return [v*factor for v in ans]

def implementation_gate():
    # Small, well-scaled independent data compare the newly written scalar
    # polarization with the already checked original complete implementation.
    ctx.prec=224
    errors=[]
    for y0 in (.137,.673,.913):
        y=LD(str(y0));V=np.arange(1,5,dtype=LD)/17
        D=np.cos(np.arange(4,dtype=LD)+LD(".3"))/13
        DD=np.sin(np.arange(4,dtype=LD)+LD(".1"))/11
        m=LD(".817");ms=LD("-.231")
        f=prior.original.coefficient_fields(np.array([y]),V[:,None,None],D[:,None,None],DD[:,None,None])
        reference=prior.original.nonlinear_bilinear(np.array([y]),np.array([m]),np.array([ms]),f,f)[:,0,0]
        got=nonlinear(arb(str(y)),arb(str(m)),arb(str(ms)),*[list(map(lambda v:arb(str(v)),a)) for a in (V,D,DD)])
        error=norm([v-arb(str(w)) for v,w in zip(got,reference)])
        if not error<arb("1e-25"):raise ArithmeticError(("scalar full convolution",str(error)))
        errors.append(str(error))
    toy=background_series([arb(0),arb(1)])
    yy=arb("0.371");values=[chebval(c,2*yy-1) for c in toy]
    exact=[yy**4/12,yy**3/3,yy**2]
    if any(not abs(a-b)<arb("1e-60") for a,b in zip(values,exact)):raise ArithmeticError("defining Chebyshev integral")
    return errors

def calculate(data,ys,P,old_values,old_rows,precision):
    ctx.prec=precision;K,N=int(data["K"]),int(data["N"])
    backgrounds=[background_series(list(map(arb,row.tolist()))) for row in data["background_integral_parameters_decimal"]]
    kn=list(map(arb,data["radial_knots_decimal"].tolist()))
    local=data["local_state_decimal"][:-1].reshape(K+1,N)
    splines=[local_series(list(map(arb,row.tolist())),kn) for row in local]
    beta=arb(str(data["local_state_decimal"][-1]))
    records=[];allrows=[];differences=[];hdiffs=[[],[],[]]
    for j,yt in enumerate(ys):
        y=arb(yt);s=(1-y)*(1+y)*(1+y*y)
        jets=[[],[],[]]
        for k in range(K+1):
            for d in range(3):
                co,t,p,tf=splines[k][d]
                jets[d].append(chebval(backgrounds[k][d],2*y-1)+de_boor(co,t,p,y,tf))
        V,D,DD=jets
        m=exact_float(P.base_m[j])*(beta*s*(1-s)).exp()
        ms=exact_float(P.base_Ms[j])+beta*(1-2*s)
        nonlinear_rows=nonlinear(y,m,ms,V,D,DD)
        raw=[]
        for k in range(2*K+1):
            val=-nonlinear_rows[k]
            if k<=K:
                l0=-(24*k*k+44*k+28)*y**3-28*y**3*s*ms+16*k*(1-2*k)*y**7*ms
                l1=8*s-4*y**4*s*ms-(8*k+4)*y**4
                val+=l0*V[k]+l1*D[k]+y*s*DD[k]
            raw.append(val*m*y**3*s**k/(4*(y**6+m*m*s)))
        allrows.append(raw)
        dif=[v-arb(str(old_rows[k,j])) for k,v in enumerate(raw)]
        differences.extend(dif)
        for k in range(K+1):
            dv,ddv,dddv=[jets[d][k]-arb(str(old_values[d][k,j])) for d in range(3)]
            factor=y**7*s**k;l1=7/y-4*k*y**3/s
            l2=42/y**2-68*k*y*y/s+16*k*(k-1)*y**6/s**2
            hdiffs[0].append(factor*dv)
            hdiffs[1].append(factor*(ddv+l1*dv))
            hdiffs[2].append(factor*(dddv+2*l1*ddv+l2*dv))
        records.append(dict(y=yt,mode_1_physical=str(raw[1]),mode_1_113=str(old_rows[1,j]),
                            physical_vector_norm_upper=str(norm(raw)),difference_from_113_vector_norm_upper=str(norm(dif)),
                            complete_physical_rows=[str(v) for v in raw]))
    summary=dict(precision_bits=precision,points=len(ys),all_product_modes=2*K+1,
                 complete_113_difference_norm_upper=str(norm(differences)),
                 physical_height_y_jet_difference_norm_uppers=[str(norm(a)) for a in hdiffs],
                 selected_point_differences=[{k:v for k,v in a.items() if k!="complete_physical_rows"} for a in records])
    return allrows,summary,records

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    path=Path(cfg["accepted_local_state"]);digest=hashlib.sha256(path.read_bytes()).hexdigest()
    if digest!=cfg["accepted_local_sha256"]:raise ArithmeticError("wrong actual compact input")
    data=np.load(path,allow_pickle=False);K,N=int(data["K"]),int(data["N"])
    ys=cfg["diagnostic_y_decimal"];y=np.asarray(ys,dtype=LD)
    P=prior.HybridProblem(prior.ext.Profile(),K,N,data["controls"],str(data["amplitude"]),
        data["background_integral_parameters_decimal"].astype(LD),data["radial_knots_decimal"].astype(LD),y)
    z=data["local_state_decimal"].astype(LD);old_values=P.values(z)
    old=P.all_rows(z).reshape(2*K+1,len(y))
    gate=implementation_gate();emit("ARBITRARY_PRECISION_CONVOLUTION_GATE",gate)
    began=time.perf_counter();summaries=[];previous=None
    for precision in cfg["precision_bits"]:
        rows,summary,records=calculate(data,ys,P,old_values,old,precision)
        if previous is not None:
            errors=[a-b for ar,br in zip(rows,previous) for a,b in zip(ar,br)]
            summary["difference_from_previous_precision_norm_upper"]=str(norm(errors))
        previous=rows
        (out/("complete-canonical-residual-"+str(precision)+".json")).write_text(json.dumps(dict(summary=summary,points=records),indent=2)+"\n")
        summaries.append(summary);emit("CANONICAL_COMPACT_PRECISION",summary)
    report=dict(parent=digest,K=K,N=N,old_mode1_peak=float(abs(old[1]).max()),
        old_all_mode_peak=float(abs(old).max()),scalar_implementation_gate=gate,precision_comparisons=summaries,
        seconds=time.perf_counter()-began,
        scope="New arithmetic diagnostic of the exact canonical coefficients at specified points; every reported norm is a directed upper enclosure. "
              "The profile values at each point are the same literal binary values used by the existing evaluator. "
              "No new nonlinear step, exact profile enclosure, whole-domain residual bound or frozen-g family.")
    (out/"actual-complete-canonical-precision-audit.json").write_text(json.dumps(report,indent=2)+"\n")
    emit("CANONICAL_COMPACT_PRECISION_FINAL",report)

if __name__=="__main__":main()
