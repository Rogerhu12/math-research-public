"""Use the directed radial chord table to obtain a uniform native minimizing window, then check all remaining rim chords against calibrated potentials."""
import itertools,json,math,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from flint import arb,ctx
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,R,root,cdiv,read
from r940_shorten_the_actual_continuous_cap_routes_between_all_cropped_rim_stations_with_directed_terminal_chord_and_true_surface_prices import smooth_rim
ctx.prec=144
def aa(x):return arb(x.numerator)/x.denominator
def window(b):
    x=b["X"];e=b["eX_N"][:,:,0];d=np.diff(x,axis=0)
    du=(root(np.einsum("ijk,ijk->ij",d,d),True)+e[:-1]+e[1:]).min(axis=1)
    B=Fraction(101,100);h=Fraction(1,64);r=Fraction(R,Q);P=Fraction(3999,1000)
    # ds/dP starts at one and decreases because K<0. Every true radial
    # segment has length <=h. Schur plus sin(x)>=x-x^3/6 gives this upper bound.
    v=[Fraction(1)]+[min(Fraction(1),Fraction(int(k)*64,10**8)/(1-(B*h)**2/24)) for k in du[:-1]]
    edges=np.r_[np.arange(256)/64,float(P)];vf=np.array([float(t) for t in v])
    def sumfloat(p):
        lo=np.maximum(edges[:-1],p);hi=np.maximum(edges[1:],p)
        return 2*np.dot(vf,np.sqrt(hi*hi-p*p)-np.sqrt(lo*lo-p*p))
    target=math.pi*float(r)-1e-6
    p0=brentq(lambda p:sumfloat(p)-target,float(P)/2,float(P)-1e-7)
    p=Fraction(math.ceil(p0*10**8),10**8)
    lens=arb(0);angs=arb(0)
    for j in range(256):
        lo=max(p,Fraction(j,64));hi=min(P,Fraction(j+1,64))
        if hi<=lo:continue
        pp,l,h=aa(p),aa(lo),aa(hi)
        low=arb(0) if lo==p else (l*l-pp*pp).sqrt()
        ang0=arb(0) if lo==p else (pp/l).acos()
        lens+=2*aa(v[j])*((h*h-pp*pp).sqrt()-low)
        angs+=2*aa(v[j])*((pp/h).acos()-ang0)
    if not lens<aa(r)*arb.pi():raise ArithmeticError("the comparison native arc is too long")
    units=int(math.floor(float((angs*1024/(2*arb.pi())).lower())))
    if not arb(2*units)*arb.pi()/1024<angs:raise ArithmeticError("angle certification")
    return dict(comparison_clairaut=str(p),cone_speeds=[str(x) for x in v],true_native_length_upper=str(lens.upper()),
       true_native_angle_lower=str(angs.lower()),full_step_window=units,r=str(r))
def all_station_potential(old,cone,idx,NX,NE):
    dep=int(old["depth"]);h=int(old["h"]);stride=(1<<dep)+1
    nodes=old["nodes"];codes=(nodes[:,0]*stride+nodes[:,1])*stride+nodes[:,2]
    c=cone["cube_indices"]
    cubecodes=set(map(tuple,c));pot=old["integer_potential"];norm=int(old["edge_norm_ceil"])
    spatial=int(old.get("global_spatial_norm_ceil",norm))
    xy=NX+8*Q;i,rem=np.divmod(xy,h);order=np.argsort(-rem,axis=1,kind="stable");verts=i.copy();values=[]
    for k in range(4):
        v=(verts[:,0]*stride+verts[:,1])*stride+verts[:,2];j=np.searchsorted(codes,v)
        if np.any(j>=len(codes)) or not np.array_equal(codes[j],v):raise ArithmeticError("rim vertex not in covered volume")
        values.append(pot[j])
        if k<3:verts[np.arange(len(verts)),order[:,k]]+=1
    for p,e in zip(xy,NE):
        if any(v not in cubecodes for v in itertools.product(*[range((int(z)-int(e))//h,(int(z)+int(e))//h+1) for z in p])):
            raise ArithmeticError("rim endpoint ball leaves covering volume")
    rr=np.take_along_axis(rem,order,axis=1)
    weights=-np.diff(np.column_stack([np.full(len(rr),h),rr,np.zeros(len(rr),dtype=np.int64)]),axis=1)
    pay=np.sum(np.column_stack(values)*weights,axis=1)
    return pay,norm,spatial
def chord_majorant(X,e,second,units):
    from scipy.optimize import linprog
    n=len(X);S=10**9;M=8
    dv=X[:,None,:]-X[None,:,:];ch=root(np.einsum("ijk,ijk->ij",dv,dv),True)+e[:,None]+e[None,:]
    maxch=[int(ch[np.arange(n),(np.arange(n)+j)%n].max()) for j in range(n//2+1)]
    # The map (u,d)->X(u+d)-X(u) has pure second bounds 2B and B.
    h=2*arb.pi()/n
    alo=3*h*h*arb(int(second))*Q/(8*10**8)
    err=math.ceil(float(alo.upper()))+1
    if not arb(err)>alo:raise ArithmeticError("full angular upper rounding")
    lows=[];target=[]
    for j in range(units,n//2):
        line=[]
        for m in range(1,M+1):
            if (m*j+n-1)//n<=m*(j+1)//n:line.append(0);continue
            q=min((m*arb.pi()*j/n).sin()**2,(m*arb.pi()*(j+1)/n).sin()**2,key=lambda z:float(z.lower()))
            # Both endpoints must independently exceed the selected integer.
            v=max(0,math.floor(float((q*S).lower()))-2)
            for k in (j,j+1):
                if v and not arb(v)<S*(m*arb.pi()*k/n).sin()**2:raise ArithmeticError("trigonometric lower rounding")
            line.append(v)
        lows.append(line);target.append(max(maxch[j],maxch[j+1])+err)
    mat=np.asarray(lows,dtype=np.int64);y=np.asarray(target,dtype=np.int64)
    weights=np.arange(1,M+1,dtype=float)**2
    lp=linprog(weights,A_ub=-4*mat/S,b_ub=-(y/Q)**2,bounds=(0,None),method="highs")
    if not lp.success:raise ArithmeticError("finite Hilbert majorant construction failed")
    ww=np.where(lp.x>1e-12,np.ceil(lp.x*S).astype(np.int64)+4,0)
    # On a borderline LP row, enlarge the first mode by the exact needed amount.
    for row,hi in zip(lows,target):
        paid=4*Q*Q*sum(int(a)*int(b) for a,b in zip(row,ww));need=hi*hi*S*S
        if paid<need:ww[0]+=cdiv(need-paid,4*Q*Q*int(row[0]))
    for row,hi in zip(lows,target):
        if 4*Q*Q*sum(int(a)*int(b) for a,b in zip(row,ww))<hi*hi*S*S:raise ArithmeticError("incomplete majorant")
    speed_sq=sum(m*m*int(w) for m,w in enumerate(ww,1))
    return dict(squared_fourier_weights=ww.tolist(),scale=S,upper_speed_squared=str(Fraction(speed_sq,S)),
       speed=float(math.sqrt(speed_sq/S)),actual_rim_speed=3.999,angles=len(lows),
       minimum_material_width=units,vector_dimension=2*int(np.count_nonzero(ww)),terminal_angular_error=err/Q)

def main(cfg,out):
    ts=time.perf_counter();b=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    W=window(b);print("NATIVE_MINIMIZING_RANGE",json.dumps({k:v for k,v in W.items() if k!="cone_speeds"}),flush=True)
    NX,NE=smooth_rim(b);major=chord_majorant(NX,NE,b['cell_derivative_upper'][-1,3],W['full_step_window']);print('ENTIRE_TRUE_ORBIT_CHORD_MAJORANT',json.dumps(major),flush=True);n=len(NX);v=NX[:,None,:]-NX[None,:,:];vv=np.einsum("ijk,ijk->ij",v,v)
    euclid=np.maximum(0,root(vv,False)-NE[:,None]-NE[None,:])
    upper=root(vv,True)+NE[:,None]+NE[None,:];ff=upper.copy();phase=np.zeros_like(ff,dtype=np.int16)
    for t in range(1,129):
        u=np.roll(upper,(-t,-t),axis=(0,1));mask=u>ff;ff[mask]=u[mask];phase[mask]=t
    cone=read("tangent.zip",cfg["tangent"],"true-normal-cones-and-hard-only-cubes-7.npz")
    lower=euclid.copy();obj=[]
    for member in cfg["potentials"]:
        pot=read("tangent.zip",cfg["tangent"],member)
        pay,M,S=all_station_potential(pot,cone,None,NX,NE)
        sep=np.abs(pay[:,None]-pay[None,:]);lower=np.maximum(lower,(sep-S*(NE[:,None]+NE[None,:]))//M)
        obj.append([member,int(M),int(S)])
    # A grid-cell label is represented by its nearest angular sample (error<=pi/1024).
    # The two free boundary comparison arcs together cost at most 2P*pi/1024.
    # For the terminal chord solve time interpolation from both previous/next samples,
    # using the actual angular second derivative rather than charging first-order tau twice.
    second=int(b["cell_derivative_upper"][-1,3]);P=arb(3999)/1000
    path_err=2*P*arb.pi()/n
    term_err=path_err+(2*arb.pi()/n)**2*arb(second)/(4*10**8)
    kpath=math.ceil(float((path_err*Q).upper()))+1
    kter=math.ceil(float((term_err*Q).upper()))+1
    if not arb(kpath)>path_err*Q or not arb(kter)>term_err*Q:raise ArithmeticError("angular extension")
    ix=np.arange(n);sep=np.abs(ix[:,None]-ix[None,:]);delta=np.minimum(sep,n-sep)
    nonlocal_pair=delta+1>W["full_step_window"]
    lower_all=lower-kpath;upper_all=ff+kter;gap=upper_all-lower_all
    ii,jj=np.triu_indices(n,1);non=nonlocal_pair[ii,jj];passed=lower_all[ii,jj]>=upper_all[ii,jj]
    sort=np.argsort(-np.where(non&~passed,gap[ii,jj],-2**55),kind="stable")
    new=[];tree=[]
    def cdist(x,y):return min((x-y)%n,(y-x)%n)
    for j in sort:
        if not non[j] or passed[j]:break
        a,c=int(ii[j]),int(jj[j])
        if all(min(max(cdist(a,k),cdist(c,l)),max(cdist(a,l),cdist(c,k)))>=36 for k,l in tree):
            new.append([a,c,int(phase[a,c]),int(gap[a,c]),int(ff[a,c]),int(lower[a,c])]);tree.append((a,c))
            if len(tree)>=14:break
    np.savez_compressed(out/"actual-rim-endpoint-calibration-account.npz",nominal_x=NX,position_errors=NE,
        free_distance_lower_lattice=lower,terminal_world_upper_lattice=ff,controlling_phase=phase,all_point_gap_lattice=gap,
        nonlocal_cell=nonlocal_pair,Q=Q)
    result=dict(comparison=W,hilbert_chord_majorant=major,registered_potentials=obj,unmarked_count=int((~non).sum()),
       all_nonlocal_grid_cells=int(non.sum()),positively_cleared_nonlocal_cells=int((non&passed).sum()),
       unresolved_nonlocal_cells=int((non&~passed).sum()),endpoint_arc_budget_lattice=kpath,
       terminal_continuum_budget_lattice=kter,chosen_new_pairs=new,seconds=time.perf_counter()-ts)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("ACTUAL_CERTIFIED_RIM_DOMAIN_ACCOUNT",json.dumps({k:v for k,v in result.items() if k not in ("comparison","registered_potentials")}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
