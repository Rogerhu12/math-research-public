"""Realize the three positive speed moments on ordered heading arcs and bound all positive common clocks."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from scipy.optimize import brentq
import r938_close_both_real_polar_axis_positions_before_solving_the_two_shared_metric_moments as first
m=first
def exact(x):return Q.from_float(float(x))
DEN=2**68
def up(q):return Q(-(-q.numerator*DEN//q.denominator),DEN)
def down(q):return Q(q.numerator*DEN//q.denominator,DEN)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def minus(a):return (-a[1],-a[0])
def mul(a,b):
    v=[a[i]*b[j] for i in (0,1) for j in (0,1)]
    return (min(v),max(v))
def det(A):
    ans=(Q(0),Q(0))
    for j in range(3):
        z=mul(A[0][j],add(mul(A[1][(j+1)%3],A[2][(j+2)%3]),minus(mul(A[1][(j+2)%3],A[2][(j+1)%3]))))
        ans=add(ans,z)
    return ans
def trig(theta):
    if abs(theta)>3:raise ValueError('Heading outside the Taylor interval')
    n=theta.numerator*2**40//theta.denominator
    # Round each Taylor monomial downward. Charge both the argument rounding
    # (sine and cosine are 1-Lipschitz) and the degree-34 remainder separately.
    lo=[0,0];hi=[0,0]
    for k in range(35):
        j=k%2;sign=(-1)**(k//2)
        v=(DEN*n**k)//(factorial(k)*2**(40*k))
        if sign==1:lo[j]+=v;hi[j]+=v+1
        else:lo[j]-=v+1;hi[j]-=v
    err=Q(1,2**40)+Q(3**35,factorial(35))
    return [(Q(a,DEN)-err,Q(b,DEN)+err) for a,b in zip(lo,hi)]
class ArcCurve(m.Curve):
    def invert(self,x,b,R):
        nodes=self.nodes;s=self.integrals(nodes,b,6)[:,0]
        def one(want):
            i=np.clip(np.searchsorted(s,want)-1,0,len(nodes)-2)
            lo,hi=nodes[i],nodes[i+1];width=hi-lo
            if want<=s[i]+8e-14:return lo
            if want>=s[i+1]-8e-14:return hi
            def residual(z):
                u=(z-lo)/width
                main=self.angle*(z-lo)*(3-z*z-z*lo-lo*lo)/(2*self.B)
                extra=(z-lo)*b[i]+width*(b[i+1]-b[i])*(u**3-u**4/2)
                return s[i]+main+extra-want
            return brentq(residual,lo,hi,xtol=4e-15)
        return np.array([one(float(v)*R) for v in x])

def baseline_nodes(y,g,terminal,polar,floor):
    out=np.full(len(y),floor);out[y<=g/4]=polar;out[y>=1-g/4]=terminal
    return out
def make(trial,theta,position,R,B,terminal,polar):
    # Subtract the mandatory uniform-turn arc before finding the central direction.
    arc=np.array([np.sin(theta),1-np.cos(theta)])/B;delta=position-arc;middle=np.arctan2(delta[1],delta[0])
    if not 0<middle<theta:return None
    ymid=brentq(lambda y:theta*y*(3-y*y)/2-middle,0,1)
    left=trial*ymid;right=trial*(1-ymid)
    central=min(.44,np.sqrt(trial))*min(ymid,1-ymid);g=min(.001,left/20,right/20)
    sites=[[g,(2*g+left)/3,left],[ymid-central,ymid,ymid+central],[1-right,1-(2*g+right)/3,1-g]]
    y=np.unique(np.r_[0.,g/4,g/2,np.ravel(sites),1-g/2,1-g/4,1.])
    b=baseline_nodes(y,g,terminal,polar,.00006);waves=np.zeros((3,len(y)))
    for i,ss in enumerate(sites):waves[i,np.searchsorted(y,ss[1])]=1.
    C=ArcCurve(y,theta,B);matrix,v=C.moments(18);A=matrix@waves.T
    weights=np.linalg.solve(A,np.r_[R,position]-v-matrix@b)
    if np.min(weights)<=0:return None
    return C,b,waves,weights
def certified(C,base,W,R,position,nsub):
    # Exact statement for the dyadic headings, R and target positions supplied to this model.
    # Every nonnegative density is integrated exactly on each polynomial cell for the mass,
    # then multiplied by a continuous enclosure of the two circular coordinates on that cell.
    x=list(map(exact,C.nodes));ang=exact(C.angle);B=exact(C.B)
    theta=lambda u:ang*u*(3-u*u)/2
    cols=[list(map(exact,v)) for v in np.vstack((base,W))]
    entries=[[[Q(0),Q(0)] for _ in cols] for _ in range(3)]
    for j,(a,b) in enumerate(zip(x,x[1:])):
        h=b-a
        for i in range(nsub):
            l=Q(i,nsub);r=Q(i+1,nsub);a0=theta(a+h*l);a1=theta(a+h*r);rad=(a1-a0)/2
            bounds=trig((a0+a1)/2);z=([Q(1),Q(1)],*[ (down(k-rad),up(v+rad)) for k,v in bounds])
            for k,co in enumerate(cols):
                mass=h*((r-l)*co[j]+(co[j+1]-co[j])*((r**3-r**4/2)-(l**3-l**4/2)))
                if not mass:continue
                for idx in range(3):
                    entries[idx][k][0]+=down(mass*z[idx][0]);entries[idx][k][1]+=up(mass*z[idx][1])
    ct,st=trig(ang);arc=[(ang/B,ang/B),(st[0]/B,st[1]/B),((1-ct[1])/B,(1-ct[0])/B)]
    target=[]
    for j,point in enumerate(np.r_[R,position]):
        z=exact(point);target.append(add((z,z),minus(add(arc[j],entries[j][0]))))
    A=[list(row[1:]) for row in entries];d=det(A)
    if d[0]<=0:return None
    bounds=[]
    for j in range(3):
        E=[[target[i] if k==j else A[i][k] for k in range(3)] for i in range(3)]
        dj=det(E);bounds.append((down(dj[0]/d[1]),up(dj[1]/d[0])) if dj[0]>0 else (Q(-1),Q(0)))
    if min(k for k,_ in bounds)<=0:return None
    return bounds
def build_axis(theta,position,R,B,terminal,polar,scales):
    tried=[]
    for z in scales:
        r=make(z,theta,position,R,B,terminal,polar)
        if r is None:tried.append([z,'outside']);continue
        C,base,W,w=r
        for n in (24,96,256):
            boxes=certified(C,base,W,R,position,n)
            if boxes is None:continue
            b=base+w@W
            rec=dict(trial_width=z,subdivisions=n,exact_positive_weights=True,weights=w,positive_enclosures=[[float(l),float(u)] for l,u in boxes],
                residual=C.integrals([1.],b,39)[0]-np.r_[R,position],previous_scales=tried)
            return (C,b,base,W,boxes,rec)
        tried.append([z,'unresolved positive weights'])
    return (None,tried)
def model_range(axis,R,sub,ngrid):
    # Enclose all exact physical speeds that realize the Cramer moments. The accepted
    # coefficients lie in boxes and the total arc is known exactly to be R.
    C,b,base,W,boxes,rec=axis;theta,B=exact(C.angle),exact(C.B);nodes=list(map(exact,C.nodes))
    low=[];high=[]
    for j,b0 in enumerate(base):
        low.append(exact(b0)+sum(exact(a)*c[0] for a,c in zip(W[:,j],boxes)))
        high.append(exact(b0)+sum(exact(a)*c[1] for a,c in zip(W[:,j],boxes)))
    Sl=Sh=Q(0);top=[Q(0)]*ngrid
    for j,(a,b) in enumerate(zip(nodes,nodes[1:])):
        h=b-a
        for i in range(sub):
            l=Q(i,sub);r=Q(i+1,sub);y=a+h*l;z=a+h*r
            mass=theta*(z-y)*(3-y*y-z*y-z*z)/(2*B);t=(r**3-r**4/2)-(l**3-l**4/2)
            ml=mass+h*((r-l-t)*low[j]+t*low[j+1]);mh=mass+h*((r-l-t)*high[j]+t*high[j+1])
            turn=3*theta*(1-y*y)/2
            v=min(low[j]+(low[j+1]-low[j])*w*w*(3-2*w) for w in (l,r))
            cap=turn/(turn/B+v)
            left=max(0,int(Sl*ngrid//R));right=min(ngrid-1,int((Sh+mh)*ngrid//R))
            for k in range(left,right+1):top[k]=max(top[k],cap)
            Sl+=ml;Sh+=mh
    if not Sl<=R<=Sh or min(top)<=0:raise ValueError('The exact same-length meridians are outside their arclength enclosure')
    return top
def dual(axes,R,P,v,B,den):
    # p(x)=P(Rx)/R, p(0)=0,p_x(0)=1. Put q(x)=R^2 Kmax.
    R,P,v,B=map(exact,(R,P,v,B));band=[model_range(a,R,28,den) for a in axes]
    q=[up(R*R*B*min(a,b)) for a,b in zip(*band)]
    choices=[(1,0),(-1,0),(0,1),(0,-1)]
    choices.extend((sign*k,sign*8) for sign in (-1,1) for k in range(-32,33) if k)
    best=None;step=Q(1,den)
    for A,Beta in choices:
        scale=max(abs(A),abs(Beta));aa,bb=Q(A,scale),Q(Beta,scale)
        H=bb;dH=-aa
        for qt in reversed(q):
            C=up(qt*max(0,-min(H,H-step*dH)))
            H,dH=H-step*dH+C*step*step/2,dH-C*step
        demand=aa*P/R-bb*v;gap=demand-H
        if best is None or gap>best[0]:best=(gap,aa,bb,demand,H)
    gap,a,b,target,sup=best
    return dict(positive=bool(gap>0),normalized_defect=float(gap),exact_defect=str(gap),endpoint_functional=[str(a),str(b)],
        target=str(target),upper=str(sup),common_x_cells=den,directions=len(choices),
        dual_hypothesis='0<=-p_xx<=R^2*B*min(n_long,n_short)*p, p=P(Rx)/R; both genuinely closed speed fields use their exact Cramer weights.')

def anchored_clocks(axes,R,Pj,v,ell,B,ngrid,blend):
    # These two numerical profiles interpolate the same physical Gaussian curvature
    # at the pole and on a one-sided collar. The exact all-clock dual above is separate.
    x=np.linspace(0,1,ngrid+1)
    for C,b,*rest in axes:x=np.unique(np.r_[x,C.integrals(C.nodes,b,9)[:,0]/R])
    x=np.unique(np.clip(x,0,1));curves=[z[0] for z in axes];b=[z[1] for z in axes]
    rho,dt=R*x[:-1],R*np.diff(x);poles=[c.turn(np.array([0.]))[0]/c.speed(np.array([0.]),v0)[0] for c,v0 in zip(curves,b)]
    K0=float(np.prod(poles));mid=(x[:-1]+x[1:])/2
    def fields(xx):
        nr=[]
        for c,v0 in zip(curves,b):
            y=c.invert(xx,v0,R);nr.append(c.turn(y)/c.speed(y,v0))
        return np.array(nr)
    def smooth(z):
        s=np.clip(z,0,1);return s*s*(3-2*s)
    n=fields(mid);ne=fields(x)
    def curvature(xx,nn,pct,early):
        ub=B*np.min(nn,axis=0)
        # A smooth switch in physical radius, with low positive curvature on the free side.
        center=pct if early else 1-pct
        w=smooth(.5+(center-xx)/(2*blend))
        if not early:w=1-w
        K=ub*(.00005+.9994*w)
        l=smooth((xx-.00008)/.00055);r=smooth((1-xx-.00008)/.00055)
        return r*((1-l)*K0+l*K)+(1-r)*ell[0]*nn[0]
    def apply(K):
        v0=np.sqrt(np.maximum(K,0));s=dt*np.sinc(v0*dt/np.pi);c=np.cos(v0*dt)
        p=np.zeros(len(x));j=np.ones(len(x))
        for i in range(len(K)):p[i+1],j[i+1]=c[i]*p[i]+s[i]*j[i],-K[i]*s[i]*p[i]+c[i]*j[i]
        return p,j
    def profile(pct,early):
        K=curvature(mid,n,pct,early);p,j=apply(K);return j[-1]+(v/Pj)*p[-1],p,j
    roots=[]
    for early in (True,False):
        last=None;br=None
        for pct in np.linspace(0,1,33):
            residual,p,j=profile(pct,early)
            if last is not None and last[1]>=0>=residual:
                br=[last[0],pct];break
            last=[pct,residual]
        if br is None:return dict(attained=False,reason='terminal logarithmic slope was not bracketed',early=early,last=last),None
        pct=brentq(lambda s:profile(s,early)[0],*br,xtol=2e-14)
        res,p,j=profile(pct,early)
        if p[1:].min()<=0:return dict(attained=False,reason='positive radius lost before the rim'),None
        roots.append((pct,p,j,curvature(x,ne,pct,early),curvature(mid,n,pct,early)))
    lo,hi=roots;span=hi[1][-1]-lo[1][-1]
    record=dict(attained=False,switch_fraction=[lo[0],hi[0]],radius_interval=[lo[1][-1],hi[1][-1]],target=Pj,
        terminal_slope_errors=[lo[2][-1]+v*lo[1][-1]/Pj,hi[2][-1]+v*hi[1][-1]/Pj])
    if span<1e-14:return record,None
    weight=(Pj-lo[1][-1])/span;record['mix']=weight
    if not 0<=weight<=1:return record,None
    p=(1-weight)*lo[1]+weight*hi[1];j=(1-weight)*lo[2]+weight*hi[2]
    K=np.full(len(x),K0)
    K[1:]=((1-weight)*lo[3][1:]*lo[1][1:]+weight*hi[3][1:]*hi[1][1:])/p[1:]
    # Piecewise constant midpoint propagators provide one numerical integration
    # of the stored smooth input; the independent grid performs a fresh comparison.
    record.update(attained=True,pole_curvature=K0,end=[p[-1],j[-1]],maximum_K=float(max(K)),
        curvature_budget_excess=float(np.max(K-B*np.min(ne,axis=0))))
    return record,dict(x=x,P=p,P_rho=j,K=K,early_midpoint_K=lo[4],late_midpoint_K=hi[4],early_P=lo[1],late_P=hi[1],
        early_P_rho=lo[2],late_P_rho=hi[2],switches=[lo[0],hi[0]],mix=weight,transition_width=blend)
