#!/usr/bin/env python3
"""Read an explicitly relocated full retained CSR through the original QR.

This independent successor changes only the physical backing location and the
ordinary-disk adoption hook. The old candidate/layout/owner remain historical
evidence, without relabeling safe_for_reuse or their original path. A completed
literal-copy receipt binds the independent ext4 file. All original state,
source, current pre-J budget, full effective three-array hashes, and historical
one-prune checks remain. No full matrix is read during metadata preparation.
No old or relocated scientific file is written, deleted, or copied here.
"""
from __future__ import annotations

import argparse
import ctypes
import errno
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import stat
import textwrap
from types import FunctionType


HERE = Path(__file__).resolve().parent
BASE_PATH = HERE/'retained_postprune_csr_restart.py'
BASE_SHA = 'ee65a76ed23a5697191f24399113488e801165274f304be01905266a1cc9b657'
RELOCATION_KIND = 'complete_postprune_CSR_literal_ext4_relocation_v1'
ROOT_KIND = 'exclusive_local_temporary_execution_root'
EXT4_MAGIC = 0xEF53


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1048576),b''):
            digest.update(block)
    return digest.hexdigest()


if sha(BASE_PATH) != BASE_SHA:
    raise ValueError('The frozen complete retained-CSR implementation changed')
_spec = importlib.util.spec_from_file_location('_relocated_retained_csr_original',BASE_PATH)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
assembly, mapped = base.assembly, base.mapped


def plain_path(value, *, directory=False):
    path = Path(value)
    if (not path.is_absolute() or path.is_symlink() or path.resolve() != path
            or not (path.is_dir() if directory else path.is_file())):
        raise ValueError('Require an existing canonical ordinary path: '+str(path))
    return path


def file_stat(path):
    value = Path(path).stat()
    return {key:int(getattr(value,key)) for key in
            ('st_dev','st_ino','st_size','st_mtime_ns')}


def filesystem_magic(path):
    """Read Linux statfs's leading f_type; no resource value is replaced."""
    libc=ctypes.CDLL(None,use_errno=True)
    function=libc.statfs
    function.argtypes=(ctypes.c_char_p,ctypes.c_void_p)
    function.restype=ctypes.c_int
    buffer=ctypes.create_string_buffer(256)
    if function(os.fsencode(path),ctypes.byref(buffer)) != 0:
        code=ctypes.get_errno()
        raise OSError(code,os.strerror(code),str(path))
    return int(ctypes.c_long.from_buffer(buffer).value)


def same_reference(a,b):
    return (isinstance(a,dict) and isinstance(b,dict)
            and a.get('path')==b.get('path') and a.get('sha256')==b.get('sha256')
            and ('bytes' not in a or 'bytes' not in b or a['bytes']==b['bytes']))


def valid_sha(value):
    return isinstance(value,str) and len(value)==64 and all(c in '0123456789abcdef' for c in value)


# Keep the original full validation body. Exactly two location statements are
# replaced; reversing them must recover every original byte of that function.
_INIT_ORIGINAL=textwrap.dedent(inspect.getsource(base.Replay.__init__))
_INIT_EDITS=[
    ("    self.backing_path = Path(c['backing_file'])\n",
     "    self.original_backing_path = Path(c['backing_file'])\n"
     "    self.backing_path = self._validated_relocation_path(c)\n"),
    ("            or self.backing_path != self.layout_path.parent/'all-arrays.bin'\n",
     "            or self.original_backing_path != self.layout_path.parent/'all-arrays.bin'\n")]
_INIT_DERIVED=_INIT_ORIGINAL
for _before,_after in _INIT_EDITS:
    if _INIT_DERIVED.count(_before)!=1:
        raise RuntimeError('The exact old-location constructor anchor changed')
    _INIT_DERIVED=_INIT_DERIVED.replace(_before,_after)
_inverse=_INIT_DERIVED
for _before,_after in reversed(_INIT_EDITS):
    if _inverse.count(_after)!=1:
        raise RuntimeError('The new location changes are not uniquely reversible')
    _inverse=_inverse.replace(_after,_before)
if _inverse!=_INIT_ORIGINAL:
    raise RuntimeError('An undeclared original retained scientific gate changed')
_INIT_NAMESPACE=dict(base.__dict__)
exec(compile(_INIT_DERIVED,str(Path(__file__).resolve())+'::original_init_locations','exec'),_INIT_NAMESPACE)
_ORIGINAL_INIT_WITH_LOCATION=_INIT_NAMESPACE['__init__']


class RelocatedPostpruneStore(base.RetainedPostpruneStore):
    """The unchanged readonly storage/prune lifecycle, with explicit provenance."""
    def __init__(self,replay,manifest,arrays,backing,validation):
        super().__init__(replay,manifest,arrays,backing,validation)
        self._manifest_context.update(
            scope=__doc__, replay_source=base.reference(__file__),
            original_retained_reader_source=base.reference(BASE_PATH),
            literal_relocation_record=replay.relocation_ref,
            original_backing_path=str(replay.original_backing_path),
            actual_relocated_backing_path=str(replay.backing_path),
            actual_relocation_owner=replay.relocation['destination_owner'],
            original_candidate_layout_and_owner_roles_unchanged=True,
            old_backing_borrowed_readonly=False,
            explicitly_relocated_literal_complete_backing_readonly=True,
            relocated_backing_deletion_finalizer_installed=False,
            original_candidate_safe_for_reuse_not_rewritten=True)
        allocated=self.path.stat().st_blocks*512
        self.stats.update(kind='verified_same_state_literal_relocated_postprune_complete_CSR',
            relocated_existing_backing_allocated_disk_bytes=allocated,
            actual_relocated_backing_device=self.path.stat().st_dev,
            actual_relocated_backing_filesystem_magic=filesystem_magic(self.path),
            original_backing_path=str(replay.original_backing_path),
            old_backing_allocated_disk_bytes_at_copy=replay.relocation['source_backing'].get('allocated_bytes'),
            old_backing_allocated_disk_bytes=None,
            old_backing_may_have_been_retired_only_by_external_copy_owner=True,
            new_backing_allocated_disk_bytes=0,
            backing_allocation_or_copy_performed_by_this_reader=False,
            new_owner_disk_credit_bytes=0,
            ordinary_complete_RAM_and_disk_budgets_unchanged=True,
            no_tmpfs_phase_or_borrowed_allocation_credit_installed=True)


_LOAD_ORIGINAL=base.Replay._load_verified_matrix
_LOAD_GLOBALS=dict(_LOAD_ORIGINAL.__globals__)
_LOAD_GLOBALS['RetainedPostpruneStore']=RelocatedPostpruneStore
_LOAD_VERIFIED=FunctionType(_LOAD_ORIGINAL.__code__,_LOAD_GLOBALS,
    _LOAD_ORIGINAL.__name__,_LOAD_ORIGINAL.__defaults__,_LOAD_ORIGINAL.__closure__)
_LOAD_VERIFIED.__kwdefaults__=dict(_LOAD_ORIGINAL.__kwdefaults__ or {})


class Replay(base.Replay):
    def __init__(self,candidate_path,storage_identity_path,actual_argv,outdir,*,relocation_record):
        self.relocation_ref=base.reference(plain_path(relocation_record))
        self.relocation=json.loads(Path(relocation_record).read_text())
        _ORIGINAL_INIT_WITH_LOCATION(self,candidate_path,storage_identity_path,actual_argv,outdir)
        self._small_evidence.extend([self.relocation_ref,self.relocation['destination_owner']])
        for key in ('migration_owner','execution_root_owner','copy_source'):
            if key in self.relocation:
                base.verify_reference(self.relocation[key])
                self._small_evidence.append(self.relocation[key])
        self._location_stat=file_stat(self.backing_path)
        self.preparation.update(kind='literal_relocated_complete_postprune_CSR_metadata_preparation',
            source=base.reference(__file__), original_retained_source=base.reference(BASE_PATH),
            literal_relocation_record=self.relocation_ref,
            original_backing_path=str(self.original_backing_path),
            actual_relocated_backing_path=str(self.backing_path),
            original_candidate_layout_owner_not_relabelled=True,
            original_candidate_safe_for_reuse_not_rewritten=True,
            old_root_is_explicit_borrowed_readonly_storage=False,
            original_old_backing_presence_required=False,
            actual_file_is_explicit_independent_ext4_copy=True,
            full_copy_hashes_are_recorded_producer_evidence_only=True,
            current_three_complete_postprune_hashes_still_required_after_original_gate=True,
            no_ordinary_RAM_or_disk_budget_credit_applied=True,
            no_tmpfs_or_borrowed_credit_hook_installed=True,
            original_constructor_location_transform=dict(
                original_sha256=hashlib.sha256(_INIT_ORIGINAL.encode()).hexdigest(),
                derived_sha256=hashlib.sha256(_INIT_DERIVED.encode()).hexdigest(),
                exact_changes=[dict(before=a,after=b) for a,b in _INIT_EDITS],
                full_inverse_byte_identity=True),
            complete_mapping_hashing_and_CSR_attachment_code_object_original=True)

    def _validated_relocation_path(self,candidate):
        record=self.relocation
        if (record.get('kind')!=RELOCATION_KIND
                or record.get('copy_complete_fsynced') is not True
                or record.get('independent_regular_copy_no_symlink_or_hardlink') is not True
                or record.get('original_layout_and_candidate_unchanged') is not True):
            raise ValueError('Require an actual completed ordinary literal relocation receipt')
        expected=dict(source_candidate=self.candidate_ref,
                      source_layout=candidate['manifest'],source_owner=candidate['owner_file'])
        for key,reference in expected.items():
            if not same_reference(record.get(key),reference):
                raise ValueError('The literal relocation names different historical evidence: '+key)
            base.verify_reference(record[key])
        old,new=record['source_backing'],record['destination_backing']
        source_path=Path(old['path'])
        destination=plain_path(new['path'])
        required=('st_dev','st_ino','st_size','st_mtime_ns')
        old_stat,new_stat=old['stat'],new['stat']
        if (source_path!=Path(candidate['backing_file']) or source_path==destination
                or type(old.get('bytes')) is not int
                or old['bytes']!=candidate['actual_backing_file_bytes']
                or new.get('bytes')!=old['bytes']
                or not valid_sha(old.get('sha256')) or new.get('sha256')!=old['sha256']
                or not all(type(old_stat.get(k)) is int and type(new_stat.get(k)) is int for k in required)
                or old_stat['st_size']!=old['bytes'] or new_stat['st_size']!=new['bytes']
                or (old_stat['st_dev'],old_stat['st_ino'])==(new_stat['st_dev'],new_stat['st_ino'])
                or file_stat(destination)!={key:new_stat[key] for key in required}
                or destination.stat().st_nlink!=1):
            raise ValueError('The actual independent complete file-copy identity differs')
        root=plain_path(record['destination_root'],directory=True)
        owner_file=base.verify_reference(record['destination_owner'])
        owner=json.loads(owner_file.read_text())
        if (owner_file.parent!=root or not destination.is_relative_to(root)
                or owner.get('kind')!=ROOT_KIND
                or owner.get('temporary_reproducible_execution_storage') is not True
                or owner.get('scientific_checkpoint_or_accepted_field') is not False
                or owner.get('library_file_identity_or_publication_claimed') is not False
                or owner.get('exclusive_new_directory')!=str(root)
                or owner.get('mount_device')!=root.stat().st_dev
                or destination.stat().st_dev!=root.stat().st_dev
                or stat.S_IMODE(root.stat().st_mode)!=0o700
                or filesystem_magic(destination)!=EXT4_MAGIC):
            raise ValueError('The genuine exclusive ordinary ext4 destination owner differs')
        if (not self.outdir.is_relative_to(root)
                or self.outdir==root or self.outdir.is_relative_to(destination.parent)
                or destination.is_relative_to(self.outdir)):
            raise ValueError('The new execution and relocated scientific owner must remain separate')
        return destination

    def _verify_current_state(self,*args,**kwargs):
        base.verify_reference(self.relocation_ref)
        actual=self._validated_relocation_path(self.candidate)
        if actual!=self.backing_path or file_stat(actual)!=self._location_stat:
            raise ValueError('The explicit relocated file changed before same-state consumption')
        result=super()._verify_current_state(*args,**kwargs)
        result.update(literal_relocation_record=self.relocation_ref,
            original_backing_path=str(self.original_backing_path),
            actual_readonly_backing_path=str(self.backing_path),
            actual_relocated_file_stat=self._location_stat,
            same_operator_only_location_changed=True,
            original_full_RAM_and_disk_gate_unchanged=True)
        return result

    _load_verified_matrix=_LOAD_VERIFIED

    def install_budget_event(self,event_module):
        state,restore=super().install_budget_event(event_module)
        state.update(explicit_location_adapter_source=base.reference(__file__),
            literal_relocation_record=self.relocation_ref,
            original_event_and_budget_body_inherited=True,
            first_J_complete_original_scientific_gates_inherited=True,
            actual_budget_uses_ordinary_disk_policy=True)
        return state,restore

    def install_adoption(self,actual_assembly):
        if self._adoption_installed or actual_assembly is not assembly:
            raise ValueError('The exact complete-J storage policy module must be shared')
        constructor=assembly.AdoptedBeforeQRMappedBlockQR.__init__
        if constructor.__code__ is not mapped.BeforeQRMappedBlockQR.__init__.__code__:
            raise RuntimeError('The original complete QR constructor code object changed')
        namespace=constructor.__globals__
        original=namespace.get('CompleteCSRBeforeQRStore')
        if original is not assembly.adopt_store_for_before_qr:
            raise RuntimeError('This explicit branch requires the ordinary original adopter, without tmpfs wrappers')
        def dispatch(owner,matrix,n,m,k,directory,**kwargs):
            store=getattr(matrix,base._MATRIX_ATTRIBUTE,None)
            if store is None:
                return original(owner,matrix,n,m,k,directory,**kwargs)
            if (not isinstance(store,RelocatedPostpruneStore)
                    or store._matrix_weak() is not matrix or self._store_weak() is not store
                    or store._adopted or (n,m,k)!=self.dimensions
                    or Path(directory).resolve()!=self.outdir/'mapped-factor-storage'):
                raise ValueError('The relocated complete CSR/adopter identity differs')
            margin=kwargs.get('disk_margin_bytes',512*base.MIB)
            chunk=kwargs.get('chunk_bytes',8*base.MIB)
            callback=kwargs.get('before_factorization')
            if (margin<assembly.MINIMUM_DISK_SPARE or chunk<base.PAGE or chunk%base.PAGE
                    or not callable(callback)):
                raise ValueError('Keep the original explicit storage margin and full recursive QR gate')
            if any(getattr(matrix,name).flags.writeable for name in ('data','indices','indptr')):
                raise RuntimeError('The complete relocated postprune arrays became writable')
            store._adopted=True
            store._before_factorization=callback
            store.stats.update(adopted_before_original_QR=True,
                original_complete_QR_constructor_code_object_preserved=True,
                actual_factor_mapping_directory=str(Path(directory).resolve()),
                actual_disk_margin_bytes=margin,
                old_CSR_bytes_credited_to_new_root=0,
                original_ordinary_recursive_gate_callback_preserved=True,
                original_complete_RAM_and_disk_budgets_unchanged=True,
                original_tmpfs_recursive_gate_callback_preserved=False)
            store._write_manifest()
            return store
        namespace['CompleteCSRBeforeQRStore']=dispatch
        self._adoption_installed=True
        def restore():
            if namespace.get('CompleteCSRBeforeQRStore') is not dispatch:
                raise RuntimeError('Another owner changed the ordinary relocated adoption hook')
            namespace['CompleteCSRBeforeQRStore']=original
            self._adoption_installed=False
        return restore


def source_contract():
    return dict(scope=__doc__,source=base.reference(__file__),
        original_retained_source=base.reference(BASE_PATH),
        API='Replay(candidate_path,storage_identity_path,delegated_actual_argv,outdir,relocation_record=path)',
        relocation_kind=RELOCATION_KIND,
        original_constructor_location_edits=[dict(before=a,after=b) for a,b in _INIT_EDITS],
        inverse_location_transform_recovers_original_bytes=True,
        complete_load_hash_CSR_attachment_code_object_original=(
            Replay._load_verified_matrix.__code__ is base.Replay._load_verified_matrix.__code__),
        complete_state_source_scientific_and_budget_methods_inherited=True,
        original_QR_constructor_solve_and_residual_code_unchanged=True,
        old_candidate_layout_owner_never_modified=True,
        old_or_relocated_backing_read_write_copy_delete_performed=False,
        old_or_relocated_root_credited_as_free_RAM_or_disk=False,
        actual_matrix_or_field_or_BVP_called=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe',action='store_true')
    args=parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or the explicit Replay API from the owned ordinary execution entry')
    print(json.dumps(source_contract(),indent=2,allow_nan=False))


if __name__=='__main__':
    main()
