"""Install a continuous smooth native donor, with a hard buffer, by weighted true signed-center enclosures."""
import hashlib,io,json,math,subprocess,sys,time,zipfile
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
Q=25*2**18
S=10**8
R=Fr(181,200); U=Fr(199,200)
def read(name,desc,member,keys):
    data=Path(name).read_bytes()
    if len(data)!=desc[0] or hashlib.sha256(data).hexdigest()!=desc[1]:raise ArithmeticError("input SHA")
    with zipfile.ZipFile(io.BytesIO(data)) as a:
        key=next(p for p in a.namelist() if p.endswith(member))
        with np.load(io.BytesIO(a.read(key))) as n:return {k:n[k] for k in keys}
def ceil(q):return -(-q.numerator//q.denominator)
def isup(n):return math.isqrt(n)+(math.isqrt(n)**2<n)
def source(bank,r,sign):
    X,N=bank["X"],bank["N"]
    # Integer nearest rounding of the rational nominal point. All exact products fit int64.
    z=(X*r.denominator+sign*r.numerator*N)*Q;den=S*r.denominator
    pts=(z+den//2)//den
    ee=bank["eX_N"].reshape(-1,2).max(axis=0)
    eta=ceil(Q*(Fr(int(ee[0]),S)+r*Fr(int(ee[1]),S)))+1
    d=bank["cell_derivative_upper"]
    fac=max(Fr(1),r/Fr(22,25))
    # All source derivative estimates in the native bank are nonnegative affine functions of its tube radius.
    e=ceil(Q*fac*Fr(int(d[:,5].max()),S))+eta
    vs=ceil(Q*Q*fac**2*Fr(int(d[:,6].max()),S))
    var=(isup(vs)+eta)**2
    return np.unique(pts.reshape(-1,3),axis=0),e,var,eta
def main(c,out):
    start=time.perf_counter()
    b=read("input-native.zip",c["bank"],"directed-native-entire-disk-and-both-normal-centers.npz",["X","N","eX_N","cell_derivative_upper"])
    original=read("input-frozen.zip",c["frozen"],"unequal-radius-long-cap-rad-02-0.npz",["centers","hardX","hardN"])
    actual=original["centers"][len(original["hardX"]):]
    free=np.rint(actual*Q).astype(np.int64)
    for val,integer in zip(actual.ravel(),free.ravel()):
        n,d=val.as_integer_ratio()
        if 2*abs(Q*n-int(integer)*d)>d:raise AssertionError("source rounding")
    A,e,v,eta=source(b,R,-1);B,eb,vb,etab=source(b,U,1)
    pts=np.vstack([A,free])
    np.savetxt("directed-exterior.txt",B,fmt="%d",header=str(len(B)),comments="")
    np.savetxt("directed-sites.txt",pts,fmt="%d",header=f"{len(pts)} {Q} {int(R*Q)} {len(A)} {e} {v} {eta} {eb} {vb}",comments="")
    cert=out/"continuous-donor-spatial-cubes.txt";pending=out/"pending-continuous-spatial-cubes.txt"
    subprocess.run(["./wells-directed","directed-sites.txt",str(cert),str(pending)],check=True)
    keep=np.loadtxt("actual-admissible-free-sites.txt",dtype=np.int64,ndmin=2)
    selected=keep[:,0];min_slack=int(keep[:,1].min())
    rows=cert.read_text().splitlines();hdr=list(map(int,rows[0].split()[1:]))
    budgets=[list(map(int,x.split()[1:])) for x in rows if x.startswith("budget")]
    remaining=[0]*len(budgets)
    for line in pending.read_text().splitlines():
        if line:
            mask=int(line.split()[-1])
            for j in range(len(budgets)):remaining[j]+=int(bool(mask&(1<<j)))
    res=dict(R=str(R),U=str(U),input_native_shape=list(b["X"].shape),nominal_native=len(A),original_free=len(actual),
       kept_free=len(selected),minimum_free_clearance_lattice=min_slack,nominal_outer=len(B),inside_transfer=[e,v,eta],
       outside_transfer=[eb,vb,etab],Q=Q,integer_header=hdr,budgets=budgets,remaining=remaining,
       true_diameter_upper=hdr[-1]/Q,seconds=time.perf_counter()-start,
       definition="All true analytic native inner signed centers for P<=4 together with the retained exact binary free sites. No nonradial shoulder cells are asserted. Keep P<=3.999 as smooth hard core and use the genuine open annular buffer. The new body has its own intrinsic distances.")
    np.savez_compressed(out/"genuine-native-analytic-center-family-and-retained-free-sites.npz",nominal_native=A,
        exact_free=actual[selected],indices=selected,original_free_count=len(actual),Q=Q)
    (out/"summary.json").write_text(json.dumps(res,indent=2))
    print("CONTINUOUS_NATIVE_ASYMMETRIC_SKIN",json.dumps(res),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
