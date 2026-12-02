"""Replay the finite common-rim annulus and its two physical Fourier resolutions."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('arc','shoulder','proof','field','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args()
    here=Path(__file__).resolve().parent;s=a.scripts.resolve();a.out.mkdir(parents=True,exist_ok=True)
    dirs=[here,s/'resume_980f70e5',s,s/'resume_a1252693/geometry',s/'resume_a1252693/twofold',s/'resume_605683e0/regular_prefix',s/'resume_closed']
    env={**os.environ,'PYTHONPATH':os.pathsep.join(str(x) for x in dirs)+os.pathsep+os.environ.get('PYTHONPATH',''),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(n,*args):
        src=next((d/(n+'.py') for d in dirs if (d/(n+'.py')).is_file()),None)
        if src is None:
            for d in os.environ.get('PYTHONPATH','').split(os.pathsep):
                f=Path(d)/(n+'.py')
                if f.is_file():src=f;break
        if src is None:raise FileNotFoundError(n)
        subprocess.run([sys.executable,str(src),*map(str,args)],check=True,env=env)
    flow=a.out/'flow.npz'
    run('wide_rim_cauchy','--cap',a.arc,'--field',a.field,'--geometry',a.geometry,'--out',flow.with_suffix('.json'),'--inner',.256,'--modes',144,'--angles',896,'--lab',194)
    data={}
    for lab,rad in ((88,1),(194,1),(194,2)):
        level=a.out/f'{lab}-{rad}';level.mkdir(exist_ok=True);cap=level/'cap.npz'
        run('realize_gauss_annulus','--arc',a.arc,'--flow',flow,'--out',cap.with_suffix('.json'),'--lab',lab,'--radial',rad)
        if lab==88:
            wit=level/'predecessor-point.json';run('cap_point_gram','--cap',cap,'--field',a.field,'--geometry',a.geometry,'--radius','.28208333333333324','--angle-pi','27123/13600','--out',wit)
            data['old_lower']=read(wit)['spectral_norm'][0]
        else:
            cert=level/'cert.json';run('cauchy_band_spectrum','--arc',a.arc,'--cap',cap,'--shoulder',a.shoulder,'--field',a.field,'--geometry',a.geometry,'--proof',a.proof,'--out',cert,'--start',.256,'--goal',9.9e-12,'--quarter',512,'--depth',4)
            data[f'wide_{rad}_upper']=read(cert)['complete_angular_band_Gram']
    assert max(data['wide_1_upper'],data['wide_2_upper'])<1e-11<data['old_lower']
    (a.out/'comparison.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
