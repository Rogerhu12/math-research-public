"""Couple the central, outer curved, and flat charts with one periodic frame and full interface data."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import CubicSpline

import bvp
import conservative_match as cons
import march
import rim_march


class Joined:
    root=cons.Conservative.root
    center=bvp.Problem.center

    def __init__(self,family,a):
        self.family,self.a=family,a;self.four=bvp.Fourier(a.modes);self.n=self.four.n
        self.meta=[];self.metric=[];self.seed=[];self.target=[];self.seed_hash=[]
        grid=np.linspace(0,1,a.metric+1)
        for side,(curve,flat,rim) in enumerate(((5,4,1),(0,1,0))):
            sigma=2*side-1
            inf={}
            for leg,j,l,r in ((1,curve,a.join,1.),(2,flat,0.,a.flat)):
                path=a.rim/f"rim-{rim}-case-0-chart-{j}.npz"
                self.seed_hash.append(march.sha(path))
                with np.load(path,allow_pickle=False) as z:
                    srcq=z["p"];arr=z["cartesian_jets"]
                if srcq[-1]<(1-a.join if leg==1 else a.flat)-1e-12:raise ValueError("physical shoulder seed too short")
                qr=1-srcq if leg==1 else srcq
                sign=-1 if leg==1 else 1
                # Select the actual sampled piece that participates in this solve.
                use=(qr>=l-1e-13)&(qr<=r+1e-13);qr=qr[use];arr=arr[use]
                if leg==1:qr,arr=qr[::-1],arr[::-1]
                mt=(march.reference_table if leg==1 else rim_march.table)(family,j,qr)
                cols=[]
                for (P,V,D),(f,sp,fs,K,spp) in zip(arr,mt,strict=True):
                    nn=len(self.four.S)
                    vv=sign*march.angular(V,nn,0,0.);uu=march.angular(P,nn,1,0.)
                    mm=sign*march.angular(V,nn,1,0.);hh=march.angular(P,nn,2,0.)
                    normal=np.cross(vv,uu);normal/=np.linalg.norm(normal,axis=1)[:,None]
                    if march.dot(normal,hh).mean()<0:normal=-normal
                    B=sigma*f*march.dot(normal,mm)/sp
                    h=march.dot(normal,hh)/(f*f)
                    Z=(f*f*h*h-(1-fs*fs))/2
                    cols.append(np.r_[self.four.P@B,self.four.P@Z])
                inf[leg]=CubicSpline((qr-l)/(r-l),np.stack(cols),axis=0)
            near=inf[1](0.)
            for leg,j,l,r in ((0,curve,0.,a.join),(1,curve,a.join,1.),(2,flat,0.,a.flat)):
                q=l+(r-l)*grid
                mt=(march.reference_table if leg<2 else rim_march.table)(family,j,q)
                self.meta.append((side,leg,j,l,r));self.metric.append(CubicSpline(grid,mt,axis=0))
                if leg==0:
                    # The joining circle has the real cap's full data. The center begins rotational.
                    q0=np.power(grid,7)
                    seed=CubicSpline(grid,q0[:,None]*near,axis=0)
                else:seed=inf[leg]
                self.seed.append(seed)
            B,Z=np.split(inf[2](1.),2)
            self.target.append((B+sigma*a.eta*Z)[1:])
        f,sp,fs,K,spp=self.metric[3](0.)
        self.central=f,fs,K,sp,np.sqrt(1-fs**2)/f
        self.Srim=self.four.matrices(2*np.pi*np.arange(a.angular)/a.angular)[0]
        self.gap0=self.bc_raw(self.initial(np.array([0.]))[:,0],self.initial(np.array([1.]))[:,0])
        summary=dict(rim_input=self.seed_hash,initial_boundary_max=float(np.max(abs(self.gap0))))
        print(json.dumps(summary),flush=True)

    def initial(self,t,der=0):
        return np.vstack([s(t,der).T for s in self.seed])

    def angular_shape(self,ys,S,side,p):
        f,fs,_,_,_=self.central
        B,Z=np.split(ys,2);root,_=self.root(1-fs*fs+2*(S@Z))
        return S@B/(f*f),root/f

    def core(self,t,state,needjac=False):
        F,n=self.four,self.n
        out=np.zeros((12*n,12*n,len(t))) if needjac else []
        for leg,(meta,mt,ys) in enumerate(zip(self.meta,self.metric,np.split(state,6),strict=True)):
            side,_,_,l,r=meta;f,sp,fs,K,_=mt(t).T
            sigma=2*side-1;sp=sp*sigma*(r-l);fs=fs*sigma
            B,Z=np.split(ys,2);bb=F.S@B;bu=F.D@B
            root,der=self.root(1-fs*fs+2*(F.S@Z))
            h=root/f;L=(K+bb**2/f**4)/h
            if not needjac:
                out+=[sp*f*(F.ud@(F.P@L)),sp*(F.P@(h/f*bu+fs*bb**2/f**3))]
                continue
            hz=der/(f*root)
            def proj(coeff,V=F.S):
                return np.einsum("aq,qr,qb->abr",F.P,coeff,V,optimize=True)
            def du(a):return np.einsum("ab,bcr->acr",F.ud,a,optimize=True)
            i=leg*2*n
            out[i:i+n,i:i+n]=sp*f*du(proj(2*bb/(f**4*h)))
            out[i:i+n,i+n:i+2*n]=-sp*f*du(proj(L*hz/h))
            out[i+n:i+2*n,i:i+n]=sp*(proj(h/f,F.D)+proj(2*fs*bb/f**3))
            out[i+n:i+2*n,i+n:i+2*n]=sp*proj(hz/f*bu)
        return out if needjac else np.vstack(out)

    def rhs(self,t,y):
        z=self.core(t,y)
        if self.mu!=1:z+=(1-self.mu)*(self.initial(t,1)-self.core(t,self.initial(t)))
        return z

    def jac(self,t,y):return self.core(t,y,True)

    def bc_raw(self,lo,hi):
        starts=np.split(lo,6);ends=np.split(hi,6)
        rows=[starts[0]-starts[3],self.center(starts[3],self.a.hol,True)]
        rows+=[ends[i]-starts[i+1] for i in (0,1,3,4)]
        for side,i in enumerate((2,5)):
            B,Z=np.split(ends[i],2)
            rows.append((B+(2*side-1)*self.a.eta*Z)[1:]-self.target[side])
        return np.concatenate(rows)

    def bc(self,l,r):return self.bc_raw(l,r)-(1-self.mu)*self.gap0

    def inside(self,sol):
        F,n=self.four,self.n
        S=F.matrices(2*np.pi*np.arange(1024)/1024)[0]
        k2=np.r_[0,F.wave**2,F.wave**2]
        low=float("inf");per=[]
        for i,mt in enumerate(self.metric):
            fs=CubicSpline(mt.x,mt(mt.x)[:,2]);critical=fs.derivative().roots(extrapolate=False)
            h=2*i*n+n;v=float("inf")
            for j,(l,r) in enumerate(zip(sol.x,sol.x[1:])):
                w=1-float(np.max(abs(fs(np.r_[l,critical[(l<critical)&(critical<r)],r]))))**2
                e0,e1=sol.y[h:h+n,j],sol.y[h:h+n,j+1]
                z=np.stack((e0,e0+(r-l)*sol.yp[h:h+n,j]/3,e1-(r-l)*sol.yp[h:h+n,j+1]/3,e1))
                angular=np.min(z@S.T,axis=1)-(np.pi/len(S))**2/2*(abs(z)@k2)
                v=min(v,w+2*float(angular.min()))
            per.append(v-2e-10);low=min(low,per[-1])
        return low,per

    def radial_form(self,sol,leg,t,S):
        f,sp,fs,K,spp=self.metric[leg](t)
        n=self.n
        B,Z=np.split(sol.sol(t)[2*n*leg:2*n*(leg+1)],2)
        bs=(S@B)/f**2
        h=np.sqrt(1-fs*fs+2*(S@Z))/f
        return (K+bs**2)/h,bs

    def positions(self,sol,k):
        a=self.a;central=np.split(sol.sol(0),6)[3]
        start,period,posrot=self.center(central,a.angular,False)
        endjets={};rows=[];n=self.n
        for leg,(side,part,j,l,r) in enumerate(self.meta):
            sigma=2*side-1;mt=self.metric[leg]
            cells=a.radial if part==0 else a.edge_cells
            ww=np.linspace(0,1,cells+1);qq=l+(r-l)*ww
            Y=start.copy() if part==0 else endframe
            def geom(t):
                f,sp,fs,K,spp=mt(t)
                L,bs=self.radial_form(sol,leg,t,self.Srim)
                return L,bs,sigma*sp*(r-l)
            def field(t,v):
                L,B,st=geom(t);e,T,N=v[:,3:6],v[:,6:9],v[:,9:12]
                return st*np.column_stack((e,L[:,None]*N,B[:,None]*N,-L[:,None]*e-B[:,None]*T))
            def jets(pair,t):
                P,V,D=pair;f,sp,fs,K,spp=mt(t)
                return np.array([march.angular(P,a.held,0,a.offset),
                  sigma*march.angular(V,a.held,0,a.offset)/sp,march.angular(P,a.held,1,a.offset),
                  march.angular(D-spp/sp*V,a.held,0,a.offset)/sp**2,
                  sigma*march.angular(V,a.held,1,a.offset)/sp,march.angular(P,a.held,2,a.offset)])
            saved=[]
            for i,t in enumerate(ww):
                L,B,st=geom(t);f,sp,fs,K,spp=mt(t);e,N=Y[:,3:6],Y[:,9:12]
                saved.append(np.stack((Y[:,:3],sigma*sp*e,sigma*spp*e+(sp**2*L)[:,None]*N)))
                if i+1<len(ww):
                    h=ww[i+1]-t;g1=field(t,Y);g2=field(t+h/2,Y+h*g1/2)
                    g3=field(t+h/2,Y+h*g2/2);g4=field(t+h,Y+h*g3)
                    Y=Y+h*(g1+2*g2+2*g3+g4)/6
            endframe=Y.copy()
            arr=np.stack(saved);endjets[leg,0]=jets(arr[0],0);endjets[leg,1]=jets(arr[-1],1)
            dest=a.out/f"case-{k}-side-{side}-part-{part}.npz"
            tmp=dest.with_suffix(".tmp.npz");np.savez_compressed(tmp,p=qq,cartesian_jets=arr);tmp.replace(dest)
            orig=march.reference_table
            try:
                if part==2:march.reference_table=rim_march.table
                check=march.audit(self.family,j,qq,arr,a.held,a.offset,[])
            finally:march.reference_table=orig
            row=dict(mu=self.mu,side=side,part=part,original_chart=j,span=[l,r],
                     archive=march.sha(dest),**check);rows.append(row);print(json.dumps(row),flush=True)
        matches=[]
        for a1,t1,a2,t2 in ((0,0,3,0),(0,1,1,0),(1,1,2,0),(3,1,4,0),(4,1,5,0)):
            d=endjets[a1,t1]-endjets[a2,t2]
            matches.append([float(np.max(np.linalg.norm(z,axis=1))) for z in d])
        totals=dict(mu=self.mu,seams_P_Ps_Pu_Pss_Psu_Puu=matches,sector_frame_gap=posrot,
                    sector_position_gap=period,full_Gram=max(r["gram"] for r in rows),full_shape=max(r["shape"] for r in rows))
        print(json.dumps(totals),flush=True)
        return totals


def main():
    c=argparse.ArgumentParser(description=__doc__)
    c.add_argument("reference",type=Path);c.add_argument("rim",type=Path);c.add_argument("out",type=Path)
    c.add_argument("--target",choices=march.REFERENCES,required=True);c.add_argument("--modes",type=int,default=4)
    c.add_argument("--nodes",type=int,default=49);c.add_argument("--maxnodes",type=int,default=481)
    c.add_argument("--metric",type=int,default=576);c.add_argument("--join",type=float,default=.95)
    c.add_argument("--flat",type=float,default=.1);c.add_argument("--hol",type=int,default=72)
    c.add_argument("--angular",type=int,default=432);c.add_argument("--radial",type=int,default=160)
    c.add_argument("--edge-cells",type=int,default=64);c.add_argument("--held",type=int,default=719)
    c.add_argument("--offset",type=float,default=.3827);c.add_argument("--eta",type=float,default=1.)
    c.add_argument("--floor",type=float,default=1e-6);c.add_argument("--tol",type=float,default=4e-5)
    c.add_argument("--mu",type=float,nargs="+",default=[0.,.1,.25,.5,.75,1.])
    a=c.parse_args();a.center_order=4;a.out.mkdir(parents=True,exist_ok=True)
    family=importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    ident,archive=march.REFERENCES[a.target]
    if family.metric_id!=ident or march.sha(a.reference)!=archive:raise ValueError("foreign fixed metric")
    if json.loads((a.rim/"receipt.json").read_text())["metric"]!=ident:raise ValueError("foreign rim")
    Q=Joined(family,a);grid=np.linspace(0,1,a.nodes);prev=None
    info=dict(target=a.target,source=march.sha(Path(__file__)),metric=ident,rim_archives=Q.seed_hash,
              trials=[],positions=[])
    def save():
        f=a.out/"receipt.tmp";f.write_text(json.dumps(info,allow_nan=False)+"\n");f.replace(a.out/"receipt.json")
    for i,mu in enumerate(a.mu):
        Q.mu=mu;y=Q.initial(grid) if prev is None else prev.sol(grid)
        try:
            with np.errstate(over="raise",invalid="raise",divide="raise"):
                sol=solve_bvp(Q.rhs,Q.bc,grid,y,fun_jac=Q.jac,tol=a.tol,max_nodes=a.maxnodes,bc_tol=2e-8)
            low,per=Q.inside(sol) if sol.success else (None,None)
            row=dict(mu=mu,status=int(sol.status),nodes=len(sol.x),minimum=low,leg_minima=per,
                     boundary=float(np.max(abs(Q.bc(sol.y[:,0],sol.y[:,-1])))))
        except (ArithmeticError,ValueError) as err:
            row=dict(mu=mu,status="failed",reason=str(err));info["trials"].append(row);print(json.dumps(row),flush=True);save();continue
        info["trials"].append(row);print(json.dumps(row),flush=True);save()
        if not sol.success or low<=a.floor:continue
        prev=sol
        totals=Q.positions(sol,i);info["positions"].append(totals);save()
    if not info["positions"]:raise RuntimeError("no positive fully sewn Cartesian position")


if __name__=="__main__":main()
