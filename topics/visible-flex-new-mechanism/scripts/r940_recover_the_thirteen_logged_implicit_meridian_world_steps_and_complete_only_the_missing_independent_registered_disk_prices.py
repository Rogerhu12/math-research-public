"""Recover only lost coefficients from the thirteen logged accepted directions and check each original physical price."""
from r940_repair_the_true_focal_and_signed_ball_extrema_of_the_returned_common_meridian_cap_while_retaining_all_angular_endpoint_equations import *
OUT="restored-thirteen-step-implicit-meridian-world-with-the-missing-independent-prices"
PAID=[[1,1.0956973498599785,10.073431459631745,0.20364826920303902,0.1815057767910706],[0,1.0671502144358997,10.098865261180169,0.2057392933521504,0.1959599589375024],[1,1.0654083792668871,10.09891617121784,0.2071791207436426,0.2137114843252642],[1,1.0651017171899488,10.099272010203423,0.22222697469527236,0.20848615992160013],[1,1.064753110590144,10.099428440927054,0.21969506973225753,0.22134461902217317],[1,1.0641555350734444,10.099598671521592,0.21816507565127266,0.21575791939249545],[2,1.0641364998948868,10.099526871357439,0.22101623101371223,0.21835339600823045],[2,1.0641083739939343,10.099549336185344,0.22560343708940822,0.2199911681969936],[3,1.0640940491243425,10.099576177574288,0.22802526341552315,0.22310848404490113],[2,1.0640774811833609,10.09961621035665,0.23226504050621488,0.22668058437140992],[1,1.064069264108255,10.099442367082517,0.23852335713010195,0.2358511788507892],[1,1.06403257029696,10.099458808831198,0.24372881040825634,0.24307422802873313],[3,1.064021781725125,10.099438770184861,0.24522819486459238,0.2446473500510482]]
def run():
    st=time.perf_counter();w,x,H,q0,q1,q,h,rs,pa,clk,K,sh,jet=prepare();K=float(K);curve=edge.actual_rim();[f]=Path("installed-wider").rglob("*.npz")
    with np.load(f) as zz:
        sh=Added(sh,zz["negative_radial_difference"],float(zz["negative_half_width"]),-1,sh.S);w.C=Added(w.C,zz["positive_radial_difference"],float(zz["positive_half_width"]),1,0);inner=float(zz["material_compression"])
    [f]=Path("seventh-meridian").rglob("*.npz")
    with np.load(f) as zz:old=zz["actual_world_weights"];setting=zz["setting"]
    raw=core.collar(curve,clk,K)
    def problem(m,nr,n):
        tr=reg.trace(w,x,rs,q0,q1,q,clk,inner,m,nr);X=reg.base(tr,raw,clk,setting,n);return Returning(X,old,sh,clk,K)
    model=problem(112,194,96);z=np.zeros(model.n);init,bc=model.report(z,True,True);hist=[]
    for it,paid in enumerate(PAID):
        state,parts=model.rows(z);f,J=parts["focal"];b,G=parts["balls"];sval,D=parts["shape"];diam,Y=parts["diam"]
        present=max(abs(f).max(),b.max());old_s=max(state["pointwise_cross"],state["angular_squared_spread"]);lim=max(.245,old_s+.012) if present>1.001 else max(.18,old_s)
        Gm=[np.c_[J,-np.ones(len(f))],np.c_[-J,-np.ones(len(f))],np.c_[G,-np.ones(len(b))],np.c_[D,np.zeros(len(sval))],np.c_[-D,np.zeros(len(sval))],np.c_[Y,np.zeros(len(diam))]];bounds=np.r_[-f,f,-b,lim-sval,lim+sval,10.0999-diam]
        m=linprog(np.r_[np.zeros(model.n),1],A_ub=np.vstack(Gm),b_ub=bounds,bounds=[(-.02,.02)]*(model.n-2)+[(-.025,.025),(-.032,.032),(0,None)],method="highs")
        if not m.success:hist.append(dict(message=m.message));break
        dz=m.x[:-1];ok=False;trials=[]
        z=z+2.**-int(paid[0])*dz
        current,_=model.report(z,True);found=[max(current["focal"],current["active_ball"]),current["diameter"],current["pointwise_cross"],current["angular_squared_spread"]]
        miss=float(max(abs(np.array(found)-paid[1:])))
        if miss>2e-8:raise ArithmeticError(("replay checksum",it,paid,found))
        hist.append(dict(saved_alpha=2.**-int(paid[0]),actual=found,maximum_original_difference=miss));np.savez_compressed(OUT+".npz",actual_weights=z,original_seven=old,setting=setting)
        print("RESTORED REAL WORLD STEP",it+1,hist[-1],flush=True)
    out={}
    for key,model in (("work",model),("independent",problem(224,371,206))):
        row,(l,W,P,a,T,Y,E,C,N,*_)=model.report(z,True,True);row["whole_reflected_ball"]=core.ball_price(l,Y,N,sh,clk);out[key]=row
        if key=="independent":np.savez_compressed(OUT+".npz",ell=l,world=Y,unit_meridian=T,actual_weights=z,original_seven=old,setting=setting)
    info=dict(initial=init,history=hist,final=out,seconds=time.perf_counter()-st);Path(OUT+".json").write_text(json.dumps(info,separators=(",",":"),allow_nan=False));print("ACTUAL CURVATURE AND BALLS AFTER IMPLICIT UNIT MERIDIAN REPAIR",json.dumps(info,separators=(",",":")),flush=True)
if __name__=="__main__":run()
