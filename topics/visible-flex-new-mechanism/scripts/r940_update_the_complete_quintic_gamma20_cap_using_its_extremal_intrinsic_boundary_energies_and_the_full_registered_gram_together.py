"""Apply physical loads from the whole fixed-rim Dirichlet form to the newest embedded-cap search."""
from pathlib import Path
import json,time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.optimize import linprog
import r940_continue_the_physical_fortieth_cap_with_a_complete_cartesian_quintic_position_field_two_more_positive_shears_and_exchanged_tensor_extrema as current
old=current.local.old
native=current.native
parent=current.parent
latest=current.latest
OUT="actual-new-quintic-cap-and-all-fixed-rim-boundary-energy-physical-loads"

class StreamedBasis:
    def __init__(self,w):self.w=w;self.S=w.S;self.C=w.C
    def fields(self,s,u,orders):
        return np.concatenate([self.w.fields(s[i:i+300],u[i:i+300],orders) for i in range(0,len(s),300)])

class BoundaryEnergy:
    def __init__(self,w,rad,n,m,k=6):
        self.d=old.Disk(StreamedBasis(w),rad,n,m);d=self.d
        theta=d.theta[d.free:];self.Wb=np.column_stack([v/np.sqrt(np.pi*j) for j in range(1,k+1) for v in (np.cos(j*theta),np.sin(j*theta))])
        flat=np.tile(np.eye(2),(len(d.T),1,1))
        L0=self.stiffness(flat);self.flat=self.harmonic(L0,flat)[0]
        ev,V=np.linalg.eigh(self.flat)
        if min(ev)<=0:raise ArithmeticError("invalid positive reference energy")
        self.U=(V/np.sqrt(ev))@V.T
    def stiffness(self,A):
        d=self.d;values=np.einsum("nai,nij,nbj,n->nab",d.basis,A,d.basis,d.mass)
        return sparse.coo_matrix((values.ravel(),d.ij),shape=(len(d.t),len(d.t))).tocsc()
    def harmonic(self,L,A):
        d=self.d;f=d.free;W=np.empty((len(d.t),self.Wb.shape[1]));W[f:]=self.Wb
        W[:f]=splu(L[:f,:f]).solve(-L[:f,f:]@self.Wb)
        DW=np.einsum("nbi,nbk->nik",d.basis,W[d.T]);mat=np.einsum("nik,nij,njl,n->kl",DW,A,DW,d.mass,optimize=True)
        return (mat+mat.T)/2,DW
    def eval(self,x,jac=False):
        d=self.d;P=d.P+d.dP@x;G=P@P.swapaxes(-1,-2);IG=np.linalg.inv(G);mass=np.sqrt(np.linalg.det(G));A=IG*mass[:,None,None]
        B,DW=self.harmonic(self.stiffness(A),A);U=self.U
        vals,V=np.linalg.eigh(U@B@U);lg=np.log(vals)
        stat=dict(log_peak=float(max(abs(lg))),rms=float(np.sqrt(np.mean(lg*lg))),relative_eigenvalues=vals.tolist(),
                  raw_first_pair_half_energy=float(np.pi*(B[0,0]+B[1,1])/2),finite_comparison_epsilon=float(np.tanh(max(abs(lg)))))
        if not jac:return stat
        # Dirichlet criticality eliminates the derivatives of all interior solution values.
        # T is one trial's true contravariant gradient, in original Cartesian material coordinates.
        E=DW@(U@V);T=IG@E;z=np.sum(T*E,axis=1);K=IG@P
        rows=[]
        for j,la in enumerate(vals):
            tp=np.einsum("ni,nij->nj",T[:,:,j],P)
            load=(z[:,j,None,None]*K-2*T[:,:,j,None]*tp[:,None,:])*(d.mass*mass/la)[:,None,None]
            rows.append(np.einsum("nia,niak->k",load,d.dP,optimize=True))
        return stat,lg,np.array(rows)

def restore():
    w,sh,H,x,q0,q1,h,reg,data=current.restore()
    [f]=list(Path("actual-quintic").rglob(current.OUT+".npz"))
    with np.load(f) as z:
        if len(z["world"])!=w.prior.n or len(z["quintic_world"])!=w.n-w.prior.n:raise ArithmeticError("physical columns changed")
        return w,sh,H,np.r_[z["world"],z["quintic_world"]],q0,q1,z["second_pair_disk_shears"],z["target"],reg,{k:z[k].copy() for k in z.files}

def make_step(d,v,b,g,x,q,h):
    dm=d.evaluate(x,q,h,True);vm=v.evaluate(x,q,h);rows=list(d.rows())
    ex=v.subset(current.active_held(v));ex.evaluate(x,q,h,True)
    a,X,Q,H=[np.concatenate((l,r)) for l,r in zip(rows,ex.rows())];bm,be,bj=b.eval(x,True)
    J=np.c_[X,Q,H];k=len(x);nc=len(q);nh=len(h);width=J.shape[1];I=np.zeros((len(be),nc+nh));L=np.c_[bj,I]
    rows=[np.c_[J,-np.ones(len(J)),np.zeros(len(J))],np.c_[-J,-np.ones(len(J)),np.zeros(len(J))],
          np.c_[L,np.zeros(len(L)),-np.ones(len(L))],np.c_[-L,np.zeros(len(L)),-np.ones(len(L))]]
    rhs=[-a,a,-be,be]
    _,K,Kb=d.target.curvature(h);rows.append(np.c_[np.zeros((len(K),k+nc)),K,np.zeros((len(K),2))]);rhs.append(Kb)
    g.values(x);G,B=g.linear();rows.append(np.c_[G,np.zeros((len(G),nc+nh+2))]);rhs.append(B)
    lim=np.r_[np.full(g.W.base.n,.018),np.full(g.W.prior.n-g.W.base.n,.040),np.full(g.W.n-g.W.prior.n,.085),np.full(nc,.016),np.full(nh,.085)]
    A=np.vstack(rows);b0=np.concatenate(rhs);cost=np.r_[np.zeros(width),.64/max(.0001,dm["log_peak"]),.36/max(.0001,bm["log_peak"])]
    ub=[(0,dm["log_peak"]*1.002),(0,bm["log_peak"]*1.002)]
    sol=linprog(cost,A_ub=A,b_ub=b0,bounds=list(zip(-lim,lim))+ub,method="highs")
    if not sol.success:return None,sol.message
    z=sol.x;return (z[:k],z[k:k+nc],z[k+nc:-2],z[-2:].tolist()),sol.message

def main():
    t=time.perf_counter();w,sh,H,x,q0,q1,q,h,reg,data=restore();shear=parent.Shears()
    d=current.Evaluator(w,H,reg,q0,q1,shear,53,100,True);v=current.Evaluator(w,H,reg,q0,q1,shear,85,148,False)
    b=BoundaryEnergy(w,H.rad,42,80,6);held=BoundaryEnergy(w,H.rad,58,116,6)
    initial=v.evaluate(x,q,h);initialb=held.eval(x)
    g=current.short.Geometry(w,sh,249);bank=latest.Bank(w,x);ss,uu,k=bank.top(85);ss,uu,k=latest.refine(w,x,ss,uu,9);current.local.append_stations(g,ss,uu)
    bm,be,J=b.eval(x,True);rng=np.random.default_rng(9883);dx=rng.normal(size=w.n);dx/=np.linalg.norm(dx)
    ep=1.e-6;vp=np.log(b.eval(x+ep*dx)["relative_eigenvalues"]);vm=np.log(b.eval(x-ep*dx)["relative_eigenvalues"])
    gap=np.min(np.abs(be[:,None]-be[None,:])+np.eye(len(be))*20,axis=1);ids=gap>3e-6
    fd=float(max(abs((vp[ids]-vm[ids])/(2*ep)-(J@dx)[ids]),default=0))
    if fd>2e-5:raise ArithmeticError(("complete generalized boundary energy variation",fd))
    print("ACTUAL NEW QUINTIC POSITIONS FIXED RIM BOUNDARY ENERGY LOAD",initial,initialb,fd,flush=True)
    history=[]
    for i in range(8):
        dm=d.evaluate(x,q,h);vv=v.evaluate(x,q,h);bt=b.eval(x);bh=held.eval(x)
        dr,msg=make_step(d,v,b,g,x,q,h)
        if dr is None:history.append(dict(ok=False,status=msg));break
        dx,dq,dh,pred=dr;V=bank.delta(w,dx);ok=False;trials=[]
        for j in range(12):
            a=2.**-j;X=x+a*dx;Q=q+a*dq;HH=h+a*dh
            if min(shear.positive(Q))<=.03:continue
            try:tr=d.evaluate(X,Q,HH);val=v.evaluate(X,Q,HH);cur=H.curvature(HH)[0]
            except (ValueError,np.linalg.LinAlgError):continue
            Y=bank.F+a*V;ks=latest.pointscore(Y);pk=float(max(ks));di=float(2*max(np.linalg.norm(Y[:,0],axis=1)))
            if pk>=.9997 or di>=10.0996 or val["log_peak"]>vv["log_peak"]+.0001 or max(abs(l) for l in cur.values())>=.969/1.01**2:
                trials.append(dict(a=a,metric=val["log_peak"],focal=pk,diameter=di));continue
            bl=b.eval(X);hl=held.eval(X)
            def ratio(m,b,m0,b0):
                return .64*m["log_peak"]/m0["log_peak"]+.36*b["log_peak"]/b0["log_peak"]
            if ratio(tr,bl,dm,bt)>=.999998 or ratio(val,hl,vv,bh)>=.999998 or hl["log_peak"]>=bh["log_peak"]+1.e-6:continue
            ix=latest.feet(bank.s,bank.u,ks,48);ss,uu,kk=latest.refine(w,X,bank.s[ix],bank.u[ix],9);current.local.append_stations(g,ss,uu)
            ge=g.values(X);ge["balls"]=g.balls();ok=max(pk,float(max(kk)),ge["focal"])<.9997 and max(ge["balls"])<1 and ge["centered_diameter"]<10.0996
            trials.append(dict(a=a,metric=val["log_peak"],boundary=hl["log_peak"],boundary_rms=hl["rms"],focal=float(max(kk)),geometry=ge,ok=bool(ok)))
            if ok:x,q,h=X,Q,HH;bank.F=Y;bank.add(w,x,ss,uu);break
        history.append(dict(iteration=i,prediction=pred,accepted=bool(ok),trials=trials));print("PHYSICAL FIXED-RIM SPECTRUM AND FULL METRIC STEP",json.dumps(history[-1]),flush=True)
        if not ok:break
    del d,v,b,held
    final=current.Evaluator(w,H,reg,q0,q1,shear,139,232,False).evaluate(x,q,h)
    both=BoundaryEnergy(w,H.rad,81,156,8).eval(x);g=current.short.Geometry(w,sh,305);ss,uu,k=bank.top(90);ss,uu,k=latest.refine(w,x,ss,uu,12);current.local.append_stations(g,ss,uu)
    geom=g.values(x);geom["balls"]=g.balls()
    report=dict(parent=48346064075,initial=initial,initial_boundary=initialb,final=final,boundary_eight_modes=both,geometry=geom,
      actual_focal_search=float(max(k)),det_second_pair_lower=shear.directed_lower(q),derivative_fd=fd,curvature=H.curvature(h)[0],history=history,seconds=time.perf_counter()-t)
    data.update(world=x[:w.prior.n],quintic_world=x[w.prior.n:],second_pair_disk_shears=q,target=h)
    np.savez_compressed(OUT+".npz",**data);Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False))
    print("REAL FIXED RIM BOUNDARY ENERGY AND POSITIVE FULL TENSOR CAP",json.dumps(report,separators=(",",":"),allow_nan=False),flush=True)
if __name__=="__main__":main()
