"""Certify global one-Lipschitz potentials after level-dependent rescaling on the true complementary cap."""
import ast,itertools,json,math,time
from pathlib import Path
import numpy as np
from flint import arb
from prepare_oblique import Q,grid_endpoint
PERMS=list(itertools.permutations(range(3)))
DEN=2**42
def mesh():
    tree=ast.parse(Path("tangent.certificate.py").read_text())
    fs=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=="make_shell"]
    exec(compile(ast.Module(fs,[]),"actual-physical-shell.py","exec"),globals())
def actual_norms(diff,co):
    result=np.empty(len(co),np.int64)
    for z,((a,b,c),(_,x,y,w,e)) in enumerate(zip(diff,co)):
        a,b,c,x,y,w,e=map(int,(a,b,c,x,y,w,e));gg=a*a+b*b+c*c;nn=x*x+y*y+w*w
        if nn>e*e:
            dot=abs(a*x+b*y+c*w);u=max(0,nn*gg-dot*dot)
            cs=math.isqrt(u);cs+=cs*cs<u
            normal=max(0,(dot*math.isqrt(nn-e*e)-cs*e)//nn)
            gg-=normal*normal
        sz=math.isqrt(gg);result[z]=sz+(sz*sz<gg)
    return result
def physical_margins(files):
    tables=[]
    for t in ("3-5","31-50"):
        p=np.load(next(Path("angles").rglob("continuous-residual-angle-rectangles-"+t+"-4096.npz")))
        i,j=p["i"],p["j"];target=(p["upper_center_chord"]+int(p["endpoint_cover_cost"]))*Q
        sc=int(p["scale"]);target=(target+sc-1)//sc
        keep=np.load(next(Path("half").rglob("half-plane-and-axial-"+t+".npz")))["proof_type"][i//8,j//8]==0
        low=p["lower_center_cap"]*Q//sc;tables.append(dict(i=i[keep],j=j[keep],target=target[keep],lower=low[keep]))
    return tables
def main():
    mesh();cfg=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True);tick=time.perf_counter()
    nr=4096;info=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")))
    dep=int(info["depth"]);cubes=info["cube_indices"];cones=info["cone"];h=16*Q//(1<<dep)
    xyz,alltet,codes=make_shell(cubes,dep);box=set(map(tuple,cubes));active=cones[:,0]!=0;cone=cones[active];tet=alltet[active]
    dom=np.load(next(Path("world").rglob("entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz")))
    coarse,_,ci=make_shell(dom["cube_indices"],dep-1);stride=(1<<(dep-1))+1
    def ids(cloud):
        c=(cloud[:,0]*stride+cloud[:,1])*stride+cloud[:,2];ix=np.searchsorted(ci,c)
        if not np.array_equal(coarse[ix],cloud):raise ArithmeticError("missing coarse world vertex")
        return ix
    lo,hi=ids(xyz//2),ids((xyz+1)//2);rim=[];weights=[];eb=[]
    for i in range(nr):
        v,w,e,_=grid_endpoint(None,88,arb(128)*(2*i+1)/nr,0,box,dep,codes,xyz)
        rim.append(v);weights.append(w);eb.append(e)
    rim=np.array(rim);weights=np.array(weights);eb=np.array(eb)
    files=sorted(Path("oldloads").rglob("calibration-*.npz"))+sorted(Path("world").rglob("verified-Enneper-free-tangent-potential-*.npz"))
    tables=physical_margins(files);history=[];nb=cfg["bins"]
    for f in files:
        z=np.load(f)
        if not np.array_equal(z["nodes"],coarse):raise ArithmeticError("incoming integer material field does not match the initial reference")
        p=z["integer_potential"];y=p[lo]+p[hi];vertex=y[tet];df=np.diff(vertex,axis=1)
        norm=actual_norms(df,cone);worst=int(norm.max());sp=int(z["global_spatial_norm_ceil"])
        # The doubled piecewise-affine values have the unaltered integer edge increments
        # on a Freudenthal dyadic refinement. Verify their full spatial upper bound too.
        all_diff=np.diff(y[alltet],axis=1)
        if np.max(abs(all_diff))>10**9 or int(np.sum(all_diff*all_diff,axis=1).max())>sp*sp:raise ArithmeticError("ambient endpoint norm was lost under prolongation")
        mi=int(y.min())-1;bwidth=(int(y.max())+2-mi+nb-1)//nb
        left=(vertex.min(axis=1)-mi)//bwidth;right=(vertex.max(axis=1)-mi)//bwidth
        if right.max()>=nb:raise ArithmeticError("incomplete level partition")
        bound=np.zeros(nb,np.int64)
        for shift in range(int((right-left).max())+1):
            ix=left+shift;mask=ix<=right;np.maximum.at(bound,ix[mask],norm[mask])
        # Retain positive slopes even outside the occupied range, with a global 4x cap.
        # A slope is a rational multiple of 2^-42, always rounded downward.
        divisor=np.maximum(bound,max(1,(worst+3)//4));slopes=[DEN//int(v) for v in divisor]
        total=[0]
        for slope in slopes:total.append(total[-1]+h*bwidth*slope)
        def composed(raw):
            raw=int(raw);k=max(0,min(nb-1,(raw-mi*h)//(bwidth*h)))
            return total[k]+(raw-(mi+k*bwidth)*h)*slopes[k]
        pay=(y[rim]*weights).sum(axis=1)
        yl=np.array([composed(int(a)-sp*int(e))//DEN for a,e in zip(pay,eb)],np.int64)
        yu=np.array([-((-composed(int(a)+sp*int(e)))//DEN) for a,e in zip(pay,eb)],np.int64)
        before=[];after=[]
        for row in tables:
            i,j=row["i"],row["j"];before.append(int(np.sum(row["target"]>row["lower"])))
            lower=np.maximum(yl[i]-yu[j],yl[j]-yu[i]);row["lower"]=np.maximum(row["lower"],lower)
            after.append(int(np.sum(row["target"]>row["lower"])))
        np.savez_compressed(out/("certified-range-dependent-"+f.stem+".npz"),lower_rim=yl,upper_rim=yu,
             level_tangent_norm=bound,field_min=mi,field_step=bwidth,integer_slope=slopes,slope_denominator=DEN,nr=nr,Q=Q)
        rec=dict(source=f.name,previous=before,remaining=after,maximum=worst,occupied_levels=int((bound!=0).sum()))
        history.append(rec);print("ACTUAL_RANGE_DEPENDENT_CAP_DISTANCE",json.dumps(rec),flush=True)
    for label,row in zip(["3-5","31-50"],tables):
        np.savez_compressed(out/("level-dependent-remaining-Enneper-rim-"+label+".npz"),**row,Q=Q,n=nr)
    print("LEVEL_DEPENDENT_CAP_FINAL",json.dumps([int(np.sum(d["target"]>d["lower"])) for d in tables]),time.perf_counter()-tick,flush=True)
    (out/"recalibrated-Enneper-distance-fields-and-whole-rim-summary.json").write_text(json.dumps(history,indent=2))
if __name__=="__main__":main()
