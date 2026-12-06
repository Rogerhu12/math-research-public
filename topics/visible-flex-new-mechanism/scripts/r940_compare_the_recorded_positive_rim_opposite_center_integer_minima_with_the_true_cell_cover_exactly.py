"""Recover the already-computed supremum of the shell-cell error and use it.

All pair minima and maximum transport errors come from the archived full run.
No ODE integration, spatial geometry or pair comparisons are repeated.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import sys

def main(zip_path,out):
    path=Path(zip_path)
    digest='77804be6e2a0b228f9333fc220ad0e9d2435db544141d6e51026105acc197199'
    if sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('source evidence hash')
    with ZipFile(path) as folder:
        members=[k for k in folder.namelist() if k.endswith('/opposite-center-results.json') or k=='opposite-center-results.json']
        if len(members)!=1:raise ValueError(members)
        data=json.loads(folder.read(members[0]))
    # The generator accumulated maxima by nextafter toward +infinity.
    # Each coordinate's conversion costs <2 micro-units, so four suffice in Euclidean norm.
    rad=F(399,1000)
    receipt={}
    for key,idx in [('volume',1),('edge',2)]:
        cell=F.from_float(data['cover'][idx])+F(4,1000000)
        integer=data['results'][key]['integer_best']
        if integer*cell.denominator==0:raise ValueError(key)
        step=F(1,1000000)
        margin=F(integer)*step**2-(2*rad+2*cell)**2
        if margin<=0:raise ValueError((key,str(margin)))
        receipt[key]=dict(ordered=data['results'][key]['retained'],integer_squared=integer,
                          radius_error_num=cell.numerator,radius_error_den=cell.denominator,
                          squared_margin_num=margin.numerator,squared_margin_den=margin.denominator)
    print('FULL_OPPOSITE_RADIUS',str(rad),'SOURCE_SHA256',digest,json.dumps(receipt),flush=True)
    Path(out).mkdir(parents=True,exist_ok=True)
    (Path(out)/'final-rational-opposite-center-comparison.json').write_text(json.dumps(receipt,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
