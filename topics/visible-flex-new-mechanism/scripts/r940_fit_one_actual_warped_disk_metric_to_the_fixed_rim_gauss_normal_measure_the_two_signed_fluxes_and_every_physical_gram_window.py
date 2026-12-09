"""A joint linear moment and full Gram-window price on one genuine physical cap with variable circumference."""
from pathlib import Path
import json,time
import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
import r940_follow_the_true_angular_orthogonal_flow_on_the_fourth_world_cap_and_price_a_jointly_released_radial_length_and_circumference as flow
from r940_place_true_second_order_normal_releases_and_first_order_tangent_strains_at_the_measured_focal_and_spectral_feet_of_the_fourth_cap import Local
from r940_release_the_entire_clamped_sublength_warp_during_the_physical_world_projection_of_the_global_regular_pole_solution import prepare,parent,edge,Added,Warp
OUT="fixed-true-world-normal-measure-and-physical-metric-windows-of-a-clamped-cap"
class Capture:
    def __init__(self,F):self.F=F
    def field(self,s,u):
        V=self.F.field(s,u);P=V[:,1:3];G=P@P.swapaxes(-1,-2);N=np.cross(P[:,0],P[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        B=np.einsum("nki,ni->nk",V[:,3:],N);B=np.stack((B[:,:2],B[:,1:]),axis=1)
        self.nu=N[:,1];self.mean=np.trace(np.linalg.solve(G,B),axis1=1,axis2=2)/2;self.K=np.linalg.det(B)/np.linalg.det(G)
        return V

class Table:
    def __init__(self,tab,warp,order,m,load):
        T,W=leggauss(order);ends=np.r_[0.,warp.pts,warp.L];half=np.diff(ends)/2;ell=(ends[:-1,None]+(1+T[None,:])*half[:,None]).ravel();dell=(half[:,None]*W).ravel()
        v0=np.linspace(0,1,24001);v=PchipInterpolator(warp.ell(v0),v0)(ell);u=np.arange(m)*2*np.pi/m
        g,inv=tab.material(v,np.broadcast_to(u,(len(v),m)));self.inverse=inv;A,C0=tab.factors(v);self.a=g[:,:,0,0]/A[:,None]**2;self.b=g[:,:,0,1]/A[:,None];self.c=g[:,:,1,1]
        nu=tab.F.nu.reshape(len(v),m);mean=tab.F.mean.reshape(len(v),m);ang=2*np.pi*dell
        inside=(ell>warp.a)&(ell<warp.b);self.mat=np.zeros((len(v),warp.n));dd=np.zeros_like(self.mat);self.mat[inside]=warp.spline(ell[inside]);dd[inside]=warp.spline(ell[inside],2)
        sz=warp.L-ell;self.fixed=np.where(ell<=warp.a,ell,np.where(ell>=warp.b,warp.C0*(1-warp.kg*sz-warp.K*sz**2/2),0.));d2fixed=np.where(ell>=warp.b,-warp.C0*warp.K,0.)
        fv=[nu,nu*mean];leg=legvander(nu,12);fv += [leg[:,:,j] for j in range(1,13)]
        levels=(0.,.25,.5,.75);fv += [(np.maximum(nu-a,0)/(1-a))**4 for a in levels]
        self.M=[];self.f=[];self.physM=[];self.physF=[];self.absM=[];self.absF=[];actualK=tab.F.K.reshape(len(v),m)
        for j,B in enumerate(fv):
            arg=ang*B.mean(1)
            self.M.append(arg@self.mat if j<2 else -arg@dd);self.f.append(arg@self.fixed if j<2 else -arg@d2fixed)
            fn=B if j<2 else B*actualK;g1=ang*fn.mean(1);g2=ang*abs(fn).mean(1)
            self.physM.append(g1@self.mat);self.physF.append(g1@self.fixed);self.absM.append(g2@self.mat);self.absF.append(g2@self.fixed)
        self.physM=np.array(self.physM);self.physF=np.array(self.physF);self.absM=np.array(self.absM);self.absF=np.array(self.absF)
        self.schur=self.a-self.b**2/self.c;self.angular_schur_lower_log=.5*float(np.log(np.max(self.schur,axis=1)/np.min(self.schur,axis=1)).max())
        self.M=np.array(self.M);self.f=np.array(self.f);self.load=np.r_[load,[2*np.pi*(1-a)/5 for a in levels]]
        self.scales=np.r_[max(1,abs(load[0])),max(1,abs(load[1])),np.full(12,2*np.pi),self.load[-4:]]
    def price(self,x):
        C=self.fixed+self.mat@x;v=np.stack((np.stack((self.a,self.b/C[:,None]),axis=-1),np.stack((self.b/C[:,None],self.c/C[:,None]**2),axis=-1)),axis=-2);E=np.log(np.linalg.eigvalsh(v));actual=self.f+self.M@x;delta=(actual-self.load)/self.scales
        physical_defect=np.abs(self.physF+self.physM@x-self.load)/np.maximum(1e-12,self.absF+self.absM@x)
        return dict(free_leaf_radial_log_lower=self.angular_schur_lower_log,physical_area_weighted_C0_ratio=float(physical_defect.max()),physical_signed_ratios=physical_defect.tolist(),log=float(abs(E).max()),RMS=float(np.sqrt(np.mean(E**2))),maximum_flux_error=float(abs(delta).max()),computed_fluxes=actual.tolist(),errors=delta.tolist())
    def window(self,tau):
        lo,hi=np.exp(-tau),np.exp(tau)
        if np.any(self.a<=lo) or np.any(self.a>=hi):return None
        lower=np.sqrt(np.max((self.c+self.b**2/(hi-self.a))/hi,axis=1));up2=np.min((self.c-self.b**2/(self.a-lo))/lo,axis=1)
        if np.any(up2<0) or np.any(lower>np.sqrt(up2)+1e-9):return None
        return np.r_[self.mat,-self.mat],np.r_[np.sqrt(up2)-self.fixed,self.fixed-lower]
def solve(warp,table,tau):
    win=table.window(tau)
    if win is None:return None
    G,rhs=win;M=table.M/table.scales[:,None];c=(table.load-table.f)/table.scales
    rows=np.r_[np.c_[G,np.zeros(len(G))],np.c_[warp.ine.toarray(),np.zeros(warp.ine.shape[0])],np.c_[M,-np.ones(len(c))],np.c_[-M,-np.ones(len(c))]]
    b=np.r_[rhs,np.zeros(warp.ine.shape[0]),c,-c];E=np.c_[warp.eq.toarray(),np.zeros(6)]
    out=linprog(np.r_[np.zeros(warp.n),1],A_ub=rows,b_ub=b,A_eq=E,b_eq=warp.rhs,bounds=[(1e-8,20.)]*warp.n+[(0,None)],method="highs")
    if not out.success:return None
    return out.x[:-1],float(out.fun)
def main():
    ts=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K)
    file,=Path("installed-wider").rglob("*.npz")
    with np.load(file) as f:w.C=Added(w.C,f["positive_radial_difference"],float(f["positive_half_width"]),1,0);inner=float(f["material_compression"])
    file,=Path("fourth").rglob("*.npz")
    with np.load(file) as f:cc=f["clamped_modes"];y0=f["physical_weights"];c0=f["radial_warp_controls"]
    old=parent.Physical(w,x,parent.Open(w.S),cc);old.weight=y0;F=old
    local=list(Path("local-world").rglob("*.npz"))
    if len(local)!=1:raise ArithmeticError(("missing or ambiguous actual local-world endpoint",len(local)))
    if local:
        with np.load(local[0]) as f:
            modes=list(zip(f["centers"],f["support"],f["linear"],f["quadratic"],f["directions"]));F=Local(old,modes);F.weight=f["physical_weights"];c0=f["radial_warp_controls"]
    file,=Path("moment-return").rglob("*.json");result=json.loads(file.read_text());load=result["independent"]["moments"]["targets"]
    warp=Warp(w,H,h,clk,K);table=flow.TrueTable(w,Capture(F),H,h,clk,K,reg,q0,q1,q,inner)
    work=Table(table,warp,3,113,load);held=Table(table,warp,6,226,load);initial=[M.price(c0) for M in (work,held)];rows=[];vectors=[];print("TRUE INITIAL SIGNED FLUX",initial,flush=True)
    for tau in (.138,.145,.15,.16,.19,.235,.30,.41,.56,.80,1.05):
        pair=solve(warp,work,tau)
        if pair is None:rows.append(dict(log_window=tau,feasible=False));continue
        c,mu=pair;ww=work.price(c);hh=held.price(c);rows.append(dict(log_window=tau,feasible=True,lp=mu,work=ww,independent_frozen=hh,warp=warp.audit(c)));vectors.append(c)
    if not vectors:raise ArithmeticError("no feasible fourth-cap metric window through 1.05")
    out=dict(parent=48390010861,local_world_loaded=bool(local),work=work.inverse,held=held.inverse,initial=initial,load=work.load.tolist(),trials=rows,seconds=time.perf_counter()-ts)
    np.savez_compressed(OUT+".npz",actual_warp_trials=vectors,native_world_weights=F.weight,knots=warp.pts,work_gram_flux=work.M,independent_gram_flux=held.M)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False));print("FULL PHYSICAL GAUSS MEASURE AND WARPED TENSOR WINDOW",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
