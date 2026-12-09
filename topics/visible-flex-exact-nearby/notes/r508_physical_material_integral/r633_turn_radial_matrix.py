"""Reintegrate the two zero-node material corrections, including their complete seven shape and Z actions."""
import argparse
import ctypes
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import MASS,MODE,RAYS,WEIGHTS,ld,leg,only,packed_phi
from r633_closed_scalar_response_posterior import HFILES,loc
from r633_new_meridian_native_actions import inputs
from r633_signed_material_zero_nodes import Coefficients, product, stress

D=np.longdouble
UP=D('1.00001')
TINY=D('1e-75')
CELLS=(1216,3159)
ROOT_BLOB=('b9484a599d60e395cafa7258690df32bca330fc2','7e2b93d66ee7dc61b0962cd6f2545dceb01daf12')


def gauss24():
    n=24
    def pair(t):
        a,b=Q(1),t
        for j in range(1,n):a,b=b,((2*j+1)*t*b-j*a)/(j+1)
        return a,b
    xs=[];ws=[]
    for seed in np.polynomial.legendre.leggauss(n)[0]:
        mid=Q(float(seed));a,b=mid-Q(1,10**13),mid+Q(1,10**13)
        if not -1<a<b<1 or pair(a)[1]*pair(b)[1]>=0:raise ValueError('root bracket')
        for _ in range(54):
            m=(a+b)/2
            if pair(a)[1]*pair(m)[1]<0:b=m
            else:a=m
        m=(a+b)/2;p,q=pair(m);d=n*(p-m*q)/(1-m*m)
        if abs(d)<1:raise ValueError('Legendre derivative')
        xs.append(ld((1+m)/2));ws.append(ld(1/((1-m*m)*d*d)))
    x,w=np.array(xs),np.array(ws);P=leg(2*x-1,n)
    F=np.empty((n,n),dtype=D);F[:,0]=x
    for k in range(1,n):F[:,k]=(P[:,k+1]-P[:,k-1])/(4*k+2)
    A=(F*(2*np.arange(n)+1))@(P[:,:n].T*w)
    if np.max(np.sum(abs(A),axis=1))>4 or abs(w.sum()-1)>2e-16:raise ValueError('Gauss primitive')
    return x,w,A


class Series:
    def __init__(self,path,j,mesh,e):
        m=json.loads(only(path,j+'-turn-radial-source.json').read_text())
        with np.load(only(path,f'{j}-turn-{e}-radial-source.npz',m['cells'][str(e)]['sha'])) as f:
            if not np.array_equal(f['nodes'],mesh):raise ValueError('different material mesh')
            self.edges=[(Q(a),Q(b)) for a,b in f['sites']]
            self.bank=f['bankIndex'];self.g=f['g'];self.q=f['q'];self.d=f['proposal'];self.common=f['common'].astype(D)
            self.cost=f['costs'].astype(D);self.scale=D(f['witnessScale'])
        self.idx=0
        self.fee=np.array([np.sqrt(np.sum(MASS*np.sum(abs(self.common),axis=0)**2)),self.scale]).sum()*D('1e-9')+TINY

    def sample(self,l,r,x):
        while self.edges[self.idx][1]<=l:self.idx+=1
        a,b=self.edges[self.idx]
        if not a<=l<r<=b:raise ValueError('inconsistent two-wave partition')
        L=leg(ld((2*l-a-b)/(b-a))+ld(2*(r-l)/(b-a))*x,11)
        i=self.idx
        return (L@self.g[i].astype(D),L@self.q[i].astype(D),L@self.d[i].astype(D),int(self.bank[i]),self.cost[i])


def read(root, side, e, mesh):
    md,raw=inputs(root/side,side);k=e-md['first']
    if not np.array_equal(mesh[md['first']:md['end']+1],raw['nodes.npy']):raise ValueError('different installed meridian')
    return np.concatenate((raw['values.npy'][k:k+2],raw['interiors.npy'][k])).astype(D)


def stress_columns(fft,coeff,p,v):
    ans=[]
    for j in range(p.shape[2]):
        gr=(fft.grid(p[:,:,j].astype(float),0),fft.grid((-MODE*v[:,:,j]).astype(float),1),
            fft.grid(v[:,:,j].astype(float),0))
        ans.append(stress(fft,coeff,*gr))
    return np.moveaxis(np.asarray(ans),0,-1)


def hermitian(a,b,w):
    return np.einsum('qmb,qmc,q->bc',a,b,w)


def integrate(root,mesh,e,fft,native,gx,native_test_kernel=False,fit=None):
    waves=[Series(root/'radial',j,mesh,e) for j in ('sn','ns')]
    x,w,anti=gx;a,b=map(Q,mesh[e:e+2]);h=ld(b-a)
    if fit is not None and native_test_kernel:raise ValueError('choose one trial')
    projected=None
    if native_test_kernel:
        from r633_orthogonal_native_radial_tests import BankProjection
        projected=[BankProjection(v,x,w) for v in waves]
        if projected[0].ranges!=projected[1].ranges:raise ValueError('mismatched common native cubics')
        for v,p in zip(waves,projected):v.fee=max(v.fee,p.fee)
    if fit is not None:
        for n,v in enumerate(waves):v.fee=max(v.fee,fit.fee[n])
    parts=sorted({s for wave in waves for edge in wave.edges for s in edge})
    if parts[0]!=a or parts[-1]!=b or len(parts)>16385:raise ValueError('turn intervals')
    low=read(root,'south' if e==1216 else 'north',e,mesh)
    # Data column order for the derivative-error Gram is the two original
    # H-X, the two original H-Y and the two newly generated B(zeta).
    total=np.zeros((355,6),dtype=D)
    scales=np.zeros((3,6),dtype=D)
    bulk=np.zeros((3,6),dtype=D)
    prefix=np.zeros((355,2),dtype=D)
    Wenergy=np.zeros((3,2,2),dtype=D);Wsup=np.zeros((3,2),dtype=D)
    gram=np.zeros((6,6),dtype=D);mom=np.zeros((6,355,6),dtype=D)
    newrows=np.zeros((7,355,2),dtype=D)
    oldHrows=np.zeros_like(newrows);oldHcost=np.zeros((3,2),dtype=D)
    hz=np.zeros((2,2),dtype=D);zz=np.zeros_like(hz)
    budget=np.zeros((3,2),dtype=D)
    wave_err=np.array([v.fee for v in waves])
    der_mode=np.zeros((355,2,2),dtype=D)
    hc_err=np.zeros((2,2),dtype=D);zz_err=hc_err.copy()
    sum_rows=np.zeros((7,355,2),dtype=D)
    last_bank=None
    for sec,(l,r) in enumerate(zip(parts,parts[1:])):
        dx=ld(r-l);t=dx*w
        p,dp,T=packed_phi(a,b,l,r,x)
        vals=[v.sample(l,r,x) for v in waves]
        g,q,trial=[np.stack([k[i] for k in vals],axis=-1) for i in range(3)]
        j=vals[0][3]
        if vals[1][3]!=j:raise ValueError('nonidentical native row')
        if projected is None:
            subtraction=np.stack([T@v.common for v in waves],axis=-1)
        else:
            # Every exact native-bank endpoint is a zero of the primitive.
            # Verify the preceding numerical endpoint before resetting it.
            if last_bank is not None and j!=last_bank:
                za,zb=projected[0].ranges[last_bank]
                if zb!=l or np.any(np.sqrt(np.sum(MASS[:,None]*prefix**2,axis=0))>ld(zb-za)*5*wave_err+TINY):
                    raise ValueError('native interval did not return to zero')
                prefix.fill(0)
            subtraction=np.stack([v.value(j,l,r,x) for v in projected],axis=-1)
            last_bank=j
        if fit is None:der=trial-subtraction
        else:
            if fit.edges[sec]!=(l,r):raise ValueError('partial fitted interval')
            der=fit.derivatives(sec,T)
        val=prefix+dx*np.einsum('ab,bmc->amc',anti,der)
        prefix+=np.einsum('q,qmc->mc',t,der)
        coeff,amp=native.at(j,l,r)
        gz,qz=stress_columns(fft,coeff,der,val)
        Lv=np.einsum('qs,smc->qmc',p,low);Ld=np.einsum('qs,smc->qmc',dp,low)
        gl,ql=stress_columns(fft,coeff,Ld,Lv)
        gc=np.concatenate((g-gl[:,:,:2],g-gl[:,:,2:],gz),axis=-1)
        qc=np.concatenate((q-ql[:,:,:2],q-ql[:,:,2:],qz),axis=-1)
        phi=gc-total[None]-dx*np.einsum('ab,bmc->amc',anti,qc)
        total+=np.einsum('q,qmc->mc',t,qc)
        gram+=hermitian(phi/MASS[None,:,None],phi,t)
        mom+=np.einsum('qk,q,qmc->kmc',T,t,phi)
        oldHrows+=np.einsum('qs,q,qmc->smc',dp,t,g)+np.einsum('qs,q,qmc->smc',p,t,q)
        newrows+=np.einsum('qs,q,qmc->smc',dp,t,gz)+np.einsum('qs,q,qmc->smc',p,t,qz)
        sum_rows+=np.einsum('qs,q,qmc->smc',abs(dp),t,abs(gz))+np.einsum('qs,q,qmc->smc',abs(p),t,abs(qz))
        der_mode+=np.einsum('q,m,qmb,qmc->mbc',t,MASS,der,der)
        hz+=hermitian(g,der,t)+hermitian(q,val,t)
        zz+=hermitian(gz,der,t)+hermitian(qz,val,t)
        for k,Z in enumerate((der,-MODE[None,:,None]*val,val)):
            Wenergy[k]+=hermitian(Z*MASS[None,:,None],Z,t)
            # A degree-12 polynomial on this subinterval has L-infinity
            # <=13 times the L2-reference norm. This pointwise bound also
            # dominates its values between the 24 Gaussian abscissae.
            Wsup[k]=np.maximum(Wsup[k],13*np.sum(np.sqrt(np.einsum('q,qmc,qmc->mc',w,Z,Z)),axis=0))
        # Original two high g and q fields were fitted only to degree 11.
        # Projection recovery from bounded per-node error costs at most
        # sum_{k=0}^11 (2k+1)=144 in supremum, independently per output mode
        # in their joint inverse-mass L2 norm. Charge prior arithmetic and
        # the conversion of the stored time coefficients to binary64.
        high=np.stack([v[4][0]+D('2e-12')*v[4][1] for v in vals],axis=-1)*145
        oldHcost+=dx*high**2
        lowamp=np.stack([np.max(np.sum(abs(z),axis=1),axis=0)*13 for z in (Ld,MODE[None,:,None]*Lv,Lv)])
        lowfee=np.stack([product(amp,s) for s in lowamp.T],axis=-1)*D('6e-9')
        zamp=np.stack([np.max(np.sum(abs(z),axis=1),axis=0)*13 for z in (der,MODE[None,:,None]*val,val)])
        # Fits, exact cellwide P5 removal, and the primitive of the literal
        # proposals. An absolute 1e-9 of their original full Fourier scale
        # covers 16384 accumulations, sum_{k<=5}(2k+1)=36, and all casts.
        ze=np.stack([product(amp,s)*D('6e-9')+product(amp,np.array([u,h*1062*u,h*u])) for s,u in zip(zamp.T,wave_err)],axis=-1)
        for a1,b1,err,acc in ((g,q,high,hc_err),(gz,qz,ze,zz_err)):
            ag=np.max(np.sqrt(np.sum(a1*a1/MASS[None,:,None],axis=1)),axis=0)
            aq=np.max(np.sqrt(np.sum(b1*b1/MASS[None,:,None],axis=1)),axis=0)
            dz=np.max(np.sqrt(np.sum(der*der*MASS[None,:,None],axis=1)),axis=0)+wave_err
            vz=np.max(np.sqrt(np.sum(val*val*MASS[None,:,None],axis=1)),axis=0)+h*wave_err
            acc+=dx*(np.outer(err[0],dz)+np.outer(1062*err[1]+err[2],vz)+np.outer(ag+h*aq,wave_err)
                     +D('1e-10')*(np.outer(ag,dz)+np.outer(aq,vz)))
        errors=np.column_stack((high+lowfee[:,:2],high+lowfee[:,2:],ze))
        mob=np.stack([np.max(np.sqrt(np.sum(y*y/MASS[None,:,None],axis=1)),axis=0) for y in (gc,qc,qc)])
        scales=np.maximum(scales,mob)
        bulk+=dx*errors**2
        budget+=dx*ze**2
    zero=np.sqrt(np.sum(MASS[:,None]*prefix**2,axis=0))
    if np.any(zero>h*(5*wave_err+TINY)):raise ValueError(('zero-node enclosure',e,zero,wave_err))
    sub=np.einsum('kmc,k,kmd,m->cd',mom,np.arange(6)*2+1,mom,1/MASS)/h
    center=(gram-sub+gram.T-sub.T)/2
    maxima=np.sqrt(np.maximum(0,np.diag(gram))+TINY)
    # Use the actual anisotropic per-slot errors in the model primitive.
    # Only a global P5 annihilator is eliminated, contractively in L2(dτ).
    br=np.sqrt(bulk)*UP+TINY
    er=br[0]+h*(1062*br[1]+br[2])+D('1e-10')*(maxima+np.sqrt(h)*scales[0]+h**D('1.5')*scales[1])+TINY
    ar=D('1e-11')*(np.outer(maxima,maxima)+abs(sub)+abs(gram))+TINY
    free=np.sqrt(np.maximum(0,np.diag(center))+np.diag(ar))
    radius=ar+np.outer(er,free)+np.outer(free,er)+np.outer(er,er)
    ve=np.sqrt(np.maximum(0,np.diagonal(Wenergy,axis1=1,axis2=2)))
    we=np.sqrt(h)*np.stack((wave_err,1062*h*wave_err,h*wave_err))
    ewr=D('5e-11')*(abs(Wenergy)+np.einsum('ib,ic->ibc',ve,ve))
    ewr+=np.einsum('ib,ic->ibc',ve,we)+np.einsum('ib,ic->ibc',we,ve)+np.einsum('ib,ic->ibc',we,we)+TINY
    compare=[]
    for k,(tag,pin) in enumerate(zip(('sn','ns'),HFILES)):
        with loc(root/'high',tag+'-closed-material-flux.npz',pin) as f:
            delta=oldHrows[:,:,k]-f['fieldRows'][e].astype(D)
            cost=np.sqrt(f['fieldSlotErrorSquared'][e].astype(D))+np.sqrt(oldHcost[:,k])
        err=np.max(np.sqrt(np.sum(delta*delta/MASS[None,:],axis=1)))
        lim=(2/np.sqrt(h)*cost[0]+np.sqrt(h)*(1062*cost[1]+cost[2]))*UP+TINY
        if err>lim:raise ValueError(('retained signed high source',e,tag,err,lim))
        compare.append([float(err),float(lim)])
    kernelCheck=None
    if projected is not None:
        # On every cubic interval in physical time and for any retained P6
        # field w, B_b(w,zeta)=int zeta' (g_w-integral q_w). Here g_w,q_w
        # have time degree <=9, thus the bracket has degree <=10 for each
        # physical Fourier mode, including mode zero. Subinterval endpoint
        # terms vanish since the exact primitive is zero at both ends.
        # This vanishes for both orderings of the symmetric scalar form.
        # Parameters and true-minus-cubic contributions are handled downstream.
        rowCheck=np.max(np.sqrt(np.sum(newrows**2/MASS[None,:,None],axis=1)),axis=0)
        tol=2*np.sqrt(budget[0]/h)+np.sqrt(h)*(1062*np.sqrt(budget[1])+np.sqrt(budget[2]))
        if np.any(rowCheck>tol*UP+TINY):raise ValueError(('seven original kernel rows',rowCheck,tol))
        kernelCheck=np.stack((rowCheck,tol))
        newrows.fill(0);sum_rows.fill(0);budget.fill(0)
    lowB=np.einsum('smc,smj->cj',newrows,low)
    lowAr=D('3e-11')*np.einsum('smc,smj->cj',sum_rows,abs(low))+TINY
    return dict(nativeKernelCheck=np.asarray([] if kernelCheck is None else kernelCheck,dtype=float),lowAgainstCorrection=lowB.astype(float),lowContractionRound=np.asarray(lowAr*UP,dtype=float),
                verifiedOriginalRows=np.asarray(compare),cell=e,panels=len(parts)-1,rows=newrows.astype(float),rowSlotError=(np.zeros_like(budget,dtype=float) if projected is not None else np.asarray(np.sqrt(budget)*UP+TINY,dtype=float)),
                zeroCenter=np.asarray(center,dtype=float),zeroRadius=np.asarray(radius*UP+TINY,dtype=float),
                byModeDerivative=der_mode.astype(float), derivativeRepresentationError=np.asarray(np.sqrt(h)*wave_err,dtype=float),
                absoluteRows=np.asarray(sum_rows*UP+TINY,dtype=float),
                highCorrectedRadius=np.asarray(hc_err*UP+TINY,dtype=float),selfCorrectionRadius=np.asarray(zz_err*UP+TINY,dtype=float),
                highCorrected=hz.astype(float),selfCorrection=zz.astype(float),energy=Wenergy.astype(float),
                energyRadius=np.asarray(ewr*UP+TINY,dtype=float),physicalSup=np.asarray(Wsup*UP+we/np.sqrt(h)+TINY,dtype=float),
                endpointEnclosure=np.asarray((zero+h*wave_err)*UP+TINY,dtype=float),modelH1=np.asarray(ve+we,dtype=float))


def run(root,lib,out,native_test_kernel=False,fit_retained=False):
    with np.load(only(root/'mesh','installed-weights.npz',WEIGHTS)) as f:mesh=f['nodes']
    model=CollarBank(root/'model',float(mesh[0]),float(mesh[-1]))
    if set(model.files.values())!=set(BANK_SHA) or len(model.files)!=24:raise ValueError('material reference')
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),4096)
    gx=gauss24();native=Coefficients(model,fft,gx[0])
    out.mkdir(parents=True,exist_ok=True)
    for e in CELLS:
        fit=None
        if fit_retained:
            from r633_radial_seven_moment_trials import Local
            fit=Local(root,mesh,e,fft,native,gx).build()
            np.savez_compressed(out/f'cell-{e}-fitted-radial-test.npz',coefficients=fit.pol,common=fit.common.astype(float),
                                edges=np.array([[str(a),str(b)] for a,b in fit.edges]))
            print('FITTED_RADIAL_MERIDIAN',e,json.dumps(fit.records),flush=True)
            bubbles,trace=fit.bubble_check()
            np.savez_compressed(out/f'cell-{e}-five-bubble-candidate.npz',values=np.asarray(bubbles,dtype=float),
                                traces=np.array(json.dumps(trace)))
            print('LOCAL_FIVE_BUBBLE_CHECK',e,json.dumps(trace),flush=True)
        values=integrate(root,mesh,e,fft,native,gx,native_test_kernel=native_test_kernel,fit=fit)
        filename=out/f'cell-{e}-radial-matrix.npz'
        np.savez_compressed(filename,**values)
        print('TURN_CORRECTION',e,values['panels'],digest(filename),
              json.dumps({k:values[k].tolist() for k in ('zeroCenter','zeroRadius','modelH1','energy','highCorrected','selfCorrection')}),
              flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('root','lib','out'):p.add_argument(n,type=Path)
    p.add_argument('--native-test-kernel',action='store_true')
    p.add_argument('--fit-retained',action='store_true')
    run(**vars(p.parse_args()))
