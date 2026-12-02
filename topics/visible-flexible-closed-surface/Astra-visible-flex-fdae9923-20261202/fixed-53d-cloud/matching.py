"""Join mixed BVP traces to actual Cartesian shoulder collars and measure every complementary seam jet."""
import argparse
from pathlib import Path
import importlib
import json

import numpy as np
from scipy.integrate import solve_bvp

import bvp
import march


def extract(path,radius,scale,nodes,offset):
    with np.load(path,allow_pickle=False) as z:
        p=z["p"];idx=int(np.argmin(abs(p-radius)))
        if abs(p[idx]-radius)>1e-10:raise ValueError(("missing common physical circle",str(path),radius))
        X,V,D=z["cartesian_jets"][idx]
    return np.array([march.angular(X,nodes,0,offset),
                     scale*march.angular(V,nodes,0,offset),
                     march.angular(X,nodes,1,offset),
                     march.angular(D,nodes,0,offset),
                     scale*march.angular(V,nodes,1,offset),
                     march.angular(X,nodes,2,offset)])


def shape(jets,f,sp,sign):
    X,V,U,D,M,H=jets
    n=np.cross(V,U);n=n/np.linalg.norm(n,axis=1)[:,None]
    if march.dot(n,H).mean()<0:n=-n
    L=march.dot(n,D)/(sp*sp)
    B=sign*march.dot(n,M)/(sp*f)
    N=march.dot(n,H)/(f*f)
    return L,B,N


def alignment(inner,cap,f,sp):
    X,Y=inner[0],cap[0]
    left=np.vstack((X-X.mean(0),inner[1]/sp,inner[2]/f))
    right=np.vstack((Y-Y.mean(0),cap[1]/sp,cap[2]/f))
    U,_,V=np.linalg.svd(right.T@left)
    rot=U@V
    shift=X.mean(0)-Y.mean(0)@rot
    transformed=cap@rot
    transformed[0]+=shift
    return np.linalg.det(rot),[float(np.max(np.linalg.norm(d,axis=1))) for d in inner-transformed]


class Matched(bvp.Problem):
    def __init__(self,fam,a):
        super().__init__(fam,a)
        self.mixed=[];self.outer=[]
        for side,chart in enumerate((5,0)):
            case=1-side
            path=a.rim/f"rim-{case}-case-0-chart-{chart}.npz"
            self.outer.append(path)
            f,fs,K,sp,h=self.values(side,a.extent)
            jets=extract(path,1-a.extent,-1,len(self.four.S),0.)
            L,B,H=shape(jets,f,abs(sp),2*side-1)
            data=f*f*(B+(2*side-1)*a.eta*(H*H-h*h)/2)
            self.mixed.append((self.four.P@data)[1:])
            print(json.dumps(dict(side=side,rim_archive=march.sha(path),angular_h=[float(H.min()),float(H.max())],
                                  rim_b_norm=float(np.max(abs(B))),mixed_max=float(np.max(abs(self.mixed[-1]))))),flush=True)

    def bc(self,l,r):
        z=super().bc(l,r)
        for side in (0,1):
            i=2*self.n+2+side*(self.n-1)
            z[i:i+self.n-1]+=self.mu*(self.amp*self.trace[side]-self.mixed[side])
        return z


def main(problem_class=Matched):
    c=argparse.ArgumentParser(description=__doc__)
    c.add_argument("reference",type=Path);c.add_argument("rim",type=Path);c.add_argument("out",type=Path)
    c.add_argument("--target",choices=march.REFERENCES,required=True)
    c.add_argument("--modes",type=int,default=4);c.add_argument("--nodes",type=int,default=65)
    c.add_argument("--maxnodes",type=int,default=801);c.add_argument("--metric",type=int,default=1280)
    c.add_argument("--extent",type=float,default=.96);c.add_argument("--eta",type=float,default=1.)
    c.add_argument("--hol",type=int,default=96);c.add_argument("--radial",type=int,default=192)
    c.add_argument("--angular",type=int,default=576);c.add_argument("--held",type=int,default=823)
    c.add_argument("--offset",type=float,default=.3617);c.add_argument("--tol",type=float,default=2e-5)
    c.add_argument("--floor",type=float,default=.00012);c.add_argument("--center-order",type=int,choices=(2,4),default=2)
    c.add_argument("--A",type=float,nargs="+",default=[.02]);c.add_argument("--mu",type=float,nargs="+",default=[0,.001,.005,.025,.1,.25,.5,.75,1.])
    a=c.parse_args();a.rms=False;a.out.mkdir(parents=True,exist_ok=True)
    family=importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    metric,archive=march.REFERENCES[a.target]
    if family.metric_id!=metric or march.sha(a.reference)!=archive:raise ValueError("foreign reference")
    rim_receipt=json.loads((a.rim/"receipt.json").read_text())
    if rim_receipt["metric"]!=metric:raise ValueError("other metric shoulder")
    prob=problem_class(family,a);x=np.linspace(0,a.extent,a.nodes)
    info=dict(metric=metric,archive=archive,source=march.sha(Path(__file__)),positions=[],trials=[],seams=[])
    def save():
        q=a.out/"receipt.tmp";q.write_text(json.dumps(info,allow_nan=False)+"\n");q.replace(a.out/"receipt.json")
    for k,A in enumerate(a.A):
        prob.amp=A;last=None
        for j,mu in enumerate(a.mu):
            prob.mu=mu;y=np.zeros((4*prob.n,len(x))) if last is None else last.sol(x)
            try:
                with np.errstate(over="raise",invalid="raise",divide="raise"):
                    sol=solve_bvp(prob.rhs,prob.bc,x,y,fun_jac=prob.jac,tol=a.tol,max_nodes=a.maxnodes,bc_tol=2e-9)
                threshold=prob.inside(sol) if sol.success and hasattr(prob,"inside") else None
                row=dict(A=A,mu=mu,status=int(sol.status),positive_chart_floor=threshold,nodes=len(sol.x),
                         boundary=float(np.max(abs(prob.bc(sol.y[:,0],sol.y[:,-1])))))
            except (ArithmeticError,ValueError) as ex:
                row=dict(A=A,mu=mu,status="failed",reason=str(ex));info["trials"].append(row);print(json.dumps(row),flush=True);save();continue
            info["trials"].append(row);print(json.dumps(row),flush=True);save()
            if not sol.success or (threshold is not None and threshold<=a.floor):continue
            last=sol
            i=k*len(a.mu)+j
            prob.positions(sol,A,i,info)
            for side,chart in enumerate((5,0)):
                f,fs,K,sp,h=prob.values(side,a.extent)
                cap=extract(prob.outer[side],1-a.extent,-1,a.held,a.offset)
                field=a.out/f"case-{i}-chart-{chart}.npz"
                inner=extract(field,a.extent,1,a.held,a.offset)
                L,B,H=shape(inner,f,abs(sp),2*side-1)
                cL,cB,cH=shape(cap,f,abs(sp),2*side-1)
                diffB=f*f*(B-cB);diffZ=f*f*(H*H-cH*cH)/2
                signed=2*side-1
                inc=diffB+signed*a.eta*diffZ;other=diffB-signed*a.eta*diffZ
                det,gap=alignment(inner,cap,f,abs(sp))
                record=dict(A=A,mu=mu,chart=chart,bvp_archive=march.sha(field),rim_archive=march.sha(prob.outer[side]),
                     raw_full_incoming_max=float(np.max(abs(inc))),raw_full_complement_max=float(np.max(abs(other))),
                     L_b_h_max=[float(np.max(abs(r))) for r in (L-cL,B-cB,H-cH)],
                     aligned_P_Pp_Pu_Ppp_Ppu_Puu=gap,alignment_determinant=float(det))
                info["seams"].append(record);print(json.dumps(record),flush=True)
            save()
    if not info["positions"]:raise RuntimeError("no matched central position accepted")


if __name__=="__main__":main()
