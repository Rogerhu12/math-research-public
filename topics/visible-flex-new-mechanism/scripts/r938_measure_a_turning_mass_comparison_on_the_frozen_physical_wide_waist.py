"""Read a frozen signed Gauss field in turning-mass coordinates.

The calculation measures new comparison coefficients, not new positions.
The small Metzler systems use sampled spatial/temporal suprema. A successful
margin identifies a candidate for outward enclosure; no interval assertion
is inferred from a floating point matrix exponential.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from pathlib import Path
from fractions import Fraction

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm

import r938_complete_negative_cauchy_piece_of_the_returned_shared_axis_material as base


def identity(path):
    raw=path.read_bytes()
    return dict(name=path.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def third(profile,t):
    x=t/profile.T
    i=min(3,max(0,int(np.searchsorted(profile.edges[1:],x,side="right"))))
    d=profile.dx[i]
    z=(x-profile.edges[i])/d
    a=profile.peak*(profile.sums[i]+d*profile.primitives[i](z))/profile.unit
    ax=profile.peak*profile.law[i](z)/profile.unit
    axx=profile.peak*profile.law[i].deriv()(z)/(profile.unit*d)
    g=profile.gate[i](z);gx=profile.gate[i].deriv()(z)/d
    gxx=profile.gate[i].deriv(2)(z)/d**2
    return .21*((1+g*(np.cos(a)-1))*axx-g*np.sin(a)*ax**2+
                2*gx*(np.cos(a)-1)*ax+gxx*(np.sin(a)-a))/profile.T**2


def true_waist(u,order):
    R,b,eps=.31,.21,.15
    k=1/R;edge=(1-b)*np.pi/(2*(k-b))
    d=(u+np.pi/2)%np.pi-np.pi/2
    z=(edge-np.abs(d))/eps
    kappa=np.full_like(z,b);kappa[z>=1]=k
    ku=np.zeros_like(z);sel=np.abs(z)<1
    v,w=leggauss(order)
    def rho(y):
        y=np.asarray(y)
        out=np.zeros_like(y);inside=np.abs(y)<1
        out[inside]=np.exp(-1/(1-y[inside]**2))
        return out
    mass=np.dot(w,rho(v));length=(1+z[sel])/2
    cdf=length*(rho(-1+length[:,None]*(1+v[None,:]))@w)/mass
    kappa[sel]=b+(k-b)*cdf
    ku[sel]=-(k-b)*np.sign(d[sel])*rho(z[sel])/(eps*mass)
    return kappa,ku


class Field:
    def __init__(self,d,n,order):
        self.n=n;self.t=d["t"];self.m=d["mode"]
        self.p=base.NegativeMaterial(d["controls"],order)
        self.k,self.ku=true_waist(np.arange(n)*(2*np.pi/n),order)
        self.f=d["F"];self.Q=d["Q"];self.h=np.diff(self.t)
        self.bub=d["bubble_coefficients"]
        if (not np.array_equal(self.m,np.arange(0,self.m[-1]+1,2)) or self.m[-1]>=n//2
                or not np.array_equal(d["waist_parameters"],[.31,.21,.15,.01])
                or len(self.t)!=75 or np.any(self.h<=0) or self.t[0]!=0 or np.any(self.f[0]) or np.any(self.Q[0])):
            raise ValueError("The actual registered finite potential or angular sampling changed")
        self.cells=[]
        for i,dt in enumerate(self.h):
            f=self.f[i];df=self.f[i+1]-f
            q0=dt*self.Q[i];q1=dt*self.Q[i+1]
            c=np.zeros((max(4,len(self.bub[i])+4),len(self.m)))
            c[:4]=np.stack((f,q0,3*df-2*q0-q1,-2*df+q0+q1))
            for j,b in enumerate(self.bub[i]):
                c[j+2]+=b;c[j+3]-=2*b;c[j+4]+=b
            self.cells.append(c)
        # The first quadratic coefficient of the frozen exact dyadic polynomial
        # need not vanish merely because its rounded bubble targets zero.
        h0=Fraction.from_float(float(self.t[1]))-Fraction.from_float(float(self.t[0]))
        dy=lambda x:Fraction.from_float(float(x))
        exact=[3*(dy(b)-dy(a))-h0*(2*dy(v)+dy(w))+dy(z)
               for a,b,v,w,z in zip(self.f[0],self.f[1],self.Q[0],self.Q[1],self.bub[0,0],strict=True)]
        self.cells[0][2]=[float(c) for c in exact]
        self.initial_ftt=np.array([float(2*c/h0**2) for c in exact])
        # In the first interval v=.21*(peak/unit)*(.045/12)*(t/(.045*T))^3.
        # Therefore q'(0)=sqrt(3 times its cubic velocity coefficient).
        self.q1=math.sqrt(.21*self.p.peak/self.p.unit/(4*(.045**2)*self.p.T**3))
        self.integration_nodes,self.integration_weights=leggauss(8)

    def coefficients(self,i,t):
        z=(t-self.t[i])/self.h[i]
        c=self.cells[i]
        F=c[-1].copy();Ft=np.zeros_like(F)
        for a in c[-2::-1]:
            Ft=Ft*z+F;F=F*z+a
        return F,Ft/self.h[i]

    def add_moments(self,i,left,right,hj):
        out=hj.copy()
        mid=(left+right)/2;half=(right-left)/2
        for z,weight in zip(self.integration_nodes,self.integration_weights,strict=True):
            t=mid+half*z
            F,Q=self.coefficients(i,t);p,v,_=self.p.at(t)
            out[0]+=half*weight*F/p**2
            out[1]+=half*weight*(v/p)*Q
        return out

    def values(self,rows):
        a=np.asarray(rows,dtype=complex);work=np.zeros((len(a),self.n//2+1),complex)
        work[:,self.m]=a*self.n/2;work[:,0]*=2
        return np.fft.irfft(work,n=self.n,axis=1)

    def observe(self,i,t,hj):
        m=self.m
        p,v,pp=self.p.at(t)
        F,Q=self.coefficients(i,t);H,J=hj
        Z=-m*m*H+J
        fu,fuu,ft,ftu,z,zu=self.values((1j*m*F,-m*m*F,Q,1j*m*Q,Z,1j*m*Z))
        L=self.k+z;Lu=self.ku+zu
        if np.min(L)<=0:raise ArithmeticError(f"Reference positive L chart exited at {t}")
        a=1+J[0];weight=L/a
        q=math.sqrt(max(0.,pp/p));B=v*pp
        if t>0 and q==0:raise ValueError("Physical time ceased to have negative curvature")
        mix=fu/p**2;mixu=fuu/p**2;n=ft/p
        D=0. if t==0 else 1.5*v/p+.5*third(self.p,t)/pp
        w=L*n-p*mix**2+pp;wu=Lu*n+L*ftu/p-2*p*mix*mixu
        inv=0. if t==0 else 1/q
        r=(1+mix*inv)/L;s=(1-mix*inv)/L
        ru=(mixu*inv-r*Lu)/L;su=(-mixu*inv-s*Lu)/L
        el=v*w/L;em=(wu/L-w*Lu/L**2)/p
        er=(-r*el+em*inv)/L;es=(-s*el-em*inv)/L
        if t==0:
            fttu=self.values([1j*m*self.initial_ftt])[0]
            er=fttu/(self.q1*L);es=-er
        rsm=r*s;absrs=np.maximum(abs(r),abs(s))
        avg=lambda a:float(np.mean(weight*a))
        info=dict(t=float(t),B=B,D=D,q_over_mass=q/a,abs_v=abs(v),
             mean_abs_g=avg(abs(w)/L**2),sampled_L_min=float(L.min()),sampled_L_max=float(L.max()),
             mean_E=avg(abs(er)+abs(es)),sup_E=float(max(abs(er).max(),abs(es).max())),
             mean_abs_r_plus_s=avg(abs(r)+abs(s)),mass=float(a),
             reference_sum_min=float(np.min(r+s)),M=float(absrs.max()),
             TV_mean=float(np.mean(abs(ru)+abs(su))),
             grad_sup=float(np.max((a/L)*np.maximum(abs(ru),abs(su)))),
             rs_max=float(rsm.max()),rs_min=float(rsm.min()),rs_mean=avg(rsm),
             largest_square=float((absrs**2).max()),smallest_square=float(np.minimum(r*r,s*s).min()),
             measured_density=float(abs(w).max()),measured_density_u=float(abs(wu).max()))
        if not np.all(np.isfinite(list(info.values()))):raise ArithmeticError(f"Nonfinite coefficient at {t}")
        return info


def comparison_matrix(row,cap,log_cap):
    M=row["M"]+cap;B=row["B"];D=row["D"]
    # True and reference states at equal mass labels. A uniform cap on each
    # difference bounds rs perturbations by cap*(|rbar|+|sbar|)+cap².
    prod=2*row["M"]*cap+cap**2
    average_prod=cap*row["mean_abs_r_plus_s"]+cap**2
    min_square=max(0.,math.sqrt(row["smallest_square"])-cap)**2
    mu=2*B*(row["rs_max"]+prod)+max(B*M**2,-D-B*min_square)
    div=B*(row["rs_mean"]-row["rs_min"]+average_prod+prod)
    E,G,T=row["sup_E"],row["grad_sup"],row["TV_mean"]
    c=row["q_over_mass"]*math.expm1(log_cap)/log_cap
    eta=row["abs_v"]*row["mean_abs_g"];L=math.pi/2
    # Coordinates U, V, d, and the constant 1. Off-diagonals are nonnegative.
    return np.array([[mu+div+L*B*M*T,0.,c*T,row["mean_E"]+L*eta*T],
                     [L*B*M*G,mu,c*G,E+L*eta*G],
                     [B*M,0.,0.,eta],[0.,0.,0.,0.]])


def advance(y,data,dt):
    # Three sampled time slices approximate coefficient suprema. The result
    # is explicitly marked non-directed; no inter-node supremum is assumed.
    limit=.499*min(row["reference_sum_min"] for row in data)
    if y[1]>=limit:return None,dict(reason="prior envelope reached half the reference sum",limit=limit)
    cap=min(limit,max(1e-6,1.25*y[1]));d_cap=max(.01,1.25*y[2])
    for _ in range(48):
        mats=[comparison_matrix(d,cap,d_cap) for d in data]
        mat=np.maximum.reduce(mats)
        # Clipping a negative diagonal upward makes the envelope monotone in
        # radial time, so an endpoint bound suffices for the bootstrap.
        for ii in range(3):mat[ii,ii]=max(0.,mat[ii,ii])
        Y=expm(dt*mat)@np.r_[y,1.]
        if not np.isfinite(Y).all():return None,dict(reason="matrix exponential overflow",cap=cap)
        if max(Y[1]/cap,Y[2]/d_cap)<=1:
            return Y[:3],dict(cap=float(cap),log_cap=float(d_cap),threshold=float(limit))
        if Y[1]>limit and cap==limit:
            return None,dict(reason="sampled majorant reaches positivity bootstrap limit",cap=float(cap),
                             projected_U_V_logmass=Y[:3].tolist(),threshold=float(limit))
        cap=min(limit,max(2*cap,1.1*Y[1]))
        d_cap=max(d_cap,1.1*Y[2])
        if d_cap>2:return None,dict(reason="log-mass bootstrap too wide",log_cap=float(d_cap))
    return None,dict(reason="unable to close comparison on this time step")


def read(definition,settings,out,save):
    field=Field(definition,settings["angles"],settings["waist_quadrature"])
    qtime=settings["time_parts"]
    hj=np.zeros((2,len(field.m)));y=np.zeros(3);first_failure=None;ring=[]
    sample_rows=[];comparison_rows=[]
    joins=field.p.edges*field.p.T
    for i,dt in enumerate(field.h):
        tt=np.linspace(field.t[i],field.t[i+1],qtime+1)
        tt=np.unique(np.r_[tt,joins[(joins>tt[0])&(joins<tt[-1])]])
        last=field.observe(i,tt[0],hj);local=[last];accepted=0
        for tl,tr in zip(tt[:-1],tt[1:],strict=True):
            tm=(tl+tr)/2
            hmid=field.add_moments(i,tl,tm,hj);middle=field.observe(i,tm,hmid)
            hj=field.add_moments(i,tm,tr,hmid);right=field.observe(i,tr,hj)
            local.extend((middle,right))
            if first_failure is None:
                new,record=advance(y,[last,middle,right],tr-tl)
                if new is None:first_failure=dict(native_left=i,t0=float(tl),t1=float(tr),detail=record)
                else:
                    y=new;accepted+=1
                    comparison_rows.append([float(tr),*y.tolist(),record["threshold"],record["cap"]])
            last=right
        sample_rows.extend(local if not i else local[1:])
        rec=dict(index=i+1,t=float(tt[-1]),comparison_active=first_failure is None,
                 accepted_steps=accepted,latest_comparison=y.tolist(),positive_L_sample_min=min(z["sampled_L_min"] for z in local),
                 reference_sum_sample_min=min(z["reference_sum_min"] for z in local),
                 maximum_W=max(z["measured_density"] for z in local),maximum_Wu=max(z["measured_density_u"] for z in local),
                 maximum_mean_E=max(z["mean_E"] for z in local),maximum_sup_E=max(z["sup_E"] for z in local),
                 maximum_TV=max(z["TV_mean"] for z in local),maximum_grad=max(z["grad_sup"] for z in local))
        ring.append(rec)
        save(rec,first_failure)
    cols=list(sample_rows[0])
    target=out/f"mass-coordinate-{settings['angles']}-{qtime}.npz"
    np.savez_compressed(target,sample_columns=np.asarray(cols),samples=[[s[x] for x in cols] for s in sample_rows],
                        comparison_columns=np.array(["t","U","V","logmass","bootstrap_limit","bootstrap_cap"]),
                        comparison=np.asarray(comparison_rows).reshape(-1,6))
    return dict(initial_Ftt_max_cosine_coefficient=float(np.max(abs(field.initial_ftt))),
                first_quartic_q_slope=field.q1,first_failure=first_failure,latest_comparison=y.tolist(),field=identity(target),
                last_accepted_t=comparison_rows[-1][0] if comparison_rows else 0.,completed_coefficients=len(field.h))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("config","parents","out"):p.add_argument("--"+k,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());root=args.parents/"0";out=args.out
    out.mkdir(parents=True,exist_ok=True);pmeta=cfg["parents"][0]
    start=time.perf_counter_ns()
    doc=dict(status="entered",readings=[],old_PDE=0,old_positions=0,new_true_solution_proved=False,
             verified_inter_node_comparison=False,source_sha256=identity(Path(__file__))["sha256"])
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save()
    try:
        meta=pmeta["files"][0];name=root/meta["name"]
        if identity(name)!=meta or identity(root/"summary.json")!=dict(name="summary.json",bytes=pmeta["summary_bytes"],
                 sha256=pmeta["summary_sha256"]):raise ValueError("Changed fine physical field or receipt")
        parent=json.loads((root/"summary.json").read_bytes())
        if (parent["source_sha256"]!=pmeta["source_sha256"] or
            parent["levels"][1]["candidates"]["physical_shape_moment"]["definition"]!=meta):
            raise ValueError("Wrong generator or moment branch")
        with np.load(name,allow_pickle=False) as a:definition={k:a[k].copy() for k in a.files}
        for opt in cfg["readings"]:
            rec=dict(settings=opt,rings=[]);doc["readings"].append(rec);save()
            def keep(r,failure):
                rec["rings"].append(r);rec["first_failure"]=failure;save()
            rec["result"]=read(definition,opt,out,keep);save()
            print("NEW_TURNING_MASS_COMPARISON",opt,rec["result"],flush=True)
        doc["status"]="complete two new residual and mass-coordinate comparison readings";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
