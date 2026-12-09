"""Use the actual new world boxes for distant contacts and genuine short material paths on the same immersion."""
import json,math,sys
import r940_check_the_two_changed_complete_caps_of_the_new_half_amplitude_gamma20_world_against_all_other_points_of_the_closed_sphere as family
from fractions import Fraction
from pathlib import Path
import numpy as np
Q=1<<20
N=256
PI_UP=Fraction(355,113)
PI_DOWN=Fraction(333,106)
RADIUS=Fraction(101,100)
def one(where,pattern):
    [f]=list(Path(where).rglob(pattern));return f
def F(x):return Fraction(float(x))
def ceil(q):return -((-q.numerator)//q.denominator)
def norms(a):
    e=np.maximum(abs(a[...,0]),abs(a[...,1]))
    if not np.all(np.isfinite(e)) or e.max()>500:raise ValueError("tangent bound is outside the prescribed exact integer range")
    v=np.ceil(np.ldexp(e,20)).astype(np.int64);d=np.sum(v*v,axis=-1,dtype=np.int64)
    g=np.sqrt(d).astype(np.int64);g+=(g*g<d)
    if np.any(g*g<d) or np.any((g>0)&((g-1)*(g-1)>=d)):raise ArithmeticError("unverified integer square root")
    return g
def array(file,n):
    a=np.fromfile(file,dtype="<f8").reshape(n,N,4,3,2)
    if not np.all(a[...,0]<=a[...,1]):raise ArithmeticError("invalid stored interval")
    return np.stack((norms(a[:,:,2]),norms(a[:,:,3])),axis=0)
def main(part, geometry_run=48345040787, physical_run=48342171454, polar_leaves=46936, world_step=34, label="thirty-fourth"):
    soft=one("actual","true-local-affine-changed-world-soft-boxes.bin")
    diam=one("actual","actual-local-world-polar-diameter-and-pair-data.txt").read_text().split()
    if len(diam)!=6 or int(diam[1])!=334 or int(diam[2])!=polar_leaves or int(diam[3]) or int(diam[4]):
        raise ArithmeticError(f"incomplete {label} polar and diameter input")
    half=Path("half");half.mkdir(exist_ok=True)
    (half/"true-half-physical-eight-step-soft-boxes.bin").symlink_to(soft.resolve())
    (half/"half-world-diameter-and-actual-planar-pole.txt").write_text(" ".join(diam[:4])+"\n")
    family.main(part)
    rec=Path(f"closed-gamma20-pair-receipt-{part}.txt").read_text().split()
    if len(rec)!=12 or int(rec[0])!=part or int(rec[1])!=4:raise ArithmeticError("incomplete nonlocal proof tree")
    w=Path("directed-world");c=array(one(w,"waist-boundary-boxes.bin"),1)
    a=array(one(w,"true-shoulder-boxes.bin"),48);s=array(soft,337)
    v=json.loads(one(w,"waist-height.json").read_text());height=Fraction(v["numerator"],v["denominator"])
    with np.load(one("sleeve","complete-gamma20-original-waist-negative-annuli-and-canonical-caps.npz")) as z:ell=list(map(F,z["ell"]))
    candidates=list(Path("canonical").rglob("*.npz"));soft=None
    for f in candidates:
        with np.load(f) as z:
            if all(k in z for k in ("s","jet","hard","S")) and len(z["s"])==326:
                if soft is not None:raise ArithmeticError("ambiguous native canonical data")
                soft=list(map(F,z["s"]));S=F(z["S"])
    if soft is None:raise ArithmeticError("missing native canonical s coordinates")
    sx=soft+[(soft[-1]+(S-soft[-1])*i/12) for i in range(1,13)]
    def differences(x):return [b-a for a,b in zip(x,x[1:])]
    width=[height/8]*8+differences(ell)+differences(sx)
    top=np.concatenate((np.repeat(c,8,axis=1),a,s),axis=1);both=np.concatenate((top[:,::-1,:],top),axis=1);width=width[::-1]+width
    if len(width)!=786 or min(width)<=0:raise ArithmeticError("incorrect true material grid")
    radial=np.array([[ceil(x*int(k)) for k in row] for x,row in zip(width,both[0])],dtype=np.int64)
    angle=np.array([[ceil((2*PI_UP/N)*int(k)) for k in row] for row in both[1]],dtype=np.int64)
    # Measured in 1/(2Q). Centre-to-centre meridians are exact sums of the two half-cell length bounds.
    radmax=radial.max(axis=1);angmax=angle.max(axis=1)
    rd=np.r_[0,2*np.r_[0,np.cumsum(radmax[:-1])]+radmax,2*np.sum(radmax)]
    ac=np.r_[0,2*angmax,0]
    if len(rd)!=788:raise ArithmeticError("both poles must be included")
    # Local cost can use the specific cell; each material point reaches its parameter centre by two half-cell arcs.
    err=radial+angle;left=[];n=0;done=0;worst=0;by={}
    for pp in (part,):
        f=Path(f"closed-gamma20-remaining-pair-addresses-{pp}.txt")
        inp=np.loadtxt(f,dtype=int,ndmin=2) if f.stat().st_size else np.empty((0,8),int)
        for i,I,j,J,k,K,l,L in inp:
            if not(I==i+1 and J==j+1 and K==k+1 and L==l+1):raise ArithmeticError("previous pair still has more than one cell")
            n+=1;dh=min((j-l)%N,(l-j)%N);cost=np.abs(rd-rd[i+1])+np.abs(rd-rd[k+1])+dh*ac
            bound=int(cost.min()+err[i,j]+err[k,l])
            if Fraction(bound,2*Q)<PI_DOWN*RADIUS:done+=1;worst=max(worst,bound)
            else:left.append((i,I,j,J,k,K,l,L));by[(i,k)]=by.get((i,k),0)+1
    if n!=int(rec[10]):raise ArithmeticError(("incorrect residual cardinality",n,rec[10]))
    np.savetxt(f"remaining-{world_step}-cap-after-true-material-lengths-{part}.txt",np.array(left,dtype=int).reshape(-1,8),fmt="%d")
    report=dict(input=geometry_run,actual_world=physical_run,partition=part,complete_distant_source_pairs=int(rec[4]),distant_own=int(rec[5]),actual_diameter=diam[0],original_source_rows=n,closed_by_short_paths=done,remaining=len(left),
       threshold_strict=str(PI_DOWN*RADIUS),worst_passing_path=str(Fraction(worst,2*Q)),largest_unresolved_row_groups=sorted([(int(v),int(a),int(b)) for (a,b),v in by.items()],reverse=True)[:12])
    Path(f"short-paths-{label}-gamma20-{part}.json").write_text(json.dumps(report,separators=(",",":")))
    print("DIRECTED NEW WORLD AND ALL ITS ACTUAL RETAINED SHORT PATHS",json.dumps(report),flush=True)
if __name__=="__main__":
    if len(sys.argv)==2:main(int(sys.argv[1]))
    elif len(sys.argv)==7:main(*(int(v) for v in sys.argv[1:6]),sys.argv[6])
    else:raise ValueError("expected partition or partition, geometry run, world run, polar leaves, physical step and label")
