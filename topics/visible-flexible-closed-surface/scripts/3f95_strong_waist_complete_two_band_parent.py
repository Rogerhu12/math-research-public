"""Importable complete R395 physical parent, including the literal 62de or 93a or e7df two-band field."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def load(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

R=load('3f95_strong_waist_complete_rolled_shoulder')
S=load('3f95_short_waist_rolled_two_bands')
FIELDS={'362426ffb723cfa8f65db18897cacc24e3bd86c8c1cbb81e69840980f58ec392':
        '62deb2256445ec3e63295c2f81e90c928b09f4f8e47bab6a0867a1a663af6432',
        '9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64':
        '93a22f7f141d9c1fcb7696cab2dc2bae150d9bdcdaeccb07a290525c56974d45',
        '5e7e9572bdd6327eb559dee0309e916fe4ab1513af03df8b36fb1203dd1fa5b4':
        'e7df5e2c39b8910df612217c53884b8b932ef97e36104eaca88ca6602f37b17a'}
class Outer(R.Outer):
    def __init__(self,shoulder,field):
        super().__init__(shoulder)
        # The exact inverse is odd around the seam because the speed is even.
        # Negative sub-ulp angles can round to 2*pi when reduced modulo 2*pi.
        original_inverse=self.shoulder.roll.xi
        def inverse(angle):
            if angle % (2*np.pi) > 2*np.pi-1e-12:
                return -original_inverse(-float(angle))
            return original_inverse(angle)
        self.shoulder.roll.xi=inverse
        self.field_archive=hashlib.sha256(Path(field).read_bytes()).hexdigest()
        self.field_sha=FIELDS[self.field_archive]
        with np.load(field,allow_pickle=False) as f:
            n=int(f['spans']);ks=f['ks'];c=f['c']
            if str(f['physics'])!=R.EXPECTED or str(f['target'])!=S.TARGET:raise ValueError('wrong ancestor')
            if str(f['radial'])!='clamped-two-bands' or int(f['equator_multiplicity'])!=3:raise ValueError('wrong spline space')
        if not np.array_equal(ks,np.arange(1,len(ks)+1)) or c.dtype!=np.float64:raise ValueError('basis')
        self.bands=S.Bands(self,n,len(ks))
        if hashlib.sha256(c.tobytes()).hexdigest()!=self.field_sha:raise ValueError('coefficient identity')
        self.coeff=c.reshape(self.bands.nr,-1)
    def six(self,j,t,u,theta=0.,mark=True):
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        jets=super().six(j,t,u,theta,mark)
        f=self.bands.factors(j,t)
        harmonic=[S.X.A.J.fs(u-theta,self.bands.ks,k) for k in range(3)]
        ct,st=np.cos(theta),np.sin(theta)
        rot=np.array([[ct,st,0],[-st,ct,0],[0,0,1.]])
        for z,(a,b) in zip(jets,R.ORDERS,strict=True):
            coef=(f[a]@self.coeff).reshape(len(t),self.bands.nu,3)
            z+=np.einsum('rmc,um->ruc',coef,harmonic[b],optimize=True)@rot
        return jets

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('shoulder');p.add_argument('field');o=p.parse_args()
    parent=Outer(o.shoulder,o.field)
    print(json.dumps(dict(archive=parent.field_archive,field=parent.field_sha,**R.checks(parent))),flush=True)
