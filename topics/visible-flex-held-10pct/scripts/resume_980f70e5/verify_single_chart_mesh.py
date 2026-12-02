"""Read all five written ASCII PLYs and verify material correspondence, manifold topology and analytic-axis witnesses."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def read_ply(path):
    with path.open() as file:
        assert file.readline().strip()=="ply" and file.readline().strip()=="format ascii 1.0"
        props=[]
        for line in file:
            words=line.split()
            if words[:2]==["element","vertex"]:
                nv=int(words[2]);stage="vertices"
            if words[:2]==["element","face"]:
                nf=int(words[2]);stage="faces"
            if words[:1]==["property"] and stage=="vertices":
                props.append(words[-1])
            if words==["end_header"]:
                break
        assert props==["x","y","z","z_base","marker_z_offset","material_id","chart","material_radius_or_s","angular_index","marker_id","axis_id"]
        verts=np.loadtxt(file,max_rows=nv)
        face=np.loadtxt(file,dtype=int)
    assert verts.shape==(nv,11) and face.shape==(nf,4) and (face[:,0]==3).all()
    return verts,face[:,1:]


def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    rec=json.loads((a.out/"mesh.json").read_bytes());n=rec["material_angle_count"]
    readbacks=[];first=None
    for i,item in enumerate(rec["files"]):
        path=a.out/item["file"];assert sha(path)==item["sha256"] and path.stat().st_size==item["bytes"]<5_000_000
        v,f=read_ply(path);assert np.isfinite(v).all() and np.array_equal(v[:,2],v[:,3]+v[:,4])
        assert (v[:,5]==np.arange(len(v))).all() and f.min()==0 and f.max()==len(v)-1
        e=np.vstack((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]))
        edges,ii,cc=np.unique(np.sort(e,axis=1),axis=0,return_inverse=True,return_counts=True)
        assert (cc==2).all() and all(np.bincount(ii,e[:,0]<e[:,1])==1)
        euler=len(v)-len(edges)+len(f);assert euler==2
        if first is None:
            first=v.copy();faces=f
        assert np.array_equal(f,faces) and np.array_equal(v[:,4:],first[:,4:])
        fixed=v[:,9]>0;assert np.array_equal(first[fixed,:],v[fixed,:])
        for j,(_,x,y) in enumerate(rec["marker_material_positions"],1):
            a0=v[v[:,9]==j];assert len(a0)==1 and np.array_equal(a0[0,:2],[float(Fraction(x)),float(Fraction(y))])
            assert abs(a0[0,4])==float(Fraction(rec["marker_peak_height_exact"]))
        pts=np.stack([v[v[:,10]==k][0,:3] for k in (1,2,3,4)])
        ch=[np.linalg.norm(pts[0]-pts[2])/2,np.linalg.norm(pts[1]-pts[3])/2]
        readbacks.append(dict(sha256=item["sha256"],edges=len(edges),euler=euler,half_chords=ch))
    g=Fraction(rec["axis_gap_exact"]);measured=readbacks[0]["half_chords"][0]-readbacks[-1]["half_chords"][0]
    assert abs(float(g)-measured)<2e-15 and (first[first[:,6]==0,8]==np.arange(n)).all()
    out=dict(source=sha(Path(__file__)),mesh_receipt=sha(a.out/"mesh.json"),time_receipt=sha(a.out/"time.json"),readbacks=readbacks,
             maximum_mesh_bytes=max(r["bytes"] for r in rec["files"]),end_axis_gap_binary=measured,exact_gap=str(g),
             scope="Independent readback of the emitted material mesh. The fixed markers' signed local height is a separate PLY column; finite triangles only sample their exact C3 functions.")
    (a.out/"mesh-readback.json").write_text(json.dumps(out,indent=2)+"\n")


if __name__=="__main__":
    main()
