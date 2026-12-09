"""Resolve material pressure from the true northern Robin boundary over complete collars."""
import argparse
import json
from pathlib import Path

import numpy as np

from material_terminal_fourier_positive_cells import (
    J, MASS, ORDER, PAY, SQ, convolution, cut_modes, mode_bounds, newest,
    plus, product_table)
from material_terminal_physical_robin_height import four_kernels,replace_by_measurements
from material_terminal_positive_centered_pressure import shifted,tails
from material_terminal_positive_green_pressure import (
    CUTC, MEANS, N, U, first, inputs, local_rows, tube)
from material_terminal_projected_polar_products import price_products


FIELD_H1=1.07891e-8
LAST=4119
TARGETS=(4116,4117)
FREQ=np.hypot(1.,J)
MATERIAL_MASS=1/MASS


def previous(root):
    def merge(values,nodes):
        newest(root)(values,nodes)
        seen=[]
        for source in (root/'fourier').rglob('fourier-polar-green.npz'):
            with np.load(source,allow_pickle=False) as data:
                j=int(data['index'])
                p=data['physical']
                if not np.array_equal(nodes,data['nodes']) or p.shape!=(8,) or not np.isfinite(p).all():
                    raise ValueError('different frequency-resolved physics')
                values[j]=np.minimum(values[j],p)
                seen.append(j)
        if sorted(seen)!=[398,399,4116,4117]:raise ValueError('incomplete four-element observation')
        directory=root/'long-prior'
        if directory.is_dir():
            seen=[]
            for file in directory.rglob('north-physical-jets.npz'):
                with np.load(file,allow_pickle=False) as data:
                    j=int(data['index']);p=data['physical']
                    if not np.array_equal(nodes,data['nodes']) or p.shape!=(8,) or not np.isfinite(p).all():
                        raise ValueError('different verified constant-collar output')
                    values[j]=np.minimum(values[j],p);seen.append(j)
            if sorted(seen)!=list(TARGETS):raise ValueError('incomplete preceding northern collar')
    return merge


def trace_kernel(nodes,j):
    l=max(0.,nodes[j]-nodes[0]-2e-13)
    r=max(0.,nodes[-1]-nodes[j]-2e-13)
    length=nodes[-1]-nodes[0]-2e-13
    return ((1+np.exp(-2*l*FREQ))*(1+np.exp(-2*r*FREQ))
            /(2*FREQ*(-np.expm1(-2*length*FREQ))))*PAY


def propagate(nodes,en,edges,mean,start):
    # Each derivative energy is L2 in both variables and includes the trial.
    # Only angular L2 endpoint and cell quantities are used by this consumer.
    n=J[1:]
    weights=CUTC[1]*U[1]/(1.01**ORDER[1:]*n*(n-1.003))
    cut=np.array([MEANS[1]+max(weights),max(n*weights),max(n*n*weights)])*PAY
    edges[LAST,0]=np.minimum(edges[LAST,0],cut)
    cost=np.sqrt(np.diff(nodes)[start:])[:,None]*np.c_[en[start:,0],en[start:,1],N*en[start:,1]]*PAY
    for j in range(start,LAST):
        edges[j+1,0]=np.minimum(edges[j+1,0],(edges[j,0]+cost[j-start])*PAY)
    for j in range(LAST-1,start-1,-1):
        edges[j,0]=np.minimum(edges[j,0],(edges[j+1,0]+cost[j-start])*PAY)
        mean[j,0]=np.minimum(mean[j,0],(np.minimum(edges[j,0],edges[j+1,0])+cost[j-start])*PAY)


def groups(left,right=LAST):
    end=right
    blocks=[]
    while end>left:
        dist=right-end
        size=1 if dist<12 else 2 if dist<32 else 4 if dist<64 else 8 if dist<128 else 16 if dist<256 else 32
        begin=max(left,end-size)
        blocks.append(np.arange(begin,end))
        end=begin
    return blocks


def closure(nodes,rows,base,bank,q,extra,edge,prior,old,target,left,kernel=None,right=LAST,diagnostics=False):
    interior=(right!=LAST)
    if interior and kernel is None:raise ValueError('an interior trace requires its measured transfer')
    blocks=groups(left,right)
    count=len(blocks);a=base[target]['a'];d=base[target]['d']
    radial=np.full(count,a);angular=np.full(count,d)
    if kernel is not None:
        for z,ix in enumerate(blocks):
            av=[base[i]['a'] for i in ix];dv=[base[i]['d'] for i in ix]
            radial[z]=(min(av)+max(av))/2;angular[z]=(min(dv)+max(dv))/2
            if 'signedSpectrum' in base[ix[0]]:
                L=np.min([base[i]['signedSpectrum'][1] for i in ix],axis=0)
                R=np.max([base[i]['signedSpectrum'][2] for i in ix],axis=0)
                radial[z]=(L[0]+R[0])/2;angular[z]=(L[2]+R[2])/2
                if min(radial[z],angular[z])<=0:raise ValueError('invalid signed positive median')
    k=J[1:]*np.sqrt(d/a);rho=.143429934/np.sqrt(a*d);b=(1-rho)/(1+rho)
    X=nodes[right]-nodes[np.r_[right,[ii[0] for ii in blocks]]]
    L=X[-1];den=1+b*np.exp(-2*k*L)
    if L<1e-6 or min(np.diff(X))<1e-6:raise ValueError('degenerate integration interval')
    ht=np.empty((count,355));dt=ht.copy();h12=np.empty((count,2));t01=h12.copy()
    error=np.empty((count,3));radii=np.empty((count,6));cof=np.empty((count,3,1417))
    add=np.empty((count,2));f=np.empty(count)
    for z,ii in enumerate(blocks):
        cv=[];rs=[];hm=[];tm=[]
        for i in ii:
            o=base[i];g=rows[i]['G'];v=bank[i];c=old[i]
            aligned=(radial[z],0.,angular[z])
            table=np.array([product_table(rows[i],o,j,n) for j,n in enumerate(aligned)])
            sizes=np.array([abs(o['a']-radial[z])+o['da'],o['e'],abs(o['d']-angular[z])+o['dd'],
                            o['ap'],o['ep'],o['dp']])
            if 'signedSpectrum' in o:
                amp,lo,hi,er=o['signedSpectrum']
                w=amp.copy()
                for sc in (0,2):
                    w[sc,0]=max(abs(lo[sc]-aligned[sc]),abs(hi[sc]-aligned[sc]))*PAY+1e-180
                # A different decomposition of the same true coefficient is
                # used here. Its exact stored polynomial may move away from
                # the former median. Use this full new bound, then intersect
                # complete physical operator bounds rather than their pieces.
                table=np.c_[w[:,:0:-1],w]*PAY
                l2=(w[:,0]+2*w[:,1:].sum(axis=1)+er)*PAY
                dx=(2*(w[:,1:]@(3*np.arange(1,709)))+2*N*er)*PAY
                sizes=np.minimum(sizes,np.r_[l2,dx])
            cv.append(table);rs.append(sizes)
            hm.append([v['H0'],v['H1'],v['H2']])
            slope=prior[i].copy()
            slope[0]=min(slope[0],c[1]*g['w'],c[6]*g['w']**2)
            slope[1]=min(slope[1],c[4]*g['w']**2+g['u']*min(c[2]*g['w'],c[7]*g['w']**2))
            if q is not None:slope+=q[i]['r']
            tm.append(slope)
        H=np.max(hm,axis=0);T=np.max(tm,axis=0)
        ht[z]=mode_bounds(H);dt[z]=mode_bounds(T)
        h12[z]=H[1:];t01[z]=T
        error[z]=np.max([base[i]['signedSpectrum'][3] if 'signedSpectrum' in base[i] else base[i]['trueResidual'] for i in ii],axis=0)
        radii[z]=np.max(rs,axis=0);cof[z]=np.max(cv,axis=0)
        add[z]=np.max([[bank[i].get('extraP',0),bank[i].get('extraA',0)] for i in ii],axis=0)
        f[z]=max(bank[i]['F'] for i in ii)
    geom=trace_kernel(nodes,left)
    # At a positive order the complex coefficient is half the cosine amplitude.
    far=np.minimum(mode_bounds(edge[left,0]),FIELD_H1*np.sqrt(MATERIAL_MASS*geom)*PAY)
    if extra is not None:far+=mode_bounds(extra[left])
    if interior:
        rightgeom=trace_kernel(nodes,right)
        cap=np.minimum(mode_bounds(edge[right,0]),FIELD_H1*np.sqrt(MATERIAL_MASS*rightgeom)*PAY)
        if extra is not None:cap+=mode_bounds(extra[right])
    else:
        cap=cut_modes(1,q is not None,base[LAST-1],radial[0])
    if kernel is not None:
        if interior:
            tensor,bf,bc,far_weight,near_weight=kernel(X,radial,angular,far,cap,dirichlet=True)
        else:
            tensor,bf,bc,far_weight=kernel(X,radial,angular,far,cap)
        divisor=1.
    else:
        divisor=a
        tensor=np.empty((4,count,count,355));bf=np.empty((2,count,355));bc=bf.copy()
        far_weight=bf.copy()
        for z in range(count):
            tl=max(0.,X[z]-2e-13);tr=min(L,X[z+1]+2e-13)
            far_weight[:,z]=[np.r_[1.,np.exp(-k*(L-tr))*plus(k,b,tl,tr)/den],
                              np.r_[0.,a*k*np.exp(-k*(L-tr))*plus(k,-b,tl,tr)/den]]
            bf[:,z]=far_weight[:,z]*far*PAY
            bc[0,z]=np.r_[(L-tl)/a,np.exp(-k*tl)*(-np.expm1(-2*k*(L-tl)))/(den*a*k*(1+rho))]*cap*PAY
            bc[1,z]=np.r_[1.,np.exp(-k*tl)*(1+np.exp(-2*k*(L-tr)))/(den*(1+rho))]*cap*PAY
            for j,ii in enumerate(blocks):
                sl=max(0.,X[j]-2e-13);sr=min(L,X[j+1]+2e-13)
                # The disjoint exponential integral is its endpoint maximum times
                # (1-exp(-k*h))/k. The maximum for an overlapping interval is
                # 2*(1-exp(-k*h/2))/k, attained at its midpoint without constraints.
                # The other exact endpoint factors retain their whole-box enclosures.
                ticks=np.linspace(sl,sr,9)
                l0=ticks[:-1,None];r0=ticks[1:,None];hh=r0-l0
                overlap=(r0>tl)&(l0<tr)
                wgt=np.where(overlap,-2*np.expm1(-k*hh/2)/k,-np.expm1(-k*hh)/k)
                gs=four_kernels(k[None,:],b,tl,tr,l0,r0,L)
                h=nodes[ii[-1]+1]-nodes[ii[0]]
                for m,g0 in enumerate(gs):
                    zero=(L,0.,1.,1.)[m]*h
                    tensor[m,z,j]=np.r_[zero,(g0*wgt).sum(axis=0)]*PAY+1e-220
    def multiply(m,x):
        return np.einsum('ijm,jm->im',tensor[m],x,optimize=False)*PAY+1e-210
    j=next(z for z,ix in enumerate(blocks) if target in ix)
    def slots(v):
        return np.array([np.dot(MASS*J**n,v[o,j]) for o,n in ((0,0),(0,1),(0,2),(1,0),(1,1))])*PAY
    sw=np.array([FIELD_H1*np.sqrt(np.sum((far_weight[o,j]*J**n)**2*geom/MATERIAL_MASS))*PAY
             for o,n in ((0,0),(0,1),(0,2),(1,0),(1,1))])
    if q is not None:sw+=slots(far_weight*mode_bounds(extra[left]))
    bc_slots=slots(bc)
    if interior:
        near=np.array([FIELD_H1*np.sqrt(np.sum((near_weight[o,j]*J**n)**2*rightgeom/MATERIAL_MASS))*PAY
                       for o,n in ((0,0),(0,1),(0,2),(1,0),(1,1))])
        if q is not None:near+=slots(near_weight*mode_bounds(extra[right]))
        bc_slots=np.minimum(bc_slots,near)
    logs=[]
    for step in range(10 if kernel is None else 32):
        P=np.empty_like(ht);A=P.copy()
        for z in range(count):
            t=dt[z];h=ht[z]*J
            up=min(t01[z,0],np.sqrt(np.dot(MASS,t*t))*PAY)
            ua=min(h12[z,0],np.sqrt(np.dot(MASS,h*h))*PAY)
            up1=min(t01[z,1],np.sqrt(np.dot(MASS,(t*J)**2))*PAY)
            ua1=min(h12[z,1],np.sqrt(np.dot(MASS,(h*J)**2))*PAY)
            ea,em,ed,ap,ep,dp=radii[z];e=error[z];c=cof[z]
            P[z]=np.minimum(convolution(c[0],t)+convolution(c[1],h)+e[0]*up+e[1]*ua,
                          mode_bounds([ea*up+em*ua,ea*up1+ap*up+em*ua1+ep*ua]))+add[z,0]
            A[z]=np.minimum(convolution(c[1],t)+convolution(c[2],h)+e[1]*up+e[2]*ua,
                          mode_bounds([em*up+ed*ua,em*up1+ep*up+ed*ua1+dp*ua]))+add[z,1]
        rf=np.stack([multiply(2,P)/divisor,multiply(1,P)])
        af=np.stack([multiply(0,J*A)/divisor,multiply(3,J*A)])
        ff=np.broadcast_to(f[:,None],ht.shape)
        vf=np.stack([multiply(0,ff)/divisor,multiply(3,ff)])
        hp=(bf+bc+rf+af+vf)*PAY
        ht=np.minimum(ht,hp[0])
        dt=np.minimum(dt,(hp[1]+P)/radial[:,None]*PAY)
        components=np.array([np.minimum(slots(bf),sw),bc_slots,slots(rf),slots(af),slots(vf)])
        s=components.sum(axis=0)*PAY
        # Recover the true slopes after summing far trace, cap and bulk budget.
        # The joint H1 trace inequality is used after angular summation.
        p0=np.dot(MASS,P[j])*PAY;p1=np.dot(MASS*J,P[j])*PAY
        s[3:]=(s[3:]+[p0,p1])/radial[j]*PAY
        s=np.minimum(s,[*[np.dot(MASS,ht[j]*J**n)*PAY for n in range(3)],
                         *[np.dot(MASS,dt[j]*J**n)*PAY for n in range(2)]])
        logs.append(s)
    result=(np.array(logs),components,np.array([p0,p1]),np.array([ii[0] for ii in blocks]))
    if kernel is None:return result
    # These complete-block observations use the computed functions themselves.
    # The target-independent transfer uses the same representatives on every
    # block, including blocks whose covariance intersections are still pending.
    def observe(v):
        return np.array([v[o]@(MASS*J**n) for o,n in ((0,0),(0,1),(0,2),(1,0),(1,1))]).T*PAY
    sw=np.array([FIELD_H1*np.sqrt(((far_weight[o]*J**n)**2)@(geom/MATERIAL_MASS)) for o,n in
                 ((0,0),(0,1),(0,2),(1,0),(1,1))]).T*PAY
    if q is not None:sw+=observe(far_weight*mode_bounds(extra[left]))
    near=observe(bc)
    if interior:
        cap_bound=np.array([FIELD_H1*np.sqrt(((near_weight[o]*J**n)**2)@(rightgeom/MATERIAL_MASS)) for o,n in
                            ((0,0),(0,1),(0,2),(1,0),(1,1))]).T*PAY
        if q is not None:cap_bound+=observe(near_weight*mode_bounds(extra[right]))
        near=np.minimum(near,cap_bound)
    all_slots=(np.minimum(observe(bf),sw)+near+observe(rf)+observe(af)+observe(vf))*PAY
    all_slots[:,3:]=(all_slots[:,3:]+np.stack([P@MASS,P@(MASS*J)],axis=1)*PAY)/radial[:,None]*PAY
    modes=np.stack([ht@MASS,ht@(MASS*J),ht@(MASS*J**2),dt@MASS,dt@(MASS*J)],axis=1)*PAY
    result=result+(np.minimum(all_slots,modes),)
    if diagnostics:
        # Keep the six separate contributions before intersection with the
        # independent Fourier norm and the earlier physical operator bound.
        parts=np.stack([np.minimum(observe(bf),sw),near,observe(rf),observe(af),observe(vf),np.zeros_like(near)])
        parts[:-1,:,3:]/=radial[None,:,None]
        parts[-1,:,3:]=np.stack([P@MASS,P@(MASS*J)],axis=1)/radial[:,None]
        result+=(parts*PAY,np.stack([ht,dt]))
    return result





def physical_slots(g,v,previous,h):
    wi=g['iw'];u=g['u'];m=v['d']/v['a']
    hh,ha,haa,ht,hta=h*PAY
    c=np.minimum(previous,np.array([hh,wi*ht,wi*ha,np.inf,wi**2*(hta+u*ha),
                                 wi**2*(haa+u*ht),wi**2*ht,wi**2*ha])*PAY)
    eff=v['a']-v['supA']-1e-12
    if eff>0:
        drift=v['ja']*(2*g['K']+3*v['pk']/g['W'])*(1.54*c[1]+.72*c[2]+c[0])
        body=v['ja']*(v['rem']+v['eta']*v['pk'])+(v['pure']+v['frozen'])*wi**2
        ed=(v['supD']+m*v['supA'])*c[5]+2*v['supE']*c[4]
        c[3]=min(c[3],(v['st']+m*c[5]+(ed+8.63*(drift+body)+SQ*v['rawA']*v['tail'])/eff)*PAY)
    return c


def run(root,out,part,kernel=None,spectrum=False,return_inputs=False):
    nodes,rows,ix,old,en,prior,mean,edges,sup,hull,packets,lower=inputs(root,previous(root))
    target=TARGETS[part]
    if not return_inputs and target not in ix and not (spectrum and np.isfinite(old[target]).all()):
        raise ValueError('different remaining target')
    original=old[target].copy()
    eligible=(np.max(old,axis=1)>=.001)
    combined=np.full((LAST,8),np.inf);marked=np.zeros(LAST,bool)
    with np.load(first(root,'true-positive-cell-energy.npz'),allow_pickle=False) as data:
        if not np.array_equal(data['nodes'],nodes):raise ValueError('incompatible positive energy')
        old=np.minimum(old,data['physical'][:,0])
    replace_by_measurements(nodes,rows,old,en,mean,edges,sup)
    propagate(nodes,en,edges,mean,LAST-650)
    probes=np.r_[np.arange(LAST-650,LAST,65),target]
    base=local_rows(nodes,rows,probes,en,mean,hull,lower,outer_radius=2.8)
    price_products(base,nodes,rows,hull)
    for i,v in base.items():
        g=rows[i]['G'];dr=np.array([g['dA'],g['dE'],g['dD']])
        if nodes[-1]-nodes[i]<.51:dr=np.minimum(dr,tube(hull,nodes,i,False)[:3])
        v['trueResidual']=(np.asarray(rows[i]['C'])[:,0]+dr)*PAY
    if spectrum:
        with np.load(first(root,'north-709-coefficients.npz'),allow_pickle=False) as t:
            if not np.array_equal(nodes,t['nodes']):raise ValueError('different signed physical clock')
            begin=int(t['first']);amp=t['amplitude'];L=t['meanLow'];H=t['meanHigh'];model=t['modelError']
        for i,v in base.items():
            if i<begin:continue
            g=rows[i]['G'];dr=np.array([g['dA'],g['dE'],g['dD']])
            if nodes[-1]-nodes[i]<.51:dr=np.minimum(dr,tube(hull,nodes,i,False)[:3])
            v['signedSpectrum']=(amp[i-begin],L[i-begin],H[i-begin],(model[i-begin]+dr)*PAY)
    centered,q,extra=shifted(nodes,rows,base,tails(root))
    admissible=LAST
    while admissible>0 and admissible-1 in base:admissible-=1
    if return_inputs:
        return nodes,rows,old,prior,edges,base,centered,q,extra,admissible
    out.mkdir(exist_ok=True,parents=True)
    values=np.minimum(original,old[target]);record=[]
    g=rows[target]['G'];v=base[target];wi=g['iw'];u=g['u'];m=v['d']/v['a']
    windows=sorted(set(max(admissible,LAST-w) for w in (64,96,160,256,384,512,640)),reverse=True)
    if kernel is not None:windows=windows[part::2]
    for left in windows:
        if left>=target:continue
        for state,bank in enumerate((base,centered)):
            result=closure(nodes,rows,base,bank,q if state else None,extra if state else None,
                                         edges,prior,old,target,left,kernel)
            logs,cons,local,blocks=result[:4]
            h=logs[-1].copy()
            if state:
                h[:3]+=q[target]['trace'];h[3:]+=q[target]['point']
            c=physical_slots(g,v,values,h)
            if kernel is not None:
                all_slots=result[4]
                for k,ii in enumerate(groups(left)):
                    for i in ii:
                        if not eligible[i]:continue
                        y=all_slots[k].copy()
                        if state:y[:3]+=q[i]['trace'];y[3:]+=q[i]['point']
                        combined[i]=np.minimum(combined[i],physical_slots(rows[i]['G'],base[i],old[i],y))
                        marked[i]=True
            values=np.minimum(values,c)
            np.savez_compressed(out/f'north-green-{left}-{state}.npz',nodes=nodes,index=target,blocks=blocks,
                                observations=logs,components=cons,local=local,physical=c,
                                groupFive=result[4] if kernel is not None else np.empty((0,5)))
            record.append([left,state,h.tolist(),cons[:,4].tolist(),local.tolist(),c.tolist()])
    if not record or not np.isfinite(values).all():raise ValueError('incomplete physical collar')
    if kernel is not None:
        ix=np.flatnonzero(marked)
        if not np.isfinite(combined[ix]).all():raise ValueError('unpriced physical observation')
        np.savez_compressed(out/'north-all-groups.npz',nodes=nodes,indices=ix,physical=combined[ix])
        passed=ix[np.max(combined[ix],axis=1)<.001]
        print('ALL_NORTH_VARIABLE_GROUPS',part,json.dumps(dict(indices=ix.tolist(),passed=passed.tolist(),
              north={str(i):combined[i].tolist() for i in TARGETS if marked[i]})),flush=True)
    np.savez_compressed(out/'north-physical-jets.npz',nodes=nodes,index=target,physical=values)
    print('LONG_NORTH_PHYSICAL',target,json.dumps({'physical':values.tolist(),'windows':record}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--part',type=int,required=True)
    v=p.parse_args();run(v.root,v.out,v.part)
