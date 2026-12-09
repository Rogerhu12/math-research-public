"""Directed geometry of the changed d1=3 physical head and its entire tail.

The old uniform n>=3 estimates are reused at their stated hypotheses.
The two new head cells, both exceptional wide joins and the entry are
enclosed here. Every returned bound is continuous, not a sampling bound.
"""
import hashlib,importlib.util,json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,arb_series,ctx
PARENT="r940_enclose_the_finite_physical_morse_prefix_with_analytic_germs_and_cauchy_transfer_remainders.py"
spec=importlib.util.spec_from_file_location("directed_morse_definitions",Path(__file__).with_name(PARENT))
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
ar=old.ar;upper=old.upper;lowerpos=old.lowerpos;sym=old.sym
def bounds(x):return [str(x.lower()),str(x.upper())]
def emit(tag,row):print("ACTUAL_WIDE_HEAD_GEOMETRY_"+tag,json.dumps(row,allow_nan=False),flush=True)
def maximum(*xs):return arb(max(upper(x).upper() for x in xs))
def pol(c,x):
    y=x*0
    for a in reversed(c):y=y*x+a
    return y

def signed_M(a,b,z,N):
    assert a.lower()>-1 and b.lower()>0 and (b-a).lower()>0
    assert z.lower()>=0 and z.upper()<6 and N>=20
    term=arb(1);answer=term
    for k in range(1,N+1):
        term=term*(a+k-1)*z/((b+k-1)*k);answer+=term
    nxt=term*(a+N)*z/((b+N)*(N+1))
    # All ratios after this index have positive numerator and b>a;
    # their absolute value is at most z/(N+2).
    tail=upper(nxt)/(1-upper(z)/(N+2))
    return answer+sym(tail)
old.M=signed_M

class Cell(old.Cell):
    def __init__(self,n,D,cfg):
        self.n=n;self.D=int(D);d=arb(self.D);ee=arb(n*n).exp()
        assert ee.upper()<=self.D and (ee.lower()>self.D-1 or
            (math.isqrt(self.D-1)**2==self.D-1 and ee.lower()>self.D-2))
        assert math.isqrt(self.D)**2!=self.D
        self.A=(1+2*d**-4)**2/d;self.B=d**-9
        t=2*self.B/self.A/(1+(1-4*self.B/self.A).sqrt())
        self.xi=-ar("3/2").log();self.xr=-t.log()
        self.xo=self.xr+ar(".01")*self.A**-4
        self.N=cfg["hypergeometric_terms"];self.cache={}
        self.coeff=[v[0]+ar(".01")*self.A**5*v[1] for v in old.adj(self.matrix(1,self.xr))]
        self.ri,self.vi=self.radius(self.xi);self.ro,self.vo=self.radius(self.xo)
        assert self.ri.lower()>0 and self.vi.lower()>0
        assert self.vo.lower()>0 and self.ro.lower()>self.ri.upper()
        self.s=None;self.lam=None

def rho(cell,x):
    e=(-x).exp();return cell.A*(e-e*e)-cell.B

def coefficients(cell,x,R,V,N):
    e=(-x).exp();e2=(-2*x).exp()
    q=[-cell.A*(e*((-1)**k)-e2*((-2)**k))/math.factorial(k)
       +(cell.B if k==0 else 0) for k in range(N+1)]
    c=[R,V]
    for k in range(N+1):
        c.append(sum(q[i]*c[k-i] for i in range(k+1))/((k+1)*(k+2)))
    return c,[(k+1)*c[k+1] for k in range(N+2)]

def whole_cell(cell,cfg):
    N=cfg["taylor_order"];pieces=math.ceil(float((cell.xr-cell.xi).upper())/float(F(cfg["maximum_x_step"])))
    h=(cell.xr-cell.xi)/pieces;R,V=cell.ri,cell.vi
    Kmax=arb(0);Wmax=arb(0);Rmax=arb(0);Vmin=None
    for i in range(pieces):
        x=cell.xi+i*h;X=x.union(x+h)
        K=maximum(arb(1),rho(cell,X));M=maximum(R,V)
        delta=M*(K*upper(h)).expm1()
        rt=R+sym(delta);vt=V+sym(delta)
        c,v=coefficients(cell,x,R,V,N);C,Q=coefficients(cell,X,rt,vt,N)
        er=upper(C[N+1])*upper(h)**(N+1)
        ev=upper(Q[N+1])*upper(h)**(N+1)
        t=arb(0).union(h);rb=pol(c[:N+1],t)+sym(er);vb=pol(v[:N+1],t)+sym(ev)
        assert rb.lower()>0 and vb.lower()>0,("Unresolved positive whole cell",cell.n,i)
        w=cell.lam*cell.s*vb
        kr=upper(cell.lam*rho(cell,X)*rb/vb)
        Kmax=maximum(Kmax,kr);Wmax=maximum(Wmax,w);Rmax=maximum(Rmax,rb)
        Vmin=arb(vb.lower()) if Vmin is None else arb(min(Vmin.lower(),vb.lower()))
        R=pol(c[:N+1],h)+sym(er);V=pol(v[:N+1],h)+sym(ev)
    assert R.contains(1) and V.contains(ar(".01")*cell.A**5)
    # The entire negative long ramp has r<=ro and V>=.01 A^5.
    rampK=cell.lam*cell.B*cell.ro/(ar(".01")*cell.A**5)
    rampW=cell.lam*cell.s*cell.vo
    Kmax=maximum(Kmax,rampK);Wmax=maximum(Wmax,rampW)
    assert Kmax.upper()<ar(cfg["head_cell_derivative_caps"][str(cell.n)]).lower()
    assert Wmax.upper()<ar(".04").lower()
    row=dict(n=cell.n,continuous_w_r_upper=bounds(Kmax),continuous_w_upper=bounds(Wmax),
        positive_well_minimum_V=bounds(Vmin),whole_well_cells=pieces,
        full_negative_ramp_w_r_bound=bounds(rampK),endpoint_radius_contains_one=True)
    emit("CELL",row);return row,Kmax,Wmax

def point_step(t):
    if t.upper()<=0:return arb(0)
    if t.lower()>=1:return arb(1)
    return 1/(1+(1/t-1/(1-t)).exp())
def step(t):return point_step(arb(t.lower())).union(point_step(arb(t.upper())))
def stepp(t):
    if t.upper()<=0 or t.lower()>=1:return arb(0)
    if t.upper()<=ar(".25").lower():
        b=arb(t.upper())
        z=(ar("4/3")-1/b).exp()*(1/(b*b)+ar("16/9"))
        return arb(0).union(z)
    if t.lower()>=ar(".75").upper():return stepp(1-t)
    s=step(t)
    return (s*(1-s)*(1/(t*t)+1/((1-t)*(1-t)))).intersection(arb(0).union(arb(5)))

def entry_geometry(cell,cut,ell,cfg):
    N=cfg["entry_germ_degree"];co,E,proof=cell.right_germ(ell,N,True)
    dc=[(k+1)*co[k+1] for k in range(N)]
    RR=ar("7/4");M=ar("3/2")*upper(cell.lam*cell.s*cell.vi)
    derivative_error=M*RR**(-N-1)*((N+1)/(1-1/RR)+(1/RR)/(1-1/RR)**2)
    Kmax=arb(0);Wmax=arb(0);wmin=None
    for i in range(cfg["entry_intervals"]):
        t=ar(F(i,cfg["entry_intervals"])).union(ar(F(i+1,cfg["entry_intervals"])))
        nu=ar(".03")-ar("2.4")*ell*t
        wl=nu/(1-nu*nu).sqrt();dl=-ar("2.4")/(1-nu*nu)**ar("3/2")
        wr=pol(co,t-1)+sym(E);dr=(pol(dc,t-1)+sym(derivative_error))/ell
        S=step(t);Sp=stepp(t)
        w=(1-S)*wl+S*wr
        dw=(1-S)*dl+S*dr+Sp*(wr-wl)/ell
        assert w.lower()>0
        k=upper(dw/(1+w*w)**ar("3/2"))
        Kmax=maximum(Kmax,k);Wmax=maximum(Wmax,w)
        wmin=arb(w.lower()) if wmin is None else arb(min(wmin.lower(),w.lower()))
    assert Kmax.upper()<ar("2.45").lower() and Wmax.upper()<ar(".04").lower()
    row=dict(continuous_meridian_curvature_upper=bounds(Kmax),continuous_w_upper=bounds(Wmax),
        positive_w_lower=bounds(wmin),intervals=cfg["entry_intervals"],
        physical_germ_value_error=bounds(E),physical_germ_derivative_error=bounds(derivative_error/ell),
        germ_proof=proof)
    emit("ENTRY",row);return row,Kmax,Wmax

def exceptional_join(left,right,delta,cap):
    ell=right.s*right.A**2;dr=ell/left.s
    assert (-left.xo).exp().upper()<ar(".5").lower()
    assert rho(left,left.xo).upper()<0
    wl0=left.lam*left.s*left.vo
    wl1=left.lam*left.s*(left.vo**2+left.B*dr*(2*left.ro+dr)).sqrt()
    dl=left.lam*left.B*(left.ro+dr)/left.vo
    e=ar("3/2")*delta.exp();rb=right.A*(e*e-e)+right.B
    vlo=right.vi-rb*right.ri*delta
    assert vlo.lower()>0 and (delta*vlo-right.A**2).lower()>0
    wrlo=right.lam*right.s*vlo;wrhi=right.lam*right.s*right.vi
    drr=right.lam*rb*right.ri/vlo
    difference=upper(wl0.union(wl1)-wrlo.union(wrhi))
    K=maximum(dl,drr)+5*difference/ell
    W=maximum(wl1,wrhi)
    assert K.upper()<ar(cap).lower() and W.upper()<ar(".04").lower()
    row=dict(left=left.n,right=right.n,physical_width=bounds(ell),
        left_germ_derivative_upper=bounds(dl),right_germ_derivative_upper=bounds(drr),
        right_germ_positive_V_lower=bounds(vlo),
        right_germ_first_exit_radial_margin=bounds(delta*vlo-right.A**2),
        whole_join_derivative_upper=bounds(K),whole_join_slope_upper=bounds(W))
    emit("EXCEPTIONAL_JOIN",row);return row,K,W

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    ctx.prec=cfg["precision_bits"];ctx.cap=max(256,cfg["entry_germ_degree"]+2)
    began=time.perf_counter();cells=[Cell(n,cfg["exact_cell_integers"][str(n)],cfg) for n in range(1,5)]
    cut=ar(".985");ell=ar(".0001");wcut=ar(".03")/(1-ar(".03")**2).sqrt()
    cells[0].s=(cut+ell)/cells[0].ri;cells[0].lam=wcut/(cells[0].s*cells[0].vi)
    for left,right in zip(cells[:-1],cells[1:]):
        right.lam=cells[0].lam*(1-arb(right.n)**2*arb(right.n).sqrt()).exp()
        right.s=left.endpoint(True)[0]/(right.ri-right.A**2)
    for c in cells:emit("EXACT_ENDPOINTS",dict(n=c.n,A=bounds(c.A),ri=bounds(c.ri),vi=bounds(c.vi),
        ro=bounds(c.ro),vo=bounds(c.vo),scale=bounds(c.s),lambda_value=bounds(c.lam)))
    rows=[];Ks=[];Ws=[]
    for c in cells[:2]:
        row,K,W=whole_cell(c,cfg);rows.append(row);Ks.append(K);Ws.append(W)
    row,K,W=entry_geometry(cells[0],cut,ell,cfg);rows.append(row);Ks.append(K);Ws.append(W)
    for left,right,d,cap in [(cells[0],cells[1],ar(".1"),".7"),(cells[1],cells[2],ar(".01"),".002")]:
        row,K,W=exceptional_join(left,right,d,cap);rows.append(row);Ks.append(K);Ws.append(W)
    a=cells[2];b=cells[3]
    assert a.A.upper()<ar("1/8000").lower() and a.lam.upper()<ar(".021656").lower()
    # These are exactly the n>=3 scalar hypotheses already proved in the
    # whole-tail result; finite n=1,2 and their exceptional joins are above.
    sums=b.A/(1-2*arb(-9).exp())
    radius=a.endpoint(False)[0]/(1-ar("2.1")*a.A)*(ar(".001")*a.A+ar("2.3")*sums).exp()
    remainderK=12*a.lam+12*b.lam+ar("2.1")*ar("1.01")*b.lam/b.A
    remainderW=a.lam*radius*ar("1.001")*a.A
    assert radius.upper()<ar("1.445").lower()
    assert remainderK.upper()<ar(".00001").lower()
    assert remainderW.upper()<ar(".04").lower()
    assert (a.lam.log()+9*arb(3).sqrt()).upper()<12
    Ks.append(remainderK);Ws.append(remainderW)
    K=maximum(*Ks);W=maximum(*Ws)
    height=ar(".04")*(radius-cut);H=ar("2.523364645")+height
    assert K.upper()<ar("2.45").lower() and W.upper()<ar(".04").lower()
    assert height.upper()<ar(".02").lower() and H.upper()<ar("2.55").lower()
    wholeK=maximum(K,ar("2.428958230"),W/cut)
    assert (ar(".4")*wholeK).upper()<1
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),finite_checks=rows,
        whole_tail_outer_radius=bounds(radius),whole_tail_slope_upper=bounds(W),
        whole_tail_meridian_curvature_upper=bounds(K),whole_tail_height_upper=bounds(height),
        entire_new_upper_lid_height_upper=bounds(H),entire_new_upper_lid_curvature_upper=bounds(wholeK),
        n_ge_3_wide_join_derivative_upper=bounds(remainderK),
        normal_radius="2/5",closed_diameter_strict_upper="1931/500",
        continuous_complete_reference_geometry=True,matched_polar_modes=False,nonlinear_family=False,
        wall_seconds=time.perf_counter()-began)
    target=out/"actual-directed-wide-morse-head-geometry.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        output_bytes=target.stat().st_size,config_sha256=report["config_sha256"],
        radius=bounds(radius),tail_height=bounds(height),whole_height=bounds(H),whole_curvature=bounds(wholeK),
        continuous_complete_reference_geometry=True,wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
