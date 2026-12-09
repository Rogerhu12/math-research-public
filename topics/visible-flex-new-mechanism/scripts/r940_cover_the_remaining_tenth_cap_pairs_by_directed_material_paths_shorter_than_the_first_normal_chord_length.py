"""Upper-bound intrinsic distances on the true tenth immersion to exclude near first normal chords independently of embedding."""
import json,math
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
def main():
    w=Path("directed-world");c=array(one(w,"waist-boundary-boxes.bin"),1)
    a=array(one(w,"true-shoulder-boxes.bin"),48);s=array(one("tenth","true-half-physical-eight-step-soft-boxes.bin"),337)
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
    for pp in range(4):
        inp=np.loadtxt(one("pending",f"closed-gamma20-remaining-pair-addresses-{pp}.txt"),dtype=int,ndmin=2)
        for i,I,j,J,k,K,l,L in inp:
            if not(I==i+1 and J==j+1 and K==k+1 and L==l+1):raise ArithmeticError("previous pair still has more than one cell")
            n+=1;dh=min((j-l)%N,(l-j)%N);cost=np.abs(rd-rd[i+1])+np.abs(rd-rd[k+1])+dh*ac
            bound=int(cost.min()+err[i,j]+err[k,l])
            if Fraction(bound,2*Q)<PI_DOWN*RADIUS:done+=1;worst=max(worst,bound)
            else:left.append((i,I,j,J,k,K,l,L));by[(i,k)]=by.get((i,k),0)+1
    if n!=5848:raise ArithmeticError(("changed outstanding material addresses",n))
    np.savetxt("remaining-tenth-cap-pairs-after-true-material-lengths.txt",np.array(left,dtype=int).reshape(-1,8),fmt="%d")
    report=dict(input=48339927328,actual_world=48331458362,original_source_rows=n,closed_by_short_paths=done,remaining=len(left),
       threshold_strict=str(PI_DOWN*RADIUS),worst_passing_path=str(Fraction(worst,2*Q)),largest_unresolved_row_groups=sorted([(int(v),int(a),int(b)) for (a,b),v in by.items()],reverse=True)[:12])
    Path("tenth-cap-short-material-paths.json").write_text(json.dumps(report,separators=(",",":")))
    print("EXACT TENTH WORLD COMPLETE PATH AND FIRST NORMAL CHORD ACCOUNT",json.dumps(report),flush=True)
if __name__=="__main__":main()
