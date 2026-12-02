"""Join the seven original completed partitions with the separately recovered missing partition."""
import argparse,json,os,shutil,time
from pathlib import Path
from restore_checked_action_artifact import api,download
ORIGINAL=46905368935

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True);p.add_argument('--recovery-run',type=int,required=True);a=p.parse_args();wanted={i:f'rk2048-fj-part-{i}-{ORIGINAL}' for i in range(8) if i!=3};stop=time.monotonic()+7200
    while True:
        artifacts=api(f'actions/runs/{ORIGINAL}/artifacts?per_page=100')['artifacts'];found={i:next((x for x in artifacts if x['name']==name and not x['expired'] and x['size_in_bytes']>100000),None) for i,name in wanted.items()}
        if all(found.values()):break
        assert time.monotonic()<stop,'Original remaining partitions not yet complete; retain recovery and resume assembly.'
        print('waiting for original paid partitions',[i for i,x in found.items() if x is None],flush=True);time.sleep(30)
    recovery=api(f'actions/runs/{a.recovery_run}/artifacts?per_page=100')['artifacts'];found[3]=next(x for x in recovery if x['name']==f'rk2048-fj-part-3-{a.recovery_run}' and x['size_in_bytes']>100000 and not x['expired'])
    target=a.root/'rk2048-shards';target.mkdir(exist_ok=True);reports={}
    for i,item in sorted(found.items()):
        destination=a.root/'returned-shards'/f'part-{i}';reports[i]=download(item['id'],destination,item['digest'].removeprefix('sha256:'));source=destination/'rk2048-shards'/f'part-{i}'
        assert source.is_dir() and any(source.rglob('*.json'))
        shutil.copytree(source,target/f'part-{i}',dirs_exist_ok=True)
    (a.root/'rk2048-restored-partitions.json').write_text(json.dumps({'original_run':ORIGINAL,'recovery_run':a.recovery_run,'parts':reports},indent=2)+'\n')
if __name__=='__main__':main()
