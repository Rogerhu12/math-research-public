"""Stage the original R796 objects that a new R802 computation can actually read."""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import stat
import time
import zipfile

import completed_artifact_prefetch_20261128 as transport
import r754_ranged_zip as ranged


REUSED=('r796_complete_physical_material_labels','r796_fixed_source_complete_orthogonal_metric',
        'r796_actual_two_hard_component_reference','r796_true_outer_and_inner_frames',
        'r796_rigid_transport_of_full_meridian','r796_actual_three_angular_jet_splines',
        'r796_new_complete_material_rule','r796_missing_complete_path_at_a_new_resolution',
        'r796_three_Gram_and_true_forced_positions','r796_full_physical_row_tile',
        'r796_actual_closed_shell_curvature_hull','r796_true_position_and_all_five_derivatives',
        'r796_true_halfturn_endpoint_jets','r796_actual_ordered_normal_ball_pairs','r796_complete_accepted_hull','r796_all_retained_pose_diameter')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--provider',required=True);ap.add_argument('--cartesian',required=True)
    ap.add_argument('--state',required=True);a=ap.parse_args()
    check=transport.require
    check(os.environ.get('GITHUB_ACTIONS')=='true' and
          os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower() and
          os.environ.get('GITHUB_RUN_ID','').isdigit(),'public R802 administrative Actions only')
    start=time.monotonic();spec=json.loads(Path(a.provider).read_bytes())
    root=Path(a.cartesian);tmp=root.with_suffix('.receiving')
    check(not root.exists() and not tmp.exists(),'do not replace a completed source or existing reception')
    provider=transport.verified_metadata(spec)
    check(spec.get('strong_etag') and spec.get('meridian_identity') and
          set(spec['native_member_sha256'])=={'input-identity.json','continuation.json','terminal.json','cost.jsonl'},
          'require completed native provider, four real member hashes and strong original ETag')
    # Credentials are confined to this pre-computation process. The signed
    # source contact is renewable here and is never passed to the science.
    ranged.BLOCK=8*2**20;ranged.LIMIT=8
    with ranged.RangedArchive(spec,authenticated=True) as remote,zipfile.ZipFile(remote) as z:
        infos=z.infolist();names=[i.filename for i in infos]
        check(len(names)==len(set(names)),'duplicate completed original member')
        for i in infos:
            parts=PurePosixPath(i.filename)
            check(parts.parts and not parts.is_absolute() and '..' not in parts.parts and chr(92) not in i.filename
                  and chr(0) not in i.filename and stat.S_IFMT(i.external_attr>>16) in (0,stat.S_IFDIR,stat.S_IFREG),
                  'invalid original member path')
        # Different original materials may have their own continuation.json.
        # Only the exact provider member paths pinned after natural completion apply.
        prefix=spec['native_prefix']
        check(prefix=='' or (not PurePosixPath(prefix).is_absolute() and '..' not in PurePosixPath(prefix).parts
                             and prefix==PurePosixPath(prefix).as_posix()+'/'),'invalid pinned native member prefix')
        check(prefix+'continuation.json' in names,'missing pinned completed R796 sequence root')
        required=spec['native_member_sha256']
        for name in required:check(prefix+name in names,'missing actual R796 native document')
        kept=[];hashes={};allmarker=[]
        for i in infos:
            if i.is_dir() or not i.filename.startswith(prefix):continue
            rel=i.filename[len(prefix):]
            if rel in required or any(rel.startswith('paid/'+kind+'-') and rel.endswith('.npz') for kind in REUSED):
                kept.append((i,rel))
            allmarker.append([rel,i.file_size,i.compress_size,i.CRC])
        capacity=transport.space(tmp.parent,sum(i.file_size for i,_ in kept))
        tmp.mkdir()
        for i,rel in sorted(kept,key=lambda it:it[0].header_offset):
            dst=tmp.joinpath(*PurePosixPath(rel).parts);dst.parent.mkdir(parents=True,exist_ok=True)
            sha=hashlib.sha256();cnt=0
            with z.open(i) as inp,dst.open('xb') as out:
                while True:
                    buf=inp.read(2**20)
                    if not buf:break
                    out.write(buf);sha.update(buf);cnt+=len(buf)
            check(cnt==i.file_size,'truncated R796 native object')
            hashes[rel]=[cnt,sha.hexdigest()]
            if rel in required:check(sha.hexdigest()==required[rel],'different R796 native input or ledger')
        doc=lambda n:json.loads((tmp/(n+'.json')).read_bytes())
        inp,term,cont=doc('input-identity'),doc('terminal'),doc('continuation')
        identity=transport.digest(transport.plain(inp).encode())
        check(identity==spec['input_identity']==term['input_identity'] and
              term['original_parent_identity']==spec['meridian_identity'] and
              term['run'].split('-')[0]==str(spec['run_id']) and
              term['error']==spec['terminal_error'] and
              term['accepted']==cont['accepted']==spec['accepted'] and
              term['phase_index']==cont['index']==spec['phase_index'] and
              cont['degree']==spec['actual_saved_degree'] and
              term['active_operation']==spec['actual_saved_next'] and
              len(cont['records'])==spec['saved_records'] and remote.etag==spec['strong_etag'],
              'original R796 state or completed provider ownership differs')
        (tmp/'completed-provider-receipt.json').write_text(transport.plain(spec)+'\n')
        (tmp/'member-inventory.json').write_text(transport.plain(allmarker)+'\n')
        (tmp/'staged-member-sha256.json').write_text(transport.plain(hashes)+'\n')
        tmp.replace(root)
        report=dict(provider=provider,input_identity=identity,meridian_identity=spec['meridian_identity'],
                    native_documents={k:hashes[k] for k in required},all_original_members=len(allmarker),
                    restored_members=len(kept),restored_bytes=sum(x[0] for x in hashes.values()),
                    capacity=capacity,source_etag=remote.etag,ranges=remote.ranges,range_bytes=remote.bytes_received,
                    whole_zip_hash_recomputed=False,scientific_evaluations=0,old_logs_read=0,
                    administrative_seconds=time.monotonic()-start)
    state=Path(a.state)/'administrative-input';state.mkdir(parents=True,exist_ok=True)
    name='r802-cartesian-'+os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    (state/(name+'.json')).write_text(transport.plain(report)+'\n')
    transport.emit(report)


if __name__=='__main__':
    try:main()
    except Exception as exc:
        transport.emit(dict(transport_complete=False,error_type=type(exc).__name__,
                            message=str(exc) if isinstance(exc,ValueError) else 'original completed R796 reception failed',
                            scientific_evaluations=0))
        raise SystemExit(2) from None
