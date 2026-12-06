"""Directed transport through a spherical-gated tensor product of quartic-differentiable radial controls and periodic cubic angular controls."""
import numpy as np
from fractions import Fraction as Q
from flint import arb
import r939_enclose_the_actual_upper_free_spindle_bridge_at_all_normal_angles_using_its_shared_radial_curves_and_homogeneous_support_hessians as p
import r939_propagate_the_two_tangent_columns_and_actual_second_fundamental_form_through_the_spindle_radial_gauges_with_directed_intervals as transform
I=p.I
one=I(1)


def midpoint_arc(X,Y,c,s):
    """Locate the angular support of the true physical point with verified bounding directions."""
    n=len(c.l);ang=np.arctan2(Y.mid(),X.mid())/(2*np.pi)
    corners=np.stack([np.arctan2(y,x)/(2*np.pi) for x in (X.l,X.h) for y in (Y.l,Y.h)])
    lifted=ang+(corners-ang+.5)%1-.5
    left=np.floor(n*lifted.min(axis=0)).astype(int);right=np.floor(n*lifted.max(axis=0)).astype(int)
    for _ in range(8):
        a=left%n;b=(right+1)%n
        L=c[a]*Y-s[a]*X;R=X*s[b]-Y*c[b];cross=c[a]*s[b]-s[a]*c[b]
        if np.any(right-left+1>=n//2):raise ValueError('Angular pencil wraps a half circle')
        if np.all((L.l>=0)&(R.l>=0)&(cross.l>0)):break
        left-=(L.l<0)|(cross.l<=0);right+=(R.l<0)|(cross.l<=0)
    else:raise ArithmeticError('The ambient field did not obtain a validated angular cell bracket')
    return np.minimum(left[:,None]+np.arange((right-left).max()+1),right[:,None])%n


def clip_cubic_weights(div):
    out=[]
    for i in range(div):
        rows=[]
        for order in range(3):
            columns=[]
            for j in range(4):
                control=[Q(k==j) for k in range(4)]
                for _ in range(order):control=p.coeff.cert.derivative(control,Q(1))
                columns.append(p.clip(control,Q(i,div),Q(i+1,div)))
            rows.append(np.asarray(columns,dtype=object).T)
        out.append(rows)
    return out


class Tensor:
    def __init__(self,knots,control,div=8):
        self.lo,self.hi=p.q(knots[5]),p.q(knots[-6])
        self.knots=[p.q(x) for x in knots];self.angular=control.shape[1]
        raw=[[p.q(v) for v in row.ravel()] for row in control];br=sorted(set(self.knots))
        self.breaks=br
        pol=[p.coeff.spline_cell_controls(self.knots,raw,a,b) for a,b in zip(br,br[1:])]
        self.zcontrols=[[np.asarray(z,dtype=object).reshape(-1,self.angular,3) for z in pol]]
        for k in range(2):
            self.zcontrols.append([np.diff(c,axis=0)*(len(c)-1)/(b-a) for c,a,b in zip(self.zcontrols[-1],self.breaks,self.breaks[1:])])
        self.div=div;self.weights=clip_cubic_weights(div)
        self.factor=p.arf(arb(self.angular)/(2*arb.pi()))
        ph=[2*arb.pi()*i/(self.angular*div) for i in range(self.angular*div)]
        self.c=p.join([p.arf(t.cos()) for t in ph]);self.s=p.join([p.arf(t.sin()) for t in ph])

    def radial(self,a,b):
        idx=max(0,min(len(self.breaks)-2,np.searchsorted(self.breaks,(a+b)/2,side='right')-1))
        l,r=self.breaks[idx:idx+2]
        if not l<=a<=b<=r:raise ArithmeticError('Ambient height crosses a nonretained radial cell')
        vals=[]
        for C in self.zcontrols:
            original=C[idx];cut=np.asarray(p.clip(list(original),(a-l)/(r-l),(b-l)/(r-l)),dtype=object)
            lo=cut.min(axis=0);hi=cut.max(axis=0)
            vals.append(I(p.DOWN(np.asarray(lo,dtype=float)),p.UP(np.asarray(hi,dtype=float))))
        return vals

    def angular_tables(self,raw):
        results=[]
        for k,control in enumerate(raw):
            nodes=np.arange(self.angular)
            a,b,c,d=[control[(nodes+j)%self.angular] for j in (-1,0,1,2)]
            bern=[(a+4*b+c)/6,(2*b+c)/3,(b+2*c)/3,(b+4*c+d)/6]
            for order in range(3-k):
                lows=[];highs=[]
                for div in range(self.div):
                    row=[]
                    for w in self.weights[div][order]:
                        v=sum((p.bound(y)*x for x,y in zip(bern,w) if y),I(0))
                        for _ in range(order):v=v*self.factor
                        row.append(v)
                    lows.append(np.minimum.reduce([w.l for w in row]));highs.append(np.maximum.reduce([w.h for w in row]))
                results.append(I(np.stack(lows,axis=1).reshape(-1,3),np.stack(highs,axis=1).reshape(-1,3)))
        return results

    def read(self,X,a,b):
        arcs=midpoint_arc(X[:,0],X[:,1],self.c,self.s)
        idx=max(0,min(len(self.breaks)-2,np.searchsorted(self.breaks,(a+b)/2,side='right')-1))
        l,r=self.breaks[idx:idx+2]
        if not l<=a<=b<=r:raise ArithmeticError('A tensor interval crosses its spline knot')
        if not hasattr(self,'subcontrols'):
            self.subcontrols={};self.arc_weights={}
        values=[]
        for k in range(3):
            for order in range(3-k):
                key=(idx,k,order)
                if key not in self.subcontrols:
                    raw=self.zcontrols[k][idx]
                    aa,bb,cc,dd=(np.roll(raw,-j,axis=1) for j in (-1,0,1,2))
                    if order==0:B=[(aa+4*bb+cc)/6,(2*bb+cc)/3,(bb+2*cc)/3,(bb+4*cc+dd)/6]
                    elif order==1:B=[(cc-aa)/2,cc-bb,(dd-bb)/2]
                    else:B=[aa-2*bb+cc,bb-2*cc+dd]
                    self.subcontrols[key]=np.stack(B,axis=1)
                cut=np.asarray(p.clip(list(self.subcontrols[key]),(a-l)/(r-l),(b-l)/(r-l)),dtype=object)
                B=I(p.DOWN(np.asarray(cut.min(axis=0),float)),p.UP(np.asarray(cut.max(axis=0),float)))
                if order not in self.arc_weights:
                    deg=3-order
                    self.arc_weights[order]=[np.array([p.clip([Q(i==j) for i in range(deg+1)],Q(el,self.div),Q(el+1,self.div)) for j in range(deg+1)],object).T for el in range(self.div)]
                lower=[];upper=[]
                for A in self.arc_weights[order]:
                    row=[sum((p.bound(v)*B[i] for i,v in enumerate(w) if v),I(0)) for w in A]
                    lower.append(np.minimum.reduce([q.l for q in row]));upper.append(np.maximum.reduce([q.h for q in row]))
                table=I(np.stack(lower,axis=1).reshape(-1,3),np.stack(upper,axis=1).reshape(-1,3))
                for _ in range(order):table=table*self.factor
                values.append(I(table.l[arcs].min(axis=1),table.h[arcs].max(axis=1)))
        return values


def bounded_displacement(state,components,budget,width,gram,square,dots):
    X,P,N,II=state
    C,Cb,Cbb,Cz,Czb,Czz=components
    R=(X[:,0].sq()+X[:,1].sq()).sqrt();er=transform.vector(X[:,0]/R,X[:,1]/R,0);et=transform.vector(-er[:,1],er[:,0],0)
    rho=square.sqrt();n=X/rho[:,None]
    t=(budget-rho)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    gate=t.sq()*t*(10+t*(-15+6*t));gate=I(np.maximum(0,gate.l),np.minimum(1,gate.h))
    gp=-30*t.sq()*(one-t).sq()/width;gpp=60*t*(one-t)*(one-2*t)/width.sq()
    def entries(V):
        return V[:,2],transform.dot(et,V)/R,transform.dot(er,V),transform.dot(n,V)
    def DC(V,parts):
        z,a,_,_=parts;return Cz*z[:,None]+Cb*a[:,None]
    def D(V):
        ps=entries(V)
        return V+gate[:,None]*DC(V,ps)+(gp*ps[3])[:,None]*C
    def H(V,W):
        pv,pw=entries(V),entries(W);z,a,ur,sv=pv;w,b,wr,sw=pw
        h=Czz*(z*w)[:,None]+Czb*(z*b+a*w)[:,None]+Cbb*(a*b)[:,None]-Cb*((ur*b+wr*a)/R)[:,None]
        vR=(transform.dot(V,W)-sv*sw)/rho
        return gate[:,None]*h+gp[:,None]*(sv[:,None]*DC(W,pw)+sw[:,None]*DC(V,pv))+(gpp*sv*sw+gp*vR)[:,None]*C
    # Separate the identity from dPhi. Cofactors of I+d are the sum of identity, its first variation, and cof(d).
    def E(V):
        w=entries(V)
        return gate[:,None]*DC(V,w)+(gp*w[3])[:,None]*C
    point_count=len(X.l)
    axes=[I(np.broadcast_to(v,(point_count,3))) for v in np.eye(3)]
    d0,d1,d2=[E(v) for v in axes]
    tr=d0[:,0]+d1[:,1]+d2[:,2]
    crosses=[transform.cross(d1,d2),transform.cross(d2,d0),transform.cross(d0,d1)]
    second=sum((v[:,None]*u for v,u in zip((N[:,0],N[:,1],N[:,2]),crosses)),I(0))
    transposed=transform.vector(transform.dot(N,d0),transform.dot(N,d1),transform.dot(N,d2))
    diff=tr[:,None]*N-transposed+second
    l2=one+2*transform.dot(N,diff)+diff[:,0].sq()+diff[:,1].sq()+diff[:,2].sq()
    # The exact complete BallField audit of these same 140 triples gives
    # ||D(Phi-Id)|| < .042473; hence all singular values lie in [1-L,1+L].
    # This lower bound is independent of the interval width of the input normal.
    L=p.bound(Q(42473,1000000));slo=(one-L).sq();shi=(one+L).sq()
    l2=intersection(l2,I(slo.sq().l,shi.sq().h))
    length=l2.sqrt()
    det=one+tr+crosses[0][:,0]+crosses[1][:,1]+crosses[2][:,2]+transform.dot(d0,crosses[0])
    det=intersection(det,I((slo*(one-L)).l,(shi*(one+L)).h))
    NN=(N+diff)/length[:,None];gamma=det/length
    dz=[E(v) for v in P];PP=[a+b for a,b in zip(P,dz)];G=[];K=[]
    for i,(j,k) in enumerate(((0,0),(0,1),(1,1))):
        G.append(gram[i]+transform.dot(P[j],dz[k])+transform.dot(P[k],dz[j])+transform.dot(dz[j],dz[k]))
        K.append(gamma*II[i]-transform.dot(NN,H(P[j],P[k])))
    offset=gate[:,None]*C;Y=X+offset
    before=square.sqrt();square=square+2*transform.dot(X,offset)+sum((offset[:,i].sq() for i in range(3)),I(0))
    shift=p.bound(Q(725,1000000));rlo=before-shift;rhi=before+shift
    square=intersection(square,I(np.maximum(0,rlo.l),rhi.h).sq())
    mixed=[d+transform.dot(v,offset)+transform.dot(delta,Y) for v,delta,d in zip(P,dz,dots[:2])]
    mixed.append((dots[2]+transform.dot(N,offset)+transform.dot(diff,Y))/length)
    return (Y,PP,NN,K),G,square,mixed

def radial_frame(state,start,width,slope,upper=None,gram=None,square=None,dots=None):
    """Exact positive radial differential and normal curvature transfer on any regular tangent frame."""
    X,P,N,II=state;R=square.sqrt() if square is not None else transform.magnitude(X)
    if upper is not None:R=I(R.l,np.minimum(R.h,upper.h))
    if np.any(R.l>R.h):raise ArithmeticError('Independent radius enclosures disagree')
    if np.all(R.h<=start.l):return state,gram
    def law(x):
        t=(x-start)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
        # This is the integral of the quintic smoothstep followed by its constant value beyond the switch.
        d=(x-start-width)/width;positive=I(np.maximum(0,d.l),np.maximum(0,d.h))
        f=x-(one-slope)*width*(t.sq().sq()*(I(5)/2-3*t+t.sq())+positive)
        l=one-(one-slope)*t*t.sq()*(10+t*(-15+6*t))
        return f/x,l
    ml,ll=law(I(R.l));mr,lr=law(I(R.h))
    m=I(np.maximum(slope.l,mr.l),np.minimum(1,ml.h));l=I(np.maximum(slope.l,lr.l),np.minimum(1,ll.h))
    dead=R.h<=start.l
    m=transform.where(dead,one,m);l=transform.where(dead,one,l)
    t=(R-start)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    g0=I(t.l)*(one-I(t.l));g1=I(t.h)*(one-I(t.h));top=np.where((t.l<=.5)&(t.h>=.5),.25,np.maximum(g0.h,g1.h))
    tp=I(np.maximum(0,np.minimum(g0.l,g1.l)),top)
    dd=-30*(one-slope)*tp.sq()/width
    mp=(l-m)/R;mp=I(mp.l,np.minimum(0,mp.h))
    q=m/l;q=transform.where(dead,one,I(np.maximum(1,q.l),q.h))
    e=X/R[:,None];nu=(dots[2]/R if dots is not None else transform.dot(e,N))
    a=(one+(q.sq()-one)*nu.sq()).sqrt()
    NN=(N+e*((q-one)*nu)[:,None])/a[:,None]
    tangent=([v/R for v in dots[:2]] if dots is not None else [transform.dot(v,e) for v in P])
    PP=[m[:,None]*v+((l-m)*ell)[:,None]*e for v,ell in zip(P,tangent)]
    curv=[]
    for (i,j),K in zip(((0,0),(0,1),(1,1)),II):
        gij=gram[len(curv)]
        curv.append((m*K-nu*(q*mp*gij+(q*dd-(q+2)*mp)*tangent[i]*tangent[j]))/a)
    G=[m.sq()*g+(l.sq()-m.sq())*tangent[i]*tangent[j] for (i,j),g in zip(((0,0),(0,1),(1,1)),gram)]
    return (m[:,None]*X,PP,NN,curv),G


def compact_support_witness(X,center,radius):
    """Certify that this entire Cartesian box misses the interior of a point-supported bump."""
    v=[X[:,j]-I(center[j]) for j in range(3)]
    dist=v[0].sq()+v[1].sq()+v[2].sq()
    return dist.l>=I(radius).sq().h

def take(state,i):
    X,P,N,II=state
    return X[i],[v[i] for v in P],N[i],[v[i] for v in II]


def insert(state,index,new):
    def merge(x,y):
        a=x.l.copy();b=x.h.copy();a[index]=y.l;b[index]=y.h
        return I(a,b)
    X,P,N,II=state;Y,T,M,H=new
    return merge(X,Y),[merge(v,w) for v,w in zip(P,T)],merge(N,M),[merge(v,w) for v,w in zip(II,H)]


def bump(state,center,axis,tangent,radius,coeff):
    X,P,N,II=state
    index=np.flatnonzero(~compact_support_witness(X,center,radius))
    if not len(index):return state,0
    X,P,N,II=take(state,index);C,e,v=I(center),I(axis),I(tangent);rr=I(radius).sq();co=I(coeff)
    d=X-C;q=one-transform.dot(d,d)/rr
    q=I(np.maximum(0,q.l),np.minimum(1,np.maximum(0,q.h)));u2=q.sq();u3=u2*q;u4=u2.sq();u5=u4*q
    t=transform.dot(d,v);g=(u5*t)[:,None]*v-(5*t.sq()*u4/rr)[:,None]*d
    f=t.sq()*u5/2
    denom=one+co*transform.dot(g,e)
    if np.any(denom.l<=0):raise ArithmeticError('The interval line slope failed on a local patch')
    n0=transform.dot(N,e)/denom
    M=N-(co*n0)[:,None]*g;m=transform.magnitude(M)
    # J^(-T)N cannot have norm smaller than the reciprocal of the operator norm of J.
    Dnorm=I(1)+I(abs(coeff))*transform.magnitude(g)*((e[0].sq()+e[1].sq()+e[2].sq()).sqrt())
    m=I(np.maximum(m.l,(one/Dnorm).l),m.h)
    dp=[transform.dot(d,a) for a in P];vp=[transform.dot(v,a) for a in P]
    K=[]
    for (i,j),old in zip(((0,0),(0,1),(1,1)),II):
        metric=transform.dot(P[i],P[j])
        hess=u5*vp[i]*vp[j]-10*t*u4*(vp[i]*dp[j]+vp[j]*dp[i])/rr
        hess+=t.sq()*(40*u3*dp[i]*dp[j]/rr.sq()-5*u4*metric/rr)
        K.append((old-co*n0*hess)/m)
    S=X+(co*f)[:,None]*e,[a+(co*transform.dot(g,a))[:,None]*e for a in P],M/m[:,None],K
    return insert(state,index,S),len(index)

def final_margins(state,gram,r,theta):
    X,P,N,II=state;out=[]
    for sign in (-1,1):
        e,g,k=[g+sign*r*t for g,t in zip(gram,II)];out.extend((e,e*k-g.sq()))
    A,B,C,D,fx,fy=map(I,theta);center=X-r*N
    flow=N[:,0]*(A*center[:,0]+B*center[:,1]-fx)+N[:,1]*(B*center[:,0]+C*center[:,1]-fy)+N[:,2]*D*center[:,2]
    return out+[flow]




class LiveNative:
    def __init__(self,src):
        with np.load(src/'complete-native-physical-height-and-normal-angle-support-boxes.npz') as a:
            self.lower=a['lower'];self.upper=a['upper'];self.na=int(a['angles'])
            self.z=[Q(int(n),int(d)) for n,d in a['height_fractions']]
        self.L=np.array([p.bound(v).l for v in self.z]);self.H=np.array([p.bound(v).h for v in self.z])
        trig=[2*arb.pi()*i/self.na for i in range(self.na)]
        self.c=p.join([p.arf(q.cos()) for q in trig]);self.s=p.join([p.arf(q.sin()) for q in trig])

    def section(self,z,idx):
        lo=np.searchsorted(self.H[1:],z.l,side='left');hi=np.searchsorted(self.L[:-1],z.h,side='right')
        lo=max(0,min(len(self.z)-2,int(lo)));hi=max(lo+1,min(len(self.z)-1,int(hi)))
        low=self.lower[:,lo:hi].min(axis=1);high=self.upper[:,lo:hi].max(axis=1)
        return [I(v[idx].min(axis=-1),w[idx].max(axis=-1)) for v,w in zip(low,high)]

    def axis(self,z,k):
        j=k*self.na//4
        return self.section(z,np.array([(j-1)%self.na,j]))


def switch(z,l,u):
    d=p.bound(u-l);t=(z-p.bound(l))/d;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    eta=t*t.sq()*(10+t*(-15+6*t))
    return I(np.maximum(0,eta.l),np.minimum(1,eta.h)),30*t.sq()*(one-t).sq()/d,60*t*(one-t)*(one-2*t)/d.sq()


def stop(l,u,lo,width):
    if u<=lo+width:return p.bound(l,u),one,I(0)
    if l>=lo+2*width:return p.bound(lo+Q(3,2)*width),I(0),I(0)
    D=p.bound(width);left=p.bound(lo);z=p.bound(l,u);v=(z-left-D)/D;v=I(np.clip(v.l,0,1),np.clip(v.h,0,1))
    def station(x):
        return left+D*(1+x-x.sq().sq()*(I(5)/2+x*(-3+x)))
    value=I(station(I(v.l)).l,station(I(v.h)).h)
    def deriv(x):return 1-x*x.sq()*(10+x*(-15+6*x))
    return value,I(np.maximum(0,deriv(I(v.h)).l),np.minimum(1,deriv(I(v.l)).h)),-30*v.sq()*(one-v).sq()/D


def ratio(axis,h,zs,zss):
    B=h[0];Bs=h[1]*zs;Bss=h[2]*zs.sq()+h[1]*zss
    r=axis[0]/B;rs=(axis[1]-r*Bs)/B;rss=(axis[2]-r*Bss-2*rs*Bs)/B
    return r,rs,rss


def live_component(mer,table,tr,station):
    z,zs,zss=station
    ax,ay=[ratio(mer[k],table.axis(z,k),zs,zss) for k in (0,1)]
    c,s=tr[1];x=ax[0]*c;y=ay[0]*s
    zzx=ax[2]*c;zzy=ay[2]*s;zx=ax[1]*c;zy=ay[1]*s
    ux=-ax[0]*s;uy=ay[0]*c;zux=-ax[1]*s;zuy=ay[1]*c
    n=(x.sq()+y.sq()).sqrt();H=table.section(z,midpoint_arc(x,y,table.c,table.s))
    f,pz,k,fa,b,rr=H
    gx=(f*x-fa*y)/n;gy=(f*y+fa*x)/n
    dx=(pz*x-b*y)/n;dy=(pz*y+b*x)/n
    cz=x*zy-y*zx;cu=ax[0]*ay[0];hess=rr/(n*n.sq())
    return [n*f,gx*zx+gy*zy+n*pz*zs,
            gx*zzx+gy*zzy+hess*cz.sq()+2*zs*(dx*zx+dy*zy)+n*(k*zs.sq()+pz*zss),
            gx*ux+gy*uy,gx*zux+gy*zuy+hess*cz*cu+zs*(dx*ux+dy*uy),hess*cu.sq()]


def add(H,D,w):
    a,b,c=w
    return [H[0]+a*D[0],H[1]+a*D[1]+b*D[0],H[2]+a*D[2]+2*b*D[1]+c*D[0],
            H[3]+a*D[3],H[4]+a*D[4]+b*D[3],H[5]+a*D[5]]


def mul(a,b):
    return a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]



def intersection(a,b):
    l=np.maximum(a.l,b.l);h=np.minimum(a.h,b.h)
    if np.any(l>h):raise ArithmeticError('Correlated and direct directed support enclosures are disjoint')
    return I(l,h)


def centered_stop_error(D,curve,frame,tr,F,V):
    # D holds directed bounds for the signed difference of the two original stopped curves.
    # Use the directed sum of the separate component bounds for the support-radius Lipschitz bound.
    radius=I(float(curve.values[0].absup().max()))+I(float(curve.values[1].absup().max()))
    rho=I(float(curve.values[2].absup().max()))
    fixed=list(curve.axes);ax=[f+v for f,v in zip(fixed,D['axes'])]
    inv=[one/a for a in ax];di=[-v/(a*f) for v,a,f in zip(D['axes'],ax,fixed)]
    c,t=tr[1];X=[frame[0][0]*c,frame[1][0]*t];Xz=[frame[0][1]*c,frame[1][1]*t];XP=[-frame[0][0]*t,frame[1][0]*c]
    norm=lambda y,d:((y[0]*d[0]).sq()+(y[1]*d[1]).sq()).sqrt()
    dk=norm(X,di);scale=norm(X,inv)
    # The segment between the positive diagonal maps has a uniform lower singular bound.
    mn=min(float((frame[i][0]/den).l) for i in (0,1) for den in (ax[i],fixed[i]))
    if mn<=0:raise ValueError('A signed normalized section loses its two positive axes')
    err0=scale*D['h']+radius*dk;gd=(D['h'].sq()+D['p'].sq()).sqrt()+rho*dk/I(mn)
    err1=gd*norm(Xz,inv)+radius*norm(Xz,di)
    erra=gd*norm(XP,inv)+radius*norm(XP,di)
    E=[v-f for v,f in zip(V,F)]
    for k,q in ((0,err0),(1,err1),(3,erra)):E[k]=intersection(E[k],I(-q.h,q.h))
    return E


def lower_field_terms(z,frame,arcs,terms,weights,tr,extra,coeff,release,end,clock,table,l,u,lo):
    all_components=p.components(frame,arcs[:2],terms,tr)
    frozen=[all_components[0],*p.components(frame,arcs[2:],[],tr)]
    active=[];phases=[];deltas=[]
    for i,(F,(d,fade)) in enumerate(zip(frozen,clock)):
        if l>=lo+2*d+fade:
            A=F;tag=('frozen',i);delta=[I(0)]*6
        else:
            station=stop(l,u,lo,d)
            if u<=lo+d and u<=table.first:
                idx=midpoint_arc(tr[1][0],tr[1][1],table.c,table.s)
                V=table.section(z,idx)
            else:V=live_component(frame,table,tr,station)
            if u<=lo+2*d:
                A=V;tag=('live',0 if u<=lo+d else i+1);delta=[v-f for v,f in zip(V,F)]
            else:
                E=centered_stop_error(table.signed[i],arcs[[0,2,3,4,5][i]],frame,tr,F,V)
                a,b,c=switch(z,lo+2*d,lo+2*d+fade)
                delta=add([I(0)]*6,E,(one-a,-b,-c));A=[f+e for f,e in zip(F,delta)];tag=('fade',i)
        active.append(A);phases.append(tag);deltas.append(delta)
    if l<end:
        s,sz,szz=switch(z,release,end);w=(one-s,-sz,-szz)
        diff=[]
        for i in range(1,len(active)):
            diff.append([I(0)]*6 if phases[i]==phases[0] else [x-y for x,y in zip(active[i],active[0])])
        V=[sum((c*y[k] for c,y in zip(coeff,diff)),I(0)) for k in range(6)]
        all_components[0]=add(active[0],V,w)
    else:all_components[0]=active[0]
    count=len(all_components)
    def mix(k,d):
        return p.lookup_sum([y[k] for y in all_components],[w[d] for w in weights[:count+1]])
    V=[mix(i,0) for i in range(6)];V[1]+=mix(0,1);V[2]+=2*mix(1,1)+mix(0,2);V[4]+=mix(3,1)
    for i,(d,a) in enumerate(((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))):
        V[i]+=sum((w[d]*g[a] for w,g in zip(weights[count+1:],extra)),I(0))
    return V


def main(cfg,src,out):
    import json,time
    from flint import ctx
    import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
    ctx.prec=120;start=time.perf_counter();op=cfg['support_belt']
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[sharp.FineFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    stop=p.q(meta['normalized_d']);fade=p.q(meta['normalized_fade'])
    rel=meta['released_options'];release=p.q(rel['release']);end=p.q(rel['end'])
    clocks=[(stop,fade)]+[(p.q(d),p.q(f)) for d,f in rel['clocks']]
    lower=lo;upper=lo+max(2*d+f for d,f in clocks);table=LiveNative(src)
    first=mer[0].knots[0];last=mer[0].knots[-1];blend=p.q(.0002)
    table.first=first;table.signed=[]
    with np.load(src/'five-directed-native-minus-frozen-angular-cells-and-first-radial-seam.npz') as d:
        for i in range(5):
            pref=f'curve_{i}_';axes=[I(a,b) for a,b in zip(d[pref+'axis_h_lo'],d[pref+'axis_h_hi'])]
            table.signed.append(dict(axes=axes,h=I(d[pref+'cell_h_abs'].max()),p=I(d[pref+'cell_phi_abs'].max()),vn=I(max(abs(d[pref+'h_lo']).max(),abs(d[pref+'h_hi']).max())),pn=I(max(abs(d[pref+'p_lo']).max(),abs(d[pref+'p_hi']).max())),forcing=I(d[pref+'cell_curvature_error_abs'].max())))
        seam=[[I(a,b) for a,b in d[f'radial_axis_{i}_discrepancy']] for i in (0,1)]
    if mer[1].knots[0]!=first or first+blend>table.z[-1] or upper>=last:raise ValueError('The two true mirror cut spans or their certified donor coverage changed')
    if table.z[0]!=lo or table.z[-1]<lo+max(Q(3,2)*d for d,f in clocks):raise ValueError("Native atlas does not cover all five true stations")
    if not lower<upper<hi-2*stop-fade:raise ValueError(('Invalid actual certified-height window',str(lower)))
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:
        terms=p.profiles(a,meta);w=p.controls(a,lo,hi);arms=[p.bound(p.q(v)) for v in a['release_weights']]
        for i,clock in enumerate(clocks[1:]):
            pref=f'released_arm_{i}_';grid=[p.q(x) for x in a[pref+'poly_grid']]
            nodes=[[p.q(v) for v in row] for row in a[pref+'poly_nodes']]
            fr.append(sharp.FineFrozen(dict(knots=grid,jets=nodes+[nodes[0]]),op['frozen_subdivision']))
    if len(arms)!=4 or len(fr)!=6:raise ValueError('Four actual released profiles are required')
    for i,frozen in enumerate([fr[0],*fr[2:]]):
        # Every angle is at most half of one original angular cell from a certified node.
        d=table.signed[i];half=p.arf(arb.pi())*I(p.UP(frozen.maxspan))*I(op['frozen_subdivision'])
        v=d['vn']+half*d['pn']+half.sq()*d['forcing']/2
        deriv=half*d['vn']+d['pn']+half*d['forcing']
        d['h']=I(min(float(v.h),float(d['h'].h)));d['p']=I(min(float(deriv.h),float(d['p'].h)))
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as a:theta=a['theta']
    with np.load(src/'bounded-reference-endpoint-0.npz') as a:
        knots=a['knots'];n=int(a['angular']);rad_min=float(a['radial'][1])
        control=np.zeros((len(knots)-6,n,3));control[3:-3]=a['coeff'].reshape(-1,n,3)
        tensor=Tensor(knots,control,op['angular_basis_subdivision']);budget=I(float(a['initial_radius']));width=I(float(a['initial_cut_width']))
    patches=[]
    for it in range(4):
        with np.load(src/f'accepted-initial-physical-focal-release-{it}.npz') as a:
            for C,E,V,R,co in zip(a['centers'],a['normals'],a['tangents'],a['radii'],a['coeff']):
                if co:patches.append((C,E,V,R,co))
    if len(patches)!=186:raise ValueError('Unexpected first four compact layers')
    # Only expand cells whose signed inequalities remained undecided in the previous full sweep.
    cuts=sorted({lower,upper}|{v for m in mer+[w[0]] for v in m.knots if lower<v<upper}
                             |{v for v in tensor.breaks+[release,end,first,first+blend]+[v for d,f in clocks for v in (lo+d,lo+2*d,lo+2*d+f)] if lower<v<upper})
    full_rows=[]
    for l,u in zip(cuts,cuts[1:]):
        q=max(1,int(np.ceil(float((u-l)*op['z_parts_per_unit']))))
        full_rows.extend((l+(u-l)*i/q,l+(u-l)*(i+1)/q) for i in range(q))
    partial=json.loads((src/'all-live-native-focal-cells.json').read_text())
    old_n=op['sectors'];az=op['new_angular_children'];nz=op['new_height_children']
    if len(partial)>len(full_rows):raise ValueError('Too many retained rows')
    prev=[];proved=0
    for k,(l,u) in enumerate(full_rows):
        if k<len(partial):
            row=partial[k]
            if list(map(Q,row['z']))!=[l,u]:raise ValueError('Retained and intended native chamber boundaries differ')
            proved+=old_n-len(row['failed'])
        else:row=dict(z=[str(l),str(u)],failed=np.arange(old_n))
        prev.append(row)
    prev_info=dict(passed=proved,remaining=len(full_rows)*old_n-proved)
    n=az*old_n;all_tr=p.trigonometry(n);r=I(356055)/I(1000000)
    rrays=sharp.ray_grid(op['support_normals']);rex=p.angular_corrections(rrays);cosine=p.arf((arb.pi()/op['support_normals']).cos())
    rows=[];old_count=0
    for row in prev:
        l,u=map(Q,row['z']);ids=np.asarray(row['failed'],dtype=int)
        if not len(ids):
            rows.append((l,u,ids));continue
        if len(np.unique(ids))!=len(ids) or ids.min()<0 or ids.max()>=old_n:raise ValueError('Invalid inherited angular addresses')
        old_count+=len(ids)
        ids=(ids[:,None]*az+np.arange(az)).ravel()
        rows.extend((l+(u-l)*i/nz,l+(u-l)*(i+1)/nz,ids) for i in range(nz))
    if old_count!=prev_info['remaining'] or rows[0][0]!=lower or rows[-1][1]!=upper or any(a[1]!=b[0] for a,b in zip(rows,rows[1:])):raise ValueError('The retained unresolved cover changed')
    result=[];strips=[];remaining=0;patches_hit=0;rhov=np.inf;cost=0;wrong=np.zeros(5,dtype=int);witness=[]
    def add_strip(l,u):
        if strips and strips[-1][1]==str(l):strips[-1][1]=str(u)
        else:strips.append([str(l),str(u)])
    for step,(l,u,ids) in enumerate(rows):
        if not len(ids):
            add_strip(l,u);result.append(dict(z=[str(l),str(u)],failed=[],inherited=True))
            continue
        tr={m:(x[ids],y[ids]) for m,(x,y) in all_tr.items()};ex=p.angular_corrections(tr);cost+=len(ids)
        z=p.bound(l,u)
        if u<=first:
            M=[table.axis(z,k)[:3] for k in (0,1)]
        else:
            if l<first:raise ValueError('The native-to-polynomial mirror interface straddles a chamber')
            M=[v.span(l,u) for v in mer]
            if l<first+blend:
                if u>first+blend:raise ValueError('The literal open-collar restoration straddles a chamber')
                eta,etaz,etazz=switch(z,first,first+blend)
                for k,poly in enumerate(M):
                    H=table.axis(z,k);a,b,d=[poly[m]-H[m] for m in (0,1,2)]
                    corners=[first,*[v for v in mer[k].knots if first<v<u],u]
                    terms2=[mer[k].span(ll,rr)[2] for ll,rr in zip(corners,corners[1:])]
                    dd=I(min(v.l for v in terms2),max(v.h for v in terms2))-table.axis(p.bound(first,u),k)[2]
                    zz=p.bound(l-first,u-first);a0,b0=seam[k]
                    a=intersection(a,a0+zz*b0+zz.sq()*dd/2);b=intersection(b,b0+zz*dd)
                    M[k]=[H[0]+eta*a,H[1]+eta*b+etaz*a,H[2]+eta*d+2*etaz*b+etazz*a]
        W=[v.span(l,u) for v in w]
        H=lower_field_terms(z,M,fr,terms,W,tr,ex,arms,release,end,clocks,table,l,u,lo);rhov=min(rhov,H[5].l.min())
        if min(H[0].l.min(),H[5].l.min())<=0:
            bad=ids;mins=None;hits=0
        else:
            hr=lower_field_terms(z,M,fr,terms,W,rrays,rex,arms,release,end,clocks,table,l,u,lo)[0]
            polygon=(I(float(hr.h.max()))/cosine).sq()
            state=transform.start_state(z,H,*tr[1])
            rr=H[0].sq()+H[3].sq();rr=I(rr.l,np.minimum(rr.h,polygon.h))
            if np.any(rr.l>rr.h):raise ArithmeticError('The full-circle convex support polygon and section radius disagree')
            gauge=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-z.sq())-rr
            active=np.flatnonzero(gauge.l<=0);gram=[I(np.ones(len(ids))),I(np.zeros(len(ids))),I(np.ones(len(ids)))]
            h,pz,_,hp,_,_=H;a0=(one+pz.sq()).sqrt()
            R2=rr+z.sq();dots=[hp,(h*pz+z)/a0,(h-z*pz)/a0]
            if len(active):
                st=transform.horizontal(take(state,active),I(op['budget']),I(op['width']));state=insert(state,active,st)
                def put(x,y):
                    a=x.l.copy();b=x.h.copy();a[active]=y.l;b[active]=y.h;return I(a,b)
                y,T,N,_=st
                R2=put(R2,sum((y[:,i].sq() for i in range(3)),I(0)))
                dots=[put(v,transform.dot(t,y)) for v,t in zip(dots,[*T,N])]
                gram=[put(v,transform.dot(T[i],T[j])) for v,(i,j) in zip(gram,((0,0),(0,1),(1,1)))]
            if tensor.lo<u and l<tensor.hi:
                if not tensor.lo<=l<=u<=tensor.hi:raise ArithmeticError('Ambient cutoff seam was not split')
                X=state[0];actual_horizontal=(X[:,0].sq()+X[:,1].sq()).sqrt()
                if np.any(actual_horizontal.l<=rad_min):raise ArithmeticError('The physical bearing meets the radial cutoff')
                C=tensor.read(X,l,u);state,gram,R2,dots=bounded_displacement(state,C,budget,width,gram,R2,dots)
            state,gram=radial_frame(state,I(op['radial_identity']),I(op['radial_width']),I(op['outer_slope']),gram=gram,square=R2,dots=dots)
            hits=0
            for C,e,v,rad,co in patches:
                if state[0].l[:,2].min()>p.UP(C[2]+rad) or state[0].h[:,2].max()<p.DOWN(C[2]-rad):continue
                idx=np.flatnonzero(~compact_support_witness(state[0],C,rad))
                if not len(idx):continue
                state,q=bump(state,C,e,v,rad,co);hits+=q
                if q!=len(idx):raise ArithmeticError('Patch footprint mismatch')
                P=state[1]
                for m,(i,j) in enumerate(((0,0),(0,1),(1,1))):
                    g=transform.dot(P[i][idx],P[j][idx]);a=gram[m].l.copy();b=gram[m].h.copy()
                    a[idx]=g.l;b[idx]=g.h;gram[m]=I(a,b)
            margins=final_margins(state,gram,r,theta)
            wrong+=np.array([(v.h<0).sum() for v in margins])
            for k,mm in enumerate(margins):
                for ii in np.argsort(mm.h)[:2]:
                    witness.append(dict(z=[str(l),str(u)],sector=int(ids[ii]),pencil=k,lower=float(mm.l[ii]),upper=float(mm.h[ii])))
            if len(witness)>1000:witness=[v for k in range(5) for v in sorted((a for a in witness if a['pencil']==k),key=lambda a:a['upper'])[:24]]
            bad=ids[~np.logical_and.reduce([v.l>0 for v in margins])];mins=[float(d.l.min()) for d in margins]
        result.append(dict(z=[str(l),str(u)],failed=bad.tolist(),margins=mins,patch_applications=hits))
        remaining+=len(bad);patches_hit+=hits
        if not len(bad):add_strip(l,u)
        if step%48==0:(out/'signed-common-native-focal-cells.json').write_text(json.dumps(result))
    (out/'signed-common-native-focal-cells.json').write_text(json.dumps(result,allow_nan=False))
    report=dict(seconds=time.perf_counter()-start,height_domain=[str(lower),str(upper)],sectors=n,actual_arms=len(arms),
        radial_bands=len(rows),minimum_rho=float(rhov),patch_applications=patches_hit,boxes=cost, inherited=prev_info['passed']*nz*az,
        strictly_wrong=wrong.tolist(),passed=cost-remaining,remaining=remaining,complete_circle_strips=strips)
    witness=[v for k in range(5) for v in sorted((a for a in witness if a['pencil']==k),key=lambda a:a['upper'])[:24]]
    (out/'signed-stop-pointwise-refinement-addresses.json').write_text(json.dumps(witness,allow_nan=False))
    if cost!=old_count*nz*az:raise ValueError('Selected chamber count changed')
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_SIGNED_LIVE_FOCAL',json.dumps(report),flush=True)

if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
