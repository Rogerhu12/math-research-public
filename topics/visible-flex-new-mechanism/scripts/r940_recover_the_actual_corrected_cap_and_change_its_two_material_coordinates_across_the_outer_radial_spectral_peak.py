"""Solve for two new boundary-compatible material coordinates over the actual physically changed correction parent."""
from pathlib import Path
from fractions import Fraction as F
import json,time
import numpy as np
from scipy.optimize import linprog
import r940_attach_the_new_exact_intrinsically_rotational_circle_data_to_both_sides_of_the_actual_seventy_fifth_gamma20_world as edge
import r940_freeze_the_entire_previous_disk_registration_to_the_identity_on_the_actual_new_open_cauchy_collar as bridge
from r940_compose_two_exactly_monotone_annular_material_coordinates_without_the_old_cubic_outer_rim_attenuation import Annular,Proof
OUT="actual-new-physical-cap-with-radial-and-angular-positive-material-factors"
def tensor(p,q):return np.einsum("ni,nj->nij",p,q)

class Table:
    def __init__(self,w,H,reg,q0,q1,shear,x,q,h,clock,K,layer,n,m):
        ev=edge.fit.current.Evaluator(w,H,reg,q0,q1,shear,n,m,False);ev.evaluate(x,q,h)
        P,oldQ,oldD=ev.data[:3];self.G=P@P.swapaxes(-1,-2)
        Q,D=bridge.evaluate(ev.r,ev.u,w,reg,q0,q1,q,shear)
        # Validate the uncompressed zero-order and derivative functions independently of the new chart.
        ii=np.unique(np.linspace(0,len(Q)-1,1501).astype(int))
        probe,probeD=bridge.evaluate(ev.r[ii],ev.u[ii],w,reg,q0,q1,q,shear,1.)
        self.original_chart_reconstruction=[float(abs(probe-oldQ[ii]).max()),float(abs(probeD-oldD[ii]).max())]
        if max(self.original_chart_reconstruction)>5e-9:raise ArithmeticError(("original chart reconstruction",self.original_chart_reconstruction))
        self.full_compression_change=[float(abs(Q-oldQ).max()),float(abs(D-oldD).max())]
        r=np.linalg.norm(Q,axis=1);th=np.arctan2(Q[:,1],Q[:,0])
        self.r=r;self.t=th;ur=Q/r[:,None];ut=np.column_stack((-ur[:,1],ur[:,0]))
        self.dr=np.einsum("nij,nj->ni",D,ur);self.dt=np.einsum("nij,nj->ni",D,ut)/r[:,None]
        self.H=H;self.h=h;self.K=K;self.S=w.S;self.clock=clock;self.layer=layer
        self.raw_r=ev.r;self.raw_t=ev.u
    def evaluate(self,Z,ids=None,grad=False):
        if ids is None:ids=np.arange(len(self.r))
        L=self.layer;out=[];der=[];jac=[];zr=Z[:L.nr];zt=Z[L.nr:]
        for base in range(0,len(ids),500):
            ii=ids[base:base+500];r,t=self.r[ii],self.t[ii];dr,dt=self.dr[ii],self.dt[ii]
            v,p,u=L.basis(r,t,0);R=r+v@zr;Rr=1+p@zr;Rt=u@zr;DR=Rr[:,None]*dr+Rt[:,None]*dt
            if np.any(R<=0) or np.any(R>1.00000001):raise ArithmeticError("invalid physical material radius")
            g=L.basis(R,t,1,True);ang=t+g[0]@zt;gr=g[1]@zt;gt=1+g[2]@zt
            DD=gr[:,None]*DR+gt[:,None]*dt;s=self.S*(1-R);cc,dc=edge.cutoff(s)
            phase,dphase=self.clock.read(ang)
            Dth=(1+cc*dphase)[:,None]*DD+(-self.S*dc*phase)[:,None]*DR
            aa,bb,ap,bp=self.H.read(np.minimum(R*R,1.),self.h,False);A=np.exp(aa);B=np.exp(bb)*R*R
            C=self.clock.radius*(1-float(edge.exact.KG)*s-float(self.K)*s*s/2)
            Ac=(1-cc)*A+cc*self.S**2;Bc=(1-cc)*B+cc*C*C
            HH=Ac[:,None,None]*tensor(DR,DR)+Bc[:,None,None]*tensor(Dth,Dth)
            inv=np.linalg.inv(np.linalg.cholesky(HH));M=inv@self.G[ii]@inv.swapaxes(1,2)
            ev,V=np.linalg.eigh((M+M.swapaxes(1,2))/2);logs=np.log(ev)
            out.append(logs);jac.append(np.column_stack((Rr,gt)))
            if not grad:continue
            W=inv.swapaxes(1,2)@V;vr=np.einsum("nid,ni->nd",W,DR);vt=np.einsum("nid,ni->nd",W,DD)
            dr0=np.einsum("nid,ni->nd",W,dr);dt0=np.einsum("nid,ni->nd",W,dt)
            dR1=dr0[:,:,None]*p[:,None,:]+dt0[:,:,None]*u[:,None,:]
            dT1=gr[:,None,None]*dR1+(vr*(g[3]@zt)[:,None]+dt0*(g[4]@zt)[:,None])[:,:,None]*v[:,None,:]
            dT2=vr[:,:,None]*g[1][:,None,:]+dt0[:,:,None]*g[2][:,None,:]
            A1=A*ap*2*R;B1=B*(2/R+2*R*bp)
            jr=-(2*(A[:,None]*vr)[:,:,None]*dR1+2*(B[:,None]*vt)[:,:,None]*dT1+
                 (A1[:,None]*vr**2+B1[:,None]*vt**2)[:,:,None]*v[:,None,:])
            jt=-2*(B[:,None]*vt)[:,:,None]*dT2
            # The new factors are identically zero on this open collar. Its target has
            # an extra angular correction, but every derivative with respect to Z is zero there.
            frozen=cc!=0
            if np.any(frozen):
                if np.max(abs(v[frozen]))>1e-12 or np.max(abs(g[0][frozen]))>1e-12:raise ArithmeticError("overlapping movable and exact collars")
                jr[frozen]=0;jt[frozen]=0
            der.append(np.concatenate((jr,jt),axis=-1))
        return np.vstack(out),np.vstack(jac),np.concatenate(der) if grad else None
    def active(self,Z):
        L,_,_=self.evaluate(Z);score=np.max(abs(L),axis=1);K=np.arange(len(score))
        # Keep both large spectral signs plus one worst point per radial/angle cell.
        chosen=[np.argsort(score)[-280:],np.argsort(L[:,0])[:190],np.argsort(L[:,1])[-190:]]
        i=np.minimum(31,(self.raw_r*32).astype(int))
        j=(np.mod(self.raw_t,np.pi/2)/(np.pi/2)*24).astype(int);key=i*24+j
        seq=np.lexsort((-score,key));_,k=np.unique(key[seq],return_index=True)
        return np.unique(np.r_[*chosen,seq[k]]),L
def stats(L,T):
    q=np.unravel_index(abs(L).argmax(),L.shape)
    return dict(log_peak=float(abs(L[q])),log_range=[float(L.min()),float(L.max())],rms=float(np.sqrt(np.mean(L**2))),
            worst_r_u=[float(T.raw_r[q[0]]),float(T.raw_t[q[0]])])
def main():
    t=time.perf_counter();w,H,x,q0,q1,q,h,reg=edge.restore();C=edge.actual_rim();clk=edge.Clock(C)
    [pf]=list(Path("actual-optimized").rglob("*.npz"));[pj]=list(Path("actual-optimized").rglob("*.json"))
    parent=json.loads(pj.read_text())
    with np.load(pf) as z:
        controls=z["actual_clamped_quintic_fields"];x=z["full_physical_coefficients"];q=z["material"];h=z["radial"];K=F(str(z["exact_rim_K"]))
    w=edge.fit.ActualWorld(w.prior,controls);w.C=edge.Corrected(w.C,edge.exact.Edge(C,K));shear=edge.fit.prior.parent.Shears()
    L=Annular(w.S);P=Proof(L);Z=np.zeros(L.size);lim=np.r_[np.full(L.nr,.0075),np.full(L.nt,.024)]
    def tab(n,m):return Table(w,H,reg,q0,q1,shear,x,q,h,clk,K,L,n,m)
    T=tab(91,158);V=tab(143,236);I=tab(157,258);history=[]
    base=stats(I.evaluate(Z)[0],I);held=stats(V.evaluate(Z)[0],V);first=stats(T.evaluate(Z)[0],T)
    rng=np.random.default_rng(55117);aa=np.unique(rng.choice(len(T.r),260,replace=False));ray=rng.normal(size=len(Z));ray/=np.linalg.norm(ray)
    # Check nonzero outer gradients on both spectra, also after a nonzero rotation and radial shift.
    zz=.003*rng.normal(size=len(Z));logs,_,jac=T.evaluate(zz,aa,True);dh=2e-6
    df=(T.evaluate(zz+dh*ray,aa)[0]-T.evaluate(zz-dh*ray,aa)[0])/(2*dh)
    error=float(np.max(abs(df-jac@ray)))
    if error>5e-5:raise ArithmeticError(("true tensor derivative",error))
    for it in range(25):
        aa,dl=T.active(Z);bb,vl=V.active(Z)
        e1,_,j1=T.evaluate(Z,aa,True);e2,_,j2=V.evaluate(Z,bb,True)
        a=np.r_[e1.ravel(),e2.ravel()];J=np.vstack((j1.reshape(-1,L.size),j2.reshape(-1,L.size)))
        lims=lim.copy();basev=P.numerical(Z);keep=min(.70,min(basev)-.02)
        S,b=P.rows(Z,lims,keep)
        M=np.vstack((np.c_[J,-np.ones(len(J))],np.c_[-J,-np.ones(len(J))],np.c_[S,np.zeros(len(S))]))
        B=np.r_[-a,a,b];bd=list(zip(-lims,lims))+[(0,None)]
        sol=linprog(np.r_[np.zeros(L.size),1],A_ub=M,b_ub=B,bounds=bd,method="highs")
        if not sol.success:history.append(dict(accepted=False,reason=sol.message));break
        cap=sol.x[-1]+.02*max(.00003,max(abs(a))-sol.x[-1])
        M2=np.vstack((np.c_[M[:,:-1],np.zeros(len(M))],np.c_[np.eye(L.size),-lims],np.c_[-np.eye(L.size),-lims]))
        second=linprog(np.r_[np.zeros(L.size),1],A_ub=M2,b_ub=np.r_[B-M[:,-1]*cap,np.zeros(2*L.size)],bounds=bd[:-1]+[(0,1.000001)],method="highs")
        delta=(second.x if second.success else sol.x)[:-1];trials=[];ok=False
        for k in range(10):
            f=2.**-k;z=Z+f*delta;cl=P.numerical(z)
            if min(cl)<.22:continue
            work=stats(T.evaluate(z)[0],T);hh=stats(V.evaluate(z)[0],V)
            trial=dict(scale=f,work=work["log_peak"],held=hh["log_peak"],bounds=cl);trials.append(trial)
            if work["log_peak"]<first["log_peak"]-3e-8 and hh["log_peak"]<held["log_peak"]-3e-8:
                Z=z;first=work;held=hh;ok=True;break
        history.append(dict(accepted=ok,lp=sol.x[-1],trials=trials,rows=len(S)));print("ACTUAL POSITIVE ANNULAR CHART",it,history[-1],flush=True)
        if not ok:break
        np.savez_compressed(OUT+".npz",correction=Z,radial_centers_widths=L.ch,parent_world=pf.name)
    end=stats(I.evaluate(Z)[0],I);bound=P.directed(Z)
    np.savez_compressed(OUT+".npz",correction=Z,radial_centers_widths=L.ch,parent_world=pf.name)
    result=dict(initial=base,final=end,working_final=first,held_final=held,new_factors_global_positive=bound,
            parent_geometry=parent["geometry"],parent_shears=parent["directed_two_shear_factors"],new_chart_derivative_fd=error,exact_open_identity_radius=bridge.INNER,uncompressed_chart_reconstruction=I.original_chart_reconstruction,changed_original_chart_sup_finite=I.full_compression_change,
            fixed_physical_coefficients=len(x),source_parent=48368042985,runtime_s=time.perf_counter()-t,history=history)
    Path(OUT+".json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False))
    print("INDEPENDENT REAL WORLD AND THE TWO NEW ANNULAR CLOCKS",json.dumps(result,separators=(",",":")),flush=True)
if __name__=="__main__":main()
