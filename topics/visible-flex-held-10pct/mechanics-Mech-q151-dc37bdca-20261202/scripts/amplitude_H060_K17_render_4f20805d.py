"""Render five explicitly provisional, hash-bound plots from the actual H150 0.6 mm K17 paths."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT=Path(__file__).resolve().parent.parent
RUN=ROOT/'results/runs/46931697963/extension-1-free-all-H150-h060-K17'
SAVED={
    '4f20805d-amplitude-H150-h0.6-s48u128k17m5-a0_30_45_60_90-n24.json':
        'ab95159ca683954b7db0d643d254d1884c1af6d3e3cca6c89668ccf0a37418d9',
    '4f20805d-cycle-H150-h0.6-s48u128k17m5-step5.json':
        'f77fbcff7e3a2c664432c8950dc9c60d7d92d8493e867303185e010a4a280bb7'
}
REFERENCE='results/runs/46709564962/phase-fine/phase_summary_n512_g4.json'
OLD_FIGURES='figures/figure_sources_4f20805d.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_blob(path):
    data=path.read_bytes()
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    receipt=json.loads((RUN/'run.json').read_bytes())
    if str(receipt['run_id'])!='46931697963' or receipt['source_sha']!='fa0a95e4e175de96e00964c071820d20b799863f':
        raise ValueError('Invalid original producer receipt')
    docs=[]
    status={}
    for filename,expected in SAVED.items():
        source=RUN/'output'/filename
        if receipt['outputs'][filename]['sha256']!=expected or sha(source)!=expected:
            raise ValueError('Producer document differs: '+filename)
        docs.append(source)
        doc=json.loads(source.read_bytes())
        nums=source.with_name(source.stem+'-readback.csv')
        if sha(nums)!=receipt['outputs'][nums.name]['sha256']:
            raise ValueError('Independent readback differs: '+nums.name)
        with nums.open(newline='') as f:
            rows=list(csv.DictReader(f))
        if len(rows)!=len(doc['states']):
            raise ValueError('Independent and original grids differ')
        status[doc['kind']]=dict(total=len(rows),global_2pct=sum(r['global_2pct']=='True' for r in rows),
            regional_2pct=sum(r['regional_2pct']=='True' for r in rows),
            fine_stationarity=sum(float(r['fine_residual'])<=doc['stationarity_gate'] for r in rows),
            max_fine_residual=max(float(r['fine_residual']) for r in rows))
    if status['amplitude']['fine_stationarity']!=2 or status['cycle']['fine_stationarity']!=4:
        raise ValueError('Expected archived independent stationarity decisions differ')
    ref=ROOT/REFERENCE
    if git_blob(ref)!='ae895df2c88ed9887ab33d11ef279704cfa2880f':
        raise ValueError('The original prescribed-family reference changed')
    old=ROOT/OLD_FIGURES
    if git_blob(old)!='af67615c902375ff6fc50d6524f817c789c0936d':
        raise ValueError('Original fold-source manifest changed')
    folds=[]
    for item in json.loads(old.read_bytes())['figures']['free_fold_resolution']['source_receipts']:
        file=ROOT/item['file']
        if sha(file)!=item['sha256']:
            raise ValueError('Archived fold candidate differs: '+item['file'])
        folds.append(file)
    probe=ROOT/'results/runs/46931697963/extension-1-fold-a90-K17M7/output/fold.json'
    if sha(probe)!='a1b6cf4b1437b6400f04472e089325b565cbf62c54392efa6f80b6a8cfc40dd0':
        raise ValueError('K17M7 fold diagnostic changed')
    folds.append(probe)
    profile=a.out/'measured_profile.json'
    graph=a.out/'figures'
    profile_script=ROOT/'scripts/amplitude_profiles_4f20805d.py'
    plot_script=ROOT/'scripts/amplitude_plots_4f20805d.py'
    subprocess.run([sys.executable,str(profile_script),'--amplitude',str(docs[0]),'--cycle',str(docs[1]),
                    '--phase-reference',str(ref),'--out',str(profile)],check=True)
    subprocess.run([sys.executable,str(plot_script),'--amplitude',str(docs[0]),'--cycle',str(docs[1]),
                    '--profile',str(profile),'--fold',*map(str,folds),'--out',str(graph)],check=True)
    manifest=json.loads((graph/'figure_sources_4f20805d.json').read_bytes())
    figures=manifest['figures']
    required={'free_amplitude_energy','free_amplitude_partition_H150_h0p6','free_phase_cycle',
              'free_barrier_ratio','free_fold_resolution'}
    if set(figures)!=required:
        raise ValueError('Missing, duplicated or unexpected graph')
    for item in figures.values():
        file=graph/item['file']
        if item['acceptance']!='PROVISIONAL' or sha(file)!=item['png_sha256'] or file.read_bytes()[:8]!=b'\x89PNG\r\n\x1a\n':
            raise ValueError('Figure validation failed: '+str(file))
    audit=dict(schema='q151-committed-H060-K17-figures-v1',status='provisional; no equilibrium calculation',
        original_run_id=receipt['run_id'],original_source_revision=receipt['source_sha'],original_paths_sha256=SAVED,
        original_run_receipt_sha256=sha(RUN/'run.json'),phase_reference_sha256=sha(ref),
        fold_first_manifest_sha256=sha(old),readback_gates=status,profile_sha256=sha(profile),
        source_sha256={f.name:sha(f) for f in (Path(__file__),profile_script,plot_script)},
        figure_manifest_sha256=sha(graph/'figure_sources_4f20805d.json'),
        figure_sha256={r['file']:r['png_sha256'] for r in figures.values()})
    (a.out/'render_audit.json').write_text(json.dumps(audit,indent=2)+'\n')


if __name__=='__main__':
    main()
