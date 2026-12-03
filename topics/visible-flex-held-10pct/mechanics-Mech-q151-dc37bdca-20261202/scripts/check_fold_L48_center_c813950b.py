"""Exercise the next-space center loader with a manufactured finite positive fold, without a shell solve."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import tempfile
import zipfile

import numpy as np

from prepare_fold_L48_center_c813950b import CFG,GRID,SOURCE,digest,direction,load_parent,member


def encoded(data):
    return (json.dumps(data,allow_nan=False)+"\n").encode()


def run():
    cfg=json.loads(CFG.read_bytes())
    refs={}
    rows=[]
    c0,h0=6.,.025
    C,H=c0+1e-7,h0+1e-7
    cb,hb=(5.5,6.5),(.02,.03)
    mesh=dict(n_meridian=24,n_angular=32,family_order=24,frame="polar_caps",gauge_n_angle=1024,control_n_angle=1024)
    seed=dict(source_commit=SOURCE,run_id="47002812090",size="H150",level="P-F24-L24x32",mesh=mesh,input_sha256={})
    refs["seed_from_A.json"]=encoded(seed)
    hs=hashlib.sha256(refs["seed_from_A.json"]).hexdigest()
    def point(c,h):
        i=len(rows)
        # All arrays are manufactured marker vectors. They are never evaluated as physical configurations.
        x=np.zeros(2254);x[0]=i+1
        buf=io.BytesIO();np.save(buf,x,allow_pickle=False)
        name=f"section_{i:03d}.npy";refs[name]=buf.getvalue()
        st=dict(file=name,sha256=hashlib.sha256(refs[name]).hexdigest(),coefficients=2254)
        u,v=c-c0,h-h0
        z=dict(C_mm=c,h_mm=h,U_J=.01+(u**3/3+u*v)/1000,Um_J=.003,Ub_J=.007+(u**3/3+u*v)/1000,
            force_N=u*u+v,k_N_per_mm=2*u,projected_residual=1e-10,native_stationarity_pass=True,energy_and_tangent="original_span",
            native_reference_audit=dict(dual=1e-10,state_sha256=st["sha256"]),native_tolerance=cfg["stationarity_tolerance"]*min(1.,(h/.03)**1.5),
            section_inertia=dict(full_inertia_checked=True,near_zero=0,negative=0,positive=2246),
            native_tangent_state_sha256=st["sha256"],native_tangent_sha256="manufactured",native_quadrature_identity=GRID,
            native_tangent_quadrature_identity=GRID,state=st)
        rows.append(z)
        return z
    center=point(C,H)
    for f in (cfg["fd_fraction_of_window"],cfg["fd_fraction_of_window"]*.5):
        dc,dh=(cb[1]-cb[0])*f,(hb[1]-hb[0])*f
        for c,h in ((C-dc,H),(C+dc,H),(C,H-dh),(C,H+dh)):
            point(c,h)
    thin=h0-.0001
    pair=[point(c0+s*np.sqrt(h0-thin),thin) for s in (-1.,1.)]
    def alias(r,tag):
        obj=dict(r);old=r["state"]
        filename=tag+".npy"
        refs[filename]=refs[old["file"]]
        obj["state"]=dict(old,file=filename)
        return obj
    signature="polar_caps/cap1024/ring1024"
    bundle=dict(source=SOURCE,run=seed["run_id"],seed_sha256=hs,alpha_deg=90,size="H150",
                control_signature=signature,native_quadrature={},sections=rows)
    event=dict(provenance=dict(source_commit=SOURCE,run_id=seed["run_id"],seed_receipt_sha256=hs,control_signature=signature),
               alpha_deg=90,size="H150",direction="from_A",frame="polar_caps",native_quadrature={},requested_h_bracket_mm=hb,
               requested_C_bracket_mm=cb,parameters_sha256=digest(CFG),conditioned_evaluations=rows,verified_pair=[alias(r,"pair"+str(i)) for i,r in enumerate(pair)],
               larger_C_root_is_minimum=True,pair_disappears_as_h_increases=True,large_lobe_connection={"passed":True},
               double_root_side_probe_h_mm=thin,opposite_probe_h_mm=h0+.0001,status="mesh_local_radial_fold",
               recovery_window={"href_mm":.03},**alias(center,"critical"))
    refs["sections.json"]=encoded(bundle)
    refs["event.json"]=encoded(event)
    def archive(path,files):
        with zipfile.ZipFile(path,"w",compression=zipfile.ZIP_DEFLATED) as z:
            for name,value in files.items():
                z.writestr(("states/" if name.endswith(".npy") else "output/")+name,value)
    with tempfile.TemporaryDirectory() as td:
        path=Path(td)/"fixture.zip"
        archive(path,refs)
        p,x=load_parent(path,digest(path),1)
        assert set(x)=={"center","pair_saddle","pair_minimum"} and x["center"][0]==1.
        assert p["source_coordinate_diagnostics"]["physical_source_verified_pair_and_connection"]
        bad=[]
        def rejects(name,changes):
            archive(path,dict(refs,**changes))
            try:
                load_parent(path,digest(path),1)
            except ValueError:
                bad.append(name)
            else:
                raise AssertionError(name)
        rejects("wrong_event_state",{"critical.npy":refs["pair0.npy"]})
        changed=dict(event,large_lobe_connection={"passed":False})
        rejects("unconnected_large_lobe",{"event.json":encoded(changed)})
        wrong=dict(bundle,sections=[dict(r,native_tangent_quadrature_identity="other") for r in rows])
        rejects("different_positive_grid",{"sections.json":encoded(wrong)})
        weaker=dict(bundle,sections=[dict(r,native_tolerance=.001) for r in rows])
        rejects("relaxed_thin_dual",{"sections.json":encoded(weaker)})
        try:
            with zipfile.ZipFile(path) as z:member(z,"../event.json")
        except ValueError:
            bad.append("unsafe_member")
    J=np.array([[0.,1.],[2.,0.]])
    result=direction(6.,.025,1e-4,.02,1.,.01,.002,[J,J])
    b=result["two_directional_Jacobian_shifts"][1]
    assert abs(b["delta_C_mm"]+.01)<1e-15 and abs(b["delta_h_mm"]+.0001)<1e-15
    try:
        direction(6.,.025,0.,0.,1.,.01,.002,[np.zeros((2,2))]*2)
    except ArithmeticError:
        bad.append("singular_direction")
    assert len(bad)==6
    return dict(status="passed_manufactured_checks",archive_fields_verified=len(x),rejected=bad,
                local_delta_C_h_mm=[b["delta_C_mm"],b["delta_h_mm"]],
                scope="Manufactured coefficients and local equations. No physical field, next-space fold or critical thickness evaluated.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    a=parser.parse_args()
    out=run()
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out))
