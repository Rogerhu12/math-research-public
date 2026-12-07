"""Use only already enclosed actual nodes to price the same two material points in two phases."""
import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

k=module("r940_bound_every_large_positive_exit_disk_pair_using_its_actual_tangent_or_boundary_tangent")
bend=module("r940_certify_a_wider_exactly_flat_bent_disk_against_the_entire_eccentric_positive_donor")
S=1000000
R=375000

def joints(center,err,other,other_err):
    best=(0,None)
    # Farthest projection pairs supply candidate indices only. Each chosen pair
    # is re-evaluated with an integer lower square root and its two actual errors.
    for el in np.linspace(-math.pi/2,math.pi/2,15):
        for az in np.linspace(0,2*math.pi,48,endpoint=False):
            n=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
            i=int(np.argmax(center@n-err));j=int(np.argmin(other@n+other_err))
            v=center[i]-other[j]
            lower=math.isqrt(sum(int(t)**2 for t in v))-int(err[i]+other_err[j])+2*R
            if lower>best[0]:best=(lower,[i,j])
    return best

def main(inp,out):
    a,nr,raw=k.recover(inp,32800,25300)
    # Nominal nodes are enough for a diameter lower bound. Every eighth
    # angular node and every eighth radial node includes real material points.
    rg=np.unique(np.r_[np.arange(0,nr,8),nr-1])
    js=np.arange(0,1024,8)
    tab=a.reshape(1024,nr,19)[js[:,None],rg]
    rj=np.where((js//256)%2==0,js%256,256-js%256)
    X=tab[:,:,:3].reshape(-1,3);N=tab[:,:,3:6].reshape(-1,3)
    cents=X+k.rounded_div(R*N,S)
    ce=(k.ceildiv(raw[rj[:,None],rg,10],100)+k.ceildiv(R*(k.ceildiv(raw[rj[:,None],rg,11],100)+2),S)+5).ravel()
    result={"upper_only":joints(cents,ce,cents,ce)}
    low=[];errs=[]
    for iy,(y,z,psi) in bend.profiles().items():
        if iy%10000:continue
        ax=math.isqrt(240000**2-iy**2)
        for ss in (-1,1):
            yy,ey=bend.nearest(ss*y+arb(R)/S*(ss*psi).sin())
            zz,ez=bend.nearest(z-arb(R)/S*psi.cos())
            for xx in [-ax,ax]:
                low.append(bend.C+np.array([xx,yy,zz]));errs.append(ey+ez+1)
    result["upper_bent"]=joints(cents,ce,np.array(low),np.array(errs))
    lower=np.load(next(Path(inp).rglob("complete-positive-lower-directed-cell-enclosures.npz")))
    XX=lower["X"].reshape(-1,512,3)[::4,::8].reshape(-1,3)
    NN=lower["N"].reshape(-1,512,3)[::4,::8].reshape(-1,3)
    LC=XX-k.rounded_div(R*NN,S)
    # Strict nominal lower frame from the enclosed 1200-step integration
    # and rational-world rotation/position rounding, prior to adding Voronoi widths.
    lerr=np.full(len(LC),704+8+(R*(906+8)+S-1)//S+3,dtype=np.int64)
    result["upper_positive"]=joints(cents,ce,LC,lerr)
    weak=raw[256,-1];diag=raw[128,-1]
    diag_chord=2*(math.isqrt(int(diag[1])**2+int(diag[2])**2)-int(diag[10]))/10**8
    result["terminal_pi4_unextended_lower"]=diag_chord
    result["intervals"]={}
    for W in [80000,100000,120000]:
        # At both weak bearing generators beta was zero before the delta
        # transition. Its true endpoint perturbation is below .000108.
        # Forty microunits per foot pay delta, T variation, l-v and |l beta|
        # in this range. The corresponding material label shift is under
        # .000008 radians, charged separately to the later rim distance.
        upper=2*(abs(int(weak[2])*S+W*int(weak[8]))+S*int(weak[10])+W*int(weak[11]))/(S*10**8)+.000081
        later=diag_chord-2*(W/S+.000000006)-.000034
        result["intervals"][str(W)]=dict(initial_chord_upper=upper,terminal_pi4_lower=later,
             terminal_point70_lower=later-2*2.05*.085399)
    # Inward balls of test radius R are extrapolated algebraic centers
    # when the actual necessary r is smaller. The true two-center
    # diameter lower decreases by at most 4(R-r).
    for key in ["upper_only","upper_bent","upper_positive"]:
        test=result[key][0]/S
        result[key+"_radius_lower"]=min(R/S,(test-4*R/S)/6)
    if min(result["upper_bent_radius_lower"],result["upper_positive_radius_lower"])*2<=result["intervals"]["80000"]["initial_chord_upper"]:raise ArithmeticError(result)
    if result["intervals"]["120000"]["terminal_point70_lower"]<=math.pi/2.2:raise ArithmeticError(result)
    dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    (dest/"two-real-short-material-chords.json").write_text(json.dumps(result,indent=2)+"\n")
    print("EXACT_WEAK_TAIL",json.dumps(result),flush=True)
if __name__=="__main__":main(*sys.argv[1:])
