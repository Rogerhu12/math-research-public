"""Refit the sixfold meridian primitive and bound its actual contribution to the unisolated lower endpoint."""
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_directed_elliptic_threefold_cubic_at_the_true_ground_and_two_anisotropies import (
    Box,T2,DEN,ZERO,ONE,Table,F,basis,combine,scale,reference,one,geometry)


def at(pol,x):
    f=Q(0)
    for y in reversed(pol):f=f*x+y
    return f


def proposal(a,b,mid,old,options,sigma):
    k=6;sample=options['fit_nodes'];limit=Q(1,1<<32)
    degrees=options['fit_degrees']
    def points(n,shift):return [min(Q(1)-limit,Q(round(((1+np.cos((j+shift)*np.pi/n))/2)*(1<<32)),1<<32)) for j in range(n)]
    def rows(tags):
        zs=[];src=[];coef=[]
        for zz in tags:
            z=Box.exact(zz);av=Box.exact(at(a,zz));bv=Box.exact(at(b,zz))
            u=one(k,z,av,bv,Box.exact(mid),ZERO,ZERO,ZERO,sigma,Q(0),Q(1))[0]
            L=geometry(z,av,bv,Box.exact(mid))[3];s=1-zz**2
            zs.append(float(zz));src.append(float(Q(u.a+u.b,2*DEN)/s**2))
            coef.append(float(Q(L.a+L.b,2*DEN)))
        return np.array(zs),np.array(src),np.array(coef)
    train=rows(points(sample,.5));held=rows(points(sample+13,.31))
    def operator(z,L,f,fp,fpp):
        S=1-z*z;j=-(k+1)*z*f+S*fp
        return (k*k-1)*L*f-(k-1)*z*j+S*(-(k+1)*f-(k+3)*z*fp+S*fpp)
    def peak(table,p):
        z,r,L=table
        if isinstance(p,list):
            v=np.array([float(at(p,Q(float(x)))) for x in z])
            d=[j*p[j] for j in range(1,len(p))] or [Q(0)];dd=[j*d[j] for j in range(1,len(d))] or [Q(0)]
            vp=np.array([float(at(d,Q(float(x)))) for x in z]);vpp=np.array([float(at(dd,Q(float(x)))) for x in z])
        else:v=p(z);vp=p.deriv()(z);vpp=p.deriv(2)(z)
        return float(np.max(np.abs((r+operator(z,L,v,vp,vpp))*(1-z*z)**2)))
    best=(peak(held,old),old,'retained polynomial');report=[]
    for deg in degrees:
        z,r,L=train;cols=[]
        for j in range(0,deg+1,2):
            p=Chebyshev.basis(j);cols.append(operator(z,L,p(z),p.deriv()(z),p.deriv(2)(z)))
        mat=np.column_stack(cols);w=.01+(1-z*z)
        norms=np.maximum(np.linalg.norm(w[:,None]*mat,axis=0),1e-25)
        co=np.linalg.lstsq(w[:,None]*mat/norms,-w*r,rcond=2e-13)[0]/norms
        keep=np.zeros(deg+1);keep[::2]=co;p=Chebyshev(keep);v=peak(held,p);report.append([deg,v])
        if v<best[0]:best=(v,combine(map(F,p.coef),basis(len(p.coef),'C')),deg)
    return best[1],dict(trials=report,selected=best[2],validation_source_sup=best[0])


def refined(old,cfg,report):
    q=Q(0)
    iso=old['exact_root_and_gaps'];l,r=map(Q,iso['bracket'])
    if not iso['complete'] or not all(iso['strict_positive_codimension_one'].values()):raise ValueError('saved ground bracket or gaps absent')
    ref=next(t for t in iso['signed_tests'] if Q(t['b'])==l and t['ground_sign']==-1)
    a,b,ea,eb,info=reference(l,r,list(map(Q,ref['A'])))
    report(dict(ground=info,trial_parameter=str(q)))
    sigma=Q(21,25);u=Q(1);s0,dq=map(F,old['selection'][:2])
    M=max(map(Q,iso['one_sided_integral_upper']));block=cfg['blocks'];base=Box.bounds(l,r);trial={}
    for k in (0,2,4,6,8):
        if k not in (0,6) and not q:continue
        if k:
            v=list(map(F,old['mixed_polar_fields'][str(k)][0]));factor=Q(2*k,k-1)*(q/dq if k!=6 else 1)
            W=scale(combine(v,basis(len(v),'C')),factor)
        else:W=[0]
        if k==6:W,fit=proposal(a,b,(l+r)/2,W,cfg,sigma);report(dict(trial_field=fit))
        trial[k]=[Table(W,j,block) for j in range(block)]
    A=[Table(a,j,block) for j in range(block)];B=[Table(b,j,block) for j in range(block)]
    def kernel(x,j,k):
        av=A[j].values(x,3);bv=B[j].values(x,3);ww=trial[k][j].values(x,5)
        zz=T2(x,ONE);AA=T2(av[0]+ea,*av[1:]);BB=T2(bv[0]+eb,*bv[1:])
        return one(k,zz,AA,BB,base,T2(*ww[:3]),T2(*ww[1:4]),T2(*ww[2:5]),sigma,q,u)
    last=None
    for d in cfg['depths']:
        n=block*(1<<d);U={k:Q(0) for k in trial};ab={k:[Q(0),Q(0)] for k in trial};integ=ZERO
        for i in range(n):
            z0,z1=Q(i,n),Q(i+1,n);j=i//(1<<d);xi=Box.bounds(z0,z1);xc=Box.exact((z0+z1)/2)
            dx=Box.bounds((z0-z1)/2,(z1-z0)/2);sq=Box.bounds(0,(z1-z0)**2/8)
            for k in trial:
                full=kernel(xi,j,k);center=kernel(xc,j,k)
                vals=[a.x.meet(c.x+c.d*dx+a.dd*sq) if isinstance(a,T2) else Box.exact(a) for a,c in zip(full,center)]
                su=1-z0*z0
                rt=Box.exact(1+z0).sqrt()
                U[k]+=Q((Box.exact(Q(vals[0].mag(),DEN))/rt).b,n*DEN)
                ab[k][0]+=Q(vals[1].mag(),DEN)**2*su**3/n
                ab[k][1]+=Q(vals[2].mag(),DEN)*Q(Box.exact(su*(1-z0)).sqrt().b,DEN)/n
                integ+=vals[3]/n
        rem=Q(0);info={}
        for k in trial:
            if k==0:continue
            if k==2:C=Q(8,5)
            else:
                gap=min(Q(9,4)*(1-(k*k-1)*M),Q(9,4)*Q(k*k-9,8))
                shift=1+(k*k-1)*(1/l-2)
                C=1+shift/gap
            response=Q(Box.exact(ab[k][0]).sqrt().b,DEN)+ab[k][1]
            rem+=2*C*U[k]*response
            info[str(k)]=dict(weak_residual_l1_upper=str(U[k]),response_dual_upper=str(response),inverse_bound=str(C))
        signed=2*integ+Box.bounds(-rem,rem);last=dict(q=str(q),cells=n,uncorrected=(2*integ).serialized(),
            absolute_true_field_remainder=str(rem),channels=info,whole=signed.serialized(),sign=1 if signed.a>0 else -1 if signed.b<0 else 0)
        report(last)
        if last['sign']:break
    return last
