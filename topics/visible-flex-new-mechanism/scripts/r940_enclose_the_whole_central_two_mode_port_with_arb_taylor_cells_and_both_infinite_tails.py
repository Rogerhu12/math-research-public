"""Directed whole-line mixed-port functionals of the new central two-mode input.

This proves only the central model, not a matched finite annulus or a nonlinear
closed surface. The horizontal quadratic terms are eliminated analytically.
All central ODE and integral errors and both infinite tails are enclosed.
"""
import hashlib,json,math,sys,time
from pathlib import Path
from fractions import Fraction as F
from flint import arb,arb_series,ctx

def ar(x):
    if isinstance(x,arb):return x
    q=x if isinstance(x,F) else F(x)
    return arb(q.numerator)/q.denominator
def sym(x):return arb(0,x.abs_upper())
def bd(x):return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def pw(x,p):return (p*x.log()).exp()
def evaluate(c,h,n):
    ans=arb(0)
    for j in range(n,-1,-1):ans=ans*h+c[j]
    return ans
def metadata(path):
    data=Path(path).read_bytes()
    return dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())

class CentralProof:
    def __init__(self,cfg):
        self.N=cfg["taylor_order"];self.A=arb(7)/5;self.a=(arb(18)/5).sqrt();self.alpha=arb(8)/5
        self.cells=0;self.backward_cells=0;self.minimum_r=arb(1);self.minimum_v=arb(1)
    def series(self,X,R,V):
        N=self.N;c=[R,V]
        for n in range(N+2):
            value=2*self.a*(n+1)*c[n+1]+(X*X-self.A)*c[n]
            if n>=1:value+=2*X*c[n-1]
            if n>=2:value+=c[n-2]
            c.append(value/((n+1)*(n+2)))
        return arb_series(c,prec=N+3),arb_series([(j+1)*c[j+1] for j in range(N+2)],prec=N+2)
    def tube(self,x,R,V,h):
        X=x.union(x+h);gamma=arb(X.abs_upper())+3
        k0=(X*X-self.A).abs_upper()/gamma+2*self.a
        K=arb(max(gamma.upper(),k0.upper()))
        M=arb(max(R.abs_upper(),(V/gamma).abs_upper()))
        change=M*((K*arb(h.abs_upper())).exp()-1)
        rb=R+sym(change);vb=V+sym(gamma*change)
        if not(rb.lower()>0 and vb.lower()>0):
            raise ArithmeticError(("Positive central ODE tube unresolved",str(x),str(h),str(rb),str(vb)))
        self.minimum_r=arb(min(self.minimum_r.lower(),rb.lower()))
        self.minimum_v=arb(min(self.minimum_v.lower(),vb.lower()))
        return X,rb,vb
    def end(self,p,w,h):
        N=self.N
        return evaluate(p,h,N)+sym(w[N+1]*arb(h.abs_upper())**(N+1))
    def quad(self,p,w,h):
        N=self.N
        ans=sum((p[j]*h**(j+1)/(j+1) for j in range(N)),arb(0))
        return ans+sym(w[N]*arb(h.abs_upper())**(N+1)/(N+1))
    def fields(self,X,R,V,U):
        N=self.N;x=arb_series([X,arb(1)],prec=N+2)
        P=(-2*self.a*x).exp();w=P*V
        e2=(self.a*x-x*x).exp();e3=(self.a*x-arb(3)/2*x*x).exp()
        f=e2;g=x*e3;fx=(self.a-2*x)*e2;gx=(1+x*(self.a-3*x))*e3
        fr=fx/V;gr=gx/V
        PP=-fr*gr/2
        QQ=(3*fr*g-2*gr*f)/(4*R)
        TT=-3*f*g/(R*R)
        TTr=-3*(fr*g+f*gr)/(R*R)+6*f*g/(R*R*R)
        S=PP+2*QQ-R*TTr
        uX=P*V*V;tauX=-S*V/(R*w);base=(2*QQ+TT)*V
        us=arb_series([U]+[uX[j-1]/j for j in range(1,N+2)],prec=N+2)
        return uX,tauX,base+us*tauX
    def backward_radius_step(self,x,R,V,h):
        X,rb,vb=self.tube(x,R,V,h);rp,vp=self.series(x,R,V);rw,vw=self.series(X,rb,vb)
        self.backward_cells+=1
        return self.end(rp,rw,h),self.end(vp,vw,h)
    def forward_step(self,x,R,V,U,tau,c,h):
        X,rb,vb=self.tube(x,R,V,h);rp,vp=self.series(x,R,V);rw,vw=self.series(X,rb,vb)
        pp=self.fields(x,rp,vp,U)
        preliminary=self.fields(X,rw,vw,U)
        Ub=U+preliminary[0][0]*(arb(0).union(h))
        ww=self.fields(X,rw,vw,Ub)
        self.cells+=1
        return self.end(rp,rw,h),self.end(vp,vw,h),U+self.quad(pp[0],ww[0],h),tau+self.quad(pp[1],ww[1],h),c+self.quad(pp[2],ww[2],h)
    def initial(self):
        alpha=self.alpha;G=alpha.gamma();log2=arb(2).log()
        r=G*(-alpha*log2/2).exp()*arb.pi().sqrt()/((alpha+1)/2).gamma()
        v=self.a*r+G*((1-alpha/2)*log2).exp()*arb.pi().sqrt()/(alpha/2).gamma()
        return r,v
    def tails(self,L,U,tau):
        alpha=self.alpha;a=self.a
        cmax=alpha.gamma()*(-alpha*arb(2).log()/2).exp()
        cmin=cmax*(1-alpha*(alpha+1)/(4*L*L))
        if not(cmin.lower()>0 and L.lower()>=6 and a.upper()<2 and alpha.lower()>1):
            raise ArithmeticError("The explicit Gaussian tail hypotheses failed")
        tl=28/cmin**3*pw(L,3*alpha+1)*(-L*L-a*L).exp()/(2*L+a-(3*alpha+1)/L)
        tr=28*(arb(3)/2).exp()*pw(L,4-3*alpha)*(a*L-4*L*L).exp()/(8*L-a-(4-3*alpha)/L)
        uleft=2*cmax*cmax*pw(L,1-2*alpha)*(-L*L).exp()
        cl=(16/cmin+56*cmax*cmax/cmin**3)*pw(L,alpha+2)*(-2*L*L-a*L).exp()/(4*L+a-(alpha+2)/L)
        if not((U+uleft).upper()<(1500*L**3*(L*L).exp()).lower()):
            raise ArithmeticError("The positive-tail area primitive bound was not verified")
        cr=arb(379000)*L**3*(a*L-3*L*L).exp()/(6*L-a-3/L)
        return dict(tilt_left=tl,tilt_right=tr,shift_left=cl,shift_right=cr,
            omitted_left_u=uleft,shift_primitive_origin_error=uleft*arb(tau.abs_upper()))

def main():
    config,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);cfg=json.loads(config.read_text());ctx.prec=cfg["arb_precision_bits"]
    started=time.perf_counter();q=CentralProof(cfg);L=ar(F(cfg["central_cutoff"]));h=ar(F(cfg["meridian_step"]))
    count=int(F(cfg["central_cutoff"])/F(cfg["meridian_step"]))
    if count*F(cfg["meridian_step"])!=F(cfg["central_cutoff"]):raise ArithmeticError("Nonintegral exact cell count")
    R,V=q.initial();r0,v0=R,V
    for i in range(count):
        x=-i*h;R,V=q.backward_radius_step(x,R,V,-h)
    left_r,left_v=R,V;U=arb(0);tau=arb(0);c=arb(0)
    for i in range(2*count):
        x=-L+i*h;R,V,U,tau,c=q.forward_step(x,R,V,U,tau,c,h)
    tails=q.tails(L,U,tau)
    fulltau=tau+sym(tails["tilt_left"]+tails["tilt_right"])
    fullc=c+sym(tails["shift_left"]+tails["shift_right"]+tails["shift_primitive_origin_error"])
    if not (fulltau.lower()>arb("0.1065").upper() and fulltau.upper()<arb("0.1066").lower()
            and fullc.lower()>arb("0.2336").upper() and fullc.upper()<arb("0.2338").lower()):
        raise ArithmeticError(("The central nonzero coefficient enclosure is unresolved",str(fulltau),str(fullc)))
    result=dict(status="the_complete_new_central_two_mode_tilt_and_shift_coefficients_are_strictly_positive",
        model=dict(A="7/5",a_squared="18/5",alpha="8/5"),
        exact_zero_radius_jets=[bd(r0),bd(v0)],left_radius_jets=[bd(left_r),bd(left_v)],
        right_radius_jets=[bd(R),bd(V)],truncated_tilt_coefficient=bd(tau),truncated_shift_coefficient=bd(c),
        whole_line_tilt_inverse_lambda_coefficient=bd(fulltau),whole_line_shift_constant_coefficient=bd(fullc),
        analytically_zero_tilt_lambda_and_shift_lambda_squared_terms=True,
        all_infinite_tail_bounds={k:bd(v)[1] for k,v in tails.items()},
        positive_radius_ODE_tubes=True,minimum_radius_in_used_tubes=bd(q.minimum_r)[0],
        minimum_radius_derivative_in_used_tubes=bd(q.minimum_v)[0],
        backward_exact_radius_cells=q.backward_cells,forward_integral_cells=q.cells,taylor_order=q.N,
        arb_precision_bits=ctx.prec,central_cutoff=cfg["central_cutoff"],step=cfg["meridian_step"],
        validated_ODE_uses_weighted_Gronwall_tubes_and_whole_cell_Taylor_remainders=True,
        actual_finite_flat_tails_and_nonlinear_port_are_not_claimed=True,
        no_complete_closed_family_macro_or_reach_claimed=True,
        config_sha256=metadata(config)["sha256"],wall_seconds=time.perf_counter()-started)
    path=out/"directed-new-central-double-resonance-port.json";path.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    result["output_sha256"]=metadata(path)["sha256"]
    print("ACTUAL_DIRECTED_NEW_CENTRAL_PORT_RESULT",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":main()
