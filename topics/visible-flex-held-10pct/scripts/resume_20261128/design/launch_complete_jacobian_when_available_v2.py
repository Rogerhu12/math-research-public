#!/usr/bin/env python3
"""Keep original owned execution, fix the actual join field, preserve completed CSR.

The frozen launch/resource/owner logic is reused verbatim except for the
real remaining_live_members field and the post-join complete-CSR disposition.
Only a genuine complete assembly receipt with its own surviving backing can
be retained as an unaccepted candidate after interruption. This is not a
matrix reader or a certificate of safe reuse; no existing backing is moved.
Incomplete partials/factors still follow their exact joined-child cleanup.
"""
import hashlib
import inspect
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import launch_complete_jacobian_when_available as original

EXPECTED='f89d35df53b2ff96e0b08eb8797338b5d8517e9e1b25973f73f76b3989809c3a'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def metadata(path):
    path=Path(path)
    return dict(path=str(path.resolve()),sha256=sha(path),bytes=path.stat().st_size)


def preserve_completed_CSR_or_clean(policy,outdir,returncode,entry_sha,record,terminal):
    """Run only after the original owner has actually joined its one session."""
    outdir=Path(outdir).resolve()
    cleanup=terminal.get('owned_session_cleanup',{})
    if (terminal.get('event')!='actual_original_command_joined'
            or cleanup.get('remaining_live_members')!=0
            or terminal.get('actual_returncode')!=returncode
            or not isinstance(returncode,int)):
        raise ValueError('The exact original joined child is required')
    root=outdir/policy.original_assembly.ROOT_NAME
    trace=outdir.with_name(outdir.name+'-direct-csr.jsonl')
    completed=[]
    if returncode!=0 and root.is_dir() and trace.is_file():
        if trace.is_symlink() or root.is_symlink():
            raise ValueError('Owned complete CSR paths must not be symlinks')
        for line in trace.read_text().splitlines():
            row=json.loads(line)
            if (row.get('event')=='complete_CSR_assembly_return'
                    and row.get('assembly_complete') is True):
                completed.append(row)
    if not completed:
        return policy.cleanup_joined_child(outdir,returncode,
            child_return_observed=True,entry_sha256=entry_sha)
    owner_path=root/'owner.json'
    if owner_path.is_symlink():
        raise ValueError('The complete CSR owner must be an ordinary file')
    owner=json.loads(owner_path.read_text())
    if (owner.get('kind')!='owned_complete_original_collocation_CSR_assembly_storage'
            or owner.get('actual_child_outdir')!=str(outdir)
            or owner.get('entry_sha256')!=entry_sha):
        raise ValueError('The exact complete CSR owner/source must match before retention')
    survivors=sorted(root.glob('complete-jac-csr-*'))
    if not survivors:
        return policy.cleanup_joined_child(outdir,returncode,
            child_return_observed=True,entry_sha256=entry_sha)
    if len(survivors)!=1:
        raise ValueError('A single complete current CSR candidate is required; no storage was deleted')
    directory=survivors[0]
    if directory.is_symlink() or directory.resolve().parent!=root or not directory.is_dir():
        raise ValueError('The candidate is not the one ordinary owned CSR directory')
    files=sorted(directory.iterdir())
    if ([p.name for p in files]!=['all-arrays.bin','layout.json']
            or any(p.is_symlink() or not p.is_file() for p in files)):
        raise ValueError('The candidate must contain only the two actual CSR storage files')
    backing=directory/'all-arrays.bin'
    manifest=directory/'layout.json'
    layout=json.loads(manifest.read_text())
    matching=[row for row in completed if row.get('backing_file')==str(backing)]
    if len(matching)!=1:
        raise ValueError('The actual backing requires exactly one complete assembly return')
    receipt=matching[0]
    dimensions=receipt.get('dimensions',{})
    n,m,k=(dimensions.get('n'),dimensions.get('nodes'),dimensions.get('parameters'))
    if (not all(isinstance(v,int) for v in (n,m,k))
            or receipt.get('original_full_width_endpoint_rows_written') is not True
            or receipt.get('complete_original_middle_parameter_update_retained') is not True
            or receipt.get('complete_intervals_written')!=m-1):
        raise ValueError('The complete original interval/endpoint/parameter receipt is missing')
    if layout.get('file_bytes')!=backing.stat().st_size:
        raise ValueError('The actual backing length differs from its layout')
    arrays=layout.get('arrays',[])
    if [a.get('field') for a in arrays]!=['data','indices','indptr']:
        raise ValueError('The complete original three-array layout is required')
    checkpoint_path=outdir/'latest-unaccepted-nodal-checkpoint.json'
    checkpoint=json.loads(checkpoint_path.read_text())
    if ((checkpoint.get('state_components'),checkpoint.get('nodes'),checkpoint.get('parameters'))!=(n,m,k)
            or checkpoint.get('accepted_bvp') is not False
            or checkpoint.get('before_full_J_assembly') is not True):
        raise ValueError('The actual full current pre-J nodal identity is required')
    raw=outdir/checkpoint['file']
    if raw.is_symlink() or raw.resolve().parent!=outdir or sha(raw)!=checkpoint['sha256']:
        raise ValueError('The complete current nodal checkpoint changed')
    # These small complete nodal arrays bind x/y/p/scales/h. No physical RHS,
    # Jacobian, QR or full CSR data read is performed by this retention step.
    import numpy as np
    fields={}
    with np.load(raw,allow_pickle=False) as saved:
        required={'x','y','p','pscale'}
        if not required.issubset(saved.files):
            raise ValueError('The complete saved nodal fields are required')
        for name in sorted(required):
            array=saved[name]
            fields[name]=dict(shape=list(array.shape),dtype=array.dtype.str,
                sha256_C_order_bytes=hashlib.sha256(array.tobytes(order='C')).hexdigest())
        mesh=saved['x']
        h=np.diff(mesh)
        fields['h_equals_diff_x']=dict(shape=list(h.shape),dtype=h.dtype.str,
            sha256_C_order_bytes=hashlib.sha256(h.tobytes(order='C')).hexdigest())
    candidate=dict(kind='unaccepted_complete_CSR_retained_after_actual_join_pending_validation',
        actual_child_outdir=str(outdir),actual_returncode=returncode,
        owned_session_cleanup=cleanup,owner=owner,owner_file=metadata(owner_path),
        surviving_directory=str(directory),backing_file=str(backing),
        actual_backing_file_bytes=backing.stat().st_size,
        manifest=metadata(manifest),actual_manifest=layout,
        genuine_complete_assembly_receipt=receipt,complete_assembly_trace=metadata(trace),
        actual_pre_J_metadata=metadata(checkpoint_path),actual_pre_J_checkpoint=metadata(raw),
        actual_pre_J_record=checkpoint,complete_nodal_field_byte_bindings=fields,
        actual_command=record['command'],actual_bound_source_and_input_hashes=record['source_hashes'],
        full_CSR_current_array_hashes_rechecked=False,
        recorded_initial_or_postprune_hashes_are_producer_receipts_only=True,
        postprune_effective_data_and_indices_shapes_must_use_actual_nnz=True,
        safe_for_reuse=False,accepted_BVP=False,scientific_acceptance_inferred=False,
        next_consumer_requires_same_complete_state_sources_and_one_time_prune_protocol=True,
        no_backing_moved_or_deleted=True)
    destination=outdir/'retained-complete-CSR-candidate.json'
    with destination.open('x') as stream:
        json.dump(candidate,stream,indent=2,allow_nan=False)
        stream.write('\n')
    return dict(status='actual_complete_CSR_candidate_preserved_pending_full_same_state_validation',
        candidate_record=metadata(destination),backing_file=str(backing),
        actual_backing_file_bytes=backing.stat().st_size,
        safe_for_reuse=False,actual_CSR_cleanup_performed=False,
        all_other_owned_backing_cleanup_still_required=True)


if sha(original.__file__)!=EXPECTED:
    raise ValueError('The frozen original light launcher source changed')
SOURCE=inspect.getsource(original.main)
OLD_FIELD=".get('owned_session_cleanup',{}).get('remaining')==0"
NEW_FIELD=".get('owned_session_cleanup',{}).get('remaining_live_members')==0"
OLD_CSR=("        cleanups['complete_CSR']=policy.cleanup_joined_child(child_out,actual_return,\n"
         "            child_return_observed=True,entry_sha256=bound(Path(policy.__file__)))")
NEW_CSR=("        cleanups['complete_CSR']=_held10_preserve_completed_CSR_or_clean(\n"
         "            policy,child_out,actual_return,bound(Path(policy.__file__)),record,terminal)")
if SOURCE.count(OLD_FIELD)!=1 or SOURCE.count(OLD_CSR)!=1:
    raise ValueError('The two declared post-join source anchors differ')
EXECUTED=SOURCE.replace(OLD_FIELD,NEW_FIELD).replace(OLD_CSR,NEW_CSR)
RESTORED=EXECUTED.replace(NEW_FIELD,OLD_FIELD).replace(NEW_CSR,OLD_CSR)
if RESTORED!=SOURCE:
    raise ValueError('An undeclared launcher or resource-gate edit was introduced')
NAMESPACE=dict(original.main.__globals__)
NAMESPACE.update(__file__=str(Path(__file__).resolve()),__doc__=__doc__,
    _held10_preserve_completed_CSR_or_clean=preserve_completed_CSR_or_clean)
exec(compile(EXECUTED,str(Path(__file__).resolve())+'::actual_join_and_CSR_retention','exec'),NAMESPACE)
main=NAMESPACE['main']


if __name__=='__main__':
    sys.exit(main())
