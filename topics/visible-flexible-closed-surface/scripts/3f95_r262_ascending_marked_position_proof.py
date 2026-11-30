"""Compare two different complete ascending positions in the identical authenticated 56a9 material chart."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
import math
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
from mpmath import iv

def load(n):
    p=Path(__file__).with_name(n+".py");s=importlib.util.spec_from_file_location(n,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

A=load("3f95_r262_ascending_angular_certificate")
P=load("3f95_r262_ascending_31b_projected_curvature")
c,F,I,b=A.c,A.F,A.I,A.base
CHART="56a949339562948d17036b2147ddce1346a21b401880ca4ecaf594ce4114d587"
OLD_COEF="9ecc7722bec424c75a835a8b8d9ca70854a5078a461754ca2515ebd766aacea7"
FR4096="5a642b771439799ec13dd279145de1e8d599dee6639d6c8418de88575f2ad304"
FR181="f2776409256a7ac1486aa7f6d00d3e5fab74b9f4d9cd39ff7a3a9a2dc6c38093"
MAN="7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e"
TARGET="a1b9686566539dd1d595ff96608057b969af516f55af9f0efa0e5b16e7da36e0"

def geometry(j):
    m=c.G.raw_measure(j,P.K)
    margin=m["raw_K_Sylvester_min"]
    if margin<=0:
        form=P.data(j)
        if form is not None:margin=max(margin,P.sylvester(form))
    xyz=j[0,0];n=I.cross(j[0,1],j[1,0]);rho=I.iroot(I.add(I.square(xyz[0]),I.square(xyz[1])))
    flow=F.add(F.mul(F.sub(F.pt(1.),F.div(b.box(b.R),rho)),I.add(F.mul(xyz[0],n[0]),F.mul(xyz[1],n[1]))),
               F.mul(c.G.vertical_flow(xyz[2]),n[2]))
    support=F.div(flow,I.iroot(I.normsq(n)))
    obs=dict(W=float(np.min(support[0])),rho=float(np.min(rho[0])),z=m["z"],area=m["area"],
             sylvester=margin,norm=m["norm"],mixed=m["mixed"])
    good=(obs["W"]>.115001 and obs["rho"]>.415001 and obs["z"]>.348001 and obs["area"]>0 and
          obs["sylvester"]>0 and obs["norm"]<1.879499 and obs["mixed"]<3.758999)
    return good,obs


def main(o):
    meta=json.loads(o.history.read_bytes())
    rows=meta["history"]
    if not rows:
        print(json.dumps(dict(stage="zero_new_physical_positions_on_known_chart",physical=meta["parent"],chart=meta["chart"])))
        return
    if not 6<=o.depth<=17:raise ValueError("Invalid radial subdivision depth")
    base=Path(meta["base_path"]);orig=Path(meta["parent_path"]);field=o.history.parent/rows[-1]["path"]
    if (F.sha(base)!=P.old.BASE or F.sha(orig)!=P.PARENT or F.sha(field)!=rows[-1]["physical"] or
        F.sha(field)==F.sha(orig) or F.sha(o.chart)!=CHART or meta["target"]!=TARGET or
        F.sha(o.frame)!=FR4096 or F.sha(o.reference_frame)!=FR181 or F.sha(o.manifest)!=MAN):
        raise ValueError("Different real marked parent, physical field, or continuous angular input")
    nu=4096
    cm=c.true_frame(o.frame,nu,True);wf=c.true_frame(o.frame,nu);right=b.crown()
    df=F.DirectedDFT(2*nu);phase=df.phase(962,1,2*nu)
    native,_,span=b.coefficients(o.manifest)
    if span!=344:raise ValueError("Different true inlet")
    raw=c.exact_radial_tables(native);pieces=c.subcells(raw,6)
    x0,shape,co0,tg,_=c.field_data(orig);x,sh,co,target,_=c.field_data(field)
    if (shape!=sh or tuple(shape)!=(64,16) or co0!=OLD_COEF or co!=rows[-1]["coefficient"] or
        tg!=TARGET or target!=TARGET):raise ValueError("Changed physical coefficient identity")
    old,auth0=c.complete_spline_tables(orig,x0,shape,base)
    current,auth=c.complete_spline_tables(field,x,sh,base)
    chart=A.maps.Chart(c,o.chart,CHART,F.sha(orig),co0,F.sha(base),TARGET,nu)
    lo,hi=native;refs=np.zeros((3,3,961,2))
    for axis in range(3):
        factor=np.full(961,-2. if axis==1 else 2.);factor[0]=0. if axis==1 else 1.
        refs[:,axis,:,0],refs[:,axis,:,1]=F.mul((lo[:,::3,axis,int(axis==1)],hi[:,::3,axis,int(axis==1)]),F.pt(factor))
    kernel=NS(F=F,I=I,true_frame=c.true_frame,base=b)
    ref=A.corr.exact_references(kernel,c.bpair(refs),o.reference_frame);ids=np.arange(181)
    # Native (s,u) is a common label for exactly the same material (s,u+b)
    # in both members because the chart below is fixed independently of XYZ.
    ts={Q(105,128),Q(.5),Q.from_float(.8734899475524476)}
    for z in rows:
        ts.update(Q.from_float(v["gram_at"][0]) for v in z["observations"])
    ts.update(map(Q,o.probe))
    lower=0.;where=None
    for t in sorted(ts):
        if not 0<=t<=1:raise ValueError("A material comparison point is outside the domain")
        i=min(int(t*64),63)
        a=c.physical(c.evaluate_control(raw,t),c.evaluate_control(old[i],t*64-i),right,cm,df,phase,nu,t,Q(0),True)
        gt=b.metric_boxes(b.physical(ref,right,t,Q(0)),ids,t,Q(0))
        z=c.relative(chart.transform(a,t,Q(0),True),gt,lower=True)
        if z>lower:lower=z;where=float(t).hex()
    if lower<=.0302:raise ArithmeticError("Expected a physical witness on the authenticated marked parent")
    goal=math.nextafter(lower,-math.inf);du=F.ivbox(iv.pi/(6*nu))[1]
    stats=dict(leaves=0,boxes=0,metric_failed=0,geometry_failed=0,upper=0.,max_depth=0)
    limits={};failed=[]
    def visit(j,depth,a,sp):
        t=Q(j,1<<depth);h=Q(1,1<<depth)
        native_jets=c.physical(a,sp,right,wf,df,phase,nu,t,h)
        gj=b.physical(ref,right,t,h);gt=b.metric_boxes(gj,ids,t,h)
        marked=chart.transform(native_jets,t,h)
        upper=c.relative(marked,gt)
        ok,geo=geometry(native_jets)
        if upper>=goal and t*c.L>=Q(".0002") and (1-t-h)*c.L>=Q(".0002"):
            tm=t+h/2
            pt=c.physical(c.evaluate_control(a,Q(1,2)),c.evaluate_control(sp,Q(1,2)),right,cm,df,phase,nu,tm,Q(0),True)
            mg=chart.transform(pt,tm,Q(0),True);g0=b.metric_boxes(b.physical(ref,right,tm,Q(0)),ids,tm,Q(0))
            upper=min(upper,A.centered(marked,mg,gj,g0,gt,b.box(c.L*h/2)[1],du))
        if (ok and upper<goal) or depth==o.depth:
            stats["leaves"]+=1;stats["boxes"]+=nu;stats["upper"]=max(stats["upper"],upper)
            stats["max_depth"]=max(stats["max_depth"],depth)
            stats["metric_failed"]+=int(upper>=goal);stats["geometry_failed"]+=int(not ok)
            for k,v in geo.items():limits[k]=(max if k in ("norm","mixed") else min)(v,limits.get(k,v))
            if (not ok or upper>=goal) and len(failed)<12:failed.append([j,depth,upper,geo])
            return
        al,ar=c.split(a);bl,br=c.split(sp)
        visit(2*j,depth+1,al,bl);visit(2*j+1,depth+1,ar,br)
    for i,(a,sp) in enumerate(zip(pieces,current,strict=True)):
        visit(i,6,a,sp)
        print(json.dumps(dict(stage="true_56a9_moved_physical_root",root=i,**stats)),flush=True)
    strict=not stats["metric_failed"] and not stats["geometry_failed"] and stats["upper"]<lower
    result=dict(original_physical=F.sha(orig),physical=F.sha(field),coefficient=co,base=F.sha(base),
                chart=chart.identity,target=TARGET,parent_point_lower=lower,parent_t=where,
                actual_complete_additive=[auth0,auth],bounds=limits,summary=stats,examples=failed,strict=strict,
                physical_kernel=F.sha(Path(c.__file__)),marked_kernel=F.sha(Path(A.__file__)),
                projected_II=F.sha(Path(P.__file__)),source=F.sha(Path(__file__)))
    o.out.write_text(json.dumps(result,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="whole_same_56a9_chart_new_physical_position",**result,receipt=F.sha(o.out))),flush=True)
    if not strict:raise ArithmeticError("Some complete physical geometry or comparison boxes remain open")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("manifest","history","chart","frame","reference-frame","out"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--depth",type=int,default=15);p.add_argument("--probe",type=float,action="append",default=[])
    main(p.parse_args())
