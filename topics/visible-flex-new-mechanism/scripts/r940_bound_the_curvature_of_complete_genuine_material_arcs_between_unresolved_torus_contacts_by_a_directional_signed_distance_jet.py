"""Enclose the actual raw-material curve and use its length and curvature to test both endpoint tangent balls."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json,os,subprocess,math
import numpy as np
from flint import arb,ctx
import r940_release_the_joined_torus_world_again_in_its_true_inverse_shear_chart_under_all_registered_normals_and_the_cross_time_metric_load as pre

core=pre.core;old=pre.old;full=pre.full;exact=pre.exact;one=pre.one
UNIT=core.UNIT;R=Q(191,200);A=old.A
OUT="directed-entire-material-arcs-on-the-actual-registered-middle-torus"
PARENT="actual-material-arcs-and-integrated-normal-rotation-at-the-still-unresolved-inverse-shear-middle-feet"
def tridot(x,H,y):
    return core.dot(x,[core.dot(row,y) for row in H])
def unit(a):
    v=core.dot(a,a).sqrt()
    if not v.a[0]>0:raise ArithmeticError("unresolved directional rank")
    return [b/v for b in a]
def enclosure(a,b):
    if not a.overlaps(b):raise ArithmeticError("two directed evaluations of one material derivative disagree")
    return pre.sharp.intersect(a,b)
def directional_jet(x,dx,ddx):
    return core.Jet((x,dx,arb(0),ddx,arb(0),arb(0)))
def vmat(x,M):
    return [sum(a*A(b) for a,b in zip(x,col)) for col in M.T]
def chart_source():
    src=getsource(old.actual_materials)
    for oldtext,newtext in (
        ("w=2*arb.pi()*sum(a*int(b) for a,b in zip(p,k))","w=sum(a*int(b) for a,b in zip(p,k))*2*arb.pi()"),
        ("raw=[Q(int(x),QUANT) for x in row]","raw=row"),
        ("shift=motion.value(three,[raw],n,m)[0]","shift=spline(three,raw,n,m)"),
        ("y=[A(x+a-o) for x,a,o in zip(raw,shift,org)]","y=[x+a-A(o) for x,a,o in zip(raw,shift,org)]")):
        if src.count(oldtext)!=1:raise ArithmeticError("material formula changed")
        src=src.replace(oldtext,newtext)
    scope=dict(old.__dict__,spline=core.spline);exec(src,scope)
    return scope["actual_materials"]
def root_solver():
    src=getsource(core.signed_graph)
    tail=src[src.index("    at_guess=[]"):]
    scope=dict(core.__dict__)
    exec("def finish(raw,params,guesses,points,units,proof):\n    rawp=np.asarray(params)/UNIT\n"+tail,scope)
    return scope["finish"]
class World:
    def __init__(self):
        scope=dict(old.__dict__,__file__=core.__file__);exec(getsource(old.genuine_raw_inputs),scope)
        self.model,_,self.maps=scope["genuine_raw_inputs"]()
        self.raw=self.model.first.m.phase(Q(1,2));self.guide=full.surface.CenteredGuide(self.raw,None)
        self.chart=chart_source();self.root=root_solver()
        with np.load(one("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as su,np.load(
            one("post-interval-contact-torus-continuation.npz")) as e,np.load(one(full.F+".npz")) as f:
            cs=[su["reduced_controls"],su["complete_controls"],*e["extra_world_layers"],*f["extra_world_layers"]]
        C=np.array(pre.transfer.sum_controls(cs,6),dtype=object);M=np.eye(3,dtype=int)
        with np.load(one(pre.parent.OUTPUT+".npz")) as g,np.load(one(pre.join.OUT+".npz")) as j,np.load(one(pre.OUT+".npz")) as child:
            for layer in [g["physical_material_coefficients"],*j["physical_layers"]]:
                c=pre.previous_solver.qarray(layer[6]);m=np.eye(3,dtype=int)+c[135:]
                M=M@m;C=C@m+c[:135]
            c=pre.previous_solver.qarray(child["physical_material_coefficients"][6]);m=np.eye(3,dtype=int)+c[135:]
            self.M=M@m;self.C=C@m;self.D=c[:135]
            anchors=pre.shear.TwoAnchors(j["material"][:2]);sc=j["material_shear_coefficients"]
            self.shear=anchors.M@np.vectorize(exact.exact,otypes=[object])(sc[6])
            self.bounds=anchors.positive(sc)
    def directional(self,par,radii,dv):
        w=core.point_input(par,radii)
        v=[A(x*k) for x,k in zip(dv,core.DIMS)]
        pp=[];jets=[]
        for row,rad,(X,U,V,UU,UV,VV) in zip(par,radii,w,strict=True):
            pp.append([directional_jet(arb(int(q),int(r))/UNIT,A(a),arb(0)) for q,r,a in zip(row,rad,dv)])
            jets.append([directional_jet(x,ui*v[0]+vi*v[1],aa*v[0]**2+2*bb*v[0]*v[1]+cc*v[1]**2)
                 for x,ui,vi,aa,bb,cc in zip(X,U,V,UU,UV,VV)])
        positions=[[a.a[0] for a in x] for x in jets];rawp=np.array(par,dtype=float)/UNIT
        endpoints=[];segments=[]
        for x in positions:
            for j in range(3):
                e=[int(i==j)*A(old.STEP) for i in range(3)]
                endpoints.extend([[a+b*s for a,b in zip(x,e)] for s in (-1,1)])
                segments.append([a+arb(0,abs(b).upper()) for a,b in zip(x,e)])
        ends,pr=core.signed_data(self.raw,np.repeat(rawp,6,axis=0),endpoints)
        slab,ps=core.signed_data(self.raw,np.repeat(rawp,3,axis=0),segments)
        directions=[]
        for k,x in enumerate(jets):
            dx=[a.a[1] for a in x];dd=[a.a[3] for a in x];vv=[]
            for j in range(3):
                sm,nm,Hm=ends[6*k+2*j];sp,np_,Hp=ends[6*k+2*j+1]
                _,ns,Hs=slab[3*k+j];twice=2*A(old.STEP)
                h0=enclosure((sp-sm)/twice,ns[j])
                h1=enclosure((core.dot(np_,dx)-core.dot(nm,dx))/twice,core.dot(Hs[j],dx))
                diff=tridot(dx,[[p-m for p,m in zip(a,b)] for a,b in zip(Hp,Hm)],dx)/twice
                h2=diff+enclosure((core.dot(np_,dd)-core.dot(nm,dd))/twice,core.dot(Hs[j],dd))
                vv.append(directional_jet(h0,h1,h2))
            directions.append(unit(vv))
        rawx,_=old.direction_norm(self.raw,rawp)
        guess,_=self.guide.evaluate(rawp)
        guesses=np.rint(UNIT*np.linalg.norm(guess[:,0]-rawx,axis=1)).astype(np.int64)
        graph,proof=self.root(self.raw,np.array(par),guesses,jets,directions,pr+ps)
        world=core.full_jets(graph);q0=self.chart(pp,self.maps,self.model)
        rows=[]
        for y,z in zip(world,q0,strict=True):
            q=pre.inverse_material(z,self.shear,self.bounds)
            u=core.spline(self.C.tolist(),z,15,9);v=core.spline(self.D.tolist(),q,15,9)
            result=[a+b+c for a,b,c in zip(vmat(y,self.M),u,v)]
            speed=[j.a[1] for j in result];acc=[j.a[3] for j in result]
            sq=core.dot(speed,speed)
            if not sq>0:raise ArithmeticError("unable to bound curve speed away from zero")
            cross=core.cross(speed,acc)
            ksq=A(R)**2*core.dot(cross,cross)/(sq**3)
            rows.append((sq.sqrt().upper(),ksq.upper()))
        return rows,len(proof)
def enclose_one(world,a,b):
    delta=[int((int(q)-int(p)+UNIT//2)%UNIT-UNIT//2) for p,q in zip(a,b)]
    length=Q(max(abs(v)*n for v,n in zip(delta,core.DIMS)),UNIT)
    if length<=0:raise ArithmeticError("coincident raw materials")
    dv=[Q(i,UNIT)/length for i in delta]
    todo=[(0,1)];leaves=[];blocked=[];counts={};newton=0
    while todo:
        todo2=[]
        for start in range(0,len(todo),12):
            group=todo[start:start+12]
            centers=[];radii=[]
            for j,n in group:
                lo=[Q(int(o))+Q(j*v,n) for o,v in zip(a,delta)]
                hi=[Q(int(o))+Q((j+1)*v,n) for o,v in zip(a,delta)]
                center=[int(round((l+h)/2)) for l,h in zip(lo,hi)]
                centers.append([v%UNIT for v in center])
                radii.append([math.ceil(max(abs(l-c),abs(h-c))) for l,h,c in zip(lo,hi,center)])
            try:
                values,its=world.directional(np.array(centers),radii,dv);newton+=its;why="curvature"
            except (ArithmeticError,ValueError,subprocess.CalledProcessError) as e:
                values=[None]*len(group);why=type(e).__name__+":"+str(e)[:104]
            for cell,val in zip(group,values):
                j,n=cell
                if val is not None and val[1]<1:
                    leaves.append((j,n,core.old.box(val[0])[1],core.old.box(val[1])[1]));continue
                counts[why]=counts.get(why,0)+1
                if n<128:todo2.extend(((2*j,2*n),(2*j+1,2*n)))
                else:blocked.append((j,n,why))
        todo=todo2
    lmax=length*sum(Q(sp,n*UNIT) for j,n,sp,ks in leaves)
    exact_coverage=sum(Q(1,n) for j,n,sp,ks in leaves)
    whole=exact_coverage==1 and not blocked
    ok=bool(whole and A(lmax)<arb.pi()*A(R)/2)
    return dict(raw_start=a,raw_end=b,native_normalized_length=str(length),covered_parameter_fraction=str(exact_coverage),
             leaves=leaves,blocked=blocked,failed_stage_counts=counts,interval_newton_inclusions=newton,
             length_over_proved_leaves_upper=str(lmax),complete_path_both_endpoint_balls=ok)
def main():
    ctx.prec=166
    source=json.loads(one(full.NAME+".json").read_text());rows=source["sources"]
    z=np.load(one(PARENT+".npz"));pairs=z["source_pairs"];direct=z["straight_direct"].max(axis=1)
    length=z["straight_length"];iarg=int(os.environ["ARC_PART"])
    chosen=list(dict.fromkeys([int(np.argmax(direct)),int(np.argmin(length)),int(np.argmax(length)),
                              int(np.argsort(direct)[len(direct)//2])]))
    if iarg>=len(chosen):raise ValueError("no distinct selected pair")
    i,j=map(int,pairs[chosen[iarg]]);world=World()
    answer=enclose_one(world,rows[i]["raw"],rows[j]["raw"])
    record=dict(physical_parent=48234142864,earlier_numerical_selection=48239569813,material_pair=[i,j],
               native_working_radius=str(R),**answer)
    Path(OUT+"-"+str(iarg)+".json").write_text(json.dumps(record,separators=(",",":")))
    print("COMPLETE MATERIAL PATH",json.dumps({k:v for k,v in record.items() if k not in ("leaves","blocked")}),flush=True)
if __name__=="__main__":main()
