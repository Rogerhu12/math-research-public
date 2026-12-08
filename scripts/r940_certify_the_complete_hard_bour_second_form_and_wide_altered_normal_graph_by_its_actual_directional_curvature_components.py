from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,subprocess,gzip,shutil
def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    prior=json.loads((root/'actual-core-nonlocal-certificate.json').read_text());assert prior['totals'][-1]==0
    Path('actual-bour-parameters.txt').write_text(' '.join(format(x,'.17g') for x in prior['parameters'])+'\n')
    h=Path('factor.cpp').read_text();assert h.count('int main(int argc,char**argv)')==1
    Path('factor_include.hpp').write_text(h.replace('int main(int argc,char**argv)','int previous_factor_main(int argc,char**argv)'))
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','shoulders.cpp','-o','shoulders'],check=True)
    def one(i):
        code=subprocess.run(['./shoulders',str(i),'8','96','384','12','520000']).returncode
        path=out/f'outer-shoulder-open-{i}.txt'
        if path.exists():
            with path.open('rb') as a,gzip.open(path.with_suffix('.gz'),'wb',compresslevel=2) as b:shutil.copyfileobj(a,b)
            path.unlink()
        return code
    with ThreadPoolExecutor(max_workers=4) as pool:codes=list(pool.map(one,range(8)))
    if any(codes):raise RuntimeError(codes)
    rows=[list(map(int,l.split())) for k in range(8) for l in (out/f'outer-shoulder-counts-{k}.txt').read_text().splitlines()]
    assert len(rows)==96
    counts=[sum(a[i] for a in rows) for i in range(1,6)]
    print('directed physical hard and balanced shoulders test/exactHardLeaves/softLeaves/openHard/openSoft',counts,flush=True)
    (out/'hard-and-two-soft-shoulders-receipt.json').write_text(json.dumps(dict(physical_parameters=prior['parameters'],radius=.267015,counts=counts,slabs=rows),indent=1))
if __name__=='__main__':main()
