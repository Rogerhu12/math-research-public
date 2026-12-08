from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,json
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    prior=json.loads((Path('previous')/'positive-factor-curvature-certificate.json').read_text())
    assert prior['remaining']==prior['negative']==0
    Path('actual-bour-parameters.txt').write_text(' '.join(format(v,'.17g') for v in prior['parameters'])+'\n')
    h=Path('factor.cpp').read_text()
    assert h.count('int main(int argc,char**argv)')==1
    Path('factor_include.hpp').write_text(h.replace('int main(int argc,char**argv)','int previous_upper_curvature_main(int argc,char**argv)'))
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','nonlocal.cpp','-o','nonlocal'],check=True)
    def run(k):return subprocess.run(['./nonlocal',str(k),'8','128','768']).returncode
    with ThreadPoolExecutor(max_workers=4) as pool:ret=list(pool.map(run,range(8)))
    if any(ret):raise RuntimeError(ret)
    counts=[]
    for k in range(8):
        counts.extend([list(map(int,l.split())) for l in (out/f'nonlocal-counts-{k}.txt').read_text().splitlines()])
    assert len(counts)==128
    sums=[sum(x[i] for x in counts) for i in range(1,6)]
    print('complete two-foot proof near/far/tangent1/tangent2/open',sums,flush=True)
    doc=dict(parameters=prior['parameters'],radius=prior['radius'],slabs=counts,totals=sums,angles=768)
    (out/'actual-core-nonlocal-certificate.json').write_text(json.dumps(doc,indent=1))
if __name__=='__main__':main()
