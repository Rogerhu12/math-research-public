"""Finish only the missing endpoint comparisons using the saved whole-radius interval table."""
import argparse
from fractions import Fraction as Q
import hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_bracket_wide_through_rays_by_monotone_endpoints_and_keep_an_explicit_route_for_every_offset as clock
import r938_charge_the_full_spatial_frames_and_the_two_endpoint_tangents_of_a_tilted_wide_geodesic as test

ar,rat,bd,hull=clock.ar,clock.rational,clock.bounds,clock.hull


def box(pair):
    return hull(ar(rat(pair[0])),ar(rat(pair[1])))


def norm(v):
    # Bound each squared coordinate by first bounding its absolute value.
    # This also gives a meaningful zero lower bound for broad boxes crossing zero.
    q=[bd(abs(w)) for w in v]
    if not np.isfinite(q).all():raise ArithmeticError('Nonfinite vector entry in the registered differential')
    lo=sum(ar(rat(max(0.,k)))**2 for k,_ in q)
    hi=sum(ar(rat(h))**2 for _,h in q)
    return hull(lo.sqrt(),hi.sqrt())


def interval_output(z,name):
    if len(z)!=2 or not np.isfinite(z).all():
        return dict(unresolved='The directed '+name+' interval lost finite resolution')
    return dict(directed_excess=list(z))


def joint(ports,j,offset,c,ps,ref,ray):
    x,F=ports[0].tilted(j,c,ps[0]);y,G=ports[1].tilted(j+offset,c,ps[1])
    u,m,sd,angle,budget=ref
    # Taking an upper bound on the normalization weakens the necessary spectral
    # inequality while keeping a more stable lower bound on its violation.
    sd_top=bd(sd)[1]
    if not np.isfinite(sd_top) or not sd_top>0:raise ArithmeticError('Unresolved variance upper bound')
    G=[G[0],test.sub(test.mul(angle.cos(),G[1]),test.mul(angle.sin(),G[2])),
        test.add(test.mul(angle.sin(),G[1]),test.mul(angle.cos(),G[2]))]
    A=[test.sub(v,w) for v,w in zip(G,F,strict=True)]
    C=test.add(test.sub(test.sub(y,x),test.linear(G,u)),test.linear(A,m))
    v=test.unit([ar(rat(a)) for a in ray])
    return bd(norm(test.add(test.linear(A,v[:3]),test.mul(v[3]/ar(rat(sd_top)),C)))-budget)


def main():
    P=argparse.ArgumentParser()
    for k in ('input','out','config'):P.add_argument('--'+k,type=Path,required=True)
    a=P.parse_args();cfg=json.loads(a.config.read_bytes());ctx.prec=192;op=cfg['operator']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='enter',new_profile_integrations=0,old_diagonals_repeated=0,old_world_fits=0,rows=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        missing=[]
        def finite(value,path):
            if isinstance(value,dict):return {key:finite(v,path+'/'+str(key)) for key,v in value.items()}
            if isinstance(value,(tuple,list)):return [finite(v,path+'/'+str(i)) for i,v in enumerate(value)]
            if isinstance(value,float) and not np.isfinite(value):missing.append(path);return None
            return value
        clean=finite(doc,'');clean['unresolved_nonfinite_fields']=missing
        t=a.out/'state.tmp';t.write_text(json.dumps(clean,allow_nan=False)+'\n');t.replace(a.out/'summary.json')
    def read(group,name):
        pick=cfg[group][name];f=a.input/group/pick['name']
        if f.stat().st_size!=pick['bytes'] or hashlib.sha256(f.read_bytes()).hexdigest()!=pick['sha256']:raise ValueError('Archive identity mismatch')
        if f.suffix=='.json':return json.loads(f.read_bytes())
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    try:
        save();previous=read('fine','summary');level=previous['levels'][0];raw=read('fine','clock');z=read('chart','definition')
        if (level['cells_requested']!=6144 or level['directed_cell_archive']!=cfg['fine']['clock'] or
            previous['source']['chart']['definition']!=cfg['chart']['definition'] or
            [r['index_shift'] for r in level['rows'] if 'endpoint_turn' in r]!=[1,40,80,120] or
            previous['necessary_B_upper']!='250/73' or previous['opposite_shifts_by_vertical_reflection'] is not True):
            raise ValueError('The directed fine clock or its completed spatial comparisons differ')
        profile=clock.Profile.__new__(clock.Profile)
        profile.rows=[box(v) for v in raw['radius']];profile.w=[box(v) for v in raw['widths']]
        profile.k=[box(v) for v in raw['gauss']]
        profile.p0,profile.p1=map(box,raw['end_radius'])
        profile.lo=np.asarray([bd(v)[0] for v in profile.rows]);profile.hi=np.asarray([bd(v)[1] for v in profile.rows])
        profile.dm=np.array([float(v.mid()) for v in profile.w]);n=previous['actual_boundary_count']
        B=ar(Q(previous['necessary_B_upper']));ports=[test.Endpoints(z[k],n) for k in ('original_left','original_right')]
        ps=[profile.p0,profile.p1];psm=[float(v.mid()) for v in ps];zone=level['definite_cells']
        if not all(k>0 for k in profile.k[slice(*zone)]):raise ValueError('The saved definite band lost its sign')
        fixed=[(box(d['c']),box(d['advance']),box(d['length'])) for d in level['fixed_route_integrals']]
        profile.fixed_routes=fixed
        doc.update(incoming_summary=cfg['fine']['summary'],clock=cfg['fine']['clock'],source=previous['source'],profile=level['profile'],
            old_completed=level['rows'][:4],definite_cells=zone,necessary_B_upper=previous['necessary_B_upper'],
            original_witness_160='The prior wide interval could not be serialized after the fifth endpoint comparisons. Here its saved root, length and path are reused, with the positive variance upper bound and nonnegative coordinatewise vector norm.');save()
        for delta in previous['offsets']:
            if delta in (1,40,80,120):continue
            target=2*arb.pi()*delta/n
            if delta==160:
                marker=level['rows'][4];c=box(marker['constant']);ell=box(marker['length'])
                row=dict(marker);row['frames']=[]
            else:
                shot=profile.shoot(delta,n)
                c=shot.pop('c',None);ell=shot.pop('length_ball',None);row=dict(index_shift=delta,**shot)
                D=np.roll(ports[1].X,-delta,axis=0)-ports[0].X
                j=int(np.argmax(np.linalg.norm(D,axis=1)));xx=ports[0].frame(j)[0];yy=ports[1].frame((j+delta)%n)[0]
                chord=norm(test.sub(yy,xx));route=profile.route(target)
                row['admissible_path']=dict(index=j,route=route,chord=bd(chord),
                    chord_minus_stretched_path_lower_bound=bd(chord-ar(Q(1000001,1000000)).sqrt()*ar(rat(route['length'][1])))[0])
            doc['rows'].append(row);save()
            if c is None:continue
            if not np.isfinite(bd(c)+bd(ell)).all():row['unresolved']='Nonfinite root';save();continue
            c0=float(c.mid());ll=float(ell.mid());B0=float(B.mid())
            row['frames']=[]
            for sign in (-1,1):
                item=dict(sign=sign);row['frames'].append(item)
                try:
                    ref=test.reference(profile,c,B,zone,sign,op['primitive_subdivisions'])
                    j,_,_,_=test.approximate_pair(ports,c0,psm,delta,ref,B0,ll)
                    result=interval_output(joint(ports,j['index'],delta,c,ps,ref,j['ray']),'joint spatial frame')
                    item.update(witness={**j,**result},noise_budget=bd(ref[-1]),reference_angle=bd(ref[-2]))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError,OverflowError) as exc:item['unresolved']=str(exc)
                save()
            i=row['admissible_path']['index'];chord=box(row['admissible_path']['chord'])
            row['euclidean_chord']=dict(index=i,chord=bd(chord),relative_band_excess=bd(chord-ar(Q(1000001,1000000)).sqrt()*ell))
            D=np.roll(ports[1].X,-delta,axis=0)-ports[0].X
            t=ports[0].approximate(c0,psm[0])[:,:,1]
            u=np.roll(ports[1].approximate(c0,psm[1]),-delta,axis=0)[:,:,1]
            try:
                turn=test.turn_candidates(t,u,D,B0,ll)
                result=interval_output(test.turn_at(ports,turn['index'],delta,c,ps,B,ell,turn['ray'],turn['fraction']),'two endpoint tangents')
                row['endpoint_turn']={**turn,**result}
            except (ArithmeticError,ValueError,OverflowError) as exc:row['endpoint_turn']=dict(unresolved=str(exc))
            save()
        all_rows=doc['old_completed']+doc['rows']
        def maximum(items):
            return max(items,key=lambda v:v['interval'][0]) if items else dict(unresolved=True)
        doc['strongest']=dict(
            path_chord_lower=max(r['admissible_path']['chord_minus_stretched_path_lower_bound'] for r in all_rows),
            geodesic_chord=maximum([dict(shift=r['index_shift'],interval=r['euclidean_chord']['relative_band_excess']) for r in all_rows if 'euclidean_chord' in r]),
            two_tangents=maximum([dict(shift=r['index_shift'],interval=r['endpoint_turn']['directed_excess']) for r in all_rows if 'directed_excess' in r.get('endpoint_turn',{})]),
            joint_by_sign=[maximum([dict(sign=s,shift=r['index_shift'],interval=m['witness']['directed_excess']) for r in all_rows for m in r.get('frames',[])
                    if m['sign']==s and 'directed_excess' in m.get('witness',{})]) for s in (-1,1)])
        doc.update(status='complete',scope='Directed bounds on the selected registered finite hard rims, with the same connected positive interval at all offsets. A positive lower endpoint excludes its corresponding hypothesis. An absent through root or unresolved witness does not exclude any surface. Only the chord and through-plus-rim path inequalities here directly apply at finite metric error. No whole-annulus embedding, sign choice or tube follows from absence of a violation.');save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
