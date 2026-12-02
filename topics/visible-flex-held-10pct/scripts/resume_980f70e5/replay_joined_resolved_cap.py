"""Reconstruct the fully connected R235 disk from the R225 physical field, R234 collar, and signed scalar controls."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for word in ('prior','field','geometry','collar','rim','resolved','scripts','out'):p.add_argument('--'+word,type=Path,required=True)
    p.add_argument('--controls',type=Path);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    here=Path(__file__).resolve().parent;d=a.out.resolve();S=a.scripts.resolve();P=S/'resume_980f70e5';controls=a.controls or here/'parameters/keep-resolved-cap/e293.json'
    assert sha(a.prior)=='c88cf17ea4ed8f30e18897ef12ff019a477540ea51f8662751070be820aa7e2c' and sha(a.collar)=='ae080e27d89da929117ce8445c86b3aa4a199b7b1e21cc4336071548113dce64'
    assert sha(a.rim)=='476b3ca3ebcbaaff947079e6598c451cd9dfc84f93b20f2210d0c15b854c5d4f' and sha(a.resolved)=='37f4c95f39f160d83f7a35a72c57821e71d0655e5cff1de07024f4aa9e3b3b39'
    assert sha(a.field)=='7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c' and sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    dirs=[here,P,S/'resume_a1252693/geometry',S/'resume_a1252693/twofold',S/'resume_a1252693/tail',S/'resume_605683e0/regular_prefix',S/'resume_closed',S]
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,dirs))+os.pathsep+os.environ.get('PYTHONPATH',''),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(name,*args):
        src=next(q/(name+'.py') for q in dirs if (q/(name+'.py')).is_file())
        subprocess.run([sys.executable,str(src),*map(str,args)],env=env,check=True)
    run('macro_axis_port','--out',d/'inner.json')
    run('attach_macro_port','--cap',a.prior,'--inner',d/'inner.json','--out',d/'middle.json','--snap-gap','1e-12')
    run('attach_resolved_collar','--cap',d/'middle.npz','--collar',a.collar,'--inner-rim',a.rim,'--field',a.field,'--out',d/'initial.json')
    run('materialize_joint_controls','--cap',d/'initial.npz','--inner',d/'inner.json','--controls',controls,'--out',d/'step.npz')
    assert sha(d/'step.npz')=='2309af022fe8129749f65d9b43aca8c419923b44539659ea8a93dd66e4fa676e'
    run('install_joint_frame','--cap',d/'initial.npz','--inner',d/'inner.json','--correction',d/'step.npz','--out',d/'cap.json')
    assert sha(d/'cap.npz')=='e29315392699f6804d4b3ce81cae99bb8deea34852d4dd106758eacc39b40d0b'
    run('joined_resolved_spectrum','--cap',d/'cap.npz','--inner',d/'cap-inner.json','--collar',a.collar,'--resolved',a.resolved,'--field',a.field,'--geometry',a.geometry,'--quarter',384,'--goal','5e-9','--depth',4,'--out',d/'gram.json')
    run('joined_resolved_geometry','--cap',d/'cap.npz','--certificate',d/'gram.json','--collar',a.collar,'--resolved',a.resolved,'--inner',d/'cap-inner.json','--quarter',256,'--levels',1,'--out',d/'shape.json')
    run('cap_point_gram','--cap',a.prior,'--field',a.field,'--geometry',a.geometry,'--radius','.28448685131886664','--angle-pi','.29589203984485246','--out',d/'predecessor.json')
    gram,shape,prev=[json.loads((d/n).read_bytes()) for n in ('gram.json','shape.json','predecessor.json')]
    assert shape['positive'] and shape['shape_bounds']['K']<3.218 and gram['whole_continuous_cap_metric']<.426*prev['spectral_norm'][0]
    print({n:sha(d/n) for n in ('cap.npz','cap-inner.json','gram.json','shape.json','predecessor.json')})
if __name__=='__main__':main()
