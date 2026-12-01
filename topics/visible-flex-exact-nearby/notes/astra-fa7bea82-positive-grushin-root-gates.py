"""Signed turning-circle angular kernel with integer outward rounding and original packets."""
import argparse
import bisect
import gzip
import io
import json
import math
import runpy
from fractions import Fraction as F
from pathlib import Path
import numpy as np

shared=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-char-gates.py')))
sha,ends,sql,sqh=(shared[k] for k in ('sha','ends','sqrtlo','sqrthi'))
amin,amax,cut=map(F,('.2383968742994','.2383968743003','.2384058742994'))
start=amax+F('1e-7')
last=F('.34')
rho=F('.045')
E,Z,X=map(F,('4.83e-9','6.667889e-9','5.6e-7'))
# A fixed-point integer n denotes n / SCALE.
SCALE=10**32
def ceil(x):return -(-x//1)
def down(x):return int(x*SCALE//1)
def up(x):return int(ceil(x*SCALE))
def mul(x,y):return (x*y+SCALE-1)//SCALE
def div(x,y):return (x*SCALE+y-1)//y
def root2(x):
    return math.isqrt(x*SCALE)+1
def cube_floor(n):
    if not n:return 0
    z=1<<((n.bit_length()+2)//3)
    while True:
        nxt=(2*z+n//(z*z))//3
        if nxt>=z:return z
        z=nxt
def cblo(x):return cube_floor(x*SCALE**2)

def jets(directory):
    index=(directory/'original-row-parts-index.json').read_bytes()
    assert sha(index)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    table=[]
    for z in json.loads(index)['parts']:
        if z['indices'][1]<=2700 or z['indices'][0]>=5300:continue
        raw=(directory/z['file']).read_bytes()
        assert len(raw)==z['bytes'] and sha(raw)==z['sha256']
        for row in json.loads(gzip.decompress(raw))['rows']:
            l,r=map(F,row['interval'])
            if r<=amin or last<=l:continue
            w,m=row['intrinsic_whole_third_jets'],row['intrinsic_midpoint_jets']
            def tight(k,der):
                lo,hi=ends(w[k]);a,b=ends(m[k])
                slope=max(map(abs,ends(w[der])))*(r-l)/2
                return max(a-slope,lo),min(b+slope,hi)
            kl,kh=tight('K','K1');kpl,kph=tight('K1','K2')
            gl,gh=tight('gamma','gamma1');sl,sh=tight('s','s1')
            bb=max(map(abs,tight('beta','beta1')))
            if l<start and r>amin:
                assert kpl>=59 and kph<=61 and max(map(abs,ends(w['K2'])))<18000
                assert max(map(abs,ends(w['gamma1'])))<1
            table.append((l,r,(kl,kh,kpl,kph,gl,gh,sl,sh,bb)))
    return table

def check_cubics(directory):
    # Every table includes both signed trigonometric rows and the independent scalar.
    for n,digest in [(1,'3aeb38bf0577207cafcad3a59e43ed5a04a4c9cf9a703c4c3c4088c963a09106'),
                     (2,'a317c6f491295d8e46aa5d4b3da84c1f26bd16d5fb65260f3d3459e1f9c6210e')]:
        path,=directory.rglob('moving-m32*part%03d.npz.gz'%n)
        raw=path.read_bytes();assert sha(raw)==digest
        with np.load(io.BytesIO(gzip.decompress(raw))) as q:
            tags=list(map(lambda x:F.from_float(float(x)),q['radial_nodes']))
            coeff=q['piece_coefficients']; assert coeff.shape==(4,len(tags)-1,65)
            if n==1:assert tags[0]<amin<tags[-1]
            else:assert tags[0]==seam and tags[-1]>last
            seam=tags[-1]
            for i,(l,r) in enumerate(zip(tags,tags[1:])):
                if r<=amin or l>=last:continue
                h=r-l;A=[]
                for j in range(65):
                    c=[abs(F.from_float(float(x))) for x in coeff[:,i,j]]
                    A.append(F(6890507429876859,9007199254740992)*(c[3]+h*(c[2]+h*(c[1]+h*c[0]))))
                extra=F('2e-9') # full selected direction and actual continuous repair
                assert sum(A[:32])+extra+X<F('.65')
                assert sum(A[33:])+extra+2*X<F('.70')
                assert A[32]+extra+Z<F('.005')

def angular(xl,xh,muh,sighi,dmu,bb,du,fx,g):
    # On this one radial interval all arguments except the flag dr are fixed-point upper
    # bounds, apart from xl (optical lower). dx,dy are never inferred from midpoints.
    one=SCALE;R=down(rho);r2=R*R//one;halfpi=up(F('1.571'))
    if xl>=R:return 0,0,0,0
    # 2/C_{1/3} < .238; the reflected half-disk factor is already included.
    W0=div(up(F('.238')),cblo(xl));y=0
    ymax=math.isqrt(R*R-xl*xl)+1
    sums=[0]*5;rx=0
    while y<ymax:
        yy=min(ymax,max(xl//100, y+y//32+1))
        a=(xl*xl+y*y)//one
        b=(xh*xh+yy*yy+one-1)//one
        if a>=r2:break
        chi=max(0,one-(a*one//r2))
        ar=math.isqrt(a*one);alo=ar*cblo(a)//one
        assert alo>0
        W=div(W0,alo)
        L=mul(W,xh);M=mul(mul(W,muh),yy)
        V=mul(chi,root2(mul(L,L)+mul(M,M)))
        # The cutoff volume is exactly 2 W Rlocal^2 sigma / rho^2.
        cutoff=div(mul(2*W0,mul(cblo(root2(b))+1,sighi)),r2)
        ty=min(one,div(mul(yy,yy),a))
        det=mul(up(F(5,3)),mul(chi,ty))+2*div(mul(yy,yy),r2)
        dg=mul(du,root2(mul(mul(L,chi+det),mul(L,chi+det))+
                              mul(mul(M,chi+max(chi,mul(up(F(2,3)),chi)+2*div(mul(yy,yy),r2))),
                                  mul(M,chi+max(chi,mul(up(F(2,3)),chi)+2*div(mul(yy,yy),r2))))))
        vv=mul(dmu,mul(mul(W,yy),chi))
        length=2*(yy-y)
        vals=(mul(cutoff,cutoff),mul(dg,dg),mul(V,V),mul(vv,vv),V)
        for j,val in enumerate(vals):sums[j]+=mul(length,val)
        rx+=mul(length,dg+mul(fx,V)+vv)
        y=yy
    l2=[root2(mul(halfpi,s)) for s in sums[:4]]
    return l2[0],l2[1]+mul(bb,l2[2])+l2[3],mul(sums[4],g),mul(up(X),rx)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for nm in ('original_parts','primitive','grams','mask'):ap.add_argument(nm,type=Path)
    a=ap.parse_args()
    check_cubics(a.original_parts)
    jets0=jets(a.original_parts)
    shared['sources'].__globals__.update(L=amin,R=last)
    src=shared['sources'](a.primitive)
    shared['grams'].__globals__.update(L=cut,R=last)
    gr=[(amin,cut,(F('.83'),F(1)))]+shared['grams'](a.grams,a.mask)
    tables=(jets0,src,gr)
    for tab in tables:
        assert tab[0][0]<=amin and tab[-1][1]>=last and all(v[1]==w[0] for v,w in zip(tab,tab[1:]))
    starts=[[r[0] for r in tab] for tab in tables]
    def data(l,r):
        out=[]
        for tab,ks in zip(tables,starts):
            row=tab[bisect.bisect_right(ks,l)-1]
            assert row[0]<=l<r<=row[1]
            out.append(row[2])
        return out
    def rf(l,r):
        (kl,kh,kpl,kph,gl,gh,sl,sh,B),(g0,A,D),(wc,H)=data(l,r)
        ml,mh=-sh-F('.005'),-sl+F('.005')
        assert ml>1 and mh<F('1.14') and gh>gl>0 and kh<1
        s0,s1=gl*ml,gh*mh
        return kl,kh,kpl,kph,s0,s1,B,gh,g0,D,wc,H
    marks={amin,start,last,*[v for tab in tables for row in tab for v in row[:2] if amin<v<last]}
    step=start-amin
    while step<last-amin:
        marks.add(amin+step)
        step=F(ceil(step*F(65,64)*10**17),10**17)
    marks=sorted(marks)
    # The uncertain root and the complete first positive segment have analytic expenses.
    for l,r in zip(marks,marks[1:]):
        if l>=start:break
        kl,kh,kpl,kph,s0,s1,B,gh,g0,D,wc,H=rf(l,r)
        assert kpl>=59 and kph<=61 and s0>1 and s1<2 and B<1 and gh<2 and D<6 and g0<F('1e-7')
    # On this segment |s'|<50, true C=8.413..., |mu'-mu sigma/(3x)|<1400 sqrt(t).
    # Source, cutoff, and drift combined have the following conservative integral bound.
    dt=start-amin
    # x <= (4/3) sqrt(61) dt^(3/2), x^(-1/3) <= (2 sqrt(59)/3)^(-1/3) dt^(-1/2).
    # Use the safer bounds sigma*x^(-1/3)<12, mu*x^(-1/3)<6, rho^(1/3)<.36.
    # Integrating the full signed kernel in y gives L1<1.2, M1<3.1, B-mismatch<1300.
    tiny=dt*((8*F('.238')*12/F('.045')**1*X)+(6*5*(F('1.2')+F('3.1'))*X)
             +(F('1.2')+F('3.1'))*(40*X+F('2e-7'))+1300*X)
    cuts=(20,30,40,60,80,100)
    totals={k:[F(0),F(0),tiny] for k in cuts}
    tlo,thi=start-amax,start-amin
    # Directed endpoint enclosures for K and optical x at the first mark.
    kl0,kh0=59*tlo,61*thi
    xl=F(2,3)*sql(59*tlo)*tlo
    xh=F(4,3)*sqh(61*thi)*thi
    count=0
    for l,r in zip(marks,marks[1:]):
        if l<start:continue
        kl,kh,kpl,kph,sl,sh,B,gh,g0,D,wc,H=rf(l,r)
        dt=r-l
        kd0,kd1=kl0+min(F(0),dt*kpl),kh0+max(F(0),dt*kph)
        km=max(kl,kd0);kM=min(kh,kd1);assert 0<km<=kM
        ml,mh=sql(km),sqh(kM);slo,shi=sl*ml,sh*mh
        xu=xh+dt*shi
        if xl>rho:break
        # Entire K'/(2mu)-mu*sigma/(3x) in the original angular kernel.
        dm=max(abs(kp/(2*m)-k*ss/(3*xx)) for kp in (kpl,kph)
               for m in (ml,mh) for k in (km,kM) for ss in (sl,sh) for xx in (xl,xu))
        # The algebraic cancellation estimate is used in the native turning-piece window.
        if r<amin+F('0.00002'):
            assert kpl>=59 and kph<=61
            dm=min(dm,F(21050)*(r-amin)/(2*ml))
        U,V,M,P=map(F,('.65','1.85','1.14','.70'))
        drift=B*(U**2+kM*(2*M*P+P**2))
        raw=sqh(U**2+V**2);dual=sqh(U**2+(kM*V)**2)
        pot=B*(1+U**2+kM*V**2+2*raw*dual+D*2*dual/4)
        sup=B*(1+U**2+kM*V**2+2*raw*dual+F('.393')*D*2*dual)
        q0,q1,f0,f1=(F(n,SCALE) for n in angular(down(xl),up(xu),up(mh),up(shi),up(dm),up(pot),
                                                up(drift),up(sup),up(gh*D*Z+g0)))
        for k,(s2,low,rst) in totals.items():
            q,fee=(q0,f0+f1) if xl<rho/k else (q0+q1,f0)
            totals[k]=[s2+F(up(dt*q*q/wc),SCALE),
                       low+F(up(dt*q*(H*(Z+F('3.84e-10'))+F('2.32e-9'))),SCALE),rst+F(up(dt*fee),SCALE)]
        # Retain the full directed radius error without denominator growth.
        ns=lambda t:F(down(t),SCALE);ps=lambda t:F(up(t),SCALE)
        kl0=ns(max(kl,kl0+dt*kpl));kh0=ps(min(kh,kh0+dt*kph))
        xl=ns(xl+dt*slo);xh=ps(xu);count+=1
    assert xl>=rho and count>0
    k=min(totals,key=lambda n:E*sqh(totals[n][0])+sum(totals[n][1:]))
    s2,low,rst=totals[k];out=E*sqh(s2)+low+rst
    za=F('3.04e-9')+F('3.84e-10')
    print('radial cells',count,'optical split denominator',k,'charged',float(E*sqh(s2)),'scalar and trial',float(low),
          'pointwise integrals',float(rst),'root odd',float(out),'root component sum',float(out+za))
    assert out+za<F('5.6e-7')

if __name__=='__main__':
    main()
