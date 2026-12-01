"""Vary only the original cut differentiation step on genuine archived radial-integration roots and all-node tangent graphs."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import numpy as np

from q151_core_hull import read,sha
from q151_cut_refine_channels import describe,rational


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work',required=True,type=Path)
    p.add_argument('--levels',required=True,nargs='+',type=Path)
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();w=a.work.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    ns=w/'native';core=ns/'scripts/950f-tail-stage-core.mjs';worker=ns/'scripts/950f-tail-stage-port-v3.mjs'
    enrolled=ns/'scripts/q151-verified-cut.mjs'
    assert enrolled.is_file() and read(w/'runtime.json')['steps']==128
    verified=enrolled.read_text();token="const sol=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));"
    assert verified.count(token)==1
    prefix=verified.split(token)[0]
    assert prefix.count('function heightJetJacobian(')==1 and 'function heightJetJacobian(sol,{differenceStep=1e-4}={})' in prefix
    assert prefix.startswith(worker.read_text().split('let last=null,call=0',1)[0])
    body=core.read_text();i=body.index(' function heightJetJacobian(');j=body.index(' function audit(',i)
    original=body[i:j].replace('tangentGraphAtCut(sol)','Float64Array.from(sol.graph)').replace('cutJets(plus)','dn.cutJets(plus)').replace('cutJets(minus)','dn.cutJets(minus)').replace('r=profile(1).r','r=zero.radius')
    assert prefix.endswith(original+'\n') or prefix.endswith(original)
    driver=ns/'scripts/q151-cut-step-sensitivity.mjs'
    driver.write_text(prefix+"""
const jobs=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
for(const job of jobs) {
 const sol=JSON.parse(fs.readFileSync(job.source,'utf8'));
 if(sol.states.length!==dn.tail.cells.length+1 || sol.states[0].length!==2*M || sol.graph.length!==M*M) throw Error('Invalid genuine state dimensions');
 const jets=dn.cutJets(Float64Array.from(sol.states[0]));
 const response=job.steps.map(differenceStep=>heightJetJacobian(sol,{differenceStep}));
 fs.writeFileSync(job.output,JSON.stringify({jets,response}));
}
""")
    ds=[2.5e-5,5e-5,1e-4,2e-4,4e-4];jobs=[];trusted=[];bindings=[]
    field=read(w/'binding.json')['annulus_sha256'];metric=read(w/'binding.json')['annulus_geometry']
    for level in a.levels:
        level=level.resolve();cfg=read(level/'portable-native/runtime.json');root=level/'root/verified-state.npz'
        binding=read(level/'portable-native/binding.json');b=level/'independent-cut';record=read(b/'return.json')
        assert (field,metric)==(record['field'],record['metric'])==(binding['annulus_sha256'],binding['annulus_geometry'])
        assert record['saved_root']==sha(root) and sha(b/'boundary.npz')==record['boundary_sha256']
        jets=level/'jets/jets.json';assert sha(jets)==record['bound_native_J'] and record['verified_nonlinear_deep']
        source=level/'jets/state.json';saved=read(source);J=read(jets)
        with np.load(root) as z:
            for k,n in [('states','states'),('graph','graph')]:
                v=np.asarray(saved[k],dtype='<f8').ravel()
                assert np.array_equal(v,np.asarray(z[n],dtype='<f8').ravel())  # JSON serialization may merge signed zeros.
        assert J['J']['differenceStep']==1e-4
        n=cfg['steps'];jobs.append(dict(source=str(source),output=str(out/f'original-cut-rk{n}.json'),steps=ds))
        trusted.append(J);bindings.append(dict(steps=n,root=sha(root),bound_original_jet=sha(jets),state_and_graph=sha(source),cut=sha(b/'boundary.npz')))
    assert [t['steps'] for t in bindings]==[64,128]
    manifest=ns/'native-manifest.json'; ref=ns/'repro/source-root'
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(ref),CLOSING_TAIL_CACHE=str(ref/'topics/large-amplitude-twist-flex/scripts'),M3_FULL_GRAPH=str(w/'graph.json'),M3_FULL_GRAPH_SHA256=sha(w/'graph.json'),VISIBLE_FLEX_NATIVE_MANIFEST=str(manifest),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=sha(manifest),VISIBLE_FLEX_NATIVE_RUN_DIR=str(out/'unused-native'))
    for name in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(name,None)
    plan=out/'jobs.json';plan.write_text(json.dumps(jobs)+'\n')
    subprocess.run(['node','--max-old-space-size=400','--max-semi-space-size=4',driver,w/'runtime.json',plan],env=env,check=True)
    evaluated=[];within=[];reproductions=[]
    for job,J,bind in zip(jobs,trusted,bindings,strict=True):
        ev=read(Path(job['output']));mats=[]
        for step,z in zip(ds,ev['response'],strict=True):
            assert z['differenceStep']==step and z['rows']==J['J']['rows'] and z['columns']==J['J']['columns'] and z['graph']==J['J']['graph']
            mats.append(rational(np.asarray(z['matrix'],float).reshape(98,32)))
        direct=rational(np.asarray(J['J']['matrix'],float).reshape(98,32))
        reproductions.append(dict(steps=bind['steps'],all_exact_same_unperturbed_cut=(ev['jets']==J['jets']),
                                  max_default_difference_from_archived=describe(mats[2]-direct)))
        within.append([dict(difference_step=ds[k],difference_from_default=describe(mat-mats[2])) for k,mat in enumerate(mats)])
        evaluated.append(mats);bind['sweep']=sha(Path(job['output']))
    physics=[]
    for k,delta in enumerate(ds):
        change=evaluated[1][k]-evaluated[0][k]
        q=describe(change[:32]);q['output_frequency']=2*(1+q['index'][0]);q['input_frequency']=2*(1+q['index'][1])
        physics.append(dict(difference_step=delta,all_raw=describe(change),slope=q,
                            second=describe(change[32:64]),mean_slope=describe(change[64:65]),mean_second=describe(change[65:66])))
    exact=all(t['all_exact_same_unperturbed_cut'] and t['max_default_difference_from_archived']['max_exact']=='0' for t in reproductions)
    rec=dict(field=field,metric=metric,sources=bindings,registered_original_cut_reproduced_exactly=exact,
             comparisons_with_saved=reproductions,within_each_level=within,across_rk64_and_rk128=physics,
             factory=sha(manifest),native_core=sha(core),native_port=sha(worker),enrolled_cut_driver=sha(enrolled),diagnostic_driver=sha(driver),
             scope='Perturbations vary only the finite-difference parameter in the original physical-cut Jacobian on each verified root and graph. Cross-grid comparisons against the archived responses require exact default-step reproduction above. This diagnostic does not certify the analytic derivative or change any stored scientific response.')
    (out/'sensitivity.json').write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n')
    print('ORIGINAL CUT STEP SENSITIVITY',json.dumps({'exact_archived_defaults':exact,'comparisons':physics}),flush=True)


if __name__=='__main__':main()
