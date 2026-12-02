"""One adjoint-directed change of the received bounded physical lens.

One saved physical backbone, one distributed change of canonical length, and
one original flat cone length. The twofold Robin coefficient is affine in
the latter, so all new inputs use a linear elimination, not a root search.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq

import r938_first_cubic_and_conditional_fifth_on_the_bounded_negative_turn as original

ports=original.ports
SIGNED=original.signed
REPORT="29cad9530d5746b271ab69c001c25bc8a73dff8e685ccbbb74b1b23a59a1122c"
STATE="04e0f88b4c00b2d2aac8e2218df819a54e68ce18a3fb20f1270350728ad82388"
CUT=float.fromhex("0x1.4b7759c0f72bcp-4")
LOWS=(0.,2/3,.79)
STEP=.003
WAIST=.005


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pack(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    raise TypeError(type(v).__name__)


class Frozen:
    def __init__(self,raw,stride):
        points=raw["physical_p_z_beta_a_b_x"];lengths=raw["arclengths"]
        grid=raw["local_coordinates"][::stride]
        self.rad=float(raw["radius"]);self.points=points;self.lengths=lengths;self.node_count=len(grid)
        self.speeds=[];self.blocks=[]
        for j,(table,width) in enumerate(zip(points,lengths,strict=True)):
            p,z,beta,a,b,x=table[:,::stride]
            def normal(u,p,beta,j=j,width=width):
                if j<3:return original.profile(LOWS[j]+width*u)
                if j==3:return 0.
                if j==4:return -4*original.step(u)
                if j==5:return -4.
                w=original.step(u)
                return -4*(1-w)+w*np.sin(beta)/p
            n=np.array([normal(u,r,ang) for u,r,ang in zip(grid,p,beta,strict=True)])
            ps=CubicHermiteSpline(grid,p,-width*np.cos(beta))
            bs=CubicHermiteSpline(grid,beta,-width*n)
            def coeff(u,ps=ps,bs=bs,width=width,normal=normal):
                p=float(ps(u));beta=float(bs(u));si=np.sin(beta)
                return self.rad*width*si/p**2,normal(u,p,beta)*(p/si)**3/self.rad**2
            self.speeds.append(coeff)
            self.blocks.append((None,coeff))
        self.cone=self.rad*(points[3,5,-1]-points[3,5,0])
        if min(self.cone,self.rad)<=0 or len(self.blocks)!=7:
            raise ValueError("wrong physical piece ordering")

    def lens(self,delta):
        return np.zeros(1)


def vector(z,q):
    v=ports.clear_rhs(z[:11],q,z[11])
    return np.r_[v,0.]


def endpoint(z):
    y,v,a,b,h,g,P,G,ip,ih,_,d=z
    h4=4*(h+g);f4=4*(P+G)
    n=ip*h4-f4*ih+ports.disk_cleared(y,v,a,h4,h4*P-f4*h)
    return np.array([2*(a+b),d-y*y+v*v,n/(d*d*h4)])


def jac(fun,z):
    # These functions are rational/polynomial and have real coefficients.
    eye=np.eye(len(z),dtype=complex)
    return np.stack([fun(z+1e-20j*v).imag/1e-20 for v in eye],axis=-1)


def integrate(fun,z,tol,reverse=False):
    args=(1.,0.) if reverse else (0.,1.)
    s=solve_ivp(fun,args,z,method="DOP853",rtol=tol,atol=STEP*tol,
                dense_output=True,max_step=.10)
    if not s.success:raise ValueError(s.message)
    return s


def adjoint(material,low,tol):
    z=np.zeros(12);z[[0,2,4]]=1.;z[-1]=low["D0"]
    forward=[];err=np.zeros(4)
    for j,co in enumerate(material.speeds):
        def rhs(u,z,co=co):
            speed,q=co(u)
            return speed*vector(z,q)
        sol=integrate(rhs,z,tol);z=sol.y[:,-1];forward.append(sol.sol)
        u=np.linspace(0.,1.,129);p,_,beta,a,b,_=material.points[j]
        expect=np.stack([1/p,1/(material.rad*np.tan(beta)),a,b/material.rad])
        err=np.maximum(err,np.max(abs(sol.sol(u)[:4]-expect),axis=1))
    cost=endpoint(z)
    report=dict(signed_costs=cost.tolist(),saved_source_field_errors=err.tolist(),
                restored_I3_difference=float(cost[2]-low["I3"]),
                restored_H2_difference=float(cost[0]-low["H2"]))
    if (np.max(err)>3e-6 or abs(cost[1])>3e-6 or abs(cost[0])>5e-6 or
        abs(cost[2]-low["I3"])>5e-6*(1+abs(low["I3_annulus"])+abs(low["I3_disk"]))):
        raise ValueError("fixed normalized baseline recovery failed: "+str(report))
    adj=jac(endpoint,z)
    backward=[None]*len(forward)
    for j in range(len(forward)-1,-1,-1):
        def rhs(u,flat,j=j):
            speed,q=material.speeds[j](u);z=forward[j](u)
            return (-speed*flat.reshape(3,12)@jac(lambda y:vector(y,q),z)).ravel()
        rr=integrate(rhs,adj.ravel(),tol,True)
        backward[j]=rr.sol;adj=rr.y[:,-1].reshape(3,12)
    dd=adj[1,-1]
    if abs(dd-1)>1e-7:raise ValueError("geometric scale derivative differs from one")
    elim=adj[[0,2],-1]/dd
    def local(j,u):
        speed,q=material.speeds[j](u);r=backward[j](u).reshape(3,12)
        return speed,(r[[0,2]]-elim[:,None]*r[1])@vector(forward[j](u),q)
    _,cone=local(3,.5)
    if abs(cone[0])<1e-9:raise ValueError("twofold cone width lost rank")
    def density(u):
        speed,col=local(5,u)
        return speed*np.array([col[0],col[1]-col[0]*cone[1]/cone[0]])
    report.update(scale_elimination=elim.tolist(),cone_coefficient=cone.tolist())
    return density,cone,report


def bump(u,center,w):
    return max(0.,1-((u-center)/w)**2)**3


def choose(density,cone):
    nodes,ws=leggauss(24);out=[]
    for center in np.arange(4,29)/32:
        width=.12
        vals=np.stack([density(center+width*xi)*bump(center+width*xi,center,width)
                       for xi in nodes])
        vec=width*(ws@vals)
        out.append(dict(center=float(center),width=width,
                        H2=float(vec[0]),I3=float(vec[1]),cone=float(-vec[0]/cone[0])))
    best=max(out,key=lambda row:abs(row["I3"]))
    return best,out


class Changed:
    def __init__(self,source,row,u,tol):
        self.amount=float(u);self.blocks=[]
        co=source.speeds[5]
        def mid(t):
            w,q=co(t)
            scale=1+u*bump(t,row["center"],row["width"])
            if scale<=0:raise ValueError("negative true canonical length density")
            return w*scale,q
        # Propagate the two endpoint coefficients of the affine true H2 in cone length.
        # Start at the genuine original cone inlet with its stored physical twofold column.
        a=source.points[3,3,0];b=source.points[3,4,0]/source.rad
        pair=np.array([[a,2*b],[b,0.]])
        for j in (4,5,6):
            coeff=mid if j==5 else source.speeds[j]
            def rhs(t,y,coeff=coeff):
                w,q=coeff(t);aa,bb=y.reshape(2,2)
                return (w*np.stack([2*bb,2*q*aa])).ravel()
            pair=integrate(rhs,pair.ravel(),tol).y[:,-1].reshape(2,2)
        A,B=2*pair.sum(axis=0)
        if abs(B)<1e-9:raise ValueError("lost linear cone denominator")
        self.cone=float(-A/B)
        if self.cone<=0:raise ValueError("root requires a nonpositive physical cone")
        for j,old in enumerate(source.speeds):
            if j==3:
                def adjusted(t):
                    return self.cone,0.
                self.blocks.append((None,adjusted))
            else:
                self.blocks.append((None,mid if j==5 else old))
        self.affine=[float(A),float(B)]

    def lens(self,unused):return np.zeros(1)


def evaluate(source,control,x,tol,archive,geom=True):
    model=Changed(source,control,x,tol)
    low=ports.direct(model,[0.],tol,geometry=geom)
    # Test the signed first column across all material pieces of the actual new input.
    def geom_first(y,q):
        Y,V,a,b,_=y
        return np.array([V,q*Y,2*b,2*q*a,1/Y**2])
    _,pieces=ports.true_step(model,[0.],geom_first,np.array([1.,0.,1.,0.,0.]),tol,True)
    grid=np.linspace(0.,1.,129)
    states=np.stack([sol.sol(grid) for _,_,sol in pieces])
    speed_q=np.array([[co(t) for t in grid] for _,co,_ in pieces])
    first_min=float(states[:,2].min())
    name="material_"+float(x).hex().replace("+","P").replace("-","M")+"_"+float(tol).hex().replace("+","P").replace("-","M")+".npz"
    path=archive/name;tmp=path.with_suffix(".tmp")
    with tmp.open("wb") as f:
        np.savez_compressed(f,local_coordinate=grid,source_geometry_sha256=STATE,
            initial_sphere_radius=source.rad,new_cone_length=model.cone,
            original_cone_length=source.cone,physical_frozen_cut=CUT,
            changed_cone_local_coordinate="fraction_of_new_canonical_length",
            new_Y_V_a_b_dimensionless_z=states,canonical_speed_q=speed_q,
            compression_amplitude=x,control_center=control["center"],control_width=control["width"],
            new_tail_chi=low["chi"],waist_halfwidth=WAIST,source_node_count=source.node_count)
    tmp.replace(path)
    baseline=dict(amount=x,cone=model.cone,affine_H2_coefficients=model.affine,
                  material_checkpoint=dict(name=name,bytes=path.stat().st_size,sha256=digest(path)),
                  first_sample_min=first_min,low=low)
    good=(first_min>0 and abs(low["H2"])<8e-6 and low["kappa_D_over_10"]<1
          and low["old_oval_marked_lower_if_reached"]>.3)
    baseline["sampled_material_screen"]=bool(good)
    return baseline,model


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--summary",required=True,type=Path);p.add_argument("--state",required=True,type=Path)
    p.add_argument("--output",required=True,type=Path)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    if digest(a.summary)!=REPORT or digest(a.state)!=STATE:raise ValueError("wrong received artifacts")
    prior=json.loads(a.summary.read_bytes());entry=prior["refinements"][-1];low=entry["physical_lower"]
    if (prior["single_first_root"]["fixed_hex"]!=CUT.hex() or entry["geometry_checkpoint"]["sha256"]!=STATE
        or entry["angular_points"]!=64 or not entry["physical_first_screen"] or entry["cubic_residual_screen"]):
        raise ValueError("wrong branch or physical gate")
    doc=dict(source_sha256=digest(Path(__file__)),received_summary=REPORT,received_geometry=STATE,
             original_root_searches=0,nonlinear_twofold_root_searches=0,old_I3=low["I3"],
             frozen_controls=[],trials=[],status="entered")
    start=time.perf_counter_ns();target=a.output/"summary.json"
    def save():
        doc["elapsed_ns"]=time.perf_counter_ns()-start
        tmp=target.with_suffix(".tmp");tmp.write_text(json.dumps(doc,default=pack,allow_nan=False)+"\n");tmp.replace(target)
    save();old_waist=ports.WAIST
    try:
        with np.load(a.state,allow_pickle=False) as raw:
            if float(raw["cut_length"])!=CUT or float(raw["waist"])!=WAIST:raise ValueError("NPZ identity mismatch")
            cores=[Frozen(raw,x) for x in (2,1)]
        ports.WAIST=WAIST
        for source,tol in zip(cores,(2e-10,3e-12),strict=True):
            den,cone,report=adjoint(source,low,tol)
            best,actions=choose(den,cone)
            doc["frozen_controls"].append(dict(recovery=report,candidates=actions,preferred=best))
            save()
        coarse,fine=doc["frozen_controls"]
        control=fine["preferred"]
        other=next(r for r in coarse["candidates"] if r["center"]==control["center"])
        doc["chosen_control"]=control
        rel=abs(other["I3"]-control["I3"])/max(1.,abs(control["I3"]))
        if rel>5e-3 or abs(control["I3"])<1e-5:
            doc["status"]="held: unresolved compensated cubic derivative";save();return
        signed=-np.sign(low["I3"]*control["I3"])
        probe=signed*min(.002,max(.0001,.001*abs(low["I3"]/control["I3"])))
        base=cores[-1];row,model=evaluate(base,control,probe,8e-11,a.output)
        doc["trials"].append(row)
        slope=(row["low"]["I3"]-low["I3"])/probe
        doc["finite_slope_check"]=dict(observed=slope,predicted=control["I3"],
                relative=abs(slope-control["I3"])/max(1.,abs(control["I3"])))
        save()
        if (doc["finite_slope_check"]["relative"]>.035 or not row["sampled_material_screen"]
            or np.sign(row["low"]["H4"])!=np.sign(low["H4"])):
            doc["status"]="held: independent physical derivative or branch gate";save();return
        best=row;crossing=None;last_slope=slope;stop=None
        for _ in range(7):
            x0=best["amount"];i0=best["low"]["I3"]
            dx=signed*min(.32,max(.015,.85*abs(i0/last_slope)))
            x=float(np.clip(x0+dx,-.875,1.5))
            if abs(x-x0)<1e-7:stop="one-branch length-density boundary";break
            try:new,_=evaluate(base,control,x,8e-11,a.output)
            except (ValueError,ArithmeticError) as exc:
                doc["trials"].append(dict(amount=x,stopped=str(exc)));stop="physical cone or tail gate";break
            doc["trials"].append(new);save()
            if (not new["sampled_material_screen"] or np.sign(new["low"]["H4"])!=np.sign(low["H4"])):
                stop="sampled geometry or fourth-column branch gate";break
            v=new["low"]["I3"]
            if v*i0<=0:
                crossing=(x0,x);break
            if abs(v)>=abs(i0):stop="oriented branch ceased decreasing";break
            last_slope=(v-i0)/(x-x0);best=new
        chosen=best["amount"]
        if crossing is not None:
            cache={float(r["amount"]):float(r["low"]["I3"]) for r in doc["trials"] if r.get("low")}
            def scalar(x):
                if x not in cache:
                    r,_=evaluate(base,control,x,1e-11,a.output)
                    doc["trials"].append(r);save()
                    if not r["sampled_material_screen"] or np.sign(r["low"]["H4"])!=np.sign(low["H4"]):
                        raise ValueError("crossing leaves the sampled physical chart")
                    cache[x]=float(r["low"]["I3"])
                return cache[x]
            chosen=brentq(scalar,*sorted(crossing),xtol=3e-13,rtol=3e-13)
        doc["branch_stop"]=stop;doc["cubic_crossing"]=crossing;doc["fixed_new_amplitude"]=chosen;doc["validation"]=[]
        for source,tol,nu in ((cores[0],1e-10,48),(base,3e-12,64)):
            r,m=evaluate(source,control,chosen,tol,a.output)
            l=r["low"];gated=(abs(l["I3"])<2e-5 and r["sampled_material_screen"]
                              and min(abs(l["H"+str(k)]) for k in (4,6,8,10))>1e-8)
            if gated:r["actual_upper"]=SIGNED.all_upper(m,l,tol,nu)
            r["true_cubic_gate"]=bool(gated and abs(r["actual_upper"]["true_third"]["Robin"]["2"])<2e-6)
            doc["validation"].append(r);save()
        doc["status"]="completed one directed material with recorded physical checks";save()
    except Exception as e:
        doc["status"]="partial";doc["stop"]=type(e).__name__+": "+str(e);save();raise
    finally:ports.WAIST=old_waist


if __name__=="__main__":main()
