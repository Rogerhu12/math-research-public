"""Exact rational checks for the two newly specified finite-entrance references."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
import traceback

def R(s): return Q(str(s))
def val(c,x): return sum(v*x**i for i,v in enumerate(c))
def integ(c,x): return sum(v*x**(i+1)/(i+1) for i,v in enumerate(c))
def square(c):
    return [sum(c[i]*c[j] for i in range(len(c)) for j in range(len(c)) if i+j==k)
            for k in range(2*len(c)-1)]

def check_reference(first):
    if first:
        a,b,T=R(".07"),R(".90"),R(".60")
        s=[Q(0),0,0,10,-15,6]
        v=[a]+[-(a+b)*z for z in s[1:]]
        vv=square(v)
        P=lambda x:R("1.0112")+T*integ(v,x)
        Z=lambda x:R(".325")+T*x-T*integ(vv,x)/2
        N=64
        zlimit=R(".834")
        def upper(l,h):
            pm=R("1.022") if l<Q(1,4) else P(l)
            u=min(h,max(l,Q(1,2)))
            ds=30*u*u*(1-u)**2
            vmax=max(abs(val(v,l)),abs(val(v,h)))
            return pm,((a+b)*ds)**2,16*T*T*(1-vmax*vmax)
        tag="finite-negative-.32-positive-.60"
    else:
        b,T,e=Q(23,25),Q(24,25),Q(11,10**6)
        s=[Q(0),0,0,0,0,21,-35,15];ss=square(s)
        P=lambda x:R("1.000001")+T*(e*x-b*integ(s,x))
        Z=lambda x:R(".086")+T*(x-b*b*integ(ss,x)/2+b*e*integ(s,x))
        N=256;zlimit=R(".936")
        def upper(l,h):
            pm=P(l)+e*T*(h-l)
            u=min(h,max(l,Q(2,3)))
            ds=105*u**4*(1-u)**2
            vmax=max(e,b*val(s,h))
            return pm,((b+e)*ds)**2,16*T*T*(1-vmax*vmax)
        tag="fixed-negative-.080001-positive-.96"
    radius_margin=None;curvature_margin=None;ri=ci=-1
    for j in range(N):
        l,h=Q(j,N),Q(j+1,N)
        p,lhs,rhs=upper(l,h)
        rm=R("1.19")**2-p*p-Z(h)**2;cm=rhs-lhs
        assert rm>0,(tag,"radius",j,str(rm))
        assert cm>0,(tag,"curvature",j,str(cm))
        if radius_margin is None or rm<radius_margin:radius_margin=rm;ri=j
        if curvature_margin is None or cm<curvature_margin:curvature_margin=cm;ci=j
    assert Z(Q(1))<zlimit
    return dict(name=tag,whole_interval_panels=N,
        minimum_radius_squared_margin=str(radius_margin),radius_margin_panel=ri,
        minimum_curvature_squared_margin=str(curvature_margin),curvature_margin_panel=ci,
        end_height_upper=str(Z(Q(1))),end_height_ceiling=str(zlimit))

def auxiliary_checks():
    checks={}
    def gt(name,lhs,rhs):
        assert lhs>rhs,(name,str(lhs),str(rhs))
        checks[name]=str(lhs-rhs)
    b=R(".035");x=Q(1,5);a=R(".07");L=R(".32")
    term=total=Q(1)
    for j in range(1,13):
        term*=R("4.05")/j;total+=term
    gt("exp_4_05_partial_sum_exceeds_2_over_b",total,2/b)
    y=R(".03502")
    gt("sine_lower_for_arcsin_b",y-y**3/6,b)
    gt("elliptic_integral_upper_slack",R("1.00372"),1+b*b*R("4.05")/2+b*y)
    gt("minimum_curvature_bound",1/(R(".24")+R("1.194")/b),R(".0291"))
    gt("maximum_curvature_bound",R("4.143"),1/(R(".24")+R("1.189")*b*b))
    v=R(".0040544")
    J2=30*a*L*(x*x/2-x**3/3)**2/(R(".0291")**2-v*v)
    gt("localized_characteristic_cone_squared",R(".495")**2,J2)
    gt("ellipse_denominator_power_base",1-(R(".495")/R("1.189"))**2,R(".826"))
    gt("ellipse_denominator_square_root",R(".826"),R(".908")**2)
    gt("local_oval_curvature_ceiling",R(".039")*(R(".24")*b+R("1.189")*R(".826")*R(".908")),b)
    gt("negative_meridian_curvature_exceeds_4_33",R(".168")**2,R("4.33")**2*(R(".039")**2-v*v))
    p=R("1.0112")+R(".60")*(R(".07")/2-R(".97")*Q(5,64))
    z=R(".3241")+R(".60")*(Q(1,2)-R(".525")*(Q(1,4)*R(".07")**2+Q(1,8)*R(".20")**2+Q(1,8)*R(".415")**2))
    gt("reference_midpoint_radius",p,R(".986"))
    gt("reference_midpoint_height",z,R(".615"))
    gt("diameter_squared_exceeds_2_32_squared",4*(R(".986")**2+R(".615")**2),R("2.32")**2)
    gt("curvature_requirement_below_4_311",R("4.311"),10/R("2.32"))
    gt("analytic_oval_strip_denominator",b*b-R(".01601")**2,R(".0311")**2)
    gt("analytic_initial_norm",R("1.96"),R(".04")*(R(".24")+R("1.195")*b*b/R(".0311")**3))
    E=R("2.01");sigma=R(".016")-R(".023")*R(".080001")
    gt("analytic_energy_derivative",R(".00015"),R(".000012")*E**3+R(".000024")*E)
    gt("analytic_jacobian_derivative",R(".00005"),R(".000012")*E**2*R("1.001"))
    gt("analytic_real_derivative",Q(54),E/(R("2.718")*sigma))
    gt("cutoff_P_derivative",Q(55),54/R(".999")+R(".000012")*E**2*(E/R(".02")))
    gt("cutoff_V_derivative",R("1.1"),R(".0004")/(R(".02")*R(".999"))*54+(R(".000024")+R(".000012")*E**2)*E)
    pmin=1/R("4.143")
    gt("cutoff_L_upper",R("4.15"),1/(pmin-R(".000055")))
    gt("cutoff_L_lower",1/(1/R(".029099")+R(".000055")),R(".028"))
    gt("cutoff_m_upper",R(".020"),(R(".0196")*pmin+R(".0000011"))/(pmin-R(".000055")))
    gt("cutoff_n_upper",R(".015"),R("1.000001")*R(".0004")/R(".028"))
    mu,lam,U=R(".999"),R(".028"),R("4.15")
    gt("periodic_Green_oscillation",R(".95"),Q(22,7)**2*(mu-lam)*(U-mu)/(8*(U-lam)*mu))
    gt("reset_kernel_coefficient",(1-R(".000011")/R(".668"))/(2*R("1.00002")),R(".4999"))
    gt("reset_shear_loss",R(".012"),R(".021")**2/(R(".668")**4*R(".4")*R(".4999")))
    gt("reset_quadratic_lower",(mu-lam)/mu*R(".9")*4*R(".4999")/R(".95"),R("1.83"))
    bb,eps,TT=R(".92"),R(".000011"),R(".96")
    gt("reset_curvature_quadratic_upper",R("1.71"),105*(bb+eps)/(64*TT**3))
    gt("reset_curvature_absolute_upper",R(".56"),(bb+eps)*105*Q(2,3)**4*Q(1,3)**2/(4*TT))
    gt("reset_tail_floor",4*R(".4999")*TT**2-R(".034")*TT/R(".668")**2,R("1.76"))
    gt("new_reference_pole_height",R("1.174"),R(".936")+R(".427")*R(".670")-(1-bb)*R(".6")/bb+R(".004")*(R(".427")/2+R(".392")))
    return checks

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,required=True);args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True);t=time.perf_counter_ns()
    report=dict(status="started",arithmetic="stdlib Fraction, exact rational inequalities",
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        proof_draft_blobs=["f1611912eeaf06e85defc9026c1ad534afa6eac6","f8f3974348ef2e444d5b0d29e4444d5fc16078e2","9ce89d6fe0cbc0a5e516cd33b57f505fffe0cdfa"],
        PDE_solves=0,polar_integrations=0,material_fits=0)
    try:
        report["references"]=[check_reference(True),check_reference(False)]
        report["positive_exact_margins"]=auxiliary_checks()
        report["status"]="all specified rational inequalities passed"
    except Exception as exc:
        report.update(status="failed exact comparison",error=repr(exc),traceback=traceback.format_exc())
        raise
    finally:
        report["inner_ns"]=time.perf_counter_ns()-t
        data=(json.dumps(report,sort_keys=True,indent=2)+"\n").encode()
        (args.out/"summary.json").write_bytes(data)
        print("RATIONAL_REFERENCE_BUDGETS",json.dumps(report,sort_keys=True),flush=True)
        print("SUMMARY_HASH",len(data),hashlib.sha256(data).hexdigest(),flush=True)

if __name__=="__main__":main()
