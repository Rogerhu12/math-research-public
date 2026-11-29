"""Resolve four separately controlled seams on both full R908 disks against the actual R907 parent."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json

from r885_complete_named_scientific_operands import Book,Pause,put,raw,sha
from r907_true_material_on_two_complete_collars import Collar,I,DEN,MATERIAL
from r907_measure_complete_boundary_worlds_and_four_true_diagonal_seams import endpoint_overlap
from r908_compensated_characteristic_on_an_actual_hard_collar import MAX_AMPLITUDE,compensate
from r908_four_moving_characteristic_charts_and_directed_transport import FourCharts
from r908_true_periodic_boundary_frames_across_deformed_sectors import six
from r908_receive_the_completed_R907_material_and_characters import MaterialDonor


def validate(arms,rows,levels,prior,controls,material):
    if len(arms)!=4 or len(rows)!=4 or any(len(s)!=levels for s in rows):
        raise ValueError('incomplete oriented R908 chart partition')
    peak=[0]*6
    for j in range(4):
        endpoint_overlap(arms[j][0],arms[(j+1)%4][1])
        if prior is not None:
            for a,b in zip(arms[j],prior[j],strict=True):endpoint_overlap(a,b)
        for n,rec in enumerate(rows[j]):
            a=Q(2*n,levels)-1;b=Q(2*(n+1),levels)-1
            if (rec['fixed_cotangent']!=[str(a),str(b)] or rec['base_quarter']!=j
                    or rec['material']!=material or not rec['transported_in_one_fixed_hard_world']):
                raise ValueError('different physical material node, quarter, or continuous angle')
            for k,coeff in enumerate(rec['physical_six']):
                for lo,hi in coeff:peak[k]=max(peak[k],int(hi)-int(lo))
    nonzero=[]
    for seam in controls:
        e=Q(seam['epsilon'])
        lo,hi=(Q(int(a),DEN) for a in seam['true_normal_curvature_at_fixed_diagonal'])
        if not (0<abs(e)<=MAX_AMPLITUDE and (hi<-Q(4,5)*abs(e) if e>0 else lo>Q(4,5)*abs(e))):
            raise ValueError('fixed hard-diagonal normal curvature signal lost')
        nonzero.append(str(min(abs(lo),abs(hi))))
    return dict(quarters=4,periodic_cells=4*levels,material_seams_intersect=True,
                coarse_fine_same_material_diagonal_intersections=prior is not None,
                largest_width_by_physical_jet=[str(Q(k,DEN)) for k in peak],
                four_normal_curvature_lower_bounds=nonzero)


def run(args):
    config=json.loads(args.config.read_bytes());rq=json.loads(args.request_path.read_bytes())
    for path,pin in rq['source_sha256'].items():
        if sha(Path(path).read_bytes())!=pin:raise ValueError('different bound source '+path)
    donor=MaterialDonor(args.parent)
    identity=sha(raw([rq['scope']['scientific_bindings'],config,donor.received['identity'],
                      donor.received['source']['scientific_source']]))
    out=args.state;out.mkdir(exist_ok=True,parents=True);cp=out/'checkpoint.json'
    ck=json.loads(cp.read_bytes()) if cp.exists() else dict(identity=identity,completed={},next=None,complete=False)
    if ck['identity']!=identity:raise ValueError('resume belongs to a different four-seam input')
    book=Book(out,identity,config['seconds']);err=None
    def next_item(label,key):
        ck['next']=[label,key];put(cp,ck)
    try:
        for name,amplitudes in config['controls'].items():
            if len(amplitudes)!=4 or len(set(amplitudes))!=4:raise ValueError('four independent amplitudes required')
            roots=[]
            for e in amplitudes:
                next_item('compensate',e)
                roots.append(compensate(book,identity,Q(e),config['shooting_panels'],config['shooting_iterations']))
            for level in config['levels']:
                bins=level['material_bins'];angles=level['rim_parts']
                for material in config['materials']:
                    tag='-'.join((name,material,level['name']))
                    if tag in ck['completed']:continue
                    key=[name,material,level,[r['epsilon'] for r in roots]]
                    next_item('certified material fraction and four actual transport charts',key)
                    table,reused=donor.table(book,material,bins,lambda:Collar(material,bins).store_table())
                    collar=Collar.restore(material,table)
                    atlas=FourCharts(book,identity,collar,roots,level['strips'],level['strip_angles'])
                    arms=[];rings=[]
                    for j in range(4):
                        cuts=[Q(2*n,angles)-1 for n in range(angles+1)]
                        records=[]
                        for lo,hi in [(Q(-1),Q(-1)),(Q(1),Q(1))]+list(zip(cuts[:-1],cuts[1:],strict=True)):
                            unit_key=[*key,j,str(lo),str(hi)]
                            row=book.unit('R908_actual_registered_scene_six_at_each_angular_interval',unit_key,
                                          lambda:six(atlas,j,lo,hi,level['frame_steps']))
                            records.append(row)
                        arms.append(records[:2]);rings.append(records[2:])
                    prior=next((r for r in reversed(list(ck['completed'].values()))
                                if r['material']==material and r['controls']==name),None)
                    prev=None
                    if prior is not None:
                        p=out/prior['file']
                        if sha(p.read_bytes())!=prior['sha256']:raise ValueError('changed previous registered collar')
                        prev=json.loads(p.read_bytes())['arms']
                    proof=book.unit('R908_same_world_four_complete_periodic_jet_and_seam_comparison',key,
                                    lambda:validate(arms,rings,angles,prev,roots,material))
                    dest=out/(tag+'.json')
                    put(dest,dict(material=material,source_material_reused=reused,true_arclength=str(collar.end),
                                 certified_final_radius=table['rho'][-1],compensators=roots,arms=arms,
                                 whole_registered_circles=rings,validation=proof))
                    ck['completed'][tag]=dict(controls=name,material=material,level=level['name'],file=dest.name,
                                              sha256=sha(dest.read_bytes()),validation=proof)
                    put(cp,ck)
        ck['complete']=True;ck['next']=None
    except Pause:ck['next']=book.next
    except Exception as exc:
        err=repr(exc);ck['next']=book.next or ck['next']
        raise
    finally:
        put(cp,ck)
        ledger=book.fees.read_bytes() if book.fees.exists() else b''
        fees=list(map(json.loads,ledger.splitlines()))
        if len(set(r[0] for r in fees))!=len(fees):raise ValueError('duplicate R908 fee')
        outcome=dict(identity=identity,original_source=donor.received,completed=ck['complete'],reports=ck['completed'],
                     whole_journal_sha256=sha(ledger),operands=len(fees),scientific_ns=sum(r[2] for r in fees),
                     new_units=book.new,new_scientific_ns=book.ns,old_reads=book.old,error=err,exact_next=ck['next'],
                     outer_bridge_attached=False,closed_surface_certified=False)
        put(out/'final.json',outcome);print('R908_COMPLETE_SEAMS',raw(outcome).decode(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('config','request-path','parent','state'):p.add_argument('--'+name,required=True,type=Path)
    run(p.parse_args())
