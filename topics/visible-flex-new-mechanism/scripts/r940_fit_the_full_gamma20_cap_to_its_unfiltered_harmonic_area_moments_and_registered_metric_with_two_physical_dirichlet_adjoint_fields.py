"""Fit one complete physical cap to its Dirichlet spectrum, area moments and three registered metric entries."""
from pathlib import Path
import ast
import json
import time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse.linalg import splu
import r940_update_the_complete_quintic_gamma20_cap_using_its_extremal_intrinsic_boundary_energies_and_the_full_registered_gram_together as prior

current=prior.current
latest=prior.latest
OUT="whole-gamma20-cap-harmonic-area-physical-and-complete-tensor-response"
MOMENT_SOURCE="r940_price_the_actual_outward_world_with_free_harmonic_disk_coordinates_and_differentiate_its_area_moments.py"

def moment_function():
    # Share the original derivative of the complex moments. The present disk has a nonplanar
    # pole, so the annular discretization and prescribed flat inner disk of that source do not apply.
    path=Path(__file__).with_name(MOMENT_SOURCE)
    tree=ast.parse(path.read_text())
    fn=next(node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=="moments")
    env={"np":np}
    exec(compile(ast.Module(body=[fn],type_ignores=[]),str(path),"exec"),env)
    return env["moments"]

class CompleteDisk:
    def __init__(self,w,rad,n,m):
        self.d=prior.old.Disk(prior.StreamedBasis(w),rad,n,m)
        d=self.d
        self.trace=np.column_stack((np.cos(d.theta[d.free:]),np.sin(d.theta[d.free:])))
        x,weights=np.polynomial.legendre.leggauss(7)
        s,t=np.meshgrid((x+1)/2,(x+1)/2,indexing="ij")
        # A pullback monomial of degree <=12 times this Duffy Jacobian is of bidegree <=(13,12).
        self.weights=(s*np.outer(weights,weights)/2).ravel()
        self.N=np.stack((1-s,s*(1-t),s*t),axis=-1).reshape(-1,3)
        self.moments=moment_function()
    def evaluate(self,x,jac=False):
        d=self.d
        P=d.P+d.dP@x
        G=P@P.swapaxes(-1,-2)
        J=np.sqrt(np.linalg.det(G));I=np.linalg.inv(G)
        if not np.all(np.isfinite(J)) or min(J)<=0:raise ArithmeticError("physical disk lost rank")
        A=J[:,None,None]*I
        L=prior.BoundaryEnergy.stiffness(self,A)
        F=splu(L[:d.free,:d.free]);U=np.empty((len(d.t),2));U[d.free:]=self.trace
        U[:d.free]=F.solve(-L[:d.free,d.free:]@self.trace)
        DU=np.einsum("nbi,nbk->nik",d.basis,U[d.T]);S=d.T.shape[0]
        verts=U[d.T,0]+1j*U[d.T,1]
        u=(verts@self.N.T).ravel()
        area=J*d.mass;whole=float(area.sum());aw=(area[:,None]*self.weights).ravel()
        zz,da,du=self.moments(u,aw,whole)
        squared=float(sum(abs(a)**2 for a in zz.values()))
        stat=dict(sum_squared_moments=squared,norm=float(np.sqrt(squared)),max_moment=float(max(map(abs,zz.values()))),
                  moments={str(k):[float(v.real),float(v.imag)] for k,v in zz.items()},area=whole,
                  minimum_discrete_harmonic_jacobian=float(np.min(np.linalg.det(DU)/J)),cells=S)
        # Reaction of the two complete harmonic coordinates against every boundary hat.
        # sin(2pi/m) is the exact response to each unit normal on the matching flat polygon.
        width=np.sin(2*np.pi/len(self.trace))
        flux=(L[d.free:]@U)/width
        p=np.einsum("ni,ni->n",flux,self.trace)
        tangent=np.column_stack((-self.trace[:,1],self.trace[:,0]))
        qt=np.einsum("ni,ni->n",flux,tangent)
        error=flux-self.trace;length2=np.einsum("ni,ni->n",error,error)
        fn=float(np.mean(length2**3)**(1/6))
        stat.update(flux_six_norm=fn,maximum_flat_calibrated_reaction_error=float(np.sqrt(length2.max())),
                    minimum_outward_reaction=float(p.min()),maximum_tangential_reaction=float(max(abs(qt))),
                    maximum_boundary_log_anisotropy_estimate=float(max(np.arccosh(np.maximum(1.,(p+(1+qt*qt)/p)/2)))) if min(p)>0 else None)
        if not jac:return stat
        rhs=np.zeros(len(d.t),complex)
        for k in range(3):np.add.at(rhs,d.T[:,k],du.reshape(S,-1)@self.N[:,k])
        Z=np.zeros_like(U)
        Z[:d.free]=F.solve(np.column_stack((rhs[:d.free].real,rhs[:d.free].imag)))
        DZ=np.einsum("nbi,nbk->nik",d.basis,Z[d.T])
        mix=DU@DZ.swapaxes(-1,-2);stress=-(mix+mix.swapaxes(-1,-2))/2
        tr=np.einsum("nij,nji->n",I,stress)
        direct=da.reshape(S,-1)@self.weights
        load=(area[:,None,None]*((tr+direct)[:,None,None]*I-2*I@stress@I))@P
        grad=np.einsum("nia,niak->k",load,d.dP,optimize=True)
        if squared<=1.e-20:raise ArithmeticError("moment norm too small for unsigned normalization")
        if fn<=1.e-10:raise ArithmeticError("two boundary reactions below unsigned norm resolution")
        # Harmonic continuation of the two boundary loads annihilates the interior derivative of U.
        V=np.empty_like(U)
        V[d.free:]=error*length2[:,None]**2/(width*len(p)*fn**5)
        V[:d.free]=F.solve(-L[:d.free,d.free:]@V[d.free:])
        DV=np.einsum("nbi,nbk->nik",d.basis,V[d.T])
        response=DU@DV.swapaxes(-1,-2);response=(response+response.swapaxes(-1,-2))/2
        tf=np.einsum("nij,nji->n",I,response)
        lf=area[:,None,None]*(tf[:,None,None]*I-2*I@response@I)@P
        gf=np.einsum("nia,niak->k",lf,d.dP,optimize=True)
        return stat,grad/(2*np.sqrt(squared)),gf

def restore():
    w,sh,H,_,q0,q1,_,_,reg,_=prior.restore()
    [f]=list(Path("new-boundary-parent").rglob(prior.OUT+".npz"))
    with np.load(f) as z:
        if len(z["world"])!=w.prior.n or len(z["quintic_world"])!=w.n-w.prior.n:raise ArithmeticError("wrong physical input order")
        wc=latest.World(w,z["latest_curvature_centers"])
        X=np.r_[z["world"],z["quintic_world"],z["latest_curvature_coefficients"]]
        if len(X)!=wc.n:raise ArithmeticError("missing active curvature coordinates")
        return wc,sh,H,X,q0,q1,z["second_pair_disk_shears"],z["target"],reg,{k:z[k].copy() for k in z.files}

def direction(d,v,b,m,g,x,q,h):
    dm=d.evaluate(x,q,h,True);v.evaluate(x,q,h)
    ex=v.subset(current.active_held(v));ex.evaluate(x,q,h,True)
    err,X,Q,H=[np.concatenate((l,r)) for l,r in zip(d.rows(),ex.rows())]
    bs,be,bj=b.eval(x,True);ms,mj,fj=m.evaluate(x,True);mn=ms["norm"];flux=ms["flux_six_norm"]
    k=len(x);nc=len(q);nh=len(h);width=k+nc+nh
    groups=[(np.c_[X,Q,H],err),(np.c_[bj,np.zeros((len(bj),nc+nh))],be),
            (np.r_[mj,np.zeros(nc+nh)][None,:],np.array([mn])),
            (np.r_[fj,np.zeros(nc+nh)][None,:],np.array([flux]))]
    A=[];R=[]
    for j,(rows,rhs) in enumerate(groups):
        e=np.zeros((len(rows),4));e[:,j]=-1
        A.extend((np.c_[rows,e],np.c_[-rows,e]));R.extend((-rhs,rhs))
    _,K,Kb=d.target.curvature(h)
    A.append(np.c_[np.zeros((len(K),k+nc)),K,np.zeros((len(K),4))]);R.append(Kb)
    g.values(x);Ag,Bg=g.linear();A.append(np.c_[Ag,np.zeros((len(Ag),nc+nh+4))]);R.append(Bg)
    lim=np.r_[np.full(g.W.base.n,.015),np.full(g.W.prior.n-g.W.base.n,.033),
              np.full(g.W.n-g.W.prior.n,.10),np.full(nc,.012),np.full(nh,.067)]
    ref=np.array([dm["log_peak"],bs["log_peak"],mn,flux])
    weights=np.array([.54,.13,.18,.15])/np.maximum(ref,1.e-7)
    L=np.vstack(A);B=np.concatenate(R);bounds=list(zip(-lim,lim))+[(0,float(1.003*t)) for t in ref]
    sol=linprog(np.r_[np.zeros(width),weights],A_ub=L,b_ub=B,bounds=bounds,method="highs")
    if not sol.success:return None,sol.message
    z=sol.x
    # Tie-break by minimum scaled coefficient, keeping the attained three predicted epigraphs.
    cap=z[-4:]+np.minimum(.0002,np.maximum(1.e-7,.018*np.maximum(0.,ref-z[-4:])))
    AA=np.vstack((np.c_[L[:,:width],np.zeros(len(L))],np.c_[np.eye(width),-lim],np.c_[-np.eye(width),-lim]))
    BB=np.r_[B-L[:,width:]@cap,np.zeros(2*width)]
    sec=linprog(np.r_[np.zeros(width),1],A_ub=AA,b_ub=BB,bounds=list(zip(-lim,lim))+[(0,1.00001)],method="highs")
    y=sec.x if sec.success else z
    return (y[:k],y[k:k+nc],y[k+nc:width],z[-4:].tolist()),sol.message

def radial_bank(bank,w,x):
    rs=np.unique(np.r_[np.linspace(.004,.068,27),np.linspace(.07,.32,135)])
    angles=np.unique(np.r_[np.linspace(0,.052,14),np.pi/2-np.linspace(0,.052,14),np.linspace(0,np.pi/2,83)])
    r,u=np.meshgrid(rs,angles,indexing="ij");bank.add(w,x,w.S*(1-r.ravel()),u.ravel())

def main():
    started=time.perf_counter()
    w,sh,H,x,q0,q1,q,h,reg,data=restore();shear=prior.parent.Shears()
    d=current.Evaluator(w,H,reg,q0,q1,shear,54,102,True);v=current.Evaluator(w,H,reg,q0,q1,shear,89,152,False)
    b=prior.BoundaryEnergy(w,H.rad,40,76,6);bh=prior.BoundaryEnergy(w,H.rad,56,110,6)
    m=CompleteDisk(w,H.rad,40,76);mh=CompleteDisk(w,H.rad,56,110)
    ms,mg,fg=m.evaluate(x,True)
    rng=np.random.default_rng(14587);dir0=rng.normal(size=w.n);dir0/=np.linalg.norm(dir0)
    ep=2.e-6;pp=m.evaluate(x+ep*dir0);mm=m.evaluate(x-ep*dir0)
    fd=(pp["norm"]-mm["norm"])/(2*ep);fx=(pp["flux_six_norm"]-mm["flux_six_norm"])/(2*ep)
    audit=max(abs(fd-mg@dir0),abs(fx-fg@dir0))
    if audit>2.e-6:raise ArithmeticError(("two true harmonic area adjoints",audit,fd,mg@dir0))
    bank=latest.Bank(w,x);radial_bank(bank,w,x)
    g=current.short.Geometry(w,sh,309);s,u,k=bank.top(85);s,u,k=latest.refine(w,x,s,u,11)
    bank.add(w,x,s,u);current.local.append_stations(g,s,u)
    start=dict(metric=v.evaluate(x,q,h),boundary=bh.eval(x),area=mh.evaluate(x),geometry=g.values(x))
    start["geometry"]["balls"]=g.balls()
    print("NEW TWO ADJOINT WHOLE MESH AND TRUE PHYSICAL GATES",json.dumps(start,separators=(",",":")),audit,flush=True)
    history=[]
    for it in range(8):
        oldm=v.evaluate(x,q,h);oldb=bh.eval(x);olda=mh.evaluate(x)
        trainm=d.evaluate(x,q,h);trainb=b.eval(x);traina=m.evaluate(x)
        delta,msg=direction(d,v,b,m,g,x,q,h)
        if delta is None:history.append(dict(ok=False,status=msg));break
        dx,dq,dh,pred=delta;Y=bank.delta(w,dx);okay=False;trials=[]
        for j in range(12):
            alpha=2.**-j;X=x+alpha*dx;Q=q+alpha*dq;HH=h+alpha*dh
            if min(shear.positive(Q))<=.03:continue
            try:t0=d.evaluate(X,Q,HH);t1=v.evaluate(X,Q,HH);kc=H.curvature(HH)[0]
            except (ValueError,np.linalg.LinAlgError):continue
            Z=bank.F+alpha*Y;K=latest.pointscore(Z);pk=float(K.max());di=float(2*max(np.linalg.norm(Z[:,0],axis=1)))
            if pk>=.9997 or di>=10.0996 or t1["log_peak"]>oldm["log_peak"]+.00012 or max(map(abs,kc.values()))>=.969/1.01**2:
                trials.append(dict(alpha=alpha,focal=pk,diameter=di,metric=t1["log_peak"]));continue
            tt=b.eval(X);ht=bh.eval(X);at=m.evaluate(X);ah=mh.evaluate(X)
            def merit(qb,eb,ab,q0,e0,a0):
                return (.54*qb["log_peak"]/q0["log_peak"]+.13*eb["log_peak"]/e0["log_peak"]+.18*ab["norm"]/max(1.e-7,a0["norm"])+.15*ab["flux_six_norm"]/max(1.e-7,a0["flux_six_norm"]))
            gain=merit(t1,ht,ah,oldm,oldb,olda);train=merit(t0,tt,at,trainm,trainb,traina)
            if max(train,gain)>=.999996 or ah["norm"]>olda["norm"]+1.e-7:
                trials.append(dict(alpha=alpha,train=train,held=gain,area=ah["norm"]));continue
            ix=latest.feet(bank.s,bank.u,K,64)
            s,u,k=latest.refine(w,X,bank.s[ix],bank.u[ix],10);current.local.append_stations(g,s,u)
            geo=g.values(X);geo["balls"]=g.balls()
            okay=max(pk,float(max(k)),geo["focal"])<.9997 and max(geo["balls"])<1 and geo["centered_diameter"]<10.0996
            trials.append(dict(alpha=alpha,ok=bool(okay),held=gain,train=train,metric=t1["log_peak"],boundary=ht["log_peak"],area=ah["norm"],geometry=geo))
            if okay:
                x,q,h=X,Q,HH;bank.F=Z;bank.add(w,x,s,u)
                break
        history.append(dict(iteration=it,prediction=pred,accepted=bool(okay),trials=trials))
        print("FULL HARMONIC AREA AND FULL REGISTERED THICK WORLD",json.dumps(history[-1],separators=(",",":")),flush=True)
        if not okay:break
    del d,v,b,bh,m,mh
    ma=CompleteDisk(w,H.rad,77,150).evaluate(x)
    result=current.Evaluator(w,H,reg,q0,q1,shear,143,236,False).evaluate(x,q,h)
    bd=prior.BoundaryEnergy(w,H.rad,77,150,8).eval(x)
    geo=current.short.Geometry(w,sh,317);s,u,k=bank.top(92);s,u,k=latest.refine(w,x,s,u,13);current.local.append_stations(geo,s,u)
    gs=geo.values(x);gs["balls"]=geo.balls()
    report=dict(parent=48349407988,initial=start,final=result,final_area=ma,final_boundary=bd,geometry=gs,
                refined_peak=float(max(k)),full_chart_shear_lower=shear.directed_lower(q),target_K=H.curvature(h)[0],
                adjoint_FD_error=float(audit),history=history,runtime=time.perf_counter()-started)
    n0=w.prior.prior.n;n1=w.prior.n
    data.update(world=x[:n0],quintic_world=x[n0:n1],latest_curvature_coefficients=x[n1:],second_pair_disk_shears=q,target=h)
    np.savez_compressed(OUT+".npz",**data)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False))
    print("COMPLETE ACTUAL CAP HARMONIC DISK MOMENTS",json.dumps(report,separators=(",",":"),allow_nan=False),flush=True)
if __name__=="__main__":main()
