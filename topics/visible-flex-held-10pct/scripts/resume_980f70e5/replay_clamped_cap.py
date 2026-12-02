"""Reconstruct both cap refinements from their clamped scalar field controls and verify both strict decreases."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
import numpy as np

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('arc','arc-proof','shoulder','core','core-base','field','geometry','out'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--build-only',action='store_true')
    a=p.parse_args();here=Path(__file__).resolve().parent;s=a.scripts.resolve()
    a.out.mkdir(parents=True,exist_ok=True)
    dirs=[here,s/'resume_980f70e5',s,s/'resume_a1252693/geometry',s/'resume_a1252693/twofold',s/'resume_605683e0/regular_prefix',s/'resume_closed']
    env={**os.environ,'PYTHONPATH':os.pathsep.join(str(x) for x in dirs)+os.pathsep+os.environ.get('PYTHONPATH',''),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(n,*args):
        src=next(d/(n+'.py') for d in dirs if (d/(n+'.py')).is_file())
        subprocess.run([sys.executable,str(src),*map(str,args)],check=True,env=env)
    controls=read(here/'parameters/keep-clamped-cap/controls.json')
    original=a.arc;proofs=[];oldpoint=[]
    for name,radius,ang,goal in [('l1','.19781069517183','21/64','6.2e-8'),('min1','.29363359158195','1/2','3.85e-8')]:
        batch=a.out/name;batch.mkdir(exist_ok=True)
        ctl=controls[name];assert sha(original)==ctl['prior']
        par=batch/'step.npz';raw=batch/'cap.npz';payload=lambda v:np.array([float.fromhex(s) for s in v],dtype='f8')
        np.savez_compressed(par,cap=ctl['prior'],coeff=np.stack([payload(v) for v in ctl['coeff']]),knots=payload(ctl['knots']),components=ctl['components'],frequencies=ctl['frequencies'])
        run('install_clamped_cap','--cap',original,'--correction',par,'--out',raw.with_suffix('.json'))
        assert sha(raw)==ctl['output']
        if not a.build_only:
            witness=batch/'predecessor-point.json';cert=batch/'cert.json'
            run('cap_point_gram','--cap',original,'--field',a.field,'--geometry',a.geometry,'--radius',radius,'--angle-pi',ang,'--out',witness)
            run('clamped_cap_spectrum','--arc',a.arc,'--cap',raw,'--shoulder',a.shoulder,'--field',a.field,'--geometry',a.geometry,'--proof',a.arc_proof,'--core',a.core,'--core-base',a.core_base,'--goal',goal,'--quarter',384,'--depth',4 if name=='l1' else 5,'--out',cert)
            lo=read(witness)['spectral_norm'][0];hi=read(cert)['whole_continuous_cap_metric']
            assert hi<lo
            proofs.append(hi);oldpoint.append(lo)
        original=raw
    if proofs:
        run('refined_cap_geometry','--cap',original,'--certificate',a.out/'min1/cert.json','--shoulder',a.shoulder,'--quarter',384,'--levels',1,'--out',a.out/'min1/shape.json')
        shape=read(a.out/'min1/shape.json');assert shape['positive'] and shape['shape_bounds']['K']==3.2
        result=dict(source=sha(Path(__file__)),controls=sha(here/'parameters/keep-clamped-cap/controls.json'),cap=sha(original),successive_upper=proofs,previous_point_lower=oldpoint)
        (a.out/'comparison.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
