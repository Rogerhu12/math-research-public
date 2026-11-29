"""Measure two exact R907 disks, entire-rim boxes and all four diagonal hard labels."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

from r885_complete_named_scientific_operands import Book, Pause, put, raw, sha
from r907_true_material_on_two_complete_collars import Collar, MATERIAL, DEN, I
from r907_directed_characteristic_strips_and_two_full_traces import Atlas
from r907_periodic_six_jets_at_the_full_isometric_rim import six,phase

ROOT=Path('r907-complete-collar-state')


def box(token):
    return I(*map(int,token))


def copies(reading):
    result=[]
    for j in range(4):
        rows=[[x.pack() for x in phase(list(map(box,row)),j)] for row in reading['physical_six']]
        n=[(((-1)**j)*x).pack() for x in phase(list(map(box,reading['oriented_normal'])),j)]
        result.append(dict(cotangent=reading['sector_cotangent_bounds'],quarter=j,
                           physical_six=rows,oriented_normal=n))
    return result


def endpoint_overlap(left,right):
    for (a,b) in zip(left['physical_six']+[left['oriented_normal']],
                     right['physical_six']+[right['oriented_normal']],strict=True):
        for x,y in zip(a,b,strict=True):
            box(x).meet(box(y))


def summary(record,lo,hi,arms,previous=None):
    if len(record)!=len(lo) or lo[0]!=-1 or hi[-1]!=1 or lo[1:]!=hi[:-1]:
        raise ValueError('angular chart has missing rays')
    old_left=copies(arms[0]);old_right=copies(arms[1])
    for j in range(4):
        # cot(phi)=-1 means phi=3*pi/4; in the next sector the same angle has cot(phi)=+1.
        endpoint_overlap(old_left[j],old_right[(j+1)%4])
    ranges=[[] for _ in range(6)]
    largest=[Q(0)]*6
    for a,b,reading in zip(lo,hi,record,strict=True):
        if reading['sector_cotangent_bounds']!=[str(a),str(b)]:
            raise ValueError('wrong packed material angle interval')
        for j,row in enumerate(reading['physical_six']):
            width=max(Q(box(x).hi-box(x).lo,DEN) for x in row)
            largest[j]=max(largest[j],width)
            ranges[j].append(str(width))
    if previous is not None:
        # Two independently paid enclosing fields describe identical actual material labels.
        # On the shared named diagonal the true full six-jet must remain in their intersection.
        for old,new in zip(previous,arms,strict=True):
            endpoint_overlap(copies(old)[0],copies(new)[0])
    return dict(full_periodic_partition=True,sector_parts=len(record),
                all_four_true_diagonal_two_jet_intersections=True,
                same_label_coarse_fine_diagonal_intersection=previous is not None,
                maximum_coordinate_width_by_jet=list(map(str,largest)),
                widths_of_all_primary_cells=ranges,physical_six_at_four_exact_arms=old_right)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--config',type=Path,required=True);p.add_argument('--request-path',type=Path,required=True)
    args=p.parse_args();request=json.loads(args.request_path.read_bytes())
    config=json.loads(args.config.read_bytes())
    if request['source_sha256'].get(str(args.config))!=sha(args.config.read_bytes()):
        raise ValueError('different complete R907 numerical schedule')
    identity=sha(raw([request['source_sha256'],config]))
    ROOT.mkdir(exist_ok=True);book=Book(ROOT,identity,config['seconds'])
    cp=ROOT/'checkpoint.json'
    state=json.loads(cp.read_bytes()) if cp.exists() else dict(identity=identity,finished={},next=None,complete=False)
    if state['identity']!=identity:
        raise ValueError('different R907 verified operator or material')
    error=None
    try:
        for level in config['levels']:
            bins,strips,angles,parts,radial=[level[k] for k in ('material_bins','strips','strip_angles','rim_parts','frame_steps')]
            lo=[Q(2*i,parts)-1 for i in range(parts)];hi=lo[1:]+[Q(1)]
            for material in config['materials']:
                tag=material+'-'+level['name']
                if tag in state['finished']:
                    continue
                key=[material,level]
                state['next']=['material_and_sector',key];put(cp,state)
                table=book.unit('R907_integrated_material_radius_and_all_radial_coefficients',[material,bins],
                                lambda:Collar(material,bins).store_table())
                collar=Collar.restore(material,table)
                transport=Atlas(book,identity,collar,strips,angles)
                readings=[];arms=[]
                for a,b in [(Q(-1),Q(-1)),(Q(1),Q(1))]+list(zip(lo,hi,strict=True)):
                    addr=[material,level,str(a),str(b)]
                    item=book.unit('R907_true_frame_and_all_periodic_physical_rim_jets',addr,
                                lambda:six(transport,a,b,radial))
                    if a==b:
                        arms.append(item)
                    else:
                        readings.append(item)
                old=next((state['finished'][s]['arms'] for s in reversed(list(state['finished']))
                          if state['finished'][s]['material']==material),None)
                validation=book.unit('R907_all_four_sector_matches_and_widths',key,lambda:summary(readings,lo,hi,arms,old))
                # Every full angular cell and every periodic copy can be reopened independently.
                output=ROOT/(tag+'-all-rim-cells.json')
                put(output,dict(material=material,level=level,arclength=str(collar.end),
                           conformal_radius=table['rho'][-1],arm_readings=arms,
                           full_circle=[copies(x) for x in readings],validation=validation))
                state['finished'][tag]=dict(material=material,level=level,rim_file=output.name,
                         rim_file_sha256=sha(output.read_bytes()),arms=arms,validation=validation,
                         conformal_radius=table['rho'][-1])
                state['next']=None;put(cp,state)
        state['complete']=True;state['next']=None
    except Pause:
        state['next']=book.next
    except (ValueError,ArithmeticError) as exc:
        error=type(exc).__name__+': '+str(exc)
        state['next']=book.next
    put(cp,state)
    ledger=book.fees.read_bytes() if book.fees.exists() else b''
    lines=list(map(json.loads,ledger.splitlines()))
    ids=[r[0] for r in lines]
    if len(set(ids))!=len(ids):
        raise ValueError('duplicate charge on true collar operator')
    out=dict(identity=identity,complete=state['complete'],current_named_operand=state['next'],
        checked_error=error,issued_operands=len(ids),ledger_sha256=sha(ledger),
        whole_scientific_ns=sum(r[2] for r in lines),this_process_units=book.new,
        new_exclusive_ns=book.ns,reused_units=book.old,archive_io_ns=book.io,
        exact_marked_materials={k:[str(v[0]),str(v[1])] for k,v in MATERIAL.items()},
        full_reports={k:{n:v0 for n,v0 in v.items() if n not in ('arms','validation')} for k,v in state['finished'].items()},
        maximum_widths={k:v['validation']['maximum_coordinate_width_by_jet'] for k,v in state['finished'].items()},
        achieved_scope='every true angle through the separately named collar radius',
        exact_outer_bridge_attached=False,complete_closed_surface_qualified=False)
    put(ROOT/'final.json',out)
    print('R907_COMPLETE_ISOMETRIC_COLLARS',raw(out).decode(),flush=True)
    if error:raise RuntimeError(error)


if __name__=='__main__':
    main()
