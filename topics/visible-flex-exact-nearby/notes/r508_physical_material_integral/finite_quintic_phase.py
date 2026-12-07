"""Enclose the scalar-only, finite q_m-c_* change of the signed phase at both poles."""
import json,sys,math
from pathlib import Path
import numpy as np
from broad_root_field import observe
from r508_material_scalar import Ball,Scalar,AngleField,digest
def z(k,a):
    n=21
    if k==0:return (9.246e-11 if a==0 else 4.201e-12*n**(a-1))
    return [None,3.533e-11,3.021e-9,.000141,1.9381,10081.][k]*n**a
def each(af,side,row):
    root=Ball.endpoints(*row['root'])
    i=int(np.searchsorted(af.Z.times,root.c)-1); L=1.99e-5
    l=L-4e-15;h=L+4e-15
    def background(k,a):
        from r508_material_inner import J
        return J(*[Ball(0.,z(k+j,a)/math.factorial(j)) for j in range(3)])
    def get(l,r):return observe(af,i,side,row,l,r,background=background)[0]
    aa=np.max([get(max(0.,np.nextafter(j*2e-5/16,-np.inf)),np.nextafter((j+1)*2e-5/16,np.inf)) for j in range(16)],axis=0)
    ar=get(0,0)
    five=[(0,0),(0,1),(0,2),(1,0),(1,1)]
    def prod(b,j):
        return sum(math.comb(j,i)*b[k,i]*z(t+j-i,a) for k,(t,a) in enumerate(five) for i in range(j+1))
    def single(b,j):return sum(math.comb(j,i)*b[5,i]*z(2+j-i,0) for i in range(j+1))
    val=(2*prod(ar,0)/(3*l**1.5)+2*(prod(ar,1)+single(ar,0))/math.sqrt(l)+8*math.sqrt(h)*prod(aa,2)/3+4*math.sqrt(h)*single(aa,1))/9.424777960769375
    return val*(1+2e-10)+1e-12
folder,base=map(Path,sys.argv[1:])
assert digest(folder/'roots.json')=='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418'
rows=json.loads((folder/'roots.json').read_text())
af=AngleField(Scalar(base/'meta.json',base/'jets.bin'),512,arcs=True)
print(json.dumps({'angles':512,'rootCells':16,'actualFiniteFieldChangeAtEndpoint':[each(af,i,r) for i,r in enumerate(rows)]}))
