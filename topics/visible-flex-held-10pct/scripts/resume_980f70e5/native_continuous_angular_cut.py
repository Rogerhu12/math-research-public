"""Verify the genuine continuous-circle implicit angular root at a fixed 32-mode native cut and its slope derivative."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from native_interval_physical_slope import BITS,DEN,Box,Dual,derivative,number,sha

b=Box.point


def trig(n,m,freq):
    # 2*pi/512 = (pi/2)/128. All 512 real trigonometric nodes are algebraic.
    assert n==512 and freq==list(range(2,2*m+1,2))
    c=b(0)
    for _ in range(7):c=((1+c)/2).sqrt()
    s=(1-c*c).sqrt();x=b(1);y=b(0);values=[]
    for _ in range(n):values.append((x,y));x,y=x*c-y*s,x*s+y*c
    rt=b(2).sqrt();C=np.empty((n,m+1),dtype=object);S=np.empty((n,m),dtype=object)
    for a in range(n):
        C[a,0]=b(1)
        for j,k in enumerate(freq):
            co,si=values[a*k%n];C[a,j+1]=rt*co;S[a,j]=rt*si
    return C,S


def phi(l,p,t,W,E):
    k=l-t;V=2*k+k*k+E*p*p;u=W*V;ss=1-W*p*p;d=(1-u).sqrt()
    fc=u*(2+d)/(2*d*(1+d)*(1+d));gc=W*(p*p+ss*V/(1+d))/(ss*d)
    return (k*k+E*p*p)/2+k*t+V*fc+(1+k)*t*gc


def ball(x,r):return x+Box(-r,r)


def knots(data,stage,cert):
    cfg=json.loads(data.read_text());receipt=json.loads((cert/'return.json').read_text());m=cfg['modes'];n=cfg['quadrature'];freq=cfg['freq']
    assert m==32 and n==512 and cfg['orientation']==1 and receipt['finite_certificate'] and receipt['modes']==m
    assert sha(cert/'claim-graph.npy')==receipt['claim'] and sha(stage/'root/verified-state.npz')==receipt['source_root']
    with np.load(stage/'root/verified-state.npz') as z:
        raw=z['states'][0];stored=raw.copy();stored[m:]*=cfg['rho'];assert np.array_equal(stored,cfg['state'][:2*m]);assert np.array_equal(z['graph'].ravel(),cfg['graph'])
    assert json.loads((stage/'jets/jets.json').read_text())['jets']==cfg['jets']
    G=np.load(cert/'claim-graph.npy');orig=cfg['g'];r=b(orig['r']);w=b(orig['w']);mu=b(cfg['mu']);W=w*w;E=1+W
    rt=b(2).sqrt();rho=b(2048).sqrt().sqrt();assert W.h<b(Fraction(1,64)).l and r.l>0 and w.l>0 and mu.l>0
    C,S=trig(n,m,freq);trial_L=np.array([b(f) for f in cfg['L']],dtype=object)
    p_coeff=np.array([-f*r*r*r*b(float(q))/(rt*w) for f,q in zip(freq,raw[:m],strict=True)],dtype=object)
    Tcoeff=np.array([f*p for f,p in zip(freq,p_coeff,strict=True)],dtype=object)
    L=C@trial_L;P=S@p_coeff;T=C[:,1:]@Tcoeff
    fac=b(12).sqrt()*mu/(rt*r*r*r*r*W);mom_target=[b(0)]+[fac*rho*b(float(q)) for q in raw[m:]]
    # Weighted Laurent-polynomial bounds on the entire closed region 4/5<=|z|<=5/4.
    R=Fraction(5,4);basis=[b(1)]+[b(R**k+R**(-k))/rt for k in freq]
    root_radius=b(Fraction(1,2**65)).h
    def coef_max(v):return Box(v.magnitude(),v.magnitude())
    lp=sum((coef_max(x)+Box(root_radius,root_radius))*g for x,g in zip(trial_L,basis,strict=True))
    pp=sum(coef_max(x)*g for x,g in zip(p_coeff,basis[1:],strict=True));tp=sum(coef_max(x)*g for x,g in zip(Tcoeff,basis[1:],strict=True))
    assert max(lp.h,pp.h,tp.h)<b(Fraction(1,32)).l
    maxC=b(2*R**max(freq));alias=b(Fraction(2,R**n-1))
    # Bound the three projected integrands, valid throughout the verified complex annulus.
    errF=(alias*4*maxC).h;errB=(alias*64*maxC*maxC).h
    errQ=(alias*64*maxC*maxC*max(freq)*(1+max(freq))/r).h
    single=np.array([phi(L[a],P[a],T[a],W,E) for a in range(n)],dtype=object)
    center=trial_L+C.T@single/n-np.asarray(mom_target,dtype=object)
    residual=max(v.magnitude() for v in center)+errF
    dL=[];qproj=np.empty((n,m),dtype=object);scale=[-f/(rt*r) for f in freq]
    for a in range(n):
        lv=ball(L[a],-((-root_radius*sum(x.magnitude() for x in C[a]))//DEN))
        dL.append(phi(Dual(lv,1),Dual(P[a]),Dual(T[a]),Dual(W),Dual(E)).p)
        qP,qT=derivative(lv,P[a],T[a],W,E)
        for j in range(m):qproj[a,j]=scale[j]*(qP*S[a,j]+qT*freq[j]*C[a,j+1])
    deriv=C.T@(np.array(dL,dtype=object)[:,None]*C)/n
    deriv=np.vectorize(lambda x:ball(x,errB),otypes=[object])(deriv)
    beta=max(sum(v.magnitude() for v in row) for row in deriv);assert beta<DEN
    root_error=-((-residual*DEN)//(DEN-beta));assert root_error<root_radius
    U=-(C.T@qproj)/n;U=np.vectorize(lambda x:ball(x,errQ),otypes=[object])(U)
    gam=fac*rho*w/(r*r*r*r)
    for i in range(m):
        for j in range(m):U[i+1,j]+=gam*ball(b(float(G[i,j])),b(receipt['claim_row_sum_errors'][i]).h)
    B=deriv.copy()
    for i in range(m+1):B[i,i]+=1
    mid=np.vectorize(lambda x:x.midpoint(),otypes=[float]);array=np.vectorize(b,otypes=[object]);Z=array(np.linalg.solve(mid(B),mid(U)))
    RZ=U-B@Z;err=[-((-max(v.magnitude() for v in RZ[:,j])*DEN)//(DEN-beta)) for j in range(m)]
    slopes=np.empty_like(Z);rr=b(float(.295));assert rr.l==rr.h==r.l==r.h
    for i in range(m+1):
        for j in range(m):
            z=ball(Z[i,j],err[j]);slopes[i,j]=rr*(z if i==0 else rt*z+(b(freq[i-1]**2)/r if i-1==j else 0))
    return slopes,dict(field=receipt['field'],metric=receipt['metric'],source_root=receipt['source_root'],material=sha(data),
                         certificate=sha(cert/'return.json'),claim=receipt['claim'],quadrature=n,modes=m,integer_bits=BITS,
                         root_ball=number(root_radius,True),continuous_root_residual=number(residual,True),root_error=number(root_error,True),
                         derivative_contraction=number(beta,True),maximum_L_in_complex_annulus=number(lp.h,True),
                         maximum_P_in_complex_annulus=number(pp.h,True),maximum_Ptheta_in_complex_annulus=number(tp.h,True),
                         projection_quadrature_error=number(errF,True),jacobian_entry_quadrature_error=number(errB,True),
                         Q_direction_quadrature_error=number(errQ,True),solved_scaled_L_error_max=number(max(err),True))


def run(a):
    values=[];sources=[]
    for mat,st,cert in zip(a.materials,a.stages,a.certificates,strict=True):
        arr,rec=knots(mat,st,cert);values.append(arr);sources.append(rec)
    assert all(sources[0][k]==sources[1][k] for k in ('field','metric','modes'))
    rows=[]
    for (i,j),v in np.ndenumerate(values[1]-values[0]):rows.append((max(0,v.l,-v.h),v.magnitude(),i,j,v.l,v.h))
    peak=max(rows,key=lambda z:z[0]);i,j=peak[2:4];other=max(z[1] for z in rows if z[2:4]!=(i,j))
    result=dict(sources=sources,source=sha(Path(__file__)),interval_source=sha(Path(__file__).with_name('native_interval_physical_slope.py')),
                shape=list(values[0].shape),max_entry=[number(peak[0],False),number(max(z[1] for z in rows),True)],
                unique=peak[0]>other,mode=[2*i,2*(j+1)],witness_signed=[number(peak[4],False),number(peak[5],True)],
                other_upper=number(other,True))
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('materials','stages','certificates'):p.add_argument('--'+k,nargs=2,type=Path,required=True)
    p.add_argument('--out',required=True,type=Path);run(p.parse_args())
