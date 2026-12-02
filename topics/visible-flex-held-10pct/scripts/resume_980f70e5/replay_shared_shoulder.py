"""Rebuild the whole finite shoulder on the changed shared rim, starting from the verified R213 finest field."""
import argparse,json,os,subprocess,sys
from pathlib import Path
from replay_material_shoulder import unpack,sha

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('prior','port','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args()
    out=a.out.resolve();out.mkdir(exist_ok=True,parents=True);s=a.scripts.resolve();here=Path(__file__).resolve().parent;par=here/'parameters/keep-shared-shoulder'
    meta=json.loads((par/'series.json').read_bytes())
    env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONPATH':os.pathsep.join(map(str,[here,s/'resume_980f70e5',s,s/'resume_a1252693/geometry',s/'resume_a1252693/twofold',s/'resume_605683e0/regular_prefix',s/'resume_closed']))}
    def run(name,*opts):
        source=here/(name+'.py')
        if not source.exists():source=s/'resume_980f70e5'/source.name
        command=[sys.executable]
        if env.get('HELD10_CANONICAL_MATH')=='1':
            command+=['-m','held10_portable_main']
        subprocess.run([*command,source,*map(str,opts)],env=env,check=True)
    def load(stage):
        f=par/stage['control'];assert sha(f)==stage['control_file']
        return unpack(f,out/f.with_suffix('.npz').name)
    shape=a.prior;assert sha(shape)==meta['original_R213'] and sha(a.port)==meta['finite_port']
    for i,z in enumerate(meta['prior_stages']):
        assert sha(shape)==z['starting'];ctrl=load(z);new=out/('prior-'+str(i)+'.npz')
        if not new.exists() or sha(new)!=z['output']:
            run('install_nested_geometric_step','--shoulder',shape,'--correction',ctrl,'--near-edge',0,'--out',new.with_suffix('.json'))
        assert sha(new)==z['output'];shape=new
    widths=out/'widths.json';widths.write_text(json.dumps(dict(projection=sha(a.port),shoulder=sha(shape),physical_widths=[float.fromhex(x) for x in meta['common_port_widths_hex']]),indent=2)+'\n')
    raw=out/'shared-initial.npz';run('install_shared_shoulder','--shoulder',shape,'--port',a.port,'--widths',widths,'--out',raw.with_suffix('.json'))
    assert sha(raw)==meta['installed'];last=meta['common_control'];assert sha(raw)==last['starting']
    p=out/'fitted.npz';run('install_compact_material','--shoulder',raw,'--control',load(last),'--quarter',224,'--batch',5,'--out',p.with_suffix('.json'))
    assert sha(p)==last['output'];print(sha(p))
if __name__=='__main__':main()
