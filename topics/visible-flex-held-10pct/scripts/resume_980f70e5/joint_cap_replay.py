"""Replay the physical outer-cap peak diagnostic and coupled Taylor-port/Cartesian proposals from an already restored R225 cap."""
import argparse,json,os,sys,subprocess,hashlib
from pathlib import Path
import numpy as np

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','prior-certificate','field','geometry','port','raw','terminal','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--lambda-ratio',default='841/1000');p.add_argument('--axis-four',default='0');p.add_argument('--axis-six',default='0')
    p.add_argument('--levels',type=int,default=2);p.add_argument('--radial',type=int,default=55);p.add_argument('--modes',type=int,default=22);p.add_argument('--angles',type=int,default=1024)
    p.add_argument('--fit-iterations',type=int,default=70);p.add_argument('--quarter',type=int,default=768);p.add_argument('--diagnose-only',action='store_true');a=p.parse_args()
    assert sha(a.cap)=='c88cf17ea4ed8f30e18897ef12ff019a477540ea51f8662751070be820aa7e2c' and sha(a.prior_certificate)=='93fb2e80f2ed677f1e39f644d7a4c49fa2d8d15c26eb0dc1424f7221daee8f34'
    assert sha(a.field)=='7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c' and sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    assert sha(a.port)=='39ad94f66a536f81de0d9385b7947690ac304260001d917863f9ac7a6e4bf03c' and sha(a.raw)=='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7'
    h=Path(__file__).resolve().parent;s=a.scripts.resolve();dirs=[h,s/'resume_980f70e5',s/'resume_a1252693/geometry',s/'resume_a1252693/twofold',s/'resume_a1252693/tail',s/'resume_605683e0/regular_prefix',s/'resume_closed',s]
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,dirs))+os.pathsep+os.environ.get('PYTHONPATH',''),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(name,*argv,required=True):
        src=next(d/(name+'.py') for d in dirs if (d/(name+'.py')).is_file())
        return subprocess.run([sys.executable,str(src),*map(str,argv)],env=env,check=required).returncode
    def peek(cap,out,*more,sub=6):
        run('cap_peak_modes','--cap',cap,'--geometry',a.geometry,'--field',a.field,'--sub',sub,'--angles',a.angles,'--out',out,*more)
        data=json.loads(out.read_bytes());return max(data['bands'],key=lambda p:p['sampled_peak'])
    a.out.mkdir(exist_ok=True,parents=True);prior=peek(a.cap,a.out/'prior-peaks.json','--cert',a.prior_certificate,sub=8)
    if a.diagnose_only:return
    # The old point checker does not include the R224 final analytic smooth correction.
    # Choose the greatest detailed sample strictly below its support start.
    cert=json.loads((a.out/'prior-peaks.json').read_bytes())
    oldpoint=max((v for v in cert['bands'] if v['radius']<float(1324869636208885/4503599627370496)),key=lambda v:v['sampled_peak'])
    run('cap_point_gram','--cap',a.cap,'--field',a.field,'--geometry',a.geometry,'--radius',format(oldpoint['radius'],'.17g'),'--angle-pi',format(oldpoint['theta_over_pi'],'.17g'),'--out',a.out/'prior-point.json')
    oldlower=json.loads((a.out/'prior-point.json').read_bytes())['spectral_norm'][0]
    inner=a.out/'initial-inner.json';run('macro_axis_port','--lambda-ratio',a.lambda_ratio,'--parameter','2:'+a.axis_four,'--parameter','3:'+a.axis_six,'--out',inner)
    assert json.loads(inner.read_bytes())['marked_cuff_to_edge']<=1e-11
    cdoc=a.out/'initial-cap.json';run('attach_macro_port','--cap',a.cap,'--inner',inner,'--out',cdoc)
    cap=cdoc.with_suffix('.npz');best=peek(cap,a.out/'initial-peaks.json')['sampled_peak'];history=[]
    for level in range(a.levels):
        stem=a.out/('iteration-%02d'%level);stem.mkdir(exist_ok=True)
        grid=stem/'fit-grid.json';run('physical_cap_grid','--cap',cap,'--geometry',a.geometry,'--field',a.field,'--quarter',96,'--sub',4,'--out',grid)
        step=stem/'proposal.json';run('joint_frame_step','--cap',cap,'--grid',grid.with_suffix('.npz'),'--inner',inner,
            '--radial',a.radial+10*level,'--modes',a.modes+2*level,'--rsub',4,'--iterations',a.fit_iterations,'--out',step)
        if not step.exists():break
        solved=[]
        for frac in (1.,.5,.25,.125,.0625):
            case=stem/('trial-'+str(frac));case.mkdir(exist_ok=True);dst=case/'cap.json'
            code=run('install_joint_frame','--cap',cap,'--correction',step.with_suffix('.npz'),'--inner',inner,'--fraction',frac,'--out',dst,required=False)
            if code and code!=75:raise RuntimeError('Trial installation failed with status '+str(code))
            if code==75:
                history.append(dict(level=level,fraction=frac,installed=False));continue
            child=dst.with_suffix('.npz');ci=case/'cap-inner.json';peak=peek(child,case/'peaks.json')['sampled_peak'];history.append(dict(level=level,fraction=frac,inner=sha(ci),cap=sha(child),sample=peak))
            if peak<best:solved.append((peak,child,ci))
        if not solved:break
        best,cap,inner=min(solved,key=lambda v:v[0]);proof=stem/'global-spectral.json'
        run('joined_cap_spectrum','--cap',cap,'--inner',inner,'--port',a.port,'--raw',a.raw,'--terminal',a.terminal,'--field',a.field,'--geometry',a.geometry,
            '--quarter',a.quarter,'--goal',min(.95*oldlower,1.15*best),'--depth',5,'--out',proof)
        full=json.loads(proof.read_bytes())['whole_continuous_cap_metric'];history.append(dict(level=level,certified=full,certificate=sha(proof),old_point_lower=oldlower,strict_from_R225=full<oldlower))
        (a.out/'history.json').write_text(json.dumps(history,indent=2)+'\n')
    (a.out/'history.json').write_text(json.dumps(history,indent=2)+'\n')
if __name__=='__main__':main()
