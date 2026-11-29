"""R865. Measure the two complete, already paid R860 meshes and optionally a received R862 axis field."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np

from r851_native_paid_book import Book,ClockStop,aid,plain,rebuild,save_json,sha
from r860_enclosed_material_metric_and_hard_traces import Target
from r860_whole_positive_outer_collar import pack
from r862_actual_completed_world_donor import Original,Donor
from r862_raw_central_curvature_and_complete_gram_boxes import RawCentralAtlas
from r862_two_marked_axis_curvatures_and_same_physical_seed import AxisBalancedSeed
from r865_broad_stationary_bottom_and_physical_gates import recapped_pair,geometry,two_directions
from r865_complete_support_boxes_and_sphere_integral import fixed_vertices,image_boxes,integral_face,finish
from r865_received_axis_visible_order_and_true_gap import finite_order

GEOM='r860_complete_two_material_meshes_and_all_geometric_queries'
OBS='r860_all_ordinary_physical_rows_and_finite_whole_shell_observation'
AXIS='r862_complete_signed_axis_same_primitive_and_full_cells'


class ReceivedAxisUnits:
    """Exact native keys point to verified files of a single completed, receipted R862 allocation."""
    def __init__(self,root,pin,book):
        self.root=Path(root);self.book=book
        raw=(self.root/'r865-selected-r862-units.json').read_bytes()
        if sha(raw)!=pin['member_index_sha256']:raise ValueError('different original R862 unit receipt')
        doc=json.loads(raw)
        for k in ('identity','run_id','artifact_id','artifact_sha256','cost_sha256'):
            if doc[k]!=pin[k]:raise ValueError('different native R862 provenance: '+k)
        self.identity=doc['identity'];self.rows={}
        for row in doc['members']:
            key=(row['kind'],plain(row['key']))
            if key in self.rows:raise ValueError('duplicate native R862 scientific key')
            self.rows[key]=row
        if sum(k[0]==AXIS for k in self.rows)!=2:raise ValueError('both paid axis primitives required')
        ledger=(self.root/'cost.jsonl').read_bytes()
        if sha(ledger)!=doc['cost_sha256']:raise ValueError('the complete earlier ledger must accompany the native controls')
        self.cost=dict(bytes=len(ledger),sha256=sha(ledger),rows=len(ledger.splitlines()),
                       source_run=pin['run_id'],source_zip=pin['artifact_sha256'])

    def unit(self,kind,key,compute):
        item=self.rows.get((kind,plain(key)))
        if item is None:
            if kind==AXIS:raise ValueError('selected paid R862 axis does not match the inherited shape')
            return self.book.unit('r865_new_underlying_source_query',[kind,key],compute)
        path=(self.root/item['member']).resolve()
        if self.root.resolve() not in path.parents:raise ValueError('invalid original unit path')
        with path.open('rb') as src:
            if hashlib.file_digest(src,'sha256').hexdigest()!=item['sha256']:raise ValueError('changed R862 original unit')
            src.seek(0)
            with np.load(src,allow_pickle=False) as file:
                meta=json.loads(file['meta'].tobytes())
                if meta['id']!=self.identity or meta['kind']!=kind or meta['key']!=key:raise ValueError('R862 native semantic mismatch')
                return rebuild(meta['data'],file)


def sphere(book,key,active,fixed,levels):
    totals=[]
    for level in levels:
        tiles=[];n=1<<level
        for face in range(6):
            for row in range(n):
                for j in range(0,n,8):
                    stop=min(n,j+8)
                    subkey=[*key,level,face,row,j,stop]
                    tiles.append(book.unit('r865_signed_whole_sphere_support_cells',subkey,
                                           lambda:integral_face(active,fixed,face,level,row,j,stop)))
        totals.append(book.unit('r865_all_sphere_area_and_width_moments',[*key,level],
                                lambda:finish(tiles,active,fixed)))
    return totals


def run(book,origin,cfg,axis_pin,axis_path,report,save):
    if len(origin.kinds[GEOM])!=2 or len(origin.kinds[OBS])!=2:
        raise ValueError('two independent true R860 terminal physical and geometric records required')
    mesh_reads=origin.kinds[GEOM] if axis_pin is None else ()
    # Standalone received R862 continuations never replay native R860 cap observations.
    for n,key in enumerate(mesh_reads):
        k=['r860-terminal-439',origin.qkey,key]
        original=origin.get(GEOM,key)
        first,second=book.unit('r865_same_upper_arrays_new_complete_bottom_two_phase_images',k,
                               lambda:recapped_pair(original,**cfg['mesh']))
        geom=[book.unit('r865_new_geometry_and_retained_native_bounds',k+[j],
                        lambda:geometry(m,original)) for j,m in enumerate((first,second))]
        witnesses=book.unit('r865_two_directions_to_all_new_triangles',k,lambda:two_directions(first,second))
        # A native endpoint's static points are identical in both phases. The
        # active points at phase pi/2 are an exact quarter-turn and permutation.
        fixed=first['label']>1;pa,pb=first['points'],second['points']
        rot=pa[~fixed].copy();rot[:,:2]=np.column_stack((-rot[:,1],rot[:,0]))
        def sorted_rows(x):
            return x[np.lexsort((x[:,2],x[:,1],x[:,0]))]
        if not (np.array_equal(pa[fixed],pb[fixed]) and np.array_equal(sorted_rows(rot),sorted_rows(pb[~fixed]))):
            raise ValueError('two finite phase images fail literal spatial equivariance')
        levels=sphere(book,k+['complete-received-PL'],fixed_vertices(pa[~fixed]),fixed_vertices(pa[fixed]),cfg['PL_levels'])
        report['original_meshes'][str(n)]=dict(original_key=key,spatial_q=origin.qkey,
              phase_geometry=[dict(bound=g['finite_three_diameter_classes']['mixed_all_azimuth']['length'],
                    stationary=g['finite_three_diameter_classes']['stationary']['length'],
                    active=g['finite_three_diameter_classes']['active'][0][0],
                    sampled_curvature=g['abs_curvature'],sampled_ranges=g['samples'],
                    new_ordered_violations=g['new_to_retained']['violations']) for g in geom],
              strongest_unaligned_PL_lower=float(max(a['lower'] for a in witnesses)),
              complete_PL_alignment_moments=levels,certifies_continuous_parent=False)
        save()
    for i,key in enumerate(origin.kinds[OBS]):
        row=origin.get(OBS,key)
        report['original_material_observations'][str(i)]=dict(key=key,summary=row['summary'])
    save()
    if axis_pin is None:
        return 'completed_received_R860_entire_meshes'
    layer=ReceivedAxisUnits(axis_path,axis_pin,book)
    donor=Donor(origin,layer,cfg['collar'])
    seed=AxisBalancedSeed(origin.mother,donor.collar,layer,prior_axis_rows=origin.axis_records(),**cfg['axis'])
    atlas=RawCentralAtlas(seed,Target(donor.collar))
    k=['R862-exact-raw-native',axis_pin['identity'],axis_pin['member_index_sha256'],origin.qkey]
    report['received_R862_cost']=layer.cost
    report['whole_raw_euclidean_cone']=book.unit('r865_received_finite_axis_visible_section_full_order',k,
                                            lambda:finite_order(atlas,cfg['order_depth']))
    save()
    for nr,na in cfg['continuous_spatial_levels']:
        # All extra genuine R860 cap queries are completed before opening a
        # new integration transaction. Cache hits read the original state.
        from fractions import Fraction as Q
        from r860_whole_positive_outer_collar import CUT
        for j in range(1,nr+1):donor.collar_point(CUT*Q(j,nr))
        label=k+[nr,na]
        cloud=book.unit('r865_full_continuous_occupied_spatial_boxes',label,lambda:image_boxes(atlas,donor,nr,na))
        report['complete_continuous'][str((nr,na))]=sphere(book,label+['continuous'],cloud['active'],cloud['fixed'],cfg['continuous_sphere_levels'])
        save()
    return 'completed_received_axis_and_two_native_complete_shells'


def main():
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('R865 scientific units use the registered public allocation')
    p=argparse.ArgumentParser()
    p.add_argument('--request-path',type=Path,required=True);p.add_argument('--config',type=Path,required=True)
    p.add_argument('--parent',type=Path,required=True);p.add_argument('--axis-donor',type=Path);p.add_argument('--state',type=Path,required=True)
    a=p.parse_args();req=json.loads(a.request_path.read_bytes());cfg=json.loads(a.config.read_bytes())
    for name,h in req['source_sha256'].items():
        if sha(Path(name).read_bytes())!=h:raise ValueError('changed source: '+name)
    origin=Original(a.parent);pin=req['scope'].get('completed_R862_axis_units')
    if (pin is None)!=(a.axis_donor is None):raise ValueError('incomplete R862 donor binding')
    identity=dict(definition='R865 complete broad stationary bottom and full group alignment',
                  scientific=req['scope']['scientific_bindings'],configuration=cfg,source=origin.ident,
                  source_q=origin.qkey,compact_provider=sha((a.parent/'complete-r860-natural-provider.json').read_bytes()),
                  R862_source=pin,numpy=np.__version__)
    book=Book(a.state,identity,cfg['seconds']);cp=book.root/'continuation.json'
    report=json.loads(cp.read_bytes()) if cp.is_file() else dict(identity=book.ident,original_meshes={},
                                                 original_material_observations={},complete_continuous={})
    if report['identity']!=book.ident:raise ValueError('changed finite observation input')
    def save():save_json(cp,report)
    error=None
    try:reason=run(book,origin,cfg,pin,a.axis_donor,report,save)
    except ClockStop:reason='exact_next_unpaid'
    except Exception as exc:
        import traceback
        reason='evaluation_error';error=repr(exc);traceback.print_exc()
    final=dict(identity=book.ident,reason=reason,error=error,pending=book.next if reason=='exact_next_unpaid' else None,
               actual=report,source_R860_units=3904,source_R860_accepted=14,source_R860_q=origin.qkey,
               source_R860_seconds=origin.fee,source_R855_seconds=origin.fee_33,source_R855_units=33,
               source_selected_a_material=False,whole_shell_isometry_certified=False,paid_units=len(book.index),
               new_research_seconds=book.sci,reading_writing_seconds=book.io,elapsed=time.monotonic()-book.start)
    save_json(book.root/'final.json',final);print('R865_NEW_ENTIRE_IMAGE '+plain(final),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
