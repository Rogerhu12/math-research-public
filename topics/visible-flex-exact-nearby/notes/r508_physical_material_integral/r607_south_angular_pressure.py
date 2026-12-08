"""Equilibrate a continuous Fourier pressure with the angular divergence on the R607 south wing."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander

from r607_south_physical_dtn import CollarBank, digest
from r607_south_conormal_witness import (antiderivative, bounds, coordinate, correction,
        even_fourier_tables, exact_shape_coefficients, gauss_certificate, norm, polynomial_radii)


def coefficients(bank,j,t):
    a,b=bank.rows[j][0][:2]
    y=((t-a)+(t-b))/(b-a)
    return np.array([1.,y,y*y,y**3])@bank.coeff(j)


def make_pressure(bank,nodes,local,reads,modes,fields):
    # The following evaluations only choose dyadic coefficients. The certificate
    # independently encloses the resulting literal polynomial and its derivative.
    knots=.5*(1.-np.cos(np.pi*np.arange(7)/6.))
    out=np.empty((len(nodes)-1,len(knots),len(reads),fields.shape[-1]))
    mat=exact_shape_coefficients(local)
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        hc=(mat@fields[i].reshape(len(local),-1)).reshape(fields[i].shape)
        for k,x in enumerate(knots):
            t=a+(b-a)*x
            j=min(len(bank.rows)-1,max(0,bank.starts.searchsorted(t,side="right")-1))
            h=np.einsum("i,ijq->jq",x**np.arange(len(local)),hc)/np.sqrt(2)
            vel=np.einsum("i,ijq->jq",np.arange(1,len(local))*x**np.arange(len(local)-1),hc[1:])/(np.sqrt(2)*(b-a))
            d,st,*_=even_fourier_tables(coefficients(bank,j,t),reads,modes)
            out[i,k]=d@vel+st@h
        if i:
            face=(out[i,0]+out[i-1,-1])/2
            out[i,0]=face
            out[i-1,-1]=face
    out[0,0]=0.
    out[:,:,0]=0.  # the mean uses the exact integrated mass witness instead
    return knots,out


def evaluate(c,x,width):
    k=np.arange(len(c))
    powers=np.column_stack([x**j for j in k])
    deriv=np.column_stack([np.zeros_like(x)]+[j*x**(j-1)/width for j in k[1:]])
    return np.einsum("ti,ijq->tjq",powers,c),np.einsum("ti,ijq->tjq",deriv,c)


def run(root,trial,prior,out):
    with np.load(trial,allow_pickle=False) as z:
        nodes,local,modes,starts,fields=[z[n] for n in ("nodes","local","modes","launches","trial")]
        expected=json.loads(str(z["bank"]))
    if digest(trial)!="8b892c00a9c1d9e84870433b017eb93d7f2f61fbe4cedf3fbc758e3b32a21fa4":raise ValueError("wrong trial")
    if digest(prior)!="52faf35b5cd9e73ac8c48f5d5f1e358baa36bce05de11b7ab48c67bd7ce765e3":raise ValueError("wrong Gram witness")
    with np.load(prior,allow_pickle=False) as q:
        gram,gramFee,arithmetic=q['gram'],q['modelFee'],q['roundoff']
    bank=CollarBank(root,nodes[0],nodes[-1])
    if bank.files!=expected or len(expected)!=24:raise ValueError("wrong bank")
    modesall=np.arange(modes[-1]+709)
    freq=3*modesall; mass=np.where(modesall==0,1.,2.)
    knots,pressure=make_pressure(bank,nodes,local,modesall,modes,fields)
    x,w=leggauss(9);gauss_certificate(x,w)
    L=legvander(x,7); basis=L.T*(w/2)*(2*np.arange(8)+1)[:,None]
    prim=antiderivative(x,7)
    thresholds=np.array([1e-9,1e-7,1e-6,1e-5,.00003,.0001,.0003,.0007,.001,.002,.003,.0058])
    gates=np.unique(np.r_[nodes[-1]-thresholds,nodes[-1]-.0059985,
                 [nodes[-1]-1e-9*2**i for i in range(26) if 1e-9*2**i<1/16]])
    zero=np.zeros((len(thresholds),len(starts)))
    trace=zero.copy(); energy=zero.copy()
    pm=np.zeros(len(starts));pmerr=pm.copy();parts=[];prices=[]
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        hcoef,hr,vr=polynomial_radii(fields[i],local,b-a)
        pcoef,pvalr,pder=polynomial_radii(pressure[i],knots,b-a)
        pvError=norm(pvalr*np.sqrt(mass)[:,None])
        pdtError=norm(pder*np.sqrt(mass)[:,None])
        pdivError=norm(pder[1:]*np.sqrt(mass[1:])[:,None]/freq[1:,None])
        eh=norm(hr);et=norm(vr);ea=norm(hr*(3*modes[:,None]))
        left=a; index=max(0,bank.starts.searchsorted(left,side='right')-1)
        while left<b:
            hdr=bank.rows[index][0];lo,hi=hdr[:2]
            gi=np.searchsorted(gates,left,side='right')
            right=min(b,hi,gates[gi] if gi<len(gates) else b)
            width=right-left
            if width<=0:raise ValueError("invalid integration partition")
            local_x=(coordinate(left,right,a,b,x)+1)/2
            h,ht=evaluate(hcoef,local_x,b-a);h/=np.sqrt(2);ht/=np.sqrt(2)
            P,Pt=evaluate(pcoef,local_x,b-a);ang=h*(3*modes[None,:,None])
            tau=coordinate(left,right,lo,hi,x); cc=bank.coeff(index)
            coeff=np.einsum("tk,ckn->tcn",np.column_stack([np.ones_like(tau),tau,tau*tau,tau**3]),cc)
            oldP=np.empty_like(P);source=np.empty_like(P)
            abscoef=abs(cc).sum(axis=1)
            A=(2*abscoef.sum(axis=1)-abscoef[:,0])*(1+1e-10)+1e-140
            H=norm(h,1)*np.sqrt(2);T=norm(ht,1)*np.sqrt(2);G=norm(ang,1)*np.sqrt(2)
            pe=(A[0]*(et+3e-13*T)+A[1]*(ea+3e-13*G))*(1+1e-10)+1e-135
            qe=(A[1]*(et+3e-13*T)+A[2]*(ea+3e-13*G))*(1+1e-10)+1e-135
            ve=A[3]*(eh+3e-13*H)*(1+1e-10)+1e-135
            for k in range(9):
                d,st,sr,g,v=even_fourier_tables(coeff[k],modesall,modes)
                oldP[k]=d@ht[k]+st@h[k]
                source[k]=v@h[k]+freq[:,None]*(sr@ht[k]+g@h[k])
            sm=source[:,0];sp=basis@sm
            P[:,0]=pm+width/2*prim@sp
            meanerr=pmerr+width*(18*np.max(ve,axis=0)+1.2e-10*np.max(abs(sm),axis=0))+2.e-14*abs(pm)
            pmerr=(pmerr+width*(np.max(ve,axis=0)+1.e-12*np.max(abs(sm),axis=0))+
                   4.e-15*(abs(pm)+width*np.max(abs(sm),axis=0)))*(1+1e-13)+1e-140
            pm+=width*sp[0]
            rp=oldP-P;rs=Pt-source;rs[:,0]=0.
            def ln(z,m):
                return np.sqrt(width/2*np.einsum("t,m,tmq,tmq->q",w,m,z,z,optimize=True))*(1+1e-11)+1e-140
            rt=np.sqrt(width)*(1+1e-12);two=np.full(len(modes),2.)
            hh=ln(h,two)+rt*eh;pp=ln(ht,two)+rt*et;aa=ln(ang,two)+rt*ea
            delta,dd=correction(hdr[2:6])
            d0,ca,ell,dmax,dc=bounds(cc,hdr,coordinate(left,right,lo,hi,-1.)-2e-14,
                    coordinate(left,right,lo,hi,1.)+2e-14,delta,dd,(nodes[-1],left,right))
            erP=np.max(pe,axis=0)+meanerr+pvError
            dp=ln(rp,mass)+rt*erP+delta[0]*pp+delta[1]*aa
            dpt=ln(rp,mass*freq**2)+rt*freq[-1]*erP+dd[0]*pp+dd[1]*aa+3*modes[-1]*(delta[0]*pp+delta[1]*aa)
            qspec=ln(rs[:,1:],mass[1:]/freq[1:]**2)+rt*(pdivError+np.max(ve,axis=0)/3+np.max(qe,axis=0))
            dq=qspec+delta[1]*pp+delta[2]*aa
            qtspec=ln(rs,mass)+rt*(pdtError+np.max(ve,axis=0)+freq[-1]*np.max(qe,axis=0))
            dqt=qtspec+dd[1]*pp+dd[2]*aa+3*modes[-1]*(delta[1]*pp+delta[2]*aa)
            vv=delta[3]*hh
            radial=dp**2/d0
            far=right<=nodes[-1]-thresholds
            if np.any(far):
                if ell<=0:raise ValueError("uncovered angular energy")
                energy[far]+=(radial+(dq+ca*dp)**2/ell+(vv+1.276*dp)**2/(.00275*d0))*(1+1e-10)
            rr=(dqt+ca*dpt+dc*dp+vv+1.276*dp)*(1+1e-10)
            energy[~far]+=radial*(1+1e-10)
            trace[~far]+=1.06*rt*rr
            zero[~far]+=1.06*np.sqrt((nodes[-1]-left+4.e-13)/.0215)*rt*rr
            parts.append([left,right]);prices.append(np.stack((dp,dq,dpt,dqt,vv)))
            left=right
            if right==hi:index+=1
    tip=pressure[-1,-1].copy();tip[0]=pm
    kink=norm(tip*np.sqrt(mass)[:,None])+pmerr
    pad=4e-13;nf=3*starts
    dp=5.46*nf+kink
    tv=2e4*dp+40.*nf**2+1e6*nf+5.12*(freq[-1]*kink+1e5*nf+5.46*nf**2)
    energy+=pad*dp**2/.0215
    zero+=1.06*pad*np.sqrt(pad/.0215)*(tv+300+1.276*dp)
    trace+=1.06*pad*(tv+300+1.276*dp)
    R=(np.sqrt(energy)+zero)*(1+1e-8)+1.e-99
    F=(20.98694*R+trace+pmerr)*(1+1e-8)+1.e-99
    r=np.min(R,axis=0);fr=np.min(F,axis=0)
    pair=(np.outer(r,r)+gramFee+np.maximum(arithmetic,arithmetic.T)+1e-10)*(1+1e-8)
    tip[1:]*=np.sqrt(2)
    out.mkdir(parents=True,exist_ok=True)
    f=out/'angularly-equilibrated-south.npz'
    np.savez_compressed(f,pressure=tip,gram=gram,formRadius=pair,residual=r,wholePressureRadius=fr,
                        cuts=thresholds,allResidual=R,allWhole=F,prices=prices,slabs=parts,
                        trialPressure355=pressure[:,:,:,8],knots=knots,nodes=nodes)
    print('ANGULARLY_EQUILIBRATED_SOUTH',json.dumps({'sha256':digest(f),'rows':len(parts),
          'r':r.tolist(),'errors355':pair[:,8].tolist(),'whole355':float(fr[8]),'choice':thresholds[np.argmin(R,axis=0)].tolist(),
          'r355':R[:,8].tolist(),'pressure355':tip[347:364,8].tolist(),'gram355':gram[:,8].tolist()}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('root','trial','prior','out'):p.add_argument(key,type=Path)
    run(**vars(p.parse_args()))
