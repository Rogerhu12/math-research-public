"""Reprice the complete moving-root R552 comparison for the widened nonlinear meridian."""
import os,json,sys,tempfile,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
if not (ROOT/'projected_root_third.py').is_file(): raise RuntimeError('place this script beside the R552 Python sources')
notes=ROOT.parent
physical=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
prefix='2026-12-07-e68bc6c3-'
a=prefix+'R549-projected-root-third.mjs';b=prefix+'R549-projected-finite-part.mjs'
def change(src,rules):
    for old,new in rules:
        if old not in src:raise ValueError('missing frozen coefficient '+old)
        src=src.replace(old,new)
    return src
def run(args):
    r=subprocess.run(args,check=False,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','ANGLE_CELLS':'512','NODE_OPTIONS':'--max-old-space-size=144'},capture_output=True,text=True)
    if r.returncode:raise RuntimeError(str(args[0:2])+": "+str(r.returncode)+": "+r.stderr[-1600:])
    return r.stdout
with tempfile.TemporaryDirectory() as dn:
    work=Path(dn)
    for f in notes.iterdir():
        if f.is_file() and f.name not in (a,b):(work/f.name).symlink_to(f)
    py=work/'support';py.mkdir()
    for f in ROOT.glob('*.py'):
        if f.name not in ('projected_root_third.py','projected_aligned_phase.py'):(py/f.name).symlink_to(f)
    (work/a).write_text(change((notes/a).read_text(),[('1.879e-10','2.246e-10'),('1.607*Number','2.24*Number')]))
    (work/b).write_text(change((notes/b).read_text(),[('1.879e-10','2.246e-10'),('2.031946e-11','2.5e-11'),('3.691727e-10','4.5e-10'),('5.435e-7','6.25e-6'),('.0004','.0010'),('8.51*','8.60*'),('+4e-10','+4.6e-10')]))
    (py/'projected_root_third.py').write_text(change((ROOT/'projected_root_third.py').read_text(),[('3.006e-9*bkw','3.593e-9*bkw')]))
    if len(sys.argv)<4 or sys.argv[3]!='--resume':run(['node',str(work/a),str(out)])
    fin=(work/b).read_text()
    fin=change(fin,[('const processCell=(l,h,wr,level)=>{',"""const total=[0,0,0,0,0,0];let fineCount=0;
 const processCell=(l,h,wr,level)=>{"""),('r.w=wr;fine.push(r);',"""r.w=wr;const chunk=exteriorBound([r],z.groups,z.rows);fineCount++;
 for(let i=0;i<6;i++)total[i]+=chunk.amounts[i];"""),('const report={closedPanels:fine.length,...exteriorBound(fine,z.groups,z.rows)};',"""const report={closedPanels:fineCount,amounts:total.map(t=>t*1.00000001+1e-15),
 upper:total.reduce((a,b)=>a+b,0)*1.00000001+1e-14};""")])
    if len(sys.argv)>=4 and sys.argv[3]=='--resume':
        fin=fin.replace("const local=generateAlignedCaps(data,old);writeFileSync(dir+'/aligned-collars.json',JSON.stringify(local));","")
    (work/b).write_text(fin)
    run(['node',str(work/b),str(out)])
    third=json.loads(run([sys.executable,str(py/'projected_root_third.py'),str(out),str(physical)]))
    val=tuple((x['zThirdUpper']+1e-8)*(1+1e-8) for x in third)
    (py/'projected_aligned_phase.py').write_text(change((ROOT/'projected_aligned_phase.py').read_text(),[
       ('(.006914,.015769)',repr(val)),('.0004/W','.0010/W'),('.0004.', '.0010.'),('4.0e-10','4.6e-10'),('4e-10','4.6e-10')]))
    aligned=json.loads(run([sys.executable,str(py/'projected_aligned_phase.py'),str(out),str(physical),'384']))
    common=json.loads((out/'exterior-result.json').read_text())
    # Use the unchanged direct pointwise radius bound at the moving outer
    # edge in the original Python certificate. This is coarser than the
    # transported material angular mean used in the R552 postprocessor.
    result=dict(third=third,exterior=common,collars=aligned,
        total=(sum(z['price'] for z in aligned)+common['upper'])*(1+1e-10)+1e-12)
    print(json.dumps(result,indent=2))
