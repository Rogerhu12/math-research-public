"""Evaluate a genuinely wider physical Morse tail from the d_1=3 cell.

This is numerical input construction, not a directed certificate.  The old
finite-prefix solver is reused only as executable definitions.  The physical
head, every join, the cut lines and the field prices are computed anew.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
import mpmath as mp
PARENT="r940_compute_actual_regular_polar_morse_tail_lines_with_physical_smooth_joins.py"
spec=importlib.util.spec_from_file_location("actual_morse_definitions",Path(__file__).with_name(PARENT))
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
def emit(tag,row):print("ACTUAL_WIDE_MORSE_"+tag,json.dumps(row,allow_nan=False),flush=True)
def st(x):return mp.nstr(x,70)

class Cell(old.MorseCell):
    def physical(self,r,side):
        xc,rc,vc=(self.xi,self.ri,self.vi) if side=="left" else (self.xo,self.ro,self.vo)
        dr=r/self.scale-rc
        if side=="right" and dr>=0:
            x=xc+2*dr/(vc+mp.sqrt(vc*vc+2*self.B*rc*dr))
        else:x=xc+dr/vc
        converged=False
        for iteration in range(40):
            rv,v=self.radius(x)
            assert v>0
            delta=(rv-r/self.scale)/v
            x-=delta
            if abs(delta)<=mp.mpf("1e-48")*max(1,abs(x)):
                converged=True;break
        assert converged,("Actual physical inversion failed",self.n,side,st(r),st(delta))
        rv,v=self.radius(x);rho=self.A*(mp.exp(-x)-mp.exp(-2*x))-self.B
        assert v>0
        return self.lam*self.scale*v,-self.lam*rho*rv/v

def straight_falling_germ(cut):
    def at(r):
        nu=mp.mpf("0.03")-mp.mpf("2.4")*(r-cut)
        return nu/mp.sqrt(1-nu*nu),-mp.mpf("2.4")/(1-nu*nu)**mp.mpf("1.5")
    return at

def root_state(cells,joins,initial,j,panels,cone):
    last=cells[-1];m=j*j;Lam=m*(m-1)
    state=old.unit(mp.matrix([1,m+mp.mpf(cone)*Lam*last.A]))
    for index in range(len(cells)-2,-1,-1):
        state=joins[index].backward(j,state,panels)
        state=cells[index].backward(j,state)
    return initial.backward(j,state,panels)

def forward_join(join,j,fp,panels):
    m=j*j
    v=mp.matrix([fp[0],join.w0/join.r0*(fp[1]-m*fp[0])/join.Q])
    q=join.forward(j,panels)*v
    return mp.matrix([q[0],m*q[0]+join.r1*join.Q*q[1]/join.w1])

def head_prices(cells,joins,initial,j,panels,cutstate,cfg):
    m=j*j;state=cutstate/cutstate[0];rows=[]
    cut_r=initial.r0;cut_w=initial.w0
    rows.append([cut_r,state[0],state[1],cut_w])
    state=forward_join(initial,j,state,panels)
    # Price the physically broad head.  The exact infinite flatness is a
    # separate theorem; forward roundoff is not used in the deep cells.
    for index,cell in enumerate(cells[:cfg["priced_head_cells"]]):
        coeff=old.inverse_unimodular(cell.matrix(j,cell.xi))*mp.matrix(
            [state[0],cell.vi/cell.ri*state[1]])
        core=[cell.xi+(cell.xr-cell.xi)*k/cfg["field_core_panels"]
              for k in range(cfg["field_core_panels"]+1)]
        ramp=[cell.xr+(cell.xo-cell.xr)*mp.mpf(k)/cfg["field_ramp_panels"]
              for k in range(1,cfg["field_ramp_panels"]+1)]
        for x in core+ramp:
            r,v=cell.radius(x);f,fx=cell.matrix(j,x)*coeff
            p=r*fx/v;w=cell.lam*cell.scale*v
            rows.append([cell.scale*r,f,p,w])
        q=cell.matrix(j,cell.xo)*coeff
        state=mp.matrix([q[0],cell.ro/cell.vo*q[1]])
        if index+1<cfg["priced_head_cells"]:state=forward_join(joins[index],j,state,panels)
    Y=[];mer=[];ang=[]
    for r,f,p,w in rows:
        A=-w*(p-m*f)/(m-1)
        Y.append(mp.sqrt(A*A+f*f))
        mer.append(abs(p/r)/mp.sqrt(1+w*w))
        ang.append(mp.sqrt(A*A*(j-mp.mpf(1)/j)**2+(j*f)**2)/r)
    normalizer=max(Y);i=Y.index(normalizer)
    return dict(j=j,priced_head_cells=cfg["priced_head_cells"],
        scope="Numerical broad-head samples, normalized by the maximum on this head only; joins between its endpoints are not included in the field suprema.",
        cut_p_over_f=st(cutstate[1]/cutstate[0]),
        head_max_over_unit_cut_height=st(normalizer),
        physical_radius_of_sampled_head_max=st(rows[i][0]),
        cut_height_over_sampled_head_max=st(1/normalizer),
        physical_meridian_height_derivative_sample_max=st(max(mer)/normalizer),
        physical_angular_field_derivative_sample_max=st(max(ang)/normalizer),
        last_priced_endpoint_f_over_cut_height=st(rows[-1][1]),
        last_priced_endpoint_p_over_cut_height=st(rows[-1][2]))

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);mp.mp.dps=cfg["decimal_precision"]
    began=time.perf_counter()
    cells=[Cell(n,cfg) for n in range(cfg["first_cell"],cfg["last_evaluated_cell"]+1)]
    cut=mp.mpf(cfg["positive_cut_radius"]);ell=mp.mpf(cfg["initial_bridge_length"])
    germ=straight_falling_germ(cut);first=cells[0]
    first.scale=(cut+ell)/first.ri;first.lam=germ(cut)[0]/(first.scale*first.vi)
    initial=old.Join("straight_falling_cut",first.n,cut,cut+ell,germ,
        lambda r,c=first:c.physical(r,"left"))
    joins=[]
    for left,right in zip(cells[:-1],cells[1:]):
        right.lam=first.lam*mp.exp(-(mp.mpf(right.n)**mp.mpf("2.5")-1))
        r0=left.endpoint("right")[0];right.scale=r0/(right.ri-right.A**2)
        r1=right.endpoint("left")[0]
        joins.append(old.Join(left.n,right.n,r0,r1,
            lambda r,c=left:c.physical(r,"right"),lambda r,c=right:c.physical(r,"left")))
    cr=[]
    nodes,weights=mp.gauss_quadrature(cfg["height_gauss_order"],"legendre")
    for cell in cells:
        samples=cfg["head_geometry_panels"] if cell.n<=2 else 128
        core=[cell.xi+(cell.xr-cell.xi)*mp.mpf(k)/samples for k in range(samples+1)]
        ramp=[cell.xr+(cell.xo-cell.xr)*mp.mpf(k)/64 for k in range(1,65)]
        K=mp.mpf(0);W=mp.mpf(0);para=mp.mpf(0)
        for x in core+ramp:
            r,v=cell.radius(x);rho=cell.A*(mp.exp(-x)-mp.exp(-2*x))-cell.B
            w=cell.lam*cell.scale*v;wr=-cell.lam*rho*r/v
            assert r>0 and v>0
            K=max(K,abs(wr)/(1+w*w)**mp.mpf("1.5"));W=max(W,w)
            para=max(para,w/mp.sqrt(1+w*w)/(cell.scale*r))
        edges=[cell.xi+(cell.xr-cell.xi)*mp.mpf(k)/8 for k in range(9)]+[cell.xo]
        height=mp.mpf(0)
        for a,b in zip(edges[:-1],edges[1:]):
            for z,q in zip(nodes,weights):
                x=(a+b)/2+(b-a)*z/2;r,v=cell.radius(x)
                height+=q*(b-a)/2*cell.lam*cell.scale**2*v*v
        row=dict(n=cell.n,d=str(cell.d),A=st(cell.A),B=st(cell.B),
            ri=st(cell.ri),vi=st(cell.vi),ro=st(cell.ro),vo=st(cell.vo),
            radial_scale=st(cell.scale),lambda_value=st(cell.lam),
            physical_left_radius=st(cell.endpoint("left")[0]),
            physical_right_radius=st(cell.endpoint("right")[0]),
            physical_left_slope=st(cell.endpoint("left")[1]),
            physical_right_slope=st(cell.endpoint("right")[1]),
            sampled_meridian_curvature_max=st(K),sampled_slope_max=st(W),
            sampled_parallel_curvature_max=st(para),height_gauss_quadrature=st(height),
            geometry_is_directed=False,
            wronskian_errors={str(j):st(abs(mp.det(cell.matrix(j,cell.xi))-1)) for j in (1,2,3)})
        cr.append(row);emit("CELL",row)
    jr=[];lr=[];prices=[]
    for panels in cfg["join_quadrature_panels"]:
        for index,join in enumerate([initial]+joins):
            nodes,K=join.nodes(panels)
            for j in (2,3):join.forward(j,panels)
            height=sum(dt*join.length*(a[1]+b[1])/2 for dt,a,b in nodes)
            row=dict(join=index,left=str(join.left),right=str(join.right),panels=panels,
                subintervals=len(nodes),physical_width=st(join.length),
                sampled_meridian_curvature_max=st(K),height_quadrature=st(height),
                slope_ratio=st(join.w1/join.w0),
                wronskian_errors={str(j):st(abs(mp.det(join.forward(j,panels))-1)) for j in (2,3)})
            jr.append(row);emit("JOIN",row)
        for j in (2,3):
            for cone in ("0.8","0.85","0.9"):
                v=root_state(cells,joins,initial,j,panels,cone)
                row=dict(j=j,panels=panels,terminal_cone=cone,cut_p_over_f=st(v[1]/v[0]))
                lr.append(row);emit("LINE",row)
                if cone=="0.85" and panels==max(cfg["join_quadrature_panels"]):
                    row=head_prices(cells,joins,initial,j,panels,v,cfg)
                    prices.append(row);emit("HEAD_FIELD",row)
    fine=max(cfg["join_quadrature_panels"])
    height=sum(mp.mpf(r["height_gauss_quadrature"]) for r in cr)+sum(
        mp.mpf(r["height_quadrature"]) for r in jr if r["panels"]==fine)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),cells=cr,joins=jr,
        finite_prefix_cut_lines=lr,numerical_head_fields=prices,
        height_to_seventh_outer_endpoint=st(height),
        seventh_physical_outer_radius=st(cells[-1].endpoint("right")[0]),
        proposed_outer_flat_circle=cfg["proposed_outer_flat_circle"],
        wall_seconds=time.perf_counter()-began,
        scope="A changed finite physical head with actual smooth joins. The n>=7 low-mode cone theorem applies because its scale ratios are unchanged. These numerical prefix, geometry and field values are not directed certificates and do not prove matching to the regular pole or a nonlinear family.")
    target=out/"actual-wide-first-morse-cell-tail.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],output_bytes=target.stat().st_size,
        height_to_seventh_outer_endpoint=report["height_to_seventh_outer_endpoint"],
        seventh_physical_outer_radius=report["seventh_physical_outer_radius"],
        wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
