"""Directed material two-jets on the centered signed-distance graph of the actual torus."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json, math, subprocess
import numpy as np
from flint import arb, ctx
import r940_enclose_true_middle_phase_positions_of_the_moved_material_torus_and_test_all_rolling_normals_by_rational_chord_slabs as old

A=old.A
UNIT=old.QUANT
AXES=((1,1),(1,2),(2,2))
DIMS=(96,32)


class Jet:
    """Value, two first partials, and three symmetric second partials in the raw patch coordinates."""
    def __init__(self, components):
        self.a=tuple(components)
        if len(self.a)!=6:raise ValueError("incomplete scalar jet")
    @staticmethod
    def lift(a):
        return a if isinstance(a,Jet) else Jet((arb(a),arb(0),arb(0),arb(0),arb(0),arb(0)))
    def __add__(self,b):
        return Jet([x+y for x,y in zip(self.a,Jet.lift(b).a)])
    __radd__=__add__
    def __neg__(self):return Jet([-v for v in self.a])
    def __sub__(self,b):return self+(-Jet.lift(b))
    def __rsub__(self,b):return Jet.lift(b)+(-self)
    def __mul__(self,b):
        x=self.a;y=Jet.lift(b).a
        r=[x[0]*y[0],x[0]*y[1]+x[1]*y[0],x[0]*y[2]+x[2]*y[0]]
        r.extend(x[k]*y[0]+x[i]*y[j]+x[j]*y[i]+x[0]*y[k] for k,(i,j) in enumerate(AXES,3))
        return Jet(r)
    __rmul__=__mul__
    def unary(self,value,first,second):
        x=self.a
        return Jet([value,first*x[1],first*x[2]]+[first*x[k]+second*x[i]*x[j] for k,(i,j) in enumerate(AXES,3)])
    def reciprocal(self):
        x=self.a[0]
        if x.contains(0):raise ArithmeticError("unresolved jet reciprocal")
        return self.unary(1/x,-1/(x*x),2/(x*x*x))
    def __truediv__(self,b):return self*Jet.lift(b).reciprocal()
    def __pow__(self,k):
        if k<0:raise ValueError(k)
        if k==0:return Jet.lift(1)
        y=self.a[0]
        return self.unary(y**k,k*y**(k-1),0 if k==1 else k*(k-1)*y**(k-2))
    def sin(self):
        x=self.a[0]
        return self.unary(x.sin(),x.cos(),-x.sin())
    def cos(self):
        x=self.a[0]
        return self.unary(x.cos(),-x.sin(),-x.cos())
    def sqrt(self):
        r=self.a[0].sqrt()
        if not r>0:raise ArithmeticError("unresolved jet square root")
        return self.unary(r,1/(2*r),-1/(4*r*r*r))


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def inv_columns(a,b,c):
    d=dot(a,cross(b,c))
    if d.contains(0):raise ArithmeticError("normal coordinates lost their Jacobian")
    return [[v/d for v in row] for row in (cross(b,c),cross(c,a),cross(a,b))]


def footprint(w):
    X,U,V,UU,UV,VV=w
    c=cross(U,V);area=dot(c,c).sqrt()
    if not area>0:raise ArithmeticError("unresolved raw patch rank")
    N=[-a/area for a in c]
    dn=[]
    for ca,cb in ((UU,UV),(UV,VV)):
        du=[p+q for p,q in zip(cross(ca,V),cross(U,cb))]
        d=dot(du,N)
        dn.append([-(a-b*d)/area for a,b in zip(du,N)])
    return X,U,V,N,dn


def point_input(params,radii=None):
    if radii is None:radii=[(0,0)]*len(params)
    args=[]
    for (a,b),(da,db) in zip(params,radii,strict=True):
        args.append([int(a-da),int(a+da),int(b-db),int(b+db)])
    values=old.query("jets",args,18)
    return [[r[3*j:3*j+3] for j in range(6)] for r in values]



def signed_data(raw, witnesses, target):
    """Solve Y(q,s)=X(q)+s n(q)=target with an invertible interval Newton map."""
    targets=np.array([[float(v.mid()) for v in row] for row in target])
    q,s=old.foot_proposal(raw,witnesses,targets)
    centerjets=point_input(q)
    proposals=[]
    for qi,si,w,dst in zip(q,s,centerjets,target,strict=True):
        X,U,V,N,dn=footprint(w)
        sigma=arb(int(si))/UNIT
        columns=[[u+sigma*k for u,k in zip(a,b)] for a,b in zip((U,V),dn)]+[N]
        inverse=inv_columns(*columns)
        C=[[A(old.exact(float(v.mid()))) for v in row] for row in inverse]
        residual=[a+sigma*n-b for a,n,b in zip(X,N,dst)]
        error=[dot(row,residual) for row in C]
        proposed=[]
        for k,e in enumerate(error):
            factor=DIMS[k] if k<2 else 1
            proposed.append(max(8,int(math.ceil(8*(float(abs(e).upper())+2e-12)*UNIT/factor))))
        proposals.append((C,error,proposed))
    result=[None]*len(q);proofs=[]
    for factor in (1,4,16,64):
        todo=[i for i,r in enumerate(result) if r is None]
        if not todo:break
        radii=[[factor*n for n in proposals[i][2]] for i in todo]
        boxes=point_input(q[todo],[r[:2] for r in radii])
        for i,r,w in zip(todo,radii,boxes,strict=True):
            C,error,_=proposals[i]
            X,U,V,N,dn=footprint(w)
            sigma=arb(int(s[i]),r[2])/UNIT
            if not abs(sigma)<A(Q(2,25)):continue
            cols=[[u+sigma*k for u,k in zip(a,b)] for a,b in zip((U,V),dn)]+[N]
            B=[[arb(int(k==j))-dot(row,col) for j,col in enumerate(cols)] for k,row in enumerate(C)]
            radii_local=[arb(n)*m/UNIT for n,m in zip(r,(*DIMS,1))]
            variation=[sum(abs(a)*rr for a,rr in zip(row,radii_local)) for row in B]
            if not all(abs(e)+v<rr for e,v,rr in zip(error,variation,radii_local)):continue
            # The same inequality implies contraction in the weighted maximum norm.
            inverse=inv_columns(*cols)
            H=[[dn[0][k]*inverse[0][j]+dn[1][k]*inverse[1][j] for j in range(3)] for k in range(3)]
            # Y has a root in this normal chart. The globally certified raw normal tube
            # identifies this local coordinate with the genuine signed distance.
            actual=arb(int(s[i]))/UNIT-error[2]+arb(0,abs(variation[2]).upper())
            result[i]=(actual,N,H)
            proofs.append(dict(center=q[i].tolist(),normal_offset_integer=int(s[i]),radii=r,
                contraction_upper=max(float((v/rr).upper()) for v,rr in zip(variation,radii_local))))
    if any(v is None for v in result):
        raise ArithmeticError(("unresolved footprint boxes",[i for i,v in enumerate(result) if v is None]))
    return result,proofs


def jet_from_distance(field, s, N, H):
    w=[[j.a[k] for j in field] for k in range(6)]
    first=[dot(N,w[k]) for k in (1,2)]
    second=[dot(N,w[k])+dot(w[i],[dot(row,w[j]) for row in H]) for k,(i,j) in enumerate(AXES,3)]
    return Jet([s,*first,*second])


def signed_graph(raw, params, guesses):
    """Compute both derivatives of the exact constant-level root along the normalized centered ray."""
    raw_jets=point_input(params)
    points=[[Jet(column) for column in zip(*w)] for w in raw_jets]
    all_targets=[]
    for x in points:
        for axis in range(3):
            for sign in (-1,1):
                moved=x[:];moved[axis]=moved[axis]+sign*A(old.STEP)
                all_targets.append(moved)
    rawp=np.asarray(params)/UNIT
    samples,proof=signed_data(raw,np.repeat(rawp,6,axis=0),[[j.a[0] for j in v] for v in all_targets])
    dist=[jet_from_distance(v,*s) for v,s in zip(all_targets,samples,strict=True)]
    units=[]
    for k in range(len(points)):
        diff=[(dist[6*k+2*i+1]-dist[6*k+2*i])/(2*A(old.STEP)) for i in range(3)]
        length=dot(diff,diff).sqrt()
        units.append([v/length for v in diff])
    at_guess=[]
    for x,u,l in zip(points,units,guesses,strict=True):
        at_guess.append([a.a[0]+arb(int(l))/UNIT*b.a[0] for a,b in zip(x,u)])
    signed,proof0=signed_data(raw,rawp,at_guess)
    roots=[]
    for l,(val,_,_) in zip(guesses,signed,strict=True):
        rr=old.box(abs(val-A(old.OFFSET))/A(Q(973,1000)))[1]
        root=arb(int(l),rr)/UNIT
        if not (root>0 and root<A(Q(3,100))):raise ArithmeticError("inherited ray bracket left its domain")
        roots.append(root)
    at_root=[[a+u*l for a,u in zip(x,v)] for x,v,l in zip(points,units,roots,strict=True)]
    root_data,proof1=signed_data(raw,rawp,[[j.a[0] for j in v] for v in at_root])
    out=[]
    for x,u,l,held,data in zip(points,units,roots,at_root,root_data,strict=True):
        _,N,H=data
        if not data[0].contains(A(old.OFFSET)):raise ArithmeticError("the true level is missing from the root enclosure")
        v=[a.a[0] for a in u];den=dot(N,v)
        if not den>A(Q(97,100)):raise ArithmeticError("ray transversality was lost")
        d=[-dot(N,[a.a[i] for a in held])/den for i in (1,2)]
        tangents=[[a.a[i]+di*b for a,b in zip(held,v)] for i,di in enumerate(d,1)]
        h=[]
        for k,(i,j) in enumerate(AXES,3):
            correction=[a.a[k]+d[i-1]*b.a[j]+d[j-1]*b.a[i] for a,b in zip(held,u)]
            h.append(-(dot(N,correction)+dot(tangents[i-1],[dot(row,tangents[j-1]) for row in H]))/den)
        slope=Jet([l,*d,*h])
        out.append([a+slope*b for a,b in zip(x,u)])
    return out,proof+proof0+proof1

def positive_fifth(x):
    v=x.a[0]
    if v<0:return Jet.lift(arb(0))
    if v>0:return x**5
    upper=old.box(v)[1]
    h=old.ball_from_ints(0,max(0,upper))
    return x.unary(h**5,5*h**4,20*h**3)


def cardinal_jet(x,n):
    y=x*n
    center=math.floor(float(y.a[0].mid()))
    if not (y.a[0]>center-1 and y.a[0]<center+2):
        raise ArithmeticError("wide material-coordinate basis support")
    res=[]
    for j in range(center-3,center+5):
        at=y-j+3
        if at.a[0]<0 or at.a[0]>6:continue
        val=sum(positive_fifth(at-k)*((-1)**k*math.comb(6,k)) for k in range(7))/120
        res.append((j%n,val))
    jp=sum(w for j,w in res)
    if not all(x.contains(int(i==0)) for i,x in enumerate(jp.a)):
        raise ArithmeticError("material spline partition jet is inconsistent")
    return res


def spline(C,z,n,m):
    wx,wy=cardinal_jet(z[0],n),cardinal_jet(z[1],m)
    products=[(i*m+j,xi*yj) for i,xi in wx for j,yj in wy]
    return [sum(w*A(C[i][d]) for i,w in products) for d in range(len(C[0]))]


def jet_materials(params,original,model):
    # Retain the exact registered chart coefficients and the same two pin normalization.
    # The initial coordinate pair now carries both analytic derivatives in the native patch.
    source=getsource(old.actual_materials)
    def swap(a,b):
        nonlocal source
        if source.count(a)!=1:raise ArithmeticError(("changed material chart source",a))
        source=source.replace(a,b)
    swap("w=2*arb.pi()*sum(a*int(b) for a,b in zip(p,k))","w=sum(a*int(b) for a,b in zip(p,k))*2*arb.pi()")
    swap("raw=[Q(int(x),QUANT) for x in row]",
         "raw=[Jet([A(Q(int(x),QUANT)),A(Q(int(j==0),96)),A(Q(int(j==1),32)),arb(0),arb(0),arb(0)]) for j,x in enumerate(row)]")
    swap("shift=motion.value(three,[raw],n,m)[0]","shift=spline(three,raw,n,m)")
    swap("y=[A(x+a-o) for x,a,o in zip(raw,shift,org)]","y=[x+a-A(o) for x,a,o in zip(raw,shift,org)]")
    scope=dict(old.__dict__,Jet=Jet,spline=spline)
    exec(source,scope)
    return scope["actual_materials"](params,original,model)


def curvature(w):
    _,u,v,uu,uv,vv=w
    c=cross(u,v);area=dot(c,c).sqrt();sqE=dot(u,u).sqrt();f=dot(u,v)
    if not area>0 or not sqE>0:raise ArithmeticError("a complete registered field lost rank")
    n=[a/area for a in c]
    L,M,N=dot(n,uu),dot(n,uv),dot(n,vv)
    a,b,d=1/sqE,-f/(sqE*area),sqE/area
    lo=L*a*a;mid=a*(L*b+M*d);hi=b*b*L+2*b*d*M+d*d*N
    span=((lo-hi)**2+4*mid**2).sqrt()
    km,kp=(lo+hi-span)/2,(lo+hi+span)/2
    if not (km.is_finite() and kp.is_finite()):raise ArithmeticError("unresolved principal curvature")
    eigen=max((-km).lower(),kp.lower())
    if not eigen>0:raise ArithmeticError("a genuine curvature lower bound was not obtained")
    return max((-km).upper(),kp.upper()),eigen


def full_jets(g):
    rows=[]
    for stage in g:
        values=[j.a[k] for k in range(6) for j in stage]
        rows.append([x for a in values for x in old.box(a)])
    return [[Jet(s) for s in zip(*(w[j:j+3] for j in range(0,18,3)))] for w in old.query("outside",rows,18)]


def main():
    import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as material
    from r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart import CenteredGuide
    ctx.prec=180
    proof=json.loads(material.unique("interval-middle-phase-world-chords-and-all-normal-cones.json").read_text())
    ends=json.loads(material.unique("continuous-initial-diameters-from-the-adaptive-normal-directions.json").read_text())
    metadata=json.loads(material.unique("post-interval-contact-torus-continuation.json").read_text())
    if proof["source"]!=48216376570 or metadata["accepted_count"]!=3 or not metadata["complete"]:
        raise ValueError("incomplete fixed source")
    # Compile the same rational raw object, and substitute only the new genuine two-jet C++ query.
    scope=dict(old.__dict__,__file__=__file__)
    exec(getsource(old.genuine_raw_inputs),scope)
    model,_,chart=scope["genuine_raw_inputs"]()
    raw=model.first.m.phase(Q(1,2))
    if raw.sign!=-1:raise ValueError("the raw reference orientation changed")
    guide=CenteredGuide(raw,None)
    certified=np.asarray(proof["all_raw_materials"],dtype=np.int64)
    # The original three curves used these raw centers. Check both the center and its
    # four still-unexamined first-derivative-neighborhood materials from each group.
    ids=[start+j for start,stop in proof["groups"] for j in (0,1,2,5,6)]
    params=certified[ids];p=params/UNIT
    x,numerical_normal=old.direction_norm(raw,p)
    held,_=guide.evaluate(p)
    guesses=np.rint(UNIT*np.linalg.norm(held[:,0]-x,axis=1)).astype(np.int64)
    g,check=signed_graph(raw,params,guesses)
    x=full_jets(g);z=jet_materials(params,chart,model)
    with np.load(material.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as core, np.load(
            material.unique("post-interval-contact-torus-continuation.npz")) as saved:
        controls=[core["reduced_controls"][6],core["complete_controls"][6],*saved["extra_world_layers"][:,6]]
    base=[[old.exact(v) for v in r] for r in controls[0]]
    data=[]
    for stage,row in enumerate(controls[1:]):
        base=[[v+old.exact(t) for v,t in zip(a,b)] for a,b in zip(base,row)]
        fields=[]
        for j,(v,chartjet) in enumerate(zip(x,z,strict=True)):
            shift=spline(base,chartjet,15,9)
            new=[p+q for p,q in zip(v,shift)]
            w=list(zip(*(j.a for j in new)))
            if stage==0:
                for a,bb in zip(w[0],proof["all_world_boxes"][ids[j]],strict=True):
                    if not a.overlaps(old.ball_from_ints(*bb)):raise ArithmeticError("new directed material identities disagree")
            high,low=curvature(w)
            cap=Q(ends[stage]["actual_initial_diameter_lower"])/10
            work=Q(191,200)
            width=lambda y: [str(q)+"/"+str(UNIT) for q in old.box(y)]
            fields.append(dict(source_material=int(ids[j]),physical_six=[[old.box(v) for v in a] for a in w],
                registered_material_twojet=[[old.box(v) for v in a.a] for a in chartjet],
                actual_curvature_enclosure=[str(low),str(high)],
                actual_radius_upper=width(1/arb(low)),excludes_initial_diameter_tenth=bool(A(cap)*low>1),
                excludes_working_radius=bool(A(work)*low>1)))
        data.append(dict(stage=stage,known_radius_requirement=str(cap),fields=fields))
        print("GENUINE SIGNED-DISTANCE TWO-JETS",stage,[(d["source_material"],d["excludes_working_radius"],
              d["excludes_initial_diameter_tenth"],d["actual_radius_upper"]) for d in fields],flush=True)
    result=dict(source=48216376570,three_successors=48222779415,diameter_source=48225271587,
                phase="1/2",quantization=UNIT,raw_materials=params.tolist(),normal_coordinate_proofs=check,stages=data)
    Path("directed-true-middle-material-jets-and-curvatures-at-four-successive-torus-worlds.json").write_text(json.dumps(result,indent=2))
    print("RESULT "+json.dumps([dict(stage=v["stage"],points=len(v["fields"]),
             best_radius=min(float(Q(r["actual_radius_upper"][1])) for r in v["fields"]),
             outside_work=sum(r["excludes_working_radius"] for r in v["fields"]),
             outside_required=sum(r["excludes_initial_diameter_tenth"] for r in v["fields"])) for v in data]),flush=True)


if __name__=="__main__":
    main()
