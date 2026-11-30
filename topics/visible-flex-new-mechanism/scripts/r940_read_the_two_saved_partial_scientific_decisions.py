"""Read the saved partial decision and cost counters using only the two original ZIP members."""
import io,json,sys,zipfile,hashlib
from pathlib import Path


def read(path,expected,route):
    raw=Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=expected:raise ValueError('public artifact digest mismatch')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist();matches=[n for n in names if n.rsplit('/',1)[-1]=='summary.json']
        if len(matches)!=1:raise ValueError('unique actual saved summary is required')
        st=json.loads(z.read(matches[0]))
        states=[k for k in names if k.endswith('.npz')]
        if len(states)!=1:raise ValueError('unique sampled physical state is required')
        with zipfile.ZipFile(io.BytesIO(z.read(states[0]))) as a:
            fields=sorted(k for k in a.namelist() if k.startswith(('design_','Ccone_')))
    keys=('complete','error','parent_run','accepted','accepted_design_updates','exclusive_scientific_ns','science',
          'accepted_new_target_for_separate_fixed_metric_followup','proposed_material_identity')
    record={k:st[k] for k in keys if k in st};rounds=st.get('rounds',[])
    initial=st.get('initial',{});g=initial.get('geometry',st.get('initial_geometry',{}))
    record.update(route=route,original_archive=len(raw),members=names,checkpoint_fields=fields,rounds=len(rounds),
        last_saved_round_keys=sorted(rounds[-1]) if rounds else [],initial_geometry=g,
        last_full_trials=len(rounds[-1].get('finite',rounds[-1].get('trials',[]))) if rounds else 0,
        initial_material_metrics=initial.get('rows',st.get('original_metric')),
        potentially_unflushed_work_has_unknown_scientific_time=not st['complete'])
    print(json.dumps(record,separators=(',',':'),allow_nan=False),flush=True)
    if len(sys.argv)>4:Path(sys.argv[4]).write_text(json.dumps(record,separators=(',',':'),allow_nan=False)+'\n')


if __name__=='__main__':read(*sys.argv[1:4])
