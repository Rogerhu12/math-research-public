"""Join the exact rotational realization of the original metric to a finite polar cap."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import argparse,json,hashlib
import numpy as np
from affine_macro_cartan import field_data,fl
from affine_macro_polynomials import background,atoms

LEFT1=[0,1,0,-6,8,-3]
LEFT2=[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)]
FIELD="7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c"
METRIC="c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159"

def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def read(p):return json.loads(p.read_bytes())
def upper(x):
    f=float(x)
    while Q(f)<x:f=float(np.nextafter(f,np.inf))
    return f
def lower(x):return -upper(-x)
def add(p,q):
    a=[Q(0)]*max(len(p),len(q))
    for j,v in enumerate(p):a[j]+=v
    for j,v in enumerate(q):a[j]+=v
    return a
def sc(p,k):return [k*v for v in p]
def deriv(p):return [j*v for j,v in enumerate(p) if j] or [Q(0)]
def mulr(p,r,h):return add(sc(p,r),[Q(0)]+sc(p,h))
def aff(p,l,h):return [sum(v*comb(n,j)*l**(n-j)*h**j for n,v in enumerate(p) if j<=n) for j in range(len(p))]
def size(p):
    d=len(p)-1
    return max(abs(sum(p[j]*Q(comb(i,j),comb(d,j)) for j in range(i+1))) for i in range(d+1))
def polynomial(left,right,h):
    a,b,c=left;A,B,C=right
    p=[a,h*b,h*h*c/2]
    e0=A-sum(p);e1=h*B-p[1]-2*p[2];e2=h*h*C-2*p[2]
    return p+[10*e0-4*e1+e2/2,-15*e0+7*e1-e2,6*e0-3*e1+e2/2]

def quarters(a):
    patches=[a]
    for step in range(2):
        children=[]
        for patch in patches:
            rows=[patch]
            while len(rows[-1])>1:rows.append([(x+y)/2 for x,y in zip(rows[-1],rows[-1][1:])])
            children.extend(([row[0] for row in rows],[row[-1] for row in reversed(rows)]))
        patches=children
    return max(max(map(abs,p)) for p in patches)

def square_root_up(q):
    import math
    v=math.sqrt(float(q))
    while Q(v)**2<q:v=float(np.nextafter(v,np.inf))
    return Q(v)

def bound_atom(r,h,jets0,jets1,freq,axis,pole,lb,wb):
    # Subtract the exact polar affine background and constant pole before differentiating.
    # Each slot is (value, u_r, u_theta/r, Euclidean-polar Hessian rr, rt, tt).
    box=[[Q(0) for _ in range(6)] for _ in range(3)]
    for j,(ax,k) in enumerate(zip(axis,freq)):
        L=list(map(Q,jets0[:,j]));R=list(map(Q,jets1[:,j]))
        if ax<2 and k==1:
            L[0]-=r;R[0]-=r+h;L[1]-=1;R[1]-=1
        if ax==2 and not k:
            L[0]-=pole;R[0]-=pole
        if any(L) or any(R):
            p=polynomial(L,R,h)
        else:p=[Q(0)]
        if ax==2 and not k:p=add(p,lb)
        if not any(p):continue
        pr=sc(deriv(p),1/h);prr=sc(deriv(pr),1/h);rp=mulr(pr,r,h)
        a=(size(p),size(pr),k*size(p)/r,size(prr),k*size(add(rp,sc(p,-1)))/r**2,size(add(rp,sc(p,-k*k)))/r**2)
        for z,v in enumerate(a):box[ax][z]+=v
    eta=sum(box[ax][j] for ax in (0,1) for j in (1,2))
    Z=box[2];e=2*eta+eta**2+Z[1]**2+Z[2]**2+wb**2
    assert eta<Q(1,10) and e<Q(1,10)
    # First fundamental form >= (1-e)I, since g_target >= Euclidean polar I.
    B=[sum(box[ax][j] for ax in range(3)) for j in [3,4,5]]
    K=max(B[0]+B[1],B[2]+B[1])/(1-e)
    planar=r+h+box[0][0]+box[1][0]
    zgrad=(Z[1]+Z[2])/(1-eta)
    support=(pole-Z[0]-planar*zgrad)/square_root_up(1+zgrad**2)
    radius=square_root_up(planar**2+(pole+Z[0])**2)
    return dict(gram=e,K=K,support=support,radius=radius,horizontal_jacobian_change=eta,absolute_z_change=Z[0])

def endpoint_data(r,R,controls):
    # Exact macro function at the first genuine cap knot (r >= 1e-5).
    w,wp=background(r,r+(r/Q(10)),fl.K,R,controls)
    return Q(int(w.a[0,0]),w.den),Q(int(wp.a[0,0]),wp.den)

def main(a):
    cap=read(a.cap.with_suffix(".json"));deep=read(a.deep);orig=read(a.cap_metric);shape=read(a.cap_geometry);marked=read(a.marked)
    f,cells,ctl,knots,js,ms,hs=field_data(a.field,a.geometry)
    assert sha(a.field)==FIELD==cap["field"] and sha(a.geometry)==cap["geometry"]
    assert f["geometry"].item()==METRIC==cap["fixed_metric"]==deep["metric"]==orig["metric"]==marked["fixed_metric"]
    assert sha(a.cap)==cap["arrays"]==orig["cap"]==shape["cap"]==marked["sources"]["cap"] and shape["certificate"]==sha(a.cap_metric)
    assert sha(a.deep)=="e6f243400a8fbd3e432ee25dd1a01ad9dc0aa55d7ca9feb3d1c75e1c0aeaacdb"
    with np.load(a.cap) as z:
        r=list(map(Q,z["knots"]));J=z["jets"];odd=list(map(int,z["odd"]));even=[0,*map(int,z["even"])];pole=Q(z["pole"].item())
    freq=odd+odd+even;ax=[0]*len(odd)+[1]*len(odd)+[2]*len(even)
    assert Q(1,100000)<=r[0]<Q(2,100000) and a.outer_knot<len(r)-1
    ld=np.zeros_like(J[:,:,0]);ld[0,0]=ld[0,len(odd)]=float(r[0]);ld[0,2*len(odd)]=float(pole);ld[1,0]=ld[1,len(odd)]=1
    assert np.array_equal(ld,J[:,:,0])
    w,wp=endpoint_data(r[0],r[-1],ctl);L=r[a.outer_knot]-r[0];lift=add(sc(LEFT1,-w*L),sc(LEFT2,-wp*L*L))
    assert [(p[0],sum(p)) for p in (lift,sc(deriv(lift),1/L),sc(deriv(deriv(lift)),1/L**2))]==[(0,0),(-w,0),(-wp,0)]
    # Deep bounds from the same original metric and complete micro-template. For the
    # exact logarithmic cells w=r*a(x), x=log(r/r_i), w'=a + da/dx.
    for (l,u,c),(ll,uu,cc) in zip(cells,cells[1:]):
        assert u==ll and c[-1]==cc[0] and fl.derivative(c,u-l)[-1]==fl.derivative(cc,uu-ll)[0]
    l,u,c=cells[0];assert l==0 and c[0]==fl.AA and fl.derivative(c,u-l)[0]==-fl.AA
    l,u,c=cells[-1];ro=Q(1,100000);wm,wpm=endpoint_data(ro,r[-1],ctl)
    assert u==Q(deep["exact_cut_B"]) and ro*c[-1]==wm and c[-1]+fl.derivative(c,u-l)[-1]==wpm
    alpha=max(max(map(abs,c)) for _,_,c in cells)
    wprime=max(quarters([v+y for v,y in zip(c,fl.lift(fl.derivative(c,b-a0)))]) for a0,b,c in cells)
    micro=max(Q(deep["background_dwr"]),alpha,wprime)
    # The small final interval RO <= r <= first binary outer knot uses the macro polynomial.
    wr,wrp=background(Q(1,100000),r[0],fl.K,r[-1],ctl)
    macro_w=size([Q(int(v),wr.den) for v in wr.a[:,0]])
    macro_wp=size([Q(int(v),wrp.den) for v in wrp.a[:,0]])
    # w(0)=0 and every smooth piece has the following absolute derivative bound, hence |w|/r is also bounded.
    innerK=max(micro,macro_wp)
    wmax=max(Q(deep["background_abs_w"]),r[0]*alpha,macro_w);dz=r[0]*wmax
    inner_support=(pole-dz-r[0]*wmax)/square_root_up(1+wmax*wmax)
    inner_radius=square_root_up(r[0]**2+(pole+dz)**2)
    cuff=Q(deep["fixed_cuff_bounds"][0])
    marker_r=max(abs(Q(x))+abs(Q(y))+square_root_up(Q(R)) for (_,x,y),R in zip(marked["material_marker_positions"],marked["support_radius_squared"]))
    assert marker_r<cuff<r[0] and innerK<min(map(Q,marked["marker_curvatures"]))
    boxes=[]
    for i in range(a.outer_knot):
        l=r[i];h=r[i+1]-l
        assert list(atoms(l,l+h))==[(l,l+h)]
        wpol,_=background(l,l+h,fl.K,r[-1],ctl)
        wb=size([Q(int(t),wpol.den) for t in wpol.a[:,0]])
        local=aff(lift,(l-r[0])/L,h/L)
        boxes.append(bound_atom(l,h,J[:,:,i],J[:,:,i+1],freq,ax,pole,local,wb))
    metric=max(x["gram"] for x in boxes);K=max(x["K"] for x in boxes)
    support=min(inner_support,min(x["support"] for x in boxes));radius=max(inner_radius,max(x["radius"] for x in boxes))
    wholemetric=max(metric,Q(orig["whole_cap_Gram_upper"]));wholeK=max(K,innerK,Q(shape["shape_bounds"]["K"]))
    result=dict(source=sha(Path(__file__)),inputs={k:sha(getattr(a,k)) for k in ("cap","cap_metric","cap_geometry","deep","field","geometry","marked")},
        fixed_metric=METRIC,old_field=FIELD,old_cap=sha(a.cap),inner_disk_upper_r=str(r[0]),blend_outer_index=a.outer_knot,blend_outer_r=str(r[a.outer_knot]),
        scalar_lift_coefficients=list(map(str,lift)),old_fixed_disk_point_defect_lower=lower(w*w/(1+w*w)),new_unmarked_core_metric_error=0,
        deep_template=deep["scientific_inputs"]["template_certificate"],deep_curvature_derivative_upper=upper(Q(deep["background_dwr"])),
        microscopic_log_cells=len(cells),all_log_C1_joins=len(cells)-1,deep_constant_and_macro_joins_checked=True,log_abs_a_upper=upper(alpha),log_abs_wprime_upper=upper(wprime),macro_strip_abs_wprime_upper=upper(macro_wp),
        true_core_curvature_upper=upper(innerK),true_core_position_change_upper=upper(dz),true_flat_cuff_radius_lower=lower(cuff),marker_extent_upper=upper(marker_r),
        blend_bounds={"metric":upper(metric),"K":upper(K),"support":lower(support),"radius":upper(radius)},
        per_span=[{k:(lower(v) if k=="support" else upper(v)) for k,v in b.items()} for b in boxes],
        whole_unmarked_cap_metric_upper=upper(wholemetric),whole_unmarked_cap_K_upper=upper(wholeK),
        whole_unmarked_cap_support_lower=lower(min(support,Q(shape["shape_bounds"]["support"]))),whole_unmarked_cap_radius_upper=upper(max(radius,Q(shape["shape_bounds"]["radius"]))),
        soft_thresholds_preserved=bool(wholemetric<=Q(orig["whole_cap_Gram_upper"]) and wholeK<=Q(shape["shape_bounds"]["K"]) and support>=Q(shape["shape_bounds"]["support"]) and radius<=Q(shape["shape_bounds"]["radius"])),
        scope="The old fixed metric is realized exactly by the new rotational cap up to the first macroscopic knot, before the optional four fixed microscopic marker graphs. The signed vertical polynomial on the next spans changes only this cap; its outer two jets vanish.")
    a.out.write_text(json.dumps(result,indent=2)+"\n");print(result["blend_bounds"],result["true_core_curvature_upper"],result["soft_thresholds_preserved"],flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for s in ("field","geometry","cap","cap-metric","cap-geometry","deep","marked","out"):p.add_argument("--"+s,type=Path,required=True)
    p.add_argument("--outer-knot",type=int,default=13);main(p.parse_args())
