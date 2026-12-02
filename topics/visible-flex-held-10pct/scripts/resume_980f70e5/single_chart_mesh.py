"""Export registered, material-labelled PLY meshes of the finite marked fixed-metric family."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial.polynomial import polyval, polyder
from smallcut_c2_representative import SharedJetQuintic
from tensor_interval_center import H
from physical_center_jet import center

SHOULDER = "c434b3847df3e85efb1a36351c296c80722e58f62e8da78f21e72754f36dce83"
CAP = "3fc5c41a5bb9053d5ccf4bb1ca44fcfd9b2568bbbc97904824042d966a7d614c"
JET = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
RIGHT = ([0,0,0,10,-15,6], [0,0,0,-4,7,-3], [0,0,0,.5,-1,.5])


def sha(file):
    with file.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def load(file):
    with np.load(file) as z:
        return {k:z[k] for k in z.files}


def dump(file, content):
    file.write_text(json.dumps(content, indent=2, allow_nan=False)+"\n")


def rotate(x, alpha):
    c,s=np.cos(alpha),np.sin(alpha)
    return np.stack((c*x[:,0]-s*x[:,1],s*x[:,0]+c*x[:,1],x[:,2]),axis=-1)


def trig(odd,even,theta,k):
    # Differentiate the sine/cosine basis without introducing a rounded phase shift.
    fo=np.outer(theta,odd);fe=np.outer(theta,even)
    return [(np.cos(fo),-np.sin(fo),-np.cos(fo),np.sin(fo))[k]*(odd**k),
            (np.sin(fo),np.cos(fo),-np.sin(fo),-np.cos(fo))[k]*(odd**k),
            (np.cos(fe),-np.sin(fe),-np.cos(fe),np.sin(fe))[k]*(even**k)]


def value(coeff, raw):
    m=raw[0].shape[1]
    return np.column_stack((raw[0]@coeff[:m],raw[1]@coeff[m:2*m],raw[2]@coeff[2*m:]))


class Field:
    def __init__(self,shoulder,cap,marked,phase):
        self.inputs={k:sha(v) for k,v in (("shoulder",shoulder),("cap",cap),("marked",marked),("phase",phase))}
        self.marked=json.loads(marked.read_bytes());phase_record=json.loads(phase.read_bytes())
        assert self.inputs["shoulder"]==self.marked["sources"]["shoulder"]==SHOULDER
        assert self.inputs["cap"]==self.marked["sources"]["cap"]==CAP
        assert self.inputs["phase"]==self.marked["sources"]["phase"] and self.marked["fixed_metric"]==phase_record["global_metric"]
        self.sh=load(shoulder);self.cap=load(cap)
        self.L=self.sh["knots"][-1];self.R=self.cap["knots"][-1];self.flat=self.cap["knots"][0]
        self.pole=self.cap["pole"].item();self.width=self.sh["lift_width"].item();self.warp=self.sh["chart_warp"].item()
        assert Q(self.warp)==Q(phase_record["warp_exact"]) and Q(self.L)==Q(phase_record["end_exact"])
        assert not self.sh["chart_Epp"] and self.sh["chart_E0"]==self.warp
        self.rs=Q(self.cap["rs"].item())
        assert self.rs==Q(self.sh["radius_jets"][1,0,-1]) and self.sh["radius_jets"][2,0,-1]==0
        end=self.cap["terminal_shoulder"];assert np.array_equal(end,self.sh["jets"][:,:,-1])
        self.fix=np.array([[float(Q(e)/self.rs**b-Q(v)) for e,v in zip(end[b],self.cap["jets"][b,:,-1])] for b in range(3)])
        self.reps={tag:SharedJetQuintic(source["knots"],source["jets"]) for tag,source in (("s",self.sh),("r",self.cap))}
        self.radial_cache={}

    def radial(self,tag,r):
        key=tag,float(r)
        if key in self.radial_cache:
            return self.radial_cache[key]
        data=self.sh if tag=="s" else self.cap
        cs=[self.reps[tag](np.array([r]),k)[:,0] for k in range(3)]
        if tag=="r" and r>data["knots"][-2]:
            l=data["knots"][-2];h=self.R-l;t=(r-l)/h
            for i,c in enumerate(cs):
                for b in range(3):
                    c+=self.fix[b]*h**(b-i)*polyval(t,polyder(RIGHT[b],i))
        self.radial_cache[key]=cs
        return cs

    def raw(self,tag,r,theta,want):
        data=self.sh if tag=="s" else self.cap
        angular=[trig(data["odd"],np.r_[0,data["even"]],theta,j) for j in range(3 if want else 1)]
        cs=self.radial(tag,r)
        keys=JET if want else JET[:1]
        out={(i,j):value(cs[i],angular[j]) for i,j in keys}
        if tag=="s" and r<self.width:
            targets=center(data["core_frequencies"],data["core_coefficients"],self.warp,theta)
            init=data["jets"][:,:,0]
            for i,j in keys:
                for b in range(3):
                    z=targets[j].copy() if b==0 else np.zeros((theta.size,3))
                    if b==1 and j==0:
                        z[:,2]=1
                    z-=value(init[b],angular[j])
                    weight=self.width**(b-i)*polyval(r/self.width,polyder(H[b],i))
                    out[i,j]+=weight*z
        return out

    def evaluate(self,tag,r,u,t,want=False):
        # s grows from the equator to the top rim. r grows from the upper pole to that same rim.
        alpha=t*np.pi/2
        q=u-alpha
        if tag=="r":
            if r<=self.flat:
                # This branch is exactly fixed for every time in material Cartesian coordinates.
                if want:
                    raise ValueError("Use the fixed Cartesian disk for pole derivatives")
                return np.stack((r*np.cos(u),r*np.sin(u),np.full_like(u,self.pole)),axis=1)[None]
            return np.array([rotate(p,alpha) for p in self.raw(tag,r,q,want).values()])
        v=np.clip(4*r/self.L-3,0.,1.);warp=self.warp
        e=warp*(1-v**3*(10-15*v+6*v*v))
        ep=-warp*30*v*v*(1-v)**2*4/self.L
        epp=-warp*60*v*(1-v)*(1-2*v)*(4/self.L)**2
        theta=q.copy()
        for _ in range(8):
            theta-=(theta-e*np.sin(2*theta)/2-q)/(1-e*np.cos(2*theta))
        assert np.max(abs(theta-e*np.sin(2*theta)/2-q))<4e-14
        X=self.raw(tag,r,theta,want)
        if not want:
            return rotate(X[0,0],alpha)[None]
        sn=np.sin(2*theta)[:,None];co=np.cos(2*theta)[:,None];den=1-e*co
        du=1/den;ds=ep*sn/2/den
        ptt=2*e*sn;pst=-ep*co
        duu=-ptt*du*du/den;dsu=-(pst+ptt*ds)*du/den
        dss=(epp*sn/2-2*pst*ds-ptt*ds*ds)/den
        y=[X[0,0],X[1,0]+X[0,1]*ds,X[0,1]*du,
           X[2,0]+2*X[1,1]*ds+X[0,2]*ds**2+X[0,1]*dss,
           (X[1,1]+X[0,2]*ds)*du+X[0,1]*dsu,
           X[0,2]*du**2+X[0,1]*duu]
        return np.array([rotate(p,alpha) for p in y])


def topology(rings,n):
    ids=1+np.arange(rings*n).reshape(rings,n);nx=np.roll(ids,-1,axis=1)
    vertices=rings*n+2;cap=np.zeros(n,dtype=int);south=np.full(n,vertices-1)
    faces=np.vstack([np.c_[cap,ids[0],nx[0]],np.stack([ids[:-1],ids[1:],nx[:-1]],-1).reshape(-1,3),
                     np.stack([nx[:-1],ids[1:],nx[1:]],-1).reshape(-1,3),np.c_[nx[-1],ids[-1],south]])
    edges=np.stack((faces,np.roll(faces,-1,axis=1)),-1).reshape(-1,2)
    uniq,inv,cnt=np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True,return_counts=True)
    assert (cnt==2).all() and (np.bincount(inv,edges[:,0]<edges[:,1])==1).all() and vertices-len(uniq)+len(faces)==2
    return faces


def mesh(field,out,segment_count=96):
    n=segment_count
    assert n%4==0
    angles=2*np.pi*np.arange(n)/n
    mark_r=float(Q(field.marked["material_marker_positions"][0][1]))
    radii=np.unique(np.r_[mark_r,field.flat,np.geomspace(2*field.flat,.016,9),np.linspace(.020,field.R,21)])
    shoulder=np.unique(np.r_[np.linspace(0,field.L,49),field.width,3*field.L/4])
    # One single rim row per hemisphere, emitted from the cap; the equator occurs once.
    upper=[(1,"r",r) for r in radii]+[(2,"s",v) for v in shoulder[-2:0:-1]]
    both=upper+[(0,"s",0.)]+[(-z,k,r) for z,k,r in upper[::-1]]
    faces=topology(len(both),n);nv=2+len(both)*n
    zone=np.r_[3,np.repeat([b[0] for b in both],n),-3].astype(int)
    radius=np.r_[0.,np.repeat([b[2] for b in both],n),0.]
    idx=np.r_[-1,np.tile(np.arange(n),len(both)),-1].astype(int)
    marker=np.zeros(nv,dtype=np.int8);marker[1]=1;marker[1+n//4]=2;marker[1+n//2]=3;marker[-1]=4
    mid=np.flatnonzero(zone==0)[0];axis=np.zeros(nv,dtype=np.int8)
    axis[mid+np.array([0,n//4,n//2,3*n//4])]=[1,2,3,4]
    heights=np.zeros(nv);b0=Q(field.marked["bump_height"])
    # Each time has the same local marker values, including all off-peak vertices of the small ring.
    for j,(pole,xc,yc) in enumerate(field.marked["material_marker_positions"]):
        rows=(zone==1) if pole=="north" else ((zone==-1)|(zone==-3))
        x=radius[rows]*np.cos(2*np.pi*idx[rows]/n);y=radius[rows]*np.sin(2*np.pi*idx[rows]/n)
        dist=(x-float(Q(xc)))**2+(y-float(Q(yc)))**2
        heights[rows]+=(1 if pole=="north" else -1)*float(b0)*np.maximum(0,1-dist/float(Q(field.marked["support_radius_squared"][j])))**4
    heights[marker>0]=np.where(marker[marker>0]==4,-1,1)*float(b0)
    grid=[];first=None;witness={}
    for i in range(5):
        t=i/4;position=[np.array([[0.,0.,field.pole]])]
        for z,k,r in both:
            v=field.evaluate(k,r,angles,t)[0]
            if z<0:v[:,2]*=-1
            position.append(v)
        position.append(np.array([[0.,0.,-field.pole]]));xyz=np.vstack(position)
        # Exact axes on fixed marked ring, independent of trigonometric libm rounding at quadrants.
        for j,(pole,xc,yc) in enumerate(field.marked["material_marker_positions"]):
            xyz[marker==j+1,:2]=[float(Q(xc)),float(Q(yc))]
        a,b,c=xyz[faces[:,0]],xyz[faces[:,1]],xyz[faces[:,2]]
        normal=np.cross(b-a,c-a);cross=np.einsum("ij,ij->i",a,normal)
        # In the tiny flat disk the ratio of two edge lengths can exceed 1e30.
        # Evaluate small determinants on the exact binary preview coordinates.
        for j in np.flatnonzero(cross < 1e-18):
            x,y,z=([Q(v) for v in w] for w in (a[j],b[j],c[j]))
            det=sum(x[k]*(y[(k+1)%3]*z[(k+2)%3]-y[(k+2)%3]*z[(k+1)%3]) for k in range(3))
            assert det>0
            cross[j]=float(det)
        assert cross.min()>0
        face_file=out/f"t-{i}-of-4.ply"
        with face_file.open("w",encoding="ascii",newline="\n") as fp:
            fp.write("ply\nformat ascii 1.0\ncomment material u=2*pi*angular_index/"+str(n)+"; t="+str(i)+"/4\n")
            fp.write("comment exact locally resolved z = z_base + marker_z_offset; standard viewer uses z\n")
            fp.write(f"element vertex {nv}\nproperty double x\nproperty double y\nproperty double z\nproperty double z_base\nproperty double marker_z_offset\nproperty uint material_id\nproperty char chart\nproperty double material_radius_or_s\nproperty short angular_index\nproperty uchar marker_id\nproperty uchar axis_id\n")
            fp.write(f"element face {len(faces)}\nproperty list uchar int vertex_indices\nend_header\n")
            for j,(x,y,base) in enumerate(xyz):
                fp.write(f"{x:.17g} {y:.17g} {base+heights[j]:.17g} {base:.17g} {heights[j]:.17g} {j} {zone[j]} {radius[j]:.17g} {idx[j]} {marker[j]} {axis[j]}\n")
            np.savetxt(fp,faces,fmt="3 %d %d %d")
        assert face_file.stat().st_size<5_000_000
        if first is None:first=xyz.copy()
        states=xyz[axis>0];gaps=[np.linalg.norm(states[0]-states[2])/2,np.linalg.norm(states[1]-states[3])/2]
        witness[str(i)]=dict(half_chords=gaps,positions=states.tolist())
        grid.append(dict(file=face_file.name,bytes=face_file.stat().st_size,sha256=sha(face_file),minimum_outward_triple=float(cross.min()),max_material_movement_before_rigid_fit=float(np.max(np.linalg.norm(xyz-first,axis=1)))))
    return dict(vertices=nv,triangles=len(faces),material_angle_count=n,meridian_rings=len(both),euler_characteristic=2,
                material_id_stable=True,all_edges_opposite_twice=True,files=grid,axis_samples=witness,
                axis_gap_exact=field.marked["material_axis_gap_exact"],marker_material_positions=field.marked["material_marker_positions"],
                marker_id_to_vertex={int(j):int(np.flatnonzero(marker==j)[0]) for j in (1,2,3,4)},marker_peak_height_exact=str(b0),
                marker_curvatures=field.marked["marker_curvatures"],marker_support_radius_squared=field.marked["support_radius_squared"],
                chart_key={"0":"equator","1":"north cap; r","2":"north shoulder; s","-1":"south cap; r","-2":"south shoulder; s","3":"north pole","-3":"south pole"})


def refinement(field,levels):
    # Fixed labels include non-grid angles and both sides of the center lift and outer warp.
    rings=[("s",r) for r in (0,field.width/3,field.width*.81,field.L*.37,field.L*.752,field.L*.817,field.L*.924,field.L)]+[("r",r) for r in (.000075,.039,.127,.218,field.R)]
    u=(np.arange(43)+.381)*2*np.pi/43
    result=[]
    for n in levels:
        def physical(t):
            return np.stack([field.evaluate(tag,r,u,t,want=True) for tag,r in rings])
        left=physical(0);greatest=np.zeros(6);at=[None]*6
        for i in range(n):
            right=physical((i+1)/n)
            midpoint=physical((i+.5)/n)
            error=np.linalg.norm(midpoint-(left+right)/2,axis=-1)
            for j in range(6):
                ix=np.unravel_index(np.argmax(error[:,j,:]),error[:,j,:].shape);v=error[ix[0],j,ix[1]]
                if v>greatest[j]:
                    greatest[j]=v;at[j]=[int(i),int(ix[0]),int(ix[1])]
            left=right
        print("midpoints",n,greatest.tolist(),flush=True)
        result.append(dict(time_intervals=n,midpoint_checks=n*len(rings)*len(u),maxima=greatest.tolist(),argmax=at))
    return dict(material_rings=rings,angles={"count":len(u),"offset":.381},quantities=["F","F_v","F_u","F_vv","F_vu","F_uu"],levels=result,
                scope="Direct evaluations of the analytic family at new temporal midpoints versus linear interpolation on successive fixed time grids. v=s on the shoulder and v=r on the cap. The lower hemisphere is an isometric mirror; the tiny fixed material graph has identically zero time-interpolation error. These numerical maxima apply to the material probes. Temporal interpolation does not reduce the fixed field's spatial metric defect.")


def main():
    p=argparse.ArgumentParser()
    for k in ("shoulder","cap","marked","phase","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--mode",choices=["meshes","time","both"],default="both")
    p.add_argument("--levels",nargs="+",type=int,default=[16,32,64])
    args=p.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True);f=Field(args.shoulder,args.cap,args.marked,args.phase)
    if args.mode in ("meshes","both"):
        p=mesh(f,out);dump(out/"mesh.json",dict(source=sha(Path(__file__)),inputs=f.inputs,**p))
    if args.mode in ("time","both"):
        p=refinement(f,args.levels);dump(out/"time.json",dict(source=sha(Path(__file__)),inputs=f.inputs,**p))


if __name__=="__main__":
    main()
