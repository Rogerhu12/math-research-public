from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    old=json.loads((root/'physical-curvature-certificate.json').read_text())
    # The host verifies the entire archive and automatically restores only array/JSON members.
    from zipfile import ZipFile
    with ZipFile('../saved.zip') as bundle:
        for k in range(8):
            name=f'core-curvature-unresolved-{k}.txt'
            member=next(n for n in bundle.namelist() if Path(n).name==name)
            (root/name).write_bytes(bundle.read(member))
    assert sum(sum(1 for _ in (root/f'core-curvature-unresolved-{k}.txt').open()) for k in range(8))==old['remaining_rectangles']
    par=old['correct_fixed_parameters']
    Path('actual-bour-parameters.txt').write_text(' '.join(format(x,'.17g') for x in par)+'\n')
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','factor.cpp','-o','factor'],check=True)
    def run(i):
        return subprocess.run(['./factor',str(i),'16500000']).returncode
    with ThreadPoolExecutor(max_workers=4) as pool:codes=list(pool.map(run,range(8)))
    if any(codes):raise RuntimeError(codes)
    rows=[]
    for j in range(8):
        f=(out/f'factor-result-{j}.txt').read_text().split()
        rows.append([*[int(x) for x in f[:5]],*[float(x) for x in f[5:]]])
    assert sum(a[0] for a in rows)==old['remaining_rectangles']
    result=dict(parameters=par,radius=old['radius'],groups=rows,previous_tests=old['tested_rectangles'],new_tests=sum(a[1] for a in rows),remaining=sum(a[3] for a in rows),negative=sum(a[4] for a in rows),remaining_area_upper=sum(a[6] for a in rows)+1e-13)
    print('whole true Laurent-radical curvature certificate',result,flush=True)
    (out/'positive-factor-curvature-certificate.json').write_text(json.dumps(result,indent=1))
if __name__=='__main__':main()
