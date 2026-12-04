"""Fit positive support controls using the principal-curvature matrix and the actual normal curvature on its active rays."""
import numpy as np
from scipy.optimize import linprog
import r938_develop_one_wide_surface_from_a_horizontal_support_under_both_principal_curvature_cones_and_intermediate_rim_distances as old

def bend(h,D=None):
    v,p,g,d,b,t=h;rho=v+t;a=np.hypot(1.,p);ctr=np.array([-1/(a*rho),b/(a*a*rho),d/a**3-b*b/(a**3*rho)])
    A,B,C=ctr;an=.5*np.arctan2(2*B,A-C);co,si=np.cos(an),np.sin(an);data=[]
    if D is not None:
        R=D[0]+D[5];P=D[1];E=D[3];M=D[4];aa=a[:,:,None];pp=p[:,:,None];rr=rho[:,:,None];bb=b[:,:,None]
        dA=-A[:,:,None]*(pp/aa**2*P+R/rr)
        dB=M/(aa**2*rr)-B[:,:,None]*(2*pp/aa**2*P+R/rr)
        dC=(E-2*bb/rr*M+(bb/rr)**2*R)/aa**3-3*C[:,:,None]*pp/aa**2*P
    for x,y in ((co,si),(-si,co)):
        k=x*x*A+2*x*y*B+y*y*C
        grad=None if D is None else (x*x)[:,:,None]*dA+2*(x*y)[:,:,None]*dB+(y*y)[:,:,None]*dC
        data.append((k,grad))
    return data

def fit(model,orig,L,r,opt):
    z=model.zgrid(opt['per_span']);u=2*np.pi*(np.arange(opt['angles'])+.217)/opt['angles']
    base,D=model.table(z,u);n=model.n;cur=np.zeros(n);saved=[];log=[]
    v,p,g,d,b,t=D;dx=old.point(base,u,z)
    er=np.stack((np.cos(u),np.sin(u),0*u),axis=1);et=np.stack((-np.sin(u),np.cos(u),0*u),axis=1)
    cols=v[:,:,:,None]*er[None,:,None]+g[:,:,:,None]*et[None,:,None]
    pick=np.unique([np.argmin(abs(z-(model.lo.z+model.span*y))) for y in (.19,.39,.58,.79)])
    def grade(y,detail=False):
        h=base+D@y;geo,X,_=old.measures(h,u,z,r)
        geo['chain'],ids=old.stack([orig[0],*[X[i] for i in pick],orig[1]],pick)
        peaks=[abs(a).max() for a,_ in bend(h)]
        real=max(peaks);q=np.array([abs(a) for a,_ in bend(h)])
        loss=np.log1p(r*real)+.08*np.log1p(r*np.quantile(q,.995))+5*max(0.,geo['radius']-5*r)+1.8*max(0.,L-geo['chain'])
        if detail:return loss,geo,h,X,ids
        return loss,geo
    initial=grade(cur)[1];best=(grade(cur)[0],cur.copy(),-1)
    for cycle in range(opt['steps']):
        score,geo,h,X,ids=grade(cur,True);V,P,G,E,M,T=h
        a0=np.hypot(1.,np.maximum(0.,abs(P)-opt['slope_trust']));rho=V+T
        rows=[];rhs=[];cap=opt['cut']
        def cut(g,j,group,sel=None):
            F=g.reshape(-1,n);y=np.broadcast_to(j,g.shape[:-1]).ravel()
            if sel is not None:F=F[sel];y=y[sel]
            arr=np.zeros((len(F),n+5));arr[:,:n]=F
            if group is not None:arr[:,n+group]=-1
            rows.append(arr);rhs.append(-y)
        def active(gr,val,group):
            ix=np.argsort(val.ravel())[-cap:];cut(gr,val,group,ix)
        for K,J in bend(h,D):
            for sg in (1.,-1.):active(sg*r*J,sg*r*K-1,0)
        for a in np.arange(19)*np.pi/19:
            x,y=np.cos(a),np.sin(a)
            den=1+np.abs(P)**2
            gr=-(x*x*a0[:,:,None]*(v+t)/r+2*x*y*b+y*y*r*d/a0[:,:,None])/den[:,:,None]
            val=-(x*x*(a0*rho/r-1)+2*x*y*M+y*y*(a0*a0+r*E/a0))/den
            active(gr,val,1)
        active(r*d/(a0**3)[:,:,None],r*E/a0**3-1,1)
        # Restrict |delta h_z| at all sites so a0 never exceeds the actual lower slope on the accepted span.
        for sg in (-1,1):cut(sg*p,-opt['slope_trust'],None)
        for add in (-.24,0,.24):
            aa=np.arctan2(G,V)+add;co,si=np.cos(aa),np.sin(aa)
            active(co[:,:,None]*v+si[:,:,None]*g,co*V+si*G-np.sqrt(np.maximum((5*r)**2-z*z,1e-10))[:,None],2)
        seq=[orig[0],*[X[i] for i in pick],orig[1]];grad=np.zeros(n)
        for j,(aa,bb) in enumerate(zip(seq,seq[1:])):
            sep=bb[ids[j+1]]-aa[ids[j]];dr=sep/max(np.linalg.norm(sep),1e-14)
            if j<len(pick):grad+=cols[pick[j],ids[j+1]]@dr
            if j:grad-=cols[pick[j-1],ids[j]]@dr
        saved.append((grad.copy(),L-geo['chain']+grad@cur))
        for q,loss in saved:cut(-q[None],loss-q@cur,3)
        # Independent epigraph guards against a single transient positive/negative curvature or folded support.
        for i,w in enumerate((1.,.32,7.,2.3)):
            g0=np.zeros((1,n+5));g0[0,n+i]=w;g0[0,-1]=-1.;rows.append(g0);rhs.append([0.])
        trust=opt['control_trust']
        lim=list(zip(np.maximum(-trust,opt['factor_min']-1-cur),np.minimum(trust,opt['factor_max']-1-cur)))+[(0,None)]*5
        lp=linprog(np.r_[np.zeros(n),.25,.063,1.3,.31,.68],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=lim,method='highs')
        if not lp.success:log.append(dict(cycle=cycle,error=lp.message));break
        trials=[]
        for a in (1.,.7,.35,.13,.04):
            trial=cur+a*lp.x[:n];score,mm=grade(trial);trials.append((score,a,trial,mm))
        sc,amp,cur,mm=min(trials,key=lambda g:g[0])
        log.append(dict(cycle=cycle,amplitude=amp,objective=float(lp.fun),actual=mm,
                        trial_curvatures=[v[3]['k'] for v in trials]))
        if sc<best[0]:best=(sc,cur.copy(),cycle)
    return initial,log,best[1],best[2]
