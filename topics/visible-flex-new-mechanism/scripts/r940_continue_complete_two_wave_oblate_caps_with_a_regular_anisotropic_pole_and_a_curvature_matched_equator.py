"""Build complete reflected static two-wave metrics and evaluate their actual Cartesian surfaces."""
import json
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, least_squares
from scipy.special import ellipe, ellipeinc
import core
import arc

HEIGHT = .60
MERIDIAN = float(ellipe(1-HEIGHT**2))
OUT = core.OUT


def profile(s, L):
    s=np.asarray(s)
    phi=np.clip(s/MERIDIAN,0,1)*np.pi/2
    target=np.minimum(s,MERIDIAN)
    for _ in range(6):
        ell=np.hypot(np.cos(phi),HEIGHT*np.sin(phi))
        phi-=(ellipeinc(phi,1-HEIGHT**2)-target)/ell
    ell=np.hypot(np.cos(phi),HEIGHT*np.sin(phi))
    P=np.sin(phi)
    p=np.cos(phi)/ell
    d=HEIGHT*P/ell
    ps=-d*HEIGHT/ell**3
    use=s>MERIDIAN
    x=(s[use]-MERIDIAN)/L
    def angle(f):
        return np.pi/2+L/(np.pi*HEIGHT**2)*np.sin(np.pi*f)
    alpha=angle(x)
    p[use]=np.cos(alpha)
    d[use]=np.sin(alpha)
    ps[use]=-d[use]*np.cos(np.pi*x)/HEIGHT**2
    P[use]=1+L*x*(np.cos(angle(x[:,None]*(1+core.LN)/2))@core.LW)/2
    return P,p,ps,d


core.HALF=MERIDIAN
core.profile=profile


def initial_response(L, stations=None):
    # Regular m=2 data h=(p-1)b+O(s^4), b(0)=1 on the north cap.
    def rhs(s,Y):
        P,p,ps,d=(a[0] for a in profile(np.array([s]),L))
        h,b=Y
        return np.array([ps*b,((P*ps-d*d)*(p*b-h)-4*h)/(P*d*d)])
    ep=1e-4
    init=[-HEIGHT**2*ep*ep/2,1.]
    sol=solve_ivp(rhs,(ep,MERIDIAN+L),init,method='DOP853',
                  rtol=3e-10,atol=3e-12,dense_output=True,max_step=.035)
    if not sol.success:
        raise ValueError(sol.message)
    if stations is None:
        return sol.y[0,-1]
    return sol.sol(np.maximum(stations,ep))[1]


def pole_angle(v,t):
    sn,cs=np.sin(v),np.cos(v)
    em,ep=np.exp(-t),np.exp(t)
    D=em**2*cs*cs+ep**2*sn*sn
    b=np.arctan2((ep-em)*sn*cs,em*cs*cs+ep*sn*sn)
    return b,1/D-1,-(ep**2-em**2)*np.sin(2*v)/D**2


def polar_envelope(s,L):
    # The angular pole shape is continued without any angular truncation.
    # Its generated h must vanish identically in longitude at the equator.
    x=np.clip(2*(s-MERIDIAN)/L-1,0,1)
    def quintic(z):
        return z**3*(10-15*z+6*z*z)
    def moment(z):
        t=z[:,None]*(core.LN+1)/2
        pder=-np.sin(np.pi/2+L/(np.pi*HEIGHT**2)*np.sin(np.pi*(1+t)/2))*np.cos(np.pi*(1+t)/2)/HEIGHT**2
        return L*z*((pder*quintic(t))@core.LW)/4
    M=moment(np.array([1.]))[0]
    P,p,ps,d=profile(s,L)
    return (1+quintic(x)/M, (60/(L*M))*x*x*(1-x)**2,
            -d*d/(1+p)+moment(x)/M)


class Model(core.Model):
    def __init__(self,nc,nb,nm):
        super().__init__(nc,nb,nm,2*(nc+nb)+3,8*(2*nm+2))
        self.n=2*np.arange(1,nm+1)
        self.sn=np.sin(self.v[:,None]*self.n)
        self.cs=np.cos(self.v[:,None]*self.n)

    @lru_cache(maxsize=8)
    def envelope_work(self,L):
        return [z[:,None] for z in polar_envelope(self.t*(MERIDIAN+L),L)]

    def fields(self,ct,L,s,u):
        coef=ct[:-1].reshape(self.nm,-1).T
        tau=ct[-1]
        B,Bs,H=self.matrices(s,L)
        bc,bsc,hc=B@coef,Bs@coef,H@coef
        eta,etas,hh=[z[:,None] for z in polar_envelope(s,L)]
        P,p,ps,d=[z[:,None] for z in profile(s,L)]
        grid=np.broadcast_to(u[None,:],(len(s),len(u)))
        v=grid.copy();lo=grid-np.pi;hi=grid+np.pi
        def dot(x,y):
            return np.einsum('sk,suk->su',x,y)
        for _ in range(48):
            co,si=np.cos(v[:,:,None]*self.n),np.sin(v[:,:,None]*self.n)
            po,pv,pvv=pole_angle(v,tau)
            b=dot(bc,si)+eta*po
            bv=dot(bc,co*self.n)+eta*pv
            a=1+bv
            f=v+b-grid
            done=np.abs(f)<4e-14
            if np.all(done):
                break
            new=v-f/a
            lo=np.where(f<0,v,lo);hi=np.where(f>0,v,hi)
            v=np.where(done,v,np.where((new>lo)&(new<hi),new,(lo+hi)/2))
        else:
            raise ValueError('material-angle inversion failed')
        bs=dot(bsc,si)+etas*po
        h=dot(hc,si)+hh*po
        hv=dot(hc,co*self.n)+hh*pv
        hvv=dot(hc,-si*self.n**2)+hh*pvv
        j=p+hv
        rr=d*d-2*p*hv-hv*hv
        if a.min()<=0 or rr[1:].min()<=0:
            raise ValueError('regular atlas determinant failed')
        radius=np.sqrt(np.maximum(rr,0.))
        sg,cg=np.sin(p*b-h),np.cos(p*b-h)
        cv,sv=np.cos(v),np.sin(v)
        N=np.stack([radius*cv,radius*sv,j],axis=-1)
        A=np.stack([j*cv,j*sv,-radius],axis=-1)
        E2v=np.stack([-sv,cv,np.zeros_like(cv)],axis=-1)
        E1=cg[:,:,None]*A+sg[:,:,None]*E2v
        E2=np.cross(N,E1)
        vs=-bs/a
        js=ps*a+hvv*vs
        safe=np.where(radius>1e-14,radius,1)
        E1s=(js*cg/safe-radius*vs*sg)[:,:,None]*N
        E1u=p[:,:,None]*E2+(hvv*cg/(a*safe)-radius*sg/a)[:,:,None]*N
        D=(P*ps*a*a*sg+hvv*cg-rr*sg-P*bs*(hvv*sg+rr*cg))/(a*safe)
        if s[0]==0:
            E1s[0]=0
            E1s[0,:,2]=-HEIGHT*(np.exp(tau)*np.cos(u)**2+np.exp(-tau)*np.sin(u)**2)
        return E1,E1s,E1u,D,N,a,rr


class Residual(arc.Residual):
    def __init__(self,m):
        self.m=m
        self.harm=2*m.nm+2
        self.proj=2/m.nu*np.sin(2*m.v[:,None]*np.arange(1,self.harm+1))

    def calc(self,x,der=False):
        m=self.m
        t,L=x[-2:]
        (B,Bs,H),(P,p,ps,d),_=m.working(float(L))
        P,p,ps,d=[v[:,None] for v in (P,p,ps,d)]
        eta,etas,hh=m.envelope_work(float(L))
        S,C,n=m.sn,m.cs,m.n
        po,pv,pvv=pole_angle(m.v,t)
        coef=x[:-2].reshape(m.nm,-1).T
        bc,bsc,hc=B@coef,Bs@coef,H@coef
        b=bc@S.T+eta*po
        bs=bsc@S.T+etas*po
        h=hc@S.T+hh*po
        bv=bc@(C*n).T+eta*pv
        hv=hc@(C*n).T+hh*pv
        hvv=-hc@(S*n**2).T+hh*pvv
        a=1+bv;j=p+hv;rr=d*d-2*p*hv-hv*hv
        sg,cg=np.sin(p*b-h),np.cos(p*b-h)
        A=P*ps*a*a-rr-P*bs*hvv
        D=hvv-P*bs*rr
        weight=1/(P*d*d*np.sqrt(m.ns))
        res=(A*sg+D*cg)*weight
        if not der:
            return np.r_[(res@self.proj).ravel(),3*min(0.,a.min()-.12),3*min(0.,(rr/(d*d)).min()-.1)]
        def project(w,angular,radial):
            ang=np.einsum('uv,su,un->svn',self.proj,w,angular,optimize=True)
            return (ang[:,:,:,None]*radial[:,None,None,:]).reshape(m.ns*self.harm,-1)
        rot=(A*cg-D*sg)*weight
        g=project(p*rot,S,B)+project(2*P*ps*a*sg*weight,C*n,B)
        g+=project(-P*(hvv*sg+rr*cg)*weight,S,Bs)-project(rot,S,H)
        g+=project(2*j*(sg+P*bs*cg)*weight,C*n,H)+project((cg-P*bs*sg)*weight,-S*n*n,H)
        aj=np.zeros(m.size);rj=np.zeros(m.size)
        if a.min()<.12:
            i,jj=np.unravel_index(np.argmin(a),a.shape)
            aj=3*np.outer(C[jj]*n,B[i]).ravel()
        dd=rr/(d*d)
        if dd.min()<.10:
            i,jj=np.unravel_index(np.argmin(dd),dd.shape)
            rj=-6*j[i,jj]/d[i,0]**2*np.outer(C[jj]*n,H[i]).ravel()
        return np.vstack([g,aj,rj])

    def J(self,x):
        cols=[self.calc(x,True)]
        for i in [-2,-1]:
            dx=2e-7
            lo=x.copy();hi=x.copy();lo[i]-=dx;hi[i]+=dx
            cols.append((self.calc(hi)-self.calc(lo))/(2*dx))
        return np.column_stack(cols)


def guess(m,t,L):
    s=np.linspace(.0002,MERIDIAN+L,220)
    eta=polar_envelope(s,L)[0]
    b=initial_response(L,s)
    cf=np.zeros((m.nm,m.nbvar))
    cf[0]=np.linalg.lstsq(m.matrices(s,L)[0],t*(b-eta),rcond=None)[0]
    return np.r_[cf.ravel(),t,L]


def resize(m,x,big):
    s=np.linspace(.00001,MERIDIAN+x[-1],310)
    c=x[:-2].reshape(m.nm,-1)
    bc=m.matrices(s,x[-1])[0]@c.T
    cf=np.zeros((big.nm,big.nbvar))
    cf[:m.nm]=np.linalg.lstsq(big.matrices(s,x[-1])[0],bc,rcond=None)[0].T
    return np.r_[cf.ravel(),x[-2:]]


def fixed_t(r,x,t):
    def expand(v):
        return np.r_[v[:-1],t,v[-1]]
    def jac(v):
        M=r.J(expand(v))
        return np.column_stack([M[:,:-2],M[:,-1]])
    bound_low=np.r_[np.full(r.m.size,-np.inf),.36]
    bound_high=np.r_[np.full(r.m.size,np.inf),.86]
    sol=least_squares(lambda v:r.calc(expand(v)),np.r_[x[:-2],x[-1]],jac=jac,
                      bounds=(bound_low,bound_high),max_nfev=36,
                      x_scale='jac',ftol=2e-13,xtol=2e-13,gtol=2e-12)
    return expand(sol.x),sol


def audit(m,x,tag,ns=196,nu=240,keep=False):
    t,L=x[-2:]
    row=core.physical(m,x[:-1],L,tag,t,ns,nu)
    path=OUT/(tag+'.npz')
    with np.load(path) as z:
        X=z['upper_six'][:,:,0]
        a=X[-1]
        w,d=np.ptp(a[:,0]),np.ptp(a[:,1])
        row['equator_opposite_chord_lower']=float(abs(w-d)/2)
        axis=(X[:,:,0]+1j*X[:,:,1])*np.exp(-1j*z['u'])
        row['twice_max_axis_departure']=float(2*np.max(np.sqrt(abs(axis-axis.mean(axis=1,keepdims=True))**2+
                    (X[:,:,2]-X[:,:,2].mean(axis=1,keepdims=True))**2)))
        p=X[::4,::4].reshape(-1,3)
        q=np.roll(X,nu//4,axis=1)[::4,::4].reshape(-1,3)
        p=np.vstack([p,p*[1,1,-1]]);q=np.vstack([q,q*[1,1,-1]])
        p-=p.mean(axis=0);q-=q.mean(axis=0)
        row['quarter_marked_RMS']=float(np.sqrt(max(0.,(np.sum(p*p)+np.sum(q*q)-2*np.linalg.svd(p.T@q,compute_uv=False).sum())/len(p))))
    row['focal_product']=row['diameter_lower']*max(row['curvature_max'],HEIGHT*np.exp(abs(t)))
    if not keep: path.unlink()
    return row


def main():
    L=brentq(initial_response,.5,.63,xtol=3e-11)
    print('OBLATE_BIFURCATION',L,initial_response(L),flush=True)
    rows=[];results={}
    def record(row,x,m):
        rows.append(row)
        results[row['case']]=x
        results[row['case']+'-basis']=np.array([m.nc,m.nb,m.nm])
        np.savez_compressed(OUT/'oblate-controls.npz',**results)
        (OUT/'oblate-summary.json').write_text(json.dumps(rows,indent=2))
        print('OBLATE '+json.dumps(row),flush=True)
    m=Model(16,11,5);r=Residual(m)
    prev=np.r_[np.zeros(m.size+1),L]
    cur=guess(m,.010,L)
    for dims in [None,(25,18,8)]:
        if dims:
            nex=Model(*dims)
            prev,cur=resize(m,prev,nex),resize(m,cur,nex)
            m=nex;r=Residual(m)
        cur,sol=fixed_t(r,cur,.010)
        tag='regular-pole-fixed-'+str(m.nc)
        row=audit(m,cur,tag,keep=True)
        row.update(nfev=sol.nfev,cost=float(sol.cost))
        record(row,cur,m)
    for count in range(1,25):
        # Both t and L move in the corrected state. Metric for arclength uses
        # untruncated pole log-ratio t, length, and the bulk material warp.
        sec=cur-prev
        c=sec[:-2].reshape(m.nm,-1)
        B=m.working(float(cur[-1]))[0][0]
        grad=np.r_[((B.T@(B@c.T)/(2*len(B))).T+1e-7*c).ravel(),12*sec[-2],sec[-1]]
        norm=np.sqrt(sec@grad);g=grad/norm
        step=min(.050,.011*(1.14**(count-1)))
        pred=cur+step*sec/norm
        sol=least_squares(lambda v:np.r_[r.calc(v),6*(g@(v-pred))],pred,
                          jac=lambda v:np.vstack([r.J(v),6*g]),
                          bounds=(np.r_[np.full(m.size,-np.inf),-.70,.36],np.r_[np.full(m.size,np.inf),.70,.86]),
                          x_scale='jac',max_nfev=24,ftol=8e-13,xtol=8e-13,gtol=4e-12)
        x=sol.x
        tag='regular-pole-arc-%02d'%count
        try:
            row=audit(m,x,tag,keep=False)
        except ValueError as exc:
            record(dict(case=tag,error=str(exc),t=float(x[-2]),L=float(x[-1])),x,m);break
        row.update(nfev=sol.nfev,cost=float(sol.cost),arc=step)
        record(row,x,m)
        if row['focal_product']>9.95 or row['maximum_metric']>9e-7 or count%5==0:
            held=audit(m,x,tag+'-held',ns=296,nu=336,keep=True)
            record(held,x,m)
            if held['focal_product']>10 or held['maximum_metric']>1e-6:break
        prev,cur=cur,x
    print('OBLATE_DONE',len(rows),flush=True)


if __name__=='__main__':
    main()
