"""Test full-domain low-order symmetry breaking around controlled q151 equilibria.

The saved high-order displacement stays present. The new variable field spans
all Cartesian azimuthal modes from zero through three, without parity
restrictions; this includes physical radial one- and two-lobe perturbations.
Both original equatorial displacement constraints remain exact.
"""
import argparse
import json
from pathlib import Path
import re
import numpy as np
from scipy.linalg import eigh,svd
from q151_ritz import Basis,Grid,HALF,Ritz
from ritz_tangent import reference_tangent


class AroundState:
    def __init__(self,base,background):
        self.base=base
        self.background=background

    def apply(self,c):
        return self.background+self.base.apply(c)

    def adj(self,f):
        return self.base.adj(f)


def whiten(R):
    eig,U=eigh(R)
    floor=max(1e-5,1e-8*np.max(abs(eig)))
    return U/np.sqrt(np.maximum(abs(eig),floor))


def null_columns(J,tol):
    _,s,Vt=svd(J,full_matrices=True)
    rank=int(np.count_nonzero(s>tol))
    return Vt[rank:].T,rank


def sensors(model,basis,background,x):
    g=model.g
    idx=np.argsort(abs(g.d-HALF))[:2]
    er=np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=1)
    bmer=basis.B[0][idx].mean(axis=0)
    ph,amp,_=model.phase_fields(x[0])
    y=g.y0+ph+x[1]*amp+background
    rows=[];values=[]
    for fun in [np.sin,np.cos]:
        w=(2/len(g.u))*fun(2*(g.u-x[0]))
        angular=np.einsum('um,uc,u->mc',basis.H[0],er,w)
        ampRow=np.einsum('ruc,uc,u->',amp[0,idx],er,w)/len(idx)
        rows.append(np.r_[0.,ampRow,(bmer[:,:,None]*angular[:,None,:]).ravel()])
        values.append(float(np.einsum('ruc,uc,u->',y[0,idx],er,w)/len(idx)))
    return np.stack(rows),values,amp


def symmetric_indices(basis):
    ids=[1]
    for h,m in enumerate(basis.m):
        for j in range(basis.shape[1]):
            for c in range(3):
                # Half turn and reflection in the equatorial plane.
                yes=(c==2 and m%2==0 and j%2==1) or (c<2 and m%2==1 and j%2==0)
                if yes:ids.append(2+(h*basis.shape[1]+j)*3+c)
    return np.array(ids)


def physical_unit(delta,amp,basis):
    spatial=basis.apply(delta[2:])[0]+delta[1]*amp[0]
    maximum=float(np.max(np.linalg.norm(spatial,axis=-1)))
    if maximum<1e-12:raise ValueError('zero physical perturbation')
    return delta/maximum


def radial_trial(k,fun,x,model,basis):
    g=model.g
    er=np.stack([np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)],axis=1)
    angular=np.linalg.lstsq(basis.H[0],fun(k*(g.u-x[0]))[:,None]*er,rcond=1e-13)[0]
    mer=model.mask[0]*np.sin(g.polar)**(k+1)
    if k==2:
        # Opposite perturbations in north and south break equatorial symmetry
        # even though a two-lobe radial perturbation retains the half turn.
        mer=mer*np.cos(g.polar)
    delta=np.zeros_like(x);coeff=delta[2:].reshape(basis.shape)
    maxfit=0.
    for h,row in enumerate(angular):
        if np.linalg.norm(row)<1e-12:continue
        B=basis.B[0][:,h,:]
        radial=np.linalg.lstsq(B,mer,rcond=1e-12)[0]
        maxfit=max(maxfit,float(np.max(abs(B@radial-mer))))
        coeff[h]=radial[:,None]*row
    return delta,maxfit


def test(cache,states,out,K,width,step):
    (nr,nt),=set(tuple(map(int,re.search(r'-s(\d+)-u(\d+)-',p.name).groups())) for p in states)
    grid=Grid(cache,nr,nt,width)
    shell=Ritz(grid,K,3,'both','q151',cache)
    basis=shell.basis
    ind=np.arange(1,shell.size)  # nominal angle held
    reference=reference_tangent(shell,shell.xrest,ind)
    P=whiten(reference)
    sym=symmetric_indices(basis)
    for path in states:
        with np.load(path) as d:
            high=d['coeff'];saved=d['x']
        if len(saved)!=2+high.size:raise ValueError('expected a two-clamp state without extra pad coordinates')
        hb=Basis(grid,shell.mask,high.shape[1],(high.shape[0]-1)//2)
        background=hb.apply(high.ravel())
        del hb
        x=np.zeros(shell.size);x[:2]=saved[:2]
        rows,values,amp=sensors(shell,basis,background,x)
        shell.basis=AroundState(basis,background)
        f,g=shell.value(x)
        H=shell.hessian(x,ind)
        J=rows[:,ind]@P
        tol=max(1e-12,1e-10*np.max(np.linalg.norm(J,axis=1)))
        modes={};sectors={}
        for name,select in [('all',np.arange(len(ind))),('symmetryBreaking',np.flatnonzero(~np.isin(ind,sym)))]:
            ids=ind[select]
            F=P if name=='all' else whiten(reference[np.ix_(select,select)])
            Q,rank=null_columns(rows[:,ids]@F,tol)
            A=F@Q
            k,V=eigh(A.T@H[np.ix_(select,select)]@A)
            d=np.zeros_like(x);d[ids]=A@V[:,0]
            modes[name+'_softest']=physical_unit(d,amp,basis)
            sectors[name]=dict(dofs=len(k),constraintRank=rank,whiteMin=float(k[0]),whiteMax=float(k[-1]),
                               negative=int(np.count_nonzero(k< -1e-6)),nearZero=int(np.count_nonzero(abs(k)<=1e-6)),
                               maxWhitenedProjectedGradient=float(np.max(abs(A.T@g[ids]))))
        Q,_=null_columns(J,tol);admissible=P@Q
        fit={}
        for k in [1,2]:
            for label,fun in [('cos',np.cos),('sin',np.sin)]:
                name=f'radial_m{k}_{label}'
                d,fit[name]=radial_trial(k,fun,x,shell,basis)
                d[ind]-=P@J.T@np.linalg.solve(J@J.T,rows@d)
                modes[name]=physical_unit(d,amp,basis)
        finite={}
        for name,d in modes.items():
            pm=[float(shell.value(x+sign*step*d)[0]-f) for sign in [-1,1]]
            finite[name]=dict(minusDeltaUNmm=pm[0],plusDeltaUNmm=pm[1],
                              maxSensorShiftMm=float(np.max(abs(step*rows@d))),
                              hessianNPerMm=float(d[ind]@H@d[ind]),
                              centralNPerMm=float(sum(pm)/step**2))
        post=[]
        if sectors['all']['negative']:
            for sign in [-1,1]:
                seed=x+sign*step*modes['all_softest']
                _,obs=shell.relax(seed,(ind,admissible,None),1200)
                post.append(dict(sign=sign,energyNmm=obs['U'],projectedGradInf=obs['whitenedGradInf'],
                                 converged=obs['converged'],iterations=obs['iterations']))
        record=dict(background=path.name,backgroundK=high.shape[1],backgroundM=(high.shape[0]-1)//2,
                    probeK=K,probeCartesianM=3,widthD=width,grid=[nr,nt],phaseDeg=float(np.rad2deg(x[0])),
                    backgroundUNmm=f,controlSinMm=values[0],controlCosMm=values[1],probeMaxMm=step,
                    sectors=sectors,radialMeridianFitInf=fit,finiteProbes=finite,negativeModeRelease=post)
        out.append(record)
        print('FULL_LOW_MODES',path.name,K,f,sectors,flush=True)
        shell.basis=basis


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True);p.add_argument('--inputs',nargs='+',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--probe-K',default='12,16')
    p.add_argument('--width',type=float,default=.05);p.add_argument('--step',type=float,default=.05)
    a=p.parse_args();rows=[]
    for K in map(int,a.probe_K.split(',')):
        test(a.cache,a.inputs,rows,K,a.width,a.step)
        a.out.write_text(json.dumps(rows,indent=2)+'\n')

if __name__=='__main__':main()
