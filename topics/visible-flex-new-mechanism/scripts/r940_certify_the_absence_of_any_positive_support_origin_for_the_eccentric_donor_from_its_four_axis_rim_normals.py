"""The same four true rim feet rule out every world center, with no new shape solve."""
from pathlib import Path
import json
import sys
from flint import arb,ctx
import numpy as np
ctx.prec=160
def enc(mid,err):
    return arb(int(mid)-int(err)).union(arb(int(mid)+int(err)))/10**8
def down(v):
    import math
    a=math.floor(float(v.lower())*10**8)-2
    if not arb(a)/10**8<v:raise ArithmeticError("bad lower endpoint")
    return a/10**8
def up(v):
    return -down(-v)

def flux(inp):
    # Cofactor-divergence identity, evaluated only on the true hard rim.
    import importlib.util
    path=Path(__file__).with_name("r940_bound_every_large_positive_exit_disk_pair_using_its_actual_tangent_or_boundary_tangent.py")
    spec=importlib.util.spec_from_file_location("world",path)
    world=importlib.util.module_from_spec(spec);spec.loader.exec_module(world)
    a,nr,raw=world.recover(inp,32800,25300)
    a=a.reshape(1024,nr,19)[:,-1]
    P=arb("2.05");w=1/(1-arb(".17")*P**2).sqrt()
    cb=(arb(".04")*w**4-arb(".0706990787").union(arb(".0707053095"))).sqrt()
    phase=arb.pi()/4
    V=[[arb(0) for _ in range(3)] for _ in range(2)]; scalar=arb(0)
    def vec(r,j,er):
        return [arb(int(r[j+h])-int(r[er])).union(arb(int(r[j+h])+int(r[er])))/10**6 for h in range(3)]
    for i in range(1024):
        u=(arb(2*i-1)*arb.pi()/1024).union(arb(2*i+1)*arb.pi()/1024)
        dk=cb/w*((2*(u+phase)).cos()-(2*u).cos())
        dm=cb*((2*(u+phase)).sin()-(2*u).sin())
        # The outward shape is -S_native, the initial flux has the opposite
        # cofactor sign. Both material conormals are the increasing s tangent.
        for v,j in [(0,i),(1,(i+128)%1024)]:
            row=a[j];X=vec(row,0,12);T=vec(row,6,14);E=vec(row,9,15)
            for h in range(3):
                d=(-1 if v else 1)*(dk*T[h]-dm*E[h])*P*2*arb.pi()/1024
                V[v][h]+=d
                scalar+=d*X[h]
    # D2 cancels horizontal components of these vector integrals; do not
    # shrink the separately enclosed z component or the scalar by symmetry.
    return dict(vector_fluxes=[[[down(t),up(t)] for t in row] for row in V],
                weighted_at_native_origins=[down(scalar),up(scalar)])

def main(inp,out):
    raw={}
    for f in Path(inp).rglob("enclosed-disk-*.npz"):
        a=np.load(f)
        for i,data in zip(a["theta_index"],a["int_X_N_T_error"]):
            if i in [0,256]:raw[int(i)]=data[-1]
    ans={}
    for i in [0,256]:
        row=raw[i];X=[enc(v,row[10]) for v in row[1:4]]
        N=[enc(v,row[11]) for v in row[4:7]]
        dot=sum(x*n for x,n in zip(X,N))
        nz=N[2]
        if not (nz>0 if i==0 else nz<0):raise ArithmeticError("axis normal")
        z=(dot-arb(".16"))/nz
        reverse=(dot+arb(".16"))/nz
        ans[str(i)]=dict(interval_z=[down(z),up(z)],opposite_orientation_z=[down(reverse),up(reverse)],normal_z=[down(nz),up(nz)],dot=[down(dot),up(dot)])
    # At each reflected pair the horizontal component of o cancels. The
    # strong positive Nz imposes the lower bound and the weak negative
    # Nz imposes the upper bound. No global sphere shape is assumed.
    if ans["0"]["interval_z"][0]<=ans["256"]["interval_z"][1]:
        raise ArithmeticError(ans)
    if ans["256"]["opposite_orientation_z"][0]<=.16:raise ArithmeticError("pole and weak pair")
    ans["closed_balance_rim_flux"]=flux(inp)
    dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    (dest/"four-real-rim-feet-no-support-origin.json").write_text(json.dumps(ans,indent=2)+"\n")
    print("NO_SUPPORT_CENTER",json.dumps(ans),flush=True)
if __name__=="__main__":main(*sys.argv[1:])
