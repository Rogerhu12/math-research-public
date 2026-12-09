"""Finish the independent grid and full-image checks of the saved support ray without repeating any old work-grid trial."""
from r940_price_true_northern_gauss_support_steps_on_the_quadratically_registered_fourth_gamma20_world_using_its_actual_closed_rim import Path,time,np,json,prepare,parent,edge,Added,Annular,TrueTable,Warp,Bank,Supports,Horizontal,OUT

def main():
    begin=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K)
    a,=Path("installed-wider").rglob("*.npz")
    with np.load(a) as z:
        w.C=Added(w.C,z["positive_radial_difference"],float(z["positive_half_width"]),1,0)
        sh=Added(sh,z["negative_radial_difference"],float(z["negative_half_width"]),-1,sh.S);inner=float(z["material_compression"])
    a,=Path("fourth").rglob("*.npz")
    with np.load(a) as z:
        F=parent.Physical(w,x,parent.Open(w.S),z["clamped_modes"]);F.weight=z["physical_weights"];c=z["radial_warp_controls"]
    a,=Path("returned-chart").rglob("*.npz");L=Annular(w.S)
    with np.load(a) as z:
        chart=z["correction"]
        if not np.array_equal(z["radial_centers_widths"],L.ch):raise ArithmeticError("wrong annular chart support")
    model=TrueTable(w,F,H,h,clk,K,reg,q0,q1,q,inner);warp=Warp(w,H,h,clk,K)
    f,=Path("north-return").rglob("*.npz");h,=Path("north-return").rglob("*.json");saved=json.loads(h.read_text())
    with np.load(f) as a:
        dz=a["attempted_ray"];sup=Supports(a["axes"],a["cuts"]);scale=float(a["chart_scale"])
    B=Bank(F,model,warp,c,chart,L,scale,*parent.grid(103,167));startprice=saved["initial"];peak=max(z[0] for z in startprice)
    base=B.price();assert max(abs(np.asarray(base)-startprice[1]))<3e-10
    actual=[]
    for row in reversed(saved["trials"]):
        alpha=row["alpha"];Y=Horizontal(F,sup,alpha*dz);new=B.price(Y);glob=max(row["work"][0],new[0])
        now=dict(alpha=alpha,previous_work=row["work"],new_held=new,global_peak=glob,global_peak_change=glob-peak,inverse_error=Y.max_inverse,minimum_measured_registration=Y.min_registry)
        actual.append(now)
    eligible=[v for v in actual if v["new_held"][1]<startprice[1][1]-1e-8 and v["new_held"][2]<1 and v["global_peak"]<peak+1.0e-6]
    pick=min(eligible,key=lambda e:(e["global_peak"],e["new_held"][1])) if eligible else min(actual,key=lambda e:e["global_peak"])
    # Always price the most promising true changed image's focal/diameter/both-ball data, even when the metric deteriorates.
    z=pick["alpha"]*dz;Y=Horizontal(F,sup,z);g=edge.two_geometry(Y,np.zeros(1),sh,jet)
    pick["geometry"]=g;ok=pick in eligible and g["cap"]["max_focal"]<1 and max(g["four_sampled_ball_ratios"])<1 and g["sampled_centered_diameter"]<10.09998
    data=dict(initial=startprice,trials=actual,selected_alpha=pick["alpha"],acceptable=bool(ok),parent=48412981147,selected_geometry=g,elapsed=time.perf_counter()-begin)
    np.savez_compressed("independent-true-support-world.npz",weights=z,axes=sup.axes,cuts=sup.cuts,material_scale=scale,passed=ok)
    Path("independent-true-support-world.json").write_text(json.dumps(data,separators=(",",":"),allow_nan=False));print("REAL HELD NORTH SUPPORT AND BOTH BALLS",json.dumps(data,separators=(",",":")),flush=True)
if __name__=="__main__":main()
