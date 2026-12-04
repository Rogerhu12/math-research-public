"""Resume the saved zero-end histories and render the separately signed 120-control energy figure."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from types import SimpleNamespace

import amplitude_original48_actual_i23_to_zero_4f20805d as solver
from fold_K65_angular_deformed_border_4f20805d import bound
from fold_source_checkpoint_4f20805d import atomic_json

RADIAL, require = solver.radial, solver.require
SOLVER_SHA = 'fa17f7a256527c5cb86231c9b89f5ba4fa2c498b6a24a7048325b4f49fa8ba75'
PLOT = ('scripts/plot_D150_actual_L2_five_fixed_curves_4f20805d.py', 'eb9fa8ed3fab006487d704416fee3954533c273bfe66e0eb92262334dfd37d9b')
TABLE = ('results/D150_original48_120_positive_fixed_amplitudes_4f20805d.csv', 'e0c13aca19674a87d66bb5e06664ae4450c1f51969e282c9fa24e4e67b9de235')
SUMMARY = ('results/D150_original48_120_positive_fixed_amplitudes_4f20805d.json', '27ce31a98e9c06acf3a3a1256c814977a89ad8e7a2ce7229127489b973a2e497')
STAGE = 'D150_zero_physical_source.json'
ENTRY = Path(__file__).resolve()


def restore(a, contract, tmp):
    if not a.resume:
        return
    run, attempt, case, _, _ = a.resume.split('/')
    mf=json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}/run.json').read_bytes())
    old_type=mf['script_sha256']
    if old_type==SOLVER_SHA:
        bound(solver.legacy.restore,__file__=solver.__file__)(a,contract,tmp)
        return
    require(old_type==RADIAL.sha(ENTRY) and mf['job']['script']==ENTRY.name and STAGE in mf['outputs'],
            'Unknown producer of a signed physical checkpoint')
    members=[n for n in mf['outputs'] if n in ('source.json','five_zero_connections.json') or n.startswith(('points/','G5/'))]
    require('source.json' in members, 'No previous physical correction state')
    folder,proof=solver.active.spectrum.fetch_members(a,a.resume,[STAGE]+members,tmp)
    s=json.loads((folder/STAGE).read_bytes())
    require(s['solver_sha256']==SOLVER_SHA and s['entry_sha256']==old_type and s['plan_sha256']==a.plan_sha and
            json.loads((folder/'source.json').read_bytes())['contract']==contract,'Different physical model or history')
    for name in members:
        require(proof['members'][name]==mf['outputs'][name]['sha256'],'Different previous physical member')
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/name,dest)
    RADIAL.save(a.out/'restoration.json',dict(receipt_sha256=proof['receipt_sha256'],members=len(members),
                 solver_sha256=SOLVER_SHA,wrapper_sha256=old_type))


def figure(a):
    stage=a.out/'D150_five_curve_plot_stage.json'
    status=dict(physical_solves=0,source_integrals=0,plot_sha256=PLOT[1],csv_sha256=TABLE[1],
                summary_sha256=SUMMARY[1],positive_controls=120,joined_zero_endpoints_in_figure=0)
    try:
        for name,digest in (PLOT,TABLE,SUMMARY):
            require(RADIAL.sha(a.base/name)==digest,'Changed signed plot input '+name)
        out=a.out/'D150_120_positive_figure'
        argv=[sys.executable,str(a.base/PLOT[0]),'--table',str(a.base/TABLE[0]),'--summary',str(a.base/SUMMARY[0]),
              '--summary-sha',SUMMARY[1],'--out',str(out)]
        result=subprocess.run(argv,check=False)
        status['returncode']=result.returncode
        require(result.returncode==0,'Plot renderer returned '+str(result.returncode))
        receipt=out/'D150_h060_L2_figure_source.json'
        rec=json.loads(receipt.read_bytes())
        png=out/'D150_h060_L2_five_fixed_amplitude_energies.png'
        require(rec['points']==120 and rec['terminal_controls_measured']==0 and
                rec['table_sha256']==TABLE[1] and rec['renderer_sha256']==PLOT[1] and
                png.stat().st_size==rec['figure_bytes'] and RADIAL.sha(png)==rec['figure_sha256'],
                'Rendered PNG or signed material table differs')
        status.update(status='complete',figure='D150_120_positive_figure/'+png.name,
                      png_bytes=png.stat().st_size,png_sha256=rec['figure_sha256'],figure_receipt_sha256=RADIAL.sha(receipt))
    except Exception as exc:
        status.update(status='failed',exception=type(exc).__name__,reason=str(exc))
    atomic_json(stage,status)


def run(a,p,tmp):
    require(RADIAL.sha(Path(solver.__file__))==SOLVER_SHA,'Original zero-end solver code differs')
    atomic_json(a.out/STAGE,dict(entry_sha256=RADIAL.sha(ENTRY),solver=Path(solver.__file__).name,
                solver_sha256=SOLVER_SHA,plan_sha256=a.plan_sha,actual_resume=a.resume))
    try:
        # The canonical driver keeps its original module path when it signs working states.
        bound(solver.run,legacy=SimpleNamespace(restore=restore))(a,p,tmp)
    finally:
        figure(a)


if __name__=='__main__':
    bound(solver.main,run=run)()
