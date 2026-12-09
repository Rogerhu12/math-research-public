from r940_recover_the_actual_corrected_cap_and_change_its_two_material_coordinates_across_the_outer_radial_spectral_peak import Path,json,time,np,edge,Annular,Proof,Table,stats,F
def main():
    t=time.perf_counter();w,H,x,q0,q1,q,h,reg=edge.restore();C=edge.actual_rim();clk=edge.Clock(C)
    [pf]=list(Path("actual-optimized").rglob("*.npz"));[pj]=list(Path("actual-optimized").rglob("*.json"))
    parent=json.loads(pj.read_text())
    with np.load(pf) as z:
        controls=z["actual_clamped_quintic_fields"];x=z["full_physical_coefficients"];q=z["material"];h=z["radial"];K=F(str(z["exact_rim_K"]))
    w=edge.fit.ActualWorld(w.prior,controls);w.C=edge.Corrected(w.C,edge.exact.Edge(C,K));shear=edge.fit.prior.parent.Shears()
    L=Annular(w.S);P=Proof(L);Z=np.zeros(L.size);lim=np.r_[np.full(L.nr,.0075),np.full(L.nt,.024)]
    def tab(n,m):return Table(w,H,reg,q0,q1,shear,x,q,h,clk,K,L,n,m)
    f,=Path("returned-chart").rglob("*.npz")
    with np.load(f) as z:
        if str(z["parent_world"])!=pf.name or not np.array_equal(z["radial_centers_widths"],L.ch):raise ArithmeticError("material configuration or parent mismatch")
        Z=z["correction"]
    if not np.any(Z):raise ArithmeticError("expected four saved material updates")
    I=tab(157,258);L0=I.evaluate(np.zeros_like(Z))[0];L1=I.evaluate(Z)[0]
    result=dict(parent_chart_run=48381081595,physical_parent=48368042985,accepted=4,initial=stats(L0,I),end=stats(L1,I),global_material_factor_lower=P.directed(Z),physical_geometry=parent["geometry"],elapsed=time.perf_counter()-t)
    Path("four-recovered-true-annular-steps-audit.json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False))
    print("FOUR SAVED CHART UPDATES AND WHOLE DISK",json.dumps(result,separators=(",",":")),flush=True)
if __name__=="__main__":main()
