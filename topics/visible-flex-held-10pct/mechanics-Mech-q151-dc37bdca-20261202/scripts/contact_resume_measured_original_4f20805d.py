"""Resume a signed original held-cycle prefix, then reduce its two stored field grids in the same job."""
import argparse
import json
import os
from pathlib import Path
import sys

from contact_complete_small_4f20805d import check,sha
from contact_held_physical_readback_received_4f20805d import summarize_fields
import contact_resume_4f20805d as original


def main():
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    p.add_argument('--parent-manifest',type=Path,required=True)
    p.add_argument('--parent-manifest-sha256',required=True)
    p.add_argument('--case',required=True)
    p.add_argument('--out',type=Path,required=True)
    a,rest=p.parse_known_args()
    check(sha(a.parent_manifest)==a.parent_manifest_sha256,'The signed actual prefix manifest differs')
    original.MANIFEST=a.parent_manifest
    sys.argv=[sys.argv[0],'--case',a.case,'--out',str(a.out),*rest]
    code=original.main()
    if code or '--verify-only' in rest:
        return code
    receipt=json.loads((a.out/'contact_resume.json').read_bytes())
    check(receipt['stage']=='completed' and receipt['final']['prefix_verified'] and
          receipt['wrapper_exit_code']==0 and receipt['identity']['case']==a.case,
          'The native resume did not return the complete original path')
    # The frozen resume already produced the native force/energy table; read it once.
    small=receipt['compact_completed_results']
    for kind in ('json','csv'):
        check(sha(a.out/small[kind])==small[kind+'_sha256'],'Completed original compact receipt differs')
    proof=dict(case=a.case,parent_identity=receipt['identity'],run=os.environ.get('GITHUB_RUN_ID'),
               source_sha=os.environ.get('GITHUB_SHA'),native_resume_sha256=sha(a.out/'contact_resume.json'),
               completed_parent_manifest_sha256=a.parent_manifest_sha256,wrapper_sha256=sha(__file__))
    summarize_fields(a.out,a.out,proof)
    return 0


if __name__=='__main__':
    sys.exit(main())
