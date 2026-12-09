"""Bound each Fourier coefficient of the positive Green equation throughout a physical collar."""
import argparse
from pathlib import Path
import json

import numpy as np

from material_terminal_positive_green_pressure import (
    CUTC, J, MEANS, N, PAY, SQ, STEP_ETA, U, inputs, local_rows, tube)
from material_terminal_projected_polar_products import CURRENT, install, price_products
from material_terminal_physical_robin_height import (
    four_kernels, plus, replace_by_measurements)
from material_terminal_positive_centered_pressure import shifted, tails


ORDER=np.arange(355)
SIGNED=np.arange(-708,709)
MASS=np.r_[1.,np.full(354,2.)]
REMAIN=[398,399,4116,4117]


def newest(root):
    def put(values,nodes):
        install(root)(values,nodes)
        seen=[]
        for item in (root/'projected').rglob('finite-band-polar-prices.npz'):
            with np.load(item,allow_pickle=False) as d:
                if not np.array_equal(d['nodes'],nodes):raise ValueError('different cell mesh')
                ix=d['indices'];p=d['physical']
                if p.shape!=(len(ix),8) or not np.isfinite(p).all() or np.any(p>values[ix]*PAY):
                    raise ValueError('incorrect projected price')
                values[ix]=np.minimum(values[ix],p);seen.extend(ix.tolist())
        if sorted(seen)!=CURRENT:raise ValueError('missing projected comparison')
    return put


def mode_bounds(v):
    # Complex coefficients for exp(3ij theta). Every coefficient is at most
    # the full angular L2 norm by the normalized Parseval identity.
    y=np.full(355,v[0])
    for k in range(1,len(v)):
        y[1:]=np.minimum(y[1:],v[k]/J[1:]**k)
    return y*PAY+1e-250


def cut_modes(side,centered,v,a):
    w=(.018316,.009734)[side]
    h=MEANS[side]
    ht=w*(2.634665e-9,4.616344e-9)[side]
    trace=np.sqrt(h*np.hypot(h,ht))*PAY
    e=(.00015,.00012)[side]*trace*(1+J**2)**.25
    if side==1:e+=16*STEP_ETA*.000034432437
    if centered:
        p=(2.734e-14,1.898e-14)[side]
        g=CUTC[side]*3.00001e-13/3
        ae=(.225620999,.143429934)[side]
        e+=a*p/1.04**ORDER+ae*g/1.01**ORDER
        e+=(abs(v['a']-a)+v['da'])*p+v['e']*g
    return e*PAY+1e-250


def product_table(row,v,component,constant):
    c=np.asarray(row['C'])
    if component==1:
        constant_gap=0.
        radius=c[1,1]*PAY
    else:
        med=v['a' if component==0 else 'd']
        constant_gap=abs(med-constant)
        # Includes the centered temporal excursion, all nonzero angular terms
        # and the separate operator error; retaining it here is conservative.
        radius=v['da' if component==0 else 'dd']
    y=np.full(len(SIGNED),radius)
    active=SIGNED!=0
    y[active]=np.minimum(y[active],c[component,2]/(3*np.abs(SIGNED[active])))
    y[~active]+=constant_gap
    return y*PAY+1e-250


def convolution(a,y):
    # Multipliers have degrees through 708. Target and trial have degree 354.
    sym=np.r_[y[:0:-1],y]
    return np.convolve(a,sym,mode='full')[1062:1417]*PAY


def matrices(nodes,idx,target,local,edge,extra,side):
    rev=side==1
    if rev:idx=idx[::-1]
    # Use exact binary endpoints for all centers. Cumulative length errors,
    # each at most three endpoint ulps, are avoided by these differences.
    x=(nodes[idx[0]+1]-nodes[np.r_[idx[0]+1,idx]]) if rev else nodes[np.r_[idx,idx[-1]+1]]-nodes[idx[0]]
    L=x[-1];a=local[target]['a'];d=local[target]['d'];k=J[1:]*np.sqrt(d/a)
    rho=0. if side is None else (.225620999,.143429934)[side]/np.sqrt(a*d)
    b=-1. if side is None else (1-rho)/(1+rho)
    den=-np.expm1(-2*k*L) if side is None else 1+b*np.exp(-2*k*L)
    left=idx[0]+(1 if rev else 0);right=idx[-1]+(0 if rev else 1)
    def edge_modes(j):
        h=mode_bounds(edge[j,0])
        if j in (0,4119):
            m=int(j==4119);z=np.r_[MEANS[m],CUTC[m]*U[m]/(1.01**ORDER[1:]*J[1:]*(J[1:]-1.003))]
            h=np.minimum(h,z*PAY)
        if extra is not None:h+=mode_bounds(extra[j])
        return h*PAY
    hl,hr=edge_modes(left),edge_modes(right)
    if side is not None:bc=cut_modes(side,extra is not None,local[idx[0]],a)
    count=len(idx)
    # The last index is physical frequency. The first cell index is the target
    # and the second is the source. All entries bound positive integrals.
    G=np.empty((count,count,355));K=G.copy();S=G.copy();D=G.copy()
    Bh=np.empty((count,355));Bp=Bh.copy()
    for it in range(count):
        tl=max(0.,x[it]-2e-13);tr=min(L,x[it+1]+2e-13)
        far_h=np.r_[1. if side is not None else tr/L,np.exp(-k*(L-tr))*plus(k,b,tl,tr)/den]
        far_p=np.r_[0. if side is not None else a/L,a*k*np.exp(-k*(L-tr))*plus(k,-b,tl,tr)/den]
        nh=np.exp(-k*tl)*(-np.expm1(-2*k*(L-tl)))/den
        npres=np.exp(-k*tl)*(1+np.exp(-2*k*(L-tr)))/den
        Bh[it]=far_h*hr;Bp[it]=far_p*hr
        if side is None:
            Bh[it]+=np.r_[1-tl/L,nh]*hl
            Bp[it]+=np.r_[a/L,a*k*npres]*hl
        else:
            Bh[it]+=np.r_[(L-tl)/a,nh/(a*k*(1+rho))]*bc
            Bp[it]+=np.r_[1.,npres/(1+rho)]*bc
        for js in range(count):
            sl=max(0.,x[js]-2e-13);sr=min(L,x[js+1]+2e-13)
            h=nodes[idx[js]+1]-nodes[idx[js]]
            # Subdivide only integration. The output covers the entire target.
            ticks=np.linspace(sl,sr,17)
            gg,kk,gs,gt=four_kernels(k[None,:],b,tl,tr,ticks[:-1,None],ticks[1:,None],L)
            G[it,js]=h*np.r_[L if side is not None else L/4,np.mean(gg,axis=0)]*PAY
            K[it,js]=h*np.r_[0 if side is not None else 1/L,np.mean(kk,axis=0)]*PAY
            S[it,js]=h*np.r_[1.,np.mean(gs,axis=0)]*PAY
            D[it,js]=h*np.r_[1.,np.mean(gt,axis=0)]*PAY
    return idx,a,d,Bh*PAY,Bp*PAY,G,K,S,D


def solve(nodes,rows,local,base,qdata,extra,edges,prior,old,target,l,r,side):
    idx,a,d,Bh,Bp,G,K,S,D=matrices(nodes,np.arange(l,r),target,base,edges,extra,side)
    count=len(idx);h=np.empty((count,355));t=h.copy()
    L2=np.empty((count,2));T2=L2.copy()
    coef=[];err=np.empty((count,3));f=np.empty_like(h);padd=np.zeros(count);aadd=padd.copy()
    for k,i in enumerate(idx):
        v=local[i];o=base[i];c=old[i];g=rows[i]['G']
        hh=mode_bounds([v['H0'],v['H1'],v['H2']])
        # The material pressure observation is already a whole-cell L2 in angle.
        ht=np.asarray(prior[i]).copy()
        if np.isfinite(c).all():
            ht[0]=min(ht[0],c[1]*g['w'],c[6]*g['w']**2)
            ht[1]=min(ht[1],g['w']**2*c[4]+g['u']*min(c[2]*g['w'],c[7]*g['w']**2))
        if qdata is not None:ht+=qdata[i]['r']
        h[k]=hh;t[k]=mode_bounds(ht)
        L2[k]=[v['H1'],v['H2']];T2[k]=ht
        coef.append([product_table(rows[i],o,kc,ab) for kc,ab in enumerate((a,0.,d))])
        # The first summand is the original polynomial model error, the second
        # is the true physical change, both in L2 operator norm on this band.
        err[k]=o['trueResidual']
        padd[k]=v.get('extraP',0);aadd[k]=v.get('extraA',0)
        f[k]=v['F']*PAY+1e-230
    def apply(tensor,x):
        return np.einsum('ijm,jm->im',tensor,x,optimize=False)*PAY+1e-225
    snap=[]
    for turn in range(7):
        P=np.empty_like(h);A=P.copy()
        for j,i in enumerate(idx):
            v=base[i];z=coef[j];e=err[j];y=h[j]*J
            u0=min(T2[j,0],np.sqrt(np.dot(MASS,t[j]**2))*PAY)
            w0=min(L2[j,0],np.sqrt(np.dot(MASS,y**2))*PAY)
            u1=min(T2[j,1],np.sqrt(np.dot(MASS,(t[j]*J)**2))*PAY)
            w1=min(L2[j,1],np.sqrt(np.dot(MASS,(y*J)**2))*PAY)
            da=abs(v['a']-a)+v['da'];dd=abs(v['d']-d)+v['dd'];mix=v['e']
            P[j]=np.minimum(convolution(z[0],t[j])+convolution(z[1],y)+e[0]*u0+e[1]*w0,
                       mode_bounds((da*u0+mix*w0,da*u1+v['ap']*u0+mix*w1+v['ep']*w0)))
            A[j]=np.minimum(convolution(z[1],t[j])+convolution(z[2],y)+e[1]*u0+e[2]*w0,
                       mode_bounds((mix*u0+dd*w0,mix*u1+v['ep']*u0+dd*w1+v['dp']*w0)))
            P[j]+=padd[j];A[j]+=aadd[j]
        pp=(Bp+apply(K,P)+apply(D,J*A+f))*PAY
        hh=(Bh+(apply(S,P)+apply(G,J*A+f))/a)*PAY
        tt=((pp+P)/a)*PAY
        h=np.minimum(h,hh);t=np.minimum(t,tt);m=np.flatnonzero(idx==target).item()
        snap.append([*[np.dot(MASS,h[m]*J**k)*PAY for k in range(3)],
                       *[np.dot(MASS,t[m]*J**k)*PAY for k in range(2)]])
    return np.array(snap),f[m,0],np.max(err,axis=0)


def run(root,out,part):
    nodes,rows,ix,old,en,prior,mean,edges,sup,hull,packets,lower=inputs(root,newest(root))
    if ix.tolist()!=REMAIN:raise ValueError('different remaining polar cells')
    idx=REMAIN[part];chosen=np.array([idx]);replace_by_measurements(nodes,rows,old,en,mean,edges,sup)
    base=local_rows(nodes,rows,chosen,en,mean,hull,lower,outer_radius=2.8)
    if idx not in base:raise ValueError('target outside the region of the true equation')
    price_products(base,nodes,rows,hull)
    for i,v in base.items():
        c=np.asarray(rows[i]['C']);g=rows[i]['G']
        dr=np.array([g['dA'],g['dE'],g['dD']])
        if min(nodes[i+1],nodes[-1]-nodes[i])<.51:
            dr=np.minimum(dr,tube(hull,nodes,i,v['side']==0)[:3])
        v['trueResidual']=(c[:,0]+dr)*PAY
    shifted_rows,q,extra=shifted(nodes,rows,base,tails(root))
    saved=[];indices=[];fees=[];errs=[];values=old[idx].copy()
    g=rows[idx]['G'];v=base[idx]
    for n in (3,8,16,32):
        l,r=idx,idx+1
        while l>max(0,idx-n) and l-1 in base:l-=1
        while r<min(4119,idx+n+1) and r in base:r+=1
        if (l,r,0) in indices:continue
        side=1 if r==4119 else None
        for centered,bank in enumerate((base,shifted_rows)):
            qq=q if centered else None
            obs,fee,error=solve(nodes,rows,bank,base,qq,extra if centered else None,
                                edges,prior,old,idx,l,r,side)
            y=obs[-1].copy()
            if qq is not None:
                y[:3]+=qq[idx]['trace'];y[3:]+=qq[idx]['point']
            hh,ha,haa,ht,hta=y*PAY
            c=values.copy();wi=g['iw'];u=g['u']
            c=np.minimum(c,np.array([hh,wi*ht,wi*ha,np.inf,wi**2*(hta+u*ha),
                                      wi**2*(haa+u*ht),wi**2*ht,wi**2*ha])*PAY)
            # Use the projected Codazzi equation, keeping both physical ports.
            eff=v['a']-v['supA']-1e-12
            if eff>0:
                h0=c[0];rr=v['d']/v['a']
                drift=v['ja']*(2*g['K']+3*v['pk']/g['W'])*(1.54*c[1]+.72*c[2]+h0)
                direct=v['ja']*(v['rem']+v['eta']*v['pk'])+(v['pure']+v['frozen'])*wi**2
                field=(v['supD']+rr*v['supA'])*c[5]+2*v['supE']*c[4]
                b=(field+8.63*(drift+direct)+SQ*v['rawA']*v['tail'])/eff
                c[3]=min(c[3],(v['st']+rr*c[5]+b)*PAY)
            values=np.minimum(values,c)
            saved.append(obs);indices.append((l,r,centered));fees.append(fee);errs.append(error)
    if not saved or not np.isfinite(values).all():raise ValueError('no true complete interval')
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'fourier-polar-green.npz',nodes=nodes,index=idx,windows=indices,
                        modalIterations=saved,forcing=fees,operatorErrors=errs,physical=values)
    print('FOURIER_POSITIVE_ELEMENT',idx,json.dumps(dict(physical=values.tolist(),windows=indices,
            best=[s[-1].tolist() for s in saved],forcing=fees,errors=[e.tolist() for e in errs])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--part',type=int,required=True)
    args=p.parse_args();run(args.root,args.out,args.part)
