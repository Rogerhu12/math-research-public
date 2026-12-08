"""Cover the new optimized pitch and angle product and its complete pair space, with independent world-coordinate boxes."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    parent=json.loads((Path('previous')/'new-unoffset-clearance-continuation.json').read_text())
    p=parent['parameter'].copy();p[9]=parent['independent'][-1]['R']
    vv=parent['actual']['pitch'];vv=vv if parent['initial']==0 else vv[::-1]
    Path('actual-bour-parameters.txt').write_text(' '.join(format(x,'.17g') for x in p+[vv[0],vv[-1]])+'\n')
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','new.cpp','-o','probe'],check=True)
    def work(i):return subprocess.run(['./probe',str(i),'8','128','768']).returncode
    with ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(work,range(8)))
    if any(results):raise RuntimeError(results)
    counts=[list(map(int,(out/f'actual-counts-{i}.txt').read_text().split())) for i in range(8)]
    totals=list(map(sum,zip(*counts)));f=out/'whole-initial-diameter.txt';D=float(f.read_text()) if f.exists() else None
    doc=dict(parameters=p,pitches=[vv[0],vv[-1]],R=p[9],S=.586,totals=totals,groups=counts,D_upper=D)
    (out/'whole-new-unoffset-curve-directed.json').write_text(json.dumps(doc,indent=1))
    print('directed final new axis and initial D',json.dumps(doc),flush=True)
if __name__=='__main__':main()
