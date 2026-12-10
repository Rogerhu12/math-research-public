"""Change the entering waist and both developed metric bands against the cap-area tests."""
import numpy as np, json, sys, hashlib
from pathlib import Path
from scipy.optimize import least_squares
import r940_recompute_the_entire_cauchy_wave_inside_the_signed_shoulder_update_with_all_six_real_jets as front
import r940_fit_the_second_physical_saddle_by_two_smooth_signed_degree_charges_and_the_actual_roll_inequalities as tail
import r940_test_both_unit_rotation_slices_and_redevelop_the_newly_created_signed_saddle_after_the_018_port as checks

pi=np.pi
def charge(X,E,V,N,J,j,k,m,T):
    omega=J*(k[:,None]*V-m[:,None]*E)+j*N
    t=J*E-np.cross(omega,X)
    n=len(X)//4
    a=np.array([X[0,0],X[n,1]]);z=X[[0,n],2];h=X[:,2].min()
    f=t[:n+1,2].copy();f[0]=f[-1]=0.
    g=np.column_stack([-omega[:n+1,2],omega[:n+1,:2],t[:n+1,1],-t[:n+1,0]])
    d=np.diff(f);u=np.diff(g,axis=0);v=np.unique(f)
    vals=[];jumps=[];at=[]
    for lo,hi in zip(v[:-1],v[1:]):
        if hi-lo<1e-13:continue
        idx=np.flatnonzero((f[:-1]<.5*(lo+hi))!=(f[1:]<.5*(lo+hi)))
        for y in (lo,hi):
            r=(y-f[idx])/d[idx]
            q=-np.sign(d[idx])@(g[idx]+r[:,None]*u[idx])
            vals.append(q);at.append(y);jumps.append(len(idx))
    D=np.array(vals);p=D[:,0];O=D[:,1:3];G=D[:,3:5]
    axis=G-h*O;tip=G-T*O
    gap=np.sum((G-z*O)/a,axis=1)-p
    U=np.column_stack([p,axis,tip,gap])
    keys=['P','left_x','left_y','top_x','top_y','intercepts']
    worst={}
    for i,label in enumerate(keys):
        j=int(U[:,i].argmin())
        worst[label]=[float(U[j,i]),float(at[j]),jumps[j],D[j].tolist()]
    upper=[]
    for i in range(2):
        take=O[:,i]>1.e-5
        if not np.any(take):upper.append(None);continue
        y=np.where(take,G[:,i]/np.maximum(1e-6,O[:,i]),np.inf)
        j=int(y.argmin());upper.append([float(y[j]),float(at[j]),float(O[j,i])])
    return dict(levels=len(at),worst=worst,upper=upper,top=T)
def on_mouth(z,stride,ceiling):
    X,E,V,N=np.split(z['spatial'][::stride],4,axis=1)
    C=float(z['J']);q=float(z['Jp']);w,m=z['field'][::stride].T
    o=w[:,None]*V-(m/C)[:,None]*E+q*N
    t=C*E-np.cross(o,X);h=X[:,2].max()
    t[:,0]+=h*o[:,1];t[:,1]-=h*o[:,0]
    def area(a,b):return .5*(a@np.roll(b,-1)-b@np.roll(a,-1))
    I=np.array([area(o[:,i],t[:,i]) for i in range(3)])
    S=.5*I.sum();A=-area(t[:,0],t[:,1])
    top=h+A/S
    mark=X[0,0],X[len(X)//4,1];rho=1/np.hypot(*[1/u for u in mark])
    # If the area alone exceeds the ceiling the data are recorded separately.
    c=min(.295,(ceiling-h)/(2+np.sqrt(ceiling/.295)),2*rho/(1+np.sqrt(2*ceiling/.295-1)),
          (ceiling-h)/(1+np.ptp(X[:,2])*S/A))
    rec=charge(X,E,V,N,C,q,w/C,m/C**2,top)
    rec.update(n=len(X),c=float(c),margin=float((ceiling-h)*S-A-c*I[2]))
    return rec

def sq(a):return np.linalg.norm(a,axis=-1)
def pos(x,scale):return scale*np.logaddexp(0.,x/scale)
def budget(v,w,eps=.001):return w*pos(v,eps).ravel()/np.sqrt(np.size(v))
from r940_fit_the_second_physical_saddle_by_two_smooth_signed_degree_charges_and_the_actual_roll_inequalities import norm, price, positive
_t,_w=np.polynomial.legendre.leggauss(32)
_t=(_t+1)/2;_w=.5*_w
def clock(C,k,lengths,controls):
    J=C;q=0.;travel=0.;g=C*k
    for L,beta in zip(lengths,controls):
        co=tail.power()@beta[1:7]+beta[0]*np.array([1,-7,21,-35,35,-21,7,-1])
        co[7]+=beta[-1]
        t=np.r_[_t,1.];v=np.arange(8);s=L*t
        a=np.polynomial.polynomial.polyval(t,co)
        y=J+s*q+s*s*np.polynomial.polynomial.polyval(t,co/((v+1)*(v+2)))
        z=q+s*np.polynomial.polynomial.polyval(t,co/(v+1))
        # Integrate only on the genuine circular region of the comparison formula.
        if q<.975*g:
            end=1.
            if z[-1]>.975*g:
                from scipy.optimize import brentq
                end=brentq(lambda u:q+L*u*np.polynomial.polynomial.polyval(u,co/(1+v))-.975*g,0.,1.)
            U=_t*end;S=L*U
            Y=J+S*q+S*S*np.polynomial.polynomial.polyval(U,co/((v+1)*(v+2)))
            Q=q+S*np.polynomial.polynomial.polyval(U,co/(v+1))
            speed=np.sqrt(np.maximum(0.,np.polynomial.polynomial.polyval(U,co))/(Y*(g*g-Q*Q)))
            travel+=L*end*(_w@speed)
        J=float(y[-1]);q=float(z[-1])
    return travel,q/g
def layer_charges(X,o,t,tip,cfg):
    # Integral of a rounded step times dg along each linear segment.
    # Subtract its value at zero, so both mirror legs vanish identically.
    h=X[:,2].min();u=len(X)//4
    f=t[:u+1,2].copy()
    f[0]=0.;f[-1]=0.
    heights=np.asarray(cfg['charge_levels'])
    v=heights[None,:,0];s=heights[None,:,1]
    y=f[:,None]-v
    step=.5*((y[:-1]+y[1:])/(np.hypot(y[:-1],s)+np.hypot(y[1:],s))+v/np.hypot(v,s))
    G=np.column_stack([t[:u+1,1],-t[:u+1,0]])
    trace=np.column_stack([-o[:u+1,2],o[:u+1,:2],G])
    sums=step.T@np.diff(trace,axis=0)
    P=sums[:,0];W=sums[:,1:3];G=sums[:,3:5]
    z=X[[0,u],2];a=np.array([X[0,0],X[u,1]])
    cost=np.column_stack([P,G-h*W,G-tip*W,((G-z*W)/a).sum(axis=1)-P])
    return cost

def cover_height(A,B,low,high):
    C=np.roll(A,-1,axis=0);D=np.roll(B,-1,axis=0)
    speed=float(np.max(np.linalg.norm(B,axis=1)))
    labels={};stack=[(low,high,0)];uncertain=[]
    worst=1e6;least=1e6;seen=0
    while stack:
        lo,hi,depth=stack.pop();h=(lo+hi)/2
        P=A+h*B;W=C+h*D;u=W-P
        p=np.clip(-np.sum(u*P,axis=1)/np.maximum(1e-35,np.sum(u*u,axis=1)),0.,1.)
        dist=float(np.min(np.linalg.norm(P+p[:,None]*u,axis=1)))
        least=min(least,dist);seen+=1
        gap=dist-speed*(hi-lo)*.5
        if gap>max(1e-9,.24*dist):
            angle=np.arctan2(P[:,0]*W[:,1]-P[:,1]*W[:,0],np.sum(P*W,axis=1))
            m=str(int(np.rint(angle.sum()/(2*np.pi))))
            labels[m]=labels.get(m,0)+1
            worst=min(worst,gap)
        elif depth<20 and seen<8192:
            stack.extend([(lo,h,depth+1),(h,hi,depth+1)])
        else:uncertain.append([lo,hi])
    return dict(speed=speed,least=least,worst=worst,tests=seen,labels=labels,
                uncertain_count=len(uncertain),first_uncertain=uncertain[:3])
def tip_intervals(X,T,V,N,J,q,k,m,hlo,hhi):
    o=J*(k[:,None]*V-m[:,None]*T)+q*N
    t=J*T-np.cross(o,X)
    A=np.column_stack([t[:,1],-t[:,0]])
    return cover_height(A,-o[:,:2],hlo,hhi)

def full_cone(P,rays):
    # Keeping both endpoints in the same half-plane for each edge gives
    # a certificate on the whole polygon, not just at its vertices.
    g=np.vstack([np.sum(rays*P,axis=1)[:-1],
            np.sum(rays[1:]*P[:-1],axis=1),np.sum(rays[:-1]*P[1:],axis=1),
            np.sum(rays[1:]*P[1:],axis=1)])
    return g

def supported_rows(X,o,t,tip):
    m=len(X)//4
    a=np.array([X[0,0],X[m,1]])
    z=X[[0,m],2]
    h=X[:,2].min()
    W=o[:m+1,:2];u=-o[:m+1,2]
    f=t[:m+1,2].copy();f[[0,-1]]=0.
    G=np.column_stack([t[:m+1,1],-t[:m+1,0]])
    Q=np.column_stack([u,G-h*W,G-tip*W,((G-z*W)/a).sum(axis=1)-u])
    return f,Q

def ordered_pool(f,G,levels):
    levels=np.asarray(levels)
    mask=f[:,None]>levels
    i,k=np.nonzero(mask[:-1]!=mask[1:])
    ds=f[i+1]-f[i];u=(levels[k]-f[i])/ds
    pos=i+u
    ids=np.argsort(pos)
    return k[ids],pos[ids],np.sign(ds[ids]),(G[i]+u[:,None]*(G[i+1]-G[i]))[ids]

def bottleneck(pool,mode=0,details=False):
    k,pos,w,V=pool
    n=len(k)
    if n==0:return (0.,[],0.) if details else 0.
    assert n%2==0
    m=np.full((n+1,n+1),np.inf)
    choice=np.full((n+1,n+1),-1,dtype=int)
    np.fill_diagonal(m,0.)
    loss=np.full((n,n),np.inf)
    total=0.
    for j in np.unique(k):
        I=np.flatnonzero(k==j)
        total=max(total,float(np.max(w[I]@V[I])))
        short=w[I,None,None]*(V[I,None,:]-V[None,I,:])
        if mode==1:short=short[:,:,:1]
        a=short.max(axis=2)
        a[w[I,None]==w[None,I]]=np.inf
        loss[np.ix_(I,I)]=a
    for i in range(n-2,-1,-1):
        for j in np.flatnonzero(np.isfinite(loss[i,i+1::2]))*2+i+1:
            if not np.isfinite(m[i+1,j]):continue
            q=max(loss[i,j],m[i+1,j]);end=slice(j+1,n+1,2)
            p=np.maximum(q,m[j+1,end]);good=p<m[i,end]
            choice[i,end][good]=j
            m[i,end][good]=p[good]
    val=float(m[0,n]);assert np.isfinite(val)
    if not details:return val
    selected=[]
    stack=[(0,n)]
    while stack:
        i,r=stack.pop()
        if i==r:continue
        j=choice[i,r];assert j>i
        selected.append([float(loss[i,j]),int(k[i]),float(pos[i]),float(pos[j]),(w[i]*(V[j]-V[i])).tolist()])
        stack.extend([(i+1,j),(j+1,r)])
    return val,sorted(selected,reverse=True),total

def matching_objective(X,o,t,tip,cfg):
    f,G=supported_rows(X,o,t,tip)
    groups=cfg['layers']
    return np.array([bottleneck(ordered_pool(f,G,q)) for q in groups])

def matching_report(data,tip,cfg):
    X,E,V,N=np.split(data['spatial'],4,axis=1)
    J=float(data['J']);q=float(data['Jp']);k,m=data['field'].T
    o=k[:,None]*V-m[:,None]*E/J+q*N
    t=J*E-np.cross(o,X)
    f,G=supported_rows(X,o,t,tip)
    rows=[];lvl=np.unique(f)
    for lo,hi in zip(lvl[:-1],lvl[1:]):
        if hi-lo<1e-12:continue
        z=.5*(lo+hi)
        P=ordered_pool(f,G,[z])
        bad,pairs,tot=bottleneck(P,details=True)
        rows.append([bad,tot,z,len(P[0]),pairs[0]])
    pooled=[]
    for vals in cfg['layers']+cfg['holdout']:
        pool=ordered_pool(f,G,vals)
        if not len(pool[0]):continue
        bad,pairs,tot=bottleneck(pool,details=True)
        singles=[bottleneck(ordered_pool(f,G,[u])) for u in vals]
        pooled.append([bad-max(singles),bad,max(singles),tot,len(pool[0]),vals[pairs[0][1]],pairs[0]])
    return dict(tip=float(tip),slabs=len(rows),worst=max(rows),worst_total=max(q[1] for q in rows),
      extra=max([[q[0]-q[1],*q] for q in rows]),hidden=max([q for q in rows if q[1]<1e-10],default=None),
      worst_joint=max(pooled,key=lambda t:t[1],default=None),joint_increase=max(pooled,default=None))

def polar_pair(X,E,V,N,C,q,T):
    R=X.copy();R[:,2]-=T
    d=-R[:,2]
    s=-np.sum(R*N,axis=1)
    v=-C*np.sum(R*E,axis=1)/np.maximum(.001,d)
    U=-(C*V[:,2]+q*d)/np.maximum(.001,s)
    return np.column_stack([v,U+1]),s

def describe(X,E,V,N,C,q,T):
    z,s=polar_pair(X,E,V,N,C,q,T);n=len(z)//4
    v,u=z[:n+1].T
    edge=z[1:]-z[:-1]
    a=z[:-1]
    t=np.clip(-np.sum(a*edge,axis=1)/np.maximum(np.sum(edge**2,axis=1),1e-28),0,1)
    depth=np.linalg.norm(a+t[:,None]*edge,axis=1).min()
    seq=np.r_[z,z[:1]]
    sign=np.unwrap(np.arctan2(seq[:,1],seq[:,0]))
    area=.5*np.dot(v[:-1]+v[1:],np.diff(u))
    return dict(height=float(T),min_support=float(s.min()),wind=float((sign[-1]-sign[0])/(2*pi)),signed_energy=float(area),
        low=float(np.min(v[1:-1])),peak=float(np.max(v)),order=float(u[-1]-u[0]),clearance=float(depth),
        axes=[float(u[0]),float(u[-1])])

def pair_cover(data,T0,T1):
    X,E,V,N=np.split(data['spatial'],4,axis=1)
    C=float(data['J']);q=float(data['Jp'])
    def scaled(T):
        R=X.copy();R[:,2]-=T
        d=-R[:,2]
        s=-np.sum(R*N,axis=1)
        return np.column_stack([-C*np.sum(R*E,axis=1),s-C*V[:,2]-q*d]),min(d.min(),s.min())
    A,_=scaled(0.);B,_=scaled(1.)
    result=dict(rows=[describe(X,E,V,N,C,q,h) for h in np.linspace(T0,T1,3)])
    result['valid']=bool(T1>=T0 and min(scaled(T0)[1],scaled(T1)[1])>0)
    if result['valid']:result['coverage']=cover_height(A,B-A,T0,T1)
    return result

def pair_cost(v,U,cfg):
    w=np.array(cfg["power_levels"])[None,:]
    sig=np.maximum(.012,.09*abs(w))
    h=v[:,None]-w
    # Smooth layer aggregate, using the exact primitive on linear segments
    theta=.5*((h[:-1]+h[1:])/(np.hypot(h[:-1],sig)+np.hypot(h[1:],sig))+w/np.hypot(w,sig))
    levels=theta.T@np.diff(U)
    total=.5*((v[:-1]+v[1:])@np.diff(U))
    return levels,total

class Rolling(tail.Second):
    def apply(self,x,keep=False):
        self.calls+=1
        L=x[0];coef=self.M@x[1:]+self.cfg["dd"]*np.array([1,-7,21,-35,35,-21,7,-1])
        T=self.ts;n=self.n
        packet=self.initial.copy()
        z=np.empty((len(T),n,14))
        code=tail.wave(n,len(T),L,self.J0,self.q0,coef,T,packet,z)
        if code:raise ArithmeticError(('wave',code))
        a=np.arange(8)
        s=L*T
        J=self.J0+s*self.q0+s*s*np.polynomial.polynomial.polyval(T,coef/((1+a)*(2+a)))
        j=self.q0+s*np.polynomial.polynomial.polyval(T,coef/(1+a))
        d2=np.polynomial.polynomial.polyval(T,coef)/J
        W=z[:,:,0]/J[:,None];m=z[:,:,1]/J[:,None]**2
        A=(m*m-d2[:,None])/W
        fc=self.cfg['R']*.5*(abs(A+W)+np.hypot(A-W,2*m))
        X,E,V,N=np.split(z[:,:,2:],4,axis=2)
        axis=np.array(self.cfg['axis'])
        flow=np.sum((X+self.cfg['R']*N)*(-N)*axis,axis=2)
        rad=norm(X)
        omega=J[-1]*(W[-1,:,None]*V[-1]-m[-1,:,None]*E[-1])+j[-1]*N[-1]
        t=J[-1]*E[-1]-np.cross(omega,X[-1])
        K=n//4+1
        vertical=np.column_stack([omega[:K,2],t[:K,2]])
        h=X[-1,:,2].min()
        hor=np.column_stack([t[:K,1]-h*omega[:K,0],-t[:K,0]-h*omega[:K,1]])
        v0=price(np.vstack([vertical,vertical[0]]),self.cfg['vertical'])
        v1=-price(np.vstack([hor,[0.,0.],hor[0]]),self.cfg['horizontal'])

        # Check both real-plane support directions. One charge is on nearest
        # azimuths, one on more remote pairs. No co-rotational closure correction.
        Y=X[-1]+self.cfg['R']*N[-1]
        ids=np.arange(0,n,max(1,n//192))
        d=Y[ids][None,:,:]-Y[ids][:,None,:]
        ref=np.einsum("ik,ijk->ij",N[-1,ids],d)
        dist=np.einsum('ijk,ijk->ij',d,d)
        rolled=(ref+np.eye(len(ids)))/np.maximum(1e-12,dist)
        zn=N[-1,:,2]
        curve=np.hypot(N[-1,:,0],N[-1,:,1])
        ang=np.unwrap(np.arctan2(-N[-1,:,1],-N[-1,:,0]))
        speed=np.diff(np.r_[ang,ang[0]+2*pi])*n/(2*pi)
        cen=norm(Y)
        # These inequalities are charged on the changed rim, and do not
        # certify the unknown cap that would continue this mouth.
        j0=J[-1];q0=j[-1]
        vel=omega[:K]

        def ls(x,scale,eps=.002):
            return scale*positive(np.asarray(x),eps).ravel()/np.sqrt(np.size(x))
        def form(f,g):
            return .5*(f@np.roll(g,-1)-g@np.roll(f,-1))
        h=X[-1,:,2].max()
        tr=t+h*np.column_stack([omega[:,1],-omega[:,0],np.zeros(n)])
        sums=np.array([form(omega[:,i],tr[:,i]) for i in range(3)])
        budget=.5*sums.sum();horizontal=budget-sums[:2]
        area=-form(tr[:,0],tr[:,1]);gap=(1.47-h)*budget-area
        # Cover six consecutive half-quadrants of the F loop. A positive
        # inner product with this carrier along the quarter fixes its degree.
        az=np.linspace(0.,pi/2,K)
        v=vertical-np.array([1.,0.])
        phase=np.interp(az,self.cfg['phase_knots'],np.minimum(6,np.arange(8))*(pi/2))
        rays=np.column_stack([np.cos(phase),np.sin(phase)])
        ray=full_cone(v,rays)
        epsilon=self.cfg["clearance"]
        margin=ls(epsilon-ray,.22,.005)
        d=np.diff(v,axis=0);u=v[:-1]
        alpha=np.clip(-np.sum(d*u,axis=1)/np.maximum(1.e-38,np.sum(d*d,axis=1)),0,1)
        near=np.linalg.norm(u+alpha[:,None]*d,axis=1).min()
        arg=np.unwrap(np.arctan2(v[:,1],v[:,0]))
        six=dict(minimum_ray=float(ray.min()),quarter_turns=float((arg[-1]-arg[0])/pi),
                 nearest=float(near),weakest=float(az[np.argmin(ray)%(len(az)-1)]))
        short=X[-1,K-1]
        tangent=N[-1,K-1,2]/N[-1,K-1,1]
        value=-(q0*np.hypot(1.,tangent)+tangent)
        short_room=(1.467-short[2])*value-2*self.cfg['R']*(value-np.arctan(value))-(j0-short[1])
        debit=ls(.014-short_room,2.6,.003)
        T0=self.cfg["working_tip"]
        samples=layer_charges(X[-1],omega,t,T0,self.cfg)
        # Unsmoothed signs and attainable tip intervals are calculated separately.
        level=ls(.0002-samples,self.cfg['level_weight'],.00025)
        combined=matching_objective(X[-1],omega,t,T0,self.cfg)
        level=np.r_[level,self.cfg['pair_weight']*combined/np.sqrt(len(combined))]
        tip=np.column_stack([t[:,1],-t[:,0]])-T0*omega[:,:2]
        response=price(np.vstack([tip,tip[0]]),self.cfg["pole_kernel"])
        tip_charge=ls(2.91-response,self.cfg['pole_weight'],.018)
        # Use the two components of the polar scalar gradient. N in this solver is inward.
        R0=X[-1,:K].copy();R0[:,2]-=T0
        d0=np.maximum(-R0[:,2],.075)
        sig=-np.sum(R0*N[-1,:K],axis=1)
        al=np.sum(R0*E[-1,:K],axis=1);be=np.sum(R0*V[-1,:K],axis=1)
        first=sig*W[-1,:K]-1+q0*be/j0-al*E[-1,:K,2]/d0
        second=sig*m[-1,:K]-al*(q0/j0+V[-1,:K,2]/d0)
        gr=np.column_stack([first,second])*j0/d0[:,None]
        phase=np.interp(az,self.cfg["peak_angles"],[0.,0.,.5*pi,pi,pi])
        guides=np.column_stack([np.cos(phase),-np.sin(phase)])
        cone=full_cone(gr,guides)
        guide=ls(self.cfg["polar_gap"]-cone,self.cfg["guide_weight"],.006)
        crossings=np.flatnonzero(first[:-1]*first[1:]<0.)
        value=-j0*al/d0
        obs,_=polar_pair(X[-1,:K],E[-1,:K],V[-1,:K],N[-1,:K],j0,q0,T0)
        payment,total=pair_cost(obs[:,0],obs[:,1],self.cfg)
        # Change the sign of the conjugate observable on each actual axial branch.
        L=V[-1,:K,2];nz=-N[-1,:K,2]
        B=sig-j0*L-q0*d0
        zstar=(j0-q0*be)/(j0*np.maximum(sig,.05))
        slope_price=ls(self.cfg['wanted_slope']-q0,2.45,.006)
        ends=ls(np.r_[B[0]+.024,.024-B[-1]],2.65,.007)
        shape=ls(np.r_[zstar[0]+.05-W[-1,0],W[-1,K-1]+.05-zstar[-1]],.22,.006)
        phi=np.interp(az,[0.,.21,.65,1.16,pi/2],pi*np.array([-.5,-.19,0.,.24,.5]))
        target=np.column_stack([np.cos(phi),np.sin(phi)])
        diagcone=full_cone(obs,target)
        prices=self.cfg['energy_weight']*np.r_[ls(.008-payment,.48,.009),ls(.012-total,.84,.005),ls(.018-diagcone,.82,.012)]
        priced=np.r_[guide,ls(.105-sig,3.2,.009),prices,ends,shape,slope_price]
        tip_charge=np.r_[priced,tip_charge]
        moment=np.r_[gap-self.cfg["debit"]*horizontal.sum(),horizontal,budget,area,gap]
        residual=np.hstack([level,tip_charge,debit,margin,ls(.006-moment,self.cfg['height_weight'],.015),ls(fc-.963,36.),ls(rad-1.461,100.),ls(.025-flow,8.),
            ls(.023-rolled,8.),ls(.016-zn,10.),ls(.035-speed,3.),
            ls(cen-1.165,18.),ls(.075-W,6.),
            ls(.002-v0,1.7,.003),ls(.002-v1,1.7,.003),
            self.cfg["shape_weight"]*np.diff(x[1:]),
            self.cfg["length_weight"]*(L-self.cfg['depth']),
            self.cfg["slope_weight"]*(q0-self.cfg['rate'])])
        if keep:
            diag=dict(axes=B[[0,-1]].tolist(),critical_curvature=zstar[[0,-1]].tolist(),min_current=float(payment.min()),energy=float(total),minimum_cone=float(diagcone.min()),entry_price=describe(X[-1],E[-1],V[-1],N[-1],j0,q0,T0),paired=float(np.max(combined)),polar_min=float(cone.min()),gradient_turn=float((np.unwrap(np.arctan2(second,first))[-1]-np.arctan2(second[0],first[0]))/pi),peak=float(az[np.argmax(value)]),critical_speeds=gr[crossings[:12],1].tolist(),least=samples.min(axis=0).tolist(),pole_res=response.tolist(),short_room=float(short_room),six=six,moment=moment.tolist(),control=x.tolist(),focus=float(fc.max()),peak_radius=float(rad.max()),
                flow=float(flow.min()),turn=float(speed.min()),latitude=float(zn.min()),maximum_center=float(cen.max()),
                min_k=float(W.min()),exposure=float(rolled.min()),v0=v0.tolist(),v1=v1.tolist(),
                J=float(j0),q=float(q0),rms=float(norm(residual)),steps=self.calls)
            fields=dict(field=z[-1,:,:2],spatial=z[-1,:,2:],s=L,angle=np.arange(n)*2*pi/n,
                    J=j0,Jp=q0,control=x,values=z)
            return diag,fields
        return residual

class WaistControl:
    def __init__(self,cfg,n):
        self.cfg=cfg;self.n=n
        self.base=front.Waist(cfg)
        self.arc=front.Arc(self.base,np.linspace(0.,pi/2,n//4+1))
        theta=np.arange(n)*2*pi/n
        u=np.arange(n)%(n//2)
        self.q=np.minimum(u,n//2-u)
        self.sign=np.sign(np.column_stack([np.cos(theta),np.sin(theta)])+1e-14)
        self.t=np.linspace(.016,2,41)
        self.calls=0
    def terms(self,x,record=False):
        self.calls+=1
        cfg=self.cfg;R=cfg["R"];n=self.n
        e=x[:2];beta=x[2:16];delta=x[16:-7];post=x[-7:]
        _,_,_,_,geom=self.arc.curve(np.r_[delta,1.])
        rx,ry=geom['intercepts'];C=cfg['mark']/(rx-ry)
        if not .80<C<1.15:raise ArithmeticError("waist diameter")
        c,_,Y,_,meta=self.arc.curve(np.r_[delta,C])
        weak=meta['weak_curvature']
        if weak<=0 or meta['min_k']<.03:raise ArithmeticError("waist loses convexity")
        W=np.zeros((n,14))
        W[:,2:4]=Y[0,self.q]*self.sign;W[:,4]=cfg['halfdepth']
        W[:,5:7]=Y[1,self.q]*self.sign[:,::-1]/C
        W[:,10]=1.
        W[:,11:]=np.cross(W[:,8:11],W[:,5:8])
        W[:,0]=np.einsum('ij,ij->i',Y[2,self.q]*self.sign,W[:,11:13])/c
        init=W.copy()
        W=np.ascontiguousarray(W)
        def cell(inc,J0,q0,e,beta):
            time=np.linspace(.01,1.,27)
            coeff=tail.power()@beta[1:7]+beta[0]*np.array([1,-7,21,-35,35,-21,7,-1])
            coeff[7]+=beta[-1]
            wave=np.empty((len(time),n,14))
            status=tail.wave(n,len(time),e,J0,q0,coeff,time,inc.copy(),wave)
            if status:raise ArithmeticError('leading wave')
            t=e*time;ix=np.arange(8)
            dd=np.polynomial.polynomial.polyval(time,coeff)
            j=q0+t*np.polynomial.polynomial.polyval(time,coeff/(1+ix))
            J=J0+t*q0+t**2*np.polynomial.polynomial.polyval(time,coeff/((1+ix)*(2+ix)))
            return wave,t,J,j,dd
        c1=cell(W,C,0.,e[0],np.r_[0.,beta[:7]])
        c2=cell(c1[0][-1],c1[2][-1],c1[3][-1],e[1],beta[6:])
        c2[1][:]+=e[0]
        z,t,J,q,dd=[np.concatenate(pair,axis=0) for pair in zip(c1,c2)]
        k=beta[-1]
        b=z[:,:,1]/J[:,None]**2;v=z[:,:,0]/J[:,None]
        a=(b*b-(dd/J)[:,None])/v
        fm=R*(abs(a+v)+np.hypot(a-v,2*b))*.5
        X=z[:,:,2:5];N=z[:,:,11:14]
        flow=np.sum(-N*np.array(cfg['axis'])*(X+R*N),axis=2)
        cut=dict(J=J[-1],Jp=q[-1],field=z[-1,:,:2],spatial=z[-1,:,2:])
        obj=Rolling(dict(cfg,dd=k),cut,n)
        # Working grid is recomputed at every trial; the second stage
        # uses the exact incoming acceleration, with the last control zero.
        f=obj.apply(post)
        f[1]*=1.
        turn=np.r_[weak,weak+delta/C]
        phase0=np.interp(np.linspace(0.,pi/2,n//4+1),cfg['phase_knots'],np.minimum(6,np.arange(8))*pi/2)
        cos0=np.cos(phase0)
        opening=cos0*(init[:n//4+1,0]-1.)
        wave_price=budget(.2*cos0**2-opening,.08,.012)
        g=np.hstack([wave_price,budget(fm-.963,53.),budget(sq(X)-1.459,150.),
            budget(.023-flow,12.),budget(turn-3.291,32.),budget(.078-turn,25.),
            budget(.063-v,5.),.0015*np.diff(delta),.001*(post[1:]-k),.003*np.diff(beta)])
        travel,rate_ratio=clock(C,weak,np.r_[e,post[0]],[np.r_[0.,beta[:7]],beta[6:],np.r_[k,post[1:],0.]])
        clock_cost=budget(cfg["distance"]-travel,.41,.004)
        g=np.r_[g,clock_cost,budget(rate_ratio-1.6,.014,.005)]
        if not np.isfinite(f).all():raise ArithmeticError("post")
        if not record:return np.r_[f,g]
        phase,ar=obj.apply(post,True)
        # Exact starting value from planar quadrature of c^2 p - c.
        kw=init[:,0]/C
        pp=-np.einsum('ij,ij->i',init[:,2:5],init[:,11:14])
        cost=pi*C*C*(C*np.mean(kw*kw*pp)-1.)
        ar.update(lead=z,initial=init,lead_times=t,waist_delta=delta,
                 cell=e,accelerations=beta,C=C,all_controls=x,leading_J=J,leading_j=q)
        phase.update(clock=float(travel),rate_ratio=float(rate_ratio),initial_crossings=int(np.sum(np.diff(np.signbit(init[:n//4+1,0]-1.)))),waist=meta,C=C,profile=x.tolist(),first_focal=float(fm.max()),
                    Kp=float(k),first_radius=float(sq(X).max()),first_flow=float(flow.min()),
                    initial_gap=float(-cost),total=float(sq(np.r_[f,g])),steps=self.calls)
        return phase,ar
    def solve(self,x,count):
        f=self.terms(x);par=x.copy()
        def apply(q):
            try:return self.terms(q)
            except (ArithmeticError,ValueError):return np.full_like(f,1.)
        lo=np.r_[.056,.054,np.full(14,.0001),np.full(len(x)-23,-.64),.00003,np.full(6,.0005)]
        hi=np.r_[.176,.183,np.full(14,1.9),np.full(len(x)-23,4.35),.154,np.full(6,2.3)]
        lc=least_squares(apply,par,bounds=(lo,hi),diff_step=1.0e-5,
                          ftol=1.e-8,max_nfev=count,x_scale='jac')
        return lc.x
class BothGrids:
    def __init__(self,cfg,coarse,fine):
        self.a=WaistControl(cfg,coarse)
        self.b=WaistControl(cfg,fine)
    def terms(self,x):
        return np.r_[self.a.terms(x)*.63,self.b.terms(x)]
    def solve(self,x,count):
        f=self.terms(x)
        def fun(y):
            try:return self.terms(y)
            except (ArithmeticError,ValueError):return np.full_like(f,1.)
        lo=np.r_[.041,.044,np.full(14,.00003),np.full(len(x)-23,-.64),.000018,np.full(6,.0001)]
        hi=np.r_[.279,.265,np.full(14,2.1),np.full(len(x)-23,4.35),.154,np.full(6,2.45)]
        sol=least_squares(fun,x,bounds=(lo,hi),diff_step=8e-6,
              ftol=2.e-8,max_nfev=count,x_scale='jac')
        return sol.x

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg["input"]);assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    p=np.load(f,allow_pickle=False)
    from scipy.interpolate import BSpline
    raw=p['all_controls']
    e,mu=raw[:2];turn=raw[2:-7]
    knots=np.array(cfg['turn_knots'])
    s=BSpline(np.r_[[0.]*3,knots,[knots[-1]]*3],np.r_[turn[0],turn,0.,0.,0.],3)
    k=(1-s.integrate(0.,knots[-1])/(pi/2))*mu
    # Exact degree elevation of 1 - (1-u)^3 to Bernstein order seven.
    j=np.arange(1.,8.)
    beta=k*(1.-(7-j)*(6-j)*(5-j)/(7*6*5))
    for h in cfg['extra_knots']:
        s=s.insert_knot(h)
    x=np.r_[e,e,beta,np.full(7,k),s.c[1:-3],raw[-7:]]
    print('START_PRICE',json.dumps(pair_cover(p,1.12,1.475)),flush=True)
    cfg['turn_knots']=sorted(cfg['turn_knots']+cfg['extra_knots'])
    cfg['turn_guess']=x[16:-7].tolist()
    tail.compile_wave()
    report=[]
    for n,niter,eps,weight,pair,flux,slope in cfg["schedule"]:
        cfg.update(wanted_slope=slope,clearance=eps,height_weight=weight,pair_weight=pair,energy_weight=flux)
        obj=WaistControl(cfg,n)
        before=obj.terms(x,True)[0]
        print("CONTROL_START",n,json.dumps(before),flush=True)
        if niter:x=BothGrids(cfg,n//2,n).solve(x,niter)
        diag,data=obj.terms(x,True)
        m,d=data['field'].T;J=data['J'];jp=data['Jp']
        info=checks.mirror(*np.split(data['spatial'],4,axis=1),J,jp,m/J,d/J**2,cfg['R'],1.47)
        v=on_mouth(data,1,1.475)
        print('FIRST_JET',json.dumps(pair_cover(data,max(float(data['spatial'][:,2].max())+.0002,v['top']),1.475)),flush=True)
        print('ALL_LEVELS',json.dumps(v),flush=True)
        print('PAIRED',json.dumps(matching_report(data,v["top"],cfg)),flush=True)
        if v["top"]<1.475:print('TIP_WINDOWS',json.dumps(tip_intervals(*np.split(data['spatial'],4,axis=1),J,jp,m/J,d/J**2,v["top"],1.475)),flush=True)
        print('FULL_CHECK',n,json.dumps(info),flush=True)
        fn=dest/f'axial-interchange-{n}.npz'
        np.savez_compressed(fn,**data)
        entry=dict(n=n,diagnostics=diag,sha=hashlib.sha256(fn.read_bytes()).hexdigest())
        report.append(entry);(dest/'real-control.json').write_text(json.dumps(report,indent=2))
        print('WAIST_CONTROL',json.dumps(entry),flush=True)
if __name__=='__main__':main()
