"""Resolve five actual 31b3 curvature spans with tangential subtraction and true point witnesses."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def load(n):
    p=Path(__file__).with_name(n+".py");s=importlib.util.spec_from_file_location(n,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

old=load("3f95_r262_ascending_903c_three_cells")
c,F,I=old.c,old.F,old.I
K=float(np.nextafter(8.69,-np.inf))
FIELD="31b34f347273c8d3e2ba9f523ee547c59f9eb705637734a5d266acf2d6e49034"
COEF="4f61977ea8808b6fe609ac2b9c3d9ea9713ea7b9e7143538590213ebd1d6bf51"
PARENT="6f55204efd2861dcb7c51451180789177c45dda4a1f7b9f5c47c788a83e0be23"
OLD="da68de42367e803446feaffa9129058242e1a400bb249f314a77bbf3b502a587"
COUNTS={57:34,60:27,61:1,62:38,63:20}

def mid(vec):
    return np.stack([(a+b)*.5 for a,b in vec],axis=-1)


def data(js):
    V,U=js[1,0],js[0,1]
    N=I.cross(U,V);area=I.iroot(I.normsq(N))
    if np.min(area[0])<=0:return None
    tangent=np.stack((mid(V),mid(U)),axis=1)
    metric=tangent@tangent.swapaxes(1,2)
    I0=(I.normsq(V),I.dot(V,U),I.normsq(U))
    II=[]
    for key in ((2,0),(1,1),(0,2)):
        a=js[key]
        co=np.linalg.solve(metric,(tangent@mid(a)[...,None]))[...,0]
        corrected=[F.sub(e,F.add(F.mul(F.pt(co[:,0]),v),F.mul(F.pt(co[:,1]),u)))
                   for e,v,u in zip(a,V,U,strict=True)]
        # Both numerator forms equal N dot a at every actual point in the cell.
        direct=I.dot(N,a);alt=I.dot(N,corrected)
        intersect=(np.maximum(direct[0],alt[0]),np.minimum(direct[1],alt[1]))
        if np.any(intersect[0]>intersect[1]):raise ArithmeticError("Disjoint equal physical second forms")
        II.append(F.div(intersect,area))
    return I0,II


def sylvester(forms):
    metric,ii=forms
    lowest=np.inf
    for sign in (1.,-1.):
        a,b,d=[F.add(F.mul(F.pt(K),v),F.mul(F.pt(sign),w)) for v,w in zip(metric,ii,strict=True)]
        det=F.sub(F.mul(a,d),I.square(b))
        lowest=min(lowest,float(np.min(a[0])),float(np.min(d[0])),float(np.min(det[0])))
    return lowest


def point_witness(forms):
    E,B,G=forms[0];l,m,n=forms[1]
    def matrix(a,b,c):
        return np.stack((np.stack(((a[0]+a[1])/2,(b[0]+b[1])/2),axis=-1),
                         np.stack(((b[0]+b[1])/2,(c[0]+c[1])/2),axis=-1)),axis=1)
    chol=np.linalg.cholesky(matrix(E,B,G))
    inv=np.linalg.inv(chol)
    vals,vec=np.linalg.eigh(inv@matrix(l,m,n)@inv.swapaxes(1,2))
    roots=np.argmax(abs(vals),axis=1)
    r=vec[np.arange(len(vals)),:,roots]
    p,q=np.linalg.solve(chol.swapaxes(1,2),r[...,None])[...,0].T
    # These Rayleigh rays can be arbitrary literal dyadics. The eigenvectors
    # only suggest good ones; the final value is bounded by the interval forms.
    pp,qq=I.square(F.pt(p)),I.square(F.pt(q))
    pq=F.mul(F.pt(2.),F.mul(F.pt(p),F.pt(q)))
    def form(a,b,c):return F.add(F.add(F.mul(pp,a),F.mul(pq,b)),F.mul(qq,c))
    quot=F.div(form(l,m,n),form(E,B,G))
    lb=np.maximum(0.,np.maximum(quot[0],-quot[1]))
    j=int(np.argmax(lb))
    return [float(lb[j]),j,float(p[j]).hex(),float(q[j]).hex()]


BD_FIELD="bd7fd51af7caca0d200215ebaa35d7901a0111182230f1999fe451667d340b5e"
BD_COEF="d641deff9ed1e0d54106ba25b221b722b98a8aee4e150b8ec4cc32eff2580aff"
BD_OLD="5a4397261afc2fe178e88d49351859e86e62e707ab087df07c5381cc0c74db4f"


def main(o):
    literal=F.sha(o.field)
    if literal==BD_FIELD:
        field,coef0,parent,previous=BD_FIELD,BD_COEF,FIELD,BD_OLD
        roots={57:39,61:4,62:77,63:26}
        expected_leaves=1029;label="bd7f"
    elif literal==FIELD:
        field,coef0,parent,previous=FIELD,COEF,PARENT,OLD
        roots=COUNTS
        expected_leaves=2250;label="31b3"
    else:
        raise ValueError("No published coverage parameters for this physical field")
    prior=json.loads(o.original.read_bytes())
    if (F.sha(o.original)!=previous or literal!=field or F.sha(o.base)!=old.BASE or prior["field"]!=field
        or prior["source"]!=F.sha(Path(c.__file__)) or prior["coefficient"]!=coef0
        or prior["nested_parent"]["field"]!=parent or prior["additive_position"]["field"]!=old.BASE):
        raise ValueError("Unregistered previous proof or literal physical coefficient group")
    tot=prior["summary"]
    if (tot["geometry_failed"]!=sum(roots.values()) or tot["metric_failed"] or tot["leaves"]!=expected_leaves
        or not (tot["W"]>.115001 and tot["rho"]>.415001 and tot["z"]>.348001 and tot["area"]>0
                and tot["norm"]<1.879499 and tot["mixed"]<3.758999 and tot["gram"]<prior["nested_parent"]["witness"])):
        raise ValueError("Different original full-domain pass and failure partition")
    # Verify the archived ordered cumulative counts against the five hard parameters.
    scan=[]
    for line in o.log.read_text().splitlines():
        if '"stage": "directed_crown_child_segment"' in line:
            z=json.loads(line[line.index("{"):]);scan.append((z["segment"],z["failures"]))
    if [i for i,_ in scan]!=list(range(64)) or [v for _,v in scan]!=np.cumsum([roots.get(i,0) for i in range(64)]).tolist():
        raise ValueError("Old unclosed roots differ from their contiguous-segment output")
    x,shape,coef,target,_=c.field_data(o.field)
    if tuple(shape)!=(64,16) or coef!=coef0 or target!=prior["observer_target"]:raise ValueError("Different coefficient semantics")
    native,_,span=c.base.coefficients(o.manifest);poly=c.exact_radial_tables(native)
    sp,auth=c.complete_spline_tables(o.field,x,shape,o.base)
    if span!=344 or json.loads(json.dumps(auth))!=prior["additive_position"]:raise ValueError("Different true full position")
    nu=8192;frame=c.true_frame(o.frame,nu);center=c.true_frame(o.frame,nu,True)
    df=F.DirectedDFT(2*nu);phase=df.phase(962,1,2*nu);right=c.base.crown()
    leaves=[];worst=[0.];sample={}
    def visit(j,depth,a,b):
        nonlocal worst
        t=Q(j,2**depth);h=Q(1,2**depth)
        jets=c.physical(a,b,right,frame,df,phase,nu,t,h)
        forms=data(jets)
        margin=sylvester(forms) if forms is not None else -1.e100
        if margin>0:
            leaves.append((j,depth,margin,"paid"));return
        # At sufficiently narrow cells distinguish a true upper-budget violation
        # from interval overestimation. No positive claim can use this witness.
        if depth>=12:
            tm=t+h/2
            pj=c.physical(c.evaluate_control(a,Q(1,2)),c.evaluate_control(b,Q(1,2)),
                          right,center,df,phase,nu,tm,Q(0),True)
            point_forms=data(pj)
            if point_forms is None:raise ArithmeticError("A true point conflicts with the covered area lower bound")
            lower=point_witness(point_forms)
            witness=[lower[0],float(tm).hex(),*lower[1:]]
            if witness[0]>worst[0]:worst=witness
            root=int(t*64)
            if root not in sample or witness[0]>sample[root][0]:sample[root]=witness
            if Q.from_float(witness[0])>Q("8.69"):
                leaves.append((j,depth,margin,"over-budget"));return
        if depth==o.depth:
            leaves.append((j,depth,margin,"open"));return
        a0,a1=c.split(a);b0,b1=c.split(b)
        visit(j*2,depth+1,a0,b0);visit(j*2+1,depth+1,a1,b1)
    for i in roots:
        visit(i,6,old.select(poly,i,6),sp[i])
        print(json.dumps(dict(stage="actual_"+label+"_projected_curvature_root",root=i,
              global_witness=worst,root_witness=sample.get(i),leaves=len(leaves),
              closed=sum(z[3]=="paid" for z in leaves))),flush=True)
    for root in roots:
        bounds=sorted((j<<(o.depth-d),(j+1)<<(o.depth-d)) for j,d,k,state in leaves if j//(1<<(d-6))==root)
        if (bounds[0][0]!=root<<(o.depth-6) or bounds[-1][1]!=(root+1)<<(o.depth-6)
            or any(a[1]!=b[0] for a,b in zip(bounds,bounds[1:]))):
            raise ArithmeticError("The replacement intervals are incomplete")
    counts={state:sum(a[3]==state for a in leaves) for state in ("paid","over-budget","open")}
    result=dict(original=previous,field=field,base=old.BASE,coefficient=coef0,target=target,original_pending=roots,
                nu=nu,source=F.sha(Path(__file__)),physical_kernel=F.sha(Path(c.__file__)),frame=F.sha(o.frame),
                coverage=counts,leaves=len(leaves),closed_cell_boxes=nu*counts["paid"],true_lower=worst,
                root_lower=sample,minimum_margin=min(z[2] for z in leaves),original_whole_paid=counts["paid"]==len(leaves))
    o.out.write_text(json.dumps(result,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="whole_"+label+"_projected_physical_curvature",**result,receipt=F.sha(o.out))),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("manifest","frame","original","log","field","base","out"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--depth",default=16,type=int)
    o=p.parse_args()
    if not 14<=o.depth<=18:raise ValueError("Bounded replacement depth required")
    main(o)
