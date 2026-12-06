"""Check the three remaining H.6 nonzero-angle full-amplitude fields in the measured material space."""
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
from scipy.linalg import qr

import amplitude_H040_H080_selected_fixed_curve_peak_controls_4f20805d as peak
import amplitude_H060_half0_actual_equator_rows_and_material_phase_midpoints_4f20805d as equator

owner=equator.previous
inputs,shared,radial,require=peak.inputs,peak.shared,peak.radial,peak.require
joint=owner.joint


def recover(a,p,tmp):
    manifest=inputs.document(a,p['parent_manifest'])
    inventory=inputs.document(a,p['inventory'])
    archive=p['field_archive']
    require(manifest['source_sha']==archive['source_commit'] and int(manifest['run_id'])==archive['run_id']
            and manifest['source_recovery']==manifest['solver_step']=='success'
            and inventory['complete_field_coverage'] and inventory['received_controls']==100
            and inventory['new_equilibria']==inventory['new_source_integrations']==0,
            'Different original H.6 two-source field preservation')
    location=tmp/'original_H060_four_curves.zip'
    shared.received.source.archive_download(archive,location)
    fields,records={},{}
    try:
        with ZipFile(location) as z:
            arrays={}
            for name in ('x','G5'):
                entry=inventory['unique_arrays'][name]
                require(entry['sha256']==manifest['outputs'][entry['member']]['sha256'] and entry['count']==97,
                        'Different preserved array bank')
                blob=peak.reader.content(z,entry['member'],manifest['outputs'][entry['member']])
                with np.load(BytesIO(blob),allow_pickle=False) as data:
                    arrays[name]=(data['x_sha256'].copy(),data['values'].copy())
                require(arrays[name][1].shape==(97,2985),'Different original physical dimension')
            for spec in p['controls']:
                degree=spec['degree']
                require(degree in (45,60,90) and degree not in fields,'Invalid original target')
                reg=inventory['curves'][str(degree)]
                require(reg['sha256']==manifest['outputs'][reg['member']]['sha256'] and
                        reg['received_fields']==reg['G5']==25,'Incomplete original fixed-amplitude curve')
                before=inputs.document(a,spec['curve'])[0]
                require(spec['curve']['sha256']==reg['sha256'] and before['index']==0 and
                        before['registered_x']==before['received']['x']==spec['x'] and
                        before['target_C_mm']==p['C0_mm'] and before['arrays']['G3'] is None,
                        'Different original full-amplitude receiver')
                values={}
                for name in ('x','G5'):
                    link=before['arrays'][name]
                    row=link['row']
                    value=arrays[name][1][row]
                    require(bytes(arrays[name][0][row]).decode('ascii')==spec['x'] and np.isfinite(value).all() and
                            radial.digest(value)==link['array_sha256'],'Different preserved actual field or gradient')
                    values[name]=value.copy()
                source=before['received']['source_document']
                doc=inputs.document(a,spec['doc'])
                require(spec['doc']['sha256']==source['document_sha256'] and
                        doc['field']['x_sha256']==spec['x'] and doc['field']['npz_sha256']==source['member_sha256']
                        and doc['field']['member']==source['registered_member'] and
                        before['arrays']['G5']['owner']['blocks']==556,'Different originally accepted point')
                if degree==90:
                    require(doc['two_complete_space_gradient_gates'] and doc['embedding']['new_dimension']==2985 and
                            doc['embedding']['source_x_sha256']==spec['parent'] and
                            source['contract']==doc['source_local_contract'],'Different measured full 90-degree field')
                else:
                    require(doc['h_mm']==.6 and doc['L2_dimension']==2985 and doc['L2_source_qualified']
                            and doc['degree']==doc['original']['angle']==degree and
                            doc['original']['index']==0 and doc['original']['old_history']=='from-full' and
                            doc['actual_previous_parent']==before['received']['actual_received_parent'] and
                            doc['actual_previous_parent']['x_sha256']==spec['parent'] and
                            doc['node_contract']==source['contract'] and doc['target_mm']==p['C0_mm'],
                            'Different actual fixed-amplitude branch parent')
                observations={}
                for tag in ('G3','G5'):
                    value=dict(doc[tag])
                    require(value['stationarity_pass'] and value['constraint_pose_pass'] and
                            abs(value['C_mm']-p['C0_mm'])<1e-8 and abs(value['S_mm'])<1e-8,
                            'Incorrect previous control or original residual')
                    value['maximum_surface_abs']=max(value['quadrature_exterior_abs'],value['quadrature_interior_abs'])
                    observations[tag]=value
                fields[degree]=dict(x=values['x'],gradients={'G5':values['G5']},
                        controls=dict(degree=degree,target_mm=p['C0_mm']),source=observations)
                records[degree]=dict(degree=degree,i=0,x_sha256=spec['x'],actual_parent=spec['parent'],
                        original_document=spec['doc'],G3=None,G5=before['arrays']['G5']['owner'])
    finally:
        location.unlink(missing_ok=True)
    require(set(fields)=={45,60,90},'Missing measured full-amplitude field')
    return fields,records


def frames(a,p,tmp):
    physical=inputs.document(a,p['physical'])
    require(physical['size']=='H150' and physical['h_mm']==.6 and
            all(radial.sha(a.base/n)==v for n,v in physical['operators'].items()),'Different H.6 model')
    root,point,original,x,_,witness=owner.checked_source(a,physical,tmp)
    old,solver,rules,_,_=owner.original_model(a,physical,tmp,root,point,original,x,witness)
    frame,rows,canonical,Q,probe=equator.phase_frame(a,physical,tmp,old,rules)
    proof=inputs.document(a,p['natural_certificate'])
    manifest=inputs.document(a,p['natural_manifest'])
    archive=p['natural_archive']
    require(int(manifest['run_id'])==archive['run_id'] and manifest['source_sha']==archive['source_commit']
            and manifest['solver_step']==manifest['source_recovery']=='success' and
            proof['measured_again']==['bulk_2970'] and proof['completed_natural_blocks']==328 and
            proof['physical_thickness_mm']==.6 and proof['chart_sha256']==radial.digest(frame['transform']) and
            proof['source_rule']==rules[0].meta and radial.digest(probe)==proof['probe_sha256'] and
            proof['updated_self_block_sha256']==radial.digest(Q),'Different physical midpoint directions or source')
    path=tmp/'H060_actual_own_natural_rows.zip'
    shared.received.source.archive_download(archive,path)
    try:
        with ZipFile(path) as z:
            source='sources/G3_increment.npz'
            part='natural_border/partial.npz'
            require(all(manifest['outputs'][n]['sha256']==v for n,v in p['natural_members'].items()),
                    'Different saved H.6 natural components')
            with np.load(BytesIO(peak.reader.content(z,source,manifest['outputs'][source])),allow_pickle=False) as material:
                require(int(material['done'])==328 and radial.digest(material['action'])==proof['cached_HVP_sha256']
                        and radial.digest(material['cross15'])==proof['observed_cross15_sha256'],
                        'Different complete independent action or retained material coupling')
                action=material['action'].copy()
                middle=material['cross15'].copy()
            with np.load(BytesIO(peak.reader.content(z,part,manifest['outputs'][part])),allow_pickle=False) as bulk:
                require(int(bulk['done'])==328 and np.array_equal(bulk['row_ids'],np.arange(2970))
                        and str(bulk['weight_chain'])==proof['actual_weight_chain'],'Different physical bulk rows')
                B=np.vstack((bulk['cross'],middle,canonical[2970+old.canonical_indices]))
    finally:
        path.unlink(missing_ok=True)
    error=float(np.linalg.norm(np.r_[B@probe,Q@probe]-action)/max(1.,np.linalg.norm(action)))
    require(B.shape==(3009,36) and radial.digest(B)==proof['updated_cross_sha256'] and error<=2e-8 and
            proof['final_full_relative']<=2e-8 and
            radial.digest(old._reference)==p['joint_matrix'],'Different measured 3009/3045 natural operators')
    model=joint.combined(old,frame,rows,B,Q)
    off,A,D,W,condition=joint.frames(model,solver,rows,B,Q)
    native_rows=np.vstack((old.gauge,old.observables))
    selected=qr(native_rows/np.linalg.norm(native_rows,axis=1)[:,None],mode='economic',pivoting=True)[2][:8]
    directions=np.vstack((np.zeros((3009,36)),np.eye(36)))
    directions[selected]=-np.linalg.solve(native_rows[:,selected],rows)
    require(D.shape==(3045,3037) and W.shape==(3045,3039) and
            np.max(abs(np.vstack((model.gauge,A))@directions))<1e-8,'Different fixed-C/S tangent')
    remainder=directions-D@(D.T@(model._reference@directions))
    reference=dict(natural_archive=archive['archive_id'],natural_members=p['natural_members'],
                   G3_complete_action_error=error,new_natural_integrations=0,condition=condition)
    return old,model,frame,rules,D,W,remainder,reference


def run(a,p,tmp):
    require((p['body'],p['size'],p['h_mm'],p['scale'])==('H060','H150',.6,1.),
            'Different wall, thickness or scale')
    reader=SimpleNamespace(recover=recover,evaluate=peak.reader.evaluate)
    worker=owner.native.bind(peak.run,reader=reader,frames=frames,__file__=__file__)
    return worker(a,p,tmp)


if __name__=='__main__':
    owner.native.bind(shared.held.joint.main,run=run)()
