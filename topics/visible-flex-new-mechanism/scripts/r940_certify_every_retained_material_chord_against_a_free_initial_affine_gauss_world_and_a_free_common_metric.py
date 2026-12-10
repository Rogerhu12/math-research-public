"""Certify the saved two-phase subspace inequalities on the complete geometric input using finitely many vertices."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
from actual_offset_elimination import Source,ID as BASE,ZIP as BASE_ZIP
from target_free_affine_gauss_torus import RESULT,SITES
from selected_true_short_chord_matrix import ID,ZIP
from raw_postwindow_directed_vertices import Evaluator,exact,time_weight
from equal_area_full_parallel_family import DEN as PARALLEL_DEN
from fractions import Fraction
import verified_short_chords as test
from joint_period_physical_torus_step import report


OUTPUT='directed_bounds_on_every_registered_parallel_scale_and_affine_gauss_motion_of_the_actual_postwindow_torus_under_the_diameter_and_tube_gauge.json'


class Prior:
    def __init__(self,p):self.p=p
    def __truediv__(self,k):
        if k=='bound_complete_physical_parent.json':
            return SimpleNamespace(read_text=lambda:json.dumps({'run':BASE,'sha256':BASE_ZIP}))
        return self.p/k
    def __getattr__(self,k):return getattr(self.p,k)
    def __fspath__(self):return str(self.p)


def midpoint(a):return np.array([[float(x.mid()) for x in row] for row in a])


def evaluate_case(initial,left,right,anchors,m):
    n=len(anchors)-1;r=exact(1)/4
    def scale(z):return [x if i<3 else r*x for i,x in enumerate(z[:n])]
    an=list(map(scale,anchors))
    def difference(p):
        half=len(p)//2
        return [[y-x for x,y in zip(scale(b),scale(c))] for b,c in zip(p[:half],p[half:])]
    zi=difference(initial);z1=difference(left);z2=difference(right)
    raw=[[an[j+1][i]-an[0][i] for j in range(n)] for i in range(n)]
    pre=test.binary_matrix(np.linalg.inv(midpoint(raw)))
    leverage=test.diameter_leverage(an,zi,pre)
    if leverage is None:return {'reason':'initial anchor inverse remained indeterminate'}
    # The three-component chord case uses only positions. The scalar parallel case
    # and the general Gauss case use all six physical features in the same material.
    ca=[test.row(z,m) for z in z1];cb=[test.row(z,m) for z in z2]
    a=midpoint(ca);b=midpoint(cb);s=np.maximum(np.linalg.norm(a,axis=1)+np.linalg.norm(b,axis=1),1e-60)
    aa=a/s[:,None];bb=b/s[:,None];D=np.column_stack((aa,-bb));C=np.linalg.inv(D)
    M=abs(np.column_stack((aa,bb))@C);v=np.ones(len(C))
    for _ in range(100):
        v=M@v+.03*v;v/=v.max();v=np.maximum(v,1e-15)
    A=[[x/exact(ss) for x in row] for row,ss in zip(ca,s)];B=[[x/exact(ss) for x in row] for row,ss in zip(cb,s)]
    lower=test.interval_correlation(A,B,test.binary_matrix(C),[exact(w) for w in 1/v]);h=(5*leverage).upper()
    if lower is None:return dict(reason='weighted inverse enclosure did not prove a positive chord bound',h=str(h))
    bound=test.true_metric_floor(lower,h)
    return dict(worst_initial_chord_over_double_required_radius=str(h),chord_ratio_lower=str(lower),
                excluded_common_metric_error=bound,rows=len(C),vertices_per_time=len(initial),anchor_count=len(anchors))


def offset_sign(A,t):
    def get(knots,controls):
        j,u=time_weight(knots,t,False)
        return [(int(x)*(1-u)+int(y)*u)/int(PARALLEL_DEN) for x,y in zip(controls[j],controls[j+1])]
    d1,s1=get(A.A.raw.clock,A.A.raw.bank[0]);d2,s2=get(A.A.clock,A.A.bank[A.index])
    if min(s1,s2)<=0:raise ArithmeticError('the two old parallel scales must be positive')
    q=d1+d2/s1
    return int(q>0)-int(q<0)


def angle_box(left,right,signs,ranges,h):
    # Affine after any magnitude of the two encountered offset signs. The spatial
    # two-point difference is taken before multiplication by the shared interval.
    ca=[]
    for vertices,sign,interval in zip((left,right),signs,ranges):
        a,b=interval;u=exact(a).union(exact(b));n=len(vertices)//2
        src=[]
        for v,w in zip(vertices[:n],vertices[n:]):
            z=[w[i]-v[i] for i in range(6)]
            base=[z[i]+u*(sign*z[i+3]-z[i]) for i in range(3)]
            src.append(test.row(base,6))
        ca.append(src)
    a,b=map(midpoint,ca);s=np.maximum(np.linalg.norm(a,axis=1)+np.linalg.norm(b,axis=1),1e-60)
    A=a/s[:,None];B=b/s[:,None];C=np.linalg.inv(np.column_stack((A,-B)));M=abs(np.column_stack((A,B))@C)
    v=np.ones(len(C))
    for _ in range(70):
        v=M@v+.05*v;v/=v.max();v=np.maximum(v,1e-15)
    l,r=[[[x/exact(ss) for x in row] for row,ss in zip(tab,s)] for tab in ca]
    bound=test.interval_correlation(l,r,test.binary_matrix(C),[exact(x) for x in 1/v])
    if bound is None:return 0.
    return test.true_metric_floor(bound,h)


def robust_affine_signs(ini,left,right,anchor,signs):
    n=6;P=[[p[i]*(exact(.25) if i>=3 else 1) for i in range(n)] for p in anchor]
    z=[[b[i]*(exact(.25) if i>=3 else 1)-a[i]*(exact(.25) if i>=3 else 1) for i in range(n)]
       for a,b in zip(ini[:len(ini)//2],ini[len(ini)//2:])]
    u=[[P[j+1][i]-P[0][i] for j in range(n)] for i in range(n)]
    leverage=test.diameter_leverage(P,z,test.binary_matrix(np.linalg.inv(midpoint(u))))
    if leverage is None:return {'unresolved':'initial six-dimensional diameter'}
    h=(5*leverage).upper()
    if not h<1:return {'unresolved':'initial chord too long','h':str(h)}
    ranges=tuple((Fraction(0),Fraction(int(s!=0))) for s in signs);pending=[(ranges,0)]
    proven=[];leftover=[];count=0
    while pending and count<1500:
        pair,depth=pending.pop();count+=1
        try:b=angle_box(left,right,signs,pair,h)
        except np.linalg.LinAlgError:b=0.
        if b>1e-6:proven.append(b);continue
        k=max(range(2),key=lambda j:pair[j][1]-pair[j][0]);lo,hi=pair[k];mid=(lo+hi)/2
        if depth>=18 or lo==hi:
            leftover.append((pair,depth));continue
        for a,c in ((mid,hi),(lo,mid)):
            v=list(pair);v[k]=(a,c);pending.append((tuple(v),depth+1))
    return dict(excluded_common_metric_error=min(proven) if proven and not pending and not leftover else 0.,
                admitted_offset_signs=list(signs),processed=count,proved=len(proven),remaining=len(pending)+len(leftover),
                initial_chord_ratio=str(h))


def main():
    ctx.prec=384;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    b=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if b['run']!=ID or b['sha256']!=ZIP:raise ArithmeticError('incorrect sparse physical vertex source')
    data=json.loads((p/RESULT).read_text());chosen=np.load(p/SITES)
    A=Source(Prior(p));raw=A.A.raw.original.a
    if data['source']!=A.world or str(chosen['source'])!=A.world:raise ArithmeticError('unexpected post-window physical body')
    pairs=chosen['pairs'];cache={};ev={};rows=[];failed=[]
    def point(t,z):
        key=(float(t),float(z[0]),float(z[1]))
        if key not in cache:
            if float(t) not in ev:ev[float(t)]=Evaluator(raw,float(t))
            cache[key]=ev[float(t)].query(z)
        return cache[key]
    def save():report(o,OUTPUT,dict(source=A.world,raw_integer_world=raw.world,finite_certificates=rows,unresolved_cases=failed,
                                      actual_individual_vertices=len(cache),precision=ctx.prec))
    for m in (6,3,21):
        for i,(ta,tb) in enumerate(pairs):
            pre='chords_'+str(i)+'_'+str(m)+'_'
            if pre+'anchors' not in chosen:continue
            try:aa=[point(0.,q) for q in chosen[pre+'anchors']]
            except (ArithmeticError,ValueError) as exc:
                failed.append(dict(phases=[float(ta),float(tb)],width=m,error=repr(exc)));save();continue
            for power in (12,8,15):
                name=pre+'endpoints_'+str(power)
                if name not in chosen:continue
                try:
                    q=chosen[name];ini=[point(0.,v) for v in q];left=[point(ta,v) for v in q];right=[point(tb,v) for v in q]
                    rec=evaluate_case(ini,left,right,aa,m)
                    signs=[offset_sign(A,t) for t in (ta,tb)]
                    rec['physical_family']='retained registered world' if m!=6 or not any(signs) else 'pure affine before the returned parallel offsets'
                    if m==6 and any(signs) and power==12:
                        name0=next((key for key in ('chords_'+str(i)+'_3_anchors','chords_'+str(i)+'_21_anchors','chords_0_3_anchors','chords_0_21_anchors') if key in chosen),None)
                        if name0 is not None:
                            rec['retained_world_with_its_true_offset_signs']=robust_affine_signs(ini,left,right,[point(0.,p) for p in chosen[name0]],signs)
                    rec.update(phases=[float(ta),float(tb)],power=power,width=m);rows.append(rec)
                    print('actual directed short-chord obstruction',rec,flush=True)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    failed.append(dict(phases=[float(ta),float(tb)],width=m,power=power,error=repr(exc)))
                save()
    save()
    print('complete short-chord vertex result',dict(source=A.world,raw=raw.world,vertices=len(cache),
          best={m:max((v.get('excluded_common_metric_error',0) for v in rows if v['width']==m and v['physical_family']=='retained registered world'),default=0) for m in (3,6,21)},
          failures=failed),flush=True)


if __name__=='__main__':main()
