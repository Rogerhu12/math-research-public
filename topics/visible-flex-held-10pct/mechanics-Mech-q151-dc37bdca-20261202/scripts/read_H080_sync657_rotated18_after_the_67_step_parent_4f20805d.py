"""Check work and proposal ownership, including the inherited 67th direction and partial trial."""
from hashlib import sha256
from pathlib import Path

_CHECK_SOURCE='scripts/read_H080_sync657_check_rotated18_and_measured_work_4f20805d.py'
_check_path=Path(__file__).resolve().parents[1]/_CHECK_SOURCE
_check_text=_check_path.read_bytes()
if sha256(_check_text).hexdigest()!='129b3bbdb258cce7871ccc2b8a5d5dfef4e34d01bf59e915121f58eb46c6e763':
    raise ValueError('Different original rotated work audit')
_checked_worker=['scripts/contact_H080_sync657_preserve_67_and_rotate_only_after_pending_work_4f20805d.py',
                 'feadff1fa9667665aefd7989cf9a73d39cffc8dc56cceb7e52ac2790d3afa4d9']
_old_worker='contact_H080_sync657_select_rotated18_for_new_directions_4f20805d'
_expected='OUTER=["scripts/'+_old_worker+'.py","0f80791db157fb1aad086d6d5d7f81e5d2cfb536b28dce8f44f01a45f65b9d94"]'
_checked_body=_check_text.decode()
for _before,_after in [
    ('import '+_old_worker+' as execution','import '+Path(_checked_worker[0]).stem+' as execution'),
    (_expected,'OUTER='+repr(_checked_worker)),
    ('def check_new_proposal(', """ACTUAL_TO=ACTUAL_TO.replace('new same-ray proposals identified separately',
    'new rotated or original shifted proposals identified separately')
def check_new_proposal(""")]:
    if _checked_body.count(_before)!=1:
        raise ValueError('Different original reader binding')
    _checked_body=_checked_body.replace(_before,_after)
exec(compile(_checked_body,str(_check_path),'exec'),globals())
