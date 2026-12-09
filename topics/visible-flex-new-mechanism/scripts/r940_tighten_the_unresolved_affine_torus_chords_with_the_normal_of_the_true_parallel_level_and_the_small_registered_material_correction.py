"""Propagate the actual signed level normal, reusing the previously certified normal-foot boxes."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import r940_certify_the_remaining_middle_material_two_jets_of_the_affine_torus_and_test_all_ordered_normal_chords as full

core,old,exact=full.core,full.old,full.exact
R=full.R
NAME="conditioned-normals-and-remaining-rolling-chords-on-the-actual-G2-affine-torus"

def unite(x,y):
    a,b=old.box(x);c,d=old.box(y)
    return old.ball_from_ints(min(a,c),max(b,d))
def intersect(x,y):
    a,b=old.box(x);c,d=old.box(y)
    if max(a,c)>min(b,d):raise ArithmeticError(("incompatible enclosures of the same quantity",a,b,c,d))
    return old.ball_from_ints(max(a,c),min(b,d))
def matrix_product(a,b):
    return [[core.dot(row,col) for col in zip(*b)] for row in a]
def row_product(a,b):
    return [core.dot(a,col) for col in zip(*b)]
def cof(A):return [core.cross(A[1],A[2]),core.cross(A[2],A[0]),core.cross(A[0],A[1])]
def unit(x):
    n=core.dot(x,x).sqrt()
    if not n>0:raise ArithmeticError("unresolved true normal rank")
    return [v/n for v in x]
def oriented_like(n,ref):
    d=core.dot(n,ref)
    if d>0:return n
    if d<0:return [-a for a in n]
    raise ArithmeticError("the two rigorous unit-normal cones do not determine their relative sign")
def normal_correction(B,C):
    g=core.dot(B[0],B[0]);e=core.dot(B[0],B[1]);f=core.dot(B[1],B[1]);d=g*f-e*e
    if not d>0:raise ArithmeticError("the underlying ambient image tangent matrix was not certified")
    plus=matrix_product(list(zip(*B)),[[f/d,-e/d],[-e/d,g/d]])
    pc=matrix_product(plus,C)
    return [[x+int(i==j) for j,x in enumerate(row)] for i,row in enumerate(pc)]

def block_foot_data(records):
    centers=np.array([r['center'] for r in records],dtype=np.int64)
    jets=core.point_input(centers,[r['radii'][:2] for r in records])
    nx=[];graph=[]
    for w in jets:
        X,U,V,n,dn=core.footprint(w)
        # The signed coordinate of the target surface itself is the fixed prescribed level.
        y=[a+old.A(old.OFFSET)*b for a,b in zip(X,n)]
        nx.append(n);graph.append(y)
    def ambient_axes(pair):
        q=[]
        for y in graph:
            q.append([core.Jet([x,arb(int(i==pair[0])),arb(int(i==pair[1])),arb(0),arb(0),arb(0)]) for i,x in enumerate(y)])
        return core.full_jets(q)
    xy=ambient_axes((0,1));zx=ambient_axes((2,0))
    output=[]
    for n,a,b in zip(nx,xy,zx):
        x=[intersect(q.a[0],t.a[0]) for q,t in zip(a,b)]
        D=[[intersect(q.a[1],t.a[2]) for q,t in zip(a,b)],[q.a[2] for q in a],[t.a[1] for t in b]]
        output.append((x,n,D))
    return output

def compare(sources,records,Ca,A):
    physical={};normals={};stats=[];graph=block_foot_data(records)
    for source in sources:
        i=source['label'];W=full.arr(source['physical_six'])
        Z=[core.Jet(data) for data in full.arr(source["registered_material_twojet"])]
        material=core.spline(Ca,Z,15,9)
        shift=[[x.a[k] for x in material] for k in range(3)]
        B=[[v-x for v,x in zip(w,d)] for w,d in zip(W[1:3],shift[1:])]
        C=normal_correction(B,shift[1:])
        oldn=unit(core.cross(W[1],W[2]))
        candidates=[]
        # Some inclusions were obtained on later Krawczyk expansion passes.  Their
        # output order need not equal the input order. Every compatible match is included.
        for pos,n,D in graph:
            y=[a+b for a,b in zip(row_product(pos,A),shift[0])]
            if not all(a.overlaps(b) for a,b in zip(y,W[0])):continue
            natural=unit(row_product(row_product(n,cof(matrix_product(D,A))),cof(C)))
            natural=oriented_like(natural,oldn)
            candidates.append((y,natural))
        if not candidates:raise ArithmeticError(("no actual level-foot matches the registered material",i))
        y,n=candidates[0]
        for yy,nn in candidates[1:]:
            y=[unite(a,b) for a,b in zip(y,yy)];n=[unite(a,b) for a,b in zip(n,nn)]
        physical[i]=[intersect(a,b) for a,b in zip(y,W[0])]
        normals[i]=[intersect(a,b) for a,b in zip(n,oldn)]
        width=lambda row:max(hi-lo for lo,hi in map(old.box,row))
        stats.append(dict(source=i,candidates=len(candidates),position_width_before=width(W[0]),
             position_width_after=width(physical[i]),normal_width_before=width(oldn),normal_width_after=width(normals[i])))
    return physical,normals,stats

def main():
    ctx.prec=180
    old15=json.loads(exact.unique("directed-true-middle-material-jets-and-curvatures-at-four-successive-torus-worlds.json").read_text())
    complete=json.loads(exact.unique(full.NAME+".json").read_text())
    if complete["new_normal_coordinate_inclusions"]!=864 or old15["quantization"]!=core.UNIT:
        raise ArithmeticError("the original root inclusion banks are not complete")
    # Restore the true raw and outer maps. No root is selected again.
    sc=dict(old.__dict__,__file__=core.__file__)
    exec(getsource(old.genuine_raw_inputs),sc)
    sc['genuine_raw_inputs']()
    with np.load(exact.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as z,np.load(exact.unique("post-interval-contact-torus-continuation.npz")) as e,np.load(exact.unique(full.F+".npz")) as f,np.load(exact.unique(full.G+".npz")) as g:
        co=full.transfer.sum_controls([z['reduced_controls'],z['complete_controls'],*e['extra_world_layers'],*f['extra_world_layers']],6)
        c=np.vectorize(exact.exact,otypes=[object])(g['physical_material_coefficients'][6])
    aq=np.eye(3,dtype=int)+c[135:]
    ca=(np.array(co,dtype=object)@aq+c[:135]).tolist()
    A=[[old.A(q) for q in row] for row in aq]
    sites={s['label']:s for s in complete['sources']}
    first=[r['source_material'] for r in old15['stages'][-1]['fields']]
    unused=[i for i in sorted(sites) if i not in set(first)]
    todo=[(first,old15['normal_coordinate_proofs'][-15:])]
    for k in range(0,108,12):
        records=complete['new_normal_coordinate_proofs'][8*k:8*(k+12)]
        todo.append((unused[k:k+12],records[-12:]))
    pp={};nn={};width=[]
    for ids,rec in todo:
        p,n,s=compare([sites[i] for i in ids],rec,ca,A)
        pp.update(p);nn.update(n);width.extend(s)
    if len(pp)!=len(nn) or len(pp)!=123:raise ArithmeticError("incomplete refined normal table")
    # Skip the 14,171 ratios already rigorously below one. Identify them
    # from their saved two-jets (the previous aggregate omitted a mask).
    orig={i:full.arr(row['physical_six']) for i,row in sites.items()}
    no={i:unit(core.cross(v[1],v[2])) for i,v in orig.items()}
    last=complete['ordered_pair_summary'];oldcovered=0;unresolved=[];strict=[];newpass=0;worst=None
    upper_other=arb(0);best=arb(0)
    for i in sorted(pp):
        for j in sorted(pp):
            if i==j:continue
            od=[a-b for a,b in zip(orig[j][0],orig[i][0])]
            test=2*old.A(R)*abs(core.dot(no[i],od))/core.dot(od,od)
            if test<1:
                oldcovered+=1
                upper_other=max(upper_other,test.upper())
                continue
            d=[a-b for a,b in zip(pp[j],pp[i])]
            rate=2*old.A(R)*abs(core.dot(nn[i],d))/core.dot(d,d)
            oldlo,oldhi=old.box(test);lo,hi=old.box(rate)
            lo=max(lo,oldlo);hi=min(hi,oldhi)
            if lo>hi:raise ArithmeticError("the refined ratio is disjoint from its verified predecessor")
            best=max(best,old.ball_from_ints(lo,lo))
            if worst is None or hi>worst[0]:worst=(hi,i,j)
            if hi<core.UNIT:newpass+=1
            else:unresolved.append((i,j,lo,hi))
            if lo>core.UNIT:strict.append((i,j,lo,hi))
    if oldcovered>last["strictly_covered"]+10:raise ArithmeticError("unexpected change in predecessor enumeration")
    high=max(old.box(upper_other)[1],worst[0] if worst else 0)
    summary=dict(physical_parent=48229319216,whole_middle_jets_parent=48232101046,old_pass=oldcovered,original_unquantized_pass=last["strictly_covered"],
        additional_pass=newpass,undecided=len(unresolved)-len(strict),strict_exclusions=strict,
        worst_ratio_upper=str(Q(high,core.UNIT)),worst_previously_unresolved=worst,
        number_of_ambiguous_root_to_material_matches=sum(s['candidates']>1 for s in width),radius=str(R))
    Path(NAME+".json").write_text(json.dumps(dict(summary=summary,widths=width,unresolved=unresolved,
        conditioned_positions_and_normals={i:full.boxes([pp[i],nn[i]]) for i in pp}),separators=(",",":")))
    print("RESULT "+json.dumps(summary),flush=True)

if __name__=="__main__":
    main()
