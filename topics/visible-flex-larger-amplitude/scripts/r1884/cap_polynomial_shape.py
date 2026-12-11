"""Directed two-jet coefficient and spatial curvature enclosures for the exact R1876 finite disk."""
import json,os,math
from pathlib import Path
import numpy as np
from flint import arb,fmpz_mat,ctx
ctx.prec=240
Q=257
R=144
T=24
S=1<<160
SC=1<<280
SUM=S*SC
def fixed(a):
    # Quantization with absolute error <2/S, including interval storage.
    v=a*S
    assert v.is_finite() and v.rad().upper()<arb('.01')
    return int(v.mid().floor().unique_fmpz())
def dct(n):
    c=[(arb.pi()*i/n).cos() for i in range(2*n)]
    return [[fixed(c[(i*k)%(2*n)]*(2 if k not in (0,n) else 1)/(2*n if i in (0,n) else n))
             for i in range(n+1)] for k in range(n+1)]
def fourier(n):
    c=[(2*arb.pi()*i/n).cos() for i in range(n)];s=[(2*arb.pi()*i/n).sin() for i in range(n)]
    return [[fixed(arb(1)/n)]*n]+[[fixed(2*tab[(i*k)%n]/n) for i in range(n)] for k in range(1,n//2+1) for tab in (c,s)]
def apply_int(x,A,axis):
    a=np.moveaxis(x,axis,0);n=a.shape[0];orig=a.shape;a=a.reshape(n,-1)
    out=np.empty(a.shape,dtype=object);A=fmpz_mat(A)
    for j in range(0,a.shape[1],384):
        z=a[:,j:j+384];B=A*fmpz_mat(z.tolist());o=np.array([[int(B[k,i])//S for i in range(z.shape[1])] for k in range(n)],dtype=object)
        out[:,j:j+384]=o
    return np.moveaxis(out.reshape(orig),0,axis)
def radial_der(p):
    a=np.zeros_like(p)
    for k in range(R,0,-1):
        a[:,k-1]=2*k*p[:,k]+(a[:,k+1] if k+1<=R else 0)
    a[:,0]//=2
    return -2*a
def divide_y(p):
    # Drop the pole value, then divide by y=(1-z)/2 in Chebyshev z.
    b=np.zeros_like(p)
    for k in range(R,1,-1):
        b[:,k-1]=2*b[:,k]-(b[:,k+1] if k+1<=R else 0)-4*p[:,k]
    b[:,0]=b[:,1]-b[:,2]//2-2*p[:,1]
    return b
def ang(p):
    z=np.zeros_like(p);n=np.arange(1,129,dtype=object)[None,None,:]
    z[:,:,1::2]=n*p[:,:,2::2];z[:,:,2::2]=-n*p[:,:,1::2]
    return z
def mul_y(v):
    zv=np.zeros_like(v);zv[1]=v[0];zv[0:-1]+=v[1:]//2;zv[2:]+=v[1:-1]//2
    return (v-zv)//2
def cut():
    a=np.zeros(R+1,dtype=object);a[0]=SC
    for _ in range(128):a=a-mul_y(a)
    a=a+128*mul_y(a)+(128*129//2)*mul_y(mul_y(a))
    return mul_y(a),mul_y(mul_y(a))
def rawfixed(v):
    def one(x):
        a,b=float(x).as_integer_ratio()
        return a*S//b
    return np.frompyfunc(one,1,1)(v)
def pack(v):
    nt,nr,nm=23,60,48
    trunc=v[:nt+1,:nr+1,:2*nm+1]
    tail=(np.abs(v).sum()-np.abs(trunc).sum())/SUM
    d=np.asarray(trunc,dtype=float)/float(SUM);total=(np.abs(v).sum()/SUM)
    assert np.isfinite(d).all() and np.isfinite(tail) and total<1.e7
    rad=1.000000001*float(tail)+5e-12+5e-16*float(total)
    return d,rad
def coefficients():
    data=np.load('source-data/whole-radial-cartesian-cap.npz')['position']
    assert data.shape==(25,145,257,3) and np.max(np.abs(data))<4 and np.isfinite(data).all()
    assert np.all(data[:,0]==data[:,0,:1])
    A=(dct(T),dct(R),fourier(Q));wc,wc2=cut()
    result=[[None]*3 for _ in range(5)];radii=np.zeros((5,3))
    for component in range(3):
        v=rawfixed(data[...,component])
        for i in (0,1,2):v=apply_int(v,A[i],i)
        b=divide_y(v);bp=radial_der(b)
        u=-b.sum(axis=1);u[:,1:3]=0
        w=-bp.sum(axis=1);w[:,0]=0;w[:,3:5]=0
        v=v*SC+wc[None,:,None]*u[:,None,:]+wc2[None,:,None]*w[:,None,:]
        b=divide_y(v);bp=radial_der(b);cc=divide_y(b)
        U=radial_der(v)
        def save(i,a):
            result[i][component],radii[i,component]=pack(a)
        save(0,U);save(1,ang(b));save(2,radial_der(U));save(3,ang(bp));save(4,ang(ang(cc))+cc+bp)
        print('CAP_JET_COEFFICIENT_COMPONENT',component,radii[:,component].tolist(),flush=True)
    np.savez_compressed('enclosed-cap-jets.npz',coeff=np.array(result),tail=radii)
    Path('enclosed-cap-jets.json').write_text(json.dumps(dict(tails=radii.tolist(),kept=[23,60,48],integerBits=160,cutBits=280)))
def nodebasis(n,m,kind):
    if kind=='c':
        av=[float((arb.pi()*i/m).cos()) for i in range(2*m)]
        return np.array(av)[(np.arange(m+1)[:,None]*np.arange(n+1))%(2*m)]
    av=[float((2*arb.pi()*i/m).cos()) for i in range(m)];bv=[float((2*arb.pi()*i/m).sin()) for i in range(m)]
    arg=np.arange(m)[:,None]*np.arange(1,n+1)%m
    v=np.empty((m,2*n+1));v[:,0]=1;v[:,1::2]=np.array(av)[arg];v[:,2::2]=np.array(bv)[arg]
    return v
class I:
    def __init__(self,c,e=0.):self.c=c;self.e=e
    def add(a,b):return I(a.c+b.c,(a.e+b.e+3e-15*(abs(a.c)+abs(b.c))+1e-70)*1.000000001)
    def neg(a):return I(-a.c,a.e)
    def sub(a,b):return a.add(b.neg())
    def mul(a,b):return I(a.c*b.c,((abs(a.c)+a.e)*b.e+a.e*abs(b.c)+3e-15*abs(a.c*b.c)+1e-70)*1.000000001)
    def div(a,b):
        dl=b.c-b.e
        assert np.all(dl>0)
        c=a.c/b.c;e=(a.e+abs(c)*b.e)/dl
        return I(c,(e+3e-15*abs(c)+1e-70)*1.000000001)
    def lo(a):return np.nextafter(a.c-a.e,-np.inf)
    def hi(a):return np.nextafter(a.c+a.e,np.inf)
    def sq(a):
        c=a.c*a.c
        return I(c,(a.e*(2*abs(a.c)+a.e)+3e-15*c+1e-70)*1.000000001)
    def root(a):
        l=np.sqrt(np.maximum(0,a.lo()));u=np.sqrt(np.maximum(0,a.hi()));v=(l+u)*.5
        return I(v,((u-l)*.5+5e-15*(u+1e-50))*1.000000001)
def dotv(a,b):return a[0].mul(b[0]).add(a[1].mul(b[1])).add(a[2].mul(b[2]))
def cross(a,b):return [a[(i+1)%3].mul(b[(i+2)%3]).sub(a[(i+2)%3].mul(b[(i+1)%3])) for i in range(3)]
def lower_eig(a,b,c):
    # Monotonicity in the two diagonals and in the absolute off-diagonal.
    x=a.lo();z=c.lo();w=np.abs(b.c)+b.e
    return (x+z-np.hypot(x-z,2*w))*.5-1e-12*(1+abs(x)+abs(z)+w)
def bound(A,B,err,rim,C):
    # Each array at a temporal end is (y nodes,q nodes,5,3). Cellwise
    # multilinear interpolation is a convex combination of the eight actual vertices.
    mn=np.minimum(A,B);mx=np.maximum(A,B)
    if not rim:
        mn=np.minimum(mn[:-1],mn[1:]);mx=np.maximum(mx[:-1],mx[1:])
    else:mn=mn[-1:];mx=mx[-1:]
    mn=np.minimum(mn,np.roll(mn,-1,axis=1));mx=np.maximum(mx,np.roll(mx,-1,axis=1))
    vc=(mn+mx)*.5;ve=(mx-mn)*.5+err+1.e-14*(1+np.abs(vc))
    vv=[[I(vc[...,k,i],ve[...,k,i]) for i in range(3)] for k in range(5)]
    U,V,W,S,T=vv;N=cross(U,V);det=dotv(N,N);nn=det.root();n=[v.div(nn) for v in N]
    E=dotv(U,U);G=dotv(V,V);f=dotv(U,V)
    h=dotv(n,W).neg();m=dotv(n,S).neg();k=dotv(n,T).neg()
    pos=lower_eig(h,m,k);major=lower_eig(I(C).mul(E).sub(h),I(C).mul(f).sub(m),I(C).mul(G).sub(k))
    if rim:
        # X_qq=T-U on y=1. The two scalar signs give planar convexity and
        # inward geodesic curvature without dividing by boundary speeds.
        D=[G.mul(u).sub(f.mul(v)) for u,v in zip(U,V)];acc=[t.sub(u) for t,u in zip(T,U)]
        proj=cross(V,acc)[2].lo();geod=dotv(D,acc).neg().lo()
        ret=(np.min(proj),np.min(geod))
    else:ret=(np.min(pos),np.min(major))
    if not np.isfinite(ret).all():raise FloatingPointError('shape enclosure')
    return ret
def verify():
    part=int(os.environ['SECTION']);data=np.load('coeff/enclosed-cap-jets.npz');h=data['coeff'];rad=data['tail']
    # The derivative ranges refer to the retained polynomial alone. Omitted
    # true modes are covered by their coefficient one-norm for all phases.
    ny,nq,nt=768,1024,144
    t=nodebasis(23,nt,'c');y=nodebasis(60,ny,'c');q=nodebasis(48,nq,'f')
    e=np.abs(h)
    sy=np.einsum('pctrk,r->pc',e,np.arange(61,dtype=float)**2)
    sq=np.einsum('pctrk,k->pc',e,((np.arange(97)+1)//2)**2)
    st=np.einsum('pctrk,t->pc',e,np.arange(24,dtype=float)**2)
    error=(rad+(sy*(np.pi/ny)**2+sq*(2*np.pi/nq)**2+st*(np.pi/nt)**2)/8)*1.00000001+2e-12*(1+e.sum(axis=(2,3,4)))
    rimerr=(rad+(sq*(2*np.pi/nq)**2+st*(np.pi/nt)**2)/8)*1.00000001+2e-12*(1+e.sum(axis=(2,3,4)))
    def at(i):
        a=np.einsum('t,pctrk->rkpc',t[i],h,optimize=True)
        out=(y@a.reshape(61,-1)).reshape(ny+1,97,15)
        return (q@out.transpose(1,0,2).reshape(97,-1)).reshape(nq,ny+1,5,3).transpose(1,0,2,3)
    start=part*(nt//6);last=at(start);rec=[];rim=[];sample=[]
    for it in range(start,start+nt//6):
        curr=at(it+1);lo=np.full(2,np.inf);nodes=np.full(2,np.inf)
        for a in range(0,ny,48):
            aa=last[a:a+49];bb=curr[a:a+49]
            lo=np.minimum(lo,bound(aa,bb,error,False,3.014))
            # A lower resolution-independent diagnostic for responsibility,
            # computed at the actual position two-jet centers.
            m0=aa[::12,::32];U,V,W,S,H=[m0[...,i,:] for i in range(5)]
            N=np.cross(U,V);N/=np.linalg.norm(N,axis=-1)[...,None]
            dot=lambda a,b:np.sum(a*b,axis=-1)
            hh=-dot(N,W);mm=-dot(N,S);kk=-dot(N,H);E0=dot(U,U);f0=dot(U,V);G0=dot(V,V);D0=E0*G0-f0*f0
            av=(G0*hh-2*f0*mm+E0*kk)/(2*D0);K=(hh*kk-mm*mm)/D0
            rt=np.sqrt(np.maximum(av*av-K,0));nodes=np.minimum(nodes,[np.min(av-rt),3.014-np.max(av+rt)])
        edge=bound(last[-1:],curr[-1:],rimerr,True,3.014)
        rec.append(lo.tolist());rim.append([float(x) for x in edge]);sample.append(nodes.tolist());last=curr
        print('CAP_SHAPE_SLAB',it,rec[-1],rim[-1],sample[-1],flush=True)
    out=dict(part=part,shapeLower=np.min(rec,axis=0).tolist(),rimLower=np.min(rim,axis=0).tolist(),
             sampled=np.min(sample,axis=0).tolist(),errors=error.tolist(),shape=rec,rim=rim)
    Path('cap-polynomial-shape.json').write_text(json.dumps(out,allow_nan=False))
    print('COMPLETE_CAP_SHAPE',part,out['shapeLower'],out['rimLower'],out['sampled'],flush=True)
if __name__=='__main__':
    if os.environ.get('COEFFICIENT_JOB')=='1':coefficients()
    else:verify()
