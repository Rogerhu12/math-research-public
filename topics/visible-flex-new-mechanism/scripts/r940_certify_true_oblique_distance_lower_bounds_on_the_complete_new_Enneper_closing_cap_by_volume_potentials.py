"""Use integer-verified volume potentials to price genuine oblique paths on a free Enneper cap."""
from pathlib import Path
from fractions import Fraction
from itertools import permutations
import ast,itertools,json,math,subprocess,time
import numpy as np
from flint import arb,ctx
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.sparse.linalg import splu
ctx.prec=120
Q=25*2**18
PERMS=list(permutations(range(3)))
DONOR_Q=Fraction(43,40)
CAP_R=Fraction(4299,10000)
TIME=Fraction(31,50)

def restore_algorithms():
    text=Path("certified_epigraph.py").read_text()
    tree=ast.parse(text)
    funcs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("make_shell","solve_one")]
    assert len(funcs)==2
    exec(compile(ast.Module(funcs,[]),"retained-certified-inner-potential.py","exec"),globals())

def aa(f):
    return arb(f.numerator)/f.denominator

def lower_int(x):
    k=math.floor(float(x.lower()))-1
    if not arb(k)<=x:raise ArithmeticError("invalid inward rounding")
    return k

def integer_point(radial,angle,phase):
    p=aa(DONOR_Q)*radial/88;u=2*arb.pi()*angle/256+(aa(TIME) if phase else 0)
    point=(p*u.cos()-p**3*(3*u).cos()/3,p*u.sin()+p**3*(3*u).sin()/3,p*p*(2*u).cos())
    x=np.array([round(float(z.mid())*Q) for z in point],np.int64)
    if any(not abs(Q*z-int(k))<1 for z,k in zip(point,x)):raise ArithmeticError("hard material coordinate bound")
    return x,2

def grid_endpoint(bank,radial,angle,phase,box,depth,codes,vertices):
    x,err=integer_point(radial,angle,phase)
    if phase:return x,err
    h=16*Q//(1<<depth);shift=x+8*Q;i,rem=np.divmod(shift,h)
    for v in itertools.product(*(range((q-err)//h,(q+err)//h+1) for q in shift)):
        if tuple(v) not in box:raise ArithmeticError("free-cap volume does not contain the endpoint rounding segment")
    perm=np.argsort(-rem,kind="stable");vec=[i.copy()]
    for k in perm:
        nextv=vec[-1].copy();nextv[k]+=1;vec.append(nextv)
    stride=(1<<depth)+1;ids=np.searchsorted(codes,[(a*stride+b)*stride+c for a,b,c in vec])
    if not np.array_equal(vertices[ids],vec):raise ArithmeticError("second endpoint not in its Freudenthal tetrahedron")
    return ids,-np.diff(np.r_[h,rem[perm],0]),err,x

def main():
    restore_algorithms();cfg=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True)
    data=np.load(next(Path("physical").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    A=data["A"];H=data["hx"]
    if int(data["Q"])!=Q or len(H)!=22529:raise ArithmeticError("different continuous source")
    with open("input-sites.txt","w") as f:
        f.write(f"{len(A)} {len(H)} {Q} {Q//2} {int(data['e'])} {int(data['v'])} {int(data['eta'])} {int(data['threshold'])}\n")
        np.savetxt(f,A,fmt="%d");np.savetxt(f,H,fmt="%d")
    q=aa(DONOR_Q);r=aa(CAP_R);sq=q+q**3/3
    rr=[]
    for radial in range(89):
        p=q*radial/88;d=sq-p-p**3/3
        # min(1.5,...) instead of pi/2 is a strict lower bound.
        arg=min(arb(3)/2,d/(2*r)) if radial<88 else arb(0)
        # Leave a proved physical buffer about the actual free cap and all its endpoints.
        bound=max(0,lower_int(2*r*arg.sin()*Q)-128)
        rr.extend([bound]*(1 if radial==0 else 256))
    np.savetxt("exclusion.txt",np.array(rr),fmt="%d")
    maxdepth=max(x[0] for x in cfg["refinements"])
    subprocess.run(["./free-shell","input-sites.txt","exclusion.txt","covered-",str(maxdepth)],check=True)
    results=[]
    for dep,iterations in cfg["refinements"]:
        cubes=np.loadtxt(f"covered-{dep}.txt",dtype=np.int64,ndmin=2)
        xyz,tet,codes=make_shell(cubes,dep+1);box=set(map(tuple,cubes))
        np.savez_compressed(out/f"entire-free-cap-cube-domain-{dep}.npz",cubes=cubes,full_cube_depth=dep+1)
        for a,b in cfg["pairs"]:
            results.append(solve_one(out,dep+1,tet,xyz,codes,box,None,[88,a],[88,b],iterations))
        (out/"oblique-cap-distance-calibrations.json").write_text(json.dumps(results,indent=2))
if __name__=="__main__":main()
