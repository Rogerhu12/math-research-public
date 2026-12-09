"""Second-order signed-distance cancellation along actual short chords of the selected joined image."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
import r940_tighten_the_unresolved_affine_torus_chords_with_the_normal_of_the_true_parallel_level_and_the_small_registered_material_correction as cond

full=cond.full;core=full.core;old=full.old;exact=full.exact;R=full.R
NAME="true-signed-distance-hessian-on-short-spatial-chords-of-the-selected-joined-torus"
JOIN="joined-material-shears-and-recentered-true-affine-torus-worlds"
def plus(a,b):return [x+y for x,y in zip(a,b)]
def minus(a,b):return [x-y for x,y in zip(a,b)]
def scale(a,k):return [x*k for x in a]
def mid(a):return np.array([float(x.mid()) for x in a])
def norm(a):return core.dot(a,a).sqrt()
def dual(m,n):return [core.dot(row,n) for row in m]
def exact_world(row,C,A):
    w=full.arr(row['physical_six']);z=[core.Jet(g) for g in full.arr(row['registered_material_twojet'])]
    return w,z
def all_states(bank,fifteen,co,A,layers):
    sources={s['label']:s for s in bank['sources']}
    orig=[d['source_material'] for d in fifteen['stages'][-1]['fields']]
    left=[i for i in sorted(sources) if i not in set(orig)]
    schedule=[(orig,fifteen['normal_coordinate_proofs'][-15:])]
    for k in range(0,108,12):schedule.append((left[k:k+12],bank['new_normal_coordinate_proofs'][8*k:8*(k+12)][-12:]))
    C=co.copy();mat=A.copy()
    for layer in layers:
        a=np.eye(3,dtype=int)+layer[135:]
        C=C@a+layer[:135];mat=mat@a
    Aa=[[old.A(c) for c in r] for r in A];Ma=[[old.A(c) for c in r] for r in mat]
    out={}
    for ids,rr in schedule:
        graph=cond.block_foot_data(rr)
        cc=np.array([r['center'] for r in rr]);jets=core.point_input(cc,[r['radii'][:2] for r in rr])
        rawdata=[]
        for record,w in zip(rr,jets,strict=True):
            x,u,v,n,dn=core.footprint(w)
            rawdata.append((plus(x,scale(n,old.A(old.OFFSET))),record['center']))
        for i in ids:
            W,z=exact_world(sources[i],C,A)
            shift=core.spline(co.tolist(),z,15,9)
            match=[j for j,(x,n,D) in enumerate(graph) if all(a.overlaps(b) for a,b in zip(
                     plus(cond.row_product(x,Aa),[q.a[0] for q in shift]),W[0]))]
            if len(match)!=1:raise ArithmeticError(("a saved true footprint no longer matches uniquely",i,match))
            j=match[0];y,q=rawdata[j];ambient,n,D=graph[j]
            for layer in layers:
                la=[[old.A(u) for u in row] for row in np.eye(3,dtype=int)+layer[135:]]
                vv=core.spline(layer[:135].tolist(),z,15,9)
                W=[plus(cond.row_product(row,la),[v.a[k] for v in vv]) for k,row in enumerate(W)]
            MM=cond.matrix_product(D,Ma)
            shifts=core.spline(C.tolist(),z,15,9)
            direct_world=plus(cond.row_product(ambient,Ma),[s.a[0] for s in shifts])
            pos=[cond.intersect(a,b) for a,b in zip(direct_world,W[0])]
            dC=[[s.a[k] for s in shifts] for k in (1,2)]
            B=[minus(a,b) for a,b in zip(W[1:3],dC)]
            temp=cond.unit(cond.row_product(cond.row_product(n,cond.cof(MM)),cond.cof(cond.normal_correction(B,dC))))
            direct=cond.unit(core.cross(W[1],W[2]));normal=cond.oriented_like(temp,direct)
            normal=[cond.intersect(a,b) for a,b in zip(normal,direct)]
            w=dual(MM,normal);s=core.dot(n,w);tangent=minus(w,scale(n,s))
            out[i]=dict(y=y,q=np.array(q)/core.UNIT,n=n,normal=normal,pos=pos,shift=[v.a[0] for v in shifts],c=s,parallel=tangent)
    return out,Ma

def subdivided_inputs(data,pairs,n):
    tasks=[]
    for i,j in pairs:
        a,b=data[i],data[j];dy=minus(b['y'],a['y'])
        for k in range(n):
            s0=Q(k,n);s1=Q(k+1,n)
            t=old.A((s0+s1)/2)+arb(0,old.A((s1-s0)/2).upper())
            pbar=plus(a['y'],scale(dy,t))
            q=a['q']+float((s0+s1)/2)*((b['q']-a['q']+.5)%1-.5)
            tasks.append((i,j,pbar,dy,q%1,old.A((s1-s0)*(1-(s0+s1)/2))))
    return tasks

def integrals(raw,data,Ma,pairs,n):
    tasks=subdivided_inputs(data,pairs,n)
    total={k:arb(0) for k in pairs};good={k:0 for k in pairs};failures=[]
    def group(rows):
        y=[r[2] for r in rows];q=np.stack([r[4] for r in rows])
        try:
            signed,receipt=core.signed_data(raw,q,y)
            if len(signed)!=len(rows):raise ArithmeticError("target segment count")
        except (ArithmeticError,ValueError,RuntimeError,subprocess.CalledProcessError,np.linalg.LinAlgError) as e:
            if len(rows)>1:
                m=len(rows)//2;group(rows[:m]);group(rows[m:]);return
            failures.append((rows[0][0],rows[0][1],str(e)[:110]));return
        diag=core.full_jets([[core.Jet([p,d,arb(0),arb(0),arb(0),arb(0)]) for p,d in zip(r[2],r[3])] for r in rows])
        for row,(dist,N,H),world in zip(rows,signed,diag,strict=True):
            i,j,y,d,q,wt=row;a=data[i]
            # d^2/dt^2 of the external world map along the fixed real chord direction.
            affine=cond.row_product([v.a[3] for v in world],Ma)
            t=core.dot(a['normal'],affine)-a['c']*core.dot(d,dual(H,d))
            total[i,j]+=wt*t;good[i,j]+=1
    for i in range(0,len(tasks),128):group(tasks[i:i+128])
    out={}
    for i,j in pairs:
        if good[i,j]!=n:continue
        a,b=data[i],data[j];dy=minus(b['y'],a['y'])
        numerator=core.dot(a['parallel'],dy)+core.dot(a['normal'],minus(b['shift'],a['shift']))+total[i,j]
        delta=minus(b['pos'],a['pos']);dd=core.dot(delta,delta)
        if not dd>0:raise ArithmeticError("indistinguishable final positions")
        out[i,j]=2*old.A(R)*abs(numerator)/dd
    return out,failures

def main():
    ctx.prec=164
    bank=json.loads(exact.unique(full.NAME+".json").read_text())
    fifteen=json.loads(exact.unique("directed-true-middle-material-jets-and-curvatures-at-four-successive-torus-worlds.json").read_text())
    out=json.loads(exact.unique(JOIN+".json").read_text())
    if out["selected_stage"]!=2 or bank["new_normal_coordinate_inclusions"]!=864:raise ValueError("the actual joined field is missing")
    scope=dict(old.__dict__,__file__=core.__file__);exec(getsource(old.genuine_raw_inputs),scope)
    model,_,chart=scope['genuine_raw_inputs']();raw=model.first.m.phase(Q(1,2))
    with np.load(exact.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as z,np.load(exact.unique("post-interval-contact-torus-continuation.npz")) as e,np.load(exact.unique(full.F+".npz")) as f,np.load(exact.unique(full.G+".npz")) as g,np.load(exact.unique(JOIN+".npz")) as latest:
        co=np.array(full.transfer.sum_controls([z['reduced_controls'],z['complete_controls'],*e['extra_world_layers'],*f['extra_world_layers']],6),dtype=object)
        v=np.vectorize(exact.exact,otypes=[object])(g['physical_material_coefficients'][6])
        A=np.eye(3,dtype=int)+v[135:];co=co@A+v[:135]
        layers=[np.vectorize(exact.exact,otypes=[object])(row[6]) for row in latest["physical_layers"]]
    data,Ma=all_states(bank,fifteen,co,A,layers)
    initial={};covered=0;strict=[]
    for i,a in data.items():
        for j,b in data.items():
            if i==j:continue
            d=minus(b['pos'],a['pos']);dd=core.dot(d,d)
            v=2*old.A(R)*abs(core.dot(a['normal'],d))/dd
            if v<1:covered+=1
            elif v>1:strict.append((i,j,old.box(v)))
            else:initial[i,j]=v
    pending=sorted(initial,key=lambda ij:-float(initial[ij].upper()))
    # This is a first interval evaluation on the 32 broadest short configurations.
    # A segment is used only when its entire underlying normal tube is covered.
    eligible=[(i,j) for i,j in pending if old.A(old.OFFSET)+norm(minus(data[j]['y'],data[i]['y']))/2<old.A(Q(79,1000))]
    selected=eligible[:32];numerical=[];retained={k:initial[k] for k in selected}
    def write(done):
        result=dict(joined_run=48233595510,physical_world=48231774356,phase="1/2",radius=str(R),covered_initial=covered,
            actual_initial_strict=strict,initially_undecided=len(initial),total_eligible_short_chords=len(eligible),
            new_selected_count=len(selected),new_passed=sum(v<1 for v in retained.values()),new_strict_exclusions=[(i,j,old.box(v)) for (i,j),v in retained.items() if v>1],
            selected_bounds=[(i,j,old.box(initial[i,j]),old.box(v)) for (i,j),v in retained.items()],stages=numerical,complete=done)
        Path(NAME+".json").write_text(json.dumps(result,separators=(",",":")))
        return result
    write(False)
    for n in (2,8):
        todo=[k for k,v in retained.items() if not v<1 and not v>1]
        if not todo:break
        ans,fail=integrals(raw,data,Ma,todo,n)
        for k,v in ans.items():retained[k]=cond.intersect(retained[k],v)
        numerical.append(dict(subintervals=n,completed_chords=len(ans),failed_segments=fail))
        write(False);print("SAME-LEVEL SEGMENT ENCLOSURES",n,len(ans),len(fail),sum(v<1 for v in retained.values()),flush=True)
    result=write(True)
    print("RESULT "+json.dumps({k:v for k,v in result.items() if k not in ('selected_bounds','stages')}),flush=True)

if __name__=="__main__":
    main()
