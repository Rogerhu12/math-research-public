"""Enclose the actual finite physical Morse prefix, including its entry bridge.

Exact positive-term hypergeometric series have explicit tails. The physical
right germs use analytic ODE series with Cauchy remainders. Join transfers use
Cauchy-validated Taylor matrices and a separate real Duhamel bound for every
germ/endpoint approximation. The terminal cone is the proved infinite tail.
"""
import hashlib,json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,acb,arb_series,ctx
def ar(x):
    q=F(str(x));return arb(q.numerator)/q.denominator
def sym(x):return (-x).union(x)
def upper(x):return arb(x.abs_upper())
def lowerpos(x):
    assert x.lower()>0
    return arb(x.lower())
def bounds(x):return [str(x.lower()),str(x.upper())]
def emit(tag,row):print("ACTUAL_DIRECTED_MORSE_"+tag,json.dumps(row,allow_nan=False),flush=True)
def eye():return [[arb(1),arb(0)],[arb(0),arb(1)]]
def zero():return [[arb(0),arb(0)],[arb(0),arb(0)]]
def mul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def add(A,B):return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def scale(A,c):return [[v*c for v in row] for row in A]
def adj(A):return [[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]]
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def norm(A):return arb(max(sum(upper(v) for v in row).upper() for row in A))
def pol(coef,x):
    y=x*0
    for c in reversed(coef):y=y*x+c
    return y
def series(coef,N):return arb_series(coef,prec=N)
def step(z,side):
    if side==0:return z*0
    if side==1:return z*0+1
    if side==3:return 1-step(1-z,2)
    e=(-1/z+1/(1-z)).exp()
    return e/(1+e)

def M(a,b,z,N):
    assert a.lower()>0 and (b-a).lower()>0 and z.upper()<ar("11/100").lower()
    term=arb(1);answer=term
    for k in range(1,N+1):
        term=term*(a+k-1)*z/((b+k-1)*k);answer+=term
    nxt=term*(a+N)*z/((b+N)*(N+1))
    tail=upper(nxt)/(1-upper(z)/(N+2))
    return answer+arb(0).union(tail)

class Cell:
    def __init__(self,n,D,cfg):
        self.n=n;self.D=int(D);d=arb(self.D)
        ee=arb(n*n).exp()
        assert ee.upper()<=self.D and (ee.lower()>self.D-1 or
            (math.isqrt(self.D-1)**2==self.D-1 and ee.lower()>self.D-2))
        assert math.isqrt(self.D)**2!=self.D
        self.A=(1+2*d**-4)**2/d;self.B=d**-9
        t=2*self.B/self.A/(1+(1-4*self.B/self.A).sqrt())
        self.xi=-(ar("3/2")).log();self.xr=-t.log()
        self.xo=self.xr+ar("1/100")*self.A**-4
        self.N=cfg["hypergeometric_terms"];self.cache={}
        self.coeff=[v[0]+ar("1/100")*self.A**5*v[1] for v in adj(self.matrix(1,self.xr))]
        self.ri,self.vi=self.radius(self.xi);self.ro,self.vo=self.radius(self.xo)
        assert self.ri.lower()>ar("99/100").upper() and self.ri.upper()<1
        assert self.vi.lower()>(ar("37/100")*self.A).upper()
        assert self.vo.lower()>0 and self.ro.lower()>self.ri.upper()
        self.s=None;self.lam=None
    def pair(self,j,sign,x):
        mu=j*self.B.sqrt();kap=j*self.A.sqrt()/2
        z=2*j*self.A.sqrt()*(-x).exp()
        a=ar("1/2")+sign*mu-kap;b=1+2*sign*mu
        pref=(-z/2-sign*mu*x).exp()
        H=M(a,b,z,self.N);Hp=(a/b)*M(a+1,b+1,z,self.N)
        return pref*H,pref*((z/2-sign*mu)*H-z*Hp)
    def matrix(self,j,x):
        key=(j,str(x))
        if key in self.cache:return self.cache[key]
        plus,dp=self.pair(j,1,x);minus,dm=self.pair(j,-1,x);mu=j*self.B.sqrt()
        out=[[(plus+minus)/2,(minus-plus)/(2*mu)],
             [(dp+dm)/2,(dm-dp)/(2*mu)]]
        assert det(out).contains(1)
        self.cache[key]=out
        return out
    def radius(self,x):
        A=self.matrix(1,x)
        return [sum(A[i][k]*self.coeff[k] for k in range(2)) for i in range(2)]
    def backward(self,j,fp):
        C=mul(self.matrix(j,self.xi),adj(self.matrix(j,self.xo)))
        v=[fp[0],self.vo/self.ro*fp[1]]
        f=sum(C[0][k]*v[k] for k in range(2))
        p=self.ri/self.vi*sum(C[1][k]*v[k] for k in range(2))
        assert not f.contains(0)
        return p/f,f
    def endpoint(self,right):
        r,v=(self.ro,self.vo) if right else (self.ri,self.vi)
        return self.s*r,self.lam*self.s*v
    def right_germ(self,ell,N,entry=False):
        # Analytic continuation in q=(physical_r-right_endpoint)/ell.
        R=ar("7/4") if entry else arb(1)/(100*self.A)
        R=arb(R.lower())
        radius_bound=self.ri+upper(ell/self.s)*R
        Xbound=2*upper(ell/self.s)*R/lowerpos(self.vi)
        rho_bound=ar("3/4")*self.A+self.B+ar("1/10")*(
            ar("3/2")*ar("1/10").exp()+ar("9/2")*ar("1/5").exp())*self.A
        Vbound=2*upper(ell/self.s)*rho_bound*upper(radius_bound)*R/lowerpos(self.vi)
        assert Xbound.upper()<ar("1/10").lower()
        assert Vbound.upper()<(self.vi/2).lower()
        xc=[self.xi];vc=[self.vi]
        for k in range(N):
            X=series(xc,k+1);V=series(vc,k+1)
            radius=series([self.ri,ell/self.s],k+1)
            dx=ell/self.s/V
            e=(-X).exp();rho=self.A*(e-e*e)-self.B
            dv=-ell/self.s*rho*radius/V
            xc.append(dx[k]/(k+1));vc.append(dv[k]/(k+1))
        coef=[self.lam*self.s*v for v in vc]
        rem=ar("3/2")*upper(self.lam*self.s*self.vi)*R**(-N-1)/(1-1/R)
        return coef,rem,dict(analytic_radius=bounds(R),X_disk_change=bounds(Xbound),
                            V_disk_change_over_half=bounds(2*Vbound/self.vi),degree=N)

def original_germ(cut,ell,N):
    eps=ar("1/1000");k=ar("12/5");b=ar("499/500")
    tc=(b-cut)/eps;delta=ar("1/256")
    # S is meromorphic away from its two endpoint essential singularities.
    # acb.integral supplies a rigorous enclosure, including its quadrature error.
    integral=acb.integral(lambda z,analytic:step(z,2),acb(delta),acb(tc),
        rel_tol=arb(2)**-400,abs_tol=arb(2)**-400,deg_limit=120,eval_limit=200000,depth_limit=40)
    assert integral.real.is_finite() and integral.imag.contains(0)
    tail=delta*(ar("4/3")-1/delta).exp()
    J=integral.real+arb(0).union(tail)
    z=series([tc,-ell/eps],N)
    dJ=-ell/eps*step(z,2)
    jc=[J]+[dJ[k]/(k+1) for k in range(N)]
    nu=k*eps*series(jc,N+1);w=nu/(1-nu*nu).sqrt()
    coef=[w[k] for k in range(N+1)]
    # On |t|<=4, tc remains in its .004 complex disk; |S|<.025,
    # hence |w|<4e-6. Verify those exact majorants before using Cauchy.
    radius=4*ell/eps
    re_g=-(tc-radius)/(tc+radius)**2+1/(1-tc-radius)
    e=re_g.exp();Sbound=e/(1-e)
    nubound=k*eps*(upper(J)+radius*Sbound)
    wbound=nubound/(1-nubound*nubound).sqrt()
    assert e.upper()<1 and wbound.upper()<ar("4e-6").lower()
    rem=ar("4e-6")*arb(4)**(-N-1)/(1-ar("1/4"))
    actual_cut=(k*eps*J)/(1-(k*eps*J)**2).sqrt()
    return coef,rem,actual_cut,dict(J=bounds(J),primitive_discarded_tail=bounds(tail),
        complex_slope_bound=bounds(wbound),degree=N)

class Join:
    def __init__(self,left,right,r0,ell,cfg,entry_data=None):
        self.left=left;self.right=right;self.r0=r0;self.ell=ell;self.r1=r0+ell
        self.cfg=cfg;self.entry=entry_data is not None
        self.w1=right.endpoint(False)[1]
        self.rc,self.er,self.rproof=right.right_germ(ell,
            cfg["entry_germ_degree"] if self.entry else cfg["wide_germ_degree"],self.entry)
        if self.entry:
            self.lc,self.el,self.w0,self.lproof=entry_data
        else:
            self.w0=left.endpoint(True)[1]
            # Exact real comparison with the constant -B outer germ.
            dr=ell/left.s;delta=dr*(2*left.ro+dr)
            numerator=left.A*(-left.xo).exp()*upper(delta)
            self.el=upper(left.lam*left.s)*upper(numerator)/lowerpos(left.vo)
            self.lproof=dict(outer_negative_potential_remainder=bounds(self.el))
        self.Q=(self.w0*self.w1).sqrt()
        self.wmin=arb(min(self.w0.lower(),self.w1.lower()))/2
        assert self.wmin.lower()>0
        right_box=pol(self.rc,ar(-1).union(ar(0)))
        assert (right_box-self.er).lower()>self.wmin.upper()
        assert (upper(right_box)+self.er).upper()<(2*self.w1).lower()
        if self.entry:
            left_box=pol(self.lc,ar(0).union(ar(1)))
            assert (left_box-self.el).lower()>self.wmin.upper()
            assert (upper(left_box)+self.el).upper()<(2*self.w0).lower()
        else:
            assert (left.A*(-left.xo).exp()).upper()<left.B.lower()
            assert self.wl(ar(1)).upper()<(2*self.w0).lower()
        end=ar("1/128")
        step_tail=(ar("4/3")-1/end).exp()
        self.E=upper(self.el)+upper(self.er)+step_tail*4*(upper(self.w0)+upper(self.w1))
        assert self.E.upper()<(self.wmin/100).lower()
        self.proof=dict(right_germ=self.rproof,left_germ=self.lproof,
                        whole_real_w_error=bounds(self.E),positive_w_lower=bounds(self.wmin))
        self.maps={}
    def wl(self,t):
        if self.entry:return pol(self.lc,t)
        left=self.left;dr=self.ell*t/left.s
        vv=left.vo*left.vo+left.B*dr*(2*left.ro+dr)
        root=vv.sqrt(analytic=True) if isinstance(vv,acb) else vv.sqrt()
        return left.lam*left.s*root
    def model_w(self,t,side):
        W=step(t,side)
        return (1-W)*self.wl(t)+W*pol(self.rc,t-1)
    def matrix(self,t,m,side):
        r=self.r0+self.ell*t;w=self.model_w(t,side)
        return [[self.ell*m/r,self.ell*self.Q/w],
                [-self.ell*m*(m-1)*w/(self.Q*r*r),-self.ell*m/r]]
    def segment(self,a,b,m,side,depth):
        N=self.cfg["join_taylor_order"];h=b-a;R=4*h;c=ar(a);hh=ar(h);RR=ar(R)
        z=acb((c-RR).union(c+RR),(-RR).union(RR))
        try:
            C=self.matrix(z,m,side)
            assert all(v.is_finite() for row in C for v in row)
            K=norm(C)
            assert (K*RR).upper()<ar("1/4").lower()
        except (AssertionError,ValueError,ZeroDivisionError):
            assert depth<self.cfg["maximum_subdivision_depth"],"Unresolved analytic join disk"
            mid=(a+b)/2
            U1,k1,n1,e1=self.segment(a,mid,m,side,depth+1)
            U2,k2,n2,e2=self.segment(mid,b,m,side,depth+1)
            return mul(U2,U1),k1+k2,n1+n2,e1+e2
        zz=series([c,arb(1)],N)
        A=self.matrix(zz,m,side)
        AA=[[[A[i][j][k] for j in range(2)] for i in range(2)] for k in range(N)]
        P=[eye()]
        for k in range(N):
            acc=zero()
            for j in range(k+1):acc=add(acc,mul(AA[j],P[k-j]))
            P.append(scale(acc,arb(1)/(k+1)))
        value=zero()
        for v in reversed(P):value=add(scale(value,hh),v)
        # P(z)-I has disk norm <= exp(K R)-1.
        rem=(K*RR).expm1()*arb(4)**(-N-1)/(1-ar("1/4"))
        value=[[v+sym(upper(rem)) for v in row] for row in value]
        return value,K*hh,1,upper(rem)
    def forward(self,j):
        if j in self.maps:return self.maps[j]
        m=j*j;d=F(1,128);N=self.cfg["initial_join_panels"]
        pieces=[(F(0),d,0)]
        mesh=[d+(1-2*d)*k/N for k in range(N+1)]
        pieces.extend((a,b,2 if (a+b)/2<=F(1,2) else 3) for a,b in zip(mesh[:-1],mesh[1:]))
        pieces.append((1-d,F(1),1))
        P=eye();K=arb(0);count=0;remainder=arb(0)
        for index,(a,b,side) in enumerate(pieces):
            C,kk,nn,ee=self.segment(a,b,m,side,0)
            P=mul(C,P);K+=kk;count+=nn;remainder+=ee
            if index%128==0:emit("JOIN_PROGRESS",dict(left=str(self.left.n if self.left else "cut"),
                right=self.right.n,j=j,base_panel=index,validated_panels=count))
        E=self.E;wm=lowerpos(self.wmin);rm=lowerpos(self.r0)
        discrepancy=upper(self.ell)*max(
            (upper(self.Q)*E/(wm*(wm-E))).upper(),
            (m*(m-1)*E/(lowerpos(self.Q)*rm*rm)).upper())
        perturb=discrepancy*(K+discrepancy).exp()
        P=[[v+sym(upper(perturb)) for v in row] for row in P]
        assert det(P).contains(1)
        self.maps[j]=P
        emit("JOIN_CERTIFICATE",dict(left=str(self.left.n if self.left else "cut"),right=self.right.n,
            j=j,validated_panels=count,integrated_complex_norm=bounds(K),
            sum_local_taylor_remainders=bounds(remainder),global_germ_duhamel_error=bounds(perturb),
            determinant_enclosure=bounds(det(P)),**self.proof))
        return P
    def backward(self,j,p):
        # The true flow has determinant exactly one. Its adjugate gives its
        # rigorous inverse without interval determinant dependency.
        P=adj(self.forward(j));m=j*j
        z=self.w1/self.r1*(p-m)/self.Q
        f=P[0][0]+P[0][1]*z
        g=P[1][0]+P[1][1]*z
        assert not f.contains(0)
        return m+self.r0*self.Q/self.w0*g/f,f

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw)
    ctx.prec=cfg["precision_bits"];ctx.cap=max(256,cfg["entry_germ_degree"]+2)
    began=time.perf_counter();cells=[Cell(n,cfg["exact_cell_integers"][str(n)],cfg) for n in range(3,8)]
    cut=ar(cfg["positive_cut_radius"]);ell=ar(cfg["initial_bridge_length"])
    entry=original_germ(cut,ell,cfg["original_germ_degree"])
    cells[0].s=(cut+ell)/cells[0].ri
    cells[0].lam=entry[2]/(cells[0].s*cells[0].vi)
    for old,new in zip(cells[:-1],cells[1:]):
        new.lam=cells[0].lam*(-(arb(new.n)**2*arb(new.n).sqrt()-arb(3)**2*arb(3).sqrt())).exp()
        new.s=old.endpoint(True)[0]/(new.ri-new.A**2)
    joins=[Join(None,cells[0],cut,ell,cfg,entry)]
    for old,new in zip(cells[:-1],cells[1:]):
        joins.append(Join(old,new,old.endpoint(True)[0],new.s*new.A**2,cfg))
    for cell in cells:emit("EXACT_CELL",dict(n=cell.n,A=bounds(cell.A),ri=bounds(cell.ri),
        vi=bounds(cell.vi),ro=bounds(cell.ro),vo=bounds(cell.vo),scale=bounds(cell.s),
        lam=bounds(cell.lam)))
    def sign_check(values):
        fs=[v[1] for v in values]
        assert all(f.lower()>0 for f in fs) or all(f.upper()<0 for f in fs),"A projective pole is not excluded"
        return [v[0] for v in values]
    results=[]
    for j in (2,3):
        m=j*j;Lam=m*(m-1);term=cells[-1]
        xs=[ar("4/5"),ar("9/10")];lines=[m+x*Lam*term.A for x in xs]
        # Each transfer is a positive-determinant Mobius map. Equal strict
        # endpoint denominator signs exclude a pole on the entire cone.
        for index in range(len(cells)-2,-1,-1):
            lines=sign_check([joins[index+1].backward(j,p) for p in lines])
            lines=sign_check([cells[index].backward(j,[arb(1),p]) for p in lines])
        first=lines[:]
        lines=sign_check([joins[0].backward(j,p) for p in lines])
        for x,fp,p in zip(xs,first,lines):
            emit("TERMINAL_ENDPOINT",dict(j=j,cone_x=bounds(x),
                first_cell_line=bounds(fp),positive_cut_line=bounds(p)))
        line=lines[0].union(lines[1])
        row=dict(j=j,positive_cut_p_over_f=bounds(line),width=bounds(arb(line.upper())-arb(line.lower())),
            infinite_tail_cone_used=True,finite_prefix_continuously_enclosed=True,
            projective_poles_excluded_on_entire_terminal_cone=True)
        results.append(row);emit("INFINITE_LINE_AT_POSITIVE_CUT",row)
        (out/"actual-directed-morse-partial-lines.json").write_text(json.dumps(results,indent=2)+"\n")
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),results=results,
        precision_bits=ctx.prec,wall_seconds=time.perf_counter()-began,
        scope="The actual finite prefix and entry bridge are directed enclosures, with terminal data from the analytic unique infinite-tail cone. No all-angular inverse or nonlinear bending is claimed.")
    target=out/"actual-directed-physical-morse-infinite-cut-lines.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"],results=results))
if __name__=="__main__":main()
