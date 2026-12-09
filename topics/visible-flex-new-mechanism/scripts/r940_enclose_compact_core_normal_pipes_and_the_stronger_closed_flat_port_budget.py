"""Directed continuous meridian and normal-ball bounds on new compact cores."""
import hashlib,importlib.util,json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,arb_series,ctx

def import_radius(path):
    spec=importlib.util.spec_from_file_location("central_radius_proof",path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def main():
    config,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);cfg=json.loads(config.read_text())
    ctx.prec=cfg["arb_precision_bits"];began=time.perf_counter()
    mod=import_radius(Path(__file__).with_name("r940_enclose_the_whole_central_two_mode_port_with_arb_taylor_cells_and_both_infinite_tails.py"))
    ar,sym,bd=mod.ar,mod.sym,mod.bd
    class Proof(mod.CentralProof):
        def tube(self,x,R,V,h):
            X=x.union(x+h);H=arb(h.abs_upper());rho=arb((X*X-self.A).abs_upper())
            b=(self.a*self.a+rho).sqrt();ea=(self.a*H).exp();ch=(b*H).cosh();sh=(b*H).sinh()/b
            mr=arb(R.abs_upper());mv=arb(V.abs_upper())
            dr=(ea*(ch-self.a*sh)-1)*mr+ea*sh*mv
            dv=ea*rho*sh*mr+(ea*(ch+self.a*sh)-1)*mv
            rb=R+sym(dr);vb=V+sym(dv)
            if not(rb.lower()>0 and vb.lower()>0):raise ArithmeticError("A whole-cell positive radius tube failed")
            self.minimum_r=arb(min(self.minimum_r.lower(),rb.lower()))
            self.minimum_v=arb(min(self.minimum_v.lower(),vb.lower()))
            return X,rb,vb
        def integrands(self,X,R,V,lam):
            z=arb_series([X,arb(1)],prec=self.N+2);P=(-2*self.a*z).exp();w=lam*P*V
            return lam*P*V*V,V*(1+w*w).sqrt()
        def curvature(self,X,R,V,lam):
            P=(-2*self.a*X).exp();w=lam*P*V;E=1+w*w
            return lam*P*(self.A-X*X)*R/V/(E*E.sqrt()),w/(R*E.sqrt())
    results=[]
    for case in cfg["cases"]:
        q=Proof(cfg);T=ar(F(case["half_width"]));fraction=ar(F(case["q_fraction"]))
        qmin=q.a-(q.a*q.a-q.A+T*T).sqrt();qmax=q.a-(q.a*q.a-q.A).sqrt()
        R=arb(1);V=qmin+(qmax-qmin)*fraction
        nb=cfg["backward_cells"];hb=-2*T/nb
        for i in range(nb):R,V=q.backward_radius_step(T+i*hb,R,V,hb)
        left_r,left_v=R,V
        lambdas=[ar(F(v))/((2*q.a*T).exp()*V) for v in cfg["left_slopes"]]
        U=[arb(0) for _ in lambdas];arc=[arb(0) for _ in lambdas]
        maxima=[arb(0) for _ in lambdas];parallel=[arb(0) for _ in lambdas]
        point_lower=[arb(0) for _ in lambdas];point_x=[None for _ in lambdas]
        nf=cfg["forward_cells"];h=2*T/nf
        for i in range(nf):
            x=-T+i*h;X,rb,vb=q.tube(x,R,V,h);rp,vp=q.series(x,R,V);rw,vw=q.series(X,rb,vb)
            for j,lam in enumerate(lambdas):
                kp,kt=q.curvature(X,rb,vb,lam);kl,_=q.curvature(x,R,V,lam)
                if kp.upper()>maxima[j].upper():maxima[j]=arb(kp.upper())
                if kt.upper()>parallel[j].upper():parallel[j]=arb(kt.upper())
                if kl.lower()>point_lower[j].lower():point_lower[j]=arb(kl.lower());point_x[j]=bd(x)
                pp=q.integrands(x,rp,vp,lam);ww=q.integrands(X,rw,vw,lam)
                U[j]+=q.quad(pp[0],ww[0],h);arc[j]+=q.quad(pp[1],ww[1],h)
            R,V=q.end(rp,rw,h),q.end(vp,vw,h)
        radius=ar(F(cfg["new_core_normal_radius"]))
        for j,slope in enumerate(cfg["left_slopes"]):
            D=(4*R*R+U[j]*U[j]).sqrt();excess=arc[j]-(R-left_r)
            whole=(radius*maxima[j]).upper()<1 and radius.upper()<q.minimum_r.lower()
            strict_old=(point_lower[j]/4).lower()>1
            if slope=="1/4" and not whole:raise ArithmeticError("New smaller-slope entire-core gate was not resolved")
            if slope=="4" and not strict_old:raise ArithmeticError("The old steep core exclusion was not resolved")
            rec=dict(T=case["half_width"],fraction=case["q_fraction"],left_slope=slope,
                left_radius=bd(left_r),right_radius=bd(R),radius_ratio=bd(R/left_r),lambda_scale=bd(lambdas[j]),
                whole_meridian_curvature_upper=bd(maxima[j])[1],whole_parallel_curvature_upper=bd(parallel[j])[1],
                actual_height=bd(U[j]),actual_meridian_arclength=bd(arc[j]),actual_meridian_excess=bd(excess),
                whole_core_diameter_box=bd(D),new_core_normal_radius=cfg["new_core_normal_radius"],
                whole_core_normal_pipe_gate=whole,normal_pipe_product_upper=bd(radius*maxima[j])[1],
                opposite_angle_chord_gate=bd(radius/q.minimum_r)[1],
                old_slope_four_strictly_violates_closed_flat_port_curvature_gate=strict_old,
                strict_point_curvature_lower=bd(point_lower[j])[0],strict_point_x=point_x[j],
                closed_port_required_product_lower=bd(point_lower[j]/4)[0],
                backward_cells=nb,forward_cells=nf,taylor_order=q.N,arb_bits=ctx.prec,
                tube_uses_positive_two_by_two_matrix_exponential=True,
                no_nonlinear_geometry_or_complete_cap_inherited=True)
            results.append(rec);print("ACTUAL_DIRECTED_COMPACT_CORE",json.dumps(rec,allow_nan=False),flush=True)
    path=out/"directed-new-compact-core-pipes-and-port-gate.json"
    report=dict(results=results,config_sha256=hashlib.sha256(config.read_bytes()).hexdigest(),wall_seconds=time.perf_counter()-began)
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_DIRECTED_COMPACT_CORE_SUMMARY",json.dumps(dict(output_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"]),allow_nan=False),flush=True)
if __name__=="__main__":main()
