"""A new longer-platform boundary and compact physical filter before Morse7.

All plateaus, logarithmic blends, the original falling entry germ and the
sub-ulp positive Morse endpoint germ are evaluated as physical slopes.
Complete finite-installation geometry uses directed scalar enclosures.
Modal transfers and all printed modal prices remain numerical.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
from fractions import Fraction
import numpy as np
import mpmath as mp
from flint import arb,ctx
from numpy.polynomial.legendre import leggauss

spec=importlib.util.spec_from_file_location("actual_positive_morse_germs",
    Path(__file__).with_name("r940_price_the_full_finite_tail_backward_and_compare_separated_positive_germ_joins.py"))
tail=importlib.util.module_from_spec(spec);spec.loader.exec_module(tail)
def emit(tag,row):print("ACTUAL_EXTENDED_PLATFORM_FILTER_"+tag,json.dumps(row,allow_nan=False),flush=True)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ar(x):
    q=Fraction(str(x));return arb(q.numerator)/q.denominator
def st(x):return mp.nstr(x,80)
def step(t):
    if t<=0:return 0.
    if t>=1:return 1.
    v=-1/t+1/(1-t)
    if v>=0:return 1/(1+math.exp(-v))
    z=math.exp(v);return z/(1+z)
def stepp(t):
    if t<=0 or t>=1:return 0.
    s=step(t);return s*(1-s)*(t**-2+(1-t)**-2)
def stepmp(t):return tail.old.smooth(t)
def stepmp_p(t):return tail.old.smoothp(t)

def directed_geometry(cfg):
    ctx.prec=cfg["arb_precision_bits"];rows=[]
    def check(name,value,limit):
        assert value.upper()<ar(limit).lower(),name
        rows.append(dict(name=name,enclosure=[str(value.lower()),str(value.upper())],strict_upper=str(limit)))
    R=ar(cfg["complete_radius_upper"]);cut=ar(cfg["cut_radius"]);delta=ar(".001")
    entry=ar(cfg["entry_blend_width"]);h0=ar(cfg["first_h"]);H0=ar(cfg["high_scale"])
    q=ar(cfg["resistance_mass_product"]);rfirst=cut+delta+entry
    wc=ar(".03")/(1-ar(".03")**2).sqrt()
    low=H0*(h0/rfirst)**2/q
    wf=ar(".0276").union(ar(".030014"));a=(wf/low).log();maximum=arb(0)
    N=cfg["directed_entry_intervals"]
    for k in range(N):
        l=Fraction(1,64)+Fraction(31,32)*Fraction(k,N)
        u=Fraction(1,64)+Fraction(31,32)*Fraction(k+1,N);t=ar(l).union(ar(u))
        S=1/(1+(1/t-1/(1-t)).exp());Sp=S*(1-S)*(1/t**2+1/(1-t)**2)
        raw=wf*(-a*S).exp()*a*Sp/entry
        if raw.upper()>maximum.upper():maximum=arb(raw.upper())
    endpoint=wf*a*ar("1e-20")/entry
    if endpoint.upper()>maximum.upper():maximum=arb(endpoint.upper())
    check("whole actual logarithmic entry raw derivative",maximum,"2.49")
    top=arb(0)
    for n in range(cfg["reciprocal_first_layers"]+1,cfg["cell_count"]+1):
        h=h0/n**2;H=H0*(1-ar(n).sqrt()).exp()
        up=4*H/h*(q.log()+2*(R/h).log())
        down=4*H/h*(ar(n+1).sqrt()-ar(n).sqrt()+q.log()+2*(R/(h0/(n+1)**2)).log())
        for x in (up,down):
            if x.upper()>top.upper():top=arb(x.upper())
    check("all retained finite logarithmic blends",top,"1.5")
    r=rfirst;recip_max=arb(0)
    for n in range(1,cfg["reciprocal_first_layers"]+1):
        h=h0/n**2;H=H0*(1-ar(n).sqrt()).exp();L=H*(h/r)**2/q
        rn=r+3*h;hn=h0/(n+1)**2;Hn=H0*(1-ar(n+1).sqrt()).exp();Ln=Hn*(hn/rn)**2/q
        for direction,w0,w1 in (("rise",L,H),("fall",H,Ln)):
            U0=1/w0;U1=1/w1;peak=arb(0)
            for k in range(N):
                l=Fraction(1,64)+Fraction(31,32)*Fraction(k,N)
                u=Fraction(1,64)+Fraction(31,32)*Fraction(k+1,N);t=ar(l).union(ar(u))
                S=1/(1+(1/t-1/(1-t)).exp());Sp=S*(1-S)*(1/t**2+1/(1-t)**2)
                U=(1-S)*U0+S*U1
                raw=(U1-U0).abs_upper()*Sp/(U*U*(h/2))
                if raw.upper()>peak.upper():peak=arb(raw.upper())
            end=(U1-U0).abs_upper()*ar("1e-20")*H*H/(h/2)
            if end.upper()>peak.upper():peak=arb(end.upper())
            check("entire reciprocal physical "+direction+" "+str(n),peak,"2.49")
            if peak.upper()>recip_max.upper():recip_max=arb(peak.upper())
        r=rn
    n=cfg["cell_count"];h=h0/n**2;H=H0*(1-ar(n).sqrt()).exp()
    terminal=4*H/h*(H/ar("1e-30")).log()
    check("last actual descent to Morse7 level",terminal,".001")
    morse_lower=ar("1e-7")*ar(".37")*ar(".999")*(-ar(49)).exp()
    assert morse_lower.lower()>ar("1e-30").upper()
    radius=cut+delta+entry+3*h0*arb.pi()**2/6+ar(cfg["terminal_constant_width"])+ar("1e-18")
    height=(delta+entry)*wc+3*h0*H0*arb.pi()**2/6+ar("1e-25")
    check("complete new installation and literal tail radius",radius,cfg["complete_radius_upper"])
    check("complete new installation and literal tail height",height,cfg["complete_tail_height_upper"])
    check("constant to actual positive Morse germ curvature",72*ar("1e-7"),".000008")
    check("retained infinite-tail reference curvature",ar(".064331167"),".065")
    report=dict(checks=rows,original_derivative_cutoff_meridian_curvature_upper="2.4",
        complete_new_tail_meridian_curvature_upper="2.49",
        complete_new_tail_parallel_curvature_upper=".024",
        finite_installation_and_retained_tail_reference_geometry_directed=True,
        cap_reference_or_kernel_not_yet_matched=True,
        scope="This is a new physical input at cut1.285 for a genuinely longer free cap platform. It encloses the entire new tail only. No former cap certificate or modal match is carried to this input.")
    emit("DIRECTED_GEOMETRY",report);return report

class Installation:
    def __init__(self,cfg):
        self.cfg=cfg;mp.mp.dps=cfg["decimal_precision"]
        cut=mp.mpf(cfg["cut_radius"]);delta=mp.mpf(".001");entry=mp.mpf(cfg["entry_blend_width"])
        h0=mp.mpf(cfg["first_h"]);H0=mp.mpf(cfg["high_scale"]);q=mp.mpf(cfg["resistance_mass_product"])
        self.cut=float(cut);self.delta=float(delta)
        self.wcut=float(mp.mpf(".03")/mp.sqrt(1-mp.mpf(".03")**2))
        def derivative(t):
            nu=mp.mpf(".03")-mp.mpf("2.4")*delta*t
            return -mp.mpf("2.4")*(1-stepmp(t))/(1-nu*nu)**mp.mpf("1.5")
        with mp.workdps(100):
            wf=mp.mpf(".03")/mp.sqrt(1-mp.mpf(".03")**2)+delta*mp.quad(derivative,[0,mp.mpf(".25"),mp.mpf(".5"),mp.mpf(".75"),1])
        self.wflat=float(wf);self.gauss=leggauss(16);self.flatten_cache={}
        rr=cut+delta+entry;self.rows=[]
        for n in range(1,cfg["cell_count"]+1):
            h=h0/n**2;H=H0*mp.exp(1-mp.sqrt(n));L=H*(h/rr)**2/q
            self.rows.append(dict(n=n,r=rr,h=h,H=H,L=L));rr+=3*h
        self.cell=tail.Cell(7,cfg);c=self.cell
        constant_width=mp.mpf(cfg["terminal_constant_width"]);join_start=rr+constant_width
        c.scale=join_start/(c.ri-c.A*c.A);c.lam=mp.mpf(cfg["lambda7"])
        self.morse_inner_radius=c.scale*c.ri;self.join_width=c.scale*c.A*c.A
        self.morse_level=c.lam*c.scale*c.vi
        self.legs=[];self.rmp=cut
        def add(length,w0,w1,label,special=None,description=None):
            r0=self.rmp;self.rmp+=length
            self.legs.append(dict(r0=float(r0),r1=float(self.rmp),length=float(length),
                w0=float(w0),w1=float(w1),label=label,special=special,description=description))
        add(delta,mp.mpf(".03")/mp.sqrt(1-mp.mpf(".03")**2),wf,"entry_original_germ_cutoff",self.flatten)
        add(entry,wf,self.rows[0]["L"],"entry_logarithmic_fall")
        for i,row in enumerate(self.rows):
            nxt=self.rows[i+1]["L"] if i+1<len(self.rows) else self.morse_level
            n=row["n"];h=row["h"]
            add(h,row["L"],row["L"],"low_"+str(n))
            add(h/2,row["L"],row["H"],"up_"+str(n))
            add(h,row["H"],row["H"],"high_"+str(n))
            add(h/2,row["H"],nxt,"down_"+str(n))
        add(constant_width,self.morse_level,self.morse_level,"terminal_constant")
        self.germ_start=join_start;self.germ_cache={}
        add(self.join_width,self.morse_level,self.morse_level,"actual_sub_ulp_morse7_germ",self.actual_germ,
            dict(exact_left_radius=st(join_start),exact_width=st(self.join_width),exact_right_radius=st(self.morse_inner_radius)))
        assert abs(self.rmp-self.morse_inner_radius)<mp.mpf("1e-300")
        self.metadata=dict(cell_count=cfg["cell_count"],first_h=cfg["first_h"],high_scale=cfg["high_scale"],
            resistance_mass_product=cfg["resistance_mass_product"],cut_radius=st(cut),
            exact_constant_entry_level=st(wf),first_low_level=st(self.rows[0]["L"]),
            physical_morse7_inner_radius=st(self.morse_inner_radius),
            physical_morse7_inner_slope=st(self.morse_level),morse7_lambda=st(c.lam),
            actual_sub_ulp_germ_width=st(self.join_width),radial_scale=st(c.scale),
            first_actual_cell=dict(n=1,r=st(self.rows[0]["r"]),h=st(self.rows[0]["h"]),
                H=st(self.rows[0]["H"]),L=st(self.rows[0]["L"])),
            last_actual_cell={k:st(v) if k!="n" else v for k,v in self.rows[-1].items()})
        emit("INPUT",self.metadata)
    def flatten(self,t):
        if t in self.flatten_cache:return self.flatten_cache[t]
        z,w=self.gauss;integral=0.
        for k in range(16):
            a=t*k/16;b=t*(k+1)/16;u=(a+b)/2+(b-a)*z/2
            values=[]
            for v in u:
                nu=.03-2.4*self.delta*v
                values.append(-2.4*(1-step(float(v)))/(1-nu*nu)**1.5)
            integral+=(b-a)/2*float(w@np.array(values))
        nu=.03-2.4*self.delta*t
        value=(self.wcut+self.delta*integral,-2.4*(1-step(t))/(1-nu*nu)**1.5)
        self.flatten_cache[t]=value;return value
    def actual_germ(self,t):
        if t in self.germ_cache:return self.germ_cache[t]
        z=mp.mpf(float(t));r=self.germ_start+self.join_width*z
        w,wr=self.cell.physical(r,"left");S=stepmp(z);Sp=stepmp_p(z)
        value=(float((1-S)*self.morse_level+S*w),
               float(S*wr+Sp*(w-self.morse_level)/self.join_width))
        self.germ_cache[t]=value;return value
    def value(self,leg,t):
        r=leg["r0"]+leg["length"]*t
        if leg["special"] is not None:return (r,*leg["special"](t))
        pieces=leg["label"].split("_")
        if pieces[0] in ("up","down") and int(pieces[1])<=self.cfg["reciprocal_first_layers"]:
            U0=1/leg["w0"];U1=1/leg["w1"];S=step(t);U=(1-S)*U0+S*U1
            return r,1/U,-(U1-U0)*stepp(t)/(U*U*leg["length"])
        gap=math.log(leg["w1"]/leg["w0"])
        w=math.exp(math.log(leg["w0"])+step(t)*gap)
        return r,w,w*gap*stepp(t)/leg["length"]
    def prepare(self,panels):
        result=[];height=0.;maximum_K=0.;sample_count=0
        for leg in self.legs:
            if leg["w0"]==leg["w1"] and leg["special"] is None:
                mesh=[(0.,1.)]
            else:
                edges=set(k/panels for k in range(panels+1))
                for k in range(1,41):edges.add(2.**(-k));edges.add(1-2.**(-k))
                edges=sorted(edges);mesh=[]
                def split(a,b,depth):
                    m=(a+b)/2;values=[self.value(leg,x)[1] for x in (a,m,b)]
                    assert min(values)>0
                    if math.log(max(values)/min(values))>self.cfg["maximum_adjacent_log_contrast"]:
                        assert depth<50
                        split(a,m,depth+1);split(m,b,depth+1)
                    else:mesh.append((a,b))
                for a,b in zip(edges[:-1],edges[1:]):split(a,b,0)
            data=[]
            for a,b in mesh:
                dt=b-a;mid=(a+b)/2;shift=dt/(2*math.sqrt(3))
                x=self.value(leg,mid-shift);y=self.value(leg,mid+shift)
                left=self.value(leg,a);right=self.value(leg,b)
                data.append((dt,x,y,left,right))
                height+=dt*leg["length"]*(x[1]+y[1])/2
                maximum_K=max(maximum_K,*(abs(v[2])/(1+v[1]**2)**1.5 for v in (x,y,left,right)))
                sample_count+=4
            result.append((leg,data))
        emit("PREPARED",dict(panels=panels,subintervals=sum(len(x[1]) for x in result),
            geometry_samples=sample_count,sampled_meridian_curvature=maximum_K,numerical_tail_height=height))
        return result
    def backward(self,prepared,j,cone,panels):
        c=self.cell;m=j*j;Lam=m*(m-1)
        f=1.;g=float(c.lam*c.vi/c.ri*Lam*c.A*mp.mpf(cone));log_scale=0.
        maximum={};where={};samples=0
        def price(v,f,b,Q,label):
            nonlocal samples
            r,w,wr=v;flux=b*Q;A=-r*flux/(m-1)
            Y=math.hypot(f,A);fr=m*f/r+flux/w;frr=-wr*flux/(w*w)
            second=math.hypot(frr/math.sqrt(1+w*w),wr*fr/(1+w*w)**1.5)
            angular=math.hypot((j-1/j)*A,j*f)/r
            values=dict(field=Y,height=abs(f),meridian_first=abs(fr),angular_first=angular,meridian_second=second)
            for key,value in values.items():
                if value>0:
                    z=math.log(value)+log_scale
                    if key not in maximum or z>maximum[key]:maximum[key]=z;where[key]=dict(piece=label,radius=r)
            samples+=1
        for leg,data in reversed(prepared):
            Q=math.sqrt(leg["w0"]*leg["w1"]);a=f;b=g/Q
            norm=math.hypot(a,b);a/=norm;b/=norm;log_scale+=math.log(norm)
            price(data[-1][4],a,b,Q,leg["label"])
            constant=leg["w0"]==leg["w1"] and leg["special"] is None
            for dt,x,y,left,right in reversed(data):
                if constant:
                    dr=leg["length"];r0=leg["r0"];r1=leg["r1"]
                    aa=(1-m*dr/r1)*a-dr*b
                    bb=Lam*dr/(r0*r1)*a+(1+m*dr/r0)*b
                else:
                    length=leg["length"]
                    u=(length*m/x[0],length*Q/x[1],-length*Lam*x[1]/(Q*x[0]**2))
                    v=(length*m/y[0],length*Q/y[1],-length*Lam*y[1]/(Q*y[0]**2))
                    fac=-math.sqrt(3)*dt*dt/12
                    o0=dt*(u[0]+v[0])/2+fac*(u[1]*v[2]-v[1]*u[2])
                    o1=dt*(u[1]+v[1])/2+fac*2*(u[0]*v[1]-v[0]*u[1])
                    o2=dt*(u[2]+v[2])/2+fac*2*(u[2]*v[0]-v[2]*u[0])
                    z=o0*o0+o1*o2
                    if abs(z)<1e-20:co=1+z/2;si=1+z/6
                    elif z>0:
                        h=math.sqrt(z);co=math.cosh(h);si=math.sinh(h)/h
                    else:
                        h=math.sqrt(-z);co=math.cos(h);si=math.sin(h)/h
                    aa=(co-si*o0)*a-si*o1*b;bb=-si*o2*a+(co+si*o0)*b
                norm=math.hypot(aa,bb)
                assert norm>0 and math.isfinite(norm),(leg["label"],norm)
                a=aa/norm;b=bb/norm;log_scale+=math.log(norm)
                price(left,a,b,Q,leg["label"])
            f=a;g=Q*b
        cutlog=math.log(abs(f))+log_scale
        out=dict(j=j,terminal_cone=str(cone),panels=panels,actual_cut_p_over_f=m+self.cut*g/(self.wcut*f),
            log10_cut_height_over_morse7_height=cutlog/math.log(10),
            log10_field_maximum_over_absolute_cut_height=(maximum["field"]-cutlog)/math.log(10),
            maxima_over_sampled_field={key:math.exp(value-maximum["field"]) for key,value in maximum.items()},
            maximizing_locations=where,samples=samples,
            exact_sub_ulp_positive_germ_evaluated=True,constant_plateau_transfer_exact=True,
            transfer_is_directed=False,modal_maxima_are_continuous=False,
            scope="Actual smooth finite installation only. The two Morse7 cone inputs test terminal sensitivity, not an interval proof of the numerical transfer.")
        return out

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    began=time.perf_counter();geometry=directed_geometry(cfg);world=Installation(cfg);rows=[]
    for panels in cfg["join_quadrature_panels"]:
        prepared=world.prepare(panels)
        for j in (2,3):
            for cone in cfg["terminal_cones"]:
                row=world.backward(prepared,j,cone,panels);rows.append(row);emit("PRICE",row)
                (out/"actual-extended-platform-filter-partial.json").write_text(json.dumps(dict(input=world.metadata,rows=rows),indent=2)+"\n")
        del prepared
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),reference_geometry=geometry,
        input=world.metadata,rows=rows,wall_seconds=time.perf_counter()-began,
        matched_to_the_frozen_regular_cap=False,nonlinear_fixed_metric_family=False)
    target=out/"actual-extended-platform-filter-and-morse7-installation.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(output_sha256=digest(target),config_sha256=report["config_sha256"],
        output_bytes=target.stat().st_size,rows=len(rows),wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
