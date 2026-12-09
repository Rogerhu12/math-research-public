"""Recover a cellwise radial complement and mixed-energy bound from existing signed graphs."""
import argparse
import gzip
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from material_terminal_all_radial_recovery import (
    N, add_shell, eight_from_riesz, flux_recover, held_jets, unconditioned_traces)
from material_terminal_calibrated_cut_and_volume import sample_residual
from material_terminal_complete_angular_sweep import combine_port,radial_weights
from material_terminal_complete_element_observations import SAMPLES
from material_terminal_cut_adjoint_prices import YZ,first,load_tube,tube
from material_terminal_positive_cell_energies import J,M,STRIPS,TRIAL,UP
from material_terminal_selected_interface_gram import solve


# R618 original gate 147615478791, its zero-complement field 9 and the two
# explicitly calibrated mean columns. These are derivative-dual quantities.
CONTROL_Z=(3.350931e-12+1.533*(1.531e-9+3.64e-10+3.3e-11+1.47e-14)+
           3.358096e-11*6.272164e-6+1.002192e-11*2.031431e-5)*UP
SOURCE_Z=(8.84e-16+1.349704e-8*CONTROL_Z)*UP


def transforms():
    rows=[]
    for s in SAMPLES:
        x=2*s-1;p=[Fraction(1),x]
        for k in range(2,7):p.append(((2*k-1)*x*p[-1]-(k-1)*p[-2])/k)
        rows.append(p)
    inv=solve(rows,[[Fraction(i==j) for j in range(7)] for i in range(7)])
    return np.abs(np.array(inv,float))*UP


def observations(low,high):
    records=[{},{}];keys=('P0','P1','Y0','Y1','fourier','ferr','rowRadius','errors','field','negative')
    sz=[];sig=[];rho=[]
    if not np.array_equal(low['nodes'],high['nodes']):raise ValueError('different meridional interval')
    for i in range(7):
        for a,f in enumerate((low,high)):
            records[a]={k:f[k+str(i)] for k in keys};records[a]['gram']=f['gram']
        l,r=records
        mean=np.sqrt(sum(combine_port(l,r,sgn,mean_only=True) for sgn in (-1,1)))*UP
        margin=.49*(min(1.3e-9-3e-10-float(l['field']),1.003e-7-9e-8-float(r['field']))-3e-11)
        reserve=4.79154174e-10
        shift=margin-.49*reserve-2.253431e-10-4e-15
        if shift<=0:
            reserve=2.43e-10;shift=margin-.49*reserve-2.253431e-10-4e-15
        if shift<=0:raise ArithmeticError('unverified physical Schur shift')
        sz.append(mean);sig.append(shift*(1-1e-10));rho.append(reserve)
    w=np.hypot(1,J);weights=np.array([[J**(2*k)*np.cosh(2*J*b) for k in range(3)] for b in STRIPS])
    ordinary=np.sqrt((weights/w).max(axis=2))*UP
    return sample_residual(np.array(sz),ordinary,np.array(sig)[:,None,None],np.array(rho)[:,None,None])


def norm(A,start,h):
    return np.sqrt(h*np.sum(A[start:]**2/(2*np.arange(start,7)+1)))*UP


def derivative(A,start,h):
    coeff=np.array([(2/h)*(2*j+1)*sum(A[j+1::2]) for j in range(6)])
    return np.sqrt(h*np.sum(coeff[start:]**2/(2*np.arange(start,6)+1)))*UP


def cell_zero(h,points,t,c0,coercive,unconditioned,T,change):
    g=t['G'];C=np.array(t['C']);energy=unconditioned
    # The signed value term acting on z itself remains in the form.
    coercive=(coercive-c0[2]*(h/11)**2*UP)-1e-13
    E=energy.copy()
    rtheta=N*h/11*UP
    # The derivative complement can be radially coercive even on the
    # hyperbolic open band, because both zero trace and the P4 moments vanish.
    dabs=g['D0']+g['chi']*g['J']*t['F'][1]/.242
    radial_lower=g['amin']-UP*(2*g['E']*rtheta+dabs*rtheta*rtheta+c0[2]*(h/11)**2)-1e-13
    # Twelve different observations control each actual angular polynomial.
    real=np.zeros((7,4))
    for d in range(4):
        for q in range(7):
            vals=[]
            for a,strip in enumerate(STRIPS):
                for k in range(3):
                    if d<k:continue
                    ratio=J**(d-k)/np.sqrt(np.cosh(2*J*strip))
                    vals.append(points[q,a,k]*ratio.max())
            real[q,d]=min(vals)*UP
    shape=T@real*UP
    drift=C[:,0]+change*UP
    A,E0,D=drift;Ec,Dc=C[1:3,1]
    grad0=0.;detail=[];projected=[]
    for k in range(2):
        v,a=shape[:,k],shape[:,k+1]
        p=min(derivative(v,0,h),energy[k])*UP
        q=norm(a,0,h)
        projected.append(p)
        def defect(v,a,p,q,da,de,dd,me,md):
            # z' is orthogonal to P5; z and its angular derivative to P4.
            r=da*p+de*q+me*norm(a,6,h)
            s=de*p+me*min(p,derivative(v,5,h))+dd*q+md*norm(a,5,h)
            return r,s
        rp,sa=defect(v,a,p,q,A,E0,D,Ec,Dc)
        vv=c0[2]*norm(v,0,h)
        source=SOURCE_Z*N**k*UP
        port=np.sqrt(h)*(c0[4]+h/11*c0[5])*N**k*UP
        comm=0.;rad_comm=0.
        if k:
            # Split d_theta M against the projected y and its complementary part.
            v0,a0=shape[:,0],shape[:,1]
            p0=min(derivative(v0,0,h),energy[0])*UP;q0=norm(a0,0,h)
            cp,cs=defect(v0,a0,p0,q0,2*N*A,2*N*E0,2*N*D,C[1,2],C[2,2])
            comm=cp+min(1.,rtheta)*cs+c0[3]*grad0
            rad_comm=cp+rtheta*cs+c0[3]*grad0*np.hypot(1.,rtheta)
            vv+=2*N*c0[2]*(norm(v0,0,h)+h/11*grad0)
        base=source+port+rp+h/11*vv
        val=base+min(1.,rtheta)*sa+comm
        rval=base+rtheta*sa+rad_comm
        if radial_lower>0:E[k]=min(E[k],rval/radial_lower*UP)
        if coercive>0:
            gnorm=val/coercive*UP
            E[k]=min(E[k],gnorm)
        # The global derivative-complement estimate is independent of local
        # positivity; angular differentiation costs N on the same subspace.
        E[k]=min(E[k],N**k*YZ)
        if k==0:
            grad0=min(np.hypot(1,N*h/11)*E[0],val/coercive if coercive>0 else np.inf)*UP
        detail.append([source,port,rp,sa,vv,comm,coercive,val,radial_lower,rval])
    return E*UP,np.asarray(detail),np.asarray(projected)*UP


def interpolate(h,points,z,trial,coef,rate):
    # Each row prices the same 256 physical time subintervals.
    p=points+trial
    mean=(coef@p.reshape(7,12)).reshape(256,4,3)*UP
    for a,strip in enumerate(STRIPS):
        fac=np.sqrt(np.cosh(2*J*strip))
        for k in range(3):
            a0=np.max(fac*J**k)*z[0]
            if k:
                a0=min(a0,np.max(fac*J**(k-1))*z[1])
            # The projected polar trial can have a complementary part on the
            # two physical boundary cells. All other displayed trials are P6.
            mean[:,a,k]+=np.sqrt(h*rate)*a0*UP
    return mean.max(axis=0)*UP


def uniform_sums(mean):
    wt=np.array([[M*J**(2*k)*np.cosh(2*J*b) for k in range(3)] for b in STRIPS]).reshape(12,-1)
    tar=np.array([[J**k*np.cosh(J*b) for k in range(3)] for b in STRIPS]).reshape(12,-1)
    A=wt/(mean.ravel()[:,None]**2)
    best=np.full(12,np.inf)
    for i in range(12):
        for j in range(i+1):
            for alpha in (0.,.0625,.25,.5,.75,.9375,1.):
                den=(1-alpha)*A[i]+alpha*A[j]
                ok=den>0
                legal=~np.any((tar>0)&(~ok)[None,:],axis=1)
                inv=np.zeros_like(den);inv[ok]=1/den[ok]
                fresh=np.sqrt((tar*tar)@inv)
                best[legal]=np.minimum(best[legal],fresh[legal])
    return best.reshape(4,3)*UP


def run(root,out):
    base=json.loads(gzip.decompress(first(root,'full-material-coefficient-budgets.json.gz').read_bytes()))
    nodes=np.array(base['nodes']);items=base['rows']
    old=np.load(first(root,'true-positive-cell-energy.npz'),allow_pickle=False)
    trial=np.load(first(root,'actual-seven-shape-trial.npz'),allow_pickle=False)
    if not np.array_equal(old['nodes'],nodes) or not np.array_equal(trial['nodes'],nodes):
        raise ValueError('different physical cell clock')
    low={int(q.stem.split('-')[-1]):q for q in (root/'low').rglob('graph--1-*.npz')}
    high={int(q.stem.split('-')[-1]):q for q in (root/'high').rglob('graph-1-*.npz')}
    part=sorted(set(low)&set(high))
    if not part or np.any(np.diff(part)!=1):raise ValueError('missing common cell')
    coef,rate=radial_weights();T=transforms()
    point=[];zero=[];prices=[];sup=[];means=[];terms=[]
    hull=load_tube(root,nodes)
    old_energy=old['energy'];cs=old['coefficients'];press=old['pressure'];original=old['physical']
    fallback,average,edges=unconditioned_traces(nodes)
    for i in part:
        with np.load(low[i],allow_pickle=False) as a,np.load(high[i],allow_pickle=False) as b:
            if not np.array_equal(nodes[i:i+2],a['nodes']):raise ValueError('incorrect matched cells')
            s=observations(a,b)
        t=items[i];h=nodes[i+1]-nodes[i];g=t['G'];C=np.array(t['C'])
        change=np.array([g['dA'],g['dE'],g['dD']+g['chi']*g['J']*t['F'][1]/.242])
        south=nodes[i+1]<.51
        if south or nodes[-1]-nodes[i]<.51:
            change=np.minimum(change,tube(hull,nodes,i,south)[:3])
        z,terms_i,poly=cell_zero(h,s,t,cs[i],cs[i,0],old_energy[i],T,change)
        # P(L) is a retained trial. Its difference from the physical zero-height
        # lift uses its original true derivative-dual projection allowance.
        polar=3.91701e-17 if i in (0,4118) else 0.
        zfull=(z+polar*np.array([1.,N]))*UP
        packed=trial['l2'][i]
        m=interpolate(h,s,zfull,packed,coef,rate)
        ss=uniform_sums(m)
        HH,L,R=add_shell(np.minimum(average[i],m),s[0]+packed[0],s[-1]+packed[-1],g)
        SH,_,_=add_shell(np.minimum(fallback[i],ss),edges[i],edges[i+1],g)
        vv=flux_recover(t['B'],g,C,t['F'],h,HH,L[0],R[0],t['split'],return_terms=True)
        # The angularly projected polar lift has separate zero-end remainder;
        # all calibrated scalar pieces away from the two physical cuts are P6.
        known=np.array([derivative(T@packed[:,0,d]*UP,0,h) for d in (0,1)])
        known=np.minimum(TRIAL*np.array([1.,N]),known+polar*np.array([1.,N]))
        held=held_jets(0,g)
        E=(poly+z+known+np.sqrt(h)*(held[1]+held[2])*g['w']*np.array([1.,9.]))*UP
        rt=np.sqrt(h)
        pp=UP*(vv['A']*E[0]/rt+2*vv['g0']+h*vv['r0']+vv['iv']+N*vv['de']*rt*E[0])
        pu=min(press[i,0],vv['U0'],pp/vv['amin']*UP)
        pq=UP*(vv['A']*E[1]/rt+2*(vv['g10']+vv['a1']*pu)+h*vv['r10']+
              N*vv['iv']+N*N*vv['de']*rt*E[0])
        pv=min(press[i,1],vv['U1'],pq/vv['amin']*UP)
        rad,_,extra=flux_recover(t['B'],g,C,t['F'],h,HH,L[0],R[0],t['split'],carried=(pu,pv))
        u,v,rr,st,tt=rad;jet=[]
        for j,b in enumerate(STRIPS):
            slots=eight_from_riesz(u,v,rr,st,tt,SH[j],b,g['w'],g['iw'],g['u'])
            if t['split'] is not None:
                term,rest,_,tail=t['split'];other,fixed,amp,aux=extra
                q=g['J']*rest+(fixed+aux)*g['iw']**2+g['J']*amp*t['F'][1]+g['Amax']*tail
                k=np.sqrt(355+np.cosh(2*J[1:]*b).sum())*UP
                slots[3]=min(slots[3],UP*(np.exp(N*b)*term+k*(other+q)/g['amin']))
            jet.append(np.minimum(original[i,j],UP*(slots+held_jets(b,g))))
        point.append(s);zero.append(z);terms.append(terms_i);sup.append(ss);means.append(m);prices.append(jet)
    out.mkdir(exist_ok=True,parents=True)
    live=np.asarray(prices);real=live[:,0].max(axis=1);passed=np.array(part)[real<.001]
    for a in (live,point,zero,means,terms):
        if not np.isfinite(a).all():raise ArithmeticError('unpriced input')
    np.savez_compressed(out/'local-projected-source.npz',indices=part,nodes=nodes,cases=terms,
        projected=point,zero=zero,mean=means,physical=live,uniform=sup)
    report={'range':[part[0],part[-1]],'count':len(part),'passed':passed.tolist(),
        'max':live[:,0].max(axis=0).tolist(),'southOrNorthFirst':live[0,0].tolist(),
        'southOrNorthLast':live[-1,0].tolist(),'smallest':float(min(real)),
        'bestCell':part[int(np.argmin(real))],'minZ':np.min(zero,axis=0).tolist()}
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print('ACTUAL_RETAINED_AND_LOCAL_COMPLEMENT',json.dumps(report),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.root,a.out)
