"""Continue the attained four-jet physical disk using frequency-dependent decay, exact pole-control dependencies and a compact normal curvature change."""
import json,sys,hashlib,math
from pathlib import Path
import numpy as np
from scipy.special import betainc,beta
from r940_build_complete_pole_regular_spatial_disks_with_four_semi_geodesic_jets_on_the_flux_closed_chiral_rim import Field,Port,basis,weights,ang,TAU
class Recovered(Field):
    def __init__(self,port,z,limit):
        C=z['bulk_xyz'].copy();B=C.copy()
        C[1,0]=C[0,0]
        for j in range(1,C.shape[1]):
            k=(j+1)//2;C[0,j]=0.
            if k==1:C[2,j]=3*C[1,j]
            if k>=2:C[1,j]=0.
            if k>=3:C[2,j]=0.
        self.adjust=float(abs(B-C).max());super().__init__(port,z['bulk_knots'],C)
        self.limit=limit;self.L=float(z['L']);self.orig=z['widths'];t=TAU*np.arange(4096)/4096
        h,_,_=port.physical(t);D=[]
        for j in range(5):
            b=(-1)**j*np.einsum('i,ijc,uj->uc',basis(self.knots,j,[1])[0],C,ang(self.mode,t,0))
            D.append(self.L**j*h[j,0]-b)
        self.coeffs=np.fft.rfft(np.array(D),axis=1)[:,:limit+1]/len(t);self.coeffs[:,1:]*=2
    def precalc(self,r,theta):
        super().precalc(r,theta)
        k=np.arange(self.limit+1);ex=np.exp(1j*k[:,None]*theta[None,:]);self.phase=[]
        for d in range(3):self.phase.append((1j*k[:,None])**d*ex)
        self.tail=[]
        for d in range(3):
            subset=np.stack([self.L**j*self.edge[j,d]-self.bound[d][j] for j in range(5)])
            self.tail.append(subset-np.einsum('jkc,ku->juc',self.coeffs,self.phase[d],optimize=True).real)
    def jets(self,L,w):
        slope,width,tail,pole=w;x=1-self.r
        def window(j,rate):
            # exp(-rate*x) times the degree-(4-j) exponential Taylor polynomial has four flat matching traces after multiplication by x^j.
            a=rate[None,:];v=x[:,None];t=a*v;n=4-j;f=np.exp(-t)
            h=f*sum(t**m/math.factorial(m) for m in range(n+1))
            h1=-f*a*t**n/math.factorial(n)
            h2=f*a*a*(t**n/math.factorial(n)-(t**(n-1)/math.factorial(n-1) if n else 0.))
            b=weights(x,width,j)
            return np.stack((b[0][:,None]*h,b[1][:,None]*h-b[0][:,None]*h1,b[2][:,None]*h-2*b[1][:,None]*h1+b[0][:,None]*h2))
        rate=slope*np.arange(self.limit+1);W=[window(j,rate) for j in range(5)]
        T=[window(j,np.array([slope*(self.limit+1)*tail]))[:,:,0] for j in range(5)]
        pw=weights(self.r,.20,2)
        ans=[]
        for i,d in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            modes=sum(W[j][i,:,:,None]*self.coeffs[j][None,:,:] for j in range(5))
            A=self.BR[d][i]+np.einsum('rkc,ku->ruc',modes,self.phase[d],optimize=True).real
            A+=np.einsum('jr,juc->ruc',np.stack([q[i] for q in T]),self.tail[d],optimize=True)
            if d==0:A[:,:,2]+=pole*(-1)**i*pw[i][:,None]
            ans.append(A)
        return ans
    def pole_corrected(self,pole):
        p=self.pole();xx,xy,yy=map(np.array,(p['xx'],p['xy'],p['yy']));xx[2]+=pole;yy[2]+=pole
        return dict(xx=xx.tolist(),xy=xy.tolist(),yy=yy.tolist(),cstar=float(xx@yy-xy@xy))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    rim=next(root.rglob('constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz'));f=next(root.rglob('actual-pole-regular-spatial-cap-with-four-complete-semi-geodesic-rim-jets.npz'))
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['position'] and hashlib.sha256(rim.read_bytes()).hexdigest()==cfg['rim']
    z=np.load(f);Y=Recovered(Port(rim),z,cfg['modes']);rr=np.unique(np.r_[np.linspace(.002,1,91),1-np.geomspace(.0000005,.12,33)]);tt=TAU*(np.arange(360)+.361)/360
    Y.precalc(rr,tt);rows=[];best=None
    for width in cfg['width']:
        for slope in cfg['slope']:
            w=[slope,width,1.,cfg['pole']];v=Y.price(Y.L,w);score=v['focal']+2*max(-v['Pmin'],0)+.03*max(-np.log(max(v['gram'][0],1e-18)),np.log(v['gram'][1]));row=dict(params=w,score=float(score),**v);rows.append(row)
            if best is None or row['score']<best['score']:best=row
    w=best['params'];rr=np.unique(np.r_[np.linspace(.001,1,157),1-np.geomspace(.00000025,.15,47)])
    Y.precalc(rr,TAU*(np.arange(1024)+.473)/1024);ind=Y.price(Y.L,w)
    outp=out/'actual-spectrally-filtered-pole-regular-physical-cap-with-four-rim-jets.npz'
    np.savez_compressed(outp,parent=cfg['position'],rim=cfg['rim'],params=w,limit=Y.limit,bulk_knots=Y.knots,bulk_xyz=Y.coef,canonical_edge_coefficients=Y.coeffs,L=Y.L)
    report=dict(trials=len(rows),best=best,independent=ind,pole=Y.pole_corrected(w[3]),pole_control_adjustment=Y.adjust,position_sha=hashlib.sha256(outp.read_bytes()).hexdigest())
    print(json.dumps(report),flush=True);(out/'all-filtered-candidates.json').write_text(json.dumps(rows));(out/'actual-new-filtered-cap.json').write_text(json.dumps(report))
if __name__=='__main__':main()
