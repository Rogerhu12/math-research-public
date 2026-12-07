"""Certify open single-free-center cells and true initial C4 strain without a nominal shape operator."""
from fractions import Fraction as F
from math import isqrt
import json,sys,subprocess,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import read
Q=6553600
RI=F(181,200)
C=F(181,380)
DELTA=F(1,10**6)
def ff(x):return F.from_float(float(x))
def A(x):return arb(int(x.numerator))/int(x.denominator)
def ceil(x):return -((-x.numerator)//x.denominator)
def qpoint(point):return [round(v*Q) for v in point]
def vecf(row):return [ff(x) for x in row]
def intrinsic_shear(z,n,co,centers,scale):
    x=list(map(A,z));v=list(map(A,n));B=[[arb(0) for _ in range(3)] for _ in range(3)]
    j=4
    for i in range(3):
        for k in range(i,3):
            B[i][k]+=co[j];B[k][i]+=co[j];j+=1
    for c,m,r in zip(co[10:],centers,scale):
        d=[x[i]-m[i] for i in range(3)]
        w=1-sum(t*t for t in d)/(r*r)
        if w<=0:continue
        # The support boundary has all derivatives in this formula equal to zero.
        if not w>0:w=w.union(arb(0))
        f=-10*c*w**4/r**2;b=80*c*w**3/r**4
        for i in range(3):
            B[i][i]+=f
            for k in range(3):B[i][k]+=b*d[i]*d[k]
    bn=[sum(B[i][j]*v[j] for j in range(3)) for i in range(3)]
    nb=sum(v[i]*bn[i] for i in range(3));tr=sum(B[i][i] for i in range(3))
    tr2=sum(b*b for row in B for b in row)-2*sum(b*b for b in bn)+nb*nb
    w=2*tr2-(tr-nb)**2
    if not w>0:return arb(0)
    return w.sqrt()
def main(cfg,out):
    tic=time.perf_counter();ctx.prec=132
    sites=read("continuous.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    mesh=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    ft=read("fit.zip",cfg["fit"],"whole-smooth-cap-hamiltonian-coefficients.npz")
    bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    native=np.array(sites["nominal_native"],dtype=np.int64);free=np.array(sites["exact_free"])
    hard=np.asarray(bank["X"],dtype=np.int64).reshape(-1,3)
    hardq=(hard*Q+50000000)//100000000;freeq=np.rint(Q*free).astype(np.int64)
    assert np.all(abs(free)<25) and np.all(np.abs(native)<25*Q) and np.all(np.abs(hardq)<25*Q)
    # Literal dyadic free centers are the data. Each rounded site's Euclidean error is <1 lattice unit.
    free_rat=[vecf(a) for a in free]
    assert all(sum((xi*Q-int(qi))**2 for xi,qi in zip(a,row))<1 for a,row in zip(free_rat,freeq))
    with open("certified-sites.bin","wb") as f:
        np.array([len(native),len(free),len(hardq)],dtype=np.int64).tofile(f)
        for g in (native,freeq,hardq):np.ascontiguousarray(g).tofile(f)
    V=mesh["V"];weights=mesh["nominal_active_weights"];ix=mesh["nominal_active_sites"].astype(np.int64)
    chosen=np.argmax(weights,axis=1);primary=ix[np.arange(len(ix)),chosen]-len(native)
    # Finite KD queries only propose; the integer tree below checks every competing site.
    tree=cKDTree(free);err,near=tree.query(V+(.995)*mesh["normal"])
    proposals=[];seen=set();S=2**19
    for i in range(len(V)):
        if mesh["nearest_native_distance"][i]<.45:continue
        for j in (primary[i],near[i]):
            j=int(j)
            if j<0 or j>=len(free):continue
            n=(V[i]-free[j]);n=n/np.linalg.norm(n);p=np.rint(S*n[:2]/(1+abs(n[2]))).astype(np.int64)
            a,b=map(int,p);den=S*S+a*a+b*b;sgn=1 if n[2]>=0 else -1
            num=(2*S*a,2*S*b,sgn*(S*S-a*a-b*b));uid=(j,)+num
            if uid in seen:continue
            seen.add(uid);proposals.append((i,j,num,den))
    assert proposals
    if len(proposals)>cfg["maximum_proposals"]:
        proposals=[proposals[i] for i in np.linspace(0,len(proposals)-1,cfg["maximum_proposals"],dtype=int)]
    rows=[];params=[]
    for i,j,num,den in proposals:
        n=[F(v,den) for v in num];assert sum(v*v for v in n)==1
        a=free_rat[j];z=[s+RI*b for s,b in zip(a,n)];y=[s+F(19,10)*b for s,b in zip(a,n)]
        rows.append(qpoint(z)+qpoint(y)+[j]);params.append((z,n))
    row=np.asarray(rows,dtype=np.int64);assert abs(row[:,:6]).max()<26*Q
    row.tofile("sphere-query.bin")
    subprocess.run(["./actual-runner-up","certified-sites.bin","sphere-query.bin","sphere-out.bin"],check=True)
    D=np.fromfile("sphere-out.bin",dtype=np.int64).reshape(-1,3);assert len(D)==len(rows)
    errh=ceil(F(int(np.max(bank["eX_N"][...,0]))*Q,10**8))+2+ceil(Q*(F(1,128)+4*F(355,113*1024)))
    threshold=ceil(Q*(F(19,10)+2*DELTA/C))
    accepted=[];centers=[];nnum=[];nden=[];raw=[];gaps=[]
    for i,(dn,df,dh) in enumerate(D):
        mn=isqrt(max(0,int(dn)-17443805625))-1218-1
        mf=isqrt(int(df))-2;mh=isqrt(int(dh))-errh
        if min(mn,mf)<=threshold or mh<=ceil(Q*(F(445,1000)+DELTA)):continue
        accepted.append(i);ii,j,no,de=proposals[i];centers.append(j);nnum.append(no);nden.append(de)
        raw.append(ii);gaps.append([mn,mf,mh])
    assert accepted,("no certified open subset",len(rows))
    coef=list(map(ff,ft["co"]));R=list(map(ff,ft["radii"]));M=list(map(vecf,ft["centers"]))
    # |z|<26 on all selected patches. Bound smooth cutoff Hessian variation globally.
    M1=sum(abs(z) for z in coef[1:4])+53*sum(abs(z) for z in coef[4:10])+10*sum(abs(z)/r for z,r in zip(coef[10:],R))
    M2=2*sum(abs(z) for z in coef[4:10])+90*sum(abs(z)/r**2 for z,r in zip(coef[10:],R))
    M3=1000*sum(abs(z)/r**3 for z,r in zip(coef[10:],R))
    correction=4*(F(1,10**10)*(M1+M2)+F(1,10**21)*M3)
    # Evaluate a deterministic subset plus the largest previously proposed rates.
    # The certificate says only these exact spheres attain the listed directed estimates.
    ranked=np.argsort(-ft["shear"][np.asarray(raw)])
    sel=np.unique(np.r_[np.linspace(0,len(accepted)-1,min(64,len(accepted)),dtype=int),ranked[:64]])
    ac=list(map(A,coef));ar=list(map(A,R));am=[list(map(A,m)) for m in M]
    bound=[];SCALE=10**7
    for k in sel:
        z,n=params[accepted[k]];s=intrinsic_shear(z,n,ac,am,ar)
        lo=max(0,int(float((s-A(correction)).lower())*SCALE)-1);hi=int(float((s+A(correction)).upper())*SCALE)+2
        assert (not lo or s-A(correction)>=A(F(lo,SCALE))) and s+A(correction)<=A(F(hi,SCALE))
        bound.append([int(k),lo,hi])
    arr=np.array(bound,dtype=np.int64);k=int(np.argmax(arr[:,1]));win=int(arr[k,0])
    np.savez_compressed(out/"open-true-c4-sphere-patches-and-enclosed-hamiltonian-shear.npz",sample_vertex=raw,
        exact_free_index=centers,normal_numerators=nnum,normal_denominators=nden,three_distance_lower_q=gaps,
        certified_rate_row_lower_upper=arr,rate_scale=SCALE)
    result=dict(proposals=len(proposals),proved_sphere_patches=len(accepted),distinct_free_sites=len(set(centers)),
       certified_rate_sensors=len(sel),max_true_rate_lower=int(arr[k,1])/SCALE,max_witness_upper=int(arr[k,2])/SCALE,
       site=int(centers[win]),normal_numerator=list(nnum[win]),normal_denominator=int(nden[win]),
       fixed_smoothing_rate_error_upper=ceil(correction*10**12)/10**12,raw_open_world_radius=float(DELTA),
       fixed_c4_shape_operator_error_bound=1e-10,initial_truth="The fixed C4 level on the stated open balls has actual sphere-normal and shape errors explicitly enclosed. This certifies an instantaneous strain of this specific Hamiltonian, not its full flow or the entire cap shape operator.",
       seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(result,indent=2));print("TRUE_C4_HAMILTONIAN_SPHERES",json.dumps(result),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
