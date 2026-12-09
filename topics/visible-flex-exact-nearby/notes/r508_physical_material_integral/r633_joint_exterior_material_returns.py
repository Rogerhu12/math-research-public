"""Measure both exterior terms of the Hessian identity on one signed angular matrix."""
import argparse
import json
from pathlib import Path

import numpy as np

from r633_symmetric_material_band_return import (
    fit, at, multiply, op, norm_symmetric, complex_co, real_co, vcoeff, kernel,
    FLOAT_FEE, K, KA, KU, BAND, OUT, UP, TINY, measure)
from r633_frozen_raw_coefficients import checked

MEASURED='cc8450f85c7f2ab62a5d10cdec47f53fffafc6a7cdc561ffe27f9a82c7ff467a'
# Strict outward rows in the complete original weighted angular note at e4790189.
ORIGINAL_Q={
    3031: (82.411404,42.73603),
    3032: (69.987258,66.705772),
    3033: (89.263991,88.493609),
    3034: (100.193537,104.318478),
    3035: (100.688617,113.933607),
    3036: (82.552394,109.233153),
    3037: (76.834202,111.856219),
    3038: (59.963639,99.904625),
    3039: (51.108436,83.554273),
    3076: (142.601243,104.155247),
    3077: (144.64594,102.6088),
    3078: (140.934938,100.266567),
    3079: (134.123206,97.828363),
    3080: (126.828637,96.563474),
    3081: (121.04048,95.7582),
    3082: (124.963153,98.117559),
    3083: (120.256105,94.672439),
    3084: (126.915181,103.332472),
}
J=np.arange(355);FREQ=3*J
M=np.where(J==0,1.,.5)
LOW=np.arange(355-BAND);HIGH=np.arange(355-BAND,355)
EXTERIOR=np.arange(355,355+OUT)


def co_mul(c,odd,d,other):
    return real_co(np.convolve(complex_co(c,odd),complex_co(d,other)),odd^other)


def cos_op_sine(c,k,j):
    k=np.asarray(k)[:,None];j=np.asarray(j)[None,:]
    return .5*(at(c,abs(k-j))-at(c,k+j)+(k==j)*c[0])


def four_slots(q):
    """Input q controls are signed unnormalized cosine and sine amplitudes."""
    t,s=q
    return (-FREQ*t,FREQ*s,t,s)


def second_trial(tb,sb,tiny,coeff,err,am,ea,amin,amax,dr,pp,alpha,prior):
    parity=(1,0,0,1)
    data=four_slots((tb,sb))
    ratio=[coeff[i] for i in (0,1,5,6)]
    raw=[co_mul(am,0,v,k)[:KA+1] for v,k in zip(ratio,parity)]
    # rfit uses the initial ratio, while R0 fits the numerator after
    # multiplication by a0. Only the first 32 material orders enter R0.
    p=sum(co_mul(v,k,q,k) for v,q,k in zip(ratio,data,parity))
    r0=sum(co_mul(v,k,q,k) for v,q,k in zip(raw,data,parity))
    u_system=np.linalg.solve(pp,np.sqrt(M)*r0[:355])
    u=u_system/np.sqrt(M)
    a0u=co_mul(am,0,u,0)
    rem=r0-a0u
    e0=rem.copy();e0[:355]=0
    pminus=p.copy();pminus[:355]-=u
    # eta = a(r_true-p)+(a-a0)(p-u)+(a0p-R0)+P(R0-a0u).
    # Then e-e0=eta-a(PaP)^-1P eta; P e0=0 by construction.
    known=co_mul(am,0,p,0)
    known[:len(r0)]-=r0
    known[:355]+=rem[:355]
    qsum=np.array([np.sum(abs(v)) for v in data])
    rbound=float(np.dot(dr,qsum)+(1062*sum(np.sum(abs(v)) for v in ratio[:2])+
                                   sum(np.sum(abs(v)) for v in ratio[2:])+sum(dr)*1062)*tiny)
    # Standard floating dot operations, products and division by sqrt(m_j).
    # u is a chosen floating polynomial. Its full P residual is included above.
    rnd=FLOAT_FEE*(1+np.sum(abs(am)))*(1+np.sum(abs(u))+np.sum(abs(p))+
                sum((1+np.sum(abs(v)))*x for v,x in zip(ratio,qsum)))
    unknown=(amax*rbound+ea*np.sum(abs(pminus))+rnd)*UP+TINY
    enorm=float(np.sum(abs(e0)))*UP+TINY
    knownP=np.linalg.norm(np.sqrt(M)*known[:355])
    # In the smallness estimate for Q(a y), any scalar multiple of y drops out.
    acond=amax/amin
    weightOsc=(amax-amin)/2
    # Q354 has L-infinity norm < 5.86 (whole-weak-test note, section 8).
    # unknown is a uniform bound; only the explicit finite known polynomial
    # is summed in coefficient l1. Q(a*y)=Q((a-constant)*y) for y in P.
    projected=(np.sum(abs(known[355:]))+5.86*unknown+
               5.86*weightOsc*np.sqrt(709)/amin*(knownP+unknown))
    unprojected=(np.sum(abs(known))+unknown+np.sqrt(709)*acond*(knownP+unknown))
    ee=(min(projected,unprojected)+rnd*(1+np.sqrt(709)*acond))*UP+TINY
    us=coeff[2:5];eu=(err[3]+max(err[2],err[4]))*UP+TINY
    uf=prior['Uref']
    uerr=eu+alpha*uf
    second_err=(ee*(1+alpha)*uf+enorm*uerr+(1+enorm)*(1+sum(np.sum(abs(v)) for v in us))*FLOAT_FEE)*UP+TINY
    mul=[co_mul(e0,0,v,k) for v,k in zip(us,(0,1,0))]
    # Modes 355..386 times material orders 0..32 yield only 323..418.
    # np.convolve has exact zeros outside this range (no FFT used).
    if any(np.any(m[:323]) or np.any(m[419:]) for m in mul):
        raise ValueError('nonzero forbidden angular frequency in the second trial')
    return mul,second_err,[ee,enorm,rbound,float(np.sum(abs(pminus))),float(knownP),unknown]


def test_matrix(mul,kr,jr):
    k=np.asarray(kr);j=np.asarray(jr);ks=k[k>0];js=j[j>0]
    return np.block([[multiply(mul[0],0,k,j),multiply(mul[1],1,k,js)],
                     [multiply(mul[1],1,j,ks).T,cos_op_sine(mul[2],ks,js)]])


def local_matrix(basis,vals,second,ar,da,g,rec,prior,force,qc):
    am,ea=fit(ar,0,KA,basis,first=prior['A_a']);ea=(ea+da)*UP+TINY
    amin=g['amin']/UP;amax=g['Amax']*UP
    schur,ds=kernel(am,amin,amax,ea)
    pp=multiply(am,0,J,J)
    coeff=[];err=[]
    for i,(z,k,d) in enumerate(zip(vals,(1,0,0,1,0,0,1),(K,K,KU,KU,KU,K,K))):
        c,e=fit(z,k,d,basis,second=second[i]);coeff.append(c);err.append(e)
    fc=3*force/g['W']*g['J']/amin*g['w']*UP
    dr=np.array([err[0],err[1],err[5]+1.54*fc,err[6]+.72*fc])
    dH=np.hypot(1062*dr[0]+dr[2],1062*dr[1]+dr[3])*UP
    dL=np.hypot(3*LOW[-1]*dr[0]+dr[2],3*LOW[-1]*dr[1]+dr[3])*UP
    rr=np.arange(355,355+K)
    r=np.column_stack([-multiply(coeff[0],1,rr,HIGH)*(3*HIGH)+multiply(coeff[5],0,rr,HIGH),
                        multiply(coeff[1],0,rr,HIGH)*(3*HIGH)+multiply(coeff[6],1,rr,HIGH)])
    sr=r.T@schur;nr=op(r)
    prod=FLOAT_FEE*(1+np.linalg.norm(r,'fro'))*(1+np.linalg.norm(schur,'fro'))
    u=coeff[2:5];eu=err[3]+max(err[2],err[4])
    t,s,tiny,_=qc
    alpha=rec['alpha']['alphaDelta'];uf=prior['Uref'];allrows=[]
    for i in range(2):
        rows=[]
        for tb,sb in zip(t[:,:,i],s[:,:,i]):
            vc,vs=vcoeff(u,tb,sb)
            qnorm=np.hypot(np.sum(abs(tb)),np.sum(abs(sb)))
            dy=((eu+alpha*uf)*qnorm+(1+alpha)*(uf+eu)*tiny[i]+FLOAT_FEE*(1+qnorm)*(1+sum(np.sum(abs(z)) for z in u)))*UP+TINY
            wh=np.column_stack([multiply(vc,0,EXTERIOR,HIGH),multiply(vs,1,EXTERIOR,HIGH)])
            wl=np.column_stack([multiply(vc,0,EXTERIOR,LOW),multiply(vs,1,EXTERIOR,LOW[1:])])
            hh=sr@wh;hl=sr@wl
            mu,de,state=second_trial(tb,sb,tiny[i],coeff,err,am,ea,amin,amax,dr,pp,alpha,prior)
            shl=test_matrix(mu,HIGH,LOW);sll=test_matrix(mu,LOW,LOW)
            # The pure high/high second matrix is exactly zero before roundoff.
            # HH differences <=127 and sums >=454 miss every mode of mu.
            hnorm=op(wh);lnorm=op(wl)
            eh=amax*(dH*(hnorm+dy)+nr*dy)+ds*nr*hnorm
            elh=amax*(dH*(lnorm+dy)+nr*dy+dL*(hnorm+dy))+ds*nr*lnorm
            ell=amax*dL*(lnorm+dy)
            mh=FLOAT_FEE*(1+np.linalg.norm(sr,'fro'))*(1+np.linalg.norm(wh,'fro'))+prod*hnorm
            ml=FLOAT_FEE*(1+np.linalg.norm(sr,'fro'))*(1+np.linalg.norm(wl,'fro'))+prod*lnorm
            dm=FLOAT_FEE*(1+sum(np.sum(abs(v)) for v in mu))*(1+len(J))
            # Matrices act on (g_low,g_high); the mixed coefficient is twice its block.
            hcenter=hh+hh.T;cross=hl-shl
            central=np.block([[-sll,cross.T],[cross,hcenter]])
            h=norm_symmetric(hcenter);l=norm_symmetric(sll);x=op(cross)
            cap=max(2*(ell+ml),2*(eh+mh))+(elh+ml)+de+dm
            by_ng=norm_symmetric(central)+cap
            # de*||g||^2 charges the model difference in one joint norm.
            # Triangle/row bounds are available per block for later energy restrictions.
            lprice=l+2*(ell+ml)+de+dm
            xprice=2*x+2*(elh+ml)+2*dm
            hprice=h+2*(eh+mh)+de+dm
            # de charges L^2+H^2; its mixed coefficient in this aggregate is zero.
            eig=(lprice+hprice+np.hypot(lprice-hprice,xprice))/2
            rows.append(dict(LL=lprice,LH=xprice,HH=hprice,all=min(by_ng,eig),
                         centerLL=l,centerLH=2*x,centerHH=h,centerFull=by_ng-cap,
                         separateLH=2*op(hl)+2*op(shl),secondError=de,secondDiagnostics=state))
        keys=('LL','LH','HH','all','centerLL','centerLH','centerHH','centerFull','separateLH','secondError')
        maxima={k:float(max(v[k] for v in rows)*UP+TINY) for k in keys}
        maxima['controls']=rows
        allrows.append(maxima)
    return dict(joint=allrows)


def main(root,cells):
    data=checked(root/'old-band.zip',MEASURED,'coupled-material-returns.jsonl')
    orig={row['cell']:row for row in map(json.loads,data.splitlines())}
    if set(orig)!=set(ORIGINAL_Q):raise ValueError('different ordered material cells')
    def action(basis,vals,second,ar,da,g,rec,prior,force,qc):
        result=local_matrix(basis,vals,second,ar,da,g,rec,prior,force,qc)
        cell=rec['cell']
        for i,row in enumerate(result['joint']):
            l,x,h=orig[cell]['combined'][i]
            second=(g['Amax']*(1+rec['alpha']['alphaDelta'])*prior['Uref']*ORIGINAL_Q[cell][i])*UP+TINY
            former=(l+h+np.hypot(l-h,x)+second)*UP+TINY
            row.update(oldSeparateFull=former,complete=min(former,row['all']))
        return result
    measure(root,cells,4096,joint=action)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('root',type=Path);parser.add_argument('cells',type=int,nargs='+')
    args=parser.parse_args();main(args.root,args.cells)
