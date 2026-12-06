"""Recover the measured four-window basis before refining the H.8 return at 310 degrees."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch

import contact_H080_return310_use_physical_constructor_at_the_new_half_radius_peak_4f20805d as previous

half=previous.half
HERE=Path(__file__).resolve()
check,digest,save=half.check,half.digest,half.save


def differences(measured,current):
    keys=sorted(set(measured)|set(current))
    return {k:{'archived':measured.get(k),'current':current.get(k)}
            for k in keys if k not in measured or k not in current or measured[k]!=current[k]}


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different measured four-window registration')
    p=json.loads(a.plan.read_bytes())
    stop,stop_sha=p['retained_owner_stop']
    err=half.BASE/stop
    check(digest(err)==stop_sha and json.loads(err.read_bytes())['error']=='Changed mathematical field or rule',
          'Different original retained block mismatch')
    predecessor,predecessor_sha=p['constructor_plan']
    check(digest(half.BASE/predecessor)==predecessor_sha,'Different half-radius constructor request')
    old=json.loads((half.BASE/predecessor).read_bytes())
    for k in ('original_plan','startup_stop','parent_plan','accepted','archive','members','study'):
        check(old[k]==p[k],'Different original material study '+k)
    check(digest(Path(previous.__file__))==p['operators']['scripts/'+Path(previous.__file__).name],
          'Different narrow-window constructor')
    archive_field=half.load_field
    measured=half.retained.measure
    locate=half.retained.peak_windows
    evidence={}
    audit={}
    audit_path=a.out/'retained_four_actual_peak_windows_and_source_owner.json'

    def load_field(args,plan,folder):
        field=archive_field(args,plan,folder)
        expected=field[1]['model_contract']['parent']
        for subdir in ('new_material_work','new_natural_frame'):
            name=subdir+'/identity.json'
            path=folder/name
            check(digest(path)==plan['members'][name]['sha256'],'Different retained index '+name)
            rec=json.loads(path.read_bytes())
            check(rec['owner']==expected,'Different accepted field and retained block owner')
            for item in rec['arrays'].values():
                member=subdir+'/'+item['path']
                check(item['npz_sha256']==plan['members'][member]['sha256'] and
                      digest(folder/member)==item['npz_sha256'],'Different retained block '+member)
        check(expected['plan']==plan['parent_plan'][1] and expected['source']=='g5t2048' and
              len(expected['original_windows'])==2 and len(expected['added_windows'])==4,
              'Different archived 36 and 12 coefficient groups')
        evidence['owner']=expected
        evidence['folder']=folder
        return field

    def reconstruct(case,reg,archive,ctrl,old_rule,make,guard,contract,from_pressure,solve):
        # The measured producer has frozen its shell and has already installed the original support constructor.
        from contact_H040_M16_pressure_footprint_correct_4f20805d import saved as read_blocks
        import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
        from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
        expected=evidence['owner']
        def prior_windows(bulk,foot,face,constructor):
            check(foot.size==36 and foot.patches==expected['original_windows'],'Different original support group')
            def four(cls,shell,inputs,factors):
                patches=expected['added_windows']
                check(cls is PeakWindows and shell is bulk and tuple(factors)==(2.5,) and len(inputs)==4,
                      'Different original support request')
                for requested,row in zip(inputs,patches,strict=True):
                    peak=requested['pressure_peak_material']
                    check(row['label']==requested['label'] and row['source_peak']==peak and
                          row['u0']==peak['u'] and row['sigma0']==peak['side']*peak['q'] and
                          row['radius_to_equivalent_active_disk']==factors[0],'Different material peak anchor')
                fresh=constructor(cls,shell,inputs,factors)
                audit['four_reconstructed_windows']=[differences(a,b) for a,b in zip(patches,fresh.patches,strict=True)]
                audit['archived_windows']=patches
                save(audit_path,audit)
                return cls(patches)
            # Preserve the same three strain locations and the original bump coverage test.
            return locate(bulk,foot,face,four)

        def signed_blocks(folder,owner,compute):
            if folder.parent==evidence['folder'] and folder.name in ('new_material_work','new_natural_frame'):
                audit.setdefault('assembled_owner_differences',{})[folder.name]=differences(expected,owner)
                save(audit_path,audit)
                check(owner==expected,'Different measured input to '+folder.name+' (see four-window source receipt)')
            return read_blocks(folder,owner,compute)

        with patch.object(half.retained,'peak_windows',prior_windows),patch.object(blocks,'saved',signed_blocks):
            return measured(case,reg,archive,ctrl,old_rule,make,guard,contract,from_pressure,solve)

    with patch.object(half,'load_field',load_field),patch.object(half.retained,'measure',reconstruct), \
         patch.object(previous,'HERE',HERE):
        return previous.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        import traceback
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_signed_four_peak_windows.json',dict(type=type(exc).__name__,error=str(exc),
              trace=traceback.format_exc()[-5500:]))
        raise
