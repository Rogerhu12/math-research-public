"""Three directed cubic coefficient evaluations for all static horizontal elliptic means."""
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from fractions import Fraction as Q
from r935_directed_elliptic_threefold_cubic_at_the_true_ground_and_two_anisotropies import (
    Box,T2,DEN,ZERO,ONE,Table,F,basis,combine,scale,reference,one,geometry)

def at(pol,x):
    f=Q(0)
    for y in reversed(pol):f=f*x+y
    return f


def proposal(k,a,b,mid,old,options,sigma,q,u):
    sample=options['fit_nodes'];limit=Q(1,1<<16);power=(k-2)//2
    degrees=options['fit_degrees']
    def points(n,shift):return [min(Q(1)-limit,Q(round(((1+np.cos((j+shift)*np.pi/n))/2)*(1<<32)),1<<32)) for j in range(n)]
    def rows(tags):
        zs=[];src=[];coef=[]
        for zz in tags:
            z=Box.exact(zz);av=Box.exact(at(a,zz));bv=Box.exact(at(b,zz))
            rhs=one(k,z,av,bv,Box.exact(mid),ZERO,ZERO,ZERO,sigma,q,u)[0]
            L=geometry(z,av,bv,Box.exact(mid))[3];s=1-zz**2
            zs.append(float(zz));src.append(float(Q(rhs.a+rhs.b,2*DEN)/s**power))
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
        return float(np.max(np.abs((r+operator(z,L,v,vp,vpp))*(1-z*z)**power)))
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



def trial_fields(old, source, cfg, geometry_data):
    sigma,q,u=source
    lo,hi,a,b,ea,eb=geometry_data
    dq=F(old['selection'][1]);fields={};fits={}
    for k in ((2,4,8) if q else (0,6)):
        if not k:
            fields[k]=[Q(0)]
            continue
        if k!=6:
            cc=old['mixed_polar_fields'][str(k)][0]
            original=scale(combine(map(F,cc),basis(len(cc),'C')),Q(2*k,k-1)*q/dq)
        else:
            original=[Q(0)]
        fields[k],fits[k]=proposal(k,a,b,(lo+hi)/2,original,cfg,sigma,q,u)
    return fields,fits


def whole(old, source, cfg, gaps, record):
    iso=old['exact_root_and_gaps'];lo,hi=map(Q,iso['bracket'])
    row=next(v for v in iso['signed_tests'] if Q(v['b'])==lo and v['ground_sign']==-1)
    a,b,ea,eb,ground=reference(lo,hi,list(map(Q,row['A'])))
    fields,fits=trial_fields(old,source,cfg,(lo,hi,a,b,ea,eb))
    record(dict(round='finite trial',source=list(map(str,source)),fits=fits,trial_fields={k:list(map(str,v)) for k,v in fields.items()}))
    blocks=cfg['blocks'];BB=Box.bounds(lo,hi)
    A=[Table(a,j,blocks) for j in range(blocks)];B=[Table(b,j,blocks) for j in range(blocks)]
    W={k:[Table(v,j,blocks) for j in range(blocks)] for k,v in fields.items()}
    M=max(map(Q,iso['one_sided_integral_upper']))
    def kernel(x,j,k,kind):
        av=A[j].values(x,3);bv=B[j].values(x,3);ww=W[k][j].values(x,5)
        if kind=='nuisance':
            aa=T2(av[0]+ea,ea);bb=T2(bv[0]+eb,eb);z=T2(x)
            w,wp,wpp=(T2(v) for v in ww[:3])
        else:
            ea0=ea if kind=='range' else ZERO;eb0=eb if kind=='range' else ZERO
            aa=T2(av[0]+ea0,*av[1:]);bb=T2(bv[0]+eb0,*bv[1:]);z=T2(x,ONE)
            w,wp,wpp=T2(*ww[:3]),T2(*ww[1:4]),T2(*ww[2:5])
        return one(k,z,aa,bb,BB,w,wp,wpp,*source)
    for depth in cfg['depths']:
        n=blocks*(1<<depth);integ=ZERO;U={k:Q(0) for k in fields};ab={k:[Q(0),Q(0)] for k in fields}
        for i in range(n):
            z0,z1=Q(i,n),Q(i+1,n);xc=Box.exact((z0+z1)/2);xi=Box.bounds(z0,z1);j=i//(1<<depth)
            dx=Box.bounds(-Q(1,2*n),Q(1,2*n));square=Box.bounds(0,Q(1,8*n*n))
            for k in fields:
                center=kernel(xc,j,k,'nominal')[3];local=kernel(xi,j,k,'nominal')[3]
                correction=kernel(xi,j,k,'nuisance')[3].d
                integ+=(center.x+local.dd*Q(1,24*n*n)+correction)/n
                if not k:continue
                center=kernel(xc,j,k,'range');local=kernel(xi,j,k,'range')
                f=[v.x.meet(c.x+c.d*dx+v.dd*square) for v,c in zip(local[:3],center[:3])]
                su=1-z0**2
                U[k]+=Q((Box(f[0].mag())/Box.exact(1+z0).sqrt()).b,n*DEN)
                ab[k][0]+=Q(f[1].mag(),DEN)**2*su**3/n
                ab[k][1]+=Q(f[2].mag(),DEN)*Q(Box.exact(su*(1-z0)).sqrt().b,DEN)/n
        rem=Q(0);details={}
        for k in fields:
            if not k:continue
            if k==2:previous=Q(8,5)
            else:
                gap=min(Q(9,4)*(1-(k*k-1)*M),Q(9,4)*Q(k*k-9,8))
                previous=1+(1+(k*k-1)*(1/lo-2))/gap
            upper=min(previous,Q(gaps[k]['inverse_norm_upper'])) if k in gaps and gaps[k]['proved'] else previous
            response=Q(Box.exact(ab[k][0]).sqrt().b,DEN)+ab[k][1]
            rem+=2*upper*U[k]*response
            details[k]=dict(weak_residual_upper=str(U[k]),inverse_upper=str(upper),work_response_upper=str(response))
        ans=2*integ+Box.bounds(-rem,rem)
        report=dict(source=list(map(str,source)),cells=n,nominal_and_ground_tube=(2*integ).serialized(),
                    meridian_error=str(rem),channels=details,whole=ans.serialized())
        record(report)
        if Q(ans.b-ans.a,DEN)<Q(cfg['coefficient_width']):break
    return report
