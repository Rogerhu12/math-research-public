"""An all-angle dual bound for the original frozen R497 column."""
import json
from fractions import Fraction as F
from pathlib import Path

def frozen_norm_square():
    doc=json.loads((Path(__file__).parent/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text(),parse_float=F)
    assert doc['keys'][7]=='wmax' and doc['keys'][11]=='Jmax'
    intervals=doc['groups']; total=F(0); guard=F('1.000000000001')
    for left,right,row in zip(intervals,intervals[1:],doc['upper'],strict=False):
        total+=(right-left+F('1e-12'))*(2*row[7]**2*row[11]*guard)**2
    total+=F('5.460000003')*(2*F('.208')**2*F('.156'))**2
    assert total<F('4.329382')**2
    return total

if __name__=='__main__':
    print(float(frozen_norm_square()), 'upper norm 4.329382')
