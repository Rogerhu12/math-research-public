"""Registered complete normal-marked physical parent, distinct from its R424 base bands."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def mod(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    out=importlib.util.module_from_spec(spec);spec.loader.exec_module(out);return out

P=mod('3f95_strong_waist_rolled_complete_normal_graph')
KIND='complete-rolled-normal-marked-world-Cartesian'
SOURCES={P.__name__:'3e9f694b820600ef5a94a96d0d2e6fb8f1aa0f672f3ab524e5d1c784a0dd17a1',
         P.N.__name__:'9a1ac8732a893eb9eea568c8e91cc6540ab1ec2400acb44a654e03fbe15ab4fa'}
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class Outer(P.Outer):
    def __init__(self,seed,band):
        super().__init__(seed,band)
        refs={'shoulder_archive':'8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42',
              'band_archive':'9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64',
              'band_coefficients':'93a22f7f141d9c1fcb7696cab2dc2bae150d9bdcdaeccb07a290525c56974d45'}
        if (sha(seed),sha(band),self.field_sha)!=tuple(refs.values()):raise ValueError('different physical background')
        if any(sha(Path(__file__).with_name(k+'.py'))!=v for k,v in SOURCES.items()):raise ValueError('different normal-mark source')
        self.descriptor=dict(parent_kind=KIND,metric='R395-original-angular-mean',rates=['1/5','1/2','2'],
                             sources=SOURCES,**refs)
        self.physical_id=hashlib.sha256(json.dumps(self.descriptor,sort_keys=True,separators=(',',':')).encode('ascii')).hexdigest()

def meshes(parent,directory):
    M=mod('3f95_strong_waist_two_band_meshes')
    directory.mkdir(parents=True,exist_ok=True)
    rows=[]
    # mesh() uses field_sha only for the basename. Keep the separate six-jet
    # physical evaluator and its actual background identities.
    class Renderer:
        field_sha=parent.physical_id
        six=parent.six
    for i in (0,50,100):
        row=M.mesh(Renderer(),directory,np.pi*i/300,i);rows.append(row)
        print(json.dumps(row),flush=True)
    (directory/'mesh-check.json').write_text(json.dumps(dict(physical=parent.physical_id,descriptor=parent.descriptor,meshes=rows),indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed');p.add_argument('field');p.add_argument('--meshes',type=Path)
    o=p.parse_args();parent=Outer(o.seed,o.field)
    print(json.dumps(dict(physical=parent.physical_id,descriptor=parent.descriptor)),flush=True)
    if o.meshes:meshes(parent,o.meshes)
