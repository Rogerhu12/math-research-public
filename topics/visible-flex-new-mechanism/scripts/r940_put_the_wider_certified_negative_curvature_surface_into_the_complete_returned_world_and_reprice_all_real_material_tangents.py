"""Install a positive macroscopic-width fraction of the certified true hyperbolic continuation and reprice the physical closed sphere."""
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
import json,time
import numpy as np
import r940_attach_the_new_exact_intrinsically_rotational_circle_data_to_both_sides_of_the_actual_seventy_fifth_gamma20_world as edge
import r940_install_the_actual_two_sided_periodic_cauchy_solution_inside_the_repriced_closed_cap_using_integrated_jet_differences as gc
import r940_freeze_the_entire_previous_disk_registration_to_the_identity_on_the_actual_new_open_cauchy_collar as bridge
from r940_trace_the_complete_corrected_rim_orthogonal_geodesics_and_their_covariant_world_shape_response_on_the_actual_cap import prepare
OUT="actual-wider-analytic-band-installed-in-the-complete-physical-gamma20-cap"
class Added:
    def __init__(self,base,arr,w,sg,shift):
        self.base=base;self.co=np.fft.rfft(arr,axis=1)/arr.shape[1]
        self.co[:,1:-1]*=2;self.sg=sg;self.width=w;self.shift=shift;self.dt=sg*w/(len(arr)-1)
    def __getattr__(self,k):return getattr(self.base,k)
    def difference(self,s,u):
        y=s-self.shift;out=np.zeros((len(s),6,3));ids=np.flatnonzero((self.sg*y>0)&(self.sg*y<2*self.width/3))
        if not len(ids):return out
        q=y[ids]/self.dt;seg=np.floor(q).astype(int);t=q-seg;k=np.arange(self.co.shape[1])
        orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        for j in np.unique(seg):
            ix=np.flatnonzero(seg==j);i=ids[ix];a,rev=np.unique(u[i],return_inverse=True)
            E=np.exp(1j*a[:,None]*k);cc=np.concatenate((self.co[j],self.co[j+1]),axis=1)*np.tile(self.dt**np.arange(3),2)[None,:,None]
            for du in (0,1,2):
                R=(E*(1j*k)**du)@cc.reshape(len(k),-1);D=R.real.reshape(len(a),6,3)[rev]
                for o,(ds,jj) in enumerate(orders):
                    if du==jj:out[i,o]=np.einsum("ni,nij->nj",edge.neck.quilt.basis(t[ix],ds)/self.dt**ds,D)
        return out
    def field(self,s,u):return self.base.field(s,u)+self.difference(s,u)

def main():
    st=time.perf_counter();w,x,H,q0,q1,q,h,reg,parent,clk,K,sh,jet=prepare();curve=edge.actual_rim()
    [pf]=list(Path("certified-wider").rglob("*.json"));proof=json.loads(pf.read_text());width={}
    for sign in (-1,1):
        ww=[F(z["width"]) for z in proof["case"] if z["sign"]==sign and z.get("strict_amplitude_and_separation_complete") and z["guaranteed_true_focal_if_separated"]<.997]
        if not ww:raise ArithmeticError(("no positive realized width with focal reserve",sign))
        # All these first physical targets remain inside the proved constant-warp clock plateau of the amended target.
        width[sign]=min(max(ww),F(1,64))
    if min(width.values())<=F(4,1<<30):raise ArithmeticError("no substantial new width certified")
    oldc=w.C;oldsh=sh;previous={};fins={};summaries=[]
    for ang,steps in ((2048,72),(4096,144)):
        for sg in (-1,1):
            W=float(width[sg]);report,arr=gc.side(w,x,oldsh,curve,clk.radius,float(K),W,ang,steps,sg,True)
            if sg in previous:
                report["two_grid_whole_radial_jet_data_disagreement"]=np.max(abs(arr[::2,::2]-previous[sg]),axis=(0,1,3)).tolist()
            previous[sg]=arr;fins[sg]=Added(oldc if sg==1 else oldsh,arr,W,sg,0. if sg==1 else sh.S)
            summaries.append(report);print("ACTUAL WIDE INSTALLED PHYSICAL BAND",json.dumps(report,separators=(",",":")),flush=True)
            Path(OUT+".json").write_text(json.dumps(dict(sources=proof,completed=summaries),separators=(",",":")))
    w.C=fins[1];sh=fins[-1];sh.metric_cfg=oldsh.metric_cfg
    # Inside the outer radius this is a global similarity conjugation of the existing C2 positive chart;
    # the outer open annulus is exactly the identity before applying the actual arclength correction.
    inner=float(np.nextafter(1-float(width[1])/w.S,-np.inf))
    shear=edge.fit.prior.parent.Shears();ev=edge.fit.current.Evaluator(w,H,reg,q0,q1,shear,159,262,False);ev.evaluate(x,q,h)
    P,O,D=ev.data[:3];Q,A=bridge.evaluate(ev.r,ev.u,w,reg,q0,q1,q,shear,inner=inner)
    proxy=SimpleNamespace(w=w,r=ev.r,u=ev.u,target=H,data=(P,Q,A,*ev.data[3:]),evaluate=lambda *args:None)
    metric=edge.gram_price(proxy,x,q,h,clk,K);geo=edge.two_geometry(w,x,sh,jet)
    # Add every new collar depth against both physical sides, the waist and their actual reflected copies.
    def cloud(sign):
        width0=float(width[sign]);z=np.linspace(0,width0,17);u=np.arange(97)*2*np.pi/97
        ss,uu=np.meshgrid(z,u,indexing="ij");S=ss.ravel();U=uu.ravel()
        v=edge.reference(w,x,S,U) if sign==1 else sh.field(sh.S-S,U)
        _,N,kk,ar=edge.neck.prices(v.reshape(len(z),len(u),6,3));return v[:,0],N.reshape(-1,3),float(1.01*abs(kk).max())
    a,na,ap=cloud(1);b,nb,bp=cloud(-1);m=np.array([1.,-1.,1.])
    sr=np.linspace(.0001,w.S-.0001,50);u=np.arange(83)*2*np.pi/83;ss,uu=np.meshgrid(sr,u,indexing="ij")
    v=edge.reference(w,x,ss.ravel(),uu.ravel());_,N,_,_=edge.neck.prices(v.reshape(len(sr),len(u),6,3));c=v[:,0];nc=N.reshape(-1,3)
    rr=np.linspace(.0001,sh.S,30,endpoint=False);ss,uu=np.meshgrid(rr,u,indexing="ij");v=sh.field(ss.ravel(),uu.ravel())
    _,N,_,_=edge.neck.prices(v.reshape(len(rr),len(u),6,3));d=v[:,0];nd=N.reshape(-1,3)
    B=np.r_[c,d,c*m,d*m];NB=np.r_[nc,nd,nc*m,nd*m];new=np.r_[a,b];NN=np.r_[na,nb]
    pair=edge.neck.sampled_balls(new,NN,B,NB,False)["ratios"]
    out=dict(actual_width_positive=str(width[1]),actual_width_negative=str(width[-1]),chart_identity_outer_radius=inner,
      transported_analytic_proof=proof,returned_complete_world=parent["geometry"],new_whole_registered_gram=metric,
      new_whole_world_geometry=geo,additional_new_collar_focal=[ap,bp],new_collar_to_previous_angular_banks=pair,
      physical_transitions=summaries,elapsed=time.perf_counter()-st)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False))
    np.savez_compressed(OUT+".npz",positive_radial_difference=previous[1],negative_radial_difference=previous[-1],
        positive_half_width=float(width[1]),negative_half_width=float(width[-1]),material_compression=inner)
    print("COMPLETE REAL WORLD AFTER WIDER EXACT GENEALOGY",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
