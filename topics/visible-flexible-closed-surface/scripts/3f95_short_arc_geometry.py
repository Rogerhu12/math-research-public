"""Full-circle directed geometry of the actual masked material-arc donor.

The saved radial P,V,A coefficients define a single Cartesian quintic field.
Every angular/radial cell is enclosed. The moving rigid replacement uses the
same analytic Gamma as the adjoining finite field. This consumer covers the
unperforated donor, before applying the fixed shoulder graph and the cap.
"""
import argparse
import importlib.util
import json
import math
import os
from pathlib import Path
import time
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from mpmath import iv
ROOT=Path(__file__).resolve().parent

def load(stem):
    sp=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"))
    m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m

C=load("3f95_short_arc_continuous")
G=load("3f95_long_negative_geometry")
F=C.F
I=G.I
hi,lo=F.hi,F.lo


def curve(T,delta):
    # Integrate from the exact R317 low-direction support. On a cell of
    # width h=2*pi/N the integral of a Lipschitz tangent differs from its
    # midpoint rule by at most K*h^2/4. The running interval contains each
    # true left material point. One last half step and |u-u_mid|<=h/2
    # enclose the position throughout the current angular cell.
    n=T[0].shape[-1]
    width=F.ivbox(2*iv.pi/n)
    h=width[1]
    step_error=float(hi(3.65*h*h/4*(1+1e-14)))
    half_error=float(hi(3.65*h*h/8*(1+1e-14)))
    z=np.zeros(n)
    point=[]
    for d in (0,1):
        t=T[0][0,0,d];r=T[1][0,0,d]
        box=lo(t-r),hi(t+r)
        step=F.mul(box,width)
        # A conventional sequential sum, explicitly padded at every step.
        start=(.90295047326478,.90295047327582) if d==0 else (0.,0.)
        left=np.empty(n);right=np.empty(n)
        for j in range(n):
            left[j],right[j]=start
            start=(lo(lo(start[0]+step[0][j])-step_error),hi(hi(start[1]+step[1][j])+step_error))
        p=F.add((left,right),F.mul(box,(lo(width[0]/2),hi(width[1]/2))))
        widen=hi(half_error+delta)
        point.append((lo(p[0]-widen),hi(p[1]+widen)))
    point.append((z,z))
    def frame(b,err):
        q=[]
        for d in range(3):
            t=T[0][b,0,d];r=T[1][b,0,d]
            q.append((lo(lo(t-r)-err),hi(hi(t+r)+err)) if d<2 else (z,z))
        return q
    return point,frame(0,hi(3.65*delta)),frame(1,hi(149.*delta))


def vertical_flow(z):
    def lam(v):
        t=np.maximum(abs(v)-.78,0.)
        return np.sign(v)*(np.minimum(t,.02)**2/.04+np.maximum(t-.02,0.))
    return lo(lam(z[0])-1e-14),hi(lam(z[1])+1e-14)


def size(P):
    rho=I.iroot(I.add(I.square(P[0]),I.square(P[1])))
    norm=I.iroot(I.normsq(P))
    zmax=hi(np.maximum(abs(P[2][0]),abs(P[2][1])))
    # 2.197 and .233 are R317's outer horizontal/vertical arm confinement.
    mixed=I.iroot(I.add(I.square(I.add(rho,I.pt(hi(2.197)))),
                       I.square(I.add((np.zeros_like(zmax),zmax),I.pt(hi(.233))))))
    return float(norm[1].max()),float(mixed[1].max())


def raw_measure(jets,K):
    P,V,U,A,B,D=[jets[p] for p in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    N=I.cross(U,V)
    ar=I.iroot(I.normsq(N))
    if ar[0].min()<=0:raise ArithmeticError("Unresolved area")
    support=I.div(I.dot([P[0],P[1],vertical_flow(P[2])],N),ar)
    norm,mixed=size(P)
    E,Fg,Gg=I.normsq(V),I.dot(V,U),I.normsq(U)
    ka=I.mult(I.pt(K),ar)
    na,nb,nd=I.dot(N,A),I.dot(N,B),I.dot(N,D)
    walls=[]
    for sign in (-1.,1.):
        a=I.add(I.mult(ka,E),I.mult(I.pt(sign),na))
        b=I.add(I.mult(ka,Fg),I.mult(I.pt(sign),nb))
        d=I.add(I.mult(ka,Gg),I.mult(I.pt(sign),nd))
        det=I.sub(I.mult(a,d),I.square(b))
        walls.append(min(a[0].min(),d[0].min(),det[0].min()))
    return dict(area=float(ar[0].min()),W=float(support[0].min()),
        norm=norm,mixed=mixed,raw_K_Sylvester_min=float(min(walls)),
        Vs=float(I.iroot(E)[1].max()),Vu=float(I.iroot(Gg)[1].max()),
        z=float(P[2][0].min()))


def absnorm(vec,active=None):
    if active is not None:vec=[(q[0][active],q[1][active]) for q in vec]
    q=I.square(vec[0])
    for comp in vec[1:]:q=I.add(q,I.square(comp))
    return float(I.iroot(q)[1].max())


def mask_geometry(i,mesh,jets,raw,D,A,ga,gb,normal,signed,du,ref):
    l,r=mesh[i:i+2]
    stats=raw.copy()
    stats["K_image_mask"]=0.
    hor=absnorm(jets[0,0][:2]);vert=float(np.maximum(abs(jets[0,0][2][0]),abs(jets[0,0][2][1])).max())
    stats["horizontal_from_gamma"]=hor;stats["vertical_from_s"]=vert
    if l>=.40600000000001:return stats
    excess,dev=C.mask_metric(D,A,ga,gb,normal,signed,du,l,r)
    pos,ds,duv=dev
    active=abs(signed)<.883+du+1e-12
    # The core below s=.4 is exactly the circular Y. On its support
    # Gamma=C0+N/k with |C0|=1/k-Astar, giving positive W support >.902.
    # Pure core f-1 <=2.561e-6, speed loss <8.4e-10 and |s-Z|<4e-10.
    if r<=.40000000000001:
        pc=[(lo(x[0][active]-4.1e-6),hi(x[1][active]+4.1e-6)) for x in ref[0][:2]]
        pc.append((np.full(active.sum(),lo(l-4e-10)),np.full(active.sum(),hi(r))))
        nn,mm=size(pc)
        stats["W"]=min(stats["W"],.902)
        stats["norm"]=max(stats["norm"],nn)
        stats["mixed"]=max(stats["mixed"],mm)
        stats["z"]=min(stats["z"],float(lo(l-4e-10)))
        stats["horizontal_from_gamma"]=max(hor,4.1e-6)
        stats["vertical_from_s"]=max(vert,4e-10)
    # The remaining mask-active cells use F1's cancellation-sensitive norm
    # estimates relative to the exact circle Y. Compare normals against the
    # ungated finite X0. The bounds below use the larger derivative error
    # of chi*(Y-X0), so also include locations where a cutoff is constant.
    speed_s=312.50000000001 if r>.39999999999999 else 0.
    speed_u=312.50000000001
    d_s=hi(ds+speed_s*pos);d_u=hi(duv+speed_u*pos)
    eta=hi((raw["Vs"]*d_u+raw["Vu"]*d_s+d_s*d_u)*(1+1e-13))
    # Unit-vector normalization changes by at most 2|dN|/|Nraw|.
    loss=hi((pos+2*eta*raw["norm"]/raw["area"])*(1+1e-13))
    stats["W"]=min(stats["W"],float(lo(raw["W"]-loss)))
    stats["norm"]=max(stats["norm"],float(hi(raw["norm"]+pos)))
    stats["mixed"]=max(stats["mixed"],float(hi(raw["mixed"]+pos)))
    stats["z"]=min(stats["z"],float(lo(raw["z"]-pos)))
    stats["horizontal_from_gamma"]=max(stats["horizontal_from_gamma"],float(hi(hor+pos)))
    stats["vertical_from_s"]=max(stats["vertical_from_s"],float(hi(vert+pos)))
    # At s<=.409, f''<.721, |(f'/k)|<.007, f<1.0001, hence
    # |Y_ss|<1.17, |Y_su|=|f'|<.005, |Y_uu|=k f<.631.
    # The nonbaseline circle covariations obey the same bounds, except
    # Y_uu-Gamma''=-(f-1)k*N has norm <.00007.
    ss=hi(absnorm(jets[2,0],active)+1.17+2*speed_s*ds+(160400. if speed_s else 0.)*pos)
    su=hi(absnorm(jets[1,1],active)+.005+speed_s*duv+speed_u*ds+speed_s*speed_u*pos)
    uu=hi(absnorm(jets[0,2],active)+.00007+2*speed_u*duv+160400.*pos)
    # Y+(1-chi)*(X0-Y), with the lower eigenvalue of the actual metric
    # at least 1-excess, since f>=1. For raw cells no addition is used.
    if excess>=1:raise ArithmeticError("Unresolved gated metric")
    stats["K_image_mask"]=float(hi((1.175+max(ss+su,uu+su))*(1+1e-12)/(1-excess)))
    return stats

def run(o):
    tic=time.monotonic()
    rec=json.loads(o.manifest.read_text())
    path=o.manifest.parent/rec["payload_file"]
    pins={"man":F.sha(o.manifest),"field":F.sha(path),"checker":F.sha(Path(__file__)),
          "gramChecker":F.sha(ROOT/"3f95_short_arc_continuous.py"),
          "angularHelper":F.sha(ROOT/"3f95_long_negative_geometry.py"),
          "intervalHelper":F.sha(ROOT/"3f95_strong_finite_collar_geometry.py")}
    if pins["man"]!="385d5799a024f1212e6096d2be7e3835839de1c1f000c78429658749e07e6ccc" or pins["field"]!="eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36":
        raise ValueError("This geometry run binds the original complete fine physical material field")
    if rec["shape"]!=[385,3,3,961] or rec["payload_sha256"]!=pins["field"]:
        raise ValueError("Unexpected physical PVA")
    N=o.angles
    if N<8192 or N&(N-1):raise ValueError("Use full-circle power-of-two cells")
    if o.out.exists():raise FileExistsError(o.out)
    mesh=np.asarray(rec["s"])
    if mesh[0]!=0 or mesh[-1]!=.781 or not np.any(mesh==.4) or not np.any(mesh==.4+.018) or np.any(np.diff(mesh)<=0):
        raise ValueError("Changed physical knots")
    dat=np.memmap(path,mode="r",dtype="<f8",shape=(385,3,3,961))
    ids=list(range(384)) if o.spans is None else sorted(set(map(int,o.spans.split(","))))
    if not ids or min(ids)<0 or max(ids)>=384:raise ValueError("Invalid radial extent")
    T,normals,signed=C.material(N)
    du=F.ivbox(iv.pi/N)[1];ref=curve(T,du)
    dft=F.DirectedDFT(N);phase=dft.phase(3*960+3,1,N)
    rows=[]
    for i in ids:
        l,r=mesh[i:i+2]
        bx,h=C.ccontrols(dat[i],dat[i+1],l,r)
        D=F.physical_spectra(bx,dft,phase)
        A=G.derivative_samples((D[0][:4],D[1][:4]),h)
        ga,gb=F.full_angular_bounds(bx,h)
        # Differentiate coefficient boxes first for the second spatial s jet;
        # this avoids cancellation loss from subtracting rounded DFT outputs
        # twice across the narrow .018/128 radial cells.
        b1=G.derivative_controls(bx,h);b2=G.derivative_controls(b1,h)
        sec=F.physical_spectra(b2,dft,phase)
        dx={}
        for a,sam,poly in ((0,D,bx),(1,A,b1),(2,sec,b2)):
            for b in range(3-a):dx[a,b]=G.angular_box(sam,poly,b,du)
        jets={key:list(vector) for key,vector in dx.items()}
        for b in range(3):
            jets[0,b]=[I.add(x,y) for x,y in zip(dx[0,b],ref[b])]
        jets[0,0][2]=I.add(jets[0,0][2],(lo(l),hi(r)))
        jets[1,0][2]=I.add(jets[1,0][2],I.pt(1.))
        raw=raw_measure(jets,o.K)
        row=mask_geometry(i,mesh,dx,raw,D,A,ga,gb,normals,signed,du,ref)
        # Every radial cell meeting an actual low arm ball is either wholly
        # close to the planar inlet or has z>.348 throughout. This OR gate
        # avoids losing coverage to a mesh row that straddles s=.35.
        row["arm_rejection"]=bool(row["z"]>.348 or (
            row["horizontal_from_gamma"]<.001 and row["vertical_from_s"]<.0005))
        row["ok"]=bool(row["raw_K_Sylvester_min"]>0 and row["K_image_mask"]<o.K and
             row["W"]>.115 and row["norm"]<1.8795 and row["mixed"]<3.759 and row["arm_rejection"])
        row["span"]=i;rows.append(row)
        if len(rows)%16==0:print(json.dumps({"done":len(rows),"unresolved":sum(not a["ok"] for a in rows)}),flush=True)
    result=dict(schema="material-arc-complete-finite-gated-geometry-v1",pins=pins,angles=N,
        radialChecked=len(ids),wholeDonor=len(ids)==384,curvatureWall=o.K,
        unresolved=sum(not r["ok"] for r in rows),maxGateK=max(r["K_image_mask"] for r in rows),
        minRawSylvester=min(r["raw_K_Sylvester_min"] for r in rows),
        W=min(r["W"] for r in rows),norm=max(r["norm"] for r in rows),mixed=max(r["mixed"] for r in rows),
        time_s=time.monotonic()-tic,rows=rows)
    with o.out.open("x") as fp:json.dump(result,fp);fp.write("\n")
    print(json.dumps({k:v for k,v in result.items() if k!="rows"}),flush=True)
    if result["unresolved"]:raise ArithmeticError("Some tested geometry cells have insufficient enclosures")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--angles",type=int,default=8192)
    p.add_argument("--K",type=float,default=8.64)
    p.add_argument("--spans")
    run(p.parse_args())
