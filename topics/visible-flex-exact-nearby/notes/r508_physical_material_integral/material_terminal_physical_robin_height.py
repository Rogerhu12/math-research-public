"""Real height and pressure on positive cells, with the two physical cap graphs."""
import argparse
import json
from pathlib import Path

import numpy as np

from material_terminal_positive_green_pressure import (
    CUTC, J, M, MEANS, N, PAY, SQ, STEP_ETA, LAMBDA, endpoint,
    first, inputs, local_rows, test_weight)
from material_terminal_positive_centered_pressure import remaining, shifted, tails


def measured(root):
    def apply(values,nodes):
        remaining(root)(values,nodes)
        files=list((root/'centered').rglob('shifted-pressure.npz'))
        if len(files)!=8:
            raise ValueError('incomplete preceding pressure comparison')
        seen=set()
        for f in files:
            with np.load(f,allow_pickle=False) as data:
                ix=data['indices'];v=data['physical']
                if not np.array_equal(data['nodes'],nodes) or np.any(v>values[ix]*PAY):
                    raise ValueError('different original cells or prices')
                if any(i in seen for i in ix):
                    raise ValueError('overlapping preceding measurements')
                seen.update(ix.tolist())
                values[ix]=np.minimum(values[ix],v)
        if len(seen)!=79:
            raise ValueError('different preceding comparison')
    return apply


def replace_by_measurements(nodes,rows,old,E,mean,edges,sup):
    for i in np.flatnonzero(np.isfinite(old[:,0])):
        c=old[i];g=rows[i]['G'];w=g['w'];u=g['u']
        p=min(w*c[1],w*w*c[6])*PAY
        a=min(w*c[2],w*w*c[7])*PAY
        h=np.array([c[0],a,w*w*c[5]+u*p])*PAY
        for j in (i,i+1):
            edges[j,0]=np.minimum(edges[j,0],h)
        sup[i,0]=np.minimum(sup[i,0],h)
        mean[i,0]=np.minimum(mean[i,0],h)
        energy=np.sqrt(nodes[i+1]-nodes[i])*np.array([p,w*w*c[4]+u*a])*PAY
        E[i]=np.minimum(E[i],energy)


def plus(k,b,lo,hi):
    x=lo if b>=0 else hi
    return 1+b*np.exp(-2*k*x)


def four_kernels(k,b,t0,t1,s0,s1,L):
    # For Dirichlet b=-1. Otherwise b=(1-rho)/(1+rho), rho=a_e/sqrt(a*d).
    den=(-np.expm1(-2*k*L)) if b==-1 else 1+b*np.exp(-2*k*L)
    dist=np.maximum(0.,np.maximum(s0-t1,t0-s1))
    f=np.exp(-k*dist)/(2*den)
    ml=np.minimum(t0,s0);mr=np.minimum(t1,s1)
    yl=L-np.maximum(t1,s1);yr=L-np.maximum(t0,s0)
    S=-np.expm1(-2*k*yr);C=1+np.exp(-2*k*yl)
    G=f*plus(k,b,ml,mr)*S/k
    K=f*k*plus(k,-b,ml,mr)*C
    small=(s0<=t1);large=(s1>=t0)
    # For s<t, the derivative in s is positive and the derivative in t negative.
    Gs=f*np.maximum(np.where(small,plus(k,-b,s0,s1)*(-np.expm1(-2*k*(L-t0))),0.),
                    np.where(large,plus(k,b,t0,t1)*(1+np.exp(-2*k*(L-s1))),0.))
    Gt=f*np.maximum(np.where(small,plus(k,b,s0,s1)*(1+np.exp(-2*k*(L-t1))),0.),
                    np.where(large,plus(k,-b,t0,t1)*(-np.expm1(-2*k*(L-s0))),0.))
    return tuple(q*PAY+1e-290 for q in (G,K,Gs,Gt))


def cut_error(weights,side,v,a,centered):
    # The cap comparison is independent of the frozen coefficient a on the cell.
    w=(.018316,.009734)[side]
    h=MEANS[side];dh=w*(2.634665e-9,4.616344e-9)[side]*PAY
    trace=np.sqrt(h*np.hypot(h,dh))*PAY
    e=(.00015,.00012)[side]*trace
    value=np.sqrt(np.sum(weights**2*np.sqrt(1+J**2)/M))*e
    if side==1:
        value+=16*STEP_ETA*.000034432437*np.sqrt(np.sum(weights**2/M))
    if centered:
        # p_x=p_h-P(A*q_t+E*q_theta), with the original full polar lift.
        # The two R606 physical trace estimates are Wiener l1 measures.
        qp=(2.734e-14,1.898e-14)[side]
        qa=CUTC[side]*3.00001e-13/3
        ae=(.225620999,.143429934)[side]
        value+=a*qp*np.max(weights/1.04**np.arange(355))
        value+=ae*qa*np.max(weights/1.01**np.arange(355))
        value+=np.sqrt(np.sum(weights**2/M))*((abs(v['a']-a)+v['da'])*qp+v['e']*qa)
    return value*PAY+1e-100


def solve_interval(nodes,local,i,l,r,edges,additional,side):
    # Reflect the north collar into increasing inward distance. The absolute
    # source prices include sign changes in the mixed coefficient and flux.
    rev=side==1
    at=nodes[l] if not rev else nodes[r]
    x=(nodes[l:r+1]-at) if not rev else (at-nodes[l:r+1][::-1])
    L=x[-1];idx=np.arange(l,r) if not rev else np.arange(r-1,l-1,-1)
    j=i-l if not rev else r-1-i
    a=local[i]['a'];d=local[i]['d'];k=J[1:]*np.sqrt(d/a)
    ae=0. if side is None else (.225620999,.143429934)[side]
    rho=ae/np.sqrt(a*d)
    b=-1. if side is None else (1-rho)/(1+rho)
    den=(-np.expm1(-2*k*L)) if side is None else 1+b*np.exp(-2*k*L)
    nearside=0 if l==0 else None
    farside=1 if r==4119 and not rev else None
    near=r if rev else l
    far=l if rev else r
    def trace(weights,at,cap):
        z=endpoint(weights,edges[at,0],cap)
        if additional is not None:
            z+=endpoint(weights,additional[at],None)
        return z*PAY
    top=np.zeros(5)
    for tl,tr in zip(np.linspace(x[j],x[j+1],5)[:-1],np.linspace(x[j],x[j+1],5)[1:]):
        tl=max(0.,tl-2e-13);tr=min(L,tr+2e-13)
        far_h=np.r_[1. if side is not None else tr/L,
            np.exp(-k*(L-tr))*plus(k,b,tl,tr)/den]*PAY
        far_p=np.r_[0. if side is not None else a/L,
            a*k*np.exp(-k*(L-tr))*plus(k,-b,tl,tr)/den]*PAY
        near_h=np.exp(-k*tl)*(-np.expm1(-2*k*(L-tl)))/den
        near_p=np.exp(-k*tl)*(1+np.exp(-2*k*(L-tr)))/den
        vals=np.r_[[trace(far_h*J**n,far,farside) for n in range(3)],
                   [trace(far_p*J**n,far,farside) for n in range(2)]]
        if side is None:
            lh=np.r_[1-tl/L,near_h]*PAY
            lp=np.r_[a/L,a*k*near_p]*PAY
            vals+=np.r_[[trace(lh*J**n,near,nearside) for n in range(3)],
                        [trace(lp*J**n,near,nearside) for n in range(2)]]
        else:
            vh=np.r_[(L-tl)/a,near_h/(a*k*(1+rho))]*PAY
            vp=np.r_[1.,near_p/(1+rho)]*PAY
            cut=local[idx[0]]
            vals+=np.r_[[cut_error(vh*J**n,side,cut,a,additional is not None) for n in range(3)],
                        [cut_error(vp*J**n,side,cut,a,additional is not None) for n in range(2)]]
        for s,jj in enumerate(idx):
            v=local[jj];h=nodes[jj+1]-nodes[jj];rt=np.sqrt(h)*PAY
            sl=max(0.,x[s]-2e-13);sr=min(L,x[s+1]+2e-13)
            ticks=np.linspace(sl,sr,5)
            K0,K1,U,T=four_kernels(k[None,:],b,tl,tr,ticks[:-1,None],ticks[1:,None],L)
            def weight(z,zero):
                return np.r_[zero,np.sqrt(np.mean(z*z,axis=0))]*rt*PAY
            H=weight(K0,L if side is not None else L/4)
            P=weight(K1,0. if side is not None else 1/L)
            S=weight(U,1.)
            D=weight(T,1.)
            da=abs(v['a']-a)+v['da'];dd=abs(v['d']-d)+v['dd']
            rp=da*v['E0']+rt*v['e']*v['H1']
            rt1=da*v['E1']+v['ap']*v['E0']+rt*(v['e']*v['H2']+v['ep']*v['H1'])
            ap=v['e']*v['E0']+rt*dd*v['H1']
            at1=v['e']*v['E1']+v['ep']*v['E0']+rt*(dd*v['H2']+v['dp']*v['H1'])
            rp+=rt*v.get('extraP',0);rt1+=rt*N*v.get('extraP',0)
            ap+=rt*v.get('extraA',0);at1+=rt*N*v.get('extraA',0)
            f=v['F']*rt
            for n in range(3):
                vals[n]+=(test_weight(S,rp,rt1,n)+test_weight(H,ap,at1,n+1)+test_weight(H,f,0,n))/a
            for n in range(2):
                vals[3+n]+=test_weight(P,rp,rt1,n)+test_weight(D,ap,at1,n+1)+test_weight(D,f,0,n)
        top=np.maximum(top,vals*PAY)
    return top

def physical(pr,cur,geom,v,shift,q,prior):
    w=geom['w'];iw=geom['iw'];u=geom['u']
    a=v['a'];ax=v['ap'];eff=a-v['supA']-1e-12
    x=shift if q is not None else v
    h=pr[:3].copy()
    point=np.zeros(2)
    if q is not None:
        magn=q['trace'].copy()
        if v['cap']:
            tail=np.sqrt(2)*q['tail'][[0,2,4]]/np.sqrt(-np.expm1(-.03))*PAY
            magn=np.minimum(LAMBDA*magn,magn+tail)*PAY
        h+=magn
        point=q['point']
    slopes=np.zeros(2)
    slopes[0]=min(prior[0],cur[1]*w)+point[0]
    slopes[1]=min(prior[1],cur[4]*w*w+u*min(cur[2]*w,cur[7]*w*w))+point[1]
    xh=np.minimum(pr[:3],[x['H0'],x['H1'],x['H2']])*PAY
    Fp=x.get('extraP',0.)
    y0=(pr[3]+SQ*(Fp+v['e']*xh[1]+v['da']*slopes[0]))/a*PAY
    if eff>0:
        y0=min(y0,(pr[3]+SQ*Fp+v['supE']*pr[1])/eff*PAY)
    y1=(pr[4]+SQ*(N*Fp+v['da']*slopes[1]+ax*min(slopes[0],y0)+
        v['e']*xh[2]+v['ep']*xh[1]))/a*PAY
    if eff>0:
        y1=min(y1,(pr[4]+SQ*(N*Fp+ax*min(slopes[0],y0)+v['ep']*xh[1])+
            v['supE']*pr[2])/eff*PAY)
    U=min(cur[1]*w,(y0+point[0])*PAY)
    h=np.minimum(h,[cur[0],cur[2]*w,cur[5]*w*w+u*U])*PAY
    # The second angular derivative is independent of the angular connection
    # correction only after adding u*h_tau from the same field.
    c=cur.copy()
    c[0]=min(c[0],h[0])
    c[1]=min(c[1],iw*U*PAY)
    c[2]=min(c[2],iw*h[1]*PAY)
    c[4]=min(c[4],iw**2*(y1+point[1]+u*h[1])*PAY)
    c[5]=min(c[5],iw**2*(h[2]+u*U)*PAY)
    c[6]=min(c[6],iw**2*U*PAY)
    c[7]=min(c[7],iw**2*h[1]*PAY)
    if eff>0:
        ratio=v['d']/a;err=v['supD']+ratio*v['supA']
        drift=v['ja']*(2*geom['K']+3*v['pk']/geom['W'])*(1.54*iw*U+.72*iw*h[1]+h[0])
        direct=v['ja']*(v['rem']+v['eta']*v['pk'])+(v['pure']+v['frozen'])*iw**2
        total=err*c[5]+2*v['supE']*c[4]+LAMBDA*(drift+direct)+SQ*v['rawA']*v['tail']
        c[3]=min(c[3],(v['st']+ratio*c[5]+total/eff)*PAY)
    return c


def calculate(root,out,part,parts,install=measured,refine=None,expected=None,name='positive-robin.npz'):
    nodes,rows,ids,old,E,prior,mean,edges,sup,hull,npack,lower=inputs(root,install(root))
    if expected is None:
        expected=[85,86,88,396,397,398,399,4116,4117,4118]
    if ids.tolist()!=expected:
        raise ValueError('unexpected preceding real coverage')
    ix=np.array_split(ids,parts)[part]
    replace_by_measurements(nodes,rows,old,E,mean,edges,sup)
    loc=local_rows(nodes,rows,ix,E,mean,hull,lower)
    if refine is not None:
        refine(loc,nodes,rows,hull)
    shifted_rows,q,extra=shifted(nodes,rows,loc,tails(root))
    prices=[];choices=[];all_prices=[];bounds=[]
    for i in ix:
        c=old[i].copy();version=np.full((8,3),-1,int)
        if i not in loc:
            prices.append(c);choices.append(version);all_prices.append(np.full((2,5),np.inf));bounds.append(np.zeros(5))
            continue
        options=set()
        for width in (2,4,8,12,20,32,48,64):
            for before,after in ((width,width),(width,2),(2,width)):
                l=max(0,i-before);r=min(4119,i+1+after)
                if any(j not in loc for j in range(l,r)):continue
                options.add((l,r,-1))
                if l==0:options.add((l,r,0))
                if r==4119:options.add((l,r,1))
        variants=[]
        for centered,bank in enumerate((loc,shifted_rows)):
            best=np.full(5,np.inf)
            for l,r,sign in sorted(options):
                res=solve_interval(nodes,bank,i,l,r,edges,extra if centered else None,
                        None if sign<0 else sign)
                if not np.isfinite(res).all():raise ArithmeticError('nonfinite Green bounds')
                best=np.minimum(best,res)
                new=physical(best,c,rows[i]['G'],loc[i],bank[i],q[i] if centered else None,prior[i])
                take=new<c
                version[take]=[l,r,3*centered+sign+1]
                c=np.minimum(c,new)
            variants.append(best)
        prices.append(c);choices.append(version);all_prices.append(variants)
        bounds.append([loc[i]['a'],loc[i]['d'],loc[i]['supA'],loc[i]['supE'],loc[i]['supD']])
    out.mkdir(exist_ok=True,parents=True)
    val=np.array(prices).reshape(-1,8)
    np.savez_compressed(out/name,nodes=nodes,indices=ix,physical=val,selection=choices,
                        continuous=all_prices,coefficients=bounds)
    print('TRUE_POSITIVE_ROBIN',json.dumps(dict(part=part,indices=ix.tolist(),physical=val.tolist(),
          passed=ix[val.max(axis=1)<.001].tolist())),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('root',type=Path);cli.add_argument('out',type=Path)
    cli.add_argument('--part',type=int,required=True);cli.add_argument('--parts',type=int,required=True)
    z=cli.parse_args();calculate(z.root,z.out,z.part,z.parts)
