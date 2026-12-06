"""Retain both endpoint donors and use a positive one-sided common-chart convolution on each C1 seam."""
from pathlib import Path
import sys,json
import numpy as np
from implicit import PhysicalGraph
from sew import smooth
from ribbon import forms
class ConvolvedLobe(PhysicalGraph):
    def __init__(self,c,ratio=2**-18):
        super().__init__(c);self.tail=.47*self.near;self.delta=self.tail*ratio
        self.bx,self.bw=np.polynomial.legendre.leggauss(8)
    def local(self,i,x,u):
        W=self.tail[i];flag=x<W
        result=self.mapped(i,x,u)
        if not np.any(flag):return result
        s=x[flag];a=u[flag];L=self.extend(i,s,a);v=(s/W-.12)/.88
        eps=self.delta[i];d=eps*(1-smooth(v));ds=-eps*smooth(v,1)/(.88*W);dss=-eps*smooth(v,2)/(.88*W)**2
        endpoint=np.ones_like(s);target=s<d;endpoint[target]=s[target]/d[target]
        # K=30t^2(1-t)^2 has integral one. The moving active integration limit
        # contributes no first/second jet because the two actual first traces agree.
        Y=L.copy()
        for xi,gauss in zip(self.bx,self.bw):
            t=endpoint*(1+xi)/2;weight=(gauss/2)*endpoint*30*t*t*(1-t)**2
            z=np.maximum(s-t*d,0.);delta=self.mapped(i,z,a)-self.extend(i,z,a)
            p=1-t*ds;pp=-t*dss
            Y[:,0]+=weight[:,None]*delta[:,0]
            Y[:,1]+=(weight*p)[:,None]*delta[:,1]
            Y[:,2]+=weight[:,None]*delta[:,2]
            Y[:,3]+=weight[:,None]*(p[:,None]**2*delta[:,3]+pp[:,None]*delta[:,1])
            Y[:,4]+=(weight*p)[:,None]*delta[:,4]
            Y[:,5]+=weight[:,None]*delta[:,5]
        result[flag]=Y
        return result
def audit(m,i,u,detail=False):
    W=m.tail[i];d=m.delta[i]
    x=np.unique(np.r_[d*np.array([0,.03,.16,.38,.61,.86,.99,1.,1.071,1.82]),W*np.array([.009,.11,.123,.155,.23,.32,.413,.532,.68,.79,.89,1.]),
           m.near[i]*np.array([1.29,2.38,3.3]),m.hr[i]*np.array([.31,.613,1]),.01536])
    xx,uu=np.meshgrid(x,u,indexing='ij');s=xx.ravel();a=uu.ravel()
    Y=m.local(i,s,a);R=m.mapped(i,s,a)
    _,N,area,k,_=forms(Y);_,Nr,_,kr,_=forms(R);j=np.unravel_index(abs(k).argmax(),k.shape)[0]
    row=dict(piece=i,width=float(W),ratio=float(d/W),peak=float(abs(k).max()),min_area=float(area.min()),original_peak=float(abs(kr).max()),
       maximum_displacement=float(np.linalg.norm(Y[:,0]-R[:,0],axis=1).max()),maximum_normal_difference=float(np.linalg.norm(N-Nr,axis=1).max()),
       peak_coordinates=[float(s[j]),float(a[j])],transverse=m.smallest_transverse,implicit_residual=m.worst_residual)
    return row,dict(x=s,u=a,jets=Y,reference=R)
def main(config,out):
    out.mkdir(exist_ok=True,parents=True);m=ConvolvedLobe(json.loads(config.read_text()));rows=[]
    for i in (4,1,3,2,5):
        for j,(n,shift) in enumerate(((109,.183),(223,.637))):
            u=np.unique(np.r_[2*np.pi*(np.arange(n)+shift)/n,5.311091823053639,1.608612881353996,4.779566213949302,3.1353681896406247])
            row,arr=audit(m,i,u);rows.append(row);print('COMMON_CHART_POSITIVE_AVERAGE',j,json.dumps(row),flush=True)
            np.savez_compressed(out/f'common-chart-collared-world-piece-{i}-{j}.npz',**arr)
            (out/'ten-independent-physical-seam-reads.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
