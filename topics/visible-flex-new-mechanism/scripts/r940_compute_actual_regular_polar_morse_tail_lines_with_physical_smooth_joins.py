"""Actual low-frequency Morse-tail transfer with C-infinity physical joins.

Exact Morse special-function cells are evaluated at high precision. Finite
prefixes, two terminal cones and independent join quadratures are retained.
Numerical convergence is not by itself an all-angular inverse certificate.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import mpmath as mp

def emit(label,value):print("ACTUAL_PHYSICAL_MORSE_"+label,json.dumps(value,allow_nan=False),flush=True)
def string(x):return mp.nstr(x,65)
def unit(v):
    size=mp.sqrt(v[0]**2+v[1]**2)
    return mp.matrix([v[0]/size,v[1]/size])
def smooth(t):
    if t<=0:return mp.mpf(0)
    if t>=1:return mp.mpf(1)
    g=-1/t+1/(1-t)
    if g>=0:return 1/(1+mp.exp(-g))
    e=mp.exp(g);return e/(1+e)
def smoothp(t):
    if t<=0 or t>=1:return mp.mpf(0)
    v=smooth(t)
    return v*(1-v)*(1/t**2+1/(1-t)**2)
def inverse_unimodular(M):
    return mp.matrix([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]])
def traceless_exponential(M):
    z=M[0,0]**2+M[0,1]*M[1,0]
    if z==0:return mp.eye(2)+M
    if z>0:
        k=mp.sqrt(z);c=mp.cosh(k);s=mp.sinh(k)/k
    else:
        k=mp.sqrt(-z);c=mp.cos(k);s=mp.sin(k)/k
    return c*mp.eye(2)+s*M

class MorseCell:
    def __init__(self,n,cfg):
        self.n=n;d=int(mp.ceil(mp.exp(n*n)))
        if math.isqrt(d)**2==d:d+=1
        self.d=d;D=mp.mpf(d)
        self.A=(D**(-mp.mpf(1)/2)+2*D**(-mp.mpf(9)/2))**2
        self.B=D**(-9);self.epsilon=mp.mpf(cfg["cell_right_derivative_factor"])
        self.c=mp.mpf(cfg["long_ramp_factor"])
        ratio=self.B/self.A
        right_t=2*ratio/(1+mp.sqrt(1-4*ratio))
        self.xr=-mp.log(right_t);self.xi=-mp.log(mp.mpf(3)/2)
        self.xo=self.xr+self.c*self.A**(-4)
        start=self.matrix(1,self.xr)
        self.radius_coeff=inverse_unimodular(start)*mp.matrix([1,self.epsilon*self.A**5])
        self.ri,self.vi=self.radius(self.xi);self.ro,self.vo=self.radius(self.xo)
        self.scale=None;self.lam=None;self.maps={}
        assert self.ri>0 and self.vi>0 and self.ro>self.ri and self.vo>0
    def pair(self,j,sign,x):
        mu=j*mp.sqrt(self.B);kappa=j*mp.sqrt(self.A)/2
        z=2*j*mp.sqrt(self.A)*mp.exp(-x)
        exponent=sign*mu;a=mp.mpf(1)/2+exponent-kappa;b=1+2*exponent
        pref=mp.exp(-z/2-exponent*x)
        M=mp.hyp1f1(a,b,z);Mp=(a/b)*mp.hyp1f1(a+1,b+1,z)
        return pref*M,pref*((z/2-exponent)*M-z*Mp)
    def matrix(self,j,x):
        plus,dp=self.pair(j,1,x);minus,dm=self.pair(j,-1,x)
        mu=j*mp.sqrt(self.B)
        return mp.matrix([[(plus+minus)/2,(minus-plus)/(2*mu)],
                          [(dp+dm)/2,(dm-dp)/(2*mu)]])
    def radius(self,x):
        ans=self.matrix(1,x)*self.radius_coeff
        return ans[0],ans[1]
    def backward(self,j,fp):
        if j not in self.maps:
            self.maps[j]=self.matrix(j,self.xi)*inverse_unimodular(self.matrix(j,self.xo))
        f,fx=self.maps[j]*mp.matrix([fp[0],self.vo/self.ro*fp[1]])
        return unit(mp.matrix([f,self.ri/self.vi*fx]))
    def physical(self,r,side):
        xc,rc,vc=(self.xi,self.ri,self.vi) if side=="left" else (self.xo,self.ro,self.vo)
        x=xc+(r/self.scale-rc)/vc
        for iteration in range(7):
            rv,v=self.radius(x)
            delta=(rv-r/self.scale)/v
            x-=delta
            if abs(delta)<=mp.eps*max(1,abs(x))*mp.mpf(2)**25:break
        rv,v=self.radius(x)
        rho=self.A*(mp.exp(-x)-mp.exp(-2*x))-self.B
        w=self.lam*self.scale*v
        wr=-self.lam*rho*rv/v
        assert w>0
        return w,wr
    def endpoint(self,side):
        r,v=(self.ri,self.vi) if side=="left" else (self.ro,self.vo)
        return self.scale*r,self.lam*self.scale*v

class Join:
    def __init__(self,left,right,r0,r1,leftfun,rightfun):
        self.left=left;self.right=right;self.r0=r0;self.r1=r1;self.length=r1-r0
        self.leftfun=leftfun;self.rightfun=rightfun
        self.w0=leftfun(r0)[0];self.w1=rightfun(r1)[0]
        self.Q=mp.sqrt(self.w0*self.w1);self.prepared={};self.maps={}
        assert self.length>0 and self.w0>0 and self.w1>0
    def value(self,t):
        r=self.r0+self.length*t
        wl,dl=self.leftfun(r);wr,dr=self.rightfun(r)
        s=smooth(t);sp=smoothp(t)
        w=(1-s)*wl+s*wr
        dw=(1-s)*dl+s*dr+sp*(wr-wl)/self.length
        assert w>0
        return r,w,dw
    def nodes(self,N):
        if N in self.prepared:return self.prepared[N]
        mesh=set(mp.mpf(k)/N for k in range(N+1))
        for k in range(1,13):
            t=mp.mpf(2)**(-k);mesh.add(t);mesh.add(1-t)
        mesh=sorted(mesh);nodes=[];maximum=mp.mpf(0)
        for l,r in zip(mesh[:-1],mesh[1:]):
            dt=r-l;mid=(r+l)/2;shift=dt/(2*mp.sqrt(3))
            a=self.value(mid-shift);b=self.value(mid+shift)
            maximum=max(maximum,abs(a[2])/(1+a[1]**2)**mp.mpf("1.5"),
                        abs(b[2])/(1+b[1]**2)**mp.mpf("1.5"))
            nodes.append((dt,a,b))
        self.prepared[N]=(nodes,maximum)
        return self.prepared[N]
    def forward(self,j,N):
        if (j,N) in self.maps:return self.maps[j,N]
        nodes,maximum=self.nodes(N);M=mp.eye(2);m=j*j;Lam=m*(m-1)
        def at(values):
            r,w,dw=values
            return self.length*mp.matrix([[m/r,self.Q/w],
                                          [-Lam*w/(self.Q*r*r),-m/r]])
        for dt,a,b in nodes:
            A=at(a);B=at(b)
            omega=dt*(A+B)/2-mp.sqrt(3)*dt*dt*(A*B-B*A)/12
            M=traceless_exponential(omega)*M
        self.maps[j,N]=M
        return M
    def backward(self,j,fp,N):
        f,p=fp;m=j*j
        right=mp.matrix([f,self.w1/self.r1*(p-m*f)/self.Q])
        left=inverse_unimodular(self.forward(j,N))*right
        return unit(mp.matrix([left[0],m*left[0]+self.r0*self.Q*left[1]/self.w0]))

def parent_falling_germ(rmid):
    k=mp.mpf(12)/5;eps=mp.mpf(1)/1000;b=mp.mpf(499)/500
    center=(b-rmid)/eps
    J=mp.quad(smooth,[0,center/2,center])
    coefficients=mp.taylor(smooth,center,18)
    def at(r):
        t=(b-r)/eps;dt=t-center
        integral=J+sum(coefficients[n]*dt**(n+1)/(n+1) for n in range(len(coefficients)))
        nu=k*eps*integral;nup=-k*smooth(t)
        w=nu/mp.sqrt(1-nu*nu);wr=nup/(1-nu*nu)**mp.mpf("1.5")
        return w,wr
    return at

def root_line(cells,joins,initial,j,depth,panels,terminal):
    count=depth-cells[0].n+1;last=cells[count-1];m=j*j;Lam=m*(m-1)
    if terminal=="dirichlet":
        state=last.backward(j,unit(mp.matrix([0,1])))
    elif terminal=="neumann":
        state=last.backward(j,unit(mp.matrix([1,0])))
    else:
        factor=mp.mpf(terminal.split("_")[1])
        state=unit(mp.matrix([1,m+factor*Lam*last.A]))
    for index in range(count-2,-1,-1):
        state=joins[index].backward(j,state,panels)
        state=cells[index].backward(j,state)
    first_cell_ratio=state[1]/state[0]
    state=initial.backward(j,state,panels)
    return dict(first_cell_p_over_f=string(first_cell_ratio),
                positive_cut_p_over_f=string(state[1]/state[0]),
                positive_cut_unit_line=[string(state[0]),string(state[1])])
def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);mp.mp.dps=cfg["decimal_precision"]
    began=time.perf_counter();cells=[MorseCell(n,cfg) for n in range(cfg["first_cell"],cfg["last_evaluated_cell"]+1)]
    cut=mp.mpf(cfg["positive_cut_radius"]);initial_length=mp.mpf(cfg["initial_bridge_length"])
    oldgerm=parent_falling_germ(cut+initial_length/2);wcut=oldgerm(cut)[0]
    first=cells[0];first.scale=(cut+initial_length)/first.ri
    first.lam=wcut/(first.scale*first.vi)
    initial=Join("original_positive_cut",first.n,cut,cut+initial_length,oldgerm,
                 lambda r,c=first:c.physical(r,"left"))
    joins=[];cell_rows=[]
    for old,new in zip(cells[:-1],cells[1:]):
        new.lam=first.lam*mp.exp(-(mp.mpf(new.n)**mp.mpf("2.5")-
                                  mp.mpf(first.n)**mp.mpf("2.5")))
        end=old.endpoint("right")[0]
        new.scale=end/(new.ri-new.A**2)
        start=new.endpoint("left")[0]
        joins.append(Join(old.n,new.n,end,start,
                     lambda r,c=old:c.physical(r,"right"),
                     lambda r,c=new:c.physical(r,"left")))
    for cell in cells:
        core_x=[cell.xi+(cell.xr-cell.xi)*k/64 for k in range(65)]
        ramp_x=[cell.xr+(cell.xo-cell.xr)*mp.mpf(k)/16 for k in range(17)]
        curvature=mp.mpf(0);minimum=mp.inf
        for x in core_x+ramp_x:
            r,v=cell.radius(x);rho=cell.A*(mp.exp(-x)-mp.exp(-2*x))-cell.B
            w=cell.lam*cell.scale*v;wr=-cell.lam*rho*r/v
            assert r>0 and v>0 and w>0
            curvature=max(curvature,abs(wr)/(1+w*w)**mp.mpf("1.5"));minimum=min(minimum,w)
        row=dict(n=cell.n,d=cell.d,A=string(cell.A),B=string(cell.B),
             radial_scale=string(cell.scale),lambda_value=string(cell.lam),
             physical_left_radius=string(cell.endpoint("left")[0]),
             physical_right_radius=string(cell.endpoint("right")[0]),
             physical_left_slope=string(cell.endpoint("left")[1]),
             physical_right_slope=string(cell.endpoint("right")[1]),
             sampled_meridian_curvature_max=string(curvature),
             sampled_minimum_positive_slope=string(minimum),
             exact_morse_fundamental_wronskian_errors={str(j):string(abs(mp.det(cell.matrix(j,cell.xi))-1)) for j in (1,2,3)})
        cell_rows.append(row);emit("EXACT_CELL",row)
    all_rows=[];join_rows=[]
    for panels in cfg["join_quadrature_panels"]:
        for index,join in enumerate([initial]+joins):
            nodes,maximum=join.nodes(panels)
            for j in (2,3):join.forward(j,panels)
            row=dict(join=index,left=str(join.left),right=str(join.right),panels=panels,
                subintervals=len(nodes),physical_width=string(join.length),
                slope_ratio=string(join.w1/join.w0),
                sampled_continuous_germ_join_curvature_max=string(maximum),
                wronskian_errors={str(j):string(abs(mp.det(join.forward(j,panels))-1)) for j in (2,3)})
            join_rows.append(row);emit("ACTUAL_SMOOTH_JOIN",row)
        for depth in range(cfg["first_terminal_depth"],cfg["last_evaluated_cell"]+1):
            for j in (2,3):
                for terminal in ["dirichlet","neumann","cone_0.8","cone_0.9"]:
                    row=dict(depth=depth,j=j,panels=panels,terminal=terminal,
                             **root_line(cells,joins,initial,j,depth,panels,terminal))
                    all_rows.append(row);emit("FINITE_PREFIX_LINE",row)
    last=cfg["last_evaluated_cell"];fine=max(cfg["join_quadrature_panels"])
    comparison=[]
    for j in (2,3):
        group=[v for v in all_rows if v["depth"]==last and v["j"]==j and v["panels"]==fine]
        values=[mp.mpf(v["positive_cut_p_over_f"]) for v in group]
        comparison.append(dict(j=j,cut_p_over_f_min=string(min(values)),cut_p_over_f_max=string(max(values)),
            spread_across_four_terminal_inputs=string(max(values)-min(values))))
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),decimal_precision=mp.mp.dps,
        actual_cut_radius=string(cut),actual_cut_slope=string(wcut),
        first_lambda=string(first.lam),cells=cell_rows,joins=join_rows,
        all_finite_prefix_lines=all_rows,deepest_prefix_comparison=comparison,
        wall_seconds=time.perf_counter()-began,
        scope="Exact special-function Morse cells and actual C-infinity finite-prefix joins, with numerical Magnus convergence. Infinite-tail cone invariance, continuous full tail geometry, all-angular inverse and nonlinear bending are not certified by this numerical receipt.")
    path=out/"actual-physical-morse-prefix-and-cut-lines.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(output_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
       output_bytes=path.stat().st_size,wall_seconds=report["wall_seconds"],
       config_sha256=report["config_sha256"],deepest_prefix_comparison=comparison))
if __name__=="__main__":main()
