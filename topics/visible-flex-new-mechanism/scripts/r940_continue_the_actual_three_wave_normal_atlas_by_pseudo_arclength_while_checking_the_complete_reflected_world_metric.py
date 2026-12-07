"""Restore the first whole three-wave surface, refine at its original L, then follow the nonzero branch.

The arclength includes the actual equatorial material warp, its bulk L2 value and
the static shoulder length. A successful arclength corrector never fixes either
the equatorial warp or the length independently.
"""
import json
import os
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
import core

OUT=core.OUT
TARGET=9.6e-7
BIF=.610874488332284
LEVELS=[(14,10,5),(20,15,7),(26,20,9),(33,24,12)]


def model_for(level):
    nc,nb,n=LEVELS[level]
    return core.Model(nc,nb,n,2*(nc+nb)+3,6*(4*n+3))


def transfer(old,x,new):
    L=x[-1]
    s=np.linspace(.001,.999,280)*(core.HALF+L)
    Y=old.matrices(s,L)[0]@x[:-1].reshape(old.nm,-1).T
    B=new.matrices(s,L)[0]
    c=np.zeros((new.nm,new.nbvar))
    c[:old.nm]=np.linalg.lstsq(B,Y,rcond=None)[0].T
    return np.r_[c.ravel(),L]


class Residual:
    def __init__(self,mod):
        self.m=mod
        self.harm=min(2*mod.nm+1,mod.nu//6-1)
        self.proj=np.sin(mod.v[:,None]*3*np.arange(1,self.harm+1))*2/mod.nu

    def calc(self,x,der=False):
        m=self.m;L=float(x[-1])
        (B,Bs,H),(P,p,ps,d),_=m.working(L)
        P,p,ps,d=[v[:,None] for v in (P,p,ps,d)]
        S,C,n=m.sn,m.cs,m.n
        coef=x[:-1].reshape(m.nm,-1).T
        bc,bsc,hc=B@coef,Bs@coef,H@coef
        b,bs,h=bc@S.T,bsc@S.T,hc@S.T
        bv,hv,hvv=bc@(C*n).T,hc@(C*n).T,-hc@(S*n**2).T
        a=1+bv;j=p+hv;rr=d*d-2*p*hv-hv*hv
        angle=p*b-h;sg,cg=np.sin(angle),np.cos(angle)
        A=P*ps*a*a-rr-P*bs*hvv
        D=hvv-P*bs*rr
        weight=1/(P*d*d*np.sqrt(m.ns))
        res=(A*sg+D*cg)*weight
        if not der:
            # One continuous negative margin residual for either chart.
            return np.r_[(res@self.proj).ravel(), 3*min(0.,a.min()-.1),3*min(0.,(rr/(d*d)).min()-.1)]
        def project(w,angular,radial):
            ang=np.einsum('uv,su,un->svn',self.proj,w,angular,optimize=True)
            return (ang[:,:,:,None]*radial[:,None,None,:]).reshape(m.ns*self.harm,-1)
        rot=(A*cg-D*sg)*weight
        g=project(p*rot,S,B)+project(2*P*ps*a*sg*weight,C*n,B)
        g+=project(-P*(hvv*sg+rr*cg)*weight,S,Bs)-project(rot,S,H)
        g+=project(2*j*(sg+P*bs*cg)*weight,C*n,H)+project((cg-P*bs*sg)*weight,-S*n*n,H)
        aj=np.zeros(m.size);rj=np.zeros(m.size)
        if a.min()<.1:
            i,u=np.unravel_index(np.argmin(a),a.shape)
            aj=3*np.outer(C[u]*n,B[i]).ravel()
        dd=rr/(d*d)
        if dd.min()<.1:
            i,u=np.unravel_index(np.argmin(dd),dd.shape)
            rj=-6*j[i,u]/d[i,0]**2*np.outer(C[u]*n,H[i]).ravel()
        return np.vstack([g,aj,rj])

    def J(self,x):
        h=3e-7
        lo=x.copy();hi=x.copy();lo[-1]-=h;hi[-1]+=h
        return np.column_stack([self.calc(x,True),(self.calc(hi)-self.calc(lo))/(2*h)])


def eqamp(mod,x):
    return float(mod.working(float(x[-1]))[2]@x[:mod.nbvar])


def arcnorm(mod,x,v):
    (B,_,_),_,g=mod.working(float(x[-1]))
    vcoef=v[:-1].reshape(mod.nm,-1)
    d=(B.T@(B@vcoef.T)/(2*len(B))).T+1e-8*vcoef
    d[0]+=g*(g@vcoef[0])
    grad=np.r_[d.ravel(),v[-1]]
    norm=np.sqrt(v@grad)
    return v/norm,grad/norm


def correct(r,start,gradient,value,iterations=30,fixed=None):
    m=r.m
    if fixed is not None:
        def unpack(c): return np.r_[c,fixed]
        def fun(c): return r.calc(unpack(c))
        def jac(c): return r.calc(unpack(c),True)
        sol=least_squares(fun,start[:-1],jac=jac,x_scale='jac',max_nfev=iterations,
                          ftol=2e-13,xtol=2e-13,gtol=2e-12)
        return unpack(sol.x),sol
    def fun(x): return np.r_[r.calc(x),8*(gradient@x-value)]
    def jac(x): return np.vstack([r.J(x),8*gradient])
    sol=least_squares(fun,start,jac=jac,x_scale='jac',max_nfev=iterations,
                      bounds=(np.r_[np.full(m.size,-np.inf),.40],np.r_[np.full(m.size,np.inf),.95]),
                      ftol=2e-13,xtol=2e-13,gtol=2e-12)
    return sol.x,sol


def audit(m,x,tag,keep=True,ns=192,nu=240):
    f=OUT/(tag+'.npz')
    try:
        row=core.physical(m,x[:-1],x[-1],tag,eqamp(m,x),ns,nu)
    except (ValueError, np.linalg.LinAlgError) as e:
        return dict(case=tag,L=float(x[-1]),amplitude=eqamp(m,x),chart_failure=str(e))
    with np.load(f) as z:
        X=z['upper_six'][:,:,0];u=z['u'];A=np.exp(-1j*u)
        axis=(X[:,:,0]+1j*X[:,:,1])*A
        departure=np.sqrt(abs(axis-axis.mean(axis=1,keepdims=True))**2+
                          (X[:,:,2]-X[:,:,2].mean(axis=1,keepdims=True))**2)
        row['twice_sampled_max_departure_from_axial_map']=float(2*departure.max())
        H=X[::8,::4]
        Y=np.roll(X,nu//6,axis=1)[::8,::4]
        p=H.reshape(-1,3);q=Y.reshape(-1,3)
        from scipy.spatial.distance import pdist
        row['two_mark_lower']=float(np.max(np.abs(pdist(p)-pdist(q)))/2)
    row['focal_times_diameter']=row['curvature_max']*row['diameter_lower']
    if not keep: f.unlink()
    return row


def main():
    reports=[]; controls=[]
    def log(row,x=None,level=None):
        reports.append(row)
        if x is not None:
            controls.append((row['case'],x.copy(),level))
            np.savez_compressed(OUT/'all-arclength-controls.npz',**{name:a for name,a,l in controls},
                                levels=np.array([l for name,a,l in controls]))
        (OUT/'arclength-summary.json').write_text(json.dumps(reports,indent=2))
        print('GAUSS_ARC '+json.dumps(row),flush=True)
    loaded=np.load(os.environ['INITIAL_FIELD'])
    old=model_for(0)
    x0=np.r_[loaded['coeff'],float(loaded['L'])]
    fixed=float(x0[-1])
    for level in (1,2):
        new=model_for(level);r=Residual(new)
        start=transfer(old,x0,new)
        x,sol=correct(r,start,None,None,iterations=32,fixed=fixed)
        row=audit(new,x,'fixed-length-level-'+str(level))
        row.update(fixed_L=fixed,nfev=sol.nfev,cost=float(sol.cost))
        log(row,x,level)
        if abs(eqamp(new,x))<.025:
            raise RuntimeError('fixed length correction left the nonzero local branch')
        old,x0=new,x
    m=old;r=Residual(m)
    # The exactly rotational solution exists at every length. The line to its
    # known bifurcation selects the positive-amplitude tangent orientation.
    prev=np.r_[np.zeros(m.size),BIF]
    cur=x0;step=.003;level=2;attempts=0;accepted=0
    while accepted<36 and attempts<70:
        attempts+=1
        d,g=arcnorm(m,cur,cur-prev)
        pred=cur+step*d
        x,sol=correct(r,pred,g,float(g@pred),iterations=26)
        name='arc%02d-attempt%02d-L%d'%(accepted+1,attempts,level)
        row=audit(m,x,name,keep=False,ns=192,nu=240)
        row.update(nfev=sol.nfev,cost=float(sol.cost),arclength=step,level=level)
        legal=('chart_failure' not in row and row['maximum_metric']<=9.6e-7 and
               np.linalg.norm(x-cur)>1e-7 and abs(g@(x-pred))<step*.05)
        row['accepted']=bool(legal)
        log(row,x,level)
        if legal:
            accepted+=1;prev,cur=cur,x
            if accepted%6==0 or row['focal_times_diameter']>=9.98:
                full=audit(m,x,name+'-held',ns=288,nu=336)
                log(full,x,level)
                if full.get('maximum_metric',1)>1e-6:
                    print('STOP stricter independent complete metric gate',flush=True);break
                if full.get('focal_times_diameter',0)>=10:
                    print('STOP sampled focal/diameter gate',flush=True);break
            step=min(.008,step*1.16)
        elif level<3:
            new=model_for(level+1)
            prev,cur=transfer(m,prev,new),transfer(m,cur,new)
            m=new;r=Residual(m);level+=1;step=max(.001,step*.8)
        else:
            step*=.47
            if step<.00028:
                print('STOP independently checked 1ppm chart resolution',flush=True);break
    print('GAUSS_ARC_DONE',accepted,attempts,flush=True)


if __name__=='__main__': main()
