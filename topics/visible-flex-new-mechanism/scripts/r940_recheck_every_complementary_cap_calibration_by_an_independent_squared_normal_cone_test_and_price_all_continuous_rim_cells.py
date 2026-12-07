"""Replay every retained scalar field with an exact squared cone inequality and independently price all rim angles."""
import hashlib,io,itertools,json,math,sys,time,zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np
Q=6553600
def load_members(filename,desc):
    data=Path(filename).read_bytes()
    if len(data)!=desc[0] or hashlib.sha256(data).hexdigest()!=desc[1]:raise ArithmeticError("archive digest mismatch")
    return zipfile.ZipFile(io.BytesIO(data))
def member(z,name):
    matches=[k for k in z.namelist() if Path(k).name==name]
    if len(matches)!=1:raise ArithmeticError("archive member missing or ambiguous: "+name)
    with np.load(io.BytesIO(z.read(matches[0]))) as f:return {k:f[k] for k in f.files}
def cone_ok(g,n,M):
    x,y,z=(int(i) for i in g);g2=x*x+y*y+z*z
    if g2<=M*M:return True
    a,b,c,e=(int(i) for i in n);a2=a*a+b*b+c*c
    if a2<=e*e:return False
    dot=abs(a*x+b*y+c*z);cross2=a2*g2-dot*dot
    alpha=dot*dot*(a2-e*e);beta=e*e*cross2;gamma=a2*a2*(g2-M*M)
    margin=alpha-beta-gamma
    return margin>=0 and margin*margin>=4*beta*gamma
def integer_sqrt(a,upper):
    ans=np.floor(np.sqrt(a.astype(float))).astype(np.int64)
    ans-=ans**2>a;ans+=(ans+1)**2<=a
    if np.any(ans**2>a) or np.any((ans+1)**2<=a):raise ArithmeticError("sqrt enclosure")
    return ans+((ans**2!=a) if upper else 0)
def main(cfg,out):
    tic=time.perf_counter();n=1024;dep=7;stride=129;h=16*Q//128
    archives={k:load_members(k+".zip",val) for k,val in cfg["archives"].items()}
    cone=member(archives["cones"],"true-normal-cones-and-hard-only-cubes-7.npz")
    bank=member(archives["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    cells=cone["cube_indices"];box=set(map(tuple,cells));cone_active=cone["tet_cone"][:,0].astype(bool)&~np.repeat(cone["hard_only"],6).astype(bool)
    normals=cone["tet_cone"][:,1:][cone_active];steps=[]
    for order in itertools.permutations(range(3)):
        a=np.zeros((4,3),np.int64)
        for j,k in enumerate(order):a[j+1]=a[j];a[j+1,k]+=1
        steps.append(a)
    verts=cells[:,None,None,:]+np.array(steps)
    tags=(verts[...,0]*stride+verts[...,1])*stride+verts[...,2]
    codes,inverse=np.unique(tags,return_inverse=True);ids=inverse.reshape(-1,4)
    X=((117*bank["X"][-1]+8*bank["X"][-2])*Q+6250000000)//12500000000
    eNum=(117*bank["eX_N"][-1,:,0]+8*bank["eX_N"][-2,:,0])*Q
    BR=int(bank["cell_derivative_upper"][-1,2]);BU=int(bank["cell_derivative_upper"][-1,3])
    E=(eNum+12500000000-1)//12500000000+math.ceil(Fraction(8*117*BR*Q,2*125**2*64**2*10**8))+1
    xx=X+8*Q;i,rem=np.divmod(xx,h);axis=np.argsort(-rem,axis=1,kind="stable");vv=i.copy();jj=[]
    for k in range(4):
        tag=(vv[:,0]*stride+vv[:,1])*stride+vv[:,2]
        ix=np.searchsorted(codes,tag)
        if np.any(ix>=len(codes)) or not np.array_equal(codes[ix],tag):raise ArithmeticError("missing spatial node")
        jj.append(ix)
        if k<3:vv[np.arange(n),axis[:,k]]+=1
    rim=np.column_stack(jj);rr=np.take_along_axis(rem,axis,axis=1)
    weights=np.column_stack([h-rr[:,0],rr[:,0]-rr[:,1],rr[:,1]-rr[:,2],rr[:,2]])
    for x,e in zip(xx,E):
        if any(q not in box for q in itertools.product(*[range(int(v-e)//h,int(v+e)//h+1) for v in x])):raise ArithmeticError("uncertain endpoint beyond volume")
    dx=X[:,None]-X[None,:];d2=np.sum(dx**2,axis=2)
    low=np.maximum(0,integer_sqrt(d2,False)-E[:,None]-E[None,:])
    up=integer_sqrt(d2,True)+E[:,None]+E[None,:]
    ff=up.copy()
    for shift in range(1,129):ff=np.maximum(ff,np.roll(up,(-shift,-shift),(0,1)))
    reports=[];pairslope_count=0
    for key,patterns in cfg["fields"].items():
        for name in patterns:
            p=member(archives[key],name);nod=p["nodes"];icode=(nod[:,0]*stride+nod[:,1])*stride+nod[:,2]
            if not np.array_equal(codes,icode):raise ArithmeticError("changed material tetrahedra")
            a=p["integer_potential"];df=np.diff(a[ids],axis=1);M=int(p["edge_norm_ceil"]);S=int(p.get("global_spatial_norm_ceil",M))
            if M<=0 or np.max(abs(df))>=10**9 or np.max(np.sum(df**2,axis=1))>S*S:raise ArithmeticError("invalid full spatial norm")
            d=df[cone_active];costly=np.sum(d*d,axis=1)>M*M
            if not all(cone_ok(g,v,M) for g,v in zip(d[costly],normals[costly])):raise ArithmeticError("field does not meet the exact angular-normal test")
            val=(a[rim]*weights).sum(axis=1)
            test=(abs(val[:,None]-val[None,:])-S*(E[:,None]+E[None,:]))//M
            low=np.maximum(low,test);reports.append([name,M,S,int(costly.sum())]);pairslope_count+=len(d)
    # The comparison curve from the independent native-arc certificate pays all
    # pairs whose separation, including both endpoint half-cells, is <=113 steps.
    ix=np.arange(n);delta=np.abs(ix[:,None]-ix[None,:]);delta=np.minimum(delta,n-delta)
    r,c=np.triu_indices(n,1);non=(delta[r,c]+1>113);r,c=r[non],c[non]
    pi_hi=Fraction(355,113);P=Fraction(3999,1000);arc=math.ceil(2*P*pi_hi/n*Q)
    phase_charge=math.ceil(Fraction(BU*Q,10**8)*(2*pi_hi/n)**2/4)
    margin=low[r,c]-ff[r,c]-2*arc-phase_charge
    k=np.argmin(margin)
    total=len(r);remaining=int((margin<0).sum())
    np.savez_compressed(out/"independently-replayed-all-phase-free-cap-prices.npz",X=X,E=E,lower=low,upper=ff,
        nonlocal_i=r,nonlocal_j=c,margin=margin,Q=Q,nearest_angle_window=113)
    res=dict(fields=len(reports),possible_true_free_tetrahedra=len(normals),field_tetrahedron_checks=pairslope_count,
        nonlocal_pairs=total,cleared=total-remaining,undecided=remaining,min_margin_units=int(margin[k]),
        min_pair=[int(r[k]),int(c[k])],arc_units=arc,phase_units=phase_charge,
        margin_quantiles=[int(z) for z in np.quantile(margin,[0,.01,.1,.5,1])],
        certified_lipschitz_fields=reports,seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(res,indent=2))
    print("REPLAY_ALL_TRUE_COMPLEMENTARY_DISTANCES",json.dumps({k:v for k,v in res.items() if k!="certified_lipschitz_fields"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
