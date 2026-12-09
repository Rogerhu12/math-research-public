"""Measure and solve the full signed 709-coefficient positive defect on the southern P2 space."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy import fft as ft
from scipy.sparse import linalg
from r607_south_physical_dtn import digest
from r623_remote_equilibrated_residuals import read_trial,TRIAL
from r623_remote_positive_trials import assemble,CAP
from r623_remote_radial_bubbles import loop_rows


def grid(c,n,sine=False):
    z=c.astype(np.complex128)
    z[...,1:]/=np.sqrt(2)
    if sine:
        z*=(-1j)
        z[...,0]=0
    return ft.irfft(z,n=n,axis=-1,norm='forward',workers=2)


def measure(v,k,sine=False):
    z=ft.rfft(v,axis=-1,norm='forward',workers=2)[...,:k]
    s=-z.imag.copy() if sine else z.real.copy()
    s[...,1:]*=np.sqrt(2)
    if sine:s[...,0]=0.
    return s


def compressed(bank,a,b,x5):
    # Integral of each of the five Lagrange cardinals against the original
    # signed cubic, with splits at every original physical clock boundary.
    x,w=leggauss(4);out=np.zeros((5,4,709))
    iv=np.linalg.inv(legvander(x5,4));h=b-a
    for l,r,k in loop_rows(bank,a,b):
        u,v=bank.rows[k][0][:2]
        z=((l-u)+(r-v)+(r-l)*x)/(v-u)
        t=((l-a)+(r-b)+(r-l)*x)/h
        P=legvander(t,4)@iv
        G=np.stack((np.ones_like(z),z,z*z,z**3),axis=1)
        out+=(r-l)/2*np.einsum('mk,mc,icj->kij',P*w[:,None],G,
                                 bank.coeff(k)[:,:,:709],optimize=True)
    return out


class Action:
    def __init__(self,bank,nodes,starts,counts):
        self.nodes,self.st,self.ct=nodes,starts,counts
        self.k=np.maximum(counts[:-1],counts[1:])
        self.off=np.r_[starts[-1],starts[-1]+np.cumsum(self.k)]
        self.size=int(self.off[-1]);self.node_size=int(starts[-1]);self.blocks=[]
        x,_=leggauss(5);u=(x+1)/2
        self.F=np.stack((1-u,u,4*u*(1-u)),axis=1)
        self.dF=np.stack((-np.ones_like(u),np.ones_like(u),4*(1-2*u)),axis=1)
        blocks={}
        for i,k in enumerate(self.k):
            n=1<<int(2*(k-1)+708).bit_length()
            blocks.setdefault(n,[]).append(i)
        self.bdiag=np.empty(self.off[-1]-self.node_size)
        for n,branch in blocks.items():
            for first in range(0,len(branch),6):
                ids=np.asarray(branch[first:first+6]);width=np.diff(nodes)[ids]
                C=np.stack([compressed(bank,nodes[i],nodes[i+1],x) for i in ids])
                for i,co,h in zip(ids,C,width):
                    j=3*np.arange(self.k[i])
                    diag=(-self.dF[:,2]**2@co[:,0,0]/h**2-
                          (self.F[:,2]**2@co[:,2,0])*j*j-
                          self.F[:,2]**2@co[:,3,0])
                    self.bdiag[self.off[i]-self.node_size:self.off[i+1]-self.node_size]=np.maximum(diag,1e-6/h)
                self.blocks.append((n,ids,width,C))
        self.tables=[]

    def use(self,band):
        self.tables=[]
        for n,ids,width,c in self.blocks:
            # The mother stores physical cosine/sine moments. Nonconstant
            # Fourier coefficients are twice these moments, including S.
            a=c[...,:min(1+band,709)].astype(np.complex128)
            a[:,:,1]*=(-1j);a[:,:,1,0]=0.
            if n//2+1<a.shape[-1]:
                # The target zero Fourier integrals use 2(k-1)+band < n.
                # Alias the signed coefficient itself periodically if needed.
                ext=np.zeros(a.shape[:-1]+(n,),dtype=np.complex128)
                ext[...,0]=a[...,0]
                for j in range(1,a.shape[-1]):
                    ext[...,j%n]+=a[...,j];ext[...,-j%n]+=a[...,j].conj()
                g=ft.ifft(ext,axis=-1,norm='forward',workers=2).real
            else:
                g=ft.irfft(a,n=n,axis=-1,norm='forward',workers=2)
            self.tables.append(g)

    def __call__(self,X):
        out=np.zeros_like(X)
        for (n,ids,w,_),ev in zip(self.blocks,self.tables):
            k=max(self.k[ids]);nm=3*np.arange(k)
            f=np.zeros((len(ids),3,k))
            for t,i in enumerate(ids):
                for q in (0,1):f[t,q,:self.ct[i+q]]=X[self.st[i+q]:self.st[i+q+1]]
                f[t,2,:self.k[i]]=X[self.off[i]:self.off[i+1]]
            H=grid(f,n);A=grid(-nm*f,n,True)
            h=self.F@H;ang=self.F@A;ht=self.dF@H/w[:,None,None]
            D,S,G,V=ev.transpose(2,0,1,3)
            p=-D*ht-S*ang;a=-S*ht-G*ang;v=-V*h
            rows=(measure(self.dF.T@p,k)/w[:,None,None]
                  -nm*measure(self.F.T@a,k,True)+measure(self.F.T@v,k))
            for t,i in enumerate(ids):
                for q in (0,1):
                    out[self.st[i+q]:self.st[i+q+1]]+=rows[t,q,:self.ct[i+q]]
                out[self.off[i]:self.off[i+1]]=rows[t,2,:self.k[i]]
        out[:self.ct[0]]+=CAP['south']*3*np.arange(self.ct[0])*X[:self.ct[0]]
        return out

    def report(self,r):
        cuts=np.array([0,8,47,97,256,355,709,1025,2049,4097])
        energy=np.zeros((len(self.k),len(cuts)-1,2))
        for i,k in enumerate(self.k):
            for ind,sl in enumerate([slice(self.st[i],self.st[i+1]),
                                     slice(self.off[i],self.off[i+1])]):
                v=r[sl]
                for b,(a,c) in enumerate(zip(cuts[:-1],cuts[1:])):energy[i,b,ind]=v[a:c]@v[a:c]
        return dict(nodes=float(np.sqrt(energy[:,:,0].sum())),bubbles=float(np.sqrt(energy[:,:,1].sum())),
                    bands=np.sqrt(energy.sum(axis=0)).tolist(),
                    peakNodes=np.argsort(energy[:,:,0].sum(axis=1))[-10:][::-1].tolist())


def main(models,trial,geometry,prior,out):
    side,nodes,st,ct,field,r,cut,bank,_=read_trial(models,trial,geometry)
    if side!='south' or digest(prior)!='f1332e2d9335c43bd08e2e64bdad533e0d363ae997978f5edb6b9f00d4d821e2':
        raise ValueError('wrong southern directions')
    mat=Action(bank,nodes,st,ct)
    with np.load(prior,allow_pickle=False) as b:
        if not np.array_equal(b['nodes'],nodes) or not np.array_equal(b['offsets'],mat.off-st[-1]):
            raise ValueError('inconsistent P2 mesh')
        B=b['bubbles']
    H=np.r_[field,np.zeros_like(B)]
    A12=assemble(nodes,ct,bank,side)
    mat.use(12);test=mat(H)
    old=A12@field;err=np.linalg.norm(test[:st[-1]]-old)
    if err>2e-10*(1+np.linalg.norm(old)):raise ValueError(('12-mode signed moment/orientation discrepancy',err))
    y12=test.copy();mat.use(708);yf=mat(H)
    H[st[-1]:]=B;start=mat(H)
    root=slice(st[-2],st[-1]);unknown=np.r_[np.arange(st[-2]),np.arange(st[-1],len(H))]
    delta=yf-y12
    report=dict(signedTwelveDifference=err,truncated12=mat.report(y12),fullP1=mat.report(yf),
                omittedCoefficients=mat.report(delta),fullP2=mat.report(start))
    print('SOUTH_FULL_SIGNED_NODAL_RESIDUAL',json.dumps(report),flush=True)
    idx=np.arange(st[-2]);sub=A12[:st[-2],:st[-2]]
    order=np.concatenate([np.arange(c) for c in ct[:-1]])
    groups=order//16;facs=[]
    for g in range(max(groups)+1):
        q=idx[groups==g]
        if len(q):facs.append((q,linalg.splu(sub[q,:][:,q].tocsc(),permc_spec='MMD_AT_PLUS_A')))
    del A12,sub
    def pre(v):
        p=np.empty_like(v)
        for q,lu in facs:p[q]=lu.solve(v[q])
        p[len(idx):]=v[len(idx):]/mat.bdiag
        return p
    def op(v):
        z=np.zeros_like(H);z[unknown]=v
        return mat(z)[unknown]
    target=-start[unknown];base=float(np.linalg.norm(target))
    N=len(target);A=linalg.LinearOperator((N,N),matvec=op,dtype=float)
    M=linalg.LinearOperator((N,N),matvec=pre,dtype=float)
    best=H.copy();score=base;hist=[]
    for stage in range(5):
        residual=-mat(best)[unknown]
        if np.linalg.norm(residual)<max(3e-9*base,3e-15):break
        step,info=linalg.gmres(A,residual,M=M,restart=18,maxiter=1,rtol=2e-10,atol=1e-17)
        candidate=best.copy();candidate[unknown]+=step
        rr=float(np.linalg.norm(mat(candidate)[unknown]))
        hist.append([int(info),rr])
        if not np.isfinite(rr) or rr>=score:break
        best=candidate;score=rr
    if not np.array_equal(best[root],r):raise ValueError('altered literal turning data')
    rr=mat(best)
    report.update(final=mat.report(rr),iterationHistory=hist,initialNorm=base,finalNorm=score,
                  originalTrial=TRIAL[side],originalBubble=digest(prior))
    out.mkdir(parents=True,exist_ok=True)
    path=out/'south-full-coefficient-trial.npz'
    np.savez_compressed(path,nodes=nodes,offsets=mat.off-st[-1],bubbles=best[st[-1]:],
                        updatedField=best[:st[-1]],trialSHA=TRIAL[side])
    report['output']=digest(path)
    (out/'south-full-coefficient-trial.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('SOUTH_CONTINUOUS_TRIAL_FOR_VERIFICATION',json.dumps(report),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for q in ('models','trial','geometry','prior','out'):p.add_argument(q,type=Path)
    main(**vars(p.parse_args()))
