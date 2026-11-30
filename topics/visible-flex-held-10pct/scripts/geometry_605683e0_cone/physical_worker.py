"""Materialize a cone-ended recalibrated metric before any radial quadrature or DN evaluation."""
import argparse, hashlib, json, math
from pathlib import Path

DIGESTS = {
    "closing_recalibrated_tail.mjs":"4a109f26b0e6c9741dfff678c0fe42da4935bfda9c605e55688e97848aef0dd6",
    "closing_weighted_tail.mjs":"740e672edee58cff7a15f89d75e181577dd439c1c62777c57d0d0ab1af32141e",
}
INSERT = """
    // A new physical background. Flatten log(w) across the first half
    // of the outermost segment and keep a genuine conical collar on the rest.
    if(n===0 && j===last){
     const logCut=Math.log(wCut);
     if(x>=.5)g={...g,logw:logCut,dlogwdx:0};
     else {
      const S=smooth(2*x),Sx=2*dsmooth(2*x),diff=logCut-g.logw;
      g={...g,logw:g.logw+S*diff,dlogwdx:(1-S)*g.dlogwdx+Sx*diff};
     }
    }
"""
PREFIX='held10-605683e0-cone-'

def source(directory,name):
    file=directory/name
    if name in DIGESTS:
        assert hashlib.sha256(file.read_bytes()).hexdigest()==DIGESTS[name], name
    return file.read_text()

def unique(text,old,new):
    assert text.count(old)==1, old
    return text.replace(old,new)

def materialize(scripts, base_config, output, radii):
    name='closing_recalibrated_tail.mjs'
    module=source(scripts,name)
    marker='    let chi=1,j0=1;'
    module=unique(module,marker,INSERT+marker)
    module=unique(module,'/cut.drdx+7*wCut/rCut','/cut.drdx')
    (scripts/(PREFIX+'base.mjs')).write_text(module)
    name='closing_weighted_tail.mjs'
    module=source(scripts,name).replace('./closing_recalibrated_tail.mjs','./'+PREFIX+'base.mjs')
    module=unique(module,"constructor:'closing_weighted_tail_v1'","constructor:'cone_605683e0_v1'")
    (scripts/(PREFIX+'weighted.mjs')).write_text(module)
    name='q20-spatial-worker.mjs'
    if (scripts/name).exists():
        module=unique(source(scripts,name),'./closing_weighted_tail.mjs','./'+PREFIX+'weighted.mjs')
        (scripts/(PREFIX+'worker.mjs')).write_text(module)
    output.mkdir(exist_ok=True,parents=True)
    for radius in radii:
        cfg=json.loads(base_config.read_text())
        cfg.update(rCut=radius,width=radius-.05,wCut=math.tan((1.-.2)*math.atan(.08)))
        cfg.pop('initialCheckpoint',None)
        suffix=str(radius).replace('.','p')
        (output/f'config-{suffix}.json').write_text(json.dumps(cfg,indent=2)+'\n')

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--scripts',type=Path,required=True)
    a.add_argument('--base-config',type=Path,required=True)
    a.add_argument('--output',type=Path,required=True)
    a.add_argument('--radii',type=float,nargs='+',default=[.24,.22,.21])
    o=a.parse_args();materialize(o.scripts,o.base_config,o.output,o.radii)
