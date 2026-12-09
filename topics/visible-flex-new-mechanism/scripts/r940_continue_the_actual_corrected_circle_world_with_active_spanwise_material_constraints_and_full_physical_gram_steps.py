"""Continue the amended single circle and full cap with genuine derivative-feasible material controls."""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
from scipy.optimize import linprog
import r940_attach_the_new_exact_intrinsically_rotational_circle_data_to_both_sides_of_the_actual_seventy_fifth_gamma20_world as edge
current=edge.fit.current;latest=edge.fit.latest
OUT="actual-gamma20-active-joint-steps-after-the-corrected-circle"
def physical_columns(w,H,x,q0,q1,q,h,reg,shear):
    # Make independent clamped coordinate directions, priced at the actual parent.
    # Existing five integrated fields remain explicit columns and retain their coefficients.
    from scipy.linalg import qr
    f=current.Evaluator(w,H,reg,q0,q1,shear,55,92,False);f.evaluate(x,q,h)
    P,HH,evalues=edge.fit.rotate_to_cartesian(f);L=np.linalg.cholesky(HH);I=np.linalg.inv(L)
    wp=I@P;A,V=np.linalg.eigh(wp@wp.swapaxes(1,2));v=I.swapaxes(1,2)@V
    price=np.abs(np.log(A)).max(axis=1)
    mask=(f.w.S*(1-f.r)>edge.WIDTH*1.06)&(f.w.S*(1-np.sqrt(f.data[3]))>edge.WIDTH*1.06)
    keep=np.flatnonzero(mask)
    high=keep[np.argsort(price[keep])[-650:]]
    ids=np.unique(np.r_[keep[::8],high])
    a=f.u[ids];r=f.r[ids];X=r*np.cos(a);Y=r*np.sin(a)
    qs=w.qs;parts=[];norms=[]
    for ax in range(3):
        F=qs.fields(X,Y,ax)
        fields=np.stack((F[1],F[2]),axis=1)
        dv=np.einsum("nkd,nkj->ndj",v[ids],fields,optimize=True)
        pe=np.einsum("nkd,nk->nd",v[ids],P[ids,:,ax],optimize=True)
        dl=2*dv*(pe/A[ids])[:,:,None]
        norm=np.maximum(.13,np.sqrt(np.mean(F[3]**2+2*F[4]**2+F[5]**2,axis=0)))
        parts.append((dl/norm).reshape(-1,qs.k**2));norms.extend(norm)
    table=np.column_stack(parts);names=np.arange(table.shape[1]);norms=np.asarray(norms)
    # The seed geometry is exact at zero amplitudes. The requested per-mode index/scale
    # records how the chosen subspace sits in the full Cartesian quintic lattice.
    _,R,piv=qr(table,mode="economic",pivoting=True,check_finite=False)
    sigma=np.abs(np.diag(R));ids=piv[:min(54,np.count_nonzero(sigma>sigma[0]*1e-8))]
    new=np.zeros((len(ids),3,qs.k,qs.k))
    for j,k in enumerate(ids):
        ax,ind=divmod(int(k),qs.k**2);ii,jj=divmod(ind,qs.k);new[j,ax,ii,jj]=1/norms[k]
    z=np.concatenate((w.z,new));ww=edge.fit.ActualWorld(w.prior,z);ww.C=w.C
    return ww,np.r_[x,np.zeros(len(ids))],dict(selected=ids.tolist(),normalizers=norms[ids].tolist(),pivot_magnitudes=sigma[:len(ids)].tolist(),candidates=len(names)),z

def direction(d,v,g,x,q,h,bounds,learned):
    d.evaluate(x,q,h,True);v.evaluate(x,q,h)
    ex=v.subset(current.active_held(v));ex.evaluate(x,q,h,True)
    X,Q,T=[],[],[];cost=[]
    # The amended comparison tensor is precisely the old tensor off the thin replacement collar.
    # Work rows there are exact derivatives. Full finite evaluations retain all collar material sites.
    for obj in (d,ex):
        P,C,D,z,*_=obj.data
        mask=(obj.w.S*(1-obj.r)>edge.WIDTH*1.05)&(obj.w.S*(1-np.sqrt(z))>edge.WIDTH*1.05)
        ob=obj.subset(np.flatnonzero(mask));ob.evaluate(x,q,h,True)
        a,j,k,l=ob.rows();cost.append(a);X.append(j);Q.append(k);T.append(l)
    a=np.concatenate(cost);row=np.c_[np.vstack(X),np.vstack(Q),np.vstack(T)]
    k=len(x);mc=len(q);mt=len(h);N=k+mc+mt
    lim=np.r_[np.full(g.W.base.n,.013),np.full(k-g.W.base.n-learned,.032),np.full(learned,.8),np.full(mc,.016),np.full(mt,.08)]
    one=np.ones(len(a));A=[np.c_[row,-one],np.c_[-row,-one]];rhs=[-a,a]
    _,K,Kb=d.target.curvature(h);A.append(np.c_[np.zeros((len(K),k+mc)),K,np.zeros(len(K))]);rhs.append(Kb)
    g.values(x);G,Gb=g.linear();A.append(np.c_[G,np.zeros((len(G),mc+mt+1))]);rhs.append(Gb)
    floor=min(.10,min(bounds.numerical(q))-.001)
    R,b=bounds.rows_at(q,.016,floor)
    if len(R):
        A.append(np.c_[np.zeros((len(R),k)),R,np.zeros((len(R),mt+1))]);rhs.append(b)
    A=np.vstack(A);rhs=np.concatenate(rhs)
    lims=list(zip(-lim,lim))+[(0,None)];z=linprog(np.r_[np.zeros(N),1.],A_ub=A,b_ub=rhs,bounds=lims,method="highs")
    if not z.success:return None,z.message
    cap=z.x[-1]+min(.0002,max(.00002,.013*(max(abs(a))-z.x[-1])))
    L=np.vstack((np.c_[A[:,:-1],np.zeros(len(A))],np.c_[np.eye(N),-lim],np.c_[-np.eye(N),-lim]))
    y=linprog(np.r_[np.zeros(N),1.],A_ub=L,b_ub=np.r_[rhs-A[:,-1]*cap,np.zeros(2*N)],
              bounds=lims[:-1]+[(0,1.00001)],method="highs")
    zz=y.x if y.success else z.x
    return (zz[:k],zz[k:k+mc],zz[k+mc:-1],float(z.x[-1]),len(R)),z.message

def main():
    start=time.perf_counter();w,H,x,q0,q1,q,h,reg=edge.restore();sh,cfg=edge.sleeve()
    [f]=list(Path("directed-circle").rglob("actual-complete-intrinsically-rotational-corrected-rim.json"));rp=json.loads(f.read_text())
    K=Fraction(rp["gauss_rational"]);curve=edge.actual_rim();clock=edge.Clock(curve);jet=edge.exact.Edge(curve,K)
    shnew=edge.Corrected(sh,jet,sh.S);shnew.metric_cfg=cfg;jet.clock=clock;w.C=edge.Corrected(w.C,jet)
    # Only the original Geometry's old shoulder bank is used for proposal rows.
    # Independent finite acceptance below adds both sides of the revised physical interface.
    _,old_sh,_,_,_,_,_,_,_,_=edge.fit.restore()
    shear=edge.fit.prior.parent.Shears();coef=edge.certificate.Coefficients(shear)
    w,x,selected,all_controls=physical_columns(w,H,x,q0,q1,q,h,reg,shear)
    d=current.Evaluator(w,H,reg,q0,q1,shear,61,110,True)
    v=current.Evaluator(w,H,reg,q0,q1,shear,97,170,False)
    g=current.short.Geometry(w,old_sh,317);bank=latest.Bank(w,x);edge.fit.physical.radial_bank(bank,w,x);edge.fit.whole_axes(bank,w,x)
    initial=edge.gram_price(v,x,q,h,clock,K);base=edge.gram_price(d,x,q,h,clock,K)
    history=[];learned=len(w.z);startx=x.copy();startq=q.copy();starth=h.copy()
    print("JOINT CORRECTED RIM START",initial,coef.numerical(q),flush=True)
    for it in range(12):
        y,status=direction(d,v,g,x,q,h,coef,learned)
        if y is None:history.append(dict(status=status,accepted=False));break
        dx,dq,dt,pred,rows=y;Y=bank.delta(w,dx);ok=False;trials=[]
        for j in range(13):
            a=2.**-j;X=x+a*dx;Q=q+a*dq;T=h+a*dt
            case=dict(a=a,old_absolute_control=shear.positive(Q),actual_span_lower=coef.numerical(Q))
            if min(case["actual_span_lower"])<min(.095,min(coef.numerical(q))-.0001):case["reject"]="global shear";trials.append(case);continue
            try:vv=edge.gram_price(v,X,Q,T,clock,K);dd=edge.gram_price(d,X,Q,T,clock,K)
            except (ValueError,np.linalg.LinAlgError) as ex:case["reject"]=str(ex);trials.append(case);continue
            case["held"]=vv["max_abs_log"];case["work"]=dd["max_abs_log"]
            if case["held"]>=initial["max_abs_log"]-2.e-7 or case["work"]>=base["max_abs_log"]-2.e-7:
                case["reject"]="full registered spectrum";trials.append(case);continue
            tk=edge.target_curvature(H,T,w.S,clock,K)
            if max(abs(tk["sampled_min_K"]),abs(tk["sampled_max_K"]))>=.98/1.01**2:
                case["reject"]="true amended radial curvature";trials.append(case);continue
            F=bank.F+a*Y;ks=latest.pointscore(F);peak=float(ks.max());diam=float(2*max(np.linalg.norm(F[:,0],axis=1)))
            case.update(peak=peak,centered=diam)
            if peak>=.99965 or diam>=10.0999:case["reject"]="physical bank";trials.append(case);continue
            ids=latest.feet(bank.s,bank.u,ks,76);ss,uu,k=latest.refine(w,X,bank.s[ids],bank.u[ids],12)
            current.local.append_stations(g,ss,uu);geo=g.values(X);geo["balls"]=g.balls();case["old_far_bank"]=geo
            if max(max(k),geo["focal"])>=.99965 or geo["centered_diameter"]>=10.0999 or max(geo["balls"])>=1:
                case["reject"]="true focal or broad rolling bank";trials.append(case);continue
            full=edge.two_geometry(w,X,shnew,jet)
            case["new_full_seam_and_far"]=full
            if max(full["cap"]["max_focal"],full["negative"]["max_focal"],max(full["four_sampled_ball_ratios"]))>=.99995 or full["sampled_centered_diameter"]>=10.09995:
                case["reject"]="complete corrected seam or reflected carrier";trials.append(case);continue
            x,q,h=X,Q,T;initial=vv;base=dd;bank.F=F;bank.add(w,x,ss,uu);ok=True;case["accepted"]=True;trials.append(case);break
        history.append(dict(step=it,status=status,accepted=ok,predicted=pred,full_shear_rows=rows,trials=trials))
        print("NEW TENSOR STEP ON THE PHYSICAL CORRECTED CAP",json.dumps(history[-1],separators=(",",":")),flush=True)
        if not ok:break
    final=current.Evaluator(w,H,reg,q0,q1,shear,151,252,False);metric=edge.gram_price(final,x,q,h,clock,K)
    geometry=edge.two_geometry(w,x,shnew,jet)
    result=dict(physical_selection=selected,metric=metric,geometry=geometry,radial=edge.target_curvature(H,h,w.S,clock,K),directed_two_shear_factors=coef.directed(q),history=history,
        world_difference=float(np.linalg.norm(x-startx)),chart_difference=float(np.linalg.norm(q-startq)),target_difference=float(np.linalg.norm(h-starth)),
        seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",actual_clamped_quintic_fields=all_controls,full_physical_coefficients=x,material=q,radial=h,old75_reference=np.array(48355993188),
       exact_rim_kg=np.array(str(edge.exact.KG)),exact_rim_K=np.array(str(K)),two_sided_width=np.array(edge.WIDTH))
    Path(OUT+".json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False))
    print("CURRENT WORLD WITH THE EXACT PERIODIC CIRCLE AND UNRELAXED PHYSICAL TARGET",json.dumps(result,separators=(",",":")),flush=True)
if __name__=="__main__":main()
