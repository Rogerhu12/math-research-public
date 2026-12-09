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
    center=np.array([.5650684931506849,6.072869480997843]);frames=[]
    def val(obj,t):
        e=obj.field(np.atleast_1d(t[0]),np.atleast_1d(t[1]))
        n=np.cross(e[:,1],e[:,2]);n/=np.linalg.norm(n,axis=1)[:,None];T=e[:,1:3];g=T@T.swapaxes(1,2);c=np.einsum("nfi,ni->nf",e[:,3:],n)
        II=np.stack((c[:,:2],c[:,1:]),axis=1);L=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(L@II@L.swapaxes(1,2))
        return float(1.01*abs(k).max()),n[0].tolist(),e[0]
    ss,nn,base=val(F,center)
    for alpha in [0.,.125,.25,.5,1.]:
        Y=Horizontal(F,sup,alpha*dz) if alpha else F;score,n,jet0=val(Y,center)
        frames.append(dict(alpha=alpha,ratio=score,normal=n,maximum_original_support_activation=float(np.max(sup.axes@np.array(nn)-sup.cuts)),pointwise_jet_change=float(abs(jet0-base).max())))
    more=[]
    for row in reversed(frames[1:-1]):
        if row["ratio"]<1:
            Y=Horizontal(F,sup,row["alpha"]*dz);price=edge.two_geometry(Y,np.zeros(1),sh,jet)
            more.append(dict(alpha=row['alpha'],geometry=price))
            if price['cap']['max_focal']<1 and max(price['four_sampled_ball_ratios'])<1 and price['sampled_centered_diameter']<10.09998:break
    data=dict(s_theta=center.tolist(),point=frames,untested_rays_passing_this_site=more)
    Path("actual-missing-focal-foot-of-the-northern-support.json").write_text(json.dumps(data,separators=(",",":"),allow_nan=False))
    print("ALL RETAINED FRACTIONS AT THE TRUE MISSING FOCAL FOOT",json.dumps(data,separators=(",",":")),flush=True)
if __name__=="__main__":main()
