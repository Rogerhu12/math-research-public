"""Give two genuine mirror meridians overlapping curvature on a common physical interval."""
from itertools import combinations
import numpy as np
from scipy.optimize import brentq,linprog,minimize
import r938_close_two_registered_polar_meridians_by_three_positive_heading_moments_and_test_every_common_radius as arc
m=arc.m
def T(t):return np.stack((np.cos(t),np.sin(t)),axis=-1)
def I(a,b):return np.stack((np.sin(b)-np.sin(a),np.cos(a)-np.cos(b)),axis=-1)
def lens(R,P,v,W):
    # The flat/circular/flat reference has exactly the requested terminal value and slope.
    def residual(t):return W*(1+2*v*np.cos(t)+v*v)/(t*np.sin(t))+v*W-P-v*R
    if residual(.02)*residual(1.51)>0:return None
    tau=brentq(residual,.02,1.51);k=(tau/W)**2
    A=(np.cos(tau)+v)/(np.sqrt(k)*np.sin(tau))
    return A,A+W,k
def support(tensor,a,b):
    # Maximum of cos(arg-direction minus heading) on an interval in [0,pi].
    return np.where((tensor>=a)&(tensor<=b),1.,np.maximum(np.cos(tensor-a),np.cos(tensor-b)))
def choose(theta,D,R,B,A,C,k,angles):
    w=C-A;minimum=k/B
    def get(y):
        alpha,n=y;beta=alpha+n*w
        left=A-alpha/B;right=R-C-(theta-beta)/B
        wrong=max(0.,.001-alpha,beta-theta+.001,-left,-right,minimum*1.018-n,n-B*.998)
        if wrong:return -2-wrong
        cost=I(0.,theta)/B+(1/n-1/B)*I(alpha,beta)
        margin=left*support(angles,0.,alpha)+right*support(angles,beta,theta)-T(angles)@(D-cost)
        return float(np.min(margin))
    best=(-1e10,None)
    for n in np.linspace(minimum*1.019,min(B*.996,theta/w*.996),12):
        lo=max(.00101,theta-n*w-B*(R-C));hi=min(theta-n*w-.00101,B*A)
        if lo>=hi:continue
        for a in np.linspace(lo,hi,23):
            gap=get([a,n])
            if gap>best[0]:best=(gap,[a,n])
    if best[1] is None:return dict(margin=-2)
    opt=minimize(lambda z:-get(z),best[1],method='Nelder-Mead',options={'maxiter':100,'xatol':1e-7,'fatol':1e-8})
    y=opt.x if get(opt.x)>best[0] else best[1]
    return dict(margin=get(y),start_heading=float(y[0]),curvature=float(y[1]),end_heading=float(y[0]+y[1]*w))
class Piece(m.Curve):
    def __init__(self,kind,nodes,start,span,B):
        super().__init__(nodes,span,B);self.kind=kind;self.start=start
    def heading(self,y):
        return self.start+self.angle*y if self.kind==0 else self.start+super().heading(y)
    def turn(self,y):
        return self.angle*np.ones_like(y) if self.kind==0 else super().turn(y)
    def inverse(self,s,b):
        t=self.nodes;begin=self.integrals(t,b,7)[:,0]
        out=[]
        for want in s:
            i=np.clip(np.searchsorted(begin,want)-1,0,len(t)-2)
            a,e=t[i:i+2];h=e-a
            if want<=begin[i]+4e-13:out.append(a);continue
            if want>=begin[i+1]-4e-13:out.append(e);continue
            def residual(y):
                u=(y-a)/h
                return begin[i]+(self.heading(y)-self.heading(a))/self.B+(y-a)*b[i]+h*(b[i+1]-b[i])*(u**3-u**4/2)-want
            out.append(brentq(residual,a,e,xtol=5e-15))
        return np.array(out)
def build(theta,D,R,B,A,C,choice,terminal_speed,polar_n,nknots):
    alpha,n=choice['start_heading'],choice['curvature'];beta=choice['end_heading'];delta=theta-beta
    if min(alpha,delta)<1e-6:return None
    # Interior columns stay away from all end germs. The two pieces are fitted in true physical length.
    grid=np.unique(np.r_[0.,.00002,.00004,.00008,.0002,.0006,.0018,
        np.linspace(.004,.996,nknots),.9982,.9994,.9998,.99992,.99996,.99998,1.])
    pcs=[Piece(0,grid,0.,alpha,B),Piece(1,grid,beta,delta,B)]
    vals=[];mats=[];remaining=np.r_[A,R-C,D-I(alpha,beta)/n]
    for j,P in enumerate(pcs):
        mat,v=P.moments(17);b=np.full(len(grid),.00006)
        b[:2]=(alpha*(1/polar_n-1/B)) if j==0 else (1.5*delta*(1/n-1/B))
        b[-2:]=(alpha*(1/n-1/B)) if j==0 else terminal_speed
        if min(b)<=0:return None
        cols=np.zeros((4,len(grid)));cols[j]=mat[0];cols[2:]=mat[1:]
        rest=mat@b+v;remaining[j]-=rest[0];remaining[2:]-=rest[1:]
        vals.append(b);mats.append(cols)
    # Normalize each positive cardinal by its mass. Four rows suffice; a valid
    # active basis can be refined at independent quadrature order without changing the germs.
    ix=np.arange(3,len(grid)-3);Z=np.column_stack([z[:,ix] for z in mats]);norm=Z[:2].sum(axis=0);M=Z/norm
    # Favor broad changes away from the material endpoints when the moments permit them.
    ctr=np.tile(grid[ix],2);cost=1/(.08+np.minimum(ctr,1-ctr))
    lp=linprog(cost,A_eq=M,b_eq=remaining,bounds=(0,None),method='highs')
    if not lp.success:return None
    active=np.flatnonzero(lp.x>1e-12)
    if len(active)!=4 or abs(np.linalg.det(M[:,active]))<1e-9:return None
    A4=Z[:,active];weights=np.linalg.solve(A4,remaining)
    if min(weights)<=0:return None
    basis=[]
    for j,v in enumerate(active):
        side,loc=divmod(int(v),len(ix));basis.append([side,int(ix[loc])])
    base=[b.copy() for b in vals]
    for i,((side,node),v) in enumerate(zip(basis,weights)):vals[side][node]+=v
    cuts=[P.integrals([1.],b,35)[0] for P,b in zip(pcs,vals)]
    residual=np.r_[cuts[0][0]-A,cuts[1][0]-(R-C),cuts[0][1:]+cuts[1][1:]+I(alpha,beta)/n-D]
    return dict(pcs=pcs,base=base,b=vals,basis=basis,weights=weights,grid=grid,residual=residual,
        start=alpha,end=beta,rate=n,A=A,C=C,R=R,D=D,theta=theta,B=B)
def read_axis(axis,s):
    s=np.ravel(s);A,C,n,alpha,beta=[axis[k] for k in ('A','C','rate','start','end')]
    pcs,b=axis['pcs'],axis['b'];w0=pcs[0].integrals([1.],b[0],27)[0,1:]
    zp=w0+I(alpha,beta)/n;theta=np.zeros(len(s));rate=theta.copy();pos=np.zeros((len(s),2))
    for i,where in enumerate((s<A,s>C)):
        if not where.any():continue
        y=pcs[i].inverse(s[where]-(C if i else 0.),b[i]);theta[where]=pcs[i].heading(y);rate[where]=pcs[i].turn(y)/pcs[i].speed(y,b[i]);pos[where]=pcs[i].integrals(y,b[i],25)[:,1:]+(zp if i else 0.)
    w=(s>=A)&(s<=C);theta[w]=alpha+n*(s[w]-A);rate[w]=n
    pos[w]=w0+I(alpha,theta[w])/n
    return theta,rate,pos
def moment_clock(axes,R,Pj,v,ell,H,A,C,k,order):
    # Work directly in physical rho. The linear two-moment correction is applied to -P''.
    s=np.unique(np.r_[np.linspace(0,R,order+1),A,C,*[a['A'] for a in axes],*[a['C'] for a in axes]])
    a,c=axes[0]['A'],axes[0]['C']
    vec=lambda y:np.clip(y,0.,1.)**3*(10-15*np.clip(y,0.,1.)+6*np.clip(y,0.,1.)**2)
    w=C-A;kr=np.sqrt(k)
    def p0(t):
        mid=A*np.cos(kr*(t-A))+np.sin(kr*(t-A))/kr
        pc=A*np.cos(kr*w)+np.sin(kr*w)/kr
        return np.where(t<A,t,np.where(t>C,pc-v*(t-C),mid))
    def bumps(t):
        off=.20*w;wid=.135*w
        return np.stack([np.maximum(0.,1-((t-(.5*(A+C)+sign*off))/wid)**2)**3 for sign in (-1,1)],axis=-1)
    # Piece boundaries are included explicitly in the integrals, including each moving angular-speed knot.
    for axis in axes:
        for i,pc in enumerate(axis['pcs']):
            arc=pc.integrals(pc.nodes,axis['b'][i],7)[:,0]
            s=np.r_[s,arc+(c if i else 0.)]
    cap=.0013
    sites=np.array([.00025,cap,R-cap,R-.00025,a,A,C,c]+[.5*(A+C)+(j*.20+i*.135)*w for i in (-1,1) for j in (-1,1)])
    s=np.unique(np.clip(np.r_[s,sites],0,R));s=s[np.r_[True,np.diff(s)>3e-13]]
    if abs(s[-1]-R)<1e-11:s[-1]=R
    t,weight=m.gauss(7);ds=np.diff(s);xx=s[:-1,None]+ds[:,None]*t;flat=xx.ravel()
    def base(t):
        n=np.stack([read_axis(u,t)[1] for u in axes])
        K0=np.prod([read_axis(u,np.array([0.]))[1][0] for u in axes])
        f=vec((t-a)/(A-a))*vec((c-t)/(c-C))
        # The middle term has true shared curvature on one common physical interval.
        mu=(k*p0(t))*f
        # Physical germs near the pole and the true flat end. Outside the shared
        # interval retain a small positive curvature where both meridians are curved.
        low=.00008*np.minimum(n[0],n[1])*p0(t)
        mu+=low*(1-f)
        pole=vec((cap-t)/(cap-.00025));rim=vec((t-R+cap)/(cap-.00025))
        mu=(1-pole)*mu+pole*(K0*np.sin(np.sqrt(K0)*t)/np.sqrt(K0))
        mu=(1-rim)*mu+rim*(ell[0]*n[0]*p0(t))
        return mu,n,K0
    mu,n,K0=base(flat);b=bumps(flat);meas=(ds[:,None]*weight).ravel();wanted=np.array([1+v,Pj+v*R])
    X=np.vstack((meas,flat*meas));correct=np.linalg.solve(X@b,wanted-X@mu);mu=(mu+b@correct).reshape(xx.shape)
    mass=np.r_[0.,np.cumsum(ds*(mu@weight))];moment=np.r_[0.,np.cumsum(ds*((mu*xx)@weight))]
    P=s*(1-mass)+moment;vout=1-mass;raw,n,K0=base(s);mu=raw+bumps(s)@correct
    K=np.full(len(s),K0);np.divide(mu,P,out=K,where=s>0)
    ellread=np.zeros((len(s),2));np.divide(K[:,None],n.T,out=ellread,where=n.T>0);ellread[-1]=ell
    theta=[];pos=[]
    for a0 in axes:
        th,n0,loc=read_axis(a0,s);theta.append(th);pos.append(loc)
    theta=np.stack(theta,axis=1);pos=np.stack(pos,axis=1)
    four=m.quarter(s/R,P,vout,K,theta,pos,axes[0]['B'])
    return dict(s=s,P=P,P_rho=vout,K=K,mu=mu,n=n.T,ell=ellread,theta=theta,position=pos,
        correction=correct,quarter=four),dict(correction=correct,radius_moments=[mass[-1],moment[-1]],
        final_radius=[P[-1],vout[-1]],minimum_open_P=min(P[1:]),minimum_K=min(K),maximum_K=max(K),
        shape_min=np.min(ellread,axis=0),shape_max=np.max(ellread,axis=0),true_n_max=np.max(n,axis=1),
        quarter_peaks=four.max(axis=1),quarter_peak_locations=s[1:][four.argmax(axis=1)])

def det4(matrix):
    from itertools import permutations
    from fractions import Fraction as Q
    val=(Q(0),Q(0))
    for order in permutations(range(4)):
        term=(Q(1),Q(1))
        for j,k in enumerate(order):term=arc.mul(term,matrix[j][k])
        if sum(order[i]>order[j] for i in range(4) for j in range(i+1,4))%2:term=arc.minus(term)
        val=arc.add(val,term)
    return val
def boundary_ratio(numerator,denominator):
    from math import isqrt
    from fractions import Fraction as Q
    rat=numerator/denominator;den=2**75
    k=isqrt(rat.numerator*den*den//rat.denominator)
    return Q(k,den),Q(k+1,den)
def exact_axis(axis,terminal,sub):
    from fractions import Fraction as Q
    c=arc.exact;Z=(Q(0),Q(0));B,theta,R,A,C,n,alpha=map(c,[axis[z] for z in ('B','theta','R','A','C','rate','start')])
    beta=alpha+n*(C-A);delta=theta-beta
    if min(alpha,delta)<=0:return None
    xy=[(c(v),c(v)) for v in axis['D']];target=[(A,A),(R-C,R-C),*xy]
    a0=arc.trig(Q(0));a1=arc.trig(alpha);a2=arc.trig(beta);a3=arc.trig(theta)
    def scaled(z,a):return arc.mul(z,(a,a))
    def planar(lo,hi):
        return [arc.add(hi[1],arc.minus(lo[1])),arc.add(lo[0],arc.minus(hi[0]))]
    for j in range(2):
        for cost,den in [(planar(a0,a1)[j],B),(planar(a1,a2)[j],n),(planar(a2,a3)[j],B)]:
            target[j+2]=arc.add(target[j+2],arc.minus(scaled(cost,1/den)))
    target[0]=arc.add(target[0],(-alpha/B,-alpha/B));target[1]=arc.add(target[1],(-delta/B,-delta/B))
    vals=[[list(Z) for _ in range(5)] for j in range(4)]
    for side in (0,1):
        grid=list(map(c,axis['grid']));base=[(c(v),c(v)) for v in axis['base'][side]]
        if side==0:base[-2:]=[(alpha*(1/n-1/B),)*2]*2
        else:
            base[:2]=[(3*delta*(1/n-1/B)/2,)*2]*2;base[-2:]=[terminal]*2
        index=axis['basis'];heads=lambda y:alpha*y if side==0 else beta+delta*y*(3-y*y)/2
        for k,(a,b) in enumerate(zip(grid,grid[1:])):
            h=b-a
            for i in range(sub):
                l=Q(i,sub);r=Q(i+1,sub);al,be=heads(a+h*l),heads(a+h*r);eps=(be-al)/2
                tr=arc.trig((be+al)/2);ff=[Z,Z,*[(arc.down(v-eps),arc.up(w+eps)) for v,w in tr]];ff[side]=(Q(1),Q(1))
                t=r**3-r**4/2-(l**3-l**4/2);m0=h*(r-l-t);m1=h*t
                for j in range(5):
                    if j==0:mass=arc.add(scaled(base[k],m0),scaled(base[k+1],m1))
                    else:
                        sec,node=index[j-1]
                        if side!=sec or node not in (k,k+1):continue
                        d=m0 if node==k else m1;mass=(d,d)
                    for d in (side,2,3):
                        v,w=arc.mul(mass,ff[d]);vals[d][j][0]+=arc.down(v);vals[d][j][1]+=arc.up(w)
    target=[arc.add(t,arc.minus(row[0])) for t,row in zip(target,vals)]
    mat=[row[1:] for row in vals];den=det4(mat)
    if den[0]*den[1]<=0:return None
    boxes=[]
    for j in range(4):
        P=[[target[i] if k==j else mat[i][k] for k in range(4)] for i in range(4)]
        num=det4(P);rat=[v/w for v in num for w in den];box=(arc.down(min(rat)),arc.up(max(rat)))
        if box[0]<=0:return None
        boxes.append(box)
    return boxes
