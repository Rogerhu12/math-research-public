"""Range the directional signed guide by Taylor centering along the actual one-dimensional material arc."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json,math
import numpy as np
from flint import arb,ctx
import r940_bound_the_curvature_of_complete_genuine_material_arcs_between_unresolved_torus_contacts_by_a_directional_signed_distance_jet as earlier

core=earlier.core;old=earlier.old;one=earlier.one;A=earlier.A;UNIT=earlier.UNIT
outname="correlated-parameter-intervals-along-the-actual-short-torus-material-arc"
primitive=core.point_input
def iv(u,v):return earlier.enclosure(u,v)
def centered_raw(params,radii=None):
    if radii is None or all(not any(row) for row in radii):
        return primitive(params)
    centers=primitive(params);boxes=primitive(params,radii)
    result=[]
    for center,z,r in zip(centers,boxes,radii,strict=True):
        a,b=[arb(0,int(k))*d/UNIT for k,d in zip(r,core.DIMS)]
        U=[iv(v,w+a*h+b*g) for v,w,h,g in zip(z[1],center[1],z[3],z[4])]
        V=[iv(v,w+a*h+b*g) for v,w,h,g in zip(z[2],center[2],z[4],z[5])]
        X=[iv(v,w+a*u+b*y) for v,w,u,y in zip(z[0],center[0],U,V)]
        result.append([X,U,V,*z[3:]])
    return result
def tune_foot():
    src=getsource(core.signed_data)
    key="int(math.ceil(8*(float(abs(e).upper())+2e-12)*UNIT/factor))"
    if src.count(key)!=1:raise ValueError("unexpected normal-coordinate proposal")
    src=src.replace(key,"int(math.ceil(1.18*(float(abs(e).upper())+2e-12)*UNIT/factor))")
    src=src.replace("for factor in (1,4,16,64):","for factor in (1,1.35,2,4,8,16):")
    src=src.replace("radii=[[factor*n for n in proposals[i][2]] for i in todo]",
                    "radii=[[int(math.ceil(factor*n)) for n in proposals[i][2]] for i in todo]")
    scope=dict(core.__dict__);exec(src,scope)
    return scope['signed_data']
def raw_direction(z,v):
    values=[]
    for X,U,V,UU,UV,VV in z:
        values.append([earlier.directional_jet(x,a*v[0]+b*v[1],aa*v[0]**2+2*ab*v[0]*v[1]+bb*v[1]**2)
                       for x,a,b,aa,ab,bb in zip(X,U,V,UU,UV,VV)])
    return values
def endpoints(raw,rawp,jets):
    s=old.A(old.STEP);targets=[]
    for x in jets:
        for d in range(3):
            for sign in (-1,1):
                targets.append([v.a[0]+sign*int(i==d)*s for i,v in enumerate(x)])
    foot,proof=core.signed_data(raw,np.repeat(rawp,6,axis=0),targets)
    out=[]
    for k,x in enumerate(jets):
        y=[]
        for j in range(3):
            m=core.jet_from_distance(x,*foot[6*k+2*j])
            p=core.jet_from_distance(x,*foot[6*k+2*j+1])
            y.append((p-m)/(2*s))
        out.append(y)
    return out,proof
class Centered(earlier.World):
    def __init__(self):
        core.point_input=centered_raw
        core.signed_data=tune_foot()
        super().__init__()
    def directional(self,par,radii,dv):
        v=[A(x*k) for x,k in zip(dv,core.DIMS)]
        xx=raw_direction(centered_raw(par,radii),v)
        # The exact midpoint may fall between two input dyadics. One unit in each
        # original coordinate encloses it before taking the one-variable Taylor bounds.
        mc=raw_direction(centered_raw(par,[(1,1)]*len(par)),v)
        pp=[[earlier.directional_jet(arb(int(q),int(r))/UNIT,A(a),arb(0)) for q,r,a in zip(row,rad,dv)]
            for row,rad in zip(par,radii)]
        rawp=np.array(par,dtype=float)/UNIT
        try:at_mid,pm=endpoints(self.raw,rawp,mc)
        except Exception as exc:raise ArithmeticError("center-six-feet "+str(exc)) from exc
        try:whole,pw=endpoints(self.raw,rawp,xx)
        except Exception as exc:raise ArithmeticError("full-six-feet "+str(exc)) from exc
        eta=arb(0,self.half.upper());units=[]
        for c,w in zip(at_mid,whole):
            vals=[]
            for b,a in zip(c,w):
                dx=iv(a.a[1],b.a[1]+eta*a.a[3])
                x=iv(a.a[0],b.a[0]+eta*dx)
                vals.append(earlier.directional_jet(x,dx,a.a[3]))
            units.append(earlier.unit(vals))
        rawx,_=old.direction_norm(self.raw,rawp)
        guess,_=self.guide.evaluate(rawp)
        guesses=np.rint(UNIT*np.linalg.norm(guess[:,0]-rawx,axis=1)).astype(np.int64)
        try:graph,proof=self.root(self.raw,np.array(par),guesses,xx,units,pm+pw)
        except Exception as exc:raise ArithmeticError("full-level-root "+str(exc)) from exc
        world=core.full_jets(graph);q0=self.chart(pp,self.maps,self.model)
        rows=[]
        for y,z in zip(world,q0,strict=True):
            q=earlier.pre.inverse_material(z,self.shear,self.bounds)
            u=core.spline(self.C.tolist(),z,15,9);v=core.spline(self.D.tolist(),q,15,9)
            result=[a+b+c for a,b,c in zip(earlier.vmat(y,self.M),u,v)]
            speed=[j.a[1] for j in result];acc=[j.a[3] for j in result]
            sq=core.dot(speed,speed)
            if not sq>0:raise ArithmeticError("true path speed range includes zero")
            cross=core.cross(speed,acc);ksq=A(earlier.R)**2*core.dot(cross,cross)/(sq**3)
            rows.append((sq.sqrt().upper(),ksq.upper()))
        return rows,len(proof)
def main():
    ctx.prec=166;world=Centered()
    arr=json.loads(one(earlier.full.NAME+".json").read_text())["sources"];pair=(86,89)
    a,b=[arr[i]["raw"] for i in pair]
    delta=[int((int(q)-int(p)+UNIT//2)%UNIT-UNIT//2) for p,q in zip(a,b)]
    length=Q(max(abs(v)*n for v,n in zip(delta,core.DIMS)),UNIT);dv=[Q(x,UNIT)/length for x in delta]
    world.half=arb(0);ends=[None,None]
    try:
        vv,n=world.directional(np.array([a,b]),[(0,0),(0,0)],dv)
        ends=[str(old.box(q[1])[1]/UNIT) for q in vv]
    except Exception as exc:
        raise ArithmeticError("zero-width recovery of actual endpoint two-jets failed: "+str(exc)) from exc
    print("TRUE ENDPOINT CURVATURE SQUARE UPPERS",ends,flush=True)
    src=getsource(earlier.enclose_one)
    key="values,its=world.directional(np.array(centers),radii,dv)"
    if src.count(key)!=1:raise ValueError("changed subdivision interface")
    src=src.replace(key,"world.half=A(length/(2*group[0][1]));"+key)
    scope=dict(earlier.__dict__);exec(src,scope)
    result=scope["enclose_one"](world,a,b);result.update(physical_run=48234142864,previous_empty_arc_attempt=48240409918,
              material_pair=pair,endpoint_curvature_squared_sample_uppers=ends,raw_position_and_direction_centered=True)
    Path(outname+".json").write_text(json.dumps(result,separators=(",",":")))
    print("CENTERED ARC",json.dumps({k:v for k,v in result.items() if k not in ("leaves","blocked")}),flush=True)
if __name__=="__main__":main()
