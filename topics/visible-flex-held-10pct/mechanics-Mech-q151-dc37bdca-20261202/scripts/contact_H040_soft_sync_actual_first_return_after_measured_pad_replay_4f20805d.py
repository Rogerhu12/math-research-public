"""Continue the actual H040 synchronous two-spring history with its two original pad quadratures."""
from pathlib import Path

import contact_H020_fixed_sync_H040_soft_free_measured_first_return_after_own_weights_4f20805d as previous


SOURCE = '9796a7270923337fd93032133cbbdc01b5ea2e5e70ca4a82e514f783c49d628d'
OWNER = 'contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d'
REPAIR = 'contact_H040_soft_sync_actual15_registered_reference_at_same_state_4f20805d'


def run(a):
    previous.check(previous.digest(previous.__file__)==SOURCE,'Different measured archive continuation')
    choices={OWNER:('68208bff3ba58044f5004e650f32a1f1e4b2e452ee27b4fbf372c696236ad05f',
        REPAIR,'4e7e0c63ef96c949168a80908ade36f29ff13767657a8dffb20622734ef163c6','contact_639_remaining_first_return_readback_cache_4f20805d','execute',632,2)}
    target=previous.archives.changed(previous.run,[
        ("model['fixture'] == 'fixed-sync' and model['h_mm'] == .2",
         "model['fixture'] == 'compliant-sync' and model['h_mm'] == .4"),
        ("'Different H020 synchronous fixture'", "'Different H040 compliant synchronous fixture'")],
        CASES=choices)
    return target(a)

if __name__ == '__main__':
    parser = previous.argparse.ArgumentParser(description=__doc__)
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
        previous.archives.shared.save(args.out/'failure_accepted_source_archive.json',dict(type=type(err).__name__,
                             error=str(err),trace=previous.traceback.format_exc()[-6000:]))
        raise
