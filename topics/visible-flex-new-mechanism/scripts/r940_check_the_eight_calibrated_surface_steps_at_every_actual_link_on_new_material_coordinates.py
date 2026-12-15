"""Transfer the same eight real spatial fields to a disjoint full-time validation grid."""
from pathlib import Path
import argparse
import json
import numpy as np
from r940_continue_a_whole_material_sphere_from_its_physical_middle_and_its_exchanged_ends_in_world_cardinal_fields import rows
from r940_update_the_real_calibrated_time_slices_with_all_tangent_directions_and_both_signed_curvature_rows import Sphere,measured


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--controls",default="physical-common-amplitudes.npz")
    parser.add_argument("--output",default="independent-real-link-prices.json")
    args=parser.parse_args()
    old=np.load("actual-calibrated-time-slices.npz",allow_pickle=False)
    M0=old["registered"][-1].reshape(6,3,-1)
    co=np.load(args.controls,allow_pickle=False)
    h=float(co["step"]);n=int(np.ceil(abs(M0[0]).max()/h))+4
    active=[np.unique(rows(M0,c,h,n)[0].indices) for c in range(3)]
    sep=np.r_[0,np.cumsum([len(z) for z in active])]
    assert sep[-1]==co["world"].shape[1]
    knots=co["knots"]
    result=[]
    for file in sorted(Path(".").glob("real-link-slices-*.npz")):
        z=np.load(file,allow_pickle=False);r,p=z["radius"],z["angle"]
        mid=z["fixed_middle"];M=mid.reshape(6,3,-1);times=z["time"]
        tab=z["registered"]
        ex=mid[:,[1,0,2],:,::-1]*np.array([1,1,-1,1,-1,1])[:,None,None,None]
        s=Sphere(np.stack([mid,mid,ex]),r,p,h)
        B=[rows(M,k,h,n) for k in range(3)]
        d=np.array([[[b[j][:,a]@c[sep[k]:sep[k+1]] for k,(b,a) in enumerate(zip(B,active))]
                        for j in range(6)] for c in co["world"]])
        assert np.max(abs(d[-1]))==0.
        weights=np.array([np.interp(times,knots,x) for x in np.eye(len(knots))]).T
        ia,ib=np.indices((len(r),len(p)));mask=((ia+2*ib)%5!=2).ravel()
        for t,Y,tau in zip(times,tab,weights):
            raw=Y.reshape(6,3,-1);actual=raw+np.einsum("i,ikvl->kvl",tau,d)
            base=measured(s,raw,mask);final=measured(s,actual,mask)
            result.append(dict(t=float(t),base=base,real=final))
    assert set(np.arange(143)/2).issubset({z["t"] for z in result})
    result.sort(key=lambda x:x["t"])
    for name in ("base","real"):
        i=max(range(len(result)),key=lambda j:result[j][name]["maxppm"])
        print("INDEPENDENT_FULL_LINK_PEAK",name,result[i]["t"],result[i][name],flush=True)
    print("INDEPENDENT_GEOMETRY",max(z["real"]["focus"] for z in result),
          min(z["real"]["flow_margin"] for z in result),flush=True)
    Path(args.output).write_text(json.dumps(result,indent=2))

if __name__=="__main__":
    main()
