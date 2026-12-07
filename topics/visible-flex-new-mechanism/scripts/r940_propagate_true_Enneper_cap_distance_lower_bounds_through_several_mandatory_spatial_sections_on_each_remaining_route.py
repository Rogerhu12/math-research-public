"""Price both pieces of a cap path at the same possible physical plane crossing using integer upper/lower potentials."""
import ast,itertools,json,math,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=120
from prepare_oblique import Q,integer_point
PERMS=list(itertools.permutations(range(3)))
def make_tools():
    tree=ast.parse(Path("tangent.certificate.py").read_text())
    fn=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=="make_shell"]
    exec(compile(ast.Module(fn,[]),"whole-physical-volume.py","exec"),globals())
def exact_sixfold_section_vertices(c,tet,ce,lev):
    # For directions in {-1,0,1}^3, edge values differ by 0,1,2 or 3.
    # Six times every actual barycentric coefficient is an integer.
    # Return endpoints as barycentric coordinates relative to this single tet.
    b=[]
    for a in range(4):
        for d in range(a+1,4):
            u=ce[:,a];v=ce[:,d];h=v-u;ok=(h!=0)&((u-lev)*(v-lev)<=0)
            den=np.where(ok,h,1)
            n=np.where(ok,6*(lev-u),0)
            if np.any(n%den):raise ArithmeticError("nonintegral section coefficient")
            w=n//den;b.append((ok,a,d,w))
    for a in range(4):
        ok=ce[:,a]==lev;b.append((ok,a,a,np.zeros(len(ce),np.int64)))
    if not np.logical_or.reduce([v[0] for v in b]).all():raise ArithmeticError("uncovered section polygon")
    return b
def material_values(raw,slope,base,mi,bw,h,den):
    # Input is in sixths of an original integer potential value. Return rigorous
    # lower and upper world lattice prices. Products use arbitrary-size integers.
    code=(raw-6*mi)//(6*bw);code=np.maximum(0,np.minimum(len(slope)-1,code))
    output=[]
    for v,k in zip(raw,code):
        k=int(k);v=int(v)
        n=6*base[k]+h*(v-6*(mi+k*bw))*slope[k]
        output.append(divmod(n,6*den))
    a=np.array([v[0] for v in output],np.int64)
    return a,a+np.array([v[1]!=0 for v in output],np.int64)
def main():
    make_tools();out=Path("out");out.mkdir(exist_ok=True);cfg=json.loads(Path("input.json").read_text());now=time.perf_counter()
    fs=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")));dep=int(fs["depth"]);h=16*Q//(1<<dep)
    xyz,tet9,idx=make_shell(fs["cube_indices"],dep);tet=tet9[fs["cone"][:,0]!=0]
    co=np.load(next(Path("world").rglob("entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz")))
    v0,t0,c0=make_shell(co["cube_indices"],dep-1);stride=(1<<(dep-1))+1
    def pick(y):
        c=(y[:,0]*stride+y[:,1])*stride+y[:,2];i=np.searchsorted(c0,c)
        if not np.array_equal(v0[i],y):raise ArithmeticError("lost true reference coordinate")
        return i
    sh0,sh1=pick(xyz//2),pick((xyz+1)//2)
    n=4096;tables=[]
    for tm in ["3-5"]:
        b=np.load(next(Path("combo").rglob("complete-residual-at-4096-"+tm+".npz")))
        p=np.load(next(Path("previous").rglob("shared-section-Enneper-rim-"+tm+".npz")))
        m={(int(i),int(j)):int(v) for i,j,v in zip(p["i"],p["j"],p["lower"])}
        i,j=b["i"],b["j"];tar=b["target"];lb=np.maximum(b["cap_lower"],[m.get((int(a),int(b)),0) for a,b in zip(i,j)])
        miss=lb<tar;tables.append([i[miss],j[miss],lb[miss],tar[miss]])
    labels=np.unique(np.concatenate([y for table in tables for y in table[:2]]));rmap=np.zeros(n,np.int64);rmap[labels]=np.arange(len(labels))
    P=[];error=[]
    for k in labels:
        p,e=integer_point(88,arb(128)*(2*int(k)+1)/n,False);P.append(p);error.append(e)
    P=np.array(P);error=np.array(error)
    files=sorted(Path("oldloads").rglob("calibration-*.npz"))+sorted(Path("world").rglob("verified-Enneper-free-tangent-potential-*.npz"))
    fields=[]
    for f in files:
        ob=np.load(f);raw=ob["integer_potential"];v=raw[sh0]+raw[sh1]
        lay=np.load(next(Path("layers").rglob("certified-range-dependent-"+f.stem+".npz")))
        if len(lay["lower_rim"])!=n:raise ArithmeticError("wrong angular atlas")
        mi=int(lay["field_min"]);bw=int(lay["field_step"]);den=int(lay["slope_denominator"]);sl=list(map(int,lay["integer_slope"]));base=[0]
        for m in sl:base.append(base[-1]+h*bw*m)
        fields.append((v,sl,base,mi,bw,den,lay["lower_rim"][labels],lay["upper_rim"][labels]))
    for f in sorted(Path("combo").rglob("certified-two-mesh-combination-*.npz")):
        z=np.load(f)
        if not np.array_equal(z["nodes"],xyz):raise ArithmeticError("the new fine field belongs to a different shell")
        v=z["integer_potential"];mi=int(v.min())-1;bw=(int(v.max())-mi+401)//400;den=2**42
        levels=z["level_bounds"];glob=int(z["edge_norm_ceil"])
        sl=[den//int(x) for x in np.maximum(levels,max(1,(glob+3)//4))];base=[0]
        for m in sl:base.append(base[-1]+h*bw*m)
        fields.append((v,sl,base,mi,bw,den,z["level_price_low"][labels],z["level_price_high"][labels]))
    print("MULTIPLE_TRUE_PORTALS_AND_ALL_CERTIFIED_FIELDS",len(labels),len(fields),[len(x[0]) for x in tables],flush=True)
    # At the physical rim a geodesic of the complementary cap starts in its
    # outward tangent half-plane. Use the proven turning estimate on each leg.
    q=arb(43)/40;r=arb(4299)/10000;P0=q*(1+q*q)
    def down(v):
        a=math.floor(float(v.lower())*Q)-1
        if not arb(a)/Q<=v:raise ArithmeticError("incorrect downward steering price")
        return a
    tiers=np.array([0]+[k*Q//10 for k in (1,2,3,4,5,6,7)],np.int64)
    rim_frame=[]
    for i in labels:
        u=arb.pi()*(2*int(i)+1)/n
        S0=[(u.cos()-q*q*(3*u).cos())/(1+q*q),(u.sin()+q*q*(3*u).sin())/(1+q*q),2*q*(2*u).cos()/(1+q*q)]
        E=[(-q*u.sin()+q**3*(3*u).sin())/P0,(q*u.cos()+q**3*(3*u).cos())/P0,-2*q*q*(2*u).sin()/P0]
        rim_frame.append((S0,E))
    directions={d for a in [(1,0,0),(0,3,4),(1,2,2)] for p in set(itertools.permutations(a)) for sg in itertools.product([-1,1],repeat=3) for d in [tuple(v*t for v,t in zip(p,sg))]}
    steer=[]
    for vdir in sorted(directions):
        u=np.array(vdir,np.int64);vnorm=math.isqrt(sum(int(x)**2 for x in u));assert vnorm*vnorm==sum(u*u)
        w=[arb(int(c))/vnorm for c in u];data=[]
        for S0,E in rim_frame:
            c=sum(a*b for a,b in zip(w,S0));d=sum(a*b for a,b in zip(w,E))
            c=max(arb(0),arb(-down(-c))/Q)
            cs=min(arb(1),arb(-down(-(c*c+d*d).sqrt()))/Q);al=arb(max(0,down(cs.acos())))/Q
            row=[]
            for ti in tiers:
                x=arb(max(0,down(min(al,arb(int(ti))/Q/r))))/Q
                row.append(max(0,down(r*(x-al.sin()+(al-x).sin()))))
            data.append(row)
        steer.append((u,vnorm,(P@u)+error*vnorm,np.array(data,np.int32)))
    grid=xyz-(1<<(dep-1));hist=[]
    for vdir in cfg["directions"]:
        D=np.array(vdir,dtype=np.int64);ev=grid@D;rim_plane=P@D;de=error*sum(abs(D));cv=ev[tet]
        cvlow=cv.min(axis=1);cvhigh=cv.max(axis=1);previous=[]
        for lev in cfg["plane_lattice_indices"]:
            I=np.where((cvlow<=lev)&(cvhigh>=lev))[0];T=tet[I]
            if not len(I):continue
            opposite=[]
            for i,j,lb,tar in tables:
                s,t=rmap[i],rmap[j]
                opposite.append(np.where((lb<tar)&(((rim_plane[s]+de[s]<lev*h)&(rim_plane[t]-de[t]>lev*h))|
                    ((rim_plane[t]+de[t]<lev*h)&(rim_plane[s]-de[s]>lev*h))))[0])
            if not any(len(m) for m in opposite):continue
            sec=exact_sixfold_section_vertices(grid,T,cv[I],lev)
            # A plane at a lattice level can touch a tetrahedron at only one vertex
            # or edge. Retain a larger section polygon whenever it already contains
            # those exact barycentric vertices, and remove exact duplicates.
            vertex_codes=(xyz[:,0]*4096+xyz[:,1])*4096+xyz[:,2]
            entries=np.full((len(T),len(sec)),-1,np.int64);vcode=vertex_codes[T]
            for column,(ok,a,b,wgt) in enumerate(sec):
                entries[ok,column]=(6-wgt[ok])*vcode[ok,a]+wgt[ok]*vcode[ok,b]
            compact={}
            for krow,values in enumerate(entries):
                ids=tuple(sorted(set(int(x) for x in values if x>=0)))
                if not ids or len(ids)>4:raise ArithmeticError("invalid true section polygon")
                compact.setdefault(ids,krow)
            seen=set();representatives=[]
            for ids in sorted(compact,key=lambda k:-len(k)):
                if ids in seen:continue
                representatives.append(compact[ids]);seen.add(ids)
                for length in range(1,len(ids)):seen.update(itertools.combinations(ids,length))
            T=T[representatives];sec=exact_sixfold_section_vertices(grid,T,ev[T],lev)
            # Each coordinate interval encloses the same physical section polygon.
            def interval(val):
                vl=val[T];low=np.full(len(T),2**61,np.int64);high=-low.copy()
                for ok,a,b,w in sec:
                    raw=(6-w[ok])*vl[ok,a]+w[ok]*vl[ok,b]
                    low[ok]=np.minimum(low[ok],raw);high[ok]=np.maximum(high[ok],raw)
                return low,high
            # Strict barriers can also be seen in the actual world coordinates.
            distances=np.zeros((len(labels),len(T)),np.int32)
            for pos in range(0,len(labels),256):
                ps=P[pos:pos+256];ee=error[pos:pos+256]
                square=np.zeros((len(ps),len(T)),np.int64)
                for ax in range(3):
                    lo,hi=interval(grid[:,ax]*h)
                    dc=np.maximum(0,np.maximum(lo[None,:]-6*(ps[:,ax]+ee)[:,None],6*(ps[:,ax]-ee)[:,None]-hi[None,:]))//6
                    square+=dc*dc
                lb=np.floor(np.sqrt(square)).astype(np.int64)
                lb-=lb*lb>square
                if np.any(lb*lb>square):raise ArithmeticError("bad Euclidean chord lower price")
                distances[pos:pos+len(ps)]=lb
            portal_box=[interval(grid[:,a]*h) for a in range(3)];intervals=[]
            for vv,sl,bv,mi,bw,den,rlo,rhi in fields:
                z0,z1=interval(vv)
                a=material_values(z0,sl,bv,mi,bw,h,den)[0];b=material_values(z1,sl,bv,mi,bw,h,den)[1]
                intervals.append((a,b))
                for pos in range(0,len(labels),256):
                    row=distances[pos:pos+256]
                    np.maximum(row,rlo[pos:pos+len(row),None]-b[None,:],out=row,casting="unsafe")
                    np.maximum(row,a[None,:]-rhi[pos:pos+len(row),None],out=row,casting="unsafe")
            # Every 3-D directional support is an upper bound on forward progress
            # along the entire chosen leg, including any contact with the analytic rim.
            # The independently certified lower leg price chooses its initial steering window.
            for vec,norm,pos_hi,boost in steer:
                zl,_=interval(grid@vec*h)
                for pos in range(0,len(labels),256):
                    row=distances[pos:pos+256];count=len(row)
                    ix=np.searchsorted(tiers,row,side="right")-1
                    steering=boost[pos:pos+count][np.arange(count)[:,None],ix]
                    val=(zl[None,:]-6*pos_hi[pos:pos+count,None])//(6*norm)+steering
                    np.maximum(row,val,out=row,casting="unsafe")
            if np.min(distances)<0 or np.max(distances)>200*Q:raise ArithmeticError("distance-price integer range")
            if previous and (previous[-1][0]>=lev):raise ArithmeticError("unordered material cuts")
            for prelev,prebox,prevals,preprice in previous:
                # The earlier physical plane must genuinely separate the rim endpoint from the entire current section.
                starts=np.where(rim_plane+de<prelev*h)[0]
                if not len(starts):continue
                nold=preprice.shape[1];nv=len(T);gg=np.zeros((nold,nv),np.int64)
                for (ol,oh),(nl,nh) in zip(prebox,portal_box):
                    dis=np.maximum(0,np.maximum(ol[:,None]-nh[None,:],nl[None,:]-oh[:,None]))//6
                    gg+=dis*dis
                dist=np.floor(np.sqrt(gg)).astype(np.int64);dist-=dist*dist>gg
                if np.any(dist*dist>gg):raise ArithmeticError("middle subpath Euclidean price")
                for (ol,oh),(nl,nh) in zip(prevals,intervals):
                    np.maximum(dist,ol[:,None]-nh[None,:],out=dist)
                    np.maximum(dist,nl[None,:]-oh[:,None],out=dist)
                if dist.min()<0 or dist.max()>200*Q:raise ArithmeticError("middle price range")
                dst=dist.astype(np.int32)
                for ip in starts:
                    candidate=np.min(preprice[ip,:,None]+dst,axis=0)
                    np.maximum(distances[ip],candidate,out=distances[ip])
            previous.append((lev,portal_box,intervals,distances.copy()))
            # Adjacent physical slices and the first retained slice are enough for propagation;
            # dropping a previously used lower bound merely weakens the comparison.
            if len(previous)>3:previous.pop(1)
            old=[];new=[]
            for (i,j,lb,tar),candidates in zip(tables,opposite):
                old.append(int(np.sum(lb<tar)))
                for pos in range(0,len(candidates),1024):
                    t=candidates[pos:pos+1024];l=rmap[i[t]];r=rmap[j[t]]
                    candidate=(distances[l]+distances[r]).min(axis=1);lb[t]=np.maximum(lb[t],candidate)
                new.append(int(np.sum(lb<tar)))
            log=dict(direction=vdir,coordinate=lev,portals=len(T),previous=old,remaining=new)
            print("BOTH_SUBPATHS_THROUGH_THE_SAME_REAL_SECTION",json.dumps(log),flush=True);hist.append(log)
        for tm,(i,j,lb,tar) in zip(["3-5"],tables):
            np.savez_compressed(out/f"shared-section-Enneper-rim-{tm}.npz",i=i,j=j,lower=lb,target=tar,Q=Q,n=n)
    print("SHARED_ENNEPER_PORTAL_FINAL",json.dumps([int(np.sum(g[2]<g[3])) for g in tables]),time.perf_counter()-now,flush=True)
    (out/"physical-portal-counts-and-witnesses.json").write_text(json.dumps(hist))
if __name__=="__main__":main()
