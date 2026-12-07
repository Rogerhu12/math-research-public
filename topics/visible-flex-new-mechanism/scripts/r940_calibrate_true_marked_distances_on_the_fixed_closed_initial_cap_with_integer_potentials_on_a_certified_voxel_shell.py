"""Calibrate an intrinsic distance by exact P1 slopes on a volume containing the entire closed surface."""
import itertools,json,math,subprocess,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.sparse.linalg import splu
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,read,root,cdiv
PERMS=list(itertools.permutations(range(3)))
def make_shell(cubes,depth):
    side=1<<depth
    stride=side+1
    # All Freudenthal tetrahedra follow one coordinate permutation of the unit cube.
    steps=np.eye(3,dtype=np.int64)
    rel=np.array([np.vstack([np.zeros(3,dtype=np.int64),np.cumsum(steps[list(p)],axis=0)]) for p in PERMS])
    xyz=(cubes[:,None,None,:]+rel[None,:,:,:]).reshape(-1,4,3)
    codes=(xyz[...,0]*stride+xyz[...,1])*stride+xyz[...,2]
    unique,back=np.unique(codes,return_inverse=True)
    tet=back.reshape(codes.shape);xyz=np.column_stack([unique//stride**2,(unique//stride)%stride,unique%stride])
    return xyz,tet,unique
def grid_endpoint(bank,radial,angle,phase,box,depth,codes,vertices):
    k=(angle+16*phase)%1024
    x=(bank["X"][radial,k]*Q+50000000)//100000000
    err=int(cdiv(int(bank["eX_N"][radial,k,0])*Q,100000000))+1+(int(cdiv(Q,1000)) if radial==256 else 0)
    h=16*Q//(1<<depth);shift=x+8*Q;i,rem=np.divmod(shift,h)
    # Validate the entire segment between the proxy and ANY true endpoint in its error ball.
    if phase==0:
        for v in itertools.product(*(range((q-err)//h,(q+err)//h+1) for q in shift)):
            if tuple(v) not in box:raise ArithmeticError("endpoint uncertainty leaves certified domain")
    if phase:return x,err
    perm=np.argsort(-rem,kind="stable");vv=[i.copy()]
    for k in perm:
        v=vv[-1].copy();v[k]+=1;vv.append(v)
    stride=(1<<depth)+1
    ids=np.searchsorted(codes,[(a*stride+b)*stride+c for a,b,c in vv])
    if not np.array_equal(vertices[ids],vv):raise ArithmeticError("endpoint tetrahedron mismatch")
    weights=-np.diff(np.r_[h,rem[perm],0])
    return ids,weights,err,x
def solve_one(out,dep,tet,xyz,codes,box,bank,p,q,runs):
    n=len(xyz);h=16*Q//(1<<dep);w=h/Q
    ia,wa,ea,pa=grid_endpoint(bank,*p,0,box,dep,codes,xyz)
    ib,wb,eb,pb=grid_endpoint(bank,*q,0,box,dep,codes,xyz)
    demand=np.zeros(n);np.add.at(demand,ib,wb/h);np.add.at(demand,ia,-wa/h)
    start,end=tet[:,:-1].ravel(),tet[:,1:].ravel()
    make=lambda i,j,v:coo_matrix((v,(i,j)),shape=(n,n)).tocsr()
    adjacency=make(start,end,np.ones(len(start)));adjacency=adjacency+adjacency.T
    nc,ids=connected_components(adjacency,directed=False)
    if ids[ia[0]]!=ids[ib[0]]:raise ArithmeticError("distinct endpoint components")
    keep=np.ones(n,bool);keep[np.unique(ids,return_index=True)[1]]=False
    from scipy.sparse import diags
    A=diags(np.asarray(adjacency.sum(axis=1)).ravel())-adjacency
    lu=splu(A[keep][:,keep].tocsc(),permc_spec="MMD_AT_PLUS_A")
    # A multi-direction edge graph warm-start only. Its costs do not enter the certificate.
    edges=np.unique(np.sort(np.vstack([tet[:,[a,b]] for a,b in itertools.combinations(range(4),2)]),axis=1),axis=0)
    i,j=edges.T;length=w*np.linalg.norm(xyz[i]-xyz[j],axis=1)
    gr=make(i,j,length);warm=dijkstra(gr+gr.T,indices=[ia[np.argmax(wa)],ib[np.argmax(wb)]],directed=False)
    select=ids==ids[ia[0]];guess=np.zeros(n);guess[select]=.5*(warm[0,select]-warm[1,select]);guess-=guess[select][0]
    apply=lambda f:(f[end]-f[start]).reshape(-1,3)
    def trans(v):return np.bincount(end,weights=v.ravel(),minlength=n)-np.bincount(start,weights=v.ravel(),minlength=n)
    z=apply(guess);u=np.zeros_like(z);f=np.zeros(n);rho=1.;best=Fraction(-1);hist=[]
    def certify(f,step):
        nonlocal best
        pot=np.rint(f*10000000).astype(np.int64)
        if np.max(abs(pot))>400000000:raise ArithmeticError("potential too large for exact norm squares")
        df=apply(pot)
        if np.max(abs(df))>1000000000:raise ArithmeticError("potential edge difference overflow")
        d2=int(np.max(np.sum(df*df,axis=1)));norm=math.isqrt(d2)+(math.isqrt(d2)**2<d2)
        if not norm: return
        # Integer coordinates use units 1/Q. Rescale by h/norm, the reciprocal physical Lipschitz bound.
        delta=sum(int(a)*int(pot[k]) for k,a in zip(ib,wb))-sum(int(a)*int(pot[k]) for k,a in zip(ia,wa))
        lb=Fraction(delta,norm*Q)-Fraction(ea+eb,Q)
        hist.append([step,float(lb)])
        if lb>best:
            best=lb
            np.savez_compressed(out/f"verified-potential-{dep}-{p[0]}-{p[1]}.npz",nodes=xyz,integer_potential=pot,
                depth=dep,h=h,Q=Q,edge_norm_ceil=norm,max_edge_norm_squared=d2,first_node=ia,first_weight=wa,second_node=ib,second_weight=wb,
                first_position=pa,second_position=pb,first_error=ea,second_error=eb)
    certify(guess,0)
    for step in range(1,runs+1):
        rhs=trans(z-u)+demand/rho;f[keep]=lu.solve(rhs[keep])
        v=apply(f);zold=z
        relax=1.7*v-.7*zold
        vplus=relax+u
        norms=np.sqrt(np.einsum("ij,ij->i",vplus,vplus))
        z=vplus/np.maximum(1,norms/w)[:,None];u=vplus-z
        if step%50==0 or step==runs:certify(f,step)
    x1,e1=grid_endpoint(bank,*p,8,box,dep,codes,xyz);x2,e2=grid_endpoint(bank,*q,8,box,dep,codes,xyz)
    squared=sum(int(t)**2 for t in x1-x2);l=math.isqrt(squared)
    bare0=sum(int(t)**2 for t in pa-pb);l0=math.isqrt(bare0)
    ans=dict(depth=dep,p=p,q=q,nodes=n,tetrahedra=len(tet),components=nc,first_world_chord_lower=(l0-ea-eb)/Q,
       certified_initial_distance_lower=str(best),initial_lower_decimal=float(best),
       final_world_chord_interval=[(l-e1-e2)/Q,(l+int(l*l<squared)+e1+e2)/Q],iterations=runs,convergence=hist)
    print("CERTIFIED_CLOSED_METRIC_CALIBRATION",json.dumps({k:v for k,v in ans.items() if k!="convergence"}),flush=True)
    return ans
def main(cfg,out):
    start=time.perf_counter()
    b=read("input-native.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    data=read("centers.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    nat=data["nominal_native"];sites=np.vstack([nat,np.rint(data["exact_free"]*Q).astype(np.int64)])
    with open("center.bin","wb") as f:
        np.asarray([len(sites),len(nat),Q,1218,17443805625,159,5931008],np.int64).tofile(f);sites.tofile(f)
    final=[]
    for depth,iterations in cfg["refinements"]:
        subprocess.run(["./wells-directed","center.bin","covered.bin",str(depth)],check=True)
        cubes=np.fromfile("covered.bin",dtype=np.int64).reshape(-1,3)
        xyz,tet,idx=make_shell(cubes,depth);box=set(map(tuple,cubes))
        np.savez_compressed(out/f"whole-enclosed-calibration-domain-{depth}.npz",cube_indices=cubes,depth=depth)
        for p,q in cfg["pairs"]: final.append(solve_one(out,depth,tet,xyz,idx,box,b,p,q,iterations))
    (out/"summary.json").write_text(json.dumps(dict(results=final,seconds=time.perf_counter()-start),indent=2))
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
