"""Construct zero-turn adjoints for the original cut mean, scaled metric and frozen curvature."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy import linalg,sparse
from scipy.sparse import linalg as spl
from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_complete_southern_defect import compressed
from r623_remote_positive_ports import real_geometry
from r623_remote_positive_trials import CAP,CUT,FACE
from r623_wave_parameter_actions import original

UP=1.0000001
TINY=1.e-100
TARGETS=('mean','scaledMetric','frozenCurvature')
def powers(l,r,a,b,x,degree):
    y=((l-a)+(l-b)+2*(r-l)*x)/(b-a)
    return np.stack([y**j for j in range(degree+1)],axis=1)

class Sources:
    def __init__(self,model,side,geometry_path):
        self.transfer=real_geometry(geometry_path,side)
        rows=[]
        for p in geometry_path.rglob('*.json'):
            rec=json.loads(p.read_text())
            if isinstance(rec,dict) and 'actual' in rec.get('cases',{}):
                rows.append(rec['cases']['actual']['summary'])
        if len(rows)!=1:raise ValueError('missing true R614 comparator')
        sector=rows[0][:2] if side=='south' else rows[0][2:]
        peak=lambda key:max(r[key] for r in sector)*UP+TINY
        self.dw,self.dx,self.dm,self.dc,self.F=map(peak,('dW','dX','dM','dC','F'))
        self.W=.612  # Common R608 lower bound on both arguments of J
        self.J=self.W**(-1.5)*UP;self.dJ=1.5*self.dw/self.W**2.5*UP
        self.bank,self.border=original(model)
        for group in self.border:group.starts=np.asarray(group.starts)
        self.breaks=np.unique(np.r_[self.bank.starts,self.bank.clock[:,0],
                                     self.border[0].starts,self.border[1].starts])
    def at(self,key,l,r,x,n):
        Z=np.zeros((len(x),n))
        if key=='mean':return Z,Z.copy(),(0.,0.,0.,0.,0,0.)
        if key=='frozenCurvature':
            fee=[];mag=[]
            for b in self.border:
                k=np.searchsorted(b.starts,l,'right')-1;a,c,e,*_=b.rows[k]
                if not a<=l<r<=c:raise ValueError('crossed frozen-source clock')
                model=b.data(k)
                coeff=powers(l,r,a,c,x,3)@model
                coeff*=math.sqrt(2)
                if b.first==0:coeff[:,0]/=math.sqrt(2)
                Z[:,b.first:b.last]=coeff
                mag.append(1.415*np.linalg.norm(np.sum(abs(model),axis=0))*UP)
                fee.append(e)
            tail=66/math.sqrt(math.cosh(.14316*355))*UP
            return np.zeros_like(Z),Z,(0.,np.linalg.norm(fee)*UP,0.,tail,355,sum(mag)*UP)
        if key!='scaledMetric':raise ValueError('unknown physical observation')
        B=self.bank;k=np.searchsorted(B.starts,l,'right')-1
        row=B.rows[k][0];clock=B.clock[np.searchsorted(B.clock[:,0],l,'right')-1]
        if not max(row[0],clock[0])<=l<r<=min(row[1],clock[1]):raise ValueError('crossed metric clock')
        raw=B.data(k)[:,4:7].copy();raw[:,:,1:]*=math.sqrt(2)
        tab=np.einsum('qt,tcj->cqj',powers(l,r,*row[:2],x,3),raw,optimize=True)
        gt,g=(powers(l,r,*clock[:2],x,2)@np.stack((clock[3:6],clock[7:10])).T).T
        P=Z.copy();P[:,:709]=gt[:,None]*tab[0]/16
        Z[:,:709]=(g[:,None]*tab[1]+gt[:,None]*tab[2])/16
        mag=np.linalg.norm(np.sum(abs(raw),axis=0),axis=1)*UP
        gp=min(24.2,sum(abs(clock[3:6]))+clock[6])*UP
        ga=min(1.236,sum(abs(clock[7:10]))+clock[10])*UP
        # The original per-channel price contains the maximum angular-grid
        # error, FFT arithmetic, continuous alias and all discarded coefficients.
        # Each normalized coefficient costs at most sqrt(2) times that price.
        # Forty covers the Euclidean norm of all 709 retained coefficients.
        e=40*np.array(row[6:9])*UP
        ep=gp*e[0]+clock[6]*(mag[0]+e[0])
        ev=ga*e[1]+gp*e[2]+clock[10]*(mag[1]+e[1])+clock[6]*(mag[2]+e[2])
        w=1.726;v=(7.278+1.529**2+.707**2)/2;P0=1.529*w;A0=.707*w
        X=8.206;C=12.251;M=1.475;h,p,a=2e-7,3.5e-7,3.e-7
        d5=2*(self.dJ*(w*w*(X+C)+2*14.64*v)+self.J*
              (1e-10*(X+C)+w*w*(self.dx+self.dc)+2*3.1e-7*v+2*14.641*h))
        d6=self.dJ*(P0*C+A0*M)+self.J*(p*(C+self.dc)+P0*self.dc+a*(M+self.dm)+A0*self.dm)
        N=w*w*self.F*self.J
        ep+=gp*.5*self.dw/self.W**1.5
        ev+=ga*(d5+N*(1+6*(v+h)/self.W+2*(1+1/.242)))+gp*(d6+self.F*self.J*(P0+p)/.242)
        # The preceding coefficient differences cover the entire actual field.
        # Only the exact frozen coefficients remain on the tail.
        tail=math.sqrt(math.cosh(.14316*709))
        dp=ep/16+gp*1.64/(16*tail);dv=(ga*2850+gp*453)/(16*tail)
        dp_theta=3*1.934144/.015+3*708*gp*mag[0]/16
        maximum=(gp*mag[0]+ga*mag[1]+gp*mag[2])/16*UP
        return P,Z,(dp*UP,ev/16*UP,dp_theta*UP,dv*UP,709,maximum)

def shapes(x,h):
    return (np.stack((1-x,4*x*(1-x),x),axis=1),
            np.stack((-np.ones_like(x),4*(1-2*x),np.ones_like(x)),axis=1)/h)

def original_load(src,nodes,n):
    rhs=np.zeros((n*(2*len(nodes)-1),len(TARGETS)))
    cuts=np.unique(np.r_[nodes,src.breaks]);cuts=cuts[(cuts>=nodes[0])&(cuts<=nodes[-1])]
    x,w=np.polynomial.legendre.leggauss(5);x=(1+x)/2;w=w/2
    for l,r in zip(cuts,cuts[1:]):
        i=nodes.searchsorted(l,'right')-1;h=nodes[i+1]-nodes[i]
        B,T=shapes(((l-nodes[i])+(r-l)*x)/h,h)
        for col,key in enumerate(TARGETS[1:],1):
            P,V,_=src.at(key,l,r,x,709)
            y=(r-l)*((T.T*w)@P[:,:n]+(B.T*w)@V[:,:n])
            rhs[2*i*n:(2*i+3)*n,col]+=y.ravel()
    return rhs

def select(side,models,geometry_path,out):
    a,b=sorted((CUT[side],FACE[side]))
    bank=CollarBank(models,a,b);src=Sources(models,side,geometry_path)
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('changed signed mother')
    grid=np.unique(np.r_[bank.starts,np.linspace(a,b,1001)])
    kept=[a]
    for v in grid[(grid>a)&(grid<b)]:
        if min(v-kept[-1],b-v)>.00034:kept.append(v)
    nodes=np.array(kept+[b]);n=33;num=n*(2*len(nodes)-1)
    band=np.zeros((3*n,num));x,_=np.polynomial.legendre.leggauss(5)
    idx=np.arange(n);freq=3*idx;dif=idx[None,:]-idx[:,None]
    total=idx[None,:]+idx[:,None];m=np.where(idx,math.sqrt(2),1.);m=m[:,None]*m[None,:]/2
    ii,jj=np.indices((n,n))
    for e,(l,r) in enumerate(zip(nodes,nodes[1:])):
        raw=compressed(bank,l,r,x);F,dF=shapes((1+x)/2,r-l)
        # A product of two of these 33 modes has exact angular support <=64.
        D,S,G,V=raw.transpose(1,0,2)
        def even(z,sgn=1):return m*(z[:,abs(dif)]+sgn*z[:,total])
        de=even(D);ve=even(V);ge=even(G,-1)*freq[:,None]*freq[None,:]
        mixed=m*(S[:,total]+np.sign(dif)*S[:,abs(dif)])*freq[None,:]
        for i in range(3):
            for j in range(i+1):
                A=(-np.einsum('q,qab->ab',dF[:,i]*dF[:,j],de)
                   -np.einsum('q,qab->ab',F[:,i]*F[:,j],ge+ve)
                   +np.einsum('q,qab->ab',dF[:,i]*F[:,j],mixed)
                   +np.einsum('q,qab->ab',F[:,i]*dF[:,j],mixed.transpose(0,2,1)))
                k=(i-j)*n+ii-jj;use=k>=0
                band[k[use],(2*e+j)*n+jj[use]]+=A[use]
    north=side=='north';outer=num-n if north else 0;turn=0 if north else num-n
    band[0,outer:outer+n]+=CAP[side]*freq
    rhs=original_load(src,nodes,n);rhs[outer,0]=1.
    lo=n if north else 0;hi=num if north else num-n
    reduced=band[:,lo:hi];target=rhs[lo:hi];state=np.zeros_like(rhs)
    try:
        factor=linalg.cholesky_banded(reduced,lower=True,check_finite=False)
        state[lo:hi]=linalg.cho_solve_banded((factor,True),target,check_finite=False)
    except linalg.LinAlgError:
        L=hi-lo;off=np.arange(len(reduced));diags=[reduced[k,:L-k] for k in off]
        A=sparse.diags(diags+diags[1:],list(-off)+list(off[1:]),shape=(L,L),format='csc')
        state[lo:hi]=spl.splu(A).solve(target)
    if not np.isfinite(state).all() or np.any(state[turn:turn+n]):raise ValueError('invalid selected adjoint')
    out.mkdir(exist_ok=True,parents=True)
    for k,key in enumerate(TARGETS):
        a=state[:,k].reshape(-1,n)
        path=out/(side+'-zero-turn-'+key+'.npz')
        np.savez_compressed(path,side=side,target=key,nodes=nodes,field=a[::2],bubbles=a[1::2],bankFiles=json.dumps(bank.files,sort_keys=True))
        print('PHYSICAL_ZERO_TURN_TEST',side,key,len(nodes),a[0,0] if not north else a[-1,0],digest(path),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=['south','north'])
    for key in ('models','geometry_path','out'):p.add_argument(key,type=Path)
    select(**vars(p.parse_args()))
