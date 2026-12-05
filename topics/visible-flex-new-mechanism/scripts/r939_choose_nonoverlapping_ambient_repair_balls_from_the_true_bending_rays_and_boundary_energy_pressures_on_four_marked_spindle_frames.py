"""Select fixed ambient balls by true curvature, metric and boundary-energy loads."""
import numpy as np
from scipy.linalg import eigh
import r939_build_simultaneously_disjoint_scalar_spatial_repair_patches_at_the_actual_curvature_and_boundary_energy_hot_zones as patch


def cap_bounds(cfg,movie):
    rb=movie.parent;ba=rb.parent;params=ba.parent.parameters
    a,b=rb.controls[:,rb.nphys:]
    s=np.linspace(0.,1.,257)
    vals=s*params['lift']+ba.spline(s)+(np.exp(s[:,None]*a+4*(s*(1-s))[:,None]*b+rb.time(s)[:,None])-1)@rb.masses
    sup=np.maximum(a,0)+np.maximum(b,0)+np.max(rb.time.c)
    d=abs(params['lift'])+max(abs(ba.spline.derivative().c))+rb.masses@(np.exp(sup)*(abs(a)+4*abs(b)+max(abs(rb.time.derivative().c))))
    lift=float(min(vals)-d/512-1e-10)
    op=cfg['single_movie'];S=op['S'];H=op['H'];alpha=op['cut']+op['open_pad']
    h0=min(op['initial_h'],params['h']);h1=max(op['initial_h'],params['h'])
    if h1>1 or alpha/h0>=np.pi/2:raise ValueError('This support clearance uses a short subunit spindle')
    k=max(h1/(S*(1+np.cos(alpha))),1/(S*h0*np.cos(alpha)*(1+np.cos(alpha/h0))))
    floor=H+lift-S*h1*(1-np.cos(alpha)*np.cos(alpha/h0))
    return dict(lift=lift,height=H+lift,quad=k,horizontal=S*alpha,floor=floor,lower=op['lower_hard_ceiling'])


def clear(X,R,b):
    z=X[2];s=np.linalg.norm(X[:2])
    return min(z-R-b['lower'],max(s-R-b['horizontal'],b['floor']-z-R,b['height']-b['quad']*(s+R)**2-z-R))


def loads(m,F):
    inv=np.linalg.inv(F['G']);L=np.linalg.inv(np.linalg.cholesky(F['G']))
    K,V=np.linalg.eigh(L@F['II']@L.transpose(0,2,1));V=L.transpose(0,2,1)@V
    i=np.arange(len(K));j=abs(K).argmax(axis=1)
    direction=np.einsum('ni,nij->nj',V[i,:,j],F['T'])
    W=np.linalg.inv(np.linalg.cholesky(F['reference_G']))
    mu,v=np.linalg.eigh(W@F['G']@W.transpose(0,2,1));v=W.transpose(0,2,1)@v
    z=abs(np.log(mu));jz=z.argmax(axis=1);ray=np.einsum('ni,nij->nj',v[i,:,jz],F['T'])
    pressure=np.zeros(len(i))
    for lo,up,field,side in ((F['lower'],m.U0,'stream',0),(m.L0,F['upper'],'primal',1)):
        _,ev=eigh(lo,up);g=m.gradient(F[field]);g[:,1]+=F['flux'] if side==0 else 0.
        for vec in ev[:,-2:].T:
            dv=np.repeat(g@vec,m.nq,axis=0);p=np.einsum('nij,nj->ni',inv,dv)
            stress=(p*dv).sum(axis=1)[:,None,None]*inv-2*p[:,:,None]*p[:,None,:]
            pressure=np.maximum(pressure,abs(np.einsum('nij,nij->n',stress,F['II'])))
    return ((abs(K[i,j]),F['N'],direction),(z[i,jz],ray,direction),(pressure,F['N'],direction))


def choose(cfg,movie,work,m,op):
    bounds=cap_bounds(cfg,movie);allloads=[loads(m,F) for F in work]
    centers=[];rad=[];axes=[];first=[];second=[];which=[]
    def attempt(ff,kind):
        F=work[ff];weights,directions,tangents=allloads[ff][kind]
        for i in np.argsort(-weights):
            X=F['X'][i];R=op['radii'][kind]
            if clear(X,op['min_radius'],bounds)<=1e-6:continue
            if centers:
                gap=(np.linalg.norm(np.array(centers)-X,axis=1)-rad).min()
                R=min(R,.83*gap)
            while R>=op['min_radius'] and clear(X,R,bounds)<=1e-6:R*=.90
            if R<op['min_radius']:continue
            n,t1,t2=patch.tangent_frame(directions[i],tangents[i])
            centers.append(X);rad.append(R);axes.append(n);first.append(t1);second.append(t2)
            which.append(dict(kind=['curvature','metric','boundary'][kind],frame=op['work'][ff],index=int(i),
                        score=float(weights[i]),radius=float(R),cap_gap=clear(X,R,bounds)))
            return
    for kind in op['region_schedule']:
        for f in reversed(range(len(work))):attempt(f,kind)
    arrays=tuple(np.asarray(a) for a in (centers,rad,axes,first,second))
    gap=patch.disjoint(arrays[0],arrays[1],bounds['lower'],float(np.max(arrays[0][:,2]+arrays[1])+1))
    return arrays,dict(bounds=bounds,regions=which,pair_clearance=gap)
