"""Calibrate an intrinsic distance by exact P1 slopes on a volume containing the entire closed surface."""
import itertools,json,math,subprocess,sys,time
from fractions import Fraction
from flint import arb,ctx
from scipy.spatial import cKDTree
ctx.prec=144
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
def hard_only_tetra(cubes,bank,dep):
    r=814*Q//1000;h=16*Q//(1<<dep)
    # A shortest radial meridian from P to the rim has the same length for every
    # angle. Lower-bound each disjoint radial piece by a real chord on its own angle.
    X=bank["X"];E=bank["eX_N"][:,:,0]
    d=np.diff(X,axis=0)
    steps=np.maximum(0,root(np.einsum("ijk,ijk->ij",d,d),False)-E[:-1]-E[1:]).max(axis=1)
    radial=np.r_[np.cumsum(steps[::-1])[::-1],0].astype(np.int64)
    # The P=3.999 lip is at most .001 in true arclength from P=4.
    radial=np.maximum(0,radial*Q//100000000-cdiv(Q,1000))
    val=np.zeros(len(radial),dtype=np.int64)
    for j,L in enumerate(radial):
        t=min(Fraction(int(L),2*r),Fraction(3,2))
        b=2*r*(arb(t.numerator)/t.denominator).sin()
        val[j]=max(0,math.floor(float(b.lower()))-1)
        if val[j] and not arb(int(val[j]))<b:raise ArithmeticError("invalid obstacle radius")
    centers=-8*Q+cubes*h+h//2;tree=cKDTree(centers/Q)
    mask=np.zeros(len(cubes),bool)
    for j in range(0,256,4):
        if val[j]<=h//2:continue
        for k in (range(1) if j==0 else range(0,1024,8)):
            p=(X[j,k]*Q+50000000)//100000000
            rr=int(val[j])-int(cdiv(int(E[j,k])*Q,100000000))-2
            if rr<=0:continue
            ids=np.asarray(tree.query_ball_point(p/Q,rr/Q),dtype=np.int64)
            ids=ids[~mask[ids]]
            hi_vec=np.abs(centers[ids]-p)+h//2
            mask[ids]|=np.einsum("ij,ij->i",hi_vec,hi_vec)<rr*rr
    return np.repeat(mask,6)
def isup(z):
    x=math.isqrt(z);return x+(x*x<z)
def tangent_certificate(df,cone):
    best2=0
    for (i,j,k),(_,x,y,z,e) in zip(df,cone):
        a,b,c=int(i),int(j),int(k);x,y,z,e=int(x),int(y),int(z),int(e)
        gg=a*a+b*b+c*c;nn=x*x+y*y+z*z
        if gg<=best2:continue
        if nn<=e*e:val=gg
        else:
            dot=abs(a*x+b*y+c*z);cross=isup(max(0,nn*gg-dot*dot))
            nl=max(0,(dot*math.isqrt(nn-e*e)-cross*e)//nn)
            val=gg-nl*nl
        best2=max(best2,val)
    return isup(best2)
def ball_project(g,nv,s,c,w,active):
    y=np.einsum("ij,ij->i",g,nv)
    flat=g-y[:,None]*nv;x=np.linalg.norm(flat,axis=1)
    ab=np.abs(y);full=np.hypot(x,ab)
    nval=np.where(ab*c<=x*s,full,x*c+ab*s)
    scale=np.minimum(1,w/np.maximum(1e-14,full))
    xnew=x*scale;ynew=ab*scale
    mask=ab*c>x*s
    extra=np.maximum(0,nval-w)
    xnew[mask]=np.maximum(0,x[mask]-c[mask]*extra[mask])
    ynew[mask]=np.minimum(w/np.maximum(1e-12,s[mask]),ab[mask]-s[mask]*extra[mask])
    ans=(xnew/np.maximum(x,1e-14))[:,None]*flat+(np.sign(y)*ynew)[:,None]*nv
    ans[~active]=g[~active]/np.maximum(1,full[~active,None]/(10*w))
    return ans

def solve_one(out,dep,tet,xyz,codes,box,bank,p,q,runs,cone,prior,scope):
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
    if prior is not None:
        pv=prior["integer_potential"].astype(float)
        guess=pv*w/int(prior["edge_norm_ceil"])
    active=cone[:,0]>0;GN=cone[:,1:4].astype(float);gn=np.linalg.norm(GN,axis=1)
    nv=GN/np.maximum(gn,1)[:,None];nv[gn==0]=[1,0,0]
    sind=np.minimum(1,cone[:,4]/np.maximum(gn,1));cosd=np.sqrt(np.maximum(0,1-sind*sind))
    z=apply(guess);u=np.zeros_like(z);f=np.zeros(n);rho=1.;best=Fraction(-1);hist=[]
    def certify(f,step):
        nonlocal best
        pot=np.rint(f*10000000).astype(np.int64)
        if np.max(abs(pot))>1000000000:raise ArithmeticError("potential too large for exact norm squares")
        df=apply(pot)
        if np.max(abs(df))>1000000000:raise ArithmeticError("potential edge difference overflow")
        d2=int(np.max(np.sum(df*df,axis=1)));spatial=isup(d2);norm=tangent_certificate(df[active],cone[active])
        if not norm: return
        # Integer coordinates use units 1/Q. Rescale by h/norm, the reciprocal physical Lipschitz bound.
        delta=sum(int(a)*int(pot[k]) for k,a in zip(ib,wb))-sum(int(a)*int(pot[k]) for k,a in zip(ia,wa))
        lb=Fraction(delta-spatial*(ea+eb),norm*Q)
        hist.append([step,float(lb)])
        if lb>best:
            best=lb
            np.savez_compressed(out/f"verified-{scope}-tangent-potential-{dep}-{p[0]}-{p[1]}.npz",nodes=xyz,integer_potential=pot,
                scope=scope,depth=dep,h=h,Q=Q,edge_norm_ceil=norm,global_spatial_norm_ceil=spatial,max_edge_norm_squared=d2,first_node=ia,first_weight=wa,second_node=ib,second_weight=wb,
                first_position=pa,second_position=pb,first_error=ea,second_error=eb)
    certify(guess,0)
    for step in range(1,runs+1):
        rhs=trans(z-u)+demand/rho;f[keep]=lu.solve(rhs[keep])
        v=apply(f);zold=z
        relax=1.7*v-.7*zold
        vplus=relax+u
        z=ball_project(vplus,nv,sind,cosd,w,active);u=vplus-z
        if step in (70,200,400,700,1000,1300) or step==runs:certify(f,step)
    x1,e1=grid_endpoint(bank,*p,8,box,dep,codes,xyz);x2,e2=grid_endpoint(bank,*q,8,box,dep,codes,xyz)
    squared=sum(int(t)**2 for t in x1-x2);l=math.isqrt(squared)
    bare0=sum(int(t)**2 for t in pa-pb);l0=math.isqrt(bare0)
    ans=dict(scope=scope,active_tetrahedra=int(active.sum()),depth=dep,p=p,q=q,nodes=n,tetrahedra=len(tet),components=nc,first_world_chord_lower=(l0-ea-eb)/Q,
       certified_initial_distance_lower=str(best),initial_lower_decimal=float(best),
       final_world_chord_interval=[(l-e1-e2)/Q,(l+int(l*l<squared)+e1+e2)/Q],iterations=runs,convergence=hist)
    print("TRUE_CAP_TANGENT_CALIBRATION",json.dumps({k:v for k,v in ans.items() if k!="convergence"}),flush=True)
    return ans
def main(cfg,out):
    start=time.perf_counter()
    b=read("input-native.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    data=read("centers.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    nat=data["nominal_native"];sites=np.vstack([nat,np.rint(data["exact_free"]*Q).astype(np.int64)])
    with open("center.bin","wb") as f:
        np.asarray([len(sites),len(nat),Q,1218,17443805625,159,5931008],np.int64).tofile(f);sites.tofile(f)
    final=[]
    for dep,runs in cfg["refinements"]:
        old=read("old.zip",cfg["old"],f"whole-enclosed-calibration-domain-{dep}.npz")
        cubes=old["cube_indices"];xyz,tet,idx=make_shell(cubes,dep);box=set(map(tuple,cubes))
        with open("cube.bin","wb") as f:
            np.array([len(cubes),dep],np.int64).tofile(f);cubes.tofile(f)
        subprocess.run(["./wells-directed","center.bin","cube.bin","cones.bin"],check=True)
        cone=np.fromfile("cones.bin",np.int64).reshape(len(tet),5)
        hard=hard_only_tetra(cubes,b,dep);free=cone.copy();free[hard,0]=0
        np.savez_compressed(out/f"true-normal-cones-and-hard-only-cubes-{dep}.npz",tet_cone=cone,hard_only=hard[::6],cube_indices=cubes)
        for scope,p,q in cfg["pairs"]:
            prev=read("old.zip",cfg["old"],f"verified-potential-{dep}-{p[0]}-{p[1]}.npz")
            if not np.array_equal(prev["nodes"],xyz):raise ArithmeticError("warm nodal chart changed")
            ans=solve_one(out,dep,tet,xyz,idx,box,b,p,q,runs,(free if scope=="free" else cone),prev,scope)
            final.append(ans)
    (out/"summary.json").write_text(json.dumps(dict(results=final,seconds=time.perf_counter()-start),indent=2))
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
