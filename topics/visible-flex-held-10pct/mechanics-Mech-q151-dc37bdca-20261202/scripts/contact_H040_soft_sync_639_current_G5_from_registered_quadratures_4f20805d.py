"""Continue the H4 compliant synchronous history from its own two-pad archive."""
import json
from pathlib import Path
from unittest.mock import patch

import contact_H040_soft_sync_actual_first_return_after_measured_pad_replay_4f20805d as measured
import contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d as search


HERE = Path(__file__).resolve()
PRODUCER = '7d573a7e357d9b2616e56f86b9aab68ef3e54ebfc9277e4fe40676ead3069b08'
PROFILE = ('parameters/contact_H040_soft_sync_actual_first_return_measured_resume_4f20805d.json','52ec63aa8ce5f5489010f851e014e8d67e5f79b1063264d26b1f114661d6f627')


def run(args):
    original = measured.previous
    check,digest = original.check,original.digest
    check(digest(measured.__file__) == PRODUCER and
          digest(search.__file__) == '18a484e73b41ff00d60da960733e010dce0394c464f250d43b832000fc127c9e' and
          digest(original.__file__) == measured.SOURCE and digest(original.archives.__file__) == search.ORIGINAL and
          all(digest(HERE.with_name(name)) == value for name,value in search.HELPERS.items()) and
          digest(args.resume) == args.resume_sha256, 'Different pressure replay, history or real source search')
    r = json.loads(args.resume.read_bytes())
    path,sha = r['producer_entry']
    allowed={'scripts/'+Path(measured.__file__).name:PRODUCER,'scripts/'+HERE.name:digest(HERE)}
    check(r['owner_module'] == measured.OWNER and allowed.get(path) == sha and
          r['physical_model']['fixture'] == 'compliant-sync' and r['physical_model']['h_mm'] == .4 and
          r['physical_model']['A'] == r['control_rows_sha256'] and r['physical_model']['W'] == r['allowed_frame_sha256'] and
          r['zip_bytes'] == r['archive_bytes'] and r['producer_weight_plan'] ==
          ['parameters/contact_H040_soft_sync_actual15_registered_reference_at_same_state_4f20805d.json','73e6ffb358a8842922fbd7a0bad64361c7b09c648aef89bfe02785be471a7ea0'],
          'Different H4 compliant synchronous frame or quadrature source')
    # Rebind the original quadrature proof and the current numerical archive independently.
    profile_replay=original.archives.changed(original.run, [
        ("digest(old.__file__) == old_hash == reg['producer_entry'][1]", "digest(old.__file__) == old_hash"),
        ("        n,value = reg[source]", "        n,value = profile if key=='resume' else reg[source]"),
        ("args.resume_sha256 == reg['producer_request'][1]", "args.resume_sha256 == profile[1]"),
        ("model['fixture'] == 'fixed-sync' and model['h_mm'] == .2","model['fixture'] == 'compliant-sync' and model['h_mm'] == .4"),
        ("'Different H020 synchronous fixture'","'Different H040 compliant synchronous fixture'")],
        profile=PROFILE, CASES={measured.OWNER:(
            '68208bff3ba58044f5004e650f32a1f1e4b2e452ee27b4fbf372c696236ad05f',measured.REPAIR,
            '4e7e0c63ef96c949168a80908ade36f29ff13767657a8dffb20622734ef163c6',
            'contact_639_remaining_first_return_readback_cache_4f20805d','execute',632,2)})
    with patch.object(original.archives.carry,'execute_with_previous_material',search.execute):
        return profile_replay(args)


if __name__ == '__main__':
    parser = measured.previous.argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','registration','resume'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args = parser.parse_args()
    try:
        run(args)
    except Exception as err:
        measured.previous.archives.shared.save(args.out/'failure_accepted_source_archive.json',dict(type=type(err).__name__,
                             error=str(err),trace=measured.previous.traceback.format_exc()[-6000:]))
        raise
