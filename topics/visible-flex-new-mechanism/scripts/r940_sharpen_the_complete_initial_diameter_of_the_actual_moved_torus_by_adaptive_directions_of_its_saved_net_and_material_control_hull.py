"""Continuous initial diameter using the original intrinsic cover and the actual aggregate displacement controls."""
from fractions import Fraction as Q
from pathlib import Path
import json,subprocess
import numpy as np
import r940_bound_the_diameter_of_the_updated_torus_from_the_joint_directional_widths_of_its_true_intrinsic_net_and_material_control_hull as previous
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as material

def main():
    en=json.loads(material.unique("entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json").read_text())
    source=np.load(material.unique("directed-initial-position-normal-and-material-grid.npz"))
    st=source["integer_stations"];den=int(source["coordinate_denominator"])
    ell=Q(*map(int,source["net_radius"]));curv=Q(int(source["curvature_upper"]))
    if not en["complete"] or en["leaves"]!=len(st) or int(source["unresolved"]) or den!=10**8:raise ValueError("unverified intrinsic net")
    if ell!=Q(en["cover_radius"]) or curv!=Q(en["global_curvature_upper"]):raise ValueError("changed covering constants")
    np.ascontiguousarray(st[:,5:11],dtype="<i8").tofile("width-initial-net-boxes.bin")
    old=np.load(material.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz"))
    rr=json.loads(material.unique("post-interval-contact-torus-continuation.json").read_text())
    reg=np.load(material.unique("post-interval-contact-torus-continuation.npz"))
    if rr["parent"]!=48216376570 or not rr["complete"] or len(reg["extra_world_layers"])!=3:raise ValueError("wrong field")
    C=np.vectorize(material.exact,otypes=[object])(old["reduced_controls"][0])+np.vectorize(material.exact,otypes=[object])(old["complete_controls"][0])
    for j in range(4):
        if j:C+=np.vectorize(material.exact,otypes=[object])(reg["extra_world_layers"][j-1,0])
        boxes=[]
        for row in C:
            a=[]
            for x in row:
                q=x*den;a.extend([q.numerator//q.denominator,-((-q.numerator)//q.denominator)])
            boxes.append(a)
        np.asarray(boxes,dtype="<i8").tofile("control-hull-at-initial-step-"+str(j)+".bin")
    code=previous.CPP[:previous.CPP.index("int main(int argc")]+Path(__file__).with_suffix(".cpp").read_text()
    Path("adaptive-initial-width.cpp").write_text("#include <cmath>\n"+code)
    subprocess.run(["g++","-std=c++17","-O3","adaptive-initial-width.cpp","-o","adaptive-initial-width"],check=True)
    run=subprocess.run(["./adaptive-initial-width","250","16","4"],check=True,capture_output=True,text=True)
    records=[]
    for l in run.stdout.splitlines():
        j,n,leaves,depth,diam0,diam1,lower=map(int,l.split())
        if j!=len(records) or n!=4*(n-leaves)+12:raise ArithmeticError("adaptive cover does not close")
        upper=Q(diam1,den)+curv*ell**2
        records.append(dict(stage=j,direction_cells=n,terminal_leaves=leaves,largest_direction_denominator=depth,
            outer_finite_minkowski_diameter=[str(Q(diam0,den)),str(Q(diam1,den))],intrinsic_support_remainder=str(curv*ell**2),
            actual_initial_diameter_lower=str(Q(lower,den)),actual_initial_diameter_upper=str(upper),
            full_enclosure_display=[lower/den,float(upper)]))
    if len(records)!=4:raise ValueError("missing accepted update")
    Path("continuous-initial-diameters-from-the-adaptive-normal-directions.json").write_text(json.dumps(records,indent=2))
    print("RESULT "+json.dumps([dict(stage=v["stage"],directions=v["direction_cells"],diameter=v["full_enclosure_display"]) for v in records]),flush=True)


if __name__=="__main__":
    main()
