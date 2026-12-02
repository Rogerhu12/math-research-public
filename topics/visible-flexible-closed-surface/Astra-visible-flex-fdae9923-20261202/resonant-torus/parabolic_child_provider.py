"""Physical fixed-metric continuation on an explicit parabolic-field parent."""
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline

class ParabolicChild:
    def __init__(self,parent,archive):
        from window_fixed_fit import angular
        self.parent=parent;self.build_angles=angular
        p=Path(archive);raw=np.load(p)
        if p.name=='window-parabolic01-8.npz':
            assert sha256(p.read_bytes()).hexdigest()=='cbd0802bf2d99531a4ae5f222a0a1997ea0cdcd100ef8a1a36451458e1fe1ba1'
            assert sha256(raw['coeff'].astype('<f8').tobytes()).hexdigest()=='ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762'
            assert str(raw['model'])=='n:.88/.966/.015' and int(raw['zero_controls'])==4
        self.desc=raw['desc']
        self.k=int(self.desc[:,0].max()//3)
        z=int(raw['zero_controls'])
        self.sp=BSpline(raw['knots'],np.pad(raw['coeff'],((z,z),(0,0))),5)
        self.cache={}
    def jets(self,y,u):
        u=np.asarray(u);key=u.tobytes()
        if key not in self.cache:
            d,a=self.build_angles(u,self.k);assert np.array_equal(d,self.desc)
            self.cache[key]=a
        a=self.cache[key]
        base=self.parent.jets(y,u);out=[]
        for q,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            out.append(base[q]+np.einsum('yk,ukc->yuc',self.sp(y,nu=i),a[j],optimize=True))
        return tuple(out)
