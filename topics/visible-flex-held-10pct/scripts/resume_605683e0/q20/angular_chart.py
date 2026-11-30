"""Recover the original .06375 field, locate its native minimum and evolve a local angular Cauchy window."""
import argparse,json,os,subprocess,sys
from pathlib import Path
from resume import COUPLING,HERE,WORKER_HASH,digest,matching_node_path,read,write

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('repo','source-field','work'):
        parser.add_argument('--'+name,required=True,type=Path)
    parser.add_argument('--native-root',type=Path)
    parser.add_argument('--verified-location',type=Path)
    parser.add_argument('--radial-halfwidth',type=float,default=.0018)
    parser.add_argument('--radial-nodes',type=int,default=257)
    parser.add_argument('--half-angle',type=float,default=.002)
    a=parser.parse_args();repo,field,work=(v.resolve() for v in (a.repo,a.source_field,a.work))
    if digest(field)!='2a28cb5299c4e237f519ce28578efb36ca94dd3938641a3e8af6065fbe578241':
        raise ValueError('The original accepted .06375 field is required')
    if work.is_relative_to(repo) or a.radial_nodes%8!=1 or a.radial_nodes<65:parser.error('Use a separate output and a grid of 8k+1 nodes')
    s=read(field);cfg=dict(s['config']);old=s['response'];cp=old['checkpoint']
    assert cp['parameters']['modes']==24 and cfg['shootingParts']==16 and cfg['steps']==4 and cfg['quadrature']==384
    assert len(cp['states'])==1153 and all(len(v)==48 for v in cp['states']) and cp['cutHeight']==s['request']['height']
    assert old['converged'] and old['residual']==3.788888681429953e-10 and old['history'][-1]['minA']==.11286740585292701
    for k in ('traceFile','initialCheckpoint','iterationCheckpointFile','trialDiagnosticFile','trialStatePrefix'):cfg.pop(k,None)
    work.mkdir(parents=True,exist_ok=False);write(work/'config.json',cfg)
    recovered=a.native_root.resolve() if a.native_root else work/'recovered'
    if not a.native_root:subprocess.run([sys.executable,COUPLING/'recover_sources.py','--repo',repo,'--output',recovered],check=True)
    src=recovered/'bundle/topics/visible-flexible-closed-surface';scripts=src/'scripts';orig=scripts/'78718-prefix-tail-tangent-fourier-worker.mjs'
    assert digest(orig)==WORKER_HASH
    if a.verified_location:
        if digest(a.verified_location)!='e3c27233cba54789aa280c0f52d3f3b447310b5e9940f3118cdfacce6c99d391':raise ValueError('Different native .06375 replay')
        (work/'location.json').write_bytes(a.verified_location.read_bytes())
    native=orig.read_text();mark='let last=null,call=0,';assert native.count(mark)==1
    core=scripts/'q20-actual-angular-chart.mjs'
    core.write_text(native[:native.index(mark)]+'\nimport {locate,pull} from '+json.dumps((HERE/'angular_field.mjs').as_uri())+';\n'
        +"""const p=JSON.parse(zlib.gunzipSync(fs.readFileSync(process.argv[3]))),out=process.argv[4];
if(!fs.existsSync(out+'/location.json'))await locate(dn.tail,zero,cfg,p,out+'/location.json',fs.writeFileSync);
const c=JSON.parse(fs.readFileSync(out+'/location.json')).geometry.r;
pull(dn.tail,cfg,p,out+'/angular-pull.json',fs.writeFileSync,c,Number(process.argv[5]),Number(process.argv[6]));
""")
    root=src/'repro/source-root'
    env=dict(os.environ,PATH=matching_node_path(work,cp['parameters']),VISIBLE_FLEX_SOURCE_ROOT=str(root),
             CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='linear',OPENBLAS_NUM_THREADS='1')
    subprocess.run(['node',core,work/'config.json',field,work,str(a.radial_halfwidth),str(a.radial_nodes)],env=env,check=True)
    for boundary in ('two-fixed','characteristic'):
        target=work/boundary;target.mkdir()
        (target/'angular-pull.json').symlink_to(work/'angular-pull.json')
        subprocess.run([sys.executable,HERE/'angular_evolve.py','--work',target,'--half-angle',str(a.half_angle),'--boundary',boundary],env=env,check=True)
        subprocess.run([sys.executable,HERE/'angular_edges.py','--work',target],env=env,check=True)

if __name__=='__main__':main()
