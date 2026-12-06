"""Apply the previously checked generic radial residual form to the new positive metric source."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np
here=Path(__file__).parent
spec=importlib.util.spec_from_file_location('locked_validator',here/'2026-12-07-e68bc6c3-R487-locked-metric-response-validation.py')
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
class PositiveSelection:
    """The common validator asks for one selected response, identified explicitly here."""
    def __init__(self,path,index):
        self.path=path;self.index=index
    def __truediv__(self,key):
        if key!='phase-response-m%d-lambda.bin'%self.index:raise ValueError('unexpected validator file')
        return self.path/('phase-response-m%d-nu.bin'%self.index)
dest=Path(sys.argv[1]);head=json.loads((dest/'directional-head.json').read_text())
clock=np.array(json.loads((dest/'ritz-clock.json').read_text()))
if clock.shape[1]!=19:raise ValueError('positive shape and amplitude columns required')
data=np.memmap(dest/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clock),8,15,4)
for m in (3,7):
    selection=PositiveSelection(dest,m);name='phase-response-m%d-nu.bin'%m
    z=v.certify(m,selection,clock,data,head)
    z['sourceControl']='positive_only_nu';z['selectedFile']=name
    z['selectedSha256']=hashlib.sha256((dest/name).read_bytes()).hexdigest()
    print('POSITIVE_LOCKED_RESPONSE '+json.dumps(z,separators=(',',':')),flush=True)
