"""Directed-grid position envelope with a vector-valued two-coordinate interpolation remainder."""
import argparse
import hashlib
import math
import numpy as np
from mpmath import iv
from two_cuff_source_enclosure import Q,I,box,bessel,checked_radius
from two_cuff_source_basis import transform
from two_cuff_open_field import make_open_keys
from two_cuff_fixed_shape import digest

def endpoints(v):
    return np.nextafter(float(v.a),-np.inf),np.nextafter(float(v.b),np.inf)

def angular(keys,N):
    L=Q('2.2');p=Q('.7');bi=Q('.23');bo=Q('.02');R=checked_radius(1024)
    T0=transform(5,2.2,.08,.02)[0][:,33:38].copy()
    assert digest(T0)=='85488bbeff68bc6780569d02731fc426d6cb4ef54972650be01484bf2c603499'
    T=[[Q(float(s)) for s in row] for row in T0];cols=[];fourier=make_open_keys(1,5)
    for k in range(5):
        ci,co=T[33][k],T[34][k];az=[]
        for q in (0,1):
            a,b,c=[T[35+3*q+n][k] for n in range(3)];d=10*a+65*b+246*c;ci+=(-1)**q*d;co-=(-1)**q*d
            l3=(-1)**(q+1)*L*iv.pi/3;l4=(-1)**(q+1)*L*iv.pi/2
            az.extend((l3*a+(8*l3+l4)*b+(36*l3+8*l4)*c,L*iv.pi**2*c/10))
        cols.append((ci,co,*az))
    a=[p*bessel(k,bi)/(1+2*k) for k in range(-14,15)]
    nodes=[];pref=[iv.mpc(0)];der=[]
    for j in range(N+1):
        u=j*iv.pi/N;t=Q(6*j)/N-3
        if abs(6*j-3*N)<N:
            z=1/(1-t*t);e=iv.exp(1-z);f=t*e;fp=(6/iv.pi)*e*(1-2*t*t*z*z)
        else:f=fp=Q(0)
        ei=iv.exp(I*bi*iv.sin(2*u));ki=1+2*bi*iv.cos(2*u);eo=iv.exp(I*bo*f);ko=1+bo*fp
        der.append(I*iv.exp(I*u)*(eo-1))
        nodes.append((u,ei/ki-1,1-1/ki**2,eo/ko-1,1-1/ko**2))
    h=iv.pi/N
    for j in range(N):pref.append(pref[-1]+h*(der[j]+der[j+1])/2)
    err=box(8*(iv.pi/3)*h*h/8)
    out=np.empty((N+1,2+len(keys)+6,3,2))
    mmax=int(max(m for _,m,_,_ in keys));zero=Q(0);one=Q(1)
    for j,(u,ai,zi,ao,zo) in enumerate(nodes):
        di=sum(v*iv.exp(2*I*k*u) for k,v in zip(range(-14,15),a))-p+iv.mpc(box(Q('1e-23')),box(Q('1e-23')))
        do=R*iv.exp(-I*u)*(pref[j]-pref[-1]/2+iv.mpc(err,err))
        trig=[(iv.cos(2*n*u),iv.sin(2*n*u)) for n in range(mmax+1)]
        special=[]
        for k,(ci,co,cai,czi,cao,czo) in enumerate(cols):
            base=[zero,zero,zero]
            for n,(_,m,c,t) in enumerate(fourier):base[c]+=T[n][k]*trig[m][int((c==1)^(t==1))]
            hor=ci*di+co*do+cai*ai+cao*ao
            special.append([base[0]+hor.real,base[1]+hor.imag,base[2]+czi*zi+czo*zo])
        waves=[[one,zero,zero],[zero,zero,one]]
        for _,m,c,t in keys:
            if t==2:waves.append(special[c]);continue
            row=[zero,zero,zero];row[c]=trig[m][int((c==1)^(t==1))];waves.append(row)
        waves.extend(([di.real,di.imag,zero],[do.real,do.imag,zero],[ai.real,ai.imag,zero],[ao.real,ao.imag,zero],
                      [zero,zero,zi],[zero,zero,zo]))
        out[j]=[[endpoints(v) for v in row] for row in waves]
    return out

def powers(p,q):
    if p<0 or q<0:return Q(0)
    return Q(p**p*q**q)/((p+q)**(p+q)) if p+q else Q(1)

def radial(x,keys,N):
    jmax=int(keys[:,0].max());M=len(keys)//(jmax+1);C=np.array([Q(float(q)) for q in x],dtype=object).reshape(-1,M)
    L=Q('2.2');H=Q('.11');P=Q('.7');w=Q('.08')
    def chi(a):
        if a<=Q('.5'):return Q(1)
        if a>=1:return Q(0)
        z=2*a-1;return 1-10*z**3+15*z**4-6*z**5
    phi=[];h=Q(1)/N
    for j in range(N+1):
        y=Q(j)/N;v=iv.pi*(y*y*(3-2*y)-4*y*y*chi(y/w)+4*(1-y)**2*chi((1-y)/w))
        phi.append((iv.sin(v),iv.cos(v)))
    r=P;z=H;err=box(L*1300*h*h/12);out=np.empty((N+1,2+M+6,2))
    for i in range(N+1):
        if i:r+=L*h*(phi[i-1][0]+phi[i][0])/2;z+=L*h*(phi[i-1][1]+phi[i][1])/2
        y=Q(i)/N;t=2*y-1;g=(4*y*(1-y))**6;pol=[Q(1),t]
        for j in range(2,jmax+1):pol.append(((2*j-1)*t*pol[-1]-(j-1)*pol[-2])/j)
        free=(np.array(pol,dtype=object)@C)*g
        q=1-10*y**3+15*y**4-6*y**5;di=q;do=1-q;aa=[];zz=[]
        for side,b in enumerate((y,1-y)):
            p3,p4,p5=[b**k*(1-b)**8 for k in (3,4,5)]
            d=10*p3+65*p4+246*p5;di+=(-1)**side*d;do-=(-1)**side*d
            l3=(-1)**(side+1)*L*iv.pi/3;l4=(-1)**(side+1)*L*iv.pi/2
            aa.append(l3*p3+(8*l3+l4)*p4+(36*l3+8*l4)*p5);zz.append(L*iv.pi**2*p5/10)
        row=[r+err,z+err,*free,di,do,*aa,*zz];out[i]=[endpoints(v) for v in row]
    return out

def curvature_bounds(x,keys):
    L=Q('2.2');bi=Q('.23');bo=Q('.02');P=Q('.7');R=Q('1.78')
    def trace(b,f1,f2,f3):
        s=1-b*f1
        return ((b*f1+b*f2/s)**2+b*f2+b*f3/s+(b*f2/s)**2)/s,6*(b*f2)**2/s**4+2*b*f3/s**3
    ui,zi=trace(bi,2,4,8);uo,zo=trace(bo,8,360,52000)
    di=P*bi;do=iv.pi*R*bo/6;ddi=P*(3*bi)+di;ddo=R*(9*bo)+do
    def scale(p,q):
        return p*(p-1)*powers(p-2,q)+2*p*q*powers(p-1,q-1)+q*(q-1)*powers(p,q-2)
    sy=L*iv.pi*(Q('1.5')+4*Q('.08')*(2+Q('3.75')))+360*(di+do)
    su=ddi+ddo
    for h,b,U,Z in ((2*bi,bi,ui,zi),(8*bo,bo,uo,zo)):
        um=h/(1-h)+b;zm=1/(1-h)**2-1
        for power,dm,am,zm0 in ((3,10,L*iv.pi/3,0),(4,65,L*iv.pi*(Q(8)/3+Q('.5')),0),
                                 (5,246,L*iv.pi*16,L*iv.pi**2/10)):
            sy+=scale(power,8)*(dm*(di+do)+am*um+zm0*zm)
            su+=powers(power,8)*(dm*(ddi+ddo)+am*U+zm0*Z)
    # Certified by the same per-column computation in projected-angle-diameter-proof;
    # this coarser bound also follows directly from the reduced six primitive coefficients.
    T=transform(5,2.2,.08,.02)[0][:,33:38]
    for k in range(5):
        v=[Q(float(z)) for z in T[:,k]];d0,d1=v[33],v[34];D=Q(0)
        for n,(_,m,c,t) in enumerate(make_open_keys(1,5)):D+=abs(v[n])*(2*m)**2
        for q,(U,Z) in enumerate(((ui,zi),(uo,zo))):
            a,b,c=v[35+3*q:38+3*q];d=10*a+65*b+246*c;d0+=(-1)**q*d;d1-=(-1)**q*d
            l3=(-1)**(q+1)*L*iv.pi/3;l4=(-1)**(q+1)*L*iv.pi/2
            D+=abs(l3*a+(8*l3+l4)*b+(36*l3+8*l4)*c)*U+abs(L*iv.pi**2*c/10)*Z
        assert D+abs(d0)*ddi+abs(d1)*ddo < 150000
    for (j,m,c,t),coef in zip(keys,x):
        j,m=int(j),int(m);q=abs(Q(float(coef)));sy+=q*(528+96*j*j+4*j**4)*(2 if t==2 else 1)
        su+=q*(150000 if t==2 else 4*m*m)
    return sy,su

def run(a):
    angular_data=None;last_keys=None
    for name in a.inputs:
        d=np.load(name);x=d['coeff'];keys=d['keys'];M=len(x)//(int(keys[:,0].max())+1);ku=keys[:M]
        if last_keys is None or not np.array_equal(ku,last_keys):angular_data=angular(ku,a.nu);last_keys=ku
        A=radial(x,keys,a.ny);sy,su=curvature_bounds(x,keys);mx=0.
        B=angular_data
        for i in range(0,len(A),24):
            b=A[i:i+24];AC=(b[:,:,0]+b[:,:,1])/2;AR=np.maximum(AC-b[:,:,0],b[:,:,1]-AC)
            sq=np.zeros((len(b),len(B)))
            for c in range(3):
                BC=(B[:,:,c,0]+B[:,:,c,1])/2;BR=np.maximum(BC-B[:,:,c,0],B[:,:,c,1]-BC)
                scale=(abs(AC)+AR)@(abs(BC)+BR).T
                upper=abs(AC@BC.T)+abs(AC)@BR.T+AR@(abs(BC)+BR).T+2e-12*(1+scale)
                sq+=upper*upper
            mx=max(mx,float(np.sqrt(sq.max()))+1e-10)
        upper=2*(Q(mx)+sy/(8*a.ny**2)+su*iv.pi**2/(8*a.nu**2))
        D=math.ceil(float(upper.b)*1000+1e-9)
        assert D>=3600
        print('coeff',digest(x),'grid',a.ny,a.nu,'node_norm_le',mx,'second_y_u',[float(sy.b),float(su.b)],
              'diameter_milli',D,'material_ratio_gt_millionths',int((Q('.2133688')*10**9/D).a),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('inputs',nargs='+');p.add_argument('--ny',type=int,default=768);p.add_argument('--nu',type=int,default=1536)
    a=p.parse_args();assert a.nu%3==0 and a.ny>=1
    run(a)
