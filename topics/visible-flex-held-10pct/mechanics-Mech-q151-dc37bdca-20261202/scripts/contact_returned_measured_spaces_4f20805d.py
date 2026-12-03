"""Receive actual signed hand equilibria and matched-grid space comparisons from independently published small records."""
import argparse
import hashlib
import json
import math
from pathlib import Path


def require(cond,msg):
    if not cond:
        raise ValueError(msg)


def signed(path,h):
    data=path.read_bytes()
    require(hashlib.sha256(data).hexdigest()==h,'Different source '+str(path))
    return json.loads(data)


def compare(row):
    co,fi=row['coarse'],row['fine']
    absolute=abs(fi-co)
    rel=absolute/abs(fi) if fi else None
    old=row['relative_to_fine']
    require((rel is None and old is None) or (rel is not None and old is not None and math.isclose(old,rel,rel_tol=1.e-12,abs_tol=1.e-14)),
            'Different engineering denominator')
    return dict(coarse=co,fine=fi,absolute_difference=absolute,relative_to_fine=rel,within_two_percent=None if rel is None else rel<=.02)


def receive(reg, dest, project):
    base=Path('results/runs')/str(reg['run'])/('extension-1-'+reg['case'])
    report=signed(project/base/'run.json',reg['run_sha256'])
    require(report['source_sha']==reg['source_sha'] and report['solver_step']=='success'
            and report['run_id']==str(reg['run']) and report['case']==reg['case'],'Different actual job')
    def get(name):
        return signed(project/base/'output'/name,report['outputs'][name]['sha256'])
    summary=get('ritz_summary.json')
    require(summary['stage']=='complete' and report['script_sha256']==summary['producer_sha256']
            and summary['detailed_sha256']==report['outputs']['ritz_result.json']['sha256'],'Different signed result')
    args=report['job']['args'];flag='--parent-plan' if '--parent-plan' in args else '--plan'
    planname=args[args.index(flag)+1].removeprefix('{task}/')
    plan=signed(project/planname,args[args.index(flag+'-sha256')+1])
    require(summary['parent']==plan['anchor'] and summary['parent']['index']==reg['index'] and
            summary['parent']['direction']==reg['direction'],'Wrong selected history')
    final=summary['final'];head=summary['spectrum_head'];inc=summary['inclusion'];term=summary['terminal_arrays']
    ep=report['outputs'][summary['endpoint']];native=ep['npy_raw_payload_sha256']
    require((native['x.npy'],native['d.npy'])==(final['x_sha256'],final['d_sha256'])
            and term['x_sha256']==final['x_sha256'] and term['d_sha256']==final['d_sha256']
            and term['W_sha256']==inc['fine_W_sha256'] and inc['old_columns_retained_exact']
            and inc['old_allowed']+inc['added']==inc['fine_allowed']
            and head['dimension']==inc['fine_allowed']+reg['finger_coordinates'] and
            math.isclose(head['projected_inf'], final['projected_inf'], abs_tol=2.e-10,rel_tol=2.e-7),
            'Wrong equilibrium, signed chart or endpoint')
    require(set(summary['source_axes'])=={'g3t512','g5t256'} and final['source_rule']=='g5t512','Different independent shell rules')
    spectrum=None
    if reg.get('spectral_member'):
        name=reg['spectral_member'];s=get(name)['spectrum']
        lam=s['sorted_eigenvalues']
        require(summary['spectrum_sha256']==report['outputs'][name]['sha256'] and len(lam)==head['dimension']
                and all(head[k]==s[k] for k in head) and min(lam)==s['active_side_lowest'] and
                all(u<=v for u,v in zip(lam,lam[1:])),'Different measured spectrum')
        spectrum=dict(member=name,sha256=summary['spectrum_sha256'],smallest=lam[0],second=lam[1],largest=lam[-1],
                      below_minus_tolerance=sum(x< -head['tolerance'] for x in lam),inside_zero_band=sum(abs(x)<=head['tolerance'] for x in lam))
    quantities={k:compare(v) for k,v in summary['quantities_adjacent'].items()}
    faces={k:compare(v) for k,v in summary['face_adjacent'].items()}
    loc=summary.get('current_material_locations',summary.get('current_peak_locations'))
    require(loc['x_sha256']==final['x_sha256'],'Different peak location coordinates')
    material={}
    for k,ids in loc['controlling'].items():
        material[k]=[]
        for idx in ids:
            item=loc['signed_principal_extrema'][idx];dist=list(item['current_midsurface_chord_to_pressure_peak_mm'].values())
            material[k].append(dict(signed_extremum=idx,chart=item['chart'],side=item['side'],q=item['q'],u_rad=item['u_rad'],
                  strain=item['strain'],body_mm=item['current_midsurface_body_mm'],minimum_pressure_peak_chord_mm=min(dist) if dist else None))
    axes={}
    for key,v in summary['source_axes'].items():
        axes[key]=dict(projected_inf=v['projected_inf'],stationary=v['stationary'],items={k:compare(r) for k,r in v['physics'].items()})
    out=dict(source=reg,registered_plan=planname,plan_sha256=args[args.index(flag+'-sha256')+1],
       summary_sha256=report['outputs']['ritz_summary.json']['sha256'],detail_sha256=summary['detailed_sha256'],
       endpoint=summary['endpoint'],endpoint_sha256=ep['sha256'],physical_final=final,actual_spectrum_head=head,
       full_spectrum_member_checked=spectrum,actual_source_axes=axes,
       inclusion={k:inc[k] for k in ('old_allowed','fine_allowed','added','fine_coordinates','old_columns_retained_exact')},
       material_pad_and_peak_locations=material,contact_parameters=reg['contact'],space_quantities=quantities,
       matched_peak_grid=reg['grid'],matched_grid_peak_quantities=faces,peak_quadrature_checks=summary['face_sampling'],
       actual_parent=summary['parent'],scope='Separate adjacent displacement-space, material integration, field sampling and periodic contact measurements, each at this actual held configuration.')
    if 'coarser_pad_at_same_field' in summary:out['coarser_pad_at_same_field']=summary['coarser_pad_at_same_field']
    if 'hand_adjacent' in summary:out['hand_adjacent']=summary['hand_adjacent']
    if 'spectrum_switch_refinement' in summary:out['activity_refinement']=summary['spectrum_switch_refinement']
    dest.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    for spec in json.loads(args.plan.read_bytes())['records']:
        receive(spec,args.out/spec['output'],args.root)
