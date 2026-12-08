from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
def main():
    doc=json.loads((Path('previous')/'all-balanced-physical-graphs.json').read_text())
    z=doc['z'];assert z['side']==1 and z['take_last_as_initial']
    values=[*z['par'],*z['pitches']]
    Path('actual-bour-parameters.txt').write_text(' '.join(format(v,'.17g') for v in values)+'\n')
    out=Path('world');out.mkdir(exist_ok=True)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','core.cpp','-o','core'],check=True)
    groups=8
    def one(i):
        return subprocess.run(['./core',str(i),str(groups),'128','256','240000'],check=False).returncode
    with ThreadPoolExecutor(max_workers=4) as pool:
        codes=list(pool.map(one,range(groups)))
    if any(codes):raise RuntimeError(codes)
    R=[]
    for i in range(groups):
        for line in (out/f'core-curvature-subdomain-{i}.txt').read_text().splitlines():
            k,n,ok,fail,left,lower=line.split()
            R.append([int(k),int(n),int(ok),int(fail),int(left),float(lower)])
    assert len(R)==128
    holes=sorted((out.glob('core-curvature-unresolved-*.txt')))
    nr=sum(sum(1 for _ in p.open()) for p in holes)
    cert=dict(radius='53555/100000',correct_fixed_parameters=values,slabs=R,covered_leaves=sum(x[2] for x in R),tested_rectangles=sum(x[1] for x in R),remaining_rectangles=nr)
    assert nr==sum(x[3]+x[4] for x in R)
    print('all continuous physical curvature subdomains',cert['tested_rectangles'],cert['covered_leaves'],nr,flush=True)
    (out/'physical-curvature-certificate.json').write_text(json.dumps(cert,indent=1))
if __name__=='__main__':main()
