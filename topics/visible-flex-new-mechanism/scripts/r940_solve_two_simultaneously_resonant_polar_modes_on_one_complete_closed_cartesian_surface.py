"""A regular spherical polar disk, four mixed-curvature meridian intervals and two independently set exit harmonics."""
import json
import os
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.optimize import root,least_squares
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import core
import oblate as ob

OUT=core.OUT
SHAPES={
 'wide': (.5139767658443591,[.6492691641582743,.8429680419044339,1.9552221740430862,.39846378950113975],
          [.9765417307163322,.4535390141035296,1.7702146519500672]),
 'short': (.24028527686154358,[.553817111709629,.38208622415655585,.5522142219633525,.1453401374336963],
           [1.448990417355375,.6919440299907004,1.7938334406436887])}
PHI,LENS,INITIAL=SHAPES[os.environ.get('DOUBLE_SHAPE','short')]
EDGE=np.r_[0.,PHI,PHI+np.cumsum(LENS)]
S=EDGE[-1]
core.HALF=ob.MERIDIAN=PHI
ob.HEIGHT=1.
ANGLES=np.array(INITIAL)[[0,2]]
GL,GW=np.polynomial.legendre.leggauss(18)


def alpha(i,t,angles):
    sequence=[PHI,angles[0],INITIAL[1],angles[1],np.pi/2]
    a,b=sequence[i:i+2]
    z=t*t*(3-2*t)
    slope=1. if i==0 else 0.
    value=a+(b-a)*z+LENS[i]*slope*t*(1-t)**2
    grad=(b-a)*6*t*(1-t)/LENS[i]+slope*(1-t)*(1-3*t)
    return value,grad


@lru_cache(maxsize=12)
def corner_P(angles):
    out=[np.sin(PHI)]
    for i,L in enumerate(LENS):
        al,_=alpha(i,(1+GL)/2,angles)
        out.append(out[-1]+L/2*(np.cos(al)@GW))
    return out


def geometry(s,angles):
    s=np.array(s)
    P,p,d,ps=np.sin(s),np.cos(s),np.sin(s),-np.sin(s)
    saved=corner_P(tuple(angles))
    for i,L in enumerate(LENS):
        use=(s>=EDGE[i+1])&(s<=EDGE[i+2]+1e-13)
        if not np.any(use):continue
        t=(s[use]-EDGE[i+1])/L
        al,aa=alpha(i,t,angles)
        p[use]=np.cos(al);d[use]=np.sin(al);ps[use]=-d[use]*aa
        aq,_=alpha(i,t[:,None]*(1+GL)/2,angles)
        P[use]=saved[i]+L*t*(np.cos(aq)@GW)/2
    return P,p,ps,d


def profile(s,unused):
    return geometry(s,ANGLES)


def envelope(s,unused):
    P,p,ps,d=geometry(s,ANGLES)
    radius=corner_P(tuple(ANGLES))[-1]
    return 1-s/radius,np.full(len(s),-1/radius),-d*d/(1+p)-(s*p-P)/radius


ob.profile=core.profile=profile
ob.polar_envelope=envelope


def linear(angles,stations=None):
    # Solve each of the five smooth intervals separately, retaining both angular sectors.
    y=None;parts=[]
    for i,(a,b) in enumerate(zip(EDGE[:-1],EDGE[1:])):
        start=max(a,1e-4)
        if y is None:y=np.array([-start**2/2,1.,-start**4/4,start**2])
        def dynamics(s,y):
            if s<=PHI:
                P,p,d,ps=np.sin(s),np.cos(s),np.sin(s),-np.sin(s)
            else:
                P,p,ps,d=(z[0] for z in geometry(np.array([s]),angles))
            ans=[]
            for m,h,w in [(2,y[0],y[1]),(4,y[2],y[3])]:
                ans.extend([ps*w,((P*ps-d*d)*(p*w-h)-m*m*h)/(P*d*d)])
            return ans
        so=solve_ivp(dynamics,(start,b),y,method='DOP853',rtol=4e-10,atol=2e-14,
                     max_step=(b-start)/9,dense_output=True)
        if not so.success:raise ValueError(so.message)
        y=so.y[:,-1];parts.append(so.sol)
    if stations is None:return np.array([y[0],y[2]/100])
    out=np.zeros((len(stations),4))
    for i,(a,b) in enumerate(zip(EDGE[:-1],EDGE[1:])):
        ii=(stations>=a)&(stations<=b+1e-13)
        out[ii]=parts[i](np.maximum(stations[ii],1e-4)).T
    return out


class Model(ob.Model):
    def __init__(self,blocks,nm):
        self.blocks=blocks;nc=blocks[0];nb=sum(blocks[1:])
        super().__init__(nc,nb,nm)
        self.grid=np.concatenate([a+(np.arange(3*k)+.5)*(b-a)/(3*k)
                       for a,b,k in zip(EDGE[:-1],EDGE[1:],blocks)])
        self.ns=len(self.grid)
        knots=np.r_[np.zeros(3),np.concatenate([np.linspace(a,b,k+1)[:-1]
                          for a,b,k in zip(EDGE[:-1],EDGE[1:],blocks)]),S,np.full(3,S)]
        self.spline=BSpline(knots,np.eye(len(knots)-4)[:,1:],3,axis=0)
        self.bounds=np.unique(knots)
        self.pivot=None
        self.design=self.spline(self.grid)

    @lru_cache(maxsize=10)
    def info(self,angles):
        b=self.bounds
        y=(b[:-1,None]+b[1:,None])/2+np.diff(b)[:,None]*GL/2
        ps=geometry(y.ravel(),angles)[2].reshape(y.shape)
        full=np.einsum('ijd,ij,j,i->id',self.spline(y),ps,GW,np.diff(b)/2)
        prefix=np.vstack([np.zeros(full.shape[1]),np.cumsum(full,axis=0)])
        last=prefix[-1]
        # Eliminate a coefficient with a well-conditioned full moment. The
        # final material warp remains free even when p'(S) vanishes.
        if self.pivot is None:self.pivot=int(np.argmax(abs(last)))
        pivot=self.pivot
        keep=np.arange(len(last))!=pivot
        M=np.zeros((len(last),len(last)-1));M[keep]=np.eye(len(last)-1)
        M[pivot]=-last[keep]/last[pivot]
        return M,prefix

    def matrices(self,s,unused):
        a=tuple(ANGLES);M,pre=self.info(a)
        ix=np.clip(np.searchsorted(self.bounds,s,side='right')-1,0,len(self.bounds)-2)
        l=self.bounds[ix];delta=s-l
        y=l[:,None]+delta[:,None]*(1+GL)/2
        ps=geometry(y.ravel(),a)[2].reshape(y.shape)
        part=np.einsum('ijd,ij,j,i->id',self.spline(y),ps,GW,delta/2)
        return self.spline(s)@M,self.spline(s,nu=1)@M,(pre[ix]+part)@M

    @lru_cache(maxsize=10)
    def saved_work(self,ang):
        return self.matrices(self.grid,0.),geometry(self.grid,ang),self.matrices(np.array([S]),0.)[0][0]

    def working(self,L):
        return self.saved_work(tuple(ANGLES))

    def envelope_work(self,L):
        return [v[:,None] for v in envelope(self.grid,L)]


class Residual(ob.Residual):
    def __init__(self,m,goal):
        super().__init__(m);self.goal=goal

    def calc(self,x,der=False):
        global ANGLES
        ANGLES=x[-2:].copy()
        q=np.r_[x[:-2],0.]
        base=super().calc(q,der)
        B=self.m.working(0.)[2]
        if der:
            J=np.zeros((2,self.m.size))
            for i in range(2):J[i,i*self.m.nbvar:(i+1)*self.m.nbvar]=5*B
            return np.vstack([base,J])
        v=self.m.v;E=envelope(np.array([S]),0.)[0][0]
        pole=ob.pole_angle(v,x[-3])[0]
        z=x[:-3].reshape(self.m.nm,-1)@B+E*2/self.m.nu*(self.m.sn.T@pole)
        return np.r_[base,5*(z[:2]-self.goal)]

    def J(self,x):
        cols=[self.calc(x,True)]
        for i in [-3,-2,-1]:
            lo=x.copy();hi=x.copy();lo[i]-=2e-7;hi[i]+=2e-7
            cols.append((self.calc(hi)-self.calc(lo))/(4e-7))
        return np.column_stack(cols)


def guess(m,angles,goal):
    global ANGLES
    ANGLES=angles.copy()
    s=np.linspace(.000001,S,450)
    curves=linear(angles,s)[:,[1,3]]
    desired=curves*(goal/curves[-1])
    pole=goal[0]/curves[-1,0]
    v=m.v
    co=m.sn.T@ob.pole_angle(v,pole)[0]*2/m.nu
    need=-envelope(s,0.)[0][:,None]*co
    need[:,:2]+=desired
    c=np.linalg.lstsq(m.matrices(s,0.)[0],need,rcond=None)[0].T
    return np.r_[c.ravel(),pole,angles]


def transfer(m,x,plus):
    global ANGLES
    ANGLES=x[-2:].copy()
    s=np.linspace(.00001,S,430)
    v=m.matrices(s,0.)[0]@x[:-3].reshape(m.nm,-1).T
    c=np.zeros((plus.nm,plus.nbvar))
    c[:m.nm]=np.linalg.lstsq(plus.matrices(s,0.)[0],v,rcond=None)[0].T
    return np.r_[c.ravel(),x[-3:]]


def simpson_piecewise(val,s):
    from scipy.integrate import cumulative_simpson
    out=np.zeros_like(val)
    for a,b in zip(EDGE[:-1],EDGE[1:]):
        ix=np.where((s>=a-1e-12)&(s<=b+1e-12))[0]
        out[ix]=out[ix[0]]+cumulative_simpson(val[ix],x=s[ix],axis=0,initial=0)
    return out


def physical(m,x,label,hold=False,keep=False):
    global ANGLES
    ANGLES=x[-2:].copy()
    n=104 if hold else 56
    s=np.r_[np.concatenate([np.linspace(a,b,n+1)[:-1] for a,b in zip(EDGE[:-1],EDGE[1:])]),S]
    u=np.linspace(0,2*np.pi,320 if hold else 192,endpoint=False)
    E,Ess,Esu,D,N,a,rr=m.fields(x[:-2],0.,s,u)
    X=simpson_piecewise(E,s);Xu=simpson_piecewise(Esu,s)
    mid=X[-1,:,2];z=float(mid.mean())
    e=mid-z
    eu=core.periodic_derivative(e[None,:,None],1)[0,:,0]
    t=np.clip((s/S-.3)/.55,0,1)
    K=t**3*(10-15*t+6*t*t);K1=30*t*t*(1-t)**2/(.55*S)
    K2=60*t*(1-t)*(1-2*t)/(.55*S)**2
    X[:,:,2]-=z+K[:,None]*e
    Xu[:,:,2]-=K[:,None]*eu
    E[:,:,2]-=K1[:,None]*e
    Ess[:,:,2]-=K2[:,None]*e
    Esu[:,:,2]-=K1[:,None]*eu
    Xuu=core.periodic_derivative(Xu,1)
    P=geometry(s,ANGLES)[0]
    ir=np.where(P>0,1/np.maximum(P,1e-15),1.)[:,None,None]
    V=Xu*ir
    cross=np.cross(E,V);ar=np.linalg.norm(cross,axis=-1)
    nrm=cross/np.maximum(ar[:,:,None],1e-20)
    dot=lambda a,b:np.einsum('suj,suj->su',a,b)
    g0,g1,g2=dot(E,E),dot(E,V),dot(V,V)
    gram=(np.abs(g0+g2-2)+np.hypot(g0-g2,2*g1))/2
    b0,b1,b2=dot(Ess,nrm),dot(Esu*ir,nrm),dot(Xuu*ir**2,nrm)
    det=np.maximum(g0*g2-g1*g1,1e-18)
    tr=(g0*b2+g2*b0-2*g1*b1)/det
    kg=(b0*b2-b1*b1)/det
    kap=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kg)))/2
    half=X[::3,::3].reshape(-1,3);whole=np.vstack([half,half*[1,1,-1]])
    diam=float(pdist(whole[ConvexHull(whole).vertices]).max())
    rim=X[-1]
    delta=abs(np.ptp(rim[:,0])-np.ptp(rim[:,1]))/2
    i,j=np.unravel_index(np.argmax(kap[1:]),kap[1:].shape)
    row=dict(case=label,angles=list(ANGLES),pole=float(x[-3]),G=float(gram[1:].max()),
             curvature=float(max(kap[i+1,j],np.exp(abs(x[-3])))),D=diam,
             support=float(dot(X,nrm)[1:].min()),marked=float(delta),
             marked_over_D=float(delta/diam),worst_kappa_s_u=[float(s[i+1]),float(u[j])],
             min_jac=float(a.min()),torsion=float(abs(D[1:]).max()),
             mid_before_correction=float(abs(e).max()),flat_mid_radius=float(P[-1]))
    row['focal']=row['curvature']*diam
    if keep:
        np.savez_compressed(OUT/(label+'.npz'),s=s,u=u,upper_six=np.stack([X,E,Xu,Ess,Esu,Xuu],axis=2),
                            actual_normal=nrm,metric=np.stack([g0,g1,g2],axis=-1),actual_curvature=kap,
                            canonical_normal=N,angular_jac=a,raw_torsion=D,controls=x,
                            profile_lengths=LENS,profile_angles=ANGLES,cap_angle=PHI,reflection=[1,1,-1])
    return row


def main():
    global ANGLES
    zz=root(lambda a:linear(a),ANGLES,tol=1e-9)
    if np.max(abs(zz.fun))>3e-8:raise ValueError('double eigenvalue shooting failed')
    ang=zz.x
    grad=np.column_stack([(linear(ang+2e-6*np.eye(2)[i])-linear(ang-2e-6*np.eye(2)[i]))/(4e-6) for i in range(2)])
    print('DOUBLE_EIGEN',ang.tolist(),zz.fun.tolist(),grad.tolist(),np.linalg.det(grad),flush=True)
    rows=[];bank={}
    def record(row,m,x):
        rows.append(row)
        bank[row['case']]=x;bank[row['case']+'-basis']=np.array(m.blocks+[m.nm])
        (OUT/'double-summary.json').write_text(json.dumps(rows,indent=2))
        np.savez_compressed(OUT/'all-physical-branch-controls.npz',**bank)
        print('DOUBLE_BODY '+json.dumps(row),flush=True)
    configs=[([8,10,9,17,8],7),([13,15,14,23,12],9),([16,20,18,31,15],11)]
    m=Model(*configs[0])
    cur=None;prev=None;r=ob.Residual(m);lev=0
    for A in [.002,.006,.012,.020,.032,.047,.065,.087,.112,.145,.185,.23,.285,.35,.425,.50,.59,.67]:
        goal=np.array([A,.17*A])
        if cur is None:pred=guess(m,ang,goal)
        elif prev is None:pred=cur.copy()
        else:pred=cur+(cur-prev)*min(2,(A-last)/(last-before))
        while True:
            r=Residual(m,goal)
            lo=np.r_[np.full(m.size,-np.inf),-.95,.34,1.10]
            hi=np.r_[np.full(m.size,np.inf),.95,2.32,2.45]
            sol=least_squares(r.calc,np.clip(pred,lo+1e-10,hi-1e-10),jac=r.J,x_scale='jac',
                              bounds=(lo,hi),ftol=6e-13,xtol=6e-13,gtol=2e-12,max_nfev=34)
            x=sol.x;tag='mixed-%04d-level-%d'%(round(1000*A),lev)
            try:row=physical(m,x,tag)
            except ValueError as e:
                record(dict(case=tag,error=str(e),goal=list(goal)),m,x)
                return
            row.update(goal=list(goal),cost=float(sol.cost),nfev=sol.nfev)
            if A==.002:
                direction=np.random.default_rng(384).normal(size=len(x));direction/=np.linalg.norm(direction)
                fd=(r.calc(x+2e-7*direction)-r.calc(x-2e-7*direction))/(4e-7)
                row['directional_jacobian_error']=float(np.linalg.norm(fd-r.J(x)@direction))
            record(row,m,x)
            # Whole two-jets are independently reassembled without crossing any
            # of the five physical meridian interfaces in a quadrature stencil.
            if row['G']>6.5e-7 or row['focal']>9.90 or A in [.002,.012,.032,.065,.112,.185,.285,.425,.59]:
                held=physical(m,x,tag+'-held',hold=True,keep=True)
                held['goal']=list(goal);record(held,m,x)
            else:held=row
            if held['G']<9.65e-7:break
            if lev+1==len(configs):
                print('FINAL fixed static metric refinement gate',flush=True);return
            lev+=1;nex=Model(*configs[lev])
            pred=transfer(m,x,nex)
            if cur is not None:cur=transfer(m,cur,nex)
            if prev is not None:prev=transfer(m,prev,nex)
            m=nex
        if held['focal']>=10:
            print('FINAL actual full-body focal crossing',flush=True);return
        if held['marked_over_D']>=.30:
            print('FINAL actual opposed-chord threshold',flush=True);return
        prev,cur=cur,x;before=0 if prev is None else last;last=A
    print('DOUBLE_CONTINUATION_COMPLETE',flush=True)


if __name__=='__main__':main()
