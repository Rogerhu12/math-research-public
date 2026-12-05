"""Read the exact saved model of the selected moving sphere and enclose both physical endpoints."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from r939_enclose_the_unregistered_diameter_and_the_same_endpoint_spindle_displacements_without_a_prior_normal_tube import certificate

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    prior=json.loads(Path('input/summary.json').read_text())
    which=int(prior['selected']);path=Path('input')/f'movie-{which}.npz'
    rep=dict(parent=cfg['source_run'],selected=which,model_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
             conditional_on_reach=False)
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    q=certificate(np.load(path),**cfg['proof'])
    rep.update(q)
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    print('WHOLE_ENDPOINT_CERTIFICATE',json.dumps(rep),flush=True)

if __name__=='__main__':main()
