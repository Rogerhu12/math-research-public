"""Price low modes backward through the actual entire finite physical tail.

The baseline is the returned broad d1=3 head. The second input changes
only finitely many physical joins and lambda values, and keeps the
proved n>=7 ratio law and literal infinite continuation. All field and
new-geometry values here are numerical; no whole-norm certificate is
inferred from the samples.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
import mpmath as mp
PARENT="r940_compute_the_wide_first_morse_cell_and_its_actual_physical_tail.py"
spec=importlib.util.spec_from_file_location("actual_wide_head",Path(__file__).with_name(PARENT))
wide=importlib.util.module_from_spec(spec);spec.loader.exec_module(wide)
old=wide.old
def st(x):return mp.nstr(x,45)
def emit(tag,row):print("ACTUAL_TAIL_FIELD_"+tag,json.dumps(row,allow_nan=False),flush=True)

class Cell(wide.Cell):
    def physical(self,r,side):
        xc,rc,vc=(self.xi,self.ri,self.vi) if side=="left" else (self.xo,self.ro,self.vo)
        dr=r/self.scale-rc
        if side=="right" and dr>=0:x=xc+2*dr/(vc+mp.sqrt(vc*vc+2*self.B*rc*dr))
        else:x=xc+dr/vc
        tolerance=mp.mpf("1e-80")*max(abs(dr),abs(vc))
        for iteration in range(50):
            rv,v=self.radius(x);assert v>0
            discrepancy=rv-r/self.scale
            if abs(discrepancy)<=tolerance:break
            x-=discrepancy/v
        else:raise ArithmeticError(("physical germ inversion",self.n,side,st(discrepancy),st(tolerance)))
        rv,v=self.radius(x);rho=self.A*(mp.exp(-x)-mp.exp(-2*x))-self.B
        return self.lam*self.scale*v,-self.lam*rho*rv/v

class Leg(old.Join):
    def __init__(self,*args,contrast_limit,**kwargs):
        super().__init__(*args,**kwargs)
        self.contrast_limit=contrast_limit;self.value_cache={};self.mesh_cache={};self.step_cache={}
    def value(self,t):
        key=st(t) if t in (0,1) else mp.nstr(t,mp.mp.dps)
        if key not in self.value_cache:self.value_cache[key]=super().value(t)
        return self.value_cache[key]
    def nodes(self,N):
        if N in self.prepared:return self.prepared[N]
        mesh=set(mp.mpf(k)/N for k in range(N+1))
        for k in range(1,65):
            t=mp.mpf(2)**(-k);mesh.add(t);mesh.add(1-t)
        mesh=sorted(mesh);accepted=[]
        def split(a,b,depth):
            m=(a+b)/2
            values=[self.value(t)[1] for t in (a,m,b)]
            assert min(values)>0
            if mp.log(max(values)/min(values))>self.contrast_limit:
                assert depth<80,("unresolved actual log contrast",str(self.left),str(self.right))
                split(a,m,depth+1);split(m,b,depth+1)
            else:accepted.append((a,b))
        for a,b in zip(mesh[:-1],mesh[1:]):split(a,b,0)
        rows=[];K=mp.mpf(0)
        for a,b in accepted:
            dt=b-a;mid=(a+b)/2;shift=dt/(2*mp.sqrt(3))
            A=self.value(mid-shift);B=self.value(mid+shift)
            K=max(K,abs(A[2])/(1+A[1]**2)**mp.mpf("1.5"),
                  abs(B[2])/(1+B[1]**2)**mp.mpf("1.5"))
            rows.append((dt,A,B))
        self.mesh_cache[N]=accepted;self.prepared[N]=(rows,K)
        return self.prepared[N]
    def steps(self,j,N):
        if (j,N) in self.step_cache:return self.step_cache[j,N]
        rows,K=self.nodes(N);m=j*j;Lam=m*(m-1);steps=[]
        for (a,b),(dt,u,v) in zip(self.mesh_cache[N],rows):
            def at(q):
                r,w,dw=q
                return self.length*mp.matrix([[m/r,self.Q/w],[-Lam*w/(self.Q*r*r),-m/r]])
            A=at(u);B=at(v)
            omega=dt*(A+B)/2-mp.sqrt(3)*dt*dt*(A*B-B*A)/12
            steps.append((a,b,old.traceless_exponential(omega)))
        self.step_cache[j,N]=steps;return steps

class Prices:
    def __init__(self,j):
        self.j=j;self.maximum={};self.locations={};self.count=0;self.geometry_K=mp.mpf(0)
    def add(self,r,w,wr,f,p,label):
        j=self.j;m=j*j
        A=-w*(p-m*f)/(m-1);fr=p/r;frr=wr/w*(m*f-p)/r
        Y=mp.sqrt(A*A+f*f)
        ang=mp.sqrt(A*A*(j-mp.mpf(1)/j)**2+(j*f)**2)/r
        second=mp.sqrt(frr*frr/(1+w*w)+wr*wr*fr*fr/(1+w*w)**3)
        values=dict(full_field=Y,height=abs(f),meridian_full_first=abs(fr),
                    angular_full_first=ang,meridian_full_second=second)
        for key,value in values.items():
            if key not in self.maximum or value>self.maximum[key]:
                self.maximum[key]=value;self.locations[key]=dict(piece=label,radius=st(r))
        self.geometry_K=max(self.geometry_K,abs(wr)/(1+w*w)**mp.mpf("1.5"));self.count+=1
    def report(self,cut_f):
        normalizer=self.maximum["full_field"]
        return dict(samples=self.count,cut_height_over_sampled_full_field=st(cut_f/normalizer),
            full_field_over_absolute_cut_height=st(normalizer/abs(cut_f)),
            maxima_over_sampled_full_field={k:st(v/normalizer) for k,v in self.maximum.items()},
            maxima_over_absolute_cut_height={k:st(v/abs(cut_f)) for k,v in self.maximum.items()},
            maximizing_locations=self.locations,
            sampled_meridian_curvature_max=st(self.geometry_K))

def raw_backward_leg(leg,j,state,N,prices,label):
    m=j*j
    state=mp.matrix([state[0],leg.w1/leg.r1*(state[1]-m*state[0])/leg.Q])
    for a,b,M in reversed(leg.steps(j,N)):
        state=old.inverse_unimodular(M)*state
        r,w,wr=leg.value(a);p=m*state[0]+r*leg.Q*state[1]/w
        prices.add(r,w,wr,state[0],p,label)
    return mp.matrix([state[0],m*state[0]+leg.r0*leg.Q*state[1]/leg.w0])

def raw_backward_cell(cell,j,state):
    C=cell.matrix(j,cell.xi)*old.inverse_unimodular(cell.matrix(j,cell.xo))
    f,fx=C*mp.matrix([state[0],cell.vo/cell.ro*state[1]])
    return mp.matrix([f,cell.ri/cell.vi*fx])

def sample_cell(cell,j,outer,prices,cfg):
    coefficient=old.inverse_unimodular(cell.matrix(j,cell.xo))*mp.matrix(
        [outer[0],cell.vo/cell.ro*outer[1]])
    nc=cfg["head_core_panels"] if cell.n<=3 else cfg["later_core_panels"]
    xs=[cell.xi+(cell.xr-cell.xi)*mp.mpf(k)/nc for k in range(nc+1)]
    xs += [cell.xr+(cell.xo-cell.xr)*mp.mpf(k)/cfg["ramp_panels"]
            for k in range(1,cfg["ramp_panels"]+1)]
    for x in xs:
        r,v=cell.radius(x);f,fx=cell.matrix(j,x)*coefficient;p=r*fx/v
        rho=cell.A*(mp.exp(-x)-mp.exp(-2*x))-cell.B
        w=cell.lam*cell.scale*v;wr=-cell.lam*rho*r/v
        prices.add(cell.scale*r,w,wr,f,p,"cell_"+str(cell.n))

def build(cfg,case):
    cells=[Cell(n,cfg) for n in range(1,cfg["terminal_inner_cell"]+1)]
    first=cells[0];cut=mp.mpf(".985");ell=mp.mpf(".0001");germ=wide.straight_falling_germ(cut)
    first.scale=(cut+ell)/first.ri;first.lam=germ(cut)[0]/(first.scale*first.vi)
    contrast=mp.mpf(cfg["maximum_adjacent_log_slope_contrast"])
    entry=Leg("cut",1,cut,cut+ell,germ,lambda r,c=first:c.physical(r,"left"),contrast_limit=contrast)
    joins=[]
    for left,right in zip(cells[:-1],cells[1:]):
        if case["name"]=="actual_wide_head":
            right.lam=first.lam*mp.exp(1-mp.mpf(right.n)**mp.mpf("2.5"))
        elif right.n<=7:right.lam=mp.mpf(case["finite_lambdas"][str(right.n)])
        else:right.lam=mp.mpf(case["finite_lambdas"]["7"])*mp.exp(
            mp.mpf(7)**mp.mpf("2.5")-mp.mpf(right.n)**mp.mpf("2.5"))
        r0=left.endpoint("right")[0]
        if case["name"]=="separated_positive_germs" and left.n<=6:
            length=mp.mpf(case["finite_bridge_widths"][str(left.n)])
            right.scale=(r0+length)/right.ri;r1=r0+length
            etaL=length/8;etaR=right.scale*right.A**2
            assert etaL+etaR<length
            w0=left.endpoint("right")[1];w1=right.endpoint("left")[1]
            c0=lambda r,w=w0:(w,mp.mpf(0))
            c1=lambda r,w=w1:(w,mp.mpf(0))
            legs=[
              Leg(left.n,str(right.n)+"_left",r0,r0+etaL,
                  lambda r,c=left:c.physical(r,"right"),c0,contrast_limit=contrast),
              Leg(str(left.n)+"_middle",str(right.n)+"_middle",r0+etaL,r1-etaR,c0,c1,contrast_limit=contrast),
              Leg(str(left.n)+"_right",right.n,r1-etaR,r1,c1,
                  lambda r,c=right:c.physical(r,"left"),contrast_limit=contrast)]
        else:
            right.scale=r0/(right.ri-right.A**2);r1=right.endpoint("left")[0]
            legs=[Leg(left.n,right.n,r0,r1,lambda r,c=left:c.physical(r,"right"),
                      lambda r,c=right:c.physical(r,"left"),contrast_limit=contrast)]
        joins.append(legs)
    return cells,joins,entry

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    mp.mp.dps=cfg["decimal_precision"];began=time.perf_counter();all_rows=[];cases=[]
    for case in cfg["cases"]:
        cells,joins,entry=build(cfg,case)
        case_row=dict(name=case["name"],terminal_inner_cell=cells[-1].n,
            terminal_inner_radius=st(cells[-1].endpoint("left")[0]),
            first_lambda=st(cells[0].lam),lambda7=st(cells[6].lam),
            positive_germs=True,geometry_is_directed=False)
        emit("INPUT",case_row);cases.append(case_row)
        for panels in cfg["join_quadrature_panels"]:
            for j in (2,3):
                last=cells[-1];m=j*j;Lam=m*(m-1)
                state=mp.matrix([1,m+mp.mpf(".85")*Lam*last.A])
                prices=Prices(j);outer={};inner={};endpoint_rows=[]
                for index in range(len(cells)-2,-1,-1):
                    for k,leg in reversed(list(enumerate(joins[index]))):
                        state=raw_backward_leg(leg,j,state,panels,prices,
                            "join_"+str(cells[index].n)+"_leg_"+str(k))
                    outer[index]=mp.matrix(state)
                    state=raw_backward_cell(cells[index],j,state)
                    inner[index]=mp.matrix(state)
                    sample_cell(cells[index],j,outer[index],prices,cfg)
                state=raw_backward_leg(entry,j,state,panels,prices,"entry")
                for index,c in enumerate(cells[:-1]):
                    endpoint_rows.append(dict(n=c.n,
                        inner_f_over_cut_f=st(inner[index][0]/state[0]),
                        outer_f_over_cut_f=st(outer[index][0]/state[0]),
                        inner_p_over_cut_f=st(inner[index][1]/state[0]),
                        outer_p_over_cut_f=st(outer[index][1]/state[0])))
                row=dict(case=case["name"],panels=panels,j=j,
                    actual_cut_p_over_f=st(state[1]/state[0]),
                    physical_outer_endpoint_before_terminal=st(cells[-2].endpoint("right")[0]),
                    **prices.report(state[0]),endpoint_amplitude_ratios=endpoint_rows,
                    scope="Backward numerical prices through all twelve cells and every actual join to cell thirteen; not a continuous field norm or a nonlinear amplitude certificate.")
                all_rows.append(row);emit("PRICE",row)
                (out/"actual-backward-tail-field-partial.json").write_text(json.dumps(
                    dict(cases=cases,rows=all_rows),indent=2,allow_nan=False)+"\n")
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),cases=cases,rows=all_rows,
        wall_seconds=time.perf_counter()-began,
        scope="The first case is the exact existing wide-head input. The second changes finitely many positive three-leg joins and lambdas, and uses the established uniform infinite cone after n=7. Every geometry or field number in this receipt remains numerical.")
    target=out/"actual-backward-tail-fields-and-separated-positive-germs.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],output_bytes=target.stat().st_size,
        rows=len(all_rows),wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
