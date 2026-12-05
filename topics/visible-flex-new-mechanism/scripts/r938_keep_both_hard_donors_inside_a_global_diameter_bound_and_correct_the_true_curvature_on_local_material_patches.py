"""Keep a complete rigid-section carrier within a ball and change localized true principal-curvature jets."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from flint import arb
import r938_bend_rigid_horizontal_sections_by_an_integrated_rational_heading_and_fit_the_actual_vertical_metric_factor as beam
import r938_test_both_true_conormals_at_every_registered_early_wide_rim_mark_with_a_penalized_annular_distance as endpoint
import r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric as shape

def reheight(raw,speed,options,oldpole,height):
    test=beam.Beam(raw,speed,options);other=beam.Beam(raw,np.asarray(speed)+1.,options)
    initial=test.hard(oldpole,oldpole)[0][2];slope=other.translation[2]-test.translation[2]
    if slope<=.01:raise ValueError('Positive vertical displacement slope required')
    return beam.Beam(raw,np.asarray(speed)+(height-initial)/slope,options)

class Shell:
    def __init__(self,center,identity,limit,power):
        self.center=np.asarray(center);self.inner=float(identity);self.limit=float(limit);self.k=power
        if self.inner>=self.limit or power<2:raise ValueError('A positive C2 transition width is required')

    def field(self,world):
        # The same global scalar map is evaluated with its actual spatial derivatives.
        v=world.copy();v[0]-=self.center
        r=np.linalg.norm(v[0],axis=-1);rad=np.maximum(r,1e-12)
        t=np.maximum((r-self.inner)/(self.limit-self.inner),0.);q=1+t**self.k
        f=np.where(t>0,self.inner+(r-self.inner)*q**(-1./self.k),r)
        fp=q**(-1.-1./self.k);fpp=-(self.k+1)*t**(self.k-1)*q**(-2.-1./self.k)/(self.limit-self.inner)
        k=np.where(t>0,f/rad,1.);kp=(fp-k)/rad;kpp=(fpp-2*kp)/rad
        ri=[r]+[np.sum(v[0]*v[i],axis=-1)/rad for i in (1,2)]
        res=[self.center+k[...,None]*v[0]]
        for i in (1,2):res.append(k[...,None]*v[i]+(kp*ri[i])[...,None]*v[0])
        for i,j,n in ((1,1,3),(1,2,4),(2,2,5)):
            rij=(np.sum(v[0]*v[n]+v[i]*v[j],axis=-1)-ri[i]*ri[j])/rad
            res.append(k[...,None]*v[n]+(kp*ri[i])[...,None]*v[j]+(kp*ri[j])[...,None]*v[i]+
                       (kpp*ri[i]*ri[j]+kp*rij)[...,None]*v[0])
        return np.stack(res)

def hard_upper(rod,cap,shift,oldpose,shell,maxdepth):
    a=endpoint.a;R,tr=rod.strict_rigid();center=list(map(lambda x:a(float(x)),shell.center))
    R=[[a(v) for v in row] for row in R];tr=[a(v) for v in tr]
    size=a(float(cap[0]));cut=Q(float(cap[2]));limit=a(float(shell.inner));maxval=arb(0)
    pending=[(i,j,0) for i in range(6) for j in range(16)];leaves=0
    while pending:
        i,j,k=pending.pop();nu=6*2**k;nv=16*2**k
        theta=cut*Q(2*i+1,2*nu);u=(2*j+1)*arb.pi()/nv
        c=list(cap);c[2]=theta
        x=endpoint.cap_box(u,c,shift,oldpose)[0]
        y=[endpoint.dot(row,x)+z-p for row,z,p in zip(R,tr,center)]
        side=size*a(cut)/(2*nu)+size*a(cut*Q(i+1,nu)).sin()*arb.pi()/nv
        upper=(endpoint.norm(y)+side).upper()
        if upper<limit:
            maxval=max(maxval,upper);leaves+=1
        elif k<maxdepth:
            pending.extend((2*i+p,2*j+s,k+1) for p in (0,1) for s in (0,1))
        else:return dict(strict=False,radius_upper=str(upper),undecided=[i,j,k],leaves=leaves)
    return dict(strict=True,radius_upper=str(maxval),leaves=leaves)

def charts(grids,coords,options,L):
    data=[shape.curvature(w) for w in grids];regions=[]
    for g,(s,u) in zip(data,coords):
        X,N,P,K,V=g
        mean=float(np.abs(K).max());ids=np.argsort(-np.abs(K).max(axis=1))
        ss=np.broadcast_to(s,grids[0][0,...,0].shape) if np.ndim(s)==0 else s
        ss=np.asarray(ss).ravel();uu=np.asarray(u).ravel()
        count=0
        for i in ids:
            if min(ss[i],L-ss[i])<options['hard_lock']*2 or np.max(abs(K[i]))<options['bend_floor']:continue
            ws=min(options['radial_patch'],.70*min(ss[i]-options['hard_lock'],L-ss[i]-options['hard_lock']))
            wu=options['angle_patch']
            if any(abs(ss[i]-a[0])<.58*min(ws,a[2]) and abs(np.angle(np.exp(1j*(uu[i]-a[1]))))<.55*wu for a in regions):
                continue
            k=int(np.argmax(abs(K[i])));ray=V[i,:,k];cov=P[i]@(ray@P[i])
            regions.append((ss[i],uu[i],ws,wu,cov,N[i].copy(),float(K[i,k])))
            count+=1
            if count>=options['patches_per_grid']:break
    return data,regions

def column(region,s,u):
    s0,u0,ws,wu,cv,n,_=region
    t=s-s0;d=u-u0;sn=np.sin(d);cs=np.cos(d)
    r=np.maximum(1-(t/ws)**2-2*(1-cs)/wu**2,0.)
    rs=-2*t/ws**2;ru=-2*sn/wu**2
    w=r**4;w1=4*r**3;w2=12*r*r
    chi=[w,w1*rs,w1*ru,w2*rs**2-2*w1/ws**2,w2*rs*ru,w2*ru**2-2*w1*cs/wu**2]
    p=cv[0]*t+cv[1]*sn;dp=(cv[0],cv[1]*cs)
    q=[p*p/2,p*dp[0],p*dp[1],dp[0]**2,dp[0]*dp[1],dp[1]**2-p*cv[1]*sn]
    out=[q[0]*w,q[1]*w+q[0]*chi[1],q[2]*w+q[0]*chi[2]]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out.append(q[k]*w+q[i]*chi[j]+q[j]*chi[i]+q[0]*chi[k])
    return np.stack(out)[...,None]*n

def change(world,s,u,regions,values):
    out=world.copy()
    for r,v in zip(regions,values):
        if v:out+=v*column(r,s,u)
    return out

def peak_info(w,s,u):
    C,N,P,K,V=shape.curvature(w);i,k=np.unravel_index(abs(K).argmax(),K.shape)
    return dict(curvature=float(K[i,k]),position=C[0,i].tolist(),s=float(s.ravel()[i]),u=float(u.ravel()[i]),
                ray=V[i,:,k].tolist())

def fit(grids,coords,L,options,room):
    data,regions=charts(grids,coords,options,L)
    if not regions:return [],np.array([]),dict(status='no movable curvature peak',position_budget=0.)
    n=len(regions);design=[];base=[]
    for g,(s,u) in zip(data,coords):
        vals=g[3].ravel();ix=np.argsort(-abs(vals))[:options['active']]
        F=np.stack([shape.dcurv(g,column(reg,s,u)).ravel()[ix] for reg in regions],axis=1)
        design.append(F);base.append(vals[ix])
    A=np.vstack(design);v=np.concatenate(base)
    prices=np.array([.5*(4**4/5**5)*((ws*cv[0])**2+(wu*cv[1])**2) for _,_,ws,wu,cv,_,_ in regions])
    # Split signed amplitudes and bound the sum of global position suprema.
    M=np.c_[A,-A,-np.ones(len(v))];Qm=np.c_[-A,A,-np.ones(len(v))]
    rows=np.vstack((M,Qm,np.r_[prices,prices,0.]))
    rhs=np.r_[-v,v,room]
    J=np.r_[.02*prices,.02*prices,1.]
    ans=linprog(J,A_ub=csr_matrix(rows),b_ub=rhs,bounds=[(0,options['amplitude'])]*(2*n)+[(0,None)],method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    co=ans.x[:n]-ans.x[n:2*n];cost=prices@abs(co)
    # A least-squares tie-break moves secondary extrema when an immobile rim attains the global maximum.
    from scipy.optimize import lsq_linear
    w=np.maximum(abs(v)-options['bend_floor'],.1)
    reg=np.diag(.13+np.linalg.norm(A,axis=0)*.035)
    trial=lsq_linear(np.vstack((w[:,None]*A,reg)),np.r_[-w*np.sign(v)*np.maximum(abs(v)-options['bend_floor'],0.),np.zeros(n)],
          bounds=(-options['amplitude'],options['amplitude'])).x
    score=lambda p: np.max(abs(v+A@p))+.075*np.linalg.norm(np.maximum(abs(v+A@p)-options['bend_floor'],0.))/np.sqrt(len(v))
    trial*=min(1.,room/max(prices@abs(trial),1e-30))
    if score(trial)<score(co):co=trial;cost=prices@abs(co)
    return regions,co,dict(status='solved',columns=n,max_base=float(abs(v).max()),predicted_peak=float(abs(v+A@co).max()),
        position_budget=float(cost),hard_lock=options['hard_lock'],room=float(room),active_values=len(v))
