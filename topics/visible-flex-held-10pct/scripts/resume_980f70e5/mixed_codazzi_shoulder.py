"""Solve the mixed Codazzi boundary problem between a signed equatorial trace and a genuine outgoing cone."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

from actual_equator_cauchy import meridian
from arc_port_jet import dot, evaluate, sha
from project_inner_cone_port import parameters, source


class Meridian:
    def __init__(self, fixed, end):
        self.parts = meridian(fixed)
        lower, upper, angle, slope, accel = self.parts[-1]
        dt = upper - lower
        final_angle = angle + slope*dt + accel*dt**2/2
        if end > upper:
            self.parts.append((upper, end, final_angle, 0., 0.))
        self.endpoints = np.array([part[1] for part in self.parts])
        self.nodes, self.weights = np.polynomial.legendre.leggauss(16)
        self.radii = [1.]
        for part in self.parts:
            self.radii.append(self.radii[-1] + self.increment(part, np.array([part[1]]))[0])

    def increment(self, part, x):
        lower, _, angle, slope, accel = part
        half = (x-lower)/2
        d = half[:,None]*(1+self.nodes)
        return half*(np.sin(angle+slope*d+accel*d*d/2) @ self.weights)

    def evaluate(self, x):
        x = np.atleast_1d(x)
        index = np.searchsorted(self.endpoints, x, side="left").clip(0,len(self.parts)-1)
        r, rp, rpp = (np.empty_like(x,dtype=float) for _ in range(3))
        for i in np.unique(index):
            sel = index == i
            part = self.parts[i]
            lower, _, angle, slope, accel = part
            d = x[sel]-lower
            alpha = angle+slope*d+accel*d*d/2
            r[sel] = self.radii[i]+self.increment(part,x[sel])
            rp[sel] = np.sin(alpha)
            rpp[sel] = np.cos(alpha)*(slope+accel*d)
        return r, rp, rpp


def cone_trace(raw, radius, changes, count):
    coeff, odd, even = source(raw)
    for mode, change in changes:
        index = np.flatnonzero(even==mode)
        if len(index)!=1:
            raise ValueError("Vertical coefficient absent from the original raw basis")
        coeff[2*len(odd)+1+int(index[0])] += change
    xi = np.arange(count)*(2*np.pi/count)
    p,q,j,f = [evaluate(coeff,odd,even,xi,k) for k in range(1,5)]
    return cone_jet_trace(raw, radius, xi, p, q, j, f)


def cone_jet_trace(raw, radius, xi, p, q, j, f):
    count=len(xi)
    R = float.fromhex(raw["R_hex"])
    E = 1+float.fromhex(raw["W_hex"])**2
    S = np.sqrt(E)
    P, Pt, Ptt = dot(p,p), 2*dot(p,q), 2*(dot(q,q)+dot(p,j))
    h = np.sqrt(P)
    mu = h.mean()
    D, Dt, Dtt = np.cross(p,q), np.cross(p,j), np.cross(q,j)+np.cross(p,f)
    H, Ht, Htt = dot(D,D), 2*dot(D,Dt), 2*(dot(Dt,Dt)+dot(D,Dtt))
    Q = E*mu**2*H-P**3
    if np.min(Q)<=0:
        raise ValueError("The proposed raw shape leaves the real Frenet branch")
    Qt=E*mu**2*Ht-3*P**2*Pt
    A=3*Pt*H-P*Ht
    At=3*Ptt*H+2*Pt*Ht-P*Htt
    root=np.sqrt(Q)
    tors=dot(D,j)
    G=tors/root-A/(2*Q)
    Gt=dot(D,f)/root-tors*Qt/(2*root*Q)-At/(2*Q)+A*Qt/(2*Q**2)
    factor=-S*mu*P*h/H
    b=factor*G
    bt=(mu/h)*factor*(Gt+G*(1.5*Pt/P-Ht/H))
    r=radius
    t=(r*r-R*R)/(R+np.sqrt(r*r+b*b*(r*r-R*R)))
    c, s=(R+t)/r,b*t/r
    J=1+S*bt*(1-(R/r)/np.sqrt(1+(1-(R/r)**2)*b*b))/(1+b*b)
    if np.min(J)<=0:
        raise ValueError("The proposed raw shape folds before this material cut")
    coefficients=np.fft.rfft(h/mu)
    coefficients[0]=0
    coefficients[1:]/=1j*np.arange(1,len(coefficients))
    coefficients[-1]=0
    primitive=np.fft.irfft(coefficients,n=count)
    u=xi+primitive-primitive[0]+S*np.arctan2(b*t,R+t)
    C=-np.sqrt(Q)/(S*P*h)
    # Oriented normal agrees with Xu cross Xl and dr/dl=-1/sqrt(E) on the cone.
    M=C*(b*c-s)/J
    N=C*r*(c+b*s)/J
    return (u,J*h/mu,M,N),dict(mean_speed=float(mu),sampled_minimum_Q=float(Q.min()),
                                sampled_minimum_J=float(J.min()))


def trace_coefficients(trace, K):
    u, weight, m, n = trace
    f=np.arange(1,K+1)*2
    phase=u[:,None]*f
    return np.r_[2*((weight*m)@np.sin(phase))/len(u),
                 np.mean(weight*n),2*((weight*n)@np.cos(phase))/len(u)]


class AngularRows:
    def __init__(self, K, count, profile):
        self.K=K
        self.f=np.arange(1,K+1)*2
        self.profile=profile
        u=(np.arange(count)+.271)*2*np.pi/count
        ph=u[:,None]*self.f
        self.S=np.sin(ph)
        self.C=np.column_stack([np.ones(count),np.cos(ph)])
        self.project=self.C.T.copy()/count
        self.project[1:]*=2

    def rhs(self,x,y,jacobian=False):
        k=self.K
        r,rp,rpp=self.profile.evaluate(x)
        m=self.S@y[:k]
        n=self.C@y[k:]
        if np.any(np.abs(n)<1e-10):
            raise FloatingPointError("A trial reached a zero Gauss denominator")
        l=(m*m-r*rpp)/n
        lc=self.project@l
        if not jacobian:
            return np.vstack([-self.f[:,None]*lc[1:]-rp*y[:k]/r,
                              r*rp*lc+(rp/r)*y[k:]+np.vstack([np.zeros(len(x)),self.f[:,None]*y[:k]])])
        dl=np.concatenate([np.einsum("ia,an,aj->ijn",self.project,2*m/n,self.S,optimize=True),
                           np.einsum("ia,an,aj->ijn",self.project,-l/n,self.C,optimize=True)],axis=1)
        out=np.concatenate([-self.f[:,None,None]*dl[1:],(r*rp)*dl],axis=0)
        i=np.arange(k)
        out[i,i]-=rp/r
        j=np.arange(k,2*k+1)
        out[j,j]+=rp/r
        out[k+1+i,i]+=self.f[:,None]
        return out


def evaluate_original(sol, rows, profile, traces):
    k=rows.K
    freq=rows.f
    u=(np.arange(12*k+51)+.431)*2*np.pi/(12*k+51)
    phase=u[:,None]*freq
    sine=np.sin(phase)
    cosine=np.cos(phase)
    C=np.column_stack([np.ones(len(u)),cosine])
    peaks=np.zeros(2)
    minimum=np.inf
    for portion in np.array_split(sol.x[:-1]+.317*np.diff(sol.x),max(1,len(sol.x)//48)):
        y=sol.sol(portion)
        yp=sol.sol(portion,1)
        r,p,pp=profile.evaluate(portion)
        m=sine@y[:k]
        n=C@y[k:]
        mu=(cosine*freq)@y[:k]
        nu=(-sine*freq)@y[k+1:]
        l=(m*m-r*pp)/n
        lu=(2*m*mu-l*nu)/n
        f0=sine@yp[:k]-lu+p*m/r
        f1=C@yp[k:]-mu-r*p*l-p*n/r
        peaks=np.maximum(peaks,[np.max(np.abs(f0)),np.max(np.abs(f1))])
        minimum=min(minimum,float(np.min(-n)))
    boundary=[]
    for xpos, trace in zip((sol.x[0],sol.x[-1]), traces):
        u,_,m,n=trace
        y=sol.sol(xpos)
        ph=u[:,None]*freq
        boundary.append([float(np.max(abs(np.sin(ph)@y[:k]-m))),
                         float(np.max(abs(y[k]+np.cos(ph)@y[k+1:]-n)))])
    return dict(offgrid_full_Codazzi=peaks.tolist(),sampled_minimum_minus_N=float(minimum),
                full_trace_sampled_M_N=boundary)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("left","support","fixed","raw","physical","out"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--cut",type=float,default=1.5949426040405668)
    p.add_argument("--order",type=int,default=12,help="Retain sine/cosine harmonics 2 through 2K")
    p.add_argument("--radial",type=int,default=120)
    p.add_argument("--tolerance",type=float,default=1e-6)
    p.add_argument("--max-nodes",type=int,default=5000)
    p.add_argument("--cone-grid",type=int,default=4096)
    p.add_argument("--raw-z",action="append",default=[],metavar="MODE=HEX")
    a=p.parse_args()
    changes=[]
    for term in a.raw_z:
        mode,value=term.split("=",1)
        changes.append((int(mode),float.fromhex(value)))
    eq=json.loads(a.support.read_bytes())
    fixed=json.loads(a.fixed.read_bytes())
    raw,R,W,rad,warp=parameters(a.raw,a.fixed,a.physical,a.cut)
    physical=json.loads(a.physical.read_bytes())["profile"]
    from true_profile import TrueTurns, v as exact
    z=np.zeros((3,1,2));z[1,0,-1]=physical["exact_terminal_atlas_rs"]
    turns=TrueTurns(fixed,dict(knots=[0.,physical["stored_domain_end"]],radius_jets=z))
    end=float(turns.coordinate(exact(a.cut))[0].mid)
    profile=Meridian(fixed,end)
    radius=float(rad[0].mid)
    if abs(profile.evaluate([end])[0][0]-radius)>1e-13:
        raise ValueError("Meridian and original stored radial field disagree")
    rec=json.loads(a.left.with_suffix(".json").read_bytes())
    if rec["arrays"]!=sha(a.left) or rec["definition"]!=sha(a.support) or rec["fixed"]!=sha(a.fixed):
        raise ValueError("The left Cauchy field does not bind these inputs")
    with np.load(a.left) as z:
        left=float(z["arclength"])
        u=z["material_angle"];normal=z["normal_angle"]
        freq=np.asarray(eq["core_frequencies"])
        co=np.array([float.fromhex(v) for v in eq["core_coefficients_hex"]])
        w=(1-freq**2)*co
        rho=1+np.cos(normal[:,None]*freq)@w
        if np.max(abs(u-normal-np.sin(normal[:,None]*freq)@(w/freq)))>1e-13:
            raise ValueError("Mismatched physical material angle on left edge")
        trace0=(u,rho,z["M"],z["N"])
    trace1,cone=cone_trace(raw,radius,changes,a.cone_grid)
    K=a.order
    if K<1 or a.cone_grid<=8*K or len(trace0[0])<=4*K:
        raise ValueError("Insufficient endpoint quadrature relative to retained order")
    ends=[trace_coefficients(t,K) for t in (trace0,trace1)]
    rows=AngularRows(K,max(8*K+16,96),profile)
    g=np.unique(np.r_[np.linspace(left,end,a.radial+1),
                      profile.endpoints[(profile.endpoints>left)&(profile.endpoints<end)]])
    r,rp,_=profile.evaluate(g)
    baseline=-r*np.sqrt(1-rp**2)
    state=np.zeros((2*K+1,len(g)));state[K]=baseline
    records=[]
    for alpha in (.2,.4,.6,.8,1.):
        y0=ends[0][K:]*alpha
        y0[0]+=(1-alpha)*baseline[0]
        right=alpha*ends[1][K+1:]
        def bc(ya,yb):
            return np.r_[ya[K:]-y0,yb[K+1:]-right]
        sol=solve_bvp(rows.rhs,bc,g,state,fun_jac=lambda x,y: rows.rhs(x,y,True),
                      tol=a.tolerance,max_nodes=a.max_nodes)
        records.append(dict(alpha=alpha,status=int(sol.status),nodes=len(sol.x),solver_message=sol.message,
                            projected_residual=float(max(sol.rms_residuals))))
        if not sol.success:
            break
        g=sol.x
        state=sol.y
    comparison=evaluate_original(sol,rows,profile,(trace0,trace1))
    comp=[(sol.y[:K,j]-b[:K]).tolist() for j,b in zip((0,-1),ends)]
    out=dict(source=sha(Path(__file__)),left_source=rec["source"],left=sha(a.left),
             support=sha(a.support),raw=sha(a.raw),fixed=sha(a.fixed),physical=sha(a.physical),
             changes=[(m,x.hex()) for m,x in changes],left_arclength=left,right_arclength=end,
             right_radius=radius,cone=cone,order=K,history=records,unconstrained_M=comp,
             unconstrained_right_mean_N=float(sol.y[K,-1]-ends[1][K]),**comparison,
             scope="Numerical mixed Codazzi problem on an open annulus. Unenforced boundary traces, angular tails, and Cartesian closure are distinct.")
    file=a.out.with_suffix(".npz");temp=file.with_suffix(".partial")
    with temp.open("wb") as dst:
        np.savez_compressed(dst,x=sol.x,y=sol.y,yp=sol.yp,breaks=sol.sol.x,coefficients=sol.sol.c)
    temp.replace(file);out["arrays"]=sha(file)
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(records[-1],comp,comparison["offgrid_full_Codazzi"],flush=True)
    if not sol.success:
        raise SystemExit(1)


if __name__=="__main__":
    main()
