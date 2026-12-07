"""Check simultaneous, coordinate-free necessary ball intersections for every initial free material candidate."""
from pathlib import Path
from fractions import Fraction
from flint import arb
import sys,subprocess,itertools,json,math,time,ast
import numpy as np
Q=25*2**18
def root(s,up=False):
    z=np.floor(np.sqrt(s)).astype(np.int64);z-=z*z>s;z+=(z+1)*(z+1)<=s
    if np.any(z*z>s) or np.any((z+1)*(z+1)<=s):raise ArithmeticError("integer square root")
    return z+(z*z<s) if up else z
def tools():
    t=ast.parse(Path("checked-power.py").read_text());f=[x for x in t.body if isinstance(x,ast.FunctionDef) and x.name=="dual"]
    global D
    D=10**7
    exec(compile(ast.Module(f,[]),"integer-balanced-probability.py","exec"),globals())
def main():
    tic=time.perf_counter();cfg=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True);tools()
    data=np.load(next(Path("bank").rglob("all-directed-closed-Enneper-world-to-hard-distance-brackets.npz")))
    cell=np.load(next(Path("bank").rglob("every-possible-complementary-Enneper-material-tetrahedron-and-nearby-actual-marks.npz")))
    X=data["world_centers"];ee=data["world_error"];nw=int(data["closed_world_count"]);H=data["world_hard"];N=data["world_outward"];K=H.shape[1]
    info=data["hard_registration"];times=data["phase_micro"];R=(int(data["diameter_lower"])-100)//10 # smooth initial diameter loss explicitly reserved
    H0=H[0];dist=data["source_distance_upper"];V=cell["integer_grid_vertices"];near=cell["nearby_world_site"];attach=cell["verified_world_distance_upper"]
    rim=np.where(info[:,0]==100)[0];Q0=arb(43)/40;angprice=math.ceil(float((2*arb.pi()*Q0*(1+Q0**2)*Q/len(rim)).upper()))+2
    if not arb(angprice)>2*arb.pi()*Q0*(1+Q0**2)*Q/len(rim):raise ArithmeticError("rim cover error")
    hardlower=np.zeros((len(rim),K),np.int64)
    for T,hphase in zip(times,H):
        if T>600000:continue
        d=hphase[rim,None]-hphase[None];hardlower=np.maximum(hardlower,root((d*d).sum(axis=2))-4)
    # The registered body contains an exact open hard disk. These simple world inequalities
    # prove a subset of its projected material stations definitely outside that disk.
    upperz=math.ceil(float((Q0**2*Q).upper()))+1;upperh=math.ceil(float(((Q0+Q0**3/3)*Q).upper()))+1
    hdis=root(np.sum(X[:nw,:2]**2,axis=1));free=(abs(X[:nw,2])-ee[:nw]>upperz)|(hdis-ee[:nw]>upperh)
    # The explicit computational proof and all classification can also be used conservatively
    # at every definitely complementary point encoded in the free-tetrahedron cover.
    rstep=256;rl=arb(R)/Q;xi=(arb(999999)/arb(1000001)).sqrt()
    nstep=int(math.ceil(math.pi*R/rstep))+2
    if not xi*arb((nstep-1)*rstep)/(2*R)>arb.pi()/2:raise ArithmeticError("incomplete rolling-radius lower bank")
    # All fields below are integer in world units 1/Q. The Schur floor itself is a necessary
    # lower relaxation, so use a downward value at the lower end of a short positive bin.
    schur=[]
    for j in range(nstep):
        v=2*rl*min(arb.pi()/2,xi*arb(j*rstep)/(2*R)).sin()*Q
        a=max(0,math.floor(float(v.lower()))-2)
        if a and not arb(a)<=v:raise ArithmeticError("chord excluded-radius price")
        schur.append(a)
    schur_low=np.array(schur,np.int64)
    if R<=0:raise ArithmeticError("normal-radius lower bound")
    Htimes=H.astype(np.int64);Nt=N.astype(np.int64);ph_indices=[int(np.where(times==t)[0][0]) for t in cfg["phase_micro"]]
    stat={};neg=[];void=[]
    # True squared coordinate lengths stay below 2^63 on the complete data.
    def upperball(r):return r+(r.astype(np.int64)*1000002+10**12-1)//10**12
    def process(kind,sl,tids):
        if kind=="world":
            pos=X[sl];eb=ee[sl];up=dist[sl].astype(np.int64);known=free[sl]
            d0=pos[:,None,:]-H0[None,:,:];lo=np.maximum(0,root(np.sum(d0*d0,axis=2))-eb[:,None]-2)
        else:
            vertex=V[sl];mn=vertex.min(axis=1);mx=vertex.max(axis=1);pos=(mn+mx)//2;eb=1+root(np.sum(np.maximum(abs(mn-pos),abs(mx-pos))**2,axis=1));known=np.ones(len(pos),bool)
            up=np.full((len(pos),K),100*Q,np.int64)
            for m in range(near.shape[1]):up=np.minimum(up,dist[near[sl,m]].astype(np.int64)+attach[sl,m,None])
            delta=np.maximum(0,np.maximum(mn[:,None]-H0,H0-mx[:,None]));lo=np.maximum(0,root((delta*delta).sum(axis=2))-2)
        # First-contact reduction. Any path to the hard disk first meets its rim. Bound both
        # pieces by the correct lower bounds, and extend over its continuous material circle.
        through=np.full_like(lo,100*Q);torim=lo[:,rim].copy()
        for m,j in enumerate(rim):
            np.maximum(lo,hardlower[m]-up[:,j,None],out=lo)
            if known.any():np.minimum(through,torim[:,m,None]+hardlower[m],out=through)
        lo[known]=np.maximum(lo[known],through[known]-angprice)
        inverted=np.max(lo-up,axis=1)>0
        if inverted.any():
            if kind=="world":raise ArithmeticError("a registered true zero has incompatible brackets")
            # Occupancy is conditional for a tetrahedron. A complementary point there would
            # simultaneously obey this lower and upper bound to the same material point.
            # Retain the exact eliminating point and each of its opposing integer bounds.
            ii=np.flatnonzero(inverted);jj=np.argmax(lo[ii]-up[ii],axis=1)
            void.extend(zip((sl.start+ii).tolist(),jj.tolist(),lo[ii,jj].tolist(),up[ii,jj].tolist()))
            # For these vacuous cells compute only the outward relaxation, excluding them
            # from the reported occupancy statistics after the entire pass.
            lo[inverted]=0
        nt=len(tids);n=len(pos);enlarged=upperball(up)
        with open("input-balls.bin","wb") as f:
            for v in (np.array([nt,n,K,Q]),Htimes[tids],np.full((nt,K),2),lo,enlarged):np.ascontiguousarray(v,dtype=np.int64).tofile(f)
        subprocess.run(["./four-balls","input-balls.bin","output-balls.bin"],check=True)
        sol=np.fromfile("output-balls.bin",float).reshape(nt,n,2,14)
        if not np.isfinite(sol).all():raise ArithmeticError("uncertified non-finite proposal")
        outY=np.rint(Q*sol[:,:,:,0:3]).astype(np.int64)
        margins=np.empty((nt,n,5),np.int32);ranks=np.full((nt,n),-1,np.int8)
        for ix,t in enumerate(tids):
            hc=Htimes[t];nn=Nt[t]
            # The two integer hard-ball centers have whole Euclidean radius error <=5/Q.
            C=np.concatenate([hc+np.rint(R*nn/Q).astype(np.int64),hc-np.rint(R*nn/Q).astype(np.int64)])
            # One can use alternative world-position candidates without changing any prices.
            idnear=torim.argmin(axis=1);jnear=rim[idnear]
            seeds=[outY[ix,:,0],outY[ix,:,1],pos+hc[jnear]-H0[jnear],pos]
            best_in=np.full(n,-100*Q,np.int64);best_out=best_in.copy();best_rank=best_in.copy();best_lift=best_in.copy()
            best_ordinary=best_in.copy();br=np.full(n,-1,np.int8)
            schur=schur_low[np.minimum(nstep-1,lo//rstep)]
            for num,yy in enumerate(seeds):
                z=yy[:,None,:]-hc[None,:,:];sq=(z*z).sum(axis=2);rhi=root(sq,True)+2;rlo=np.maximum(0,root(sq)-2)
                inner=(lo-rhi).min(axis=1);outer=(enlarged-rhi).min(axis=1)
                best_in=np.maximum(best_in,inner);best_out=np.maximum(best_out,outer)
                for block in range(0,n,128):
                    s=slice(block,block+128);z=yy[s,None,:]-C;ce=np.maximum(0,root((z*z).sum(axis=2))-5)
                    ss=np.maximum(0,np.maximum(R*R-np.min(ce*ce,axis=1),np.max(schur[s]**2-rlo[s]**2,axis=1)))
                    maxsl=np.min(enlarged[s]**2-rhi[s]**2,axis=1);lifts=maxsl-ss
                    # Store scaled signed squared slack. It is an exact conservative lower bound /Q.
                    best_lift[s]=np.maximum(best_lift[s],lifts//Q);ord_sl=ce.min(axis=1)-R;best_ordinary[s]=np.maximum(best_ordinary[s],ord_sl)
                    rank=np.minimum(outer[s],np.minimum(ord_sl,(rlo[s]-schur[s]).min(axis=1)))
                    better=rank>best_rank[s];best_rank[s]=np.maximum(best_rank[s],rank);br[s][better]=num
            margins[ix]=np.column_stack([best_in,best_out,best_ordinary,best_lift,best_rank]);ranks[ix]=br
            # Empty enlarged balls, if present, have a fully directed at-most-four-station certificate.
            cand=np.flatnonzero(sol[ix,:,1,3]>0)
            for i in cand:
                row=sol[ix,i,1];size=int(row[5]);ids=row[6:6+size].astype(int);w=row[10:10+size]
                v,weights=dual(hc,enlarged[i]+2,ids,w)
                if v>0:neg.append(dict(kind=kind,row=int(sl.start+i),time_micro=int(times[t]),hard_index=ids.tolist(),
                      weights=weights,power_numerator=str(v),denominator=str(D*D*Q*Q),initial_upper=up[i,ids].tolist()))
            key=(kind,int(times[t]))
            if key not in stat:stat[key]=[0,[0]*5,[100*Q]*5]
            count,passed,worst=stat[key];stat[key]=[count+n,(np.array(passed)+(margins[ix]>=0).sum(axis=0)).tolist(),np.minimum(worst,margins[ix].min(axis=0)).tolist()]
        return outY,margins,ranks
    for kind,nrows,tids in [("tiles",len(V),[ph_indices[-1]])]:
        ds=[];gh=[];rr=[]
        for begin in range(0,nrows,cfg["batch"]):
            y,m,r=process(kind,slice(begin,min(nrows,begin+cfg["batch"])),tids);ds.append(y);gh.append(m);rr.append(r)
        arr=np.concatenate(ds,axis=1);margin=np.concatenate(gh,axis=1);rk=np.concatenate(rr,axis=1)
        np.savez_compressed(out/f"actual-{kind}-simultaneous-hard-Enneper-ball-positions.npz",Y=arr,margin=margin,best_rank_trial=rk,
             phase_micro=times[tids],Q=Q,normal_radius_integer=R)
        for t in tids:
            key=(kind,int(times[t]));print("ENNEPER_SIMULTANEOUS_POSITION",str(key),json.dumps(stat[key]),flush=True)
        if any(z["time_micro"]==0 and z["kind"]=="world" for z in neg):raise ArithmeticError("zero-control exact witness on a true initial point")
        (out/"directed-enlarged-ball-empty-witnesses.json").write_text(json.dumps(neg))
    np.save(out/"conditionally-empty-cap-tetrahedra-and-one-hard-distance-witness.npy",np.asarray(void,dtype=np.int64).reshape(-1,4))
    if void:
        keep=np.ones(len(V),bool);keep[np.array(void,dtype=np.int64)[:,0]]=False
        mm=margin[0,keep];stat[("non_eliminated_tiles",int(times[-1]))]=[int(keep.sum()),(mm>=0).sum(axis=0).tolist(),mm.min(axis=0).tolist()]
    summary=dict(columns=["genuine_353_inner_balls","enlarged_353_balls","ordinary_plus_minus_hard_balls_only","entire_353_Schur_and_ordinary_and_length_lift","entire_353_rank_three_sampled_system"],
        counts={str(k):v for k,v in stat.items()},strict_outer_duals=len(neg),Q=Q,lower_radius=R/Q,seconds=time.perf_counter()-tic,eliminated_conditional_cells=len(void))
    (out/"simultaneous-Enneper-material-world-summary.json").write_text(json.dumps(summary,indent=2));print("ALL_ENNEPER_MATERIAL_WINDOWS",json.dumps(summary),flush=True)
if __name__=="__main__":main()
