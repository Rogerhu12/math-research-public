"""Regenerate the complete R213 continuous bounds on the original physical target, optionally including normal geometry."""
import argparse,json,hashlib,os,subprocess,sys
from pathlib import Path


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def normalized(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('r211','old-shoulder','original','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--geometry',action='store_true')
    a=p.parse_args();s=a.scripts.resolve();here=Path(__file__).resolve().parent
    pub=s/'resume_980f70e5';par=pub/'parameters';fixed=par/'keep-shoulder/fixed-target.json';phys=par/'keep-shoulder/physical.json'
    out=a.out.resolve();out.mkdir(parents=True,exist_ok=True);r=a.r211.resolve();cap=r/'level/cap.npz';prior=r/'level/shoulder.npz'
    assert sha(a.original)=='f1839a492d63abee6cb2ddb15f28a398f4325ca5716a9dcebf10f9fdf447f170'
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,[here,pub,s,s/'resume_a1252693/geometry',s/'resume_a1252693/twofold',s/'resume_605683e0/regular_prefix',s/'resume_closed'])),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(name,*opts):
        path=here/(name+'.py')
        if not path.exists():path=pub/path.name
        subprocess.run([sys.executable,path,*map(str,opts)],check=True,env=env)
    run('replay_material_shoulder','--prior',prior,'--out',out,'--scripts',s,'--levels',4)
    lower=out/'shoulder-2.npz';upper=out/'shoulder-3.npz';center=out/'center/center-binding.json';transfer=out/'center-936.json'
    run('partition_shoulder_metric','--data',lower,'--stage','center','--work',out/'center')
    run('match_analytic_center','--old',lower,'--old-certificate',center,'--new',upper,'--out',transfer)
    for shape,ctr,quarter,goal,proof in ((lower,center,512,1.25e-7,'proof-814'),(upper,transfer,384,8.8e-8,'proof-936')):
        run('nested_shoulder_metric','--tensor',shape,'--original',a.original,'--physical',phys,'--center',ctr,'--quarter',quarter,'--goal',goal,'--depth',5,'--out',out/(proof+'.json'))
    run('material_shoulder_comparison','--old',a.old_shoulder,'--new',lower,'--cap',cap,'--fixed',fixed,'--new-proof',out/'proof-814.json','--cap-proof',r/'cap-spectrum.json','--out',out/'comparison.json')
    run('material_axis_witness','--shoulder',lower,'--index',550,'--fixed',fixed,'--out',out/'axis-814.json')
    refs=json.loads((here/'parameters/keep-material-shoulder/checks.json').read_bytes())
    for name,ref in refs['strict'].items():assert sha(out/name)==ref,(name,sha(out/name),ref)
    if not a.geometry:return
    cg=out/'cap-geometry.json';sg=out/'shoulder-geometry.json'
    run('refined_cap_geometry','--cap',cap,'--shoulder',prior,'--certificate',r/'cap-proof.json','--out',cg)
    run('pad_refined_support','--tensor',lower,'--out',out/'pad.json')
    subprocess.run([sys.executable,s/'tensor_interval_geometry.py','--data',out/'pad.npz','--include-center','--angular-quadrant','640','--batch','8','--curvature','3.33','--support','.3','--diameter','2.997','--witness','0','--out',sg],env=env,check=True)
    run('material_shoulder_family','--shoulder',lower,'--cap',cap,'--shoulder-metric',out/'proof-814.json','--cap-metric',r/'cap-spectrum.json','--shoulder-geometry',sg,'--cap-geometry',cg,'--padded',out/'pad.npz','--fixed-shoulder',par/'keep-shoulder/summary.json','--physical',phys,'--phase',par/'keep-closed-band/material-phase.json','--out',out/'family.json')
    geo=json.loads(sg.read_bytes());geo.pop('seconds');fam=json.loads((out/'family.json').read_bytes())
    assert fam['sources']['shoulder_geometry']==sha(sg);del fam['sources']['shoulder_geometry']
    assert sha(cg)==refs['cap_geometry'] and normalized(geo)==refs['geometry_except_elapsed'] and normalized(fam)==refs['family_except_elapsed_geometry_receipt']
if __name__=='__main__':main()
