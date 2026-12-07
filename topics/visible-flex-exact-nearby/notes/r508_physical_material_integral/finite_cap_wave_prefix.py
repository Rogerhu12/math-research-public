"""Bind a newly extracted southern two-row wave record to the original full hash."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from material_mobius_wave_design import PolynomialWave,polynomial_probe
class Recorder:
    def __init__(self):
        self.hash=hashlib.sha256()
        self.first=bytearray()
    def mkdir(self,**kwargs):pass
    def __truediv__(self,unused):return self
    def open(self,mode):
        if mode!='wb':raise ValueError(mode)
        return self
    def write(self,data):
        self.hash.update(data)
        rem=2*(1+4*269)*8-len(self.first)
        self.first.extend(data[:max(rem,0)])
    def close(self):pass
def output(path,notes,sections,orders):
    field=PolynomialWave(path,path/'metric6.json',1536,-1.0058324694667465e-11)
    labels=field.label(notes,sections)
    for j in orders:
        row=Recorder()
        spec=polynomial_probe(field,labels,0,j,268,start_panel=len(field.clock)+1,trial_dir=row)
        prefix=np.frombuffer(row.first,dtype='<f8').reshape(2,1+4*269).copy()
        print(json.dumps(dict(order=j,full=row.hash.hexdigest(),firstPair=hashlib.sha256(row.first).hexdigest(),
                              steps=spec['steps'])),flush=True)
        np.save(path/('south-original-head-'+str(j)+'.npy'),prefix)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('notes',type=Path);p.add_argument('sections',type=Path)
    p.add_argument('--orders',nargs='+',type=int,default=[10,13]);a=p.parse_args()
    output(a.data,a.notes,a.sections,a.orders)
