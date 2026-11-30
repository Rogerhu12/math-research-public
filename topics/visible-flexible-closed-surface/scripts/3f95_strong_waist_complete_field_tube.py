"""All-time interval normal-tube test of a literal six-chart periodic torus.

The independent variables are meridian coordinate v, co-rotating label theta,
and normalized time h.  Every native and correction jet is expressed in the
same instantaneous cylindrical frame before its two forms are compared.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import argparse,hashlib,importlib.util,json
import numpy as np
def load(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
D=load('3f95_strong_waist_complete_field_diameter')
B,S,I,rat=D.B,D.S,D.I,D.rat
zero=I(0)
def wide(z,r):
    r=I.co(r);return z+I(-r.h,r.h)
def mag(a):return I(np.maximum(-a.l,a.h))
def dotV(a,b):return sum((v*w for v,w in zip(a,b,strict=True)),zero)
def temporal(c,a,b):
    # Shifted Legendre polynomials on a rational subinterval, evaluated
    # symbolically in unit coordinates. Convert powers to Bernstein controls.
    degree=c.l.shape[0]-1
    w0=2*a-1;w1=2*(b-a)
    polys=[[Q(1)]]
    if degree:polys.append([w0,w1])
    for k in range(1,degree):
        prev=polys[-2];cur=polys[-1];p=[Q(0)]*(k+2)
        for j,v in enumerate(cur):
            p[j]+=(2*k+1)*w0*v;p[j+1]+=(2*k+1)*w1*v
        for j,v in enumerate(prev):p[j]-=k*v
        polys.append([v/(k+1) for v in p])
    values=[]
    for i in range(degree+1):
        row=zero
        for k,coeff in enumerate(polys):
            w=sum(v*Q(comb(i,j),comb(degree,j)) for j,v in enumerate(coeff[:i+1]))
            if w:row=row+rat(w)*c[k]
        values.append(row)
    return I(np.minimum.reduce([v.l for v in values]),np.maximum.reduce([v.h for v in values]))
def turn(x,y,co,si):return [x*co+y*si,y*co-x*si]
def static_angles(n,h0,h1,modes):
    # Midpoints are exact rational turns; endpoint spread uses |sin'|,|cos'|<=1.
    mid=(h0+h1)/12
    half=rat(Q(1,2*n)+(h1-h0)/12)*2*S.D.PI
    M=max(3,modes);x=D.ang_grid(n,M)
    def exact(k):
        c=D.trig(mid,k);s=D.trig(mid,k,False)
        a=x[k]*c-x[M+k]*s;b=x[M+k]*c+x[k]*s
        return wide(a,k*half),wide(b,k*half)
    cs,sn=zip(*(exact(k) for k in range(1,modes+1)))
    angles=[I(np.ones(n)),*cs,*sn]
    dtheta=rat(Q(3,n))*S.D.PI
    return angles,wide(x[3],dtheta),wide(x[M+3],dtheta)
def deriv_controls(c):
    n=c.shape[1];raw=I(c);out=[raw]
    for i in range(3):
        raw=n*(raw[:,np.arange(1,n+1)%n]-raw);out.append(raw)
    return out
def basis_values(q,n,p):
    if q==1:q=Q(0)
    span=int(q*n);t=q*n-span
    z=[[Q(j==k) for k in range(p+1)] for j in range(p+1)]
    for d in range(1,p+1):
        for j in range(p,d-1,-1):
            s=(t+p-j)/(p+1-d);z[j]=[(1-s)*a+s*b for a,b in zip(z[j-1],z[j])]
    return [(span+j)%n for j in range(p+1)],z[-1]
def angular(z,ab,b):
    N=len(ab[0].l);m=(len(ab)-1)//2;s=I(np.zeros((z.l.shape[0],N,3)))
    if not b:s=s+z[:,0:1,:]
    for k in range(1,m+1):
        xx,yy=z[:,k:k+1,:],z[:,m+k:m+k+1,:]
        if b==1:xx,yy=k*yy,-k*xx
        if b==2:xx,yy=-k*k*xx,-k*k*yy
        s=s+xx*ab[k][None,:,None]+yy*ab[m+k][None,:,None]
    return s
class Block:
    def __init__(self,raw,h0,h1,n,bins):
        self.bins=bins;self.spans=raw[0].l.shape[1];m=(raw[0].l.shape[2]-1)//2
        ab,self.c,self.s=static_angles(n,h0,h1,m)
        self.z={};self.cache={};self.cos=ab[1];self.sin=ab[m+1]
        for d in range(4):
            z=temporal(raw[d],h0,h1)
            for b in range(min(2,3-d)+1):self.z[d,b]=angular(z,ab,b)
    def radial(self,qs,a,b):
        mid=np.clip(np.rint((qs.l+qs.h)*.5*self.bins).astype(int),0,self.bins)
        rows=[]
        for j in mid:
            tag=(int(j),a,b)
            if tag not in self.cache:
                if len(self.cache)>=128:self.cache.clear()
                q=Q(int(j),self.bins);ids,ws=basis_values(q,self.spans,5-a);T=self.z[a,b]
                self.cache[tag]=sum((rat(w)*T[i] for i,w in zip(ids,ws,strict=True)),zero)
            rows.append(self.cache[tag])
        center=D.stack(rows)
        err=mag(qs-I(mid)/self.bins)
        lip=[]
        for l,h in zip(qs.l,qs.h,strict=True):
            lo=min(l,float(mid[len(lip)])/self.bins);hi=max(h,float(mid[len(lip)])/self.bins)
            # Add a full adjacent knot on both sides to absorb floor rounding and wrap.
            k0=int(np.floor(self.spans*lo))-1;k1=int(np.ceil(self.spans*hi))+1
            ids=np.arange(k0,k1+5-a,dtype=int)%self.spans
            lip.append(np.max(D.absmax(self.z[a+1,b][ids]),axis=0))
        return wide(center,err[:,None,None]*I(np.stack(lip)))
    def correction(self,qs,q1,q2):
        P,V,U,A,B,C=[self.radial(qs,a,b) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        f=q1[:,None,None];d=q2[:,None,None]
        out=[]
        for row in [P,V*f,U,A*f.square()+V*d,B*f,C]:
            x,y,z=[row[:,:,i] for i in range(3)]
            out.append([*turn(x,y,self.cos,self.sin),z])
        return out

def native(kind,j,sub,root):
    l,h=sub[0][0],sub[-1][1]
    v=S.rows([S.box(a,b) for a,b in sub])
    if kind=='flat':
        r=I(1)+rat(Q(3,25))*v
        if h<=Q(1,6):
            old=(r,rat(Q(3,25)),zero,rat(S.c*S.fz),zero,zero,*([zero]*6))
            P=[list(old[:3]),list(old[3:6]),[zero]*3,[zero]*3,[zero]*3]
        else:
            o=S.flat((rat(Q(3,25))*v-rat(Q(1,50)))/rat(Q(1,10)))
            old=[z*rat(Q(6,5)**(i%3)) for i,z in enumerate(o)];P=B.coeff('flat',v,old,(False,False))
    else:
        if kind=='outer':
            a0,a1=zip(*(root.enclose(a,b) for a,b in sub))
            p,bb=[S.rows([S.box(*t) for t in z]) for z in (a0,a1)]
        else:p=bb=zero
        old=S.physical(v,p,bb,kind=='outer',h<=S.d)
        P=B.coeff(kind,v,old,(h<=Q(21,100),kind=='outer' and l>=Q(706,1000) and h<=Q(906,1000)))
    if j>=3:
        P=list(P);P[1]=[-q for q in P[1]];P[4]=[-q for q in P[4]]
    speed=(old[1].square()+old[4].square()).sqrt()
    ds=(old[1]*old[2]+old[4]*old[5])/speed
    return P,speed+I(np.zeros_like(v.l)),ds+I(np.zeros_like(v.l))

def pay(P,delta,j,kind,sub,cb,sb):
    J=B.physical(P,cb,sb)
    P,V,U,A,Bx,C=[[q+w for q,w in zip(z,d,strict=True)] for z,d in zip(J,delta,strict=True)]
    marker=kind=='flat' and sub[0][0]<Q(13,120) and sub[-1][1]>Q(7,120)
    if marker:
        r=Q(51,50);dr=Q(3,25);height=rat(Q(1,10**7));grad=rat(Q(49,10**5))
        P[2]=wide(P[2],height);V[2]=wide(V[2],grad*rat(dr));U[2]=wide(U[2],grad*rat(r))
        Bx[2]=wide(Bx[2],grad*rat(dr));C[2]=wide(C[2],grad*rat(r))
    N=S.cross(V,U)
    if (kind=='inner')!=(j>=3):N=[-z for z in N]
    nn=S.norm2(N).sqrt();n=[z/nn for z in N]
    rho=S.norm2(P[:2]).sqrt();K=rat(Q(100,37));e=S.norm2(V);f=dotV(V,U);g=S.norm2(U)
    m0=K*e;m1=K*g
    if marker:
        # The full spatial Hessian on the original flat parameterization
        # lies between +/-2.24*(dr^2 dv^2+r^2 du^2), without doubling its norm.
        m0=m0-rat(Q(224,100)*dr*dr)*mag(n[2]);m1=m1-rat(Q(224,100)*r*r)*mag(n[2])
    kk=[]
    for sig in (-1,1):
        a=m0+sig*dotV(n,A);c=m1+sig*dotV(n,C);b=K*f+sig*dotV(n,Bx)
        kk.append(np.minimum(np.minimum(a.l,c.l),(a*c-b.square()).l))
    supp=dotV(P,n)-rat(S.axis)*dotV(P[:2],n[:2])/rho
    off=rat(S.axis)*(P[0]*n[1]-P[1]*n[0]).square()/S.powi(rho-rat(S.tube),3)
    # Straight homotopy from the 13b map to the child must miss the
    # z-axis and the core circle, not just at its two endpoints.
    # The same stationary marker is present in both endpoint heights.
    base=list(J[0])
    if marker:base[2]=wide(base[2],height)
    hom=[I(np.minimum(x.l,y.l),np.maximum(x.h,y.h)) for x,y in zip(base,P,strict=True)]
    axis=rat(S.axis);hr=S.norm2(hom[:2]).sqrt()
    core=(hr.l>axis.h)|(hr.h<axis.l)|(hom[2].l>0)|(hom[2].h<0)
    degree=np.all(core&(hom[0].l>0),axis=1)
    return [np.minimum(*kk).min(axis=1),supp.l.min(axis=1),off.h.max(axis=1),rho.l.min(axis=1),degree]
def run(field,nr,na,nt,hfirst,hend,expect,jlist,prior=None,out=None):
    c,spans,modes,degree=D.read_field(field)
    key=hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest()
    if key!=expect:raise ValueError(('field',key,expect))
    cuts=sorted({Q(i,nr) for i in range(nr+1)}|{Q(1,6),Q(7,120),Q(13,120),S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000)})
    arc,kinds,pre=D.arc_edges(cuts);L=pre[-1];root=S.F.Bound();tiles=[]
    old=None;old_times=0;expected_cover=Q(len(jlist)*(hend-hfirst),nt);paid_volume=Q(0)
    global0=[np.inf,np.inf,-np.inf,np.inf]
    if prior:
        data=json.loads(Path(prior).read_text())
        if not(data.get('degree_checked') is True and data['key']==key and nr%data['nr']==0 and nt%data['nt']==0 and na>=data['na']
               and data['charts']==jlist and hfirst*data['nt']==data['hfirst']*nt
               and hend*data['nt']==data['hend']*nt):
            raise ValueError('prior field or domain mismatch')
        old_times=data['nt'];old={};expected_cover=Q(0);global0=data['accepted_bounds']
        for j,t,l,h in data['deferred']:
            l,h=Q(l),Q(h);expected_cover+=(h-l)/old_times
            old.setdefault((j,t),[]).append((l,h))
        paid_volume=Q(data['paid_volume'])
    def needed(j,t,sub):
        if old is None:return [True]*len(sub)
        from bisect import bisect_right
        items=old.get((j,t*old_times//nt),[])
        def member(l,h):
            pos=bisect_right(items,(l,Q(2)))-1
            return pos>=0 and items[pos][0]<=l<=h<=items[pos][1]
        return [member(l,h) for l,h in sub]
    if old is not None:
        for rows in old.values():rows.sort()
    active={}
    if old is not None:
        for (j,t),rows in old.items():active.setdefault(j,set()).update(rows)
        for j,rows in active.items():
            merged=[]
            for l,h in sorted(rows):
                if merged and l<=merged[-1][1]:merged[-1]=(merged[-1][0],max(h,merged[-1][1]))
                else:merged.append((l,h))
            active[j]=merged
    covers=Q(0);unpaid=[]
    raw=deriv_controls(c)
    for j in jlist:
        kind=kinds[j];rev=j in (0,1,3);sg=-1 if rev else 1;ap=arc[kind]
        ids=[i for i in range(len(cuts)-1)];runs=[]
        idx=0
        for i in ids:
            l,h=cuts[i:i+2]
            if old is not None:
                rows=active.get(j,[])
                while idx<len(rows) and rows[idx][1]<=l:idx+=1
                if idx==len(rows) or rows[idx][0]>=h:continue
            tag=(h<=S.d,h<=Q(1,6),h<=Q(7,120),h<=Q(13,120),h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000),h<=Q(706,1000))
            if not runs or tag!=runs[-1][0] or len(runs[-1][1])>=8:runs.append((tag,[]))
            runs[-1][1].append(i)
        for _,l in runs:
            sub=[(cuts[i],cuts[i+1]) for i in l];p,s,d=native(kind,j,sub,root)
            q=I(ap.l[l],ap.h[np.array(l)+1]);q=(pre[j]+(ap[-1]-q if rev else q))/L
            tiles.append((j,kind,sub,p,q,sg*s[:,0]/L,sg*d[:,0]/L))
    ncell=0;bad=0;worst=np.array([np.inf,np.inf,-np.inf,np.inf]);firstbad=[]
    for jj in range(hfirst,hend):
        if old is not None and not any((j,jj*old_times//nt) in old for j in jlist):continue
        h0=Q(jj,nt);h1=Q(jj+1,nt);T=Block(raw,h0,h1,na,4096);bad0=bad
        for j,kind,sub,p,q,q1,q2 in tiles:
            which=needed(j,jj,sub)
            if not any(which):continue
            d=T.correction(q,q1,q2);a,s,o,r,rad=pay(p,d,j,kind,sub,T.c,T.s)
            for i,(l,h) in enumerate(sub):
                if not which[i]:continue
                covers+=(h-l)/nt
                ncell+=1;values=[a[i],s[i],o[i],r[i]];worst=np.array([min(worst[0],a[i]),min(worst[1],s[i]),max(worst[2],o[i]),min(worst[3],r[i])])
                if not (a[i]>0 and s[i]>.37000000001 and o[i]<2 and r[i]>.37000000001 and rad[i]):
                    bad+=1;unpaid.append([j,jj,str(l),str(h)])
                    if len(firstbad)<4:firstbad.append([j,float(l),float(h),jj,values])
                else:
                    paid_volume+=(h-l)/nt
                    global0=[min(global0[0],a[i]),min(global0[1],s[i]),max(global0[2],o[i]),min(global0[3],r[i])]
        print(json.dumps(dict(time_slab=[jj,nt],bad_added=bad-bad0,field=key)),flush=True)
    if covers!=expected_cover:raise ArithmeticError(('forest lost or duplicated area',covers,expected_cover))
    if paid_volume+sum((Q(h)-Q(l))/nt for _,_,l,h in unpaid)!=Q(len(jlist)*(hend-hfirst),nt):
        raise ArithmeticError('incomplete requested region')
    if out:
        Path(out).write_text(json.dumps(dict(key=key,degree_checked=True,nr=nr,nt=nt,na=na,charts=jlist,hfirst=hfirst,hend=hend,
                    deferred=unpaid,paid_volume=str(paid_volume),accepted_bounds=global0)))
    print(json.dumps(dict(field=key,space=[spans,modes,degree],charts=jlist,time_slabs=[hfirst,hend,nt],angular=na,radial=nr,
             radial_time_tiles=ncell,unresolved=bad,worst=worst.tolist(),firstbad=firstbad,
             all_time=hfirst==0 and hend==nt and jlist==list(range(6)) and bad==0)),flush=True)
    return bad
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field');p.add_argument('--radial',type=int,default=512)
    p.add_argument('--angles',type=int,default=512);p.add_argument('--times',type=int,default=64)
    p.add_argument('--prior',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);p.add_argument('--charts',default='012345')
    p.add_argument('--expected',default=D.DIGEST);a=p.parse_args();stop=a.stop if a.stop is not None else a.times
    if not(0<=a.start<stop<=a.times and a.angles%4==0):raise ValueError('cover')
    if run(a.field,a.radial,a.angles,a.times,a.start,stop,a.expected,[int(z) for z in a.charts],a.prior,a.out):raise SystemExit(1)

