"""An equilibrated discrete Riesz witness for every signed physical load."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from scipy.linalg import solveh_banded

def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def basis():
    a=[[F(0) for _ in range(7)] for _ in range(7)]
    b=[[F(0) for _ in range(7)] for _ in range(7)]
    a[0][0]=a[1][0]=F(1,2);a[0][1]=F(-1,2);a[1][1]=F(1,2)
    b[0][0]=F(-1);b[1][0]=F(1)
    for k in range(2,7):
        a[k][k]=F(1,2*k-1);a[k][k-2]=-a[k][k];b[k][k-1]=2
    def gram(c):
        return np.array([[float(sum(u*v/F(2*i+1) for i,(u,v) in enumerate(zip(z,t)))) for t in c] for z in c])
    return gram(a),gram(b),np.array(a,float),np.array(b,float)

def run(root):
    src=next(root.rglob('joined-physical-body.npy'));ends=next(root.rglob('joined-physical-cuts.npy'))
    assert digest(src)=='a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff'
    assert digest(ends)=='78d4a5b984a7ddfe68bd3ad0487a10b5e7579b45f0d849c76167a4d6a802ef26'
    node=next(root.rglob('nodes.npy'))
    assert digest(node)=='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
    nodes=np.load(node);h=np.diff(nodes)
    src=np.load(src,mmap_mode='r');ends=np.load(ends)
    count=len(h);nd=6*count+1
    ix=6*np.arange(count)[:,None]+np.array([0,6,1,2,3,4,5])[None,:]
    M,S,V,D=basis()
    norm=np.zeros((355,3));defect=norm.copy();lv=2*np.arange(7)+1
    def join(q):
        y=np.zeros((nd,)+q.shape[2:])
        for k in range(7): y[ix[:,k]]+=q[:,k]
        return y
    for j in range(355):
        omega=1+9*j*j;nu=.5 if j else 1.
        L=(nu*omega*h)[:,None,None]*M+(nu/h)[:,None,None]*S
        absL=(nu*omega*h)[:,None,None]*abs(M)+(nu/h)[:,None,None]*abs(S)
        band=np.zeros((7,nd))
        for a in range(7):
            for b in range(7):
                off=ix[0,a]-ix[0,b]
                if off>=0:band[off,ix[:,b]]+=L[:,a,b]
        source=src[:,:,j,:]
        f=join(source);f[0]+=ends[0,j];f[-1]+=ends[1,j]
        z=solveh_banded(band,f,lower=True,check_finite=True);u=z[ix]
        if not np.all(np.isfinite(u)):raise ArithmeticError('failed to select finite Riesz trial')
        au=abs(u)
        fp=join(np.einsum('ijk,ikp->ijp',L,u))
        size=join(np.einsum('ijk,ikp->ijp',absL,au))+join(abs(source))
        size[0]+=abs(ends[0,j]);size[-1]+=abs(ends[1,j])
        residual=abs(f-fp)+size*3e-13+1e-145
        wt=np.stack([h*omega*nu/56]*2+[4*nu/(h*(2*k-1)) for k in range(2,7)],axis=1)
        W=join(wt)
        defsq=np.sum(residual**2/W[:,None],axis=0)*(1+2e-10)
        def mode(cf):
            val=np.einsum('aq,iap->iqp',cf,u)
            ext=np.einsum('aq,iap->iqp',abs(cf),au)
            return np.sum((abs(val)+ext*2e-13+1e-145)**2/lv[None,:,None],axis=1)
        energy=np.sum(nu*(omega*h[:,None]*mode(V)+mode(D)/h[:,None]),axis=0)*(1+2e-10)
        norm[j]=np.sqrt(energy)*(1+1e-11)+1e-135
        defect[j]=np.sqrt(defsq)*(1+1e-11)+1e-135
    out={}
    for a,b in [(0,354),(0,46),(47,354),(129,354),(257,354),(333,354)]:
        sl=slice(a,b+1)
        out[str(a)+'..'+str(b)]=dict(dual=(np.sqrt(np.sum((norm[sl]+defect[sl])**2,axis=0))*(1+2e-11)).tolist(),
            witnessDefect=(np.sqrt(np.sum(defect[sl]**2,axis=0))*(1+2e-11)).tolist())
    np.save(root/'joined-source-riesz-prices.npy',np.stack((norm,defect)))
    print('R596_SIGNED_P6_DUAL',json.dumps(out),flush=True)

if __name__=='__main__':run(Path(sys.argv[1]))
