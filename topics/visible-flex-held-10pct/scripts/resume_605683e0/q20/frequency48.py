"""Solve the original q20 full-depth M48/512 tail from an audited exact .06375 M24/384 or M32/384 parent."""
import argparse,math,re
from pathlib import Path
from frequency_refine import OLD_SCALE,PACKET_SHA,run_frequency
from resume import TERMINAL,digest,read,verified

def parent_packet(source,expected,modes,archive):
    if not re.fullmatch('[0-9a-f]{64}',expected):raise ValueError('Published complete parent SHA required')
    if modes==24 and expected!='e5b57a9e9d18c7da16b4b7a3bbd8b30515b49e619bd39b8a9c5cfb6588f68752':
        raise ValueError('The audited original M24/384 .06375 parent is required')
    files=[p for p in source.rglob('packet-0001.json.gz') if digest(p)==expected]
    if len(files)!=1:raise ValueError('Expected exactly one matching complete first accepted parent in the source artifact')
    path=files[0];obj=read(path);r=obj['response'];cp=r['checkpoint'];params=cp['parameters'];cfg=obj['config']
    _,H=verified(archive);height=[OLD_SCALE*h for h in H]+[0.]*(modes-24)
    assert obj['source_sha256']==PACKET_SHA and r['converged'] and 0<=r['residual']<1e-9
    assert obj['request']==dict(height=height,jacobian=True,audit=True) and cp['cutHeight']==height
    assert params['modes']==cfg['modes']==modes and params['quadrature']==cfg['quadrature']==384
    assert cfg['depth']==params['physicalDepth']==8 and cfg['shootingParts']==params['shootingParts']==16
    assert cfg['steps']==params['steps']==4 and cfg['solveTolerance']==params['solveTolerance']==1e-9
    assert len(cp['states'])==1153 and all(len(z)==2*modes and all(map(math.isfinite,z)) for z in cp['states'])
    assert cp['rawNode']==list(range(0,1153,144)) and cp['rawStates']==[cp['states'][i] for i in cp['rawNode']]
    assert r['minA']>0 and r['minD']>0 and r['residual']==r['history'][-1]['norm']
    assert len(r['heightJetJacobian'])==(3*modes+2)*modes and all(map(math.isfinite,r['heightJetJacobian']))
    assert r['audit'] and all(map(math.isfinite,r['audit'].values()))
    for k in ('height','slope','second'):
        assert len(r['jets'][k])==modes and all(map(math.isfinite,r['jets'][k]))
    assert all(math.isfinite(r['jets'][k]) for k in ('meanSlope','meanSecond'))
    reference=read(archive/TERMINAL)['config']
    grid={'modes','quadrature','shootingParts','steps','maxIterations','traceFile','initialCheckpoint',
          'iterationCheckpointFile','trialStatePrefix','trialDiagnosticFile'}
    assert {k:v for k,v in cfg.items() if k not in grid}=={k:v for k,v in reference.items()if k not in grid}
    return path,r['residual']

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('repo','archive','source','work'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--source-sha',required=True);p.add_argument('--parent-modes',type=int,choices=[24,32],required=True)
    p.add_argument('--native-root',type=Path);p.add_argument('--install-only',action='store_true')
    a=p.parse_args();repo,archive,source,work=map(Path.resolve,(a.repo,a.archive,a.source,a.work))
    if work.is_relative_to(source):raise ValueError('Independent output required')
    src,norm=parent_packet(source,a.source_sha,a.parent_modes,archive)
    run_frequency(repo,archive,src,work,a.native_root,48,a.install_only,source_sha=a.source_sha,
                  source_modes=a.parent_modes,source_norm=norm,quadrature=512)

if __name__=='__main__':main()
