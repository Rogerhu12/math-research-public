"""Read the completed h0.4 compliant synchronous archive, then continue the actual h0.2 fixed synchronous prefix."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys
import time

from contact_F15_30deg_fine_4f20805d import save


SCRIPTS = Path(__file__).resolve().parent
READER = ('contact_held_physical_readback_received_4f20805d.py',
          'e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb')
CONTINUATION = ('contact_resume_second_measured_4f20805d.py',
                '236a1d357c196fcdf78449e3c06cd5db7df7152456f05e1bcf11176f3d489b26')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_stage(record, name, registered, argv, output, pointer):
    script, expected = registered
    path = SCRIPTS/script
    data = dict(script=script, expected_sha256=expected, output_directory=output,
                status='starting', elapsed_s=None, returncode=None)
    record['stages'][name] = data
    save(pointer, record)
    started = time.monotonic()
    try:
        data['actual_sha256'] = sha(path)
        if data['actual_sha256'] != expected:
            raise ValueError('Registered stage script digest differs')
        answer = subprocess.run([sys.executable,str(path),*map(str,argv)])
        rc = answer.returncode
        data['status'] = 'completed' if rc == 0 else 'returned nonzero'
    except Exception as exc:
        data.update(status='stage exception', exception=type(exc).__name__, message=str(exc)[:500])
        rc = 1
    data['returncode'] = rc
    data['elapsed_s'] = time.monotonic()-started
    save(pointer, record)
    return rc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','received-plan','second-plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--received-plan-sha256',required=True)
    parser.add_argument('--second-plan-sha256',required=True)
    a = parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    pointer = a.out/'held_two_cases_sequence.json'
    received = 'held_h040cs'
    continued = 'h020_fixed_sync'
    record = dict(schema='q151-h040-archive-then-h020-second-continuation-v1',
          phase='starting', received_plan_sha256=a.received_plan_sha256,
          second_plan_sha256=a.second_plan_sha256, stages={})
    first = run_stage(record,'original_h040_compliant_sync',READER,
            ['--plan',a.received_plan,'--plan-sha256',a.received_plan_sha256,'--include-original-compact',
             '--grid-dir',a.grid_dir,'--out',a.out/received],received,pointer)
    record['phase'] = 'continuing the retained native h020 fixed synchronous path'
    # Keep the actual native solver's output directory fresh. Its own lock and ancestor checks remain active.
    second = run_stage(record,'actual_h020_fixed_sync_from_130',CONTINUATION,
            ['--case','contact-h020-fixed-sync-L2','--cache',a.cache,'--grid-dir',a.grid_dir,
             '--out',a.out/continued,'--parent-manifest',a.second_plan,
             '--parent-manifest-sha256',a.second_plan_sha256],continued,pointer)
    record.update(phase='finished',both_stages_succeeded=(first==0 and second==0),
                  actual_native_continuation_succeeded=(second==0),original_archive_read_succeeded=(first==0),
                  exit_policy='The process status follows the actual h020 continuation. The independent h040 reception has its own recorded status.')
    save(pointer,record)
    return second


if __name__=='__main__':
    sys.exit(main())
