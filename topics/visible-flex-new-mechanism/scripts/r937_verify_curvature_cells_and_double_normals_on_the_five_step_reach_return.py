"""Outward verification of positive-width cells around the measured curvature and double-normal sites of state 34."""
import argparse
from collections import deque
from fractions import Fraction as Q
import io
import json
import time
from pathlib import Path

import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,hull,interval
from r937_directed_two_open_collars_and_frozen_target import START,END,T,cross,norm2
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_polish_the_two_retained_neighbor_displacements_and_witness_the_actual_diameter import Bands,checked,member
from r937_restricted_cartesian_two_jets_for_the_measured_wide_shell import AcceptedBoxes,intersection

OFFICIAL='67f88a60990da52dbe05829348c850bfc2ef2959e313e0f55d3f9f3aa15495dd'
R=Q(9,100)
ZERO=interval(0)


def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),ZERO)
def same(a,b,c):return [x+c*y for x,y in zip(a,b,strict=True)]
def mid(v):return (v.lo+v.hi)/2
def ends(v):return [str(v.lo),str(v.hi)]
def box_key(box):return [str(v) for v in box]


def geometry(Y,r,rr):
    _,u,v,tt,tp,pp=Y;N=cross(u,v);area=norm2(N)
    if area.lo<=0:return dict(regular=False,curvature_below=False)
    # Orthogonalize at the midpoint of the interval bounds. The rational shear
    # need not be geometrically exact: any nonsingular basis is legitimate.
    vv=norm2(v);k=-mid(dot(u,v))/mid(vv);a=same(u,v,k)
    form=(norm2(a),dot(a,v),vv)
    h=(dot(N,same(same(tt,tp,2*k),pp,k*k)),dot(N,same(tp,pp,k)),dot(N,pp))
    length=area.sqrt();psd=[];margin=[]
    for sign in (-1,1):
        a,b,c=[length*x+sign*r*z for x,z in zip(form,h,strict=True)]
        det=a*c-b.sq()
        psd.append(a.lo>=0 and c.lo>=0 and det.lo>=0)
        margin.append([str(a.lo),str(c.lo),str(det.lo)])
    local=rr*h[0].sq()/(area*form[0].sq()) if form[0].lo>0 else None
    return dict(regular=True,curvature_below=all(psd),two_signed_psd_margins=margin,
                diameter_radius_lower_reject=bool(local is not None and local.lo>1),
                reject_direction=[str(1),str(k)],radius_lower_squared_normal_curvature=ends(local) if local else None,
                radius_sq_from_origin_hi=str(norm2(Y[0]).hi))


def two_normal(X,Y,side,r):
    V=[[v[0],v[1],side*v[2]] for v in Y]
    d=[q-p for p,q in zip(X[0],V[0],strict=True)];ds=norm2(d)
    proj=[dot(v,d) for v in (X[1],X[2],V[1],V[2])]
    return dict(distance_squared=ends(ds),dot_product_bounds=[ends(x) for x in proj],
                reaches_diameter=ds.lo>=4*r*r,one_tangent_excludes_zero=any(x.lo>0 or x.hi<0 for x in proj),
                separated_images=ds.lo>0)


def neighborhood(t,p,h,w):
    return (max(START,t-h),min(END,t+h),max(Q(0),p-w),min(Q(1),p+w))


def read(a):
    world=restore(a,a.radius_sha);bands=Bands(world,a.parent)
    with checked(a.current,OFFICIAL) as z:
        data=json.loads(member(z,'summary.json'));row=data['steps'][-1];accepted=data['accepted'][-1]
        if not data['complete'] or data.get('error') or len(data['accepted'])!=5 or row['accepted']!=accepted:
            raise ValueError('wrong actual five-step descendant')
        trials=[c['current_geometry'] for c in row['trials'] if c['trust']==accepted['trust'] and c['mode']==accepted['mode']
                and c['fraction']==accepted['line'] and c.get('current_geometry')]
        if len(trials)!=1:raise ValueError('missing last accepted actual witness table')
        finite,exact=bands.with_q(accepted['output_matrix_updates']).collapsed()
        with np.load(io.BytesIO(member(z,'actual-two-band-spatial-operand.npz')),allow_pickle=False) as v:
            if not np.array_equal(finite.q,v['q']) or [[str(x) for x in r] for r in finite.sources]!=v['sources'].tolist():
                raise ValueError('two actual smoothing matrices or measured supports differ')
    return AcceptedBoxes(world,exact),exact,trials[0]


def leaf(field,exact,box,r,rr):
    a,b,p,q=box
    try:
        y=field.field(*box);result=geometry(y,r,rr)
        result['box']=box_key(box);result['physical_six']=[[ends(x) for x in row] for row in y]
        # The center intersection checks all eighteen actual components, including second derivatives.
        center=exact.directed((a+b)/2,(p+q)/2)
        for A,B in zip(y,center,strict=True):
            for x,z in zip(A,B,strict=True):intersection(x,z)
        return result
    except ArithmeticError as exc:
        if 'disagree' in str(exc):raise
        return dict(box=box_key(box),regular=False,curvature_below=False,unresolved=str(exc))


def paths(field,A,B,side):
    if side!=1:return None
    lo=min(A[0],B[0]);hi=max(A[1],B[1]);p=min(A[2],B[2]);q=max(A[3],B[3])
    if q-p>Q(1,4) or hi-lo>Q(1,30):return None
    try:
        y=field.field(lo,hi,p,q)
        return norm2(y[1]).sqrt().hi*(hi-lo)+2*PI.hi*norm2(y[2]).sqrt().hi*(q-p)
    except ArithmeticError:return None


def global_cover(field,exact,rr,state,out,seconds):
    start=time.monotonic()
    cuts=sorted(set(field.cuts))
    if cuts[0]!=START or cuts[-1]!=END:raise ArithmeticError('incomplete original material interval')
    work=deque((a,b,Q(i,8),Q(i+1,8),0) for a,b in zip(cuts[:-1],cuts[1:],strict=True) for i in range(8))
    done=[];unresolved=[];tested=0
    def area(row):
        a,b,p,q=row[:4];return (b-a)*(q-p)
    def snapshot():
        good=sum((area(v) for v in done),Q(0));bad=sum((area(v) for v in unresolved),Q(0))
        pending=sum((area(v) for v in work),Q(0))
        if good+bad+pending!=END-START:raise ArithmeticError('actual radial/angle accounting mismatch')
        state['curvature_cover']=dict(radius=str(R),radial_start=str(START),radial_end=str(END),
               eligible_angular_turn='[0,1]',tested=tested,proven=len(done),pending=len(work),unresolved=len(unresolved),
               proven_measure=str(good),unresolved_measure=str(bad),pending_measure=str(pending),
               complete_moving_annulus_curvature=not work and not unresolved)
        with (out/'whole-curvature-frontier.json').open('w') as f:
            json.dump(dict(accepted=[[box_key(v[:4]),v[4]] for v in done],
                           unresolved=[[box_key(v[:4]),v[4]] for v in unresolved],
                           pending=[[box_key(v[:4]),v[4]] for v in work]),f,separators=(',',':'))
        with (out/'summary.json').open('w') as f:json.dump(state,f,separators=(',',':'))
    snapshot()
    while work and time.monotonic()-start<seconds:
        a,b,p,q,depth=work.popleft();tested+=1
        rec=leaf(field,exact,(a,b,p,q),R,rr)
        if rec['curvature_below']:
            done.append((a,b,p,q,rec['two_signed_psd_margins']))
        elif rec.get('diameter_radius_lower_reject'):
            unresolved.append((a,b,p,q,rec))
            state['strict_reach_rejection_at_actual_diameter']=rec
            snapshot();break
        elif depth>=40:
            unresolved.append((a,b,p,q,rec.get('unresolved','signed curvature forms remain unresolved')))
        else:
            # Alternate the two true coordinates. Every branch refines both,
            # including very thin radial pieces from distinct binary endpoints.
            if depth%2==0:
                m=(p+q)/2;children=[(a,b,p,m,depth+1),(a,b,m,q,depth+1)]
            else:
                m=(a+b)/2;children=[(a,m,p,q,depth+1),(m,b,p,q,depth+1)]
            if tested%7==0:work.extendleft(reversed(children))
            else:work.extend(children)
        if tested<=3 or tested%12==0:snapshot()
    snapshot()


def run(a):
    field,exact,records=read(a);rr=Q(records['diameter']['radius_squared_lower'])
    state=dict(source_run=46352652327,source_digest=OFFICIAL,spatial_state=34,comparison_radius=str(R),
               measured_radius_squared_lower=str(rr),diameter_upper_three_certified=False,
               neighborhoods=[],double_normals=[],global_curvature=False,global_reach=False,complete=False)
    def save():
        with (a.out/'summary.json').open('w') as out:json.dump(state,out,separators=(',',':'))
    save();start=time.monotonic()
    try:
        if a.mode=='whole':
            global_cover(field,exact,rr,state,a.out,a.seconds)
            state['complete']=True;save();return
        sites=[tuple(map(Q,v['label'])) for v in records['peaks']]
        for t,p in dict.fromkeys(sites):
            entry=dict(label=[str(t),str(p)],levels=[]);state['neighborhoods'].append(entry)
            # Begin close to the measured direction, then increase a genuinely certified
            # rectangle. Each satisfied cell covers all material directions and every point.
            small=None
            for h in (Q(1,2**25),Q(1,2**30),Q(1,2**36)):
                box=neighborhood(t,p,h,32*h)
                rec=leaf(field,exact,box,R,rr);entry['levels'].append(rec);save()
                if rec['curvature_below']:small=h;break
            if small:
                for _ in range(8):
                    small*=4;rec=leaf(field,exact,neighborhood(t,p,small,32*small),R,rr)
                    entry['levels'].append(rec);save()
                    if not rec['curvature_below']:break
            if time.monotonic()-start>a.seconds:break
        for obs in records['pairs']:
            if time.monotonic()-start>a.seconds:break
            t,p=map(Q,obs['source']);u,v=map(Q,obs['target']);side=obs['side']
            rec=dict(source=obs['source'],target=obs['target'],reflection=side,levels=[])
            state['double_normals'].append(rec)
            for h in (Q(1,2**21),Q(1,2**27),Q(1,2**34)):
                A=neighborhood(t,p,h,24*h);B=neighborhood(u,v,h,24*h)
                try:
                    result=two_normal(field.field(*A),field.field(*B),side,R)
                    if not result['reaches_diameter'] and not result['one_tangent_excludes_zero']:
                        L=paths(field,A,B,side)
                        result['intrinsic_path_length_upper']=str(L) if L is not None else None
                        result['short_if_global_curvature_certified']=L is not None and L<PI.lo*R
                    rec['levels'].append(dict(source_box=box_key(A),target_box=box_key(B),**result))
                    save()
                    if result['reaches_diameter'] or result['one_tangent_excludes_zero'] or result.get('short_if_global_curvature_certified'):break
                except ArithmeticError as exc:
                    if 'disagree' in str(exc):raise
                    rec['levels'].append(dict(source_box=box_key(A),target_box=box_key(B),unresolved=str(exc)));save()
        state['all_measured_peak_sites_attempted']=len(state['neighborhoods'])==len(set(sites))
        state['all_measured_pair_sites_attempted']=len(state['double_normals'])==len(records['pairs'])
        state['complete']=True;save()
    except Exception as e:
        state['error']=type(e).__name__+': '+str(e);save();raise
    finally:
        stats=dict(complete=state['complete'],error=state.get('error'),spatial_state=34,
                   whole_curvature=False,whole_reach=False,cover=state.get('curvature_cover'),
                   peaks=[[r['label'],[z['box'] for z in r['levels'] if z['curvature_below']][-1:]] for r in state['neighborhoods']],
                   pairs=[[r['source'],r['target'],r['reflection'],r['levels'][-1] if r['levels'] else None] for r in state['double_normals']])
        print(json.dumps(stats,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','parent','current','out'):
        ap.add_argument(k,type=str if k=='radius_sha' else Path)
    ap.add_argument('--seconds',type=int,default=600)
    ap.add_argument('--mode',choices=('whole','witness'),default='witness')
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);run(args)
