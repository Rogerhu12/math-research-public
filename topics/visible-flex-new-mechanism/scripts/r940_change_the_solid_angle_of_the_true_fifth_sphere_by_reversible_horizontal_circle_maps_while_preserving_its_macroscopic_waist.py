"""Change the material solid angle of a retained closed fifth sphere by exact horizontal circle maps."""
from pathlib import Path
from fractions import Fraction
from math import comb
import json,sys
import numpy as np
from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import (
    Jmul,Jfun,Jinv,RadialFields,RadialAudit,FiberWorld,FiberRoutes,AnchorField,PhysicalHeight,HeightProfile,
    DiskWorld,make_fields,restore,bank,at,TIMES,TAU,Points,tensor,WaistContacts,boundary_path_envelope,
    ReturnedPaths,joint_direction,sphere_angle_integrals)
from r940_correct_the_attained_radial_world_by_both_finite_squared_radius_metric_blocks_and_test_the_real_closed_cap import (
    SquaredField,SquareWorld,FixedRoutes,ZeroField)

def power(a,n):
    b=np.zeros_like(a);b[:,0]=1.
    for _ in range(n):b=Jmul(b,a)
    return b

def bernstein(a,n):
    b=-a.copy();b[:,0]+=1.
    return [comb(n,i)*Jmul(power(a,i),power(b,n-i)) for i in range(n+1)]

class Circles:
    def __init__(self,L,outer,h,narrow):
        self.L=(float(L),float(outer));self.h=float(h);self.top=self.h+narrow;self.m=12;self.n=4*self.m
    def basis(self,Z):
        X,Y,H=[Z[:,:,j] for j in range(3)]
        ss=Jmul(X,X)+Jmul(Y,Y);zz=Jmul(H,H);rr=ss+zz;out=np.zeros((len(Z),6,2*self.m))
        for k,L in enumerate(self.L):
            keep=(rr[:,0]<L*L)&(zz[:,0]>self.h**2)
            if not np.any(keep):continue
            aa=ss[keep]/(L*L);b=rr[keep]/(L*L);h=zz[keep]/(L*L)
            u=zz[keep].copy();u[:,0]-=self.h**2;u/=self.top**2-self.h**2
            t=u[:,0].clip(0.,1.)
            zcut=Jfun(u,t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t))
            t=1-b[:,0];rcut=Jfun(b,t**3,-3*t*t,6*t)
            factor=Jmul(zcut,rcut)/L;F=bernstein(aa,3);G=bernstein(h,2)
            for i in range(4):
                for j in range(3):out[keep,:,k*self.m+3*i+j]=Jmul(factor,Jmul(F[i],G[j]))
        return out
    def columns(self,Z):
        W=self.basis(Z);x=Z[:,:,0];y=Z[:,:,1];xx=Jmul(x,x);yy=Jmul(y,y);xy=Jmul(x,y)
        vals=np.zeros((*Z.shape,4*self.m))
        vals[:,:,0,::2]=2*Jmul(yy[:,:,None],W);vals[:,:,1,::2]=-2*Jmul(xy[:,:,None],W)
        vals[:,:,0,1::2]=-2*Jmul(xy[:,:,None],W);vals[:,:,1,1::2]=2*Jmul(xx[:,:,None],W)
        return vals
    def parameters(self,Z,c):
        W=self.basis(Z);a=W@c[::2];return a,W@c[1::2],np.zeros_like(a)
    def transform(self,Z,c):return self.with_parameter(Z,*self.parameters(Z,c))
    @staticmethod
    def with_parameter(Z,a,b,mer=None):
        x=Z[:,:,0];y=Z[:,:,1];ss=Jmul(x,x)+Jmul(y,y)
        U=Jmul(a,x)+Jmul(b,y);U[:,0]+=1.;V=Jmul(a,y)-Jmul(b,x)
        vx=x+Jmul(ss,a);vy=y+Jmul(ss,b)
        inv=Jinv(Jmul(U,U)+Jmul(V,V));xx=Jmul(Jmul(vx,U)+Jmul(vy,V),inv)
        yy=Jmul(Jmul(vy,U)-Jmul(vx,V),inv)
        if mer is not None:
            factor=mer.copy();factor[:,0]+=1.;xx=Jmul(xx,factor);yy=Jmul(yy,factor)
        return np.stack((xx,yy,Z[:,:,2]),axis=2)
    def proof(self,c):
        # Positive Bernstein weights sum to at most one in each radial layer.
        def normup(pair):
            a,b=(Fraction.from_float(float(x)) for x in pair)
            return abs(a)+abs(b)
        bound=max(sum(max(normup(pair) for pair in layer) for layer in row.reshape(2,self.m,2)) for row in c)
        return dict(admissible=bool(bound<1 and np.all(c[0,2*self.m:]==0.)),
                    all_times_horizontal_circle_parameter_upper=str(bound),
                    orientation_derivative_lower=str((1-bound)/(1+bound)) if bound<1 else None)

class MeridianCircles(Circles):
    """A horizontal-radius degree of freedom independent of the true circle angle."""
    def __init__(self,L,outer,h,narrow):
        super().__init__(L,outer,h,narrow);self.n=6*self.m
    def parameters(self,Z,c):
        W=self.basis(Z);scale=np.repeat(self.L,self.m)
        return W@c[::3],W@c[1::3],W@(scale*c[2::3])
    def columns(self,Z):
        angular=super().columns(Z);W=self.basis(Z)*np.repeat(self.L,self.m)
        vals=np.zeros((*Z.shape,self.n));vals[:,:,:,::3]=angular[:,:,:,::2];vals[:,:,:,1::3]=angular[:,:,:,1::2]
        vals[:,:,0,2::3]=Jmul(Z[:,:,0:1],W);vals[:,:,1,2::3]=Jmul(Z[:,:,1:2],W)
        return vals
    def proof(self,c):
        def q(x):return Fraction.from_float(float(x))
        total=Fraction();turn=Fraction()
        for row in c.reshape(len(TIMES),2,4,3,3):
            loss=Fraction();angle=Fraction()
            for sheet in row:
                angle+=max(abs(q(a))+abs(q(b)) for a,b,v in sheet.reshape(-1,3))
                z=sheet[:,:,2];amplitude=max(abs(q(a)) for a in z.ravel())
                diff=max(abs(q(a)-q(b)) for a,b in zip(z[1:].ravel(),z[:-1].ravel()))
                loss+=amplitude+Fraction(81,128)*diff
            turn=max(turn,angle);total=max(total,loss)
        return dict(admissible=bool(max(turn,total)<1 and np.all(c[0,3*self.m:]==0.)),
                    all_times_horizontal_circle_parameter_upper=str(turn),horizontal_radius_derivative_lower=str(1-total),
                    orientation_derivative_lower=str((1-turn)/(1+turn)) if turn<1 else None)

class SecondAzimuthMeridian(MeridianCircles):
    """An angular Cayley map whose nonzero second harmonic changes circle cross ratios."""
    def angular_fields(self,Z):
        x,y=Z[:,:,0],Z[:,:,1];W=self.basis(Z)/(4*np.repeat(self.L,self.m)**3)
        return Jmul(W,(Jmul(x,x)-Jmul(y,y))[:,:,None]),2*Jmul(W,Jmul(x,y)[:,:,None])
    def parameters(self,Z,c):
        U,V=self.angular_fields(Z);k=U@c[::3]+V@c[1::3]
        r=self.basis(Z)@(np.repeat(self.L,self.m)*c[2::3])
        return -Jmul(Z[:,:,1],k),Jmul(Z[:,:,0],k),r
    def columns(self,Z):
        x,y=Z[:,:,0],Z[:,:,1];ss=Jmul(x,x)+Jmul(y,y);U,V=self.angular_fields(Z)
        out=np.zeros((*Z.shape,self.n))
        for sl,B in ((slice(0,None,3),U),(slice(1,None,3),V)):
            H=2*Jmul(ss[:,:,None],B);out[:,:,0,sl]=-Jmul(y[:,:,None],H);out[:,:,1,sl]=Jmul(x[:,:,None],H)
        W=self.basis(Z)*np.repeat(self.L,self.m)
        out[:,:,0,2::3]=Jmul(x[:,:,None],W);out[:,:,1,2::3]=Jmul(y[:,:,None],W)
        return out
    def proof(self,c):
        p=super().proof(c);bound=Fraction(p.pop('all_times_horizontal_circle_parameter_upper'))
        p['twice_angular_derivative_upper']=str(bound)
        p['orientation_derivative_lower']=str(1-bound) if bound<1 else None
        return p

class ClosedCircleAudit(RadialAudit):
    def pole_jet(self,t):return self.W.actual_pole(float(t))

def attach(V,field,coeff):
    new=SquareWorld(V,field,coeff)
    new.actual_pole=lambda t:field.transform(V.actual_pole(t)[None],at(t,coeff))[0]
    return new

def exact_circle_pencil(Z,a,b,mer=None):
    """Rational scalar polynomials for one literal world two-jet, in ascending amplitude order."""
    F=lambda v:Fraction.from_float(float(v))
    x,y,z=([F(v) for v in Z[:,i]] for i in range(3));a=list(map(F,a));b=list(map(F,b))
    def add(*args):return [sum(x) for x in zip(*args)]
    def scale(x,s):return [s*p for p in x]
    def mul(x,y):
        q=[x[0]*v+x[i]*y[0] for i,v in enumerate(y)];q[0]=x[0]*y[0]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):q[k]+=x[i]*y[j]+x[j]*y[i]
        return q
    def prod(*args):
        v=args[0]
        for w in args[1:]:v=mul(v,w)
        return v
    ss=add(mul(x,x),mul(y,y));ab=mul(a,b);aa=mul(a,a);bb=mul(b,b)
    one=[Fraction(1)]+[Fraction()]*5
    D=[one,scale(add(mul(a,x),mul(b,y)),2),mul(ss,add(aa,bb))]
    P=[[x,scale(mul(a,ss),2),mul(ss,add(mul(add(aa,scale(bb,-1)),x),scale(mul(ab,y),2)))],
       [y,scale(mul(b,ss),2),mul(ss,add(scale(mul(ab,x),2),mul(add(bb,scale(aa,-1)),y)))],list(map(lambda p:mul(z,p),D))]
    if mer is not None and np.any(mer):
        voice=list(map(F,mer))
        for axis in (0,1):
            c=P[axis];P[axis]=[c[0],add(c[1],mul(voice,c[0])),add(c[2],mul(voice,c[1])),mul(voice,c[2])]
    def take(d,j):return RationalPoly([v[j] for v in d])
    den=take(D,0);di=[take(D,j) for j in (1,2)];position=[take(v,0) for v in P]
    T=[[den*take(v,i+1)-di[i]*take(v,0) for v in P] for i in (0,1)];H=[]
    for i,j,k in ((0,0,3),(0,1,4),(1,1,5)):
        H.append([den*den*take(v,k)-den*(di[i]*take(v,j+1)+di[j]*take(v,i+1)+take(D,k)*take(v,0))+2*di[i]*di[j]*take(v,0) for v in P])
    return den,position,T,H

class RationalPoly:
    def __init__(self,a):
        self.a=list(a)
        while len(self.a)>1 and not self.a[-1]:self.a.pop()
    def __add__(self,o):
        if not isinstance(o,RationalPoly):o=RationalPoly([o])
        a=self.a;b=o.a;n=max(len(a),len(b));return RationalPoly([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])
    __radd__=__add__
    def __mul__(self,o):
        if not isinstance(o,RationalPoly):return RationalPoly([v*o for v in self.a])
        v=[Fraction()]*(len(self.a)+len(o.a)-1)
        for i,a in enumerate(self.a):
            if a:
                for j,b in enumerate(o.a):
                    if b:v[i+j]+=a*b
        return RationalPoly(v)
    __rmul__=__mul__
    def __sub__(self,o):return self+(-1)*o
    def __rsub__(self,o):return o+self*(-1)
    def bernstein(self):
        from math import lcm
        n=len(self.a)-1
        b=[sum(self.a[j]*Fraction(comb(k,j),comb(n,j)) for j in range(k+1)) for k in range(n+1)]
        den=lcm(*(Fraction(x).denominator for x in b));return [int(x*den) for x in b]

def circle_station_rows(initial,later,tr,metric_limit,focal_limit):
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    def xt(T):
        return [T[0][(j+1)%3]*T[1][(j+2)%3]-T[1][(j+1)%3]*T[0][(j+2)%3] for j in range(3)]
    def gram(T):return [dot(T[i],T[j]) for i,j in ((0,0),(0,1),(1,1))]
    def psd(B):return [B[0]+B[2],B[0]*B[2]-B[1]*B[1]]
    d0,_,T0,_=initial;d1,_,T,H=later
    iv=[[Fraction.from_float(float(x)) for x in a] for a in tr]
    T0=[[sum(iv[i][j]*T0[j][l] for j in range(2)) for l in range(3)] for i in range(2)]
    G0=gram(T0);G=gram(T);d00=d0*d0;d11=d1*d1;e=Fraction.from_float(metric_limit)
    A=[v*d11*d11 for v in G0];B=[v*d00*d00 for v in G]
    pol=psd([(1+e)*x-y for x,y in zip(A,B)])+psd([y-(1-e)*x for x,y in zip(A,B)])
    C=xt(T);volume=dot(C,C);i,j,k=(dot(C,v) for v in H)
    g,f,h=G;Gadj=[h*i*i-2*f*i*j+g*j*j,h*i*j-f*(i*k+j*j)+g*j*k,h*j*j-2*f*j*k+g*k*k]
    r=Fraction.from_float(float(bank.RNEW))/Fraction.from_float(float(focal_limit));return pol+psd([volume*volume*x-r*r*d11*y for x,y in zip(G,Gadj)])

def circle_pair_poly(left,right,reflect,limit):
    dp,x,T,_=left;dq,y,_,_=right;Y=[u*int(v) for u,v in zip(y,reflect)]
    C=[T[0][(j+1)%3]*T[1][(j+2)%3]-T[1][(j+1)%3]*T[0][(j+2)%3] for j in range(3)]
    d=[v*dp-u*dq for u,v in zip(x,Y)];dot=lambda a,b:sum(u*v for u,v in zip(a,b))
    q=dp*dq*dot(C,d);l=dot(d,d);r=Fraction.from_float(float(bank.RNEW))/Fraction.from_float(float(limit))
    return dot(C,C)*l*l-4*r*r*q*q

def isolate_station_amplitudes(polys,depth=11):
    def halves(b):
        n=len(b)-1;l=[];r=[]
        for k in range(n+1):
            l.append(b[0]<<(n-k));r.append(b[-1]<<(n-k))
            b=[x+y for x,y in zip(b,b[1:])]
        return l,r[::-1]
    pos=[];ind=[];bad=0;stack=[([p.bernstein() for p in polys],0,0)]
    while stack:
        q,i,d=stack.pop()
        if any(max(p)<0 for p in q):bad+=1;continue
        rem=[p for p in q if min(p)<0]
        if not rem:pos.append([i,d]);continue
        if d>=depth:ind.append([i,d]);continue
        lr=[halves(p) for p in rem];stack.extend(([p[k] for p in lr],2*i+k,d+1) for k in (0,1))
    return dict(feasible_dyadic_cells=pos,unresolved_dyadic_cells=ind,strictly_excluded_cells=bad,
                polynomial_degrees=[len(p.a)-1 for p in polys])

def circle_projection_polynomials(Z,a,b):
    # Azimuth sweeps at fixed spherical latitude, with the actual radius allowed to depend on azimuth.
    x=Z[:,0];T=Z[:,1:3];ss=np.sum(x[:,:2]**2,axis=1);rr=np.sum(x*x,axis=1)
    keep=(ss>1.e-10)&(rr>1.e-10)
    I=np.flatnonzero(keep);zx=x[I];th=(-zx[:,1,None]*T[I,:,0]+zx[:,0,None]*T[I,:,1])/ss[I,None]
    vz=(T[I,:,2]-zx[:,2,None]*np.einsum('ni,nji->nj',zx,T[I])/rr[I,None])/np.sqrt(rr[I,None])
    A=np.stack((th,vz),axis=1);good=np.abs(np.linalg.det(A))>1.e-7
    I=I[good];A=A[good];v=np.linalg.solve(A,np.broadcast_to([1.,0.],(len(I),2))[:,:,None])[:,:,0]
    w=x[I,0]+1j*x[I,1];s=np.sqrt(ss[I]);zeta=w/s
    lam=a[I,0]+1j*b[I,0];q=lam*s;ds=np.einsum('ni,nji,nj->n',x[I,:2],T[I,:,:2],v)/s
    dq=ds*lam+s*np.sum(v*(a[I,1:3]+1j*b[I,1:3]),axis=1)
    N=np.stack((np.ones(len(I)),2*np.imag(zeta.conj()*dq),2*np.imag(q.conj()*dq)-abs(q)**2),axis=1)
    D=np.stack((np.ones(len(I)),2*np.real(zeta.conj()*q),abs(q)**2),axis=1)
    return I,N,D

def prepare_circle_sweep(V,F,proposal,kept):
    from scipy.spatial import cKDTree
    points=np.meshgrid(np.unique(np.r_[.001,.004,.012,.029,.06,.097,.145,.22,.62,.96,.991,(np.arange(13)+.23)/13]),
                       (np.arange(39)+.629)/39,indexing='ij');grid=np.c_[points[0].ravel(),points[1].ravel()]
    dishes=[];maxerr=0.
    for t in np.unique(np.r_[TIMES,np.linspace(0.,1.,13)]):
        t=float(t);extra=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((grid,extra[extra[:,0]<1.]))
        y,v=xy.T;Y,W,J,_=bank.map2(y,v,at(t,V.F.mc))
        aa=Points(V.F.W.p,Y,TAU*W).w;bb=Points(V.F.W.p,y,TAU*v).w
        tr=J.swapaxes(-1,-2)*np.stack((aa[0],TAU*aa[1]),axis=1)[:,None,:]/np.stack((bb[0],TAU*bb[1]),axis=1)[:,:,None]
        z0=V.any(0.,np.c_[Y,W]).z;zt=V.any(t,xy).z;pc=at(t,proposal)
        a,b,mer0=F.parameters(z0,proposal[0]);ar,br,mert=F.parameters(zt,pc)
        I,P,Q=circle_projection_polynomials(zt,ar,br)
        z=F.with_parameter(zt,.63*ar,.63*br)
        def triple(Z):return np.sum(Z[:,0]*np.cross(Z[:,1],Z[:,2]),axis=1)
        baseline=triple(zt)[I]
        reliable=abs(baseline)>1.e-7
        if reliable.any():
            d=triple(z)[I][reliable]/baseline[reliable];v=np.array([1.,.63,.63**2]);e=(P@v)/(Q@v)
            maxerr=max(maxerr,float(np.max(abs(d-e[reliable])/(1+abs(d)))))
        xx=zt[:,0];n=tensor(zt)[2];pairs=[]
        for reflect in (False,True):
            R=np.array([1.,1.,-1. if reflect else 1.]);tree=cKDTree(xx*R);ps=[];qs=[]
            for sg in (-1.,1.):
                _,j=tree.query(xx+sg*bank.RNEW*n,k=12);p=np.repeat(np.arange(len(n)),12);q=j.ravel()
                d=xx[q]*R-xx[p];norm=np.sum(d*d,axis=1);du=abs((xy[p,1]-xy[q,1]+.5)%1.-.5)
                good=(norm>(.025*bank.RNEW)**2)&(norm<(2.9*bank.RNEW)**2)
                if not reflect:good&=(abs(xy[p,0]-xy[q,0])+.7*du>.025)
                p=p[good];q=q[good]
                if len(p):
                    val=abs(np.sum(n[p]*d[good],axis=1))/norm[good];qsel=np.argsort(val)[-70:];ps.extend(p[qsel]);qs.extend(q[qsel])
            if ps:pairs.append((np.asarray(ps),np.asarray(qs),R))
        dishes.append((z0,zt,a,b,ar,br,tr,pairs,P,Q,mer0,mert))
        V.cache.clear();V.parent.cache.clear()
    if not np.isfinite(maxerr) or maxerr>9e-7:raise ArithmeticError(('ray area Jacobian from two world routes',maxerr))
    def sweep(s):
        gram=focus=far=0.;small=np.inf;sites={}
        for jbank,(z0,zt,a,b,ar,br,tr,pairs,P,Q,mer0,mert) in enumerate(dishes):
            old=F.with_parameter(z0,s*a,s*b,s*mer0);new=F.with_parameter(zt,s*ar,s*br,s*mert)
            u=tr@old[:,1:3];inv=np.linalg.inv(np.linalg.cholesky(u@u.swapaxes(-1,-2)))
            g,_,normal,k,_=tensor(new);spec=np.max(abs(np.linalg.eigvalsh(inv@g@inv.swapaxes(-1,-2))-1.),axis=1)
            kc=bank.RNEW*np.max(abs(k),axis=1);m=int(np.argmax(spec));n=int(np.argmax(kc))
            if spec[m]>gram:gram=float(spec[m]);sites['metric']=[jbank,m]
            if kc[n]>focus:focus=float(kc[n]);sites['focal']=[jbank,n]
            for i,j,R in pairs:
                d=new[j,0]*R-new[i,0];dist=np.sum(d*d,axis=1)
                if np.any(dist<=1.e-20):far=np.inf;continue
                fv=2*bank.RNEW*abs(np.sum(normal[i]*d,axis=1))/dist;m=int(np.argmax(fv))
                if fv[m]>far:far=float(fv[m]);sites['foot']=[jbank,int(i[m]),int(j[m]),list(map(int,R))]
            if len(P):
                v=np.array([1.,s,s*s]);small=min(small,float(np.min((P@v)/(Q@v))))
        return dict(alpha=s,gram=gram,focus=focus,retained_two_signed_foot_ratio=far,minimum_azimuthal_solid_angle_factor_before_meridian=small,witnesses=sites)
    initial=sweep(0.);cache={0.:initial}
    def price(s):
        if s not in cache:cache[s]=sweep(s)
        z=cache[s];return (int(z['focus']>initial['focus']+.0003 or z['retained_two_signed_foot_ratio']>initial['retained_two_signed_foot_ratio']+.0003),
                           z['gram']+1.4*max(0.,z['focus']-1)+1.5*max(0.,z['retained_two_signed_foot_ratio']-1))
    grid=np.unique(np.r_[np.geomspace(.005,1.,11),.5,.25,.125,.0625,.75])
    for s in grid:price(float(s))
    win=min(grid,key=price)
    for _ in range(3):
        grid=np.array(sorted(cache));i=int(np.where(grid==win)[0][0])
        for s in ((grid[max(0,i-1)]+win)/2,(win+grid[min(i+1,len(grid)-1)])/2):
            if s>0:price(float(s))
        win=min((s for s in cache if s>0),key=price)
    gram_bound=max(1.e-6,initial['gram']-.00015);focal_bound=initial['focus']+.0003;foot_bound=initial['retained_two_signed_foot_ratio']+.0003
    material=set();feet=set()
    for trial in (initial,cache[win]):
        for label,row in trial['witnesses'].items():
            if label=='foot':feet.add((*row[:3],tuple(row[3])))
            else:material.add(tuple(row))
    pcs=[];sources=[];wrong=0;check=Fraction(3,8)
    def actual(poly):
        value=Fraction()
        for v in reversed(poly.a):value=value*check+v
        return value>=0
    for j,i in sorted(material):
        z0,zt,a,b,ar,br,tr,_,_,_,mer0,mert=dishes[j]
        P0=exact_circle_pencil(z0[i],a[i],b[i],mer0[i]);Pt=exact_circle_pencil(zt[i],ar[i],br[i],mert[i])
        pp=circle_station_rows(P0,Pt,tr[i],gram_bound,focal_bound);pcs.extend(pp)
        src=dict(bank=j,station=i,initial=z0[i].tolist(),later=zt[i].tolist(),initial_a=a[i].tolist(),initial_b=b[i].tolist(),
                 later_a=ar[i].tolist(),later_b=br[i].tolist(),initial_radius=mer0[i].tolist(),later_radius=mert[i].tolist(),material_transition=tr[i].tolist());sources.append(src)
        v=float(check);U=F.with_parameter(z0[i:i+1],v*a[i:i+1],v*b[i:i+1],v*mer0[i:i+1]);W=F.with_parameter(zt[i:i+1],v*ar[i:i+1],v*br[i:i+1],v*mert[i:i+1]);t0=tr[i]@U[0,1:3]
        inv=np.linalg.inv(np.linalg.cholesky(t0@t0.T));g,_,_,k,_=tensor(W);e=float(max(abs(np.linalg.eigvalsh(inv@g[0]@inv.T)-1.)));fc=float(bank.RNEW*np.max(abs(k)))
        wrong+=int(abs(e-gram_bound)>1e-7 and (e<=gram_bound)!=all(actual(p) for p in pp[:4]))
        wrong+=int(abs(fc-focal_bound)>1e-7 and (fc<=focal_bound)!=all(actual(p) for p in pp[4:]))
    for j,i,q,R in sorted(feet):
        _,zt,_,_,ar,br,_,_,_,_,_,mert=dishes[j];L=exact_circle_pencil(zt[i],ar[i],br[i],mert[i]);T=exact_circle_pencil(zt[q],ar[q],br[q],mert[q])
        pp=circle_pair_poly(L,T,R,foot_bound);pcs.append(pp)
        src=dict(bank=j,ordered_stations=[i,q],mirror=R,z=zt[[i,q]].tolist(),a=ar[[i,q]].tolist(),b=br[[i,q]].tolist(),horizontal_radius=mert[[i,q]].tolist());sources.append(src)
        W=F.with_parameter(zt[[i,q]],float(check)*ar[[i,q]],float(check)*br[[i,q]],float(check)*mert[[i,q]])
        normal=tensor(W)[2][0];delta=W[1,0]*R-W[0,0];ratio=2*bank.RNEW*abs(normal@delta)/(delta@delta)
        wrong+=int(abs(ratio-foot_bound)>1e-7 and (ratio<=foot_bound)!=actual(pp))
    if wrong:raise ArithmeticError(('signed polynomial windows disagree with true transformed station values',wrong))
    exact=isolate_station_amplitudes(pcs);exact.update(literal_local_jets=sources,metric_limit=gram_bound,
                                                        focal_limit=focal_bound,foot_limit=foot_bound,reach_scale=bank.RNEW)
    # A feasible cell bears on the literal retained rows. The new world still gets the full search.
    selected=[]
    for cells in (exact['feasible_dyadic_cells'],exact['unresolved_dyadic_cells']):
        if not cells:continue
        ordered=sorted(cells,key=lambda z:abs((z[0]+.5)/2**z[1]-win))
        selected.extend((n+.5)/2**d for n,d in ordered[:2])
    for v in selected:price(v)
    win=min((v for v in cache if v>0),key=price)
    return float(win),dict(jacobian_identity_error=maxerr,retained_stations=sum(len(q[0]) for q in dishes),
                           literal_station_amplitude_window=exact,alpha_tests=[cache[s] for s in sorted(cache)])

def retained_azimuth_circulations(V,F,records):
    from itertools import combinations
    from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import common
    nt=len(TIMES);m=F.n//3;zero=np.zeros((nt,m));found=[];report=[]
    def terms(pack,c):
        p,h,r,D,B=pack;p=p+np.einsum('tsim,tm->tsi',D,c);r=r*(1+np.einsum('tsm,tm->ts',B,c))
        a=p[:,:,0]**2+h[:,:,0]**2;b=p[:,:,0]*p[:,:,1]+h[:,:,0]*h[:,:,1];d=p[:,:,1]**2+h[:,:,1]**2
        return np.stack((a,2*b,d,(p[:,:,0]*h[:,:,1]-p[:,:,1]*h[:,:,0])**2),axis=-1),r
    def reconstruct(A,times):
        Z=A[list(times)].transpose(1,0,2);w=np.max(abs(Z.real),axis=1)
        if np.min(w)<1.e-12:raise ValueError('rank-deficient four-meridian data')
        Z=Z/w[:,None,:];U=np.linalg.solve(Z,np.ones((len(Z),4,1)))[:,:,0]/w
        P=np.empty((len(Z),2,2),dtype=U.dtype);P[:,0,0]=U[:,0];P[:,1,1]=U[:,2];P[:,0,1]=P[:,1,0]=U[:,1]
        return np.linalg.inv(P),P,Z,w
    def residual(g,A,t,e):
        H=g.copy();H[:,0,0]-=A[t,:,0];H[:,0,1]-=A[t,:,1]/2;H[:,1,0]-=A[t,:,1]/2;H[:,1,1]-=A[t,:,2]
        z=H@e;return z,z@e
    for record in records[:3]:
        y0,v0=record['material'];xy=[[y0,v0]];dirs=[[0.,0.]];groups=[]
        for order in (5,9):
            xs,ws=np.polynomial.legendre.leggauss(order);at0=len(xy)
            for A,B in (([-1,-1],[1,-1]),([1,-1],[1,1]),([1,1],[-1,1]),([-1,1],[-1,-1])):
                a=np.asarray(A);v=np.asarray(B)-a
                xy.extend([np.array([y0,v0])+.012*(a+(1.+s)*v/2) for s in xs]);dirs.extend(.006*ws[:,None]*v)
            groups.append(slice(at0,len(xy)))
        xy=np.asarray(xy);dirs=np.asarray(dirs);pack=[[] for _ in range(5)]
        for tt in TIMES:
            Z=common(V,float(tt),xy[:,0],xy[:,1]%1.)[0];X=Z[:,0,:2];T=Z[:,1:3];r=np.linalg.norm(X,axis=1)
            if r.min()<1.e-5:break
            p=np.einsum('nbi,ni->nb',T[:,:,:2],X)/r[:,None];B=F.basis(Z)*np.repeat(F.L,F.m)
            D=p[:,:,None]*B[:,0,None,:]+r[:,None,None]*B[:,1:3,:]
            for ls,k in zip(pack,(p,T[:,:,2],r,D,B[:,0])):ls.append(k)
        if len(pack[0])!=nt:continue
        pack=list(map(np.asarray,pack));A,R=terms(pack,zero);candidates=[]
        for ts in combinations(range(nt),4):
            try:g,P,Z,w=reconstruct(A,ts)
            except (ValueError,np.linalg.LinAlgError):continue
            pv=np.linalg.eigvalsh(P)[:,0];cond=np.linalg.cond(Z).max()
            if pv.min()<1.e-6 or cond>2.e6:continue
            ex=1.e-6*np.sum(abs(np.linalg.inv(Z)/w[:,:,None]),axis=2);dp=np.maximum(ex[:,0]+ex[:,1],ex[:,2]+ex[:,1])
            if np.any(pv<=dp):continue
            dg=(dp/pv+1.e-6)/(pv-dp)
            for t in range(nt):
                for theta in np.arange(8)*np.pi/8:
                    e=np.array([np.cos(theta),np.sin(theta)]);z,a=residual(g,A,t,e)
                    if np.any(a<=dg):continue
                    root=np.sqrt(a);bot=np.sqrt(a-dg);E=(dg/bot+np.linalg.norm(z,axis=1)*dg/(root*bot*(root+bot)))/R[t]
                    oz=np.sum(z*dirs,axis=1)/(R[t]*root);low,hi=groups;val=oz[hi].sum();norm=max(.01,np.sum(abs(oz[hi])))
                    error=np.sum(E[hi]*np.linalg.norm(dirs[hi],axis=1));quad=abs(val-oz[low].sum())
                    if abs(val)>2*(error+quad)+1.e-7:candidates.append(((abs(val)-error-quad)/norm,ts,t,e,norm,error,quad,cond))
        if not candidates:continue
        _,ts,t,e,norm,error,quad,cond=max(candidates,key=lambda v:v[0])
        def calc(c,pack=pack,ts=ts,t=t,e=e,norm=norm,dirs=dirs,hi=groups[1]):
            A,R=terms(pack,c);g,P,_,_=reconstruct(A,ts);z,a=residual(g,A,t,e)
            if np.any(a.real<1.e-10) or np.any(np.linalg.eigvalsh(P.real)[:,0]<1.e-8) or np.min(R[t].real)<=1.e-6:raise ValueError('changed azimuth branch')
            return np.sum(z[hi]*dirs[hi]/(np.sqrt(a[hi])*R[t,hi])[:,None])/norm
        val=float(calc(zero));grad=np.zeros_like(zero);trial=zero.astype(complex)
        for j in set(ts)|{t}:
            for k in range(m):
                trial[j,k]=1.e-25j;grad[j,k]=calc(trial).imag/1.e-25;trial[j,k]=0.
        test=np.sin(.8+np.arange(nt*m)).reshape(nt,m);h=1.e-6
        try:fd=(calc(h*test)-calc(-h*test))/(2*h)
        except (ValueError,np.linalg.LinAlgError):continue
        mis=float(abs(fd-np.sum(grad*test))/(1+abs(fd)))
        if not np.isfinite(mis) or mis>5.e-6:continue
        found.append((val,grad,mis,calc))
        report.append(dict(material_center=[y0,v0],half_width=.012,phases=ts,angle_phase=t,orientation=e.tolist(),normalized_signed_circulation=val,
                           normalization=norm,sampled_1ppm_error=error,five_versus_nine_quadrature_difference=quad,worst_four_row_condition=cond,
                           centered_gradient_relative_error=mis,continuous_edge_enclosures=False))
    return found,report

def project_attained_azimuths(F,proposal,lo,hi,stations):
    """Integrate local optimal angular directions through the actual circle-map columns."""
    from scipy.optimize import lsq_linear
    if not stations:return proposal,{'unresolved':'no regular true material shape station'}
    nt=len(TIMES);ang=np.flatnonzero(np.arange(F.n)%3!=2)
    blocks=[[] for _ in TIMES];rhs=[[] for _ in TIMES];desired=[];maximum_difference=0.
    def azimuth_vector(z,S):
        X=z[0,0,:2];T=z[0,1:3,:2];r=np.linalg.norm(X)
        return S@((X[0]*T[:,1]-X[1]*T[:,0])/r)
    for S,mats,speeds in stations:
        C=S*np.sqrt(2./(max(speeds)+min(speeds)));wants=[]
        for j,z in enumerate(mats):
            X=z[0,0,:2];T=z[0,1:3];r=np.linalg.norm(X)
            p=T[:,:2]@X/r;h=T[:,2];ev,U=np.linalg.eigh(C@(np.outer(p,p)+np.outer(h,h))@C)
            current=azimuth_vector(z,C)
            if ev[1]-ev[0]<=1.e-8 and np.linalg.norm(current)>1.e-11:u=current/np.linalg.norm(current)
            else:u=U[:,0]
            if u@current<0:u=-u
            want=u*np.sqrt(max(0.,1.-ev[0]));wants.append(want)
            W=F.basis(z)[0];dZ=F.columns(z)[0][:,:,ang];dX=dZ[0,:2];dT=dZ[1:3,:2]
            dp=(X[0]*dX[0]+X[1]*dX[1])/r;cross=T[:,1]*X[0]-T[:,0]*X[1]
            dc=T[:,1,None]*dX[0]+X[0]*dT[:,1]-T[:,0,None]*dX[1]-X[1]*dT[:,0]
            der=C@(dc/r-cross[:,None]*dp/r**2)
            test=np.sin(.3+np.arange(F.n));test[2::3]=0.;e=2.e-6
            num=(azimuth_vector(F.transform(z,e*test),C)-azimuth_vector(F.transform(z,-e*test),C))/(2*e)
            err=float(np.max(abs(num-der@test[ang])/(1.+abs(num))))
            if not np.isfinite(err) or err>5.e-6:raise ArithmeticError(('integrable angular coframe response',err))
            maximum_difference=max(maximum_difference,err)
            tau=(np.repeat(F.L,F.m)*W[0])@proposal[j,2::3]
            blocks[j].append(der);rhs[j].append(want-(1.+tau)*current)
        desired.append((C,mats,wants))
    fit=proposal.copy()
    for j in range(nt):
        A=np.vstack(blocks[j]);b=np.concatenate(rhs[j]);old=proposal[j,ang]
        l=np.maximum(lo[j,ang],old-.075);u=np.minimum(hi[j,ang],old+.075);live=u-l>1.e-12
        if not live.any():continue
        reg=.012*max(1.,np.linalg.norm(A[:,live],ord='fro')/np.sqrt(np.sum(live)))
        p=lsq_linear(np.vstack((A[:,live],reg*np.eye(np.sum(live)))),
                     np.r_[b-A[:,~live]@old[~live],reg*old[live]],bounds=(l[live],u[live]),max_iter=160)
        if p.success:fit[j,ang[live]]=p.x
    best=None;prices=[]
    for mix in (0.,.25,.5,.75,1.):
        c=proposal+mix*(fit-proposal);peak=0.;distance=0.
        for C,mats,wants in desired:
            g0=None
            for j,(z,w) in enumerate(zip(mats,wants)):
                z=F.transform(z,c[j]);T=z[0,1:3];G=T@T.T
                if g0 is None:g0=np.linalg.inv(np.linalg.cholesky(G))
                peak=max(peak,float(np.max(abs(np.linalg.eigvalsh(g0@G@g0.T)-1.))))
                distance=max(distance,float(np.linalg.norm(azimuth_vector(z,C)-w)))
        prices.append([mix,peak,distance])
        if best is None or (peak,distance)<best[0]:best=((peak,distance),mix,c)
    return best[2],dict(actual_material_stations=len(desired),maximum_centered_azimuth_response_error=maximum_difference,
                        selected_mixing_fraction=best[1],true_induced_initial_peak_and_angular_error=prices)

def circuit_guided_meridian(V,F,proposal,rows,lo,hi):
    from scipy.optimize import linprog
    from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import common
    if not rows:return proposal,{'unresolved':'no selected material circuit'}
    nt=len(TIMES);m=F.n//3;active=[];data=[];directional=[];shape_rows=[];azimuth_stations=[]
    def meridian_row(p,h):
        a=p[0]*p[0]+h[0]*h[0];b=p[0]*p[1]+h[0]*h[1];c=p[1]*p[1]+h[1]*h[1]
        return np.array([a,2*b,c,(p[0]*h[1]-p[1]*h[0])**2])
    def value(A):
        scale=np.maximum(np.max(abs(A),axis=0),1.e-20)
        A=A/scale;co=np.array([(-1)**j*np.linalg.det(np.delete(A,j,axis=0)) for j in range(5)])
        den=sum(abs(co))
        if den<1e-14:return 0.,None,None,scale
        co/=den
        if sum(co)<0:co=-co
        if min(abs(co))<1e-7:return float(sum(co)),None,None,scale
        W=np.column_stack((A,np.sign(co)))
        if np.linalg.cond(W)>1.e10:return float(sum(co)),None,None,scale
        return float(sum(co)),co,np.linalg.solve(W,np.ones(5))[:4]/scale,scale
    for witness in rows['selected']:
        y,v=witness['material'];site=[];A=[];J=[]
        for t in witness['times']:
            j=int(np.argmin(abs(np.asarray(TIMES)-t)))
            if abs(t-float(TIMES[j]))>1e-10:raise ArithmeticError('nonknot for retained radius circuit')
            z=common(V,t,np.array([y]),np.array([v]))[0];X=z[0,0];T=z[0,1:3];r=np.linalg.norm(X[:2])
            if r<1.e-7:break
            p=T[:,:2]@X[:2]/r;h=T[:,2]
            B=F.basis(z)[0]*np.repeat(F.L,F.m);dp=p[:,None]*B[0]+r*B[1:3]
            det=p[0]*h[1]-p[1]*h[0]
            derivative=np.stack((2*p[0]*dp[0],2*(p[0]*dp[1]+p[1]*dp[0]),
                                 2*p[1]*dp[1],2*det*(dp[0]*h[1]-dp[1]*h[0])))
            site.append((j,p,h,dp));A.append(meridian_row(p,h));J.append(derivative)
        if len(A)!=5:continue
        val,w,stress,_=value(np.asarray(A))
        if stress is None or val<1.e-8:continue
        g=np.zeros((nt,m))
        for weight,S,(j,_,_,_) in zip(w,J,site):g[j]=-weight*(stress@S)
        # Differentiate the rank-four left-null pressure independently along a stored scalar perturbation.
        test=np.sin(np.arange(nt*m)).reshape(nt,m);d=2.e-6
        def cost(z):return value(np.stack([meridian_row(p+B@z[j],h) for j,p,h,B in site]))[0]
        measured=(cost(d*test)-cost(-d*test))/(2*d);pred=float(np.sum(g*test))
        if abs(measured-pred)>4e-6*(1+abs(pred)):continue
        data.append(site);active.append((val,g.ravel(),abs(measured-pred)))
    for witness in rows.get('all_angle_critical_phase',{}).get('selected',[]):
        y,v=witness['material'];u=np.asarray(witness['direction']);i=int(witness['phase'])
        radial=[];vertical=[];d_radial=[]
        for t in TIMES:
            z=common(V,float(t),np.array([y]),np.array([v]))[0];X=z[0,0];T=u@z[0,1:3]
            r=np.linalg.norm(X[:2])
            if r<1.e-7:break
            p=float(X[:2]@T[:2]/r);B=F.basis(z)[0]*np.repeat(F.L,F.m)
            radial.append(p);vertical.append(T[2]);d_radial.append(p*B[0]+r*(u@B[1:3]))
        if len(radial)!=nt:continue
        p=np.asarray(radial);h=np.asarray(vertical);D=np.asarray(d_radial)
        a=p*p+h*h;b=a[i];den=a+b
        if min(den)<=1.e-12:continue
        g0=(a-b)/den
        def ratio(z):
            pp=p+np.sum(D*z,axis=1);aa=pp*pp+h*h
            return (aa-aa[i])/np.maximum(aa+aa[i],1.e-25)
        test=np.cos(np.arange(nt*m)).reshape(nt,m);step=2.e-6
        fd=(ratio(step*test)-ratio(-step*test))/(2*step)
        gradients=[];valid=True
        for j in range(nt):
            if j==i:continue
            g=np.zeros((nt,m));g[j]+=4*b*p[j]*D[j]/den[j]**2
            g[i]-=4*a[j]*p[i]*D[i]/den[j]**2
            err=abs(fd[j]-float(np.sum(g*test)))
            if err>4.e-6*(1+abs(fd[j])):valid=False;break
            gradients.append((g0[j],g.ravel(),err))
        if valid:active.extend(gradients);directional.append((i,p,h,D))
    def shape_speeds(site,c):
        S,p,h,D=site
        l=p+np.einsum('tim,tm->ti',D,c)
        M=l[:,:,None]*l[:,None,:]+h[:,:,None]*h[:,None,:]
        return np.linalg.eigvalsh(S@M@S)[:,-1]
    for row in rows.get('all_angle_critical_phase',{}).get('completely_eliminated_metric',[]):
        y,v=row['material'];P=np.asarray(row['approximate_inverse_gram_shape'])
        ev,U=np.linalg.eigh(P);S=(U*np.sqrt(np.maximum(ev,0.)))@U.T
        ps=[];hs=[];Ds=[];grad=[];speeds=[];mats=[]
        for t in TIMES:
            z=common(V,float(t),np.array([y]),np.array([v]))[0];X=z[0,0];T=z[0,1:3];r=np.linalg.norm(X[:2])
            if r<1.e-7:break
            p=T[:,:2]@X[:2]/r;h=T[:,2];B=F.basis(z)[0]*np.repeat(F.L,F.m)
            D=p[:,None]*B[0]+r*B[1:3]
            eig,U=np.linalg.eigh(S@(np.outer(p,p)+np.outer(h,h))@S)
            if eig[1]-eig[0]<1.e-8*max(1.,abs(eig[1])):break
            u=S@U[:,1];grad.append(2*float(u@p)*(u@D));speeds.append(eig[1])
            ps.append(p);hs.append(h);Ds.append(D);mats.append(z)
        if len(ps)!=nt:continue
        site=(S,np.array(ps),np.array(hs),np.array(Ds));speed=np.array(speeds);grad=np.array(grad)
        test=np.cos(.53+np.arange(nt*m)).reshape(nt,m);step=2.e-6
        fd=(shape_speeds(site,step*test)-shape_speeds(site,-step*test))/(2*step)
        err=float(np.max(abs(fd-np.sum(test*grad,axis=1))/(1+abs(fd))))
        if err>4.e-6 or speed.min()<1.e-12:continue
        for i in range(nt):
            for j in range(nt):
                if j==i:continue
                b=speed[i];a=speed[j];g=np.zeros((nt,m));den=(a+b)**2
                g[j]=2*b*grad[j]/den;g[i]=-2*a*grad[i]/den
                active.append(((a-b)/(a+b),g.ravel(),err))
        shape_rows.append(site);azimuth_stations.append((S,mats,speeds))
    suggested=rows.get('all_angle_critical_phase',{}).get('completely_eliminated_metric',[]) or rows.get('selected',[])
    loops,loop_record=retained_azimuth_circulations(V,F,suggested)
    for val,d,mis,_ in loops:active.extend([(val,d.ravel(),mis),(-val,-d.ravel(),mis)])
    if not active:return proposal,{'unresolved':'no differentiable and numerically verified retained meridian row'}
    base=proposal[:,2::3];G=np.stack([k[1] for k in active]);b=np.array([k[0] for k in active]);n=nt*m
    # Only the horizontal-radius coordinates move in this secondary guide. The prior orientation response is retained.
    pb=base.ravel();lc=lo[:,2::3].ravel();uc=hi[:,2::3].ravel();span=.055
    P=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[G,-np.ones(len(G))],b_ub=-b,
              bounds=list(zip(np.maximum(lc,pb-span),np.minimum(uc,pb+span)))+[(0.,None)],method='highs')
    if not P.success:return proposal,{'unresolved':P.message}
    best=None
    for mix in (0.,.25,.5,.75,1.):
        tr=(1-mix)*base+mix*P.x[:-1].reshape(nt,m)
        scores=[]
        for site in data:scores.append(value(np.stack([meridian_row(p+D@tr[j],h) for j,p,h,D in site]))[0])
        for i,p,h,D in directional:
            q=p+np.sum(D*tr,axis=1);a=q*q+h*h
            scores.append(float(np.max((a-a[i])/np.maximum(a+a[i],1.e-25))))
        for site in shape_rows:
            speed=shape_speeds(site,tr);a=speed.max();b=speed.min();scores.append(float((a-b)/(a+b)))
        for _,_,_,calc in loops:
            try:scores.append(abs(float(calc(tr))))
            except (ValueError,np.linalg.LinAlgError):scores.append(1.e6)
        q=(max(scores),mix,tr,scores)
        if best is None or q[0]<best[0]:best=q
    new=proposal.copy();new[:,2::3]=best[2]
    new,angular_guide=project_attained_azimuths(F,new,lo,hi,azimuth_stations)
    return new,dict(local_azimuth_circulations=loop_record,integrable_azimuth_completion=angular_guide,actual_meridian_cofactor_responses=len(data),actual_full_direction_peak_responses=len(directional),free_common_metric_shape_responses=len(shape_rows),maximum_centered_derivative_error=max(v[2] for v in active),
                    before=b.tolist(),predicted_peak=float(P.fun),actual_mixing_fraction=best[1],actual_finite_circuits=best[3])

def main(root,aux,out):
    from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import support_center
    def read(name):
        paths=sorted(aux.rglob(name));items=[json.loads(p.read_text()) for p in paths]
        if name.startswith('one_jointly_attained_'):
            items=[item for item in items if 'independent' in item]
        if not items:raise ValueError(('missing independently recovered parent',name))
        if len(items)>1 and any(item!=items[0] for item in items[1:]):raise ValueError(('ambiguous inherited world',name))
        return items[0]
    initial,rim,_,tab,_=restore(root,aux)
    h=read('one_jointly_attained_initial_vertical_metric_and_all_true_waist_cap_phases.json')
    f=read('initial_convex_fibers_and_true_two_sided_control_of_every_relative_gram.json')
    r=read('angular_radial_actual_fifth_waist_world_and_its_induced_initial_metric.json')
    s=read('squared_radius_correction_of_the_attained_actual_fifth_sphere.json')
    if any('independent' not in item for item in (h,f,r)):raise ValueError('missing attained independent physical input')
    co=np.array(h['world_coefficients']);ext=make_fields(initial,rim,np.array(h['angular_controls']),h['waist_extension_order'])[0]
    base=DiskWorld(initial,co,ext,h['waist_extension_sigma'])
    shape=PhysicalHeight(base,HeightProfile(np.array(h['height_breaks']),h['degree']),np.array(h['coef']))
    anchors=AnchorField(lambda xy:shape.any(0.,xy).z,f['collar_height'],np.asarray(f['anchor_material']))
    fibers=FiberWorld(shape,anchors,np.asarray(f['coef']))
    low,high=r['physical_height_windows'][-1];pr=r['proof'];cap=Fraction(pr['diameter_upper'])
    if not pr['admissible']:raise ArithmeticError('inward initial ball is uncertified')
    bank.RNEW=max(bank.RNEW,np.nextafter(float(cap/10),np.inf))
    rad=RadialFields(r['support_radii'][0],r['protected_height'],Fraction(pr['initial_radius_upper']),cap,(low,high-low,r['near_waist_focal_witness']))
    rad.windows=tuple(tuple(v) for v in r['physical_height_windows']);rad.amplitude=tuple(r['amplitudes'])
    rad.angular_rate=tuple(r['angular_rates']);rad.e=np.asarray(r['angular_directions'])
    c=np.asarray(r['coef'])
    if rad.proof(c)!=pr:raise ArithmeticError('mismatched radial coordinates')
    chosen='radial';parent=FiberWorld(fibers,rad,c);reference=r['independent'];start_kept=r['kept']
    if s.get('independent_successor'):
        d=np.asarray(s['direction']);gamma=np.asarray(s['time_amplitudes']);F=SquaredField(rad)
        if not np.array_equal(c,np.asarray(s['real_raw_coefficients'])) or not F.certificate(c,d,gamma)['admissible']:raise ArithmeticError('mismatched attained squared-radius coordinates')
        parent=SquareWorld(fibers,F,np.c_[c,gamma[:,None]*d]);reference=s['independent'];start_kept=s['kept'];chosen='independently accepted squared radius'
    A0=RadialAudit(parent,5,11,.441);parent.actual_pole=A0.pole_jet
    hidden_h=min(v[0] for v in rad.windows);iniL=float(Fraction(pr['inner_support_radius']))
    field=Circles(iniL,rad.L[-1],hidden_h,max(.018,high-low))
    zero=np.zeros((len(TIMES),field.n));kept={}
    for t,y,v in start_kept:
        if y<1:kept.setdefault(t,set()).add((y,v))
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    out.mkdir(exist_ok=True);file=out/'actual_solid_angle_changes_from_reversible_horizontal_circle_maps_on_the_complete_fifth_sphere.json'
    rec=dict(actual_parent=chosen,inherited_relative_metric_and_geometry=reference,waist_dead_height=hidden_h,
             transition_top=field.top,active_radii=field.L,diameter_upper=str(cap),layers=[],trials=[],
             fixed_radius_parent_five_phase_circuits=(s.get('retained_meridian_five_phase_circuits') if s.get('independent_successor') else r.get('final_ray_test',{}).get('retained_meridian_five_phase_circuits')))
    def save():
        rec['kept']=[[t,*p] for t,v in kept.items() for p in sorted(v)]
        file.write_text(json.dumps(rec))
    save()
    rng=np.random.default_rng(387714);p=np.c_[rng.uniform(.003,.998,97),rng.random(97)];v=rng.uniform(-.13,.13,field.n)
    old=parent.any(.619,p).z;new=field.transform(old,v);back=field.transform(new,-v)
    norm=lambda z:sum(Jmul(z[:,:,i],z[:,:,i]) for i in (0,1))
    rev=float(np.max(abs(back-old)/(1+abs(old))));invar=float(np.max(abs(norm(new)-norm(old))/(1+abs(norm(old)))))
    dc=field.columns(old)@v;step=3e-6
    measured=(field.transform(old,step*v)-field.transform(old,-step*v))/(2*step)
    jac=float(np.max(abs(measured-dc)/(1+abs(dc))))
    rec['actual_world_jet_inverse_invariant_and_derivative_errors']=[rev,invar,jac]
    if not np.all(np.isfinite([rev,invar,jac])) or max(rev,invar)>4e-10 or jac>6e-7 or np.max(abs(dc[:,0]))<1e-7:
        raise ArithmeticError(('actual horizontal circle jets, inverse, or displacement',rev,invar,jac))
    save()
    def audit(V,nr,nu,ns,order,es,foot):
        route=FixedRoutes(V,ZeroField(),data,order);graph=route.graph(V,data)
        A=ClosedCircleAudit(V,nr,nu,.441);E=bank.MatrixEnergy(V,*es)
        times=np.unique(np.r_[TIMES,np.linspace(0.,1.,ns),tab['time']])
        q=A.aggregate(np.zeros_like(co),times,graph,E,kept,True,foot)
        y,v=np.meshgrid(np.unique(np.r_[.0005,.007,.017,.053,.119,.179,.31,.47,.699,.89,.979,.997,(np.arange(nr)+.39)/nr]),(np.arange(nu)+.273)/nu,indexing='ij')
        xy0=np.c_[y.ravel(),v.ravel()];centers=[];worst=-np.inf;all_cyl=None
        for t in times:
            t=float(t);ad=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((xy0,ad[ad[:,0]<1.]))
            z=V.any(t,xy).z;wc=WaistContacts(V,t,[],V.sigma,2*nu+1,tensor,bank.RNEW)
            val,lower,*_=wc.price(z,np.zeros((*z.shape,0)));idx=np.unravel_index(np.argmax(val),val.shape)
            if val[idx]>worst:worst=float(val[idx]);all_cyl=[t,(-1,1)[idx[0]],xy[idx[1]].tolist(),worst,float(lower[idx])]
            sc=support_center(V,A,t,z,xy,nu);sc['time']=t;centers.append(sc)
            S=kept.setdefault(t,set())
            if sc.get('worst_cap_material') is not None:S.add(tuple(sc['worst_cap_material']))
            for j in np.argsort(val.max(axis=0))[-3:]:S.add(tuple(xy[j]))
            for body in (V,V.parent,shape,base):body.cache.clear()
        before=q['contact'];q['contact']=max(before,worst);q['score']+=1.5*(q['contact']-before)
        q['sampled_support_centers']=centers;q['all_cylinder']=all_cyl
        ReturnedPaths(V,ZeroField(),aux).record(q,np.zeros(1))
        return q,graph
    cur,_=audit(parent,31,93,15,10,(16,39),7);rec['matched_working_parent']=cur;save()
    decision=rec['fixed_radius_parent_five_phase_circuits']
    def literal_guide(d):
        if not d:return 0.
        coarse=[n/(1<<p) for n,p in [w['exact_literal_lower_dyadic'] for w in d.get('selected',[])]]
        full=[n/(1<<p) for n,p in [w['lower'] for w in d.get('all_angle_critical_phase',{}).get('selected',[])]]
        solved=[float(Fraction(w['directed_literal_lower'])) for w in d.get('all_angle_critical_phase',{}).get('completely_eliminated_metric',[]) if w.get('directed_literal_lower')]
        return max([0.]+coarse+full+solved)
    immediate=literal_guide(decision)>1.e-3
    rec['first_step_changes_horizontal_radius']=immediate;save()
    previous_improved=True
    for j in range(3):
        changing_meridian=j>0 or immediate
        nonlinear_angle=j==2 or (j>0 and not previous_improved)
        if changing_meridian:
            field=(SecondAzimuthMeridian if nonlinear_angle else MeridianCircles)(iniL,rad.L[-1],hidden_h,max(.018,high-low))
            zero=np.zeros((len(TIMES),field.n));n=field.n
            q0=parent.any(.391,p).z;cc=rng.uniform(-.055,.055,n);cd=field.columns(q0)@cc
            dn=(field.transform(q0,step*cc)-field.transform(q0,-step*cc))/(2*step)
            err=float(np.max(abs(cd-dn)/(1+abs(cd))))
            if not np.isfinite(err) or err>6e-7:raise ArithmeticError(('full world angular and meridian control response',err))
        parent.returned_paths=ReturnedPaths(parent,field,aux)
        route=FiberRoutes(parent,field,data,10);lo=np.full_like(zero,-.2);hi=-lo;lo[0,field.n//2:]=0.;hi[0,field.n//2:]=0.
        proposal,guide=joint_direction(parent,field,zero,route,data,kept,max(.003,.82*cur['gram']),.17,(lo,hi),cur['sampled_support_centers'])
        rec['last_full_world_linearization']=guide;save()
        if proposal is None:
            proposal=np.zeros_like(zero)
        if not changing_meridian and np.max(abs(proposal))<=1e-11:continue
        original=proposal.copy()
        if changing_meridian:
            if j>0 and rec['layers'] and rec['layers'][-1]['changing_horizontal_radius']:
                from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import sampled_meridian_circuits
                decision=sampled_meridian_circuits(parent)
            proposal,guide2=circuit_guided_meridian(parent,field,proposal,decision,lo,hi)
            rec.setdefault('measured_meridian_responses',[]).append(guide2);save()
        choices=[('complete metric and meridian pressure',proposal)]
        if np.max(abs(proposal-original))>1.e-11:choices.append(('complete metric',original))
        improved=False
        for label,proposal in choices:
            if np.max(abs(proposal))<=1.e-11:continue
            rec['current_proposed_world_coefficients']=dict(iteration=j,direction=label,accepted_layers=len(rec['layers']),coef=proposal.tolist());save()
            factor0,sweep=prepare_circle_sweep(parent,field,proposal,kept)
            sweep['direction']=label;rec.setdefault('actual_finite_scalar_searches',[]).append(sweep);save()
            for factor in dict.fromkeys([factor0,1.,.5,.25,.125,.0625]):
                cnew=factor*proposal;proof=field.proof(cnew)
                if not proof['admissible']:continue
                V=attach(parent,field,cnew);q,P=audit(V,31,93,15,10,(16,39),7)
                row=dict(iteration=j,direction=label,second_angular_harmonic=nonlinear_angle,changing_horizontal_radius=changing_meridian,factor=factor,coef=cnew.tolist(),gram=q['gram'],focus=q['focus'],contact=q['contact'],
                         network=q['network_peak'],energy=q['energy_peak'],score=q['score'],worst_focal=q['worst_focal'],circle_certificate=proof)
                rec['trials'].append(row);save()
                if q['score']<cur['score']-2e-6 and q['gram']<cur['gram']-1e-7 and q['focus']<=cur['focus']+.0003 and q['contact']<=cur['contact']+.0003:
                    cur=q;parent=V;rec['layers'].append(row);rec['current_working_world']=q;save();improved=True;break
            if improved:break
        previous_improved=improved
        if not improved and nonlinear_angle:break
    if not rec['layers']:
        rec['unresolved']='no changed angular world passed the complete operating gates';save();return
    q,P=audit(parent,63,195,35,18,(27,71),21);rec['independent']=q;save()
    rec['independent_successor']=bool(q['score']<reference['score']-2e-6 and q['gram']<reference['gram']-1e-7 and q['focus']<=reference['focus']+.0003 and q['contact']<=reference['contact']+.0003)
    rec['all_waist_paths']=boundary_path_envelope(P,rim,parent)
    save()
    if r.get('terminal_projection_table_sha256'):
        sq=s if s.get('independent_successor') else None
        inherited=dict(f,anchor_points=anchors.points.tolist(),spatial_normalization_radius=anchors.R)
        if all(not np.any(np.asarray(q['coef'][0])) for q in rec['layers']):
            prior=(sq if sq is not None else r).get('directed_waist_phase_paths',{})
            source='attained_squared_radius_initial' if sq is not None else 'attained_radial_initial'
            if prior.get('data'):
                rec['directed_waist_phase_paths']=dict(exact_same_initial_and_terminal_waist=True,material_paths=prior.get('fixed_material_paths',prior.get('material_paths')),
                    data=[dict(t,initial='attained_horizontal_circle_initial') for t in prior['data'] if t['initial']==source])
        if 'directed_waist_phase_paths' not in rec:
            from r940_enclose_every_initial_waist_pair_through_one_common_actual_cap_point_and_compare_the_true_terminal_diameter import fixed_waist_phase_tests
            try:rec['directed_waist_phase_paths']=fixed_waist_phase_tests(root,aux,rim,h,inherited,r,squared=sq,circles=rec)
            except (ValueError,ArithmeticError) as exc:rec['directed_waist_phase_paths']={'unresolved':str(exc)}
        save()
    if any(q['changing_horizontal_radius'] for q in rec['layers']):
        from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import common,five_phase_meridian_circuits
        Y,U=np.meshgrid(np.linspace(.12,.88,9),(np.arange(17)+.283)/17,indexing='ij');Y=Y.ravel();U=U.ravel()
        try:rec['new_radius_five_phase_circuits']=five_phase_meridian_circuits([common(parent,float(t),Y,U)[0] for t in TIMES],Y,U)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:rec['new_radius_five_phase_circuits']={'unresolved':str(exc)}
    try:rec['full_solid_angle_integrals']=sphere_angle_integrals(parent)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:rec['full_solid_angle_integrals']={'unresolved':str(exc)}
    save()
    print('ATTAINED CIRCLE LAYERS AND INDEPENDENT FULL RAY WORLD',len(rec['layers']),q['gram'],q['focus'],q['contact'],q['network_peak'],q['energy_peak'],flush=True)

if __name__=='__main__':main(*(Path(p) for p in sys.argv[1:4]))
