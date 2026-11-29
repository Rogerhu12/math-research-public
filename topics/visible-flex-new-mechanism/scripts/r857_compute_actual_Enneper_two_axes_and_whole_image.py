"""R857. Two attained axial points and the original finite whole-image position budgets."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import os
from pathlib import Path
import numpy as np

from r851_native_paid_book import Book,ClockStop,aid,plain,rebuild,save_json
from r857_literal_shoulder_axis_and_bottom_pairs import actual_two_rays,literal
from r857_complete_finite_shoulder_position_bounds import R,rational,position_budget
from r857_all_spatial_coefficients_world_enclosure import amplitudes,radial_basis,vectors,general_position_budget

PARENT='88b9cfebb4fa9bc0e8a0dea84a6456b08b765a426f452a69f56dec0c351863a4'
FINAL_Q='fb8f5f9469f51572798428c4836af95aaaa9c368a300a3f7e37b1f058213e76f'
FROZEN='95ac895c2d04215f7817c233f7d8405ad0737b5f82bb980e02e229d9055e2622'
KIND='physical_tangent_shoulder_complete_control_net'
NET_KEY=[97,97,4,12]
ORDERS=[(8,1,12,50000),(24,2,36,350000),(72,3,72,1000000)]


def sh(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for buf in iter(lambda:f.read(2**20),b''):
            h.update(buf)
    return h.hexdigest()


def verify(p,d):
    if p.stat().st_size!=d['bytes'] or sh(p)!=d['sha256']:
        raise ValueError('original bytes changed at '+str(p))
    return p


def source(folder,pin):
    report=json.loads(verify(folder/'complete-r851-natural-provider.json',pin).read_bytes())
    if report['source_identity']!=PARENT or report['native_units']!=10540 or report['new_science']!=0:
        raise ValueError('different completed source or new scientific work in transport')
    cp=json.loads(verify(folder/'checkpoint.json',report['original_state']['checkpoint.json']).read_bytes())
    final=json.loads(verify(folder/'final.json',report['native_final']).read_bytes())
    if cp!=final['current'] or not final['completed_schedule'] or cp['q_identity']['sha256']!=FINAL_Q:
        raise ValueError('different complete finite marked surface')
    q=np.asarray(cp['q'],dtype='<f8')
    design=json.loads(verify(folder/'frozen-metric.json',report['original_state']['frozen-metric.json']).read_bytes())
    if aid(q)!=cp['q_identity'] or aid(q[-10:])!=cp['frozen'] or cp['frozen']['sha256']!=FROZEN or not np.array_equal(q[-10:],design['coefficients']):
        raise ValueError('different actual coefficient vector or frozen material')
    manifest=json.loads(verify(folder/'selected-original-units.json',report['selected-original-units.json']).read_bytes())
    n=report['selected']['control_net']['filename']
    def obj(k):
        idx=manifest[k]
        if not k.startswith('units/') or Path(k).name!=k.removeprefix('units/'):
            raise ValueError('bad compact path')
        with np.load(verify(folder/k,idx),allow_pickle=False) as pack:
            meta=json.loads(bytes(pack['meta']).decode())
            if [meta['kind'],meta['key'],meta['id']]!=[idx['kind'],idx['key'],PARENT]:
                raise ValueError('different original identity')
            return rebuild(meta['data'],pack)
    index=manifest['units/'+n]
    if index['kind']!=KIND or index['key']!=NET_KEY:
        raise ValueError('different control net')
    return report,q,obj('units/'+n),manifest,obj


def actual_bottom(manifest,obj,q):
    records=[k for k,r in manifest.items() if r['kind']=='closed_mesh_and_both_normals' and r['key'][1]==aid(q)]
    if len(records)!=1:
        raise ValueError('need the original final raw physical closed mesh')
    P,N,_,labels,_=obj(records[0])
    radial=np.hypot(P[:,0],P[:,1])
    sel=(labels==3)&(radial>.26)&(radial<.97)
    if np.count_nonzero(sel)<5 or not np.all(P[sel,2]==P[sel,2][0]) or not np.all(N[sel]==[0.,0.,-1.]):
        raise ValueError('the original unmarked flat bottom was not identified')
    return dict(native=records[0],world_z=float(P[sel,2][0]),vertices=int(sel.sum()),
                normal=[0,0,-1])


def axis_vector(point,axis,q):
    read=lambda v:Q(int(v[0]),int(v[1]))
    t,r,z=(read(point[k]) for k in ('t','rho','z'))
    co=[R(float((-1)**(k//2))) if axis and k%2==0 else R(1.) for k in range(15)]
    dr,dz=amplitudes(vectors(q,(6,7,3),4),radial_basis([t],[t],(6,7,3)),co)
    def ans(v):
        return [float(np.asarray(v.lo).item()),float(np.asarray(v.hi).item())]
    return dict(t=str(t),rho=ans(rational(r)+dr),z=ans(rational(z)+dz))


def valley_balls(valley,bottom,stored):
    rr=R(*valley['rho']);zz=R(*valley['z'])
    spans={}
    bb0,bb1=[rational(Q(int(n),int(d))) for n,d in stored['bottom_z']]
    for key,bb in [('real_ideal_marked_bottom',R(bb0.lo,bb1.hi)),
                   ('literal_native_flat_disk',R(bottom['world_z']))]:
        d=zz-bb
        spans[key]=dict(vertical_gap=[float(d.lo),float(d.hi)],
            donor_unmarked_disk_position=bool(rr.lo>.25 and rr.hi<1.02),
            strictly_inside_inward_ball=bool(rr.lo>.25 and rr.hi<1.02 and d.lo>0 and d.hi<.136-2e-16))
    return spans


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--compact',type=Path,required=True);ap.add_argument('--request-path',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True);ap.add_argument('--seconds',type=int,default=1800)
    a=ap.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('public completed-source consumer only')
    pin=json.loads(a.request_path.read_bytes())['scope']['completed_r851_provider']
    report,q,net,manifest,obj=source(a.compact,pin)
    scripts={p.name:sh(p) for p in (Path(__file__),*(Path(__file__).parent/n for n in (
        'r851_native_paid_book.py','r857_literal_shoulder_axis_and_bottom_pairs.py',
        'r857_complete_finite_shoulder_position_bounds.py','r857_all_spatial_coefficients_world_enclosure.py')))}
    book=Book(a.out,dict(actual_parent=report['source'],provider_pin=pin,sources=scripts,
                         ideal_cylinder_policy='R857-positive-source-C0-cap-completions-v1',orders=[list(o) for o in ORDERS]),a.seconds)
    # The cylinder includes the R851 static analytic profile (r<=1.097,
    # marked z>=-.75755) and the exact-coefficient finite-shift positive
    # outer collar of the R857 theorem, whose full height change is <2.1e-8.
    # The upper/lower decimal values have substantial slack. An unqueried
    # floating-point spline with repeated microscopic knots is not assumed.
    rem=dict(coverage="continuous_completion",radius_upper=1.098,z_lower=-.759,z_upper=-.609999,
             source='R851 real static fillet with all three markers; any entire zero-field deep collar in this cylinder, including the analytic positive-slope completion')
    result=dict(parent_actual_units=report['native_units'],parent_exclusive_seconds=report['parent_scientific_seconds'],
        parent_archive_io=report['parent_archive_io_seconds'],original_accepted=16,original_complete_q=aid(q),
        original_frozen=report['official_frozen'],independent_of_unseen_tail_pair_test=True,
        whole_position_scope='all full continuous cap completions obeying the registered cylinder; no literal all-real IEEE spline assumption',
        complete=False,levels=[])
    try:
        bf=book.unit('r857_original_finite_bottom_held_normal_at_all_unmarked_points',[PARENT,aid(q)],
                     lambda:actual_bottom(manifest,obj,q))
        zero=np.zeros_like(q)
        points=book.unit('r857_literal_both_axes_and_two_bottoms',[NET_KEY,12,bf['world_z']],
                     lambda:actual_two_rays(net,zero,depth=12,finite_bottom_z=bf['world_z']))
        result['zero_field_axes']=points
        for axis,tag in enumerate(('high','valley')):
            result['final_'+tag]=book.unit('r857_true_346_perturbation_at_retained_axis_witness',
                [aid(q),axis,points[tag]],lambda axis=axis,tag=tag:axis_vector(points[tag],axis,q))
        result['final_valley_two_ordered_bottom_tests']=book.unit('r857_frozen_complete_field_vertical_normal_ball',
                [aid(q),result['final_valley'],bf],lambda:valley_balls(result['final_valley'],bf,points['analytic_bottom']))
        for angl,sub,disk,budget in ORDERS:
            opts=dict(angular=angl,radial_sub=sub,disk_steps=disk,pair_budget=budget)
            level={}
            for key,v in [('zero',zero),('final346',q)]:
                compute=(lambda:position_budget(net,zero,points['high'],rem,**opts)) if key=='zero' else (
                    lambda:general_position_budget(net,q,(6,7,3),4,points['high'],rem,tail_depth=16,**opts))
                level[key]=book.unit('r857_whole_closed_quarter_position_and_diameter',
                     [aid(v),rem,opts],compute)
            result['levels'].append(level)
        result['complete']=True
    except ClockStop:
        result['stop']='next_unpaid_actual_world_enclosure'
    finally:
        result.update(next=book.next,new_units=book.saved,recovered=book.used,
                      allocation_science=book.sci,native_io=book.io)
        save_json(a.out/'final.json',result)
        print('R857_TRUE_FINITE_POSITION '+plain(result),flush=True)


if __name__=='__main__':main()
