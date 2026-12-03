"""Apply the already verified H150 K25 archive reader only to newly selected thicknesses."""
import argparse
import json
import shutil
import tempfile
from pathlib import Path

import returned_H040_K25_and_A30_K21_4f20805d as reader


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=reader.BASE/a.plan
    verify=reader.audit.require
    digest=reader.reception.digest
    verify(digest(a.plan)==a.plan_sha,'Different signed archive selection')
    plan=json.loads(a.plan.read_bytes())
    verify(digest(reader.BASE/plan['reference'])==plan['reference_sha256'] and
           all(digest(reader.BASE/k)==v for k,v in plan['reducers'].items()),'Different reference or case reader')
    a.out.mkdir(parents=True,exist_ok=True)
    reports={}
    with tempfile.TemporaryDirectory() as tmp:
        for cfg in plan['cases']:
            tag=cfg['tag']
            try:
                verify(cfg['case']==f'free-all-H150-{tag}-K25' and tag in ('h020','h080') and tag not in reports,
                       'Unexpected or repeated original case')
                work=Path(tmp)/tag
                staging=work/'measurements'
                work.mkdir()
                result=reader.h040(cfg,plan,work,staging)
                dest=a.out/tag
                dest.mkdir(exist_ok=True)
                audit=json.loads(result.read_bytes())
                new_names={}
                for f,original_hash in audit['output_sha256'].items():
                    name=f.replace('H150_h040_','H150_'+tag+'_')
                    src=staging/f
                    verify(name!=f and digest(src)==original_hash,'Different original reducer product')
                    shutil.copy2(src,dest/name)
                    new_names[name]=original_hash
                audit.update(schema='q151-H150-selected-K25-original-archive-reception-v1',
                             actual_case=cfg['case'],output_sha256=new_names)
                file=dest/result.name.replace('H150_h040_','H150_'+tag+'_')
                reader.reception.write(file,audit)
                reports[tag]=dict(verified=True,archive_audit=str(file.relative_to(a.out)),sha256=digest(file))
            except Exception as e:
                reports[tag]=dict(verified=False,error=type(e).__name__,message=str(e))
            reader.reception.write(a.out/'selected_archives.json',dict(cases=reports,new_equilibrium_solves=0))
    if not all(r['verified'] for r in reports.values()):
        raise SystemExit(1)


if __name__=='__main__':
    main()
