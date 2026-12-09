"""Compare the byte-retained complex constituents and affine responses of the old 112-phase run with those of the direct one-time evaluator."""
from pathlib import Path
import json
import numpy as np


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    fresh=json.loads((p/'one-active-torus-time-and-mode-with-separate-physical-and-intrinsic-contributions.json').read_text())
    frames=np.load(p/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz')
    rows=[]
    mode=int(fresh['index']);sc=fresh['scale']
    for j,h in enumerate((0.,1/32,.125,.375,1.)):
        a=np.load(p/f'actual-chosen-torus-metric-moments-and-physical-upper-and-lower-{j}.npz')
        w=np.load(p/f'actual-complete-local-torus-world-step-{j}.npz')
        item=next(v for v in fresh['rows'] if v['h']==h)
        P=a['physical'][0,mode];C=a['center'][mode]
        endpoint=w['true_endpoint_returns'][0];dense=frames['physical_returns'][j,0]
        if not np.array_equal(endpoint,dense):raise ArithmeticError('different stored physical returns')
        rows.append(dict(h=h,physical_stored=[P.real,P.imag],intrinsic_stored=[C.real,C.imag],
            intrinsic_difference=abs(C-complex(*item['intrinsic'])),physical_difference=abs(P-complex(*item['physical'])),
            saved_return=endpoint.tolist(),return_difference=max(abs(dense-item['affine_return'])),
            saved_standalone_amplitude=abs(abs(P)-abs(C))/sc,physical_inner_diagnostic=abs(P-w['moments'][0,mode])))
    obj=dict(direct_source_hash=fresh['source_fieldhash'],mode=mode,rows=rows)
    (out/'independent-comparison-of-the-actual-torus-moment-and-both-returned-endpoint-coefficients.json').write_text(json.dumps(obj,indent=2)+'\n')
    print('compare full candidate physical world exponential tensor and true endpoint returns',obj,flush=True)


if __name__=='__main__':main()
