"""Run the same true free-port solve on a widened, independently fixed capsule."""
import argparse
import copy
import importlib.util
from pathlib import Path

def module(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

free=module('3f95_short_capsule_free_ports')
Native=free.M.source.UpperShoulder

class WideShoulder(Native):
    length=6/5
    def __init__(self):
        super().__init__()
        self.original=Native()
        self.body=copy.copy(self.original.body)
        self.body.width=self.original.body.width*self.length
    def profile(self,s):
        q,z,qs,zs,qss,zss=self.original.profile(s)
        return self.length*q,.3+self.length*(z-.3),qs,zs,qss/self.length,zss/self.length

class Widened(free.Moving):
    def __init__(self,body,ports,phase,ns,nu,n,m,offset):
        super().__init__(body,ports,phase,ns,nu,n,m,offset)
        for i,a in enumerate((0,1,0,2,1,0)):self.b[i]/=body.length**a
        for a in (1,2):self.H[:,a]/=body.length**a

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=8);ap.add_argument('--m',type=int,default=5)
    ap.add_argument('--steps',type=int,default=10);ap.add_argument('--phases',type=float,nargs='+',default=[.125,.25,.5,.75,1.])
    ap.add_argument('--K',type=float,default=3.505);ap.add_argument('--out',type=Path,required=True)
    opt=ap.parse_args()
    free.M.source.UpperShoulder=WideShoulder;free.Moving=Widened
    free.run(opt)
