"""Propagate a true strain along the analytic Hamiltonian for a verified positive time."""
from fractions import Fraction as F
from pathlib import Path
import json,sys,time
from flint import arb,ctx
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import read
Q=6553600
def exact(t):return F.from_float(float(t))
def ar(x):return arb(int(x.numerator))/int(x.denominator)
def norm(x):return sum(z*z for z in x).sqrt()
def up(x):
    t=int(float(x.upper())*10**6)+4
    assert ar(F(t,10**6))>=x
    return F(t,10**6)
def jet_bounds(x,range_r,co,C,R):
    x=list(map(ar,x));r=ar(range_r)
    g=co[1:4].copy();H=[[arb(0) for _ in range(3)] for _ in range(3)];j=4
    for i in range(3):
        for k in range(i,3):
            g[i]+=co[j]*x[k];g[k]+=co[j]*x[i]
            H[i][k]+=co[j];H[k][i]+=co[j];j+=1
    third=arb(0)
    for c,m,a in zip(co[10:],C,R):
        d=[x[i]-m[i] for i in range(3)];L=norm(d);Llo=L-r
        if Llo>=a:continue
        if not Llo>0:Llo=arb(0)
        mx=1-(Llo/a)**2
        if not mx>0:mx=mx.union(arb(0))
        Lhi=L+r
        third+=abs(c)*(240*mx**3*Lhi/a**4+480*mx**2*Lhi**3/a**6)
        z=1-(L/a)**2
        if z<=0:continue
        if not z>0:z=z.union(arb(0))
        q=-10*c*z**4/a**2;t=80*c*z**3/a**4
        for i in range(3):
            g[i]+=q*d[i];H[i][i]+=q
            for k in range(3):H[i][k]+=t*d[i]*d[k]
    M3=up(third);M2=up(norm([v for row in H for v in row])+ar(M3)*r)
    M1=up(norm(g)+ar(M2)*r)
    return M1,M2,M3
def rat(f):return [str(f.numerator),str(f.denominator)]
def main(cfg,out):
    begin=time.perf_counter();ctx.prec=140
    pt=read("patches.zip",cfg["patches"],"open-true-c4-sphere-patches-and-enclosed-hamiltonian-shear.npz")
    ft=read("fit.zip",cfg["fit"],"whole-smooth-cap-hamiltonian-coefficients.npz")
    sites=read("continuous.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    co=list(map(lambda x:ar(exact(x)),ft["co"]));C=[[ar(exact(y)) for y in v] for v in ft["centers"]];R=list(map(lambda x:ar(exact(x)),ft["radii"]))
    rows=[]
    for k,lower,unused in pt["certified_rate_row_lower_upper"]:
        k=int(k);s=F(int(lower),int(pt["rate_scale"]))
        if s<=0:continue
        site=int(pt["exact_free_index"][k]);n=[F(int(a),int(pt["normal_denominators"][k])) for a in pt["normal_numerators"][k]]
        x=[exact(y)+F(181,200)*v for y,v in zip(sites["exact_free"][site],n)]
        mn,mf,mh=[F(int(y),Q) for y in pt["three_distance_lower_q"][k]]
        raw_radius=min(F(1,1000),F(181,1140)*(min(mn,mf)-F(19,10)),(mh-F(445,1000))/2)
        assert raw_radius>F(1,10**7)
        # Inside raw_radius/4 the raw signed distance equals the explicit spherical distance.
        # The fixed smoothing stencil is much smaller than raw_radius/16.
        domain=raw_radius/8;M1,M2,M3=jet_bounds(x,domain,co,C,R)
        A=M2+F(6,5)*M1;LipB=2*(M3+F(18,5)*M2+14*M1)
        cost=LipB*M1+4*A*A
        tmax=min(F(1,1000),domain/(2*M1),s/cost)
        t=F((tmax*10**12).__floor__(),10**12)
        if t<=0:continue
        assert F(4,10**23)+M1*t<domain
        increase=s*t-cost*t*t/2;assert increase>0
        # exp(increase)>=1+increase. Two relative bounds around any SPD impose (1+e)/(1-e) >= that number.
        eps=increase/(2+increase)
        rows.append(dict(row=k,site=site,raw_radius=rat(raw_radius),world_ball=rat(domain),velocity_upper=rat(M1),
            hessian_upper=rat(M2),third_upper=rat(M3),gradient_transport_cost=rat(cost),initial_rate_lower=rat(s),
            true_time=rat(t),log_squared_stretch_lower=rat(increase),arbitrary_spd_error_lower=rat(eps),passes_ppm=bool(eps>F(1,10**6))))
    def err(row):return F(*map(int,row["arbitrary_spd_error_lower"]))
    assert rows
    win=max(rows,key=err);e=err(win);floor=(e*10**12).__floor__()
    file=out/"positive-time-hamiltonian-common-metric-obstructions-on-the-true-sphere.json";file.write_text(json.dumps(rows,separators=(",",":")))
    t=F(*map(int,win["true_time"]))
    r=dict(verified_positive_time_witnesses=len(rows),over_one_ppm=sum(r["passes_ppm"] for r in rows),
           actual_spd_relative_error_lower=floor/10**12,actual_time=float(t),exact_witness=win,
           meaning="Any SPD form at this actual material point must incur the stated relative error at one of the two true times. The bound uses the registered smooth level and its true Hamiltonian, independent of any nine-time numerical tangent integrator. It concerns this particular velocity, not other deformations of the same metric.",
           seconds=time.perf_counter()-begin)
    (out/"summary.json").write_text(json.dumps(r,indent=2));print("GENUINE_HAMILTONIAN_SPD_OBSTRUCTION",json.dumps(r),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
