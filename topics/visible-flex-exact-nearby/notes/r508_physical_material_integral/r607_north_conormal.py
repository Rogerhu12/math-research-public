"""Northern physical Dirichlet column with reflected signed material time and complete polar tests."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import solveh_banded
from r607_south_physical_dtn import CollarBank, MODES, LAUNCHES, element, shapes, digest
from r607_south_conormal_witness import (antiderivative, coordinate, even_fourier_tables,
        gauss_certificate, markov_tail, norm, polynomial_radii)
from r607_south_angular_pressure import make_pressure, evaluate


class NorthBank:
    """Pull MTERM001 to s=-tau, with the mixed variational row changing sign."""
    def __init__(self,archive,left,right):
        self.original=CollarBank(archive,-right,-left)
        self.files=self.original.files
        self.rows=[((-v[0][1],-v[0][0],*v[0][2:]),) for v in self.original.rows[::-1]]
        self.starts=np.array([v[0][0] for v in self.rows])
        self.last=None

    def coeff(self,i):
        if self.last!=i:
            self.data=self.original.coeff(len(self.rows)-1-i).copy()
            self.data[:,1::2]*=-1.
            self.data[1]*=-1.
            self.last=i
        return self.data


def northern_trial(root,out):
    # Assemble the immutable P4 variational blocks directly into an SPD band.
    # All interior modes and the two literal boundary traces are retained.
    nodes=np.linspace(-6.23092033107969-1/16,-6.23092033107969,129)
    bank=NorthBank(root,nodes[0],nodes[-1])
    knots,basis=shapes()
    modes=MODES; nm=len(modes); p=len(knots)-1
    n=(p*(len(nodes)-1)+1)*nm; block=(p+1)*nm
    band=np.zeros((block,n))
    inc=(modes[:,None]==LAUNCHES).astype(float)
    rhs=np.zeros((n,len(LAUNCHES)))
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        M=element(bank,a,b,basis);first=i*p*nm
        for d in range(block):
            band[d,first:first+block-d]+=np.diagonal(M,offset=-d)
        if i==len(nodes)-2:
            rhs[first:first+block]-=M[:,-nm:]@inc
    values=np.zeros_like(rhs);values[-nm:]=inc
    values[nm:-nm]=solveh_banded(band[:,nm:-nm],rhs[nm:-nm],lower=True,check_finite=True)
    literal=values.reshape(-1,nm,len(LAUNCHES))[p*np.arange(len(nodes)-1)[:,None]+np.arange(p+1)[None,:]]
    out.mkdir(exist_ok=True,parents=True)
    trial=out/"north-turn-trial-fields.npz"
    np.savez_compressed(trial,nodes=nodes,local=knots,modes=modes,launches=LAUNCHES,trial=literal,
                        bank=json.dumps(bank.files,sort_keys=True))
    return trial


def north_correction(op):
    # R614 northern middle, compared to the original RAW four signed cubics.
    geom=np.array([4.99e-10,8.06e-10,4.82e-8,.001026])
    t,dt=markov_tail(np.array([157.,12.3,36.3,130.]))
    low=11*np.asarray(op)+t
    return ((low+t+geom)*(1+1e-10),
            (2124*low+dt+np.e*geom*np.log(1e9/geom)/.004)*(1+1e-10))


def north_bounds(coeff,head,lo,hi,delta,dd,ends):
    mid=(lo+hi)/2;rad=(hi-lo)/2
    center=np.array([1.,mid,mid*mid,mid**3])@coeff[0]
    err=rad*np.sum(np.arange(4)[:,None]*abs(coeff[0]),axis=0)+2e-13*np.sum(abs(coeff[0]),axis=0)+1e-140
    lo_d=-center[0]-err[0]-2*np.sum(abs(center[1:])+err[1:])-delta[0]
    Dlo=max(.0185,lo_d*(1-1e-10)-1e-125)
    Dhi=min(26.,(abs(center[0])+err[0]+2*np.sum(abs(center[1:])+err[1:]))*(1+1e-12)+delta[0])
    Ehi=min(2.37,2*np.sum(abs(coeff[1]))*(1+1e-10)+delta[1])
    c=min(5.97,Ehi/Dlo)*(1+1e-10)
    v=coeff[3,:,0]
    v0=np.dot([1,mid,mid*mid,mid**3],v)-rad*np.dot(np.arange(4),abs(v))-2e-13*np.sum(abs(v))
    K=max(0.,(v0-11*head[5]-1e-16)/(2*1.851**2*.839)-2.15e-9)
    if ends[0]-ends[1]<.005999:
        K=max(K,.63*max(0.,ends[0]-ends[2]))
    grad=2*np.sum(abs(coeff[:2])*(3*np.arange(len(center)))[None,None,:],axis=(1,2))*(1+1e-11)+dd[:2]
    dc=min(2e4,(grad[1]+c*grad[0])/Dlo*(1+1e-10))
    return Dlo,c,K/36.1,Dhi,dc


def certify(root,trial,out):
    with np.load(trial,allow_pickle=False) as t:
        nodes,local,modes,starts,fields=[t[n] for n in ("nodes","local","modes","launches","trial")]
        bank=NorthBank(root,nodes[0],nodes[-1])
        if len(bank.files)!=24 or bank.files!=json.loads(str(t["bank"])):raise ValueError("wrong signed bank")
    if not (nodes[-1]==-6.23092033107969 and np.all(np.diff(nodes)>0) and local[0]==0 and local[-1]==1 and
            np.all(fields[0,0]==0) and np.array_equal(fields[1:,0],fields[:-1,-1]) and
            np.array_equal(fields[-1,-1],(modes[:,None]==starts).astype(float))):raise ValueError("wrong northern trace")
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
    gram=np.zeros((len(starts),len(starts)));gramFee=np.zeros_like(gram);arithmetic=np.zeros_like(gram)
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
                qhat=sr@ht[k]+g@h[k]
                val=v@h[k]
                source[k]=val+freq[:,None]*qhat
                gram+=width*w[k]*(oldP[k,modes].T@ht[k]+qhat[modes].T@ang[k]+val[modes].T@h[k])
                for vec,magn,er,other in ((oldP[k],T[k],pe[k],et),(qhat,G[k],qe[k],ea),(val,H[k],ve[k],eh)):
                    nvec=norm(vec*np.sqrt(mass)[:,None])
                    arithmetic+=width*w[k]/2*(np.outer(er,magn+other)+np.outer(nvec,other)+8e-13*np.outer(nvec,magn))*(1+1e-10)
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
            delta,dd=north_correction(hdr[2:6])
            gramFee+=(delta[0]*np.outer(pp,pp)+delta[1]*(np.outer(pp,aa)+np.outer(aa,pp))+
                     delta[2]*np.outer(aa,aa)+delta[3]*np.outer(hh,hh))*(1+1e-10)
            d0,ca,ell,dmax,dc=north_bounds(cc,hdr,coordinate(left,right,lo,hi,-1.)-2e-14,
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
                energy[far]+=(radial+(dq+ca*dp)**2/ell+(vv+3.043*dp)**2/(.00277*d0))*(1+1e-10)
            rr=(dqt+ca*dpt+dc*dp+vv+3.043*dp)*(1+1e-10)
            energy[~far]+=radial*(1+1e-10)
            trace[~far]+=rt*rr
            zero[~far]+=np.sqrt((nodes[-1]-left+3.5e-12)/.0185)*rt*rr
            parts.append([left,right,dmax,dc]);prices.append(np.stack((dp,dq,dpt,dqt,vv)))
            left=right
            if right==hi:index+=1
    tip=pressure[-1,-1].copy();tip[0]=pm
    kink=norm(tip*np.sqrt(mass)[:,None])+pmerr
    pad=3.5e-12;nf=3*starts
    dp=2.37*nf+kink
    tv=2e4*dp+40.*nf**2+1e6*nf+5.97*(freq[-1]*kink+1e5*nf+2.37*nf**2)
    energy+=pad*dp**2/.0185
    zero+=pad*np.sqrt(pad/.0185)*(tv+300+3.043*dp)
    trace+=pad*(tv+300+3.043*dp)
    gramFee+=pad*(40.*np.outer(nf,nf)+300.)
    gram=(gram+gram.T)/2
    # Time is oriented outwards. Physical t is the distance below the true turn.
    # Its gap above the trial endpoint is paid both here and in the support test.
    controls=[]
    def trace_control(T):
        early=nodes[-1]-T-1e-12
        nearby=[p for p in parts if p[1]>=early]
        integral=(sum(max(0.,p[1]-max(p[0],early))*p[3] for p in nearby)+pad*2e4)*(1+1e-9)+1e-10
        if integral>300:raise ValueError("unresolved drift Jacobian")
        D=max(max(p[2] for p in nearby),pad_d)
        return integral,D
    pad_d=26.
    last=bank.rows[-1][0]
    if last[1]>=nodes[-1]+1e-11:
        pad_d=min(26.,2*np.sum(abs(bank.coeff(len(bank.rows)-1)[0]))*(1+1e-10)+north_correction(last[2:6])[0][0])
    for width in (.00007,.0002,.0005,.001,.002,.003,.004,.0059):
        integral,D=trace_control(width)
        E=np.exp(integral)*(D/width+1e5*width**2/12+300*width/3)+1.399
        controls.append([width,integral,D,np.sqrt(E)*(1+1e-8)])
    port=min(800.,min(p[3] for p in controls))
    flow=np.array([np.exp(trace_control(t+pad)[0]/2+3.043*(t+pad))*(1+1e-8) for t in thresholds])[:,None]
    R=(np.sqrt(energy)+flow*zero)*(1+1e-8)+1.e-99
    F=(port*R+flow*trace+pmerr)*(1+1e-8)+1.e-99
    r=np.min(R,axis=0);fr=np.min(F,axis=0)
    pair=(np.outer(r,r)+gramFee+np.maximum(arithmetic,arithmetic.T)+1e-10)*(1+1e-8)
    tip[1:]*=np.sqrt(2)
    out.mkdir(parents=True,exist_ok=True)
    f=out/'north-angular-pressure.npz'
    np.savez_compressed(f,pressure=tip,gram=gram,formRadius=pair,residual=r,wholePressureRadius=fr,
                        cuts=thresholds,allResidual=R,allWhole=F,prices=prices,slabs=parts,
                        trialPressure355=pressure[:,:,:,8],knots=knots,nodes=nodes,extensionChoices=controls,
                        modelFee=gramFee,roundoff=arithmetic,launches=starts,order=modesall,trialSHA=digest(trial))
    print('NORTH_FULL_CONORMAL',json.dumps({'sha256':digest(f),'trialSHA':digest(trial),'rows':len(parts),
          'r':r.tolist(),'errors355':pair[:,8].tolist(),'whole355':float(fr[8]),'extension':port,
          'r355':R[:,8].tolist(),'pressure355':tip[347:364,8].tolist(),'gram355':gram[:,8].tolist(),
          'actualGram355':(gramFee+np.maximum(arithmetic,arithmetic.T))[:,8].tolist()}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument("bank",type=Path);p.add_argument("out",type=Path)
    args=p.parse_args()
    trial=northern_trial(args.bank,args.out)
    certify(args.bank,trial,args.out)
