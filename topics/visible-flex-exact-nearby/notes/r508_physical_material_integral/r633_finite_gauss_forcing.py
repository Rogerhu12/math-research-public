"""Seven original interior Gauss loads on the unchanged physical coefficient matrices."""
import argparse,gzip,hashlib,json
from pathlib import Path
import numpy as np
import r633_physical_hessian_multipliers as op
from r633_full_critical_source import GEOMETRY,verified
from r633_wiener_radial_products import bank_prices
from r633_original_material_moment_data import LD,UP,SM

GROUPS={15:(1231,1232),18:tuple(range(1550,1555))}
SOURCE='9b8fcecf90c59eb1f0a7dcb08b0b52f3379ebee9c7438a770084da41e3de02b5'

def run(root,previous,leaf):
    raw=previous.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SOURCE:raise ValueError('incorrect original signed-source rows')
    source={r['cell']:r for r in json.loads(raw)}
    if len(source)!=1480:raise ValueError('incomplete set of original rows')
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    output=[]
    for i in GROUPS[leaf]:
        row=geo['rows'][i];g=row['G']; ends=np.asarray(geo['nodes'][i:i+2])
        if g['shell'] or row['split'][3]!=0 or ends[0]<=geo['nodes'][0]+2**-16 or ends[1]>=geo['nodes'][-1]-2**-16:
            raise ValueError('the finite Gauss cancellation requires a genuine interior polynomial')
        prior=source[i]; inputs=np.asarray(prior['radialInput'],dtype=float)
        if inputs.shape!=(2,6) or not np.isfinite(inputs).all() or np.any(inputs<=0):raise ValueError('invalid original prices')
        amin=float(bank_prices(root,ends,g)[0]/UP-SM)
        raw_bank=op.CollarBank(root/'16212781065',*ends)
        hss,rem=map(LD,row['split'][:2]); j=LD(g['J'])*UP
        modified=inputs.copy()
        # iw_A squared times w_A squared equals one at the very same material point.
        modified[0,4]=float(j*rem*UP+SM)*(1+1e-12)
        modified[0,5]=float((LD(inputs[0,5])+hss)*UP+SM)*(1+1e-12)
        divided=op.price(raw_bank,ends,g,amin,modified)
        best=min(prior['Hss'],*divided)
        output.append(dict(cell=i,old=prior['Hss'],finite=divided.tolist(),
                           hessianOfFiniteField=float(hss*UP),gaussRemainder=float(rem*UP),Hss=float(best),passed=bool(best<.001)))
    return output

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('input',type=Path)
    p.add_argument('section',type=int,choices=GROUPS);p.add_argument('out',type=Path);a=p.parse_args()
    result=run(a.root,a.input,a.section)
    text=json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n'
    a.out.write_text(text);print('SEVEN_FINITE_GAUSS',text,hashlib.sha256(a.out.read_bytes()).hexdigest(),flush=True)
