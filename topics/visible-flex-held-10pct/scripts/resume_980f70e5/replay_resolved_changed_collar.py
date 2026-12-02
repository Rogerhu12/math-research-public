"""Reproduce the R234 physical annulus, resolved finite inner port and exact analytic outer connection."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
import numpy as np
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','scripts','out'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);d=a.out.resolve();s=a.scripts.resolve();here=Path(__file__).resolve().parent;p=s/'resume_980f70e5';raw=p/'parameters/keep-shared-cap/raw-100.json';controls=p/'parameters/null-original-returns/keep/annulus-final.json'
    assert sha(a.field)=='7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c' and sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    dirs=[here,p,s/'resume_a1252693/geometry',s/'resume_a1252693/twofold',s/'resume_a1252693/tail',s/'resume_605683e0/regular_prefix',s/'resume_closed',s]
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,dirs))+os.pathsep+os.environ.get('PYTHONPATH',''),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(name,*args):
        script=next(q/(name+'.py') for q in dirs if (q/(name+'.py')).is_file())
        subprocess.run([sys.executable,str(script),*map(str,args)],check=True,env=env)
    run('raw100_spatial_port','--raw',raw,'--geometry',controls,'--levels','448:3072:960','--output-modes','600','--out',d/'six.json')
    run('raw100_finite_inner_rim','--integration',d/'six.npz','--geometry',controls,'--out',d/'inner.json')
    run('raw100_collar_samples','--raw',raw,'--geometry',controls,'--out',d/'collar.json')
    for name,expected in [('six','6f2a6e9f00891bfc90b30e3e3cc21074bf821020edd1175c165ce8fb116e285e'),('inner','476b3ca3ebcbaaff947079e6598c451cd9dfc84f93b20f2210d0c15b854c5d4f'),('collar','ae080e27d89da929117ce8445c86b3aa4a199b7b1e21cc4336071548113dce64')]:
        assert sha(d/(name+'.npz'))==expected,(name,sha(d/(name+'.npz')))
    run('resolved_collar_spectrum','--cap',d/'collar.npz','--field',a.field,'--geometry',a.geometry,'--inner',d/'inner.npz','--quarter',128,'--goal','8e-12','--depth',2,'--out',d/'gram.json')
    with np.load(d/'collar.npz') as z:np.savez_compressed(d/'outer.npz',odd=z['odd'],even=z['even'],jets=z['jets'][:,:,-1],radius=z['knots'][-1],slope=float.fromhex(json.loads(raw.read_bytes())['W_hex']))
    (d/'outer.json').write_text(json.dumps(dict(array=sha(d/'outer.npz'),raw=sha(raw),collar=sha(d/'collar.npz')),indent=2)+'\n')
    assert sha(d/'outer.npz')=='32291fdeb2195ca0bf7309a9b1f2812a6619bdafd83d38bf71c4903bcdeeb9c0'
    run('wiener_port','--raw',raw,'--port',d/'outer.npz','--out',d/'wiener.json','--order',550)
    run('close_changed_collar','--collar',d/'collar.npz','--outer',d/'outer.npz','--gram',d/'gram.json','--wiener',d/'wiener.json','--out',d/'result.json')
    final=json.loads((d/'result.json').read_bytes())
    assert final['full_collar_spectral_Gram']<=1.821925e-12 and final['curvature']<.362 and final['origin_support']>1.1449 and final['angle_numerator_over_r_lower']>.2789
    print(final)
if __name__=='__main__':main()
