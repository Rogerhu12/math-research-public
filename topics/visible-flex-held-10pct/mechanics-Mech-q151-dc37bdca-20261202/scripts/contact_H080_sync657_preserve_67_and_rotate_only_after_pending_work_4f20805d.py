"""Reuse the pending i67 trial and its two signed partial sums; only new directions may rotate."""
from hashlib import sha256
from pathlib import Path

_ROTATION = ['scripts/contact_H080_sync657_select_rotated18_for_new_directions_4f20805d.py',
             '0f80791db157fb1aad086d6d5d7f81e5d2cfb536b28dce8f44f01a45f65b9d94']
_rotation_path = Path(__file__).resolve().parents[1] / _ROTATION[0]
_rotation_text = _rotation_path.read_bytes()
if sha256(_rotation_text).hexdigest() != _ROTATION[1]:
    raise ValueError('Different registered rotation interface')
_rotation_defs, _rotation_separator, _rotation_cli = _rotation_text.decode().rpartition("\nif __name__ == '__main__':")
# An unsuccessful equilibrated solve may provide reason rather than status.
_status_before = "attempts.append([rad,info['status']])"
_status_after = "attempts.append([rad,info.get('status',info.get('reason','no reliable rotated step'))])"
if not _rotation_separator or _rotation_defs.count(_status_before) != 1:
    raise ValueError('Different failed-solve interface')
exec(compile(_rotation_defs.replace(_status_before,_status_after),str(_rotation_path),'exec'),globals())

from zipfile import ZipFile
_PREDECESSOR_REQUEST = [
    'parameters/read_H080_sync657_after_61_steps_and_the_first_unassigned_ray_4f20805d.json',
    '6a77be60f5bade612193004cfae37cbe90acacbaff116b0966da71331aa2d759']
_PARENT_INVENTORY = '19f3b68c94c52b036408c40d3ba963d98f639aff35eabd7f6313840b7843ff43'
_parent_run = run


def reconstruct_inventory(bank,prior):
    """The unchanged original reader's exact selection, ordering, serialization and page boundary."""
    core=delegate.module(SOLVER)
    origin=bank.document(delegate.ORIGIN)
    expected=prior['execution_binding']['original_execution']
    check(bank.ref(delegate.ORIGIN)==prior['origin'] and
          origin['entry']==DELEGATE and origin['request']==REQUEST and
          origin['execution']=={k:expected[k] for k in ('run_id','attempt','source_commit','case')},
          'Different continuation archive origin')
    old_names=sorted(n for n in bank.names if n.startswith('middle_membrane_657/') and
                     not bank.z.getinfo(n).is_dir() and n!='middle_membrane_657/surface_source_trials.jsonl')
    old=set(old_names)
    names=sorted(n for n in bank.names if
        (n.startswith(core.FOLDER+'/') or n.startswith(delegate.INPUTS+'/') or n in old)
        and not bank.z.getinfo(n).is_dir() and Path(n).suffix in ('.npz','.json','.jsonl'))
    table=[bank.ref(n) for n in names]
    old_records=[r for r in table if r[0] in old]
    check(len(old_records)==len(old)==740 and
          sha256(core.encoded(old_records)).hexdigest()==prior['retained_inventory_sha256'] and
          len(table)==prior['members'] and sha256(core.encoded(table)).hexdigest()==prior['inventory_sha256'],
          'Different complete archive inventory')
    schema=core.SCHEMA+'/inventory-page'
    pages=[]
    block=[]
    def encode(rows):
        return core.encoded(dict(schema=schema,members=rows))
    for record in table:
        if len(encode(block+[record]))>=80000:
            check(block,'Oversized inventory entry')
            pages.append(encode(block))
            block=[]
        block.append(record)
    if block:
        pages.append(encode(block))
    check(len(pages)==len(prior['inventory_pages']) and
          all([len(body),sha256(body).hexdigest()]==item[1:] for body,item in zip(pages,prior['inventory_pages'])),
          'Inventory pages disagree with the signed reader')
    return pages


def load_previous_inventory(grid,ref):
    # Reconstruct metadata only when absent. A signed official readback remains mandatory.
    prior=json.loads(signed(ref))
    old=json.loads(signed(_PREDECESSOR_REQUEST))
    arc=prior['archive']
    who=prior['execution_binding']
    wrapper=prior['execution_wrapper']
    numeric=json.loads(signed(REQUEST))
    check(prior['entry']==DELEGATE and prior['plan']==REQUEST and
          prior['schema']==delegate.SCHEMA+'/restore' and prior['original_members_unchanged'] is True and
          prior['natural_reference'] is None and prior['original_W_retained'] is True and
          prior['retained_inventory_sha256']==numeric['retained_inventory_sha256'] and
          who['archive']==arc and who['original_execution']==dict(run_id=arc['run_id'],job_id=arc['job_id'],
              source_commit=arc['source_commit'],attempt=1,case=numeric['case']) and
          wrapper['actual_execution']=={k:who['original_execution'][k] for k in ('run_id','attempt','source_commit','case')},
          'Different numerical or execution origin')
    if wrapper['entry']==PREVIOUS:
        check(old['execution_wrapper']==PREVIOUS and wrapper['request']==old['execution_plan'] and
              wrapper['actual_job']==old['physical_job'] and arc==old['archive'] and
              who['original_step_conclusions']==old['original_step_conclusions'] and
              prior['accepted_count']==67 and prior['members']==1184 and
              prior['inventory_sha256']==_PARENT_INVENTORY and prior['same_ray_epoch']['policy']==PREVIOUS_POLICY,
              'Different retained 67-step source')
    else:
        check(wrapper['entry']==self_ref() and prior['accepted_count']>=67 and
              prior['same_ray_epoch']['policy']==POLICY and prior['same_ray_epoch']['first_eligible_index']==68,
              'Different later rotated continuation')
    folder=(BASE/ref[0]).resolve().parent
    pages=prior['inventory_pages']
    check(pages and all(item[0]=='H080_657_saved_basis32_inventory_%03d.json'%i and 0<item[1]<80000
                        for i,item in enumerate(pages,1)),'Different inventory page identifiers')
    missing=False
    for name,count,digest in pages:
        path=folder/name
        check(not path.is_symlink(),'Unexpected linked inventory page')
        if path.exists():
            check(path.is_file() and path.stat().st_size==count and
                  sha256(path.read_bytes()).hexdigest()==digest,'Conflicting inventory page')
        else:
            missing=True
    if not missing:
        return
    reader=delegate.module(READER)
    grid.mkdir(exist_ok=True,parents=True)
    path=grid/'continued_saved_basis_epoch.zip'
    delegate.module(delegate.TRANSPORT).original_download(who,path)
    check(path.stat().st_size==arc['archive_bytes'] and sha256(path.read_bytes()).hexdigest()==arc['archive_sha256'],
          'Different complete signed continuation ZIP')
    with ZipFile(path) as z:
        restored=reconstruct_inventory(reader.Archive(z),prior)
    for item,body in zip(pages,restored,strict=True):
        delegate.write(folder/item[0],body)


def run(args):
    # The original delegate consumes this exact same archive immediately afterwards.
    # A reusable download must come from this invocation, with the identical binding
    # and target, and its stored bytes are rechecked here and in resumed_files.
    transport=delegate.module(delegate.TRANSPORT)
    download=transport.original_download
    target=(args.grid_dir/'continued_saved_basis_epoch.zip').resolve()
    verified={}
    def once(binding,path):
        if path.resolve()!=target:
            return download(binding,path)
        arc=binding['archive']
        if verified:
            check(verified['binding']==encoded(binding) and path.is_file() and
                  path.stat().st_size==arc['archive_bytes'] and sha256(path.read_bytes()).hexdigest()==arc['archive_sha256'],
                  'Different retained archive on second access')
            return verified['delivery']
        delivery=download(binding,path)
        check(path.stat().st_size==arc['archive_bytes'] and sha256(path.read_bytes()).hexdigest()==arc['archive_sha256'],
              'Different original download')
        verified.update(binding=encoded(binding),delivery=delivery)
        return delivery
    with patch.object(transport,'original_download',once):
        return _parent_run(args)


if __name__ == '__main__':
    exec(compile('if True:'+_rotation_cli,str(HERE)+'::arguments','exec'),globals())
