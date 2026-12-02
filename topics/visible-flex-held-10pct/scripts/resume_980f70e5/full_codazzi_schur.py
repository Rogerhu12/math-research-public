"""Close the mixed original Codazzi endpoint rows with real equatorial and raw Frenet shape controls."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

from arc_port_jet import evaluate,sha
from mixed_codazzi_shoulder import AngularRows,Meridian,cone_jet_trace,trace_coefficients
from project_inner_cone_port import parameters,source
from true_profile import TrueTurns,v as exact


class TruePorts:
    def __init__(self, definition, raw, radius, K, count):
        self.K=K
        self.raw=raw
        self.r=radius
        self.x=np.arange(count)*(2*np.pi/count)
        self.m=np.asarray(definition["core_frequencies"])
        self.c=np.array([float.fromhex(v) for v in definition["core_coefficients_hex"]])
        self.left_modes=np.flatnonzero(self.m<=2*K)
        self.rf=np.arange(1,K+1)*2
        self.S=np.sin(self.x[:,None]*self.m)
        self.C=np.cos(self.x[:,None]*self.m)
        coeff,odd,even=source(raw)
        if any(j not in even for j in self.rf):
            raise ValueError("Unknown raw Z mode")
        self.jet=[evaluate(coeff,odd,even,self.x,j) for j in range(1,5)]
        self.basis=[np.cos(self.x[:,None]*self.rf+j*np.pi/2)*self.rf.astype(float)**j for j in range(1,5)]

    def equator(self,c,derivative=False):
        co=self.c.copy()
        co[self.left_modes]+=c
        w=(1-self.m**2)*co
        rho=1+self.C@w
        if np.min(rho)<=0:
            raise ValueError("Nonconvex trial equatorial support")
        u=self.x+self.S@(w/self.m)
        phase=u[:,None]*self.rf
        # N du=-d(normal-angle), so the mean is exactly -1 for every support in this family.
        n=np.r_[-1.,-2*np.cos(phase).mean(axis=0)]
        if derivative:
            select=self.left_modes
            du=self.S[:,select]*((1-self.m[select]**2)/self.m[select])
            return np.vstack([np.zeros(len(c)),(2*self.rf[:,None]/len(u))*(np.sin(phase).T@du)])
        return n,(u,rho,np.zeros(len(u)),-1/rho),float(2*sum(co[self.m%4==2]))

    def cone(self,z):
        jet=[a.copy() for a in self.jet]
        for a,b in zip(jet,self.basis):
            a[:,2]+=b@z
        trace,info=cone_jet_trace(self.raw,self.r,self.x,*jet)
        return trace_coefficients(trace,self.K),trace,info

    def targets(self,coeff,alpha):
        K=self.K;nc=len(self.left_modes)
        n,lt,gap=self.equator(coeff[:nc])
        right,rt,info=self.cone(coeff[nc:])
        # Row order is N_left including mean, followed by nonconstant N_right.
        fixed=np.r_[n,right[K+1:]]*alpha
        fixed[0]=alpha*n[0]-(1-alpha)
        free=np.r_[np.zeros(K),right[:K],right[K]]*alpha
        return fixed,free,(lt,rt),dict(**info,equator_half_chord_gap=gap)

    def jac(self,coeff):
        K=self.K;nc=len(self.left_modes);d=2*K+1
        JB=np.zeros((d,nc+K));JH=np.zeros_like(JB)
        JB[:K+1,:nc]=self.equator(coeff[:nc],True)
        for j,mode in enumerate(self.rf):
            step=1e-8/(1+(mode/5)**3)
            z=coeff[nc:].copy()
            z[j]+=step
            plus=self.cone(z)[0]
            z[j]-=2*step
            minus=self.cone(z)[0]
            signed=(plus-minus)/(2*step)
            JB[K+1:,nc+j]=signed[K+1:]
            JH[K:2*K,nc+j]=signed[:K]
            JH[-1,nc+j]=signed[K]
        return JB,JH


class OriginalRows:
    def __init__(self,grid,K,profile,ports):
        self.grid=grid;self.K=K;self.d=2*K+1;self.ports=ports
        self.angular=AngularRows(K,max(8*K+16,96),profile)
        self.left_index=np.r_[np.arange(K,self.d), (len(grid)-1)*self.d+np.arange(K+1,self.d)]
        self.right_index=np.r_[np.arange(K),(len(grid)-1)*self.d+np.arange(K),(len(grid)-1)*self.d+K]
        self.endpoint=np.array([grid[0],grid[-1]])

    def read(self,y,coeff,alpha,jac=False):
        g=self.grid;K=self.K;d=self.d;h=np.diff(g);x=(g[:-1]+g[1:])/2
        ang=self.angular
        if np.max(ang.C@y[K:])>=-1e-7:
            raise ValueError("Trial leaves the negative Gauss denominator")
        f=ang.rhs(g,y)
        ym=(y[:,:-1]+y[:,1:])/2+(h/8)*(f[:,:-1]-f[:,1:])
        if np.max(ang.C@ym[K:])>=-1e-7:
            raise ValueError("Midpoint leaves the negative Gauss denominator")
        fm=ang.rhs(x,ym)
        physical=y[:,1:]-y[:,:-1]-(h/6)*(f[:,:-1]+4*fm+f[:,1:])
        fixed,free,traces,info=self.ports.targets(coeff,alpha)
        fixed=fixed.copy()
        # Constant solution of the rotational background at alpha=0 has no higher harmonics.
        flat=y.T.ravel()
        F=np.r_[flat[self.left_index]-fixed,physical.T.ravel()]
        H=flat[self.right_index]-free
        if not jac:
            return F,H,traces,info
        J=np.moveaxis(ang.rhs(g,y,True),2,0)
        JM=np.moveaxis(ang.rhs(x,ym,True),2,0)
        D=h[:,None,None];I=np.eye(d)
        minus=-I-D*(J[:-1]+2*JM+(D/2)*(JM@J[:-1]))/6
        plus=I-D*(J[1:]+2*JM-(D/2)*(JM@J[1:]))/6
        cells=np.arange(len(h))[:,None,None]*d;ii=np.arange(d)[None,:,None];jj=np.arange(d)[None,None,:]
        N=flat.size
        row=np.broadcast_to(cells+d+ii,minus.shape).ravel()
        col=np.broadcast_to(cells+jj,minus.shape).ravel()
        mat=coo_matrix((np.r_[np.ones(d),minus.ravel(),plus.ravel()],
                        (np.r_[np.arange(d),row,row],np.r_[self.left_index,col,col+d])),shape=(N,N)).tocsc()
        mat.eliminate_zeros()
        return F,H,splu(mat)

    def solver(self,y,coeff,alpha,move,steps,gap_floor=None,project=False,left_modes=None):
        hist=[]
        objective=slice(0,self.K) if left_modes is not None else slice(None)
        active=np.arange(len(coeff)) if left_modes is None else np.asarray(left_modes,dtype=int)
        for it in range(steps):
            F,H,lu=self.read(y,coeff,alpha,True)
            loss=F@F+(H[objective]@H[objective] if move else 0)
            hist.append([alpha,it,float(np.max(abs(F))),float(np.max(abs(H))),float(np.sqrt(loss))])
            if np.sqrt(loss)<2e-11:
                break
            base=lu.solve(-F)
            cp=np.zeros_like(coeff)
            if move:
                JB,JH=self.ports.jac(coeff)
                rhs=np.zeros((len(F),len(active)))
                rhs[:self.d]=JB[:,active]
                linear=lu.solve(rhs)
                schur=(linear[self.right_index]-JH[:,active])[objective]
                size=np.maximum(np.linalg.norm(schur,axis=0),1e-12)
                design=schur/size
                goal=(-H-base[self.right_index])[objective]
                scaled=np.linalg.lstsq(design,goal,rcond=1e-10)[0]
                if gap_floor is not None:
                    nleft=len(self.ports.left_modes)
                    gap=self.ports.equator(coeff[:nleft])[2]
                    row=np.zeros(len(coeff))
                    row[:nleft]=2*(self.ports.m[self.ports.left_modes]%4==2)
                    row=row[active]/size
                    if gap+row@scaled<gap_floor:
                        anchor=row*(gap_floor-gap)/(row@row)
                        kernel=null_space(row[None,:])
                        delta=np.linalg.lstsq(design@kernel,goal-design@anchor,rcond=1e-10)[0]
                        scaled=anchor+kernel@delta
                cp[active]=scaled/size
                base+=linear@cp[active]
            dy=base.reshape(y.shape[1],y.shape[0]).T
            improved=False
            for fraction in 2.**-np.arange(17):
                yt=y+fraction*dy;ct=coeff+fraction*cp
                try:
                    ft,ht,_,info=self.read(yt,ct,alpha)
                    if gap_floor is not None and info["equator_half_chord_gap"]<gap_floor-2e-13:
                        continue
                    if move and project:
                        for _ in range(5):
                            if max(abs(ft))<2e-11:break
                            residual,_,factor=self.read(yt,ct,alpha,True)
                            yp=factor.solve(-residual).reshape(yt.shape[1],yt.shape[0]).T
                            yt=yt+yp
                            ft,ht,_,_=self.read(yt,ct,alpha)
                        if max(abs(ft))>2e-10:continue
                except (ValueError,FloatingPointError):
                    continue
                merit=ft@ft+(ht[objective]@ht[objective] if move else 0)
                if merit < loss:
                    y,coeff=yt,ct;improved=True;break
            if not improved:
                break
        return y,coeff,hist


def offgrid(rows,y,trace_pair):
    g=rows.grid;d=rows.d;K=rows.K;f=rows.angular.f
    ang=(np.arange(12*K+71)+.437)*2*np.pi/(12*K+71)
    phase=ang[:,None]*f
    S=np.sin(phase);C=np.cos(phase)
    modes=np.vstack([np.ones(len(ang)),C.T]).T
    F=rows.angular.rhs(g,y)
    peak=np.zeros(2)
    for t in (.217,.637):
        h=np.diff(g);r,p,pp=rows.angular.profile.evaluate(g[:-1]+h*t)
        yy=(1-t)**2*(1+2*t)*y[:,:-1]+t*(1-t)**2*h*F[:,:-1]+t*t*(3-2*t)*y[:,1:]+t*t*(t-1)*h*F[:,1:]
        yp=(6*t*(t-1)/h)*y[:,:-1]+(1-4*t+3*t*t)*F[:,:-1]-(6*t*(t-1)/h)*y[:,1:]+(3*t*t-2*t)*F[:,1:]
        m=S@yy[:K];n=modes@yy[K:];mu=(C*f)@yy[:K];nu=(-S*f)@yy[K+1:]
        if hasattr(rows.angular,"chart"):
            J,vel=rows.angular.chart.geometry(g[:-1]+h*t,ang)
            mu=mu/J;nu=nu/J
        else:
            vel=0.
        ell=(m*m-r*pp)/n
        lu=(2*m*mu-ell*nu)/n
        peak=np.maximum(peak,[np.max(abs(S@yp[:K]-vel*mu-lu+p*m/r)),
                              np.max(abs(modes@yp[K:]-vel*nu-mu-r*p*ell-p*n/r))])
    ends=[]
    for col,(u,_,m,n) in zip((0,-1),trace_pair):
        pc=u[:,None]*f
        ends.append([float(np.max(abs(np.sin(pc)@y[:K,col]-m))),float(np.max(abs(y[K,col]+np.cos(pc)@y[K+1:,col]-n)))])
    return dict(full_offset_Codazzi=peak.tolist(),full_sampled_endpoint_M_N=ends)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("support","raw","fixed","physical","out"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--order",type=int,default=8);p.add_argument("--radial",type=int,default=120)
    p.add_argument("--sample",type=int,default=2048);p.add_argument("--rounds",type=int,default=8)
    p.add_argument("--seed",type=Path)
    p.add_argument("--starting-controls",type=Path,help="Apply signed physical controls before resolving the mixed rows")
    p.add_argument("--cut",type=float,default=1.5949426040405668)
    p.add_argument("--response",type=Path,help="Save the true endpoint response after eliminating the original interior columns")
    p.add_argument("--left-only",type=int,metavar="MAX_MODE",help="Keep the exact original raw cone and fit only the left M trace using the specified even support bandwidth")
    p.add_argument("--support-chart",type=float,help="Restore physical azimuth over this arclength from the frozen original support normal angle")
    p.add_argument("--gap-floor",type=float,help="Lower bound on the real equatorial half-chord functional during shape fitting")
    p.add_argument("--project-interior",action="store_true",help="Resolve the original pinned interior for each actual endpoint trial")
    a=p.parse_args();K=a.order
    support=json.loads(a.support.read_bytes());fixed=json.loads(a.fixed.read_bytes())
    raw,R,W,rad,_=parameters(a.raw,a.fixed,a.physical,a.cut)
    ph=json.loads(a.physical.read_bytes())["profile"]
    z=np.zeros((3,1,2));z[1,0,-1]=ph["exact_terminal_atlas_rs"]
    orig=TrueTurns(fixed,dict(knots=[0.,ph["stored_domain_end"]],radius_jets=z))
    end=float(orig.coordinate(exact(a.cut))[0].mid)
    profile=Meridian(fixed,end)
    grid=np.unique(np.r_[np.linspace(0,end,a.radial+1),profile.endpoints])
    r,p,_=profile.evaluate(grid)
    if abs(r[-1]-float(rad[0].mid))>1e-13:
        raise ValueError("Original meridian disagreement")
    ports=TruePorts(support,raw,r[-1],K,a.sample)
    rows=OriginalRows(grid,K,profile,ports);nc=len(ports.left_modes)
    if a.support_chart is not None:
        from fixed_support_angular_chart import SupportChart,SupportAngularRows
        if not 0<a.support_chart<end:raise ValueError("The cone endpoint must retain its physical azimuth")
        chart=SupportChart(support,a.support_chart)
        chart.bind_ports(ports)
        rows.angular=SupportAngularRows(K,max(8*K+16,96),profile,chart)
    tags=[f"c{ports.m[i]}" for i in ports.left_modes]+[f"z{j}" for j in ports.rf]
    coeff=np.zeros(len(tags));y=np.zeros((2*K+1,len(grid)));y[K]=-r*np.sqrt(1-p*p)
    inputs=dict(support=sha(a.support),raw=sha(a.raw),fixed=sha(a.fixed),physical=sha(a.physical))
    if a.seed:
        rec=json.loads(a.seed.with_suffix(".json").read_bytes())
        if rec.get("support_chart")!=a.support_chart:
            raise ValueError("Use the same fixed angular chart when interpolating a prior field")
        if any(rec["inputs"][k]!=v for k,v in inputs.items()) or rec["arrays"]!=sha(a.seed):
            raise ValueError("Seed does not bind this original problem")
        with np.load(a.seed) as z:
            prior=z["y"];old=z["grid"];last=(len(prior)-1)//2
            used=min(last,K)
            for j in range(used):
                y[j]=np.interp(grid,old,prior[j])
            for j in range(used+1):
                y[K+j]=np.interp(grid,old,prior[last+j])
            for mode,v in zip(z["labels"].tolist(),z["controls"]):
                if mode in tags:
                    coeff[tags.index(mode)]=v
    if a.starting_controls:
        control=json.loads(a.starting_controls.read_bytes())
        if control["inputs"]!=inputs or float.fromhex(control["cut_hex"])!=a.cut:
            raise ValueError("These physical controls belong to different original inputs")
        if any(key not in tags for key in control["controls"]):
            raise ValueError("The requested order cannot represent the supplied physical controls")
        for key,value in control["controls"].items():
            coeff[tags.index(key)]=float.fromhex(value)
    left_modes=None
    if a.left_only is not None:
        if a.left_only<2 or np.any(coeff[nc:]):
            raise ValueError("Left-only fitting requires a positive supported bandwidth and the original cone")
        left_modes=np.flatnonzero(ports.m[ports.left_modes]<=a.left_only)
    if a.gap_floor is not None and ports.equator(coeff[:nc])[2]<a.gap_floor-2e-13:
        raise ValueError("Seed is below the requested geometric witness floor")
    hist=[];stages=[]
    for alpha in ([1.] if a.seed else [.2,.4,.6,.8,1.]):
        y,coeff,record=rows.solver(y,coeff,alpha,False,18)
        hist+=record
        if max(abs(rows.read(y,coeff,alpha)[0]))>1e-7:
            break
    else:
        for it in range(a.rounds+1):
            F,H,trace,info=rows.read(y,coeff,1.)
            stages.append(dict(round=it,interior_and_pinned=float(max(abs(F))),
                left_M=H[:K].tolist(),right_M=H[K:2*K].tolist(),right_N_mean=float(H[-1]),**info,**offgrid(rows,y,trace)))
            print(it,stages[-1]["interior_and_pinned"],float(max(abs(H))),stages[-1]["full_sampled_endpoint_M_N"],flush=True)
            if it==a.rounds or max(abs(H))<1e-11:break
            y,coeff,record=rows.solver(y,coeff,1.,True,1,a.gap_floor,a.project_interior,left_modes);hist+=record
    arr=a.out.with_suffix(".npz");tmp=arr.with_suffix(".partial")
    with tmp.open("wb") as dst:np.savez_compressed(dst,grid=grid,y=y,labels=tags,controls=coeff)
    tmp.replace(arr)
    report=dict(inputs=inputs,source=sha(Path(__file__)),mixed_source=sha(Path(__file__).with_name("mixed_codazzi_shoulder.py")),
                seed=sha(a.seed) if a.seed else None,starting_controls=sha(a.starting_controls) if a.starting_controls else None,arrays=sha(arr),order=K,radial=a.radial,sample=a.sample,
                support_chart=a.support_chart,left_only=a.left_only,gap_floor=a.gap_floor,project_interior=a.project_interior,controls=dict(zip(tags,[float(x).hex() for x in coeff])),history=hist,stages=stages,
                scope="Finite Fourier and radial collocation of the full original Gauss--Codazzi shoulder. New signed edges need their own cap, Cartesian seam and shape proof.")
    if a.response is not None and stages:
        F,H,lu=rows.read(y,coeff,1.,True)
        JB,JH=ports.jac(coeff)
        rhs=np.zeros((len(F),len(tags)))
        rhs[:rows.d]=JB
        J=lu.solve(rhs)[rows.right_index]-JH
        row_names=[f"left_M_sin{m}" for m in ports.rf]+[f"right_M_sin{m}" for m in ports.rf]+["right_N_mean"]
        tmp=a.response.with_suffix(".partial")
        with tmp.open("wb") as dst:
            np.savez_compressed(dst,field=sha(arr),metric=inputs["fixed"],raw=inputs["raw"],support=inputs["support"],
                row_names=row_names,parameters=tags,base=H,J=J,controls=coeff,interior_residual=max(abs(F)))
        tmp.replace(a.response)
        report["response_sha256"]=sha(a.response)
        report["response_scope"]="Derivative of complete retained M traces and outer N mean. Baseline and columns use the same original mixed boundary problem and signed Frenet raw."
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    if not stages:
        raise SystemExit("Failed to reach the original input boundary continuation")


if __name__=="__main__":
    main()
