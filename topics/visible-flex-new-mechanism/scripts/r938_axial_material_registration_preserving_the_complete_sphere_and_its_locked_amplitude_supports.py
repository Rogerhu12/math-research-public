"""Axial registration preserves the entire actual cylindrical part of the coherent material."""
from fractions import Fraction as F
import numpy as np
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import L
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import prod
from r938_a_common_convex_step_preserving_whole_image_and_material_supports import component_supports,cell_supports
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point


def support_labels(source):
    unions=component_supports(source)+cell_supports(source)
    for event in reversed(source.get('history',[])):
        extra=event.get('whole_proposal_rows',{}).get('material_rows',[])
        if not extra:continue
        unions.extend((r['parity'],None,r['labels'],r['masses']) for r in extra if r['cell'] is None)
        break
    if {s for s,*_ in unions}!={-1,1}:raise ValueError('both original rigid components are required')
    labels=set()
    for _,_,lab,mass in unions:
        if len(lab)!=len(mass) or sum(mass)<=0 or any(m<0 for m in mass):raise ValueError('incorrect positive material support')
        labels.update(tuple(v) for v,w in zip(lab,mass,strict=True) if w>0)
    return sorted(labels)

def extrema(donor):
    rows=donor['observations'];order=[sorted(rows,key=k,reverse=True) for k in (
        lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1])]
    marks=[w['label'] for net in donor['summaries'][-1]['free_common_metric_directional_tests'] for w in net['witnesses']]
    labels=list(map(tuple,marks[:2]))
    for g,c,b,l in zip(*order,strict=True):
        labels.extend(map(tuple,(g['gram_peak'][0],c['curvature'][1],*b['balls'][1:3],l['minimum'][0])))
    labels.extend(map(tuple,marks))
    return list(dict.fromkeys(labels))

def centers(labels,anchors,limit,axial):
    base=tuple(map(F.from_float,(.11328125,.0390625,.04296875) if axial else (.10546875,.052734375,.0546875)))
    references=[material_point(tuple(lab))[1:] for lab in anchors] if axial else []
    out=[];prior=[];gaps=[]
    for lab in labels:
        _,p,ep=material_point(tuple(lab))
        c=tuple(F.from_float(float(x)) for x in p)
        for scale in ((F(1),F(3,4),F(1,2),F(1,4),F(1,8)) if axial else (F(1),F(3,4),F(1,2))):
            r=tuple(v*scale for v in base)
            if axial and abs(c[0])+r[0]>=F.from_float(L)/2:continue
            if any(sum(((x-y)/s)**2 for x,y,s in zip(c,a,base,strict=True))<=(scale+b)**2 for a,b in prior):continue
            # Extremely small supports whose center is already covered do not add another column.
            gap=min((sum((max(F(0),abs(x-y)-error)/rr)**2 for x,y,rr in zip(c,q,r,strict=True))-1
                     for q,error in references),default=F(1))
            if gap<=0:continue
            out.append(dict(label=lab,center=list(map(float,c)),radii=list(map(float,r)),ray_root_error=str(ep),
                            least_weighted_support_gap=str(gap)))
            prior.append((c,scale));break
        if len(out)>=limit:break
    return out

def basis(M,patches,axial):
    one=np.zeros(M.shape[:2]);one[:,0]=1.;parts=[]
    for site in patches:
        c=np.asarray(site['center']);r=np.asarray(site['radii'])
        x=[(M[:,:,j]-one*c[j])/r[j] for j in range(3)]
        d=one-sum(prod(v,v) for v in x)
        d[d[:,0]<=0.]=0.;d2=prod(d,d);b=prod(d2,d2)
        if axial:
            parts.extend((r[0]*b,*[r[0]*prod(b,v) for v in x]))
        else:
            parts.extend((b,*[prod(b,v) for v in x],*[prod(b,prod(x[i],x[j])) for i in range(3) for j in range(i,3)]))
    return np.stack(parts,axis=2) if parts else np.zeros((*M.shape[:2],0))

def positive(controls):
    bound=F(0)
    for row in controls:
        for a,b,c,d in row.reshape(-1,4):
            a,b,c,d=map(F.from_float,map(float,(a,b,c,d)))
            bound=max(bound,2*abs(a)+max(16*b/27,-b)+F(27,64)*(abs(c)+abs(d)))
    return 1-bound

def position_budget(last):
    # The physical ellipsoids are disjoint. Each normalized factor is <=1 there.
    return max((sum(sum(abs(F.from_float(float(v))) for v in row) for row in group) for group in last.reshape(-1,10,3)),default=F(0))

def endpoint_proof(receipt,v,g):
    D=F(receipt['complete_compact_diameter_upper']);eb=position_budget(g[-1])
    required=max(F(0),1-(F(4,5)-2*eb)/D)
    u=1<<34;d=F(-(-required.numerator*u//required.denominator),u)
    A=F(receipt['material_lower'])-eb-d*D;E=F(receipt['image_lower'])-eb-d*D
    U=(1-d)*D+2*eb;m=positive(v)
    return dict(axial_jacobian_lower=str(m),extra_uniform_contraction=str(d),true_xyz_displacement_budget=str(eb),
                material_lower=str(A),image_lower=str(E),complete_compact_diameter_upper=str(U),
                qualified_endpoints=bool(m>0 and 0<=d<1 and A>=3*U/10 and E>0 and U<=F(4,5)))
