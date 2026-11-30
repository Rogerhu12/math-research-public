"""Initialize the real three-shoulder base with the two buffered references; no retired R924 certificate is needed."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
from contextlib import contextmanager
from unittest.mock import patch
import numpy as np
from r938_buffered_first_circle_primitive_and_typed_three_shoulder_observers import (
    Candidate as Previous,World,CENTERS,ID,VERSION,prepare as recompute,save,driver,port,rows,observer,
    EXTENSION,RING_END,L1,L2,DEN,E,profile,first,Target,actual_material as previous_context)


class Candidate(Previous):
    def __init__(self,host,data,method,sign,nr,na,length_nodes,widths,tau,offset):
        from collections import OrderedDict
        from r917_positive_tilted_annulus_family_and_all_shoulder_controls import Candidate as ThreeShoulders
        ThreeShoulders.__init__(self,host,data,method,sign,nr,na,length_nodes)
        if type(self.world.law) is not Target:raise ValueError('the actual buffered fixed target is missing')
        old=self.world;self.world=World.__new__(World);self.world.__dict__.update(vars(old))
        self.world.widths=tuple(map(float,widths));self.world.cache=OrderedDict()
        self.tau=float(tau);self.fitted=None;self.start_pulses=np.asarray(offset,float)
        if self.start_pulses.shape!=(6,) or not np.isfinite(self.start_pulses).all() or np.max(abs(self.start_pulses))>.65:
            raise ValueError('invalid original shoulder offsets')
        self.names=port.LABELS+[v for v in self.names if v[0]!='inner']+CENTERS
        self.endpoint_column=338+len(self.names)
        self.analyzed_reference=data['reference']['two_buffered_bridges']
        self.port_id=[VERSION,self.world.law.law.input,self.port_id,self.world.widths,self.tau,
                      self.start_pulses.tolist(),self.names]



@contextmanager
def actual_material(out):
    with previous_context(out),patch.object(driver,'Candidate',Candidate):yield


def prepare(host):
    from r917_positive_tilted_annulus_family_and_all_shoulder_controls import prepare as original
    path=Path('r938-official-two-buffers.zip')
    if not path.exists():
        # A future expired or unavailable artifact can be reconstructed under the current ledger.
        return recompute(host)
    expected='969091eb631a60b4d64fbb0184c9c347a07560a093c7f3908ca38bd4496b9155'
    if path.stat().st_size!=5553 or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise ValueError('different completed two-buffer material receipt')
    with ZipFile(path) as z:
        names=[n for n in z.namelist() if n.rsplit('/',1)[-1]=='exact-buffered-material-and-two-transport-budgets.json']
        if len(names)!=1:raise ValueError('missing unique full material operand')
        receipt=json.loads(z.read(names[0]))
    data=original(host);target=Target(data['target'])
    for row,b in zip(receipt,target.law.bridges,strict=True):
        if (row['bridge']!=b.which or row['knots']!=list(map(str,b.knots)) or row['A']!=b.A.pack()
            or row['B']!=b.B.pack() or row['left']!=[v.pack() for v in b.left]
            or row['right']!=[v.pack() for v in b.right] or not row['exact_C2_radius']
            or len(row['two_transports'])!=2):
            raise ValueError('official buffered evidence is for different material operands')
    return dict(data,target=target,reference=dict(data['reference'],two_buffered_bridges=receipt,
                 original_two_buffer_run=46349344271,original_whole_artifact_sha256=expected))
