"""Directed whole-cell Gram and normal-coordinate checks for the reflected, nonflat waist sleeve."""
import argparse,hashlib,importlib,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from c9e73f4a_mobile_embedding import Spline
from c9e73f4a_core_metric_bound import spline_piece
k=importlib.import_module('199e704e_normal_shoulder_gram')
t=importlib.import_module('199e704e_normal_shoulder_tube')
def polynomials(data):
    e=list(map(Q,data['radius_knots']));c=np.array([Q(float(x)) for x in data['radius_accel']],dtype=object);sp=Spline(e,c);start=Q(float(data['arc_start']));L=Q(float(data['arc_end']));r=Q(float(data['waist_perimeter_radius']));p=Q(0);out=[(Q(0),start,np.array([r],dtype=object))]
    edges=sorted(set(e))
    for a,b in zip(edges[:-1],edges[1:]):
        lo=start+(L-start)*a;hi=start+(L-start)*b;h=hi-lo;acc=spline_piece(sp,a,b)
        R=np.array([r,p*h]+[x*h*h/((j+1)*(j+2)) for j,x in enumerate(acc)],dtype=object)
        out.append((lo,hi,R));r=sum(R);p=sum(j*x for j,x in enumerate(R))/h
    return out
def subpoly(P,a,b):
    return np.array([sum(x*math.comb(i,j)*a**(i-j)*b**j for i,x in list(enumerate(P))[j:]) for j in range(len(P))],dtype=object)
def convert(X,gram):
    z=np.asarray(X,dtype=float);z[:,1:-1]*=2;norm=np.sum(abs(z),axis=(1,3)).max()
    if not np.isfinite(norm) or len(z[0])>513 or (gram and not norm<31):raise ArithmeticError('coefficient norm or frequency')
    return z[...,0].swapaxes(1,2),z[...,1].swapaxes(1,2),2+math.ceil(norm)
def points(z,co,si):
    return z[0]@co-z[1]@si
def enclosures(bank,co,si,delta):
    ret=[];d=delta
    for z,z1,z2 in zip(bank,bank[1:],bank[2:]):
        w=points(z,co,si);v=points(z1,co,si);err=t.up(z[2]*2e-12+t.up(d*t.up(abs(v)+z1[2]*2e-12))+t.up(d*d*z2[2]*.51))
        ret.append([(t.dn(w-err).min(0)[a],t.up(w+err).max(0)[a]) for a in range(3)])
    return ret
def rows(X,U,Z,V,M,Y,C,R,tau):
    nn=t.cross(V,U);length=t.root(t.norm(nn));den=t.mul(length,C)
    E,G,F=t.mul(den,t.norm(V)),t.mul(den,t.norm(U)),t.mul(den,t.dot(V,U))
    ee,gg,ef=t.dot(nn,Y),t.dot(nn,Z),t.dot(nn,M)
    om=t.sub(t.mul(X[1],U[2]),t.mul(X[2],U[1]))
    det=t.sub(t.mul(V[0],om),t.mul(U[0],t.sub(t.mul(X[1],V[2]),t.mul(X[2],V[1]))))
    return [t.add(E,ee),t.sub(t.mul(t.add(E,ee),t.add(G,gg)),t.sq(t.add(F,ef))),t.sub(E,ee),t.sub(t.mul(t.sub(E,ee),t.sub(G,gg)),t.sq(t.sub(F,ef))),t.sub(t.sq(R),t.norm(X)),om,det,length,t.sub(t.neg(t.add(t.mul(nn[1],X[1]),t.mul(nn[2],X[2]))),t.mul((tau,tau),length))]
def run(a):
    h=hashlib.sha256(a.world.read_bytes()).hexdigest()
    if h!=a.sha:raise ValueError('world SHA')
    dat=np.load(a.world);H=dat['jet_coefficients'];v=list(map(Q,dat['knots']));K=np.arange(H.shape[2]);N=a.angles
    if not(0==v[0]<v[-1] and v[-1]==Q(float(dat['arc_end'])) and v==sorted(set(v)) and H.shape==(len(v),3,len(K),3) and len(K)<=513 and not H[:,:,[0,-1]].imag.any() and np.isfinite(H).all() and 4096<=N<=32768):raise ValueError('map representation')
    f=lambda x:np.vectorize(lambda z:Q(float(z)),otypes=[object])(x)
    if (H[0,0,:,0].any() or H[0,1,:,1:].any() or H[0,2,:,0].any()):raise ValueError('seam parity of the reflected whole waist')
    base=f(np.stack((H[0,0].real,H[0,0].imag),axis=-1))
    M=[[2*base[1,i,0],-2*base[1,i,1]] for i in (1,2)];det=M[0][0]*M[1][1]-M[0][1]*M[1][0];fro=sum(x*x for row in M for x in row);tail=sum((1 if j in (0,len(K)-1) else 2)*abs(base[j,i,h]) for j in range(len(K)) if j!=1 for i in (1,2) for h in (0,1))
    if det<=0 or tail*tail*fro>=det*det:raise ValueError('fundamental ellipse winding')
    def cardinal(c,ang):
        return sum((1 if j in (0,len(K)-1) else 2)*(base[j,c,0]*[1,0,-1,0][(j*ang)%4]-base[j,c,1]*[0,1,0,-1][(j*ang)%4]) for j in range(len(K)))
    gap=(abs(cardinal(2,0)-cardinal(2,2))-sum(abs(cardinal(j,1)-cardinal(j,3)) for j in range(3)))/2
    if gap<Q('0.5199'):raise ValueError('antipodal waist witness')
    if a.task=='ports':
        tab=k.certified_angles(N,K);out=t.boundary(H[-1],0,K,tab,t.up(3.141592653589794/N),t.up(.255))
        # With the inward normal the right port moves to increasing axial coordinate. Reflection gives the opposite left sign.
        print(json.dumps(dict(sha=h,right=out,waist_gap=float(gap))),flush=True)
        if min(out[0])<=0 or out[1]<=0:raise ArithmeticError('end projection')
        return
    limits=t.dn(3.84),t.up(3.84);rad=t.dn(1.27),t.up(1.27);tau=t.up(.255)
    co,si=k.certified_angles(N,np.array([1]));co=co[0];si=si[0];delta=t.up(3.141592653589794/N)
    alpha=Q(1,10**6)*(1-20*Q(2*(len(K)-1),N)**2);metric=polynomials(dat) if a.task=='gram' else [];bad=[];minima=np.full(9,np.inf);worst=0.;count=0
    for i in range(a.start,min(a.end,len(v)-1)):
        lo,hi=v[i:i+2];Hq=f(np.stack((H[i:i+2].real,H[i:i+2].imag),axis=-1));P,V=k.controls(*Hq,hi-lo);U=t.deriv(P,K)
        if a.task=='gram':
            for x,y,R in metric:
                l=max(x,lo);r=min(y,hi)
                if l>=r:continue
                rr=subpoly(R,(l-x)/(y-x),(r-l)/(y-x));rlo=np.nextafter(min(k.bcoef(rr,len(rr)-1)),-np.inf);R2=k.bcoef(np.convolve(rr,rr),10)
                if rlo<.8 or max(abs(R2))>2:raise ArithmeticError('radial budget')
                A=convert(k.restrict(V,(l-lo)/(hi-lo),(r-lo)/(hi-lo)),True);B=convert(k.restrict(U,(l-lo)/(hi-lo),(r-lo)/(hi-lo)),True);ok=True
                for jj in range(0,N,a.block):
                    ind=K[:,None]*np.arange(jj,min(jj+a.block,N))%N;c=co[ind];s=si[ind];Y=points(A,c,s).swapaxes(1,2);Z=points(B,c,s).swapaxes(1,2)
                    if max(abs(Y).max(),abs(Z).max())>=3.999:raise ArithmeticError('pointwise budget')
                    E=k.elevate(k.prod(Y,Y),10)-1;F=k.elevate(k.prod(Y,Z),10)/rlo;G=(k.elevate(k.prod(Z,Z),10)-R2[:,None])/rlo**2
                    ok=ok and k.test_psd(E,F,G,alpha);diag=np.max(abs((E+G)/2)+np.hypot((E-G)/2,F));worst=max(worst,diag)
                if not ok:bad.append(i)
                count+=1
        else:
            S=4*(V[1:]-V[:-1])/(hi-lo)
            def bank(D,n):
                all_=[]
                for _ in range(n):all_.append(convert(D,False));D=t.deriv(D,K)
                return all_
            bp,bv,bs=bank(P,5),bank(V,4),bank(S,3);lower=np.full(9,np.inf)
            for jj in range(0,N,a.block):
                ind=K[:,None]*np.arange(jj,min(jj+a.block,N))%N;c=co[ind];s=si[ind];X,U,Z=enclosures(bp,c,s,delta);Y,M=enclosures(bv,c,s,delta);SS,=enclosures(bs,c,s,delta)
                vals=rows(X,U,Z,Y,M,SS,limits,rad,tau);z=np.array([min(vv[0]) for vv in vals]);lower=np.minimum(lower,z)
            if not np.isfinite(lower).all():raise ArithmeticError('nonfinite')
            if lower.min()<=0:bad.append(i)
            minima=np.minimum(minima,lower);count+=1
        if i%50==0:print(json.dumps(dict(i=i,undecided=len(bad),diagnostic=worst,minimum=None if a.task=='gram' else minima.tolist())),flush=True)
    if not count:raise ValueError('empty')
    print(json.dumps(dict(sha=h,task=a.task,start=a.start,end=min(a.end,len(v)-1),boxes=count,undecided=bad[:6],count=len(bad),diagnostic=worst,minimum=None if a.task=='gram' else minima.tolist(),waist_motion=float(gap))),flush=True)
    if bad:raise ArithmeticError('uncertified cells')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('task',choices=('gram','geometry','ports'));p.add_argument('world',type=Path);p.add_argument('sha');p.add_argument('--angles',type=int,default=4096);p.add_argument('--block',type=int,default=512);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=1000000);run(p.parse_args())

