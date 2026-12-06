"""True closed shell, annular plate, inward tail and pole under common ambient diffeomorphisms."""
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb, ctx
from scipy import sparse
from scipy.optimize import linprog

import entire
import joint
import release


def rotate(X,theta):
    c=np.cos(theta);s=np.sin(theta)
    return np.stack([c*X[...,0]-s*X[...,1],s*X[...,0]+c*X[...,1],X[...,2]],axis=-1)


def spin(X):
    return np.stack([-X[...,1],X[...,0],np.zeros_like(X[...,0])],axis=-1)


def clock(s,w):
    s=np.clip(s,0.,1.)
    left=s<=.5;z=np.minimum(s,1-s);u=np.minimum(1.,z/w)
    low=np.where(z<w,w*u**4*(2.5+u*(-3+u)),z-w/2)/(1-w)
    rate,acc,_=entire.quintic(u)
    return np.where(left,low,1-low),rate/(1-w),np.where(left,1.,-1.)*acc/(w*(1-w))


def handle(o,x,ang,time,w):
    base=o.sample(x,ang);Y=base.copy();L=o.cfg['vertical']
    t,t1,t2=clock((x-o.edges[2])/L,w)
    t1/=L;t2/=L**2
    a=-2.38*time*t;ap=-2.38*time*t1;app=-2.38*time*t2
    d=-.96*time*t;dp=-.96*time*t1;dpp=-.96*time*t2
    Y=rotate(base,a[:,None,None])
    X,P,Q=Y[:,:,0].copy(),Y[:,:,1].copy(),Y[:,:,2].copy()
    Y[:,:,0,2]+=d[:,None];Y[:,:,1]+=ap[:,None,None]*spin(X);Y[:,:,1,2]+=dp[:,None]
    Y[:,:,3]+=2*ap[:,None,None]*spin(P)+app[:,None,None]*spin(X)+ap[:,None,None]**2*spin(spin(X))
    Y[:,:,3,2]+=dpp[:,None];Y[:,:,4]+=ap[:,None,None]*spin(Q)
    return base.reshape(-1,6,3),Y.reshape(-1,6,3)


def outside(o,count,offset):
    au=(np.arange(count)+offset)*2*np.pi/count
    er=np.c_[np.cos(au),np.sin(au),0*au];et=np.c_[-np.sin(au),np.cos(au),0*au]
    sh=o.cfg['shape'];b=sh['shell_radius'];ro=sh['outer_roll'];C=sh['shell_offset']*entire.EX
    rim=C+b*er;ez=entire.EZ;Y=[]
    def plane(X):
        # Material Cartesian chart at each point, including the bottom pole.
        Z=np.zeros((len(X),6,3));Z[:,0]=X;Z[:,1]=entire.EX;Z[:,2]=entire.EY;Y.append(Z)
    for s in (np.arange(9)+.5)/9:plane((1-s)*o.body.r0*er+s*rim)
    full=o.body.full
    for t in np.unique(np.r_[np.linspace(.006,1-.006,34),.024,.976]):
        A,B=full.curve(float(t));co,si,rate=full.at(t)
        p=b+ro*A;T=co*er-si*ez;normal=si*er+co*ez;Z=np.zeros((count,6,3))
        Z[:,0]=C+p*er-ro*B*ez;Z[:,1]=T;Z[:,2]=p*et
        Z[:,3]=-rate/(ro*full.length)*normal;Z[:,4]=co*et;Z[:,5]=-p*er;Y.append(Z)
    _,B=full.curve(1.)
    for s in (np.arange(11)+.25)/11:plane(C+b*s*er-ro*B*ez)
    plane((C-ro*B*ez)[None,:])
    return np.concatenate(Y)


def layout(o,time,count,gauss,offset,w):
    old=o.layout(gauss,count,offset)
    ref,dat=handle(o,old.x,old.u,time,w);ex=outside(o,count,offset)
    ref=np.vstack([ref,ex]);dat=np.vstack([dat,ex])
    mesh=SimpleNamespace(h=np.linalg.norm(ref[:,1],axis=1),p=np.linalg.norm(ref[:,2],axis=1),
                         nx=len(ref),nu=1)
    return dat,mesh


def columns(jet,centers,rad):
    X=jet[:,0];rows=[];cols=[];values=[[] for _ in range(6)]
    for j,(C,R) in enumerate(zip(centers,rad)):
        A=X-C;w=1-np.einsum('ij,ij->i',A,A)/R**2;ii=np.where(w>0)[0]
        if not len(ii):continue
        d=A[ii];w=w[ii];K=jet[ii];l=-8*w**3/R**2;plus=48*w**2/R**4
        proj=np.einsum('nki,ni->nk',K[:,1:],d);P,Q=K[:,1],K[:,2]
        vv=[w**4,l*proj[:,0],l*proj[:,1]]
        for a,b,k,aa,bb in [(P,P,2,0,0),(P,Q,3,0,1),(Q,Q,4,1,1)]:
            vv.append(l*(proj[:,k]+np.einsum('ij,ij->i',a,b))+plus*proj[:,aa]*proj[:,bb])
        rows.extend(ii);cols.extend([j]*len(ii))
        for v,outs in zip(vv,values):outs.extend(v)
    return [sparse.csr_matrix((v,(rows,cols)),shape=(len(X),len(rad))) for v in values]


def value(X,centers,rad):
    D=X[:,None,:]-centers[None]
    f=np.maximum(0.,1-np.einsum('nki,nki->nk',D,D)/rad[None,:]**2)
    return f**4


def transport(jet,C,R,coef,n):
    for k in range(n):
        change=np.zeros_like(jet);X=jet[:,0]
        for c,r,d in zip(C,R,coef):
            v=X-c;w=1-np.einsum('ij,ij->i',v,v)/r**2;ix=np.flatnonzero(w>0)
            if not len(ix) or np.all(d==0):continue
            z=jet[ix];v=v[ix];w=w[ix];m=-8*w**3/r**2;p=48*w**2/r**4
            V=np.einsum('nki,ni->nk',z[:,1:],v);P=z[:,1];Q=z[:,2]
            a=[w**4,m*V[:,0],m*V[:,1]]
            for l,h,i,j,k2 in [(P,P,2,0,0),(P,Q,3,0,1),(Q,Q,4,1,1)]:
                a.append(m*(V[:,i]+np.einsum('ni,ni->n',l,h))+p*V[:,j]*V[:,k2])
            change[ix]+=np.stack(a,axis=1)[:,:,None]*(d/n)
        jet=jet+change
    return jet


def step_points(X,C,R,coef,n):
    for k in range(n):X=X+value(X,C,R)@(coef/n)
    return X


def point_certificate(budget,steps):
    ctx.prec=128
    rb=release.rat
    def iv(b):
        return rb(b[0]).union(rb(b[1]))
    def minus(X,Y):return [x-y for x,y in zip(X,Y)]
    pos=[[iv(q)*iv(budget['uniform_area_scale_interval']) for q in p] for p in budget['target_position_intervals']]
    for cc,rr,coef,n in steps:
        for k in range(n):
            new=[]
            for x in pos:
                y=list(x)
                for c,r,d in zip(cc,rr,coef):
                    z=minus(x,[rb(float(v)) for v in c]);w=1-release.dot(z,z)/rb(float(r))**2
                    if w<0:continue
                    if not(w>0):w=arb(0).union(w.upper())
                    for h in range(3):y[h]+=w**4*rb(float(d[h]))/n
                new.append(y)
            pos=new
    chords=[minus(pos[i],pos[j]) for i,j in [(1,0),(2,0),(1,2)]]
    M=iv(budget['constant'])+sum(iv(c)*release.dot(x,x) for c,x in zip(budget['signed_quadratic_coefficients'],chords))
    e=[arb(int(v))/budget['diameter_direction_denominator'] for v in budget['diameter_direction_numerators']]
    p=release.dot(e,minus(pos[3],pos[4]))-rb(budget['diameter'])
    return [release.lower(M-rb(budget['required_squared_upper'])),release.lower(p)]


def mark_rows(budget,X,C,R):
    co=np.mean(budget['signed_quadratic_coefficients'],axis=1)
    f=value(X,C,R);grad=np.zeros((len(X),3));m=float(np.mean(budget['constant']))-budget['required_squared_upper']
    for (i,j),a in zip([(1,0),(2,0),(1,2)],co):
        d=X[i]-X[j];m+=a*(d@d);grad[i]+=2*a*d;grad[j]-=2*a*d
    e=np.array(budget['diameter_direction_numerators'])/budget['diameter_direction_denominator']
    g=np.zeros_like(grad);g[3]=e;g[4]=-e
    room=float(e@(X[3]-X[4])-budget['diameter'])
    return np.array([m,room]),np.stack([-(d.T@f).ravel() for d in (grad,g)])


def centers_of(jet,mesh,marks,r,iteration):
    X,T,H,N,G,D,k,v,e,U=joint.basic(jet,mesh)
    residual=np.max(abs(e),axis=1);focal=np.max(abs(k),axis=1)*r
    # Locations include both moving witnesses, the formerly fixed shell, and
    # true extreme strains and bends, with finite separation in world space.
    selected=[]
    def add(x,gap):
        if not selected or all(np.linalg.norm(x-y)>gap for y in selected):selected.append(x.copy())
    for p in marks:add(p,.25)
    for score,take in [(residual,14),(focal,22)]:
        for i in np.argsort(-score):
            add(X[i],.76)
            if len(selected)>=take:break
    for i in range(20):
        if not selected:break
        d=np.min([np.linalg.norm(X-y,axis=1) for y in selected],axis=0);add(X[np.argmax(d)],.65)
    C=np.asarray(selected)
    return np.vstack([C,C[:22],C[:9]]),np.r_[np.full(len(C),2.2),np.full(min(22,len(C)),3.7),np.full(min(9,len(C)),1.25)]


def measured(jet,mesh,r):
    from scipy.spatial import cKDTree
    X,T,H,N,G,D,k,v,e,U=joint.basic(jet,mesh)
    tr=cKDTree(X);worst=0.
    for sign in (1.,-1.):
        dist,idx=tr.query(X+sign*r*N,k=2)
        j=(idx[:,0]==np.arange(len(X))).astype(int)
        worst=max(worst,np.max(1-(dist[np.arange(len(X)),j]/r)**2))
    return np.array([np.max(abs(e)),np.max(abs(k)),worst])


def costs(stats,r,eps):
    return np.array([stats[0],max(0.,r*stats[1]-1.),max(0.,stats[2])])/eps


def initial_marks(budget,time):
    coords=np.mean(budget['target_position_intervals'],axis=2)
    for i,j in enumerate(budget['labels']+budget['diameter_pair']):
        if j//144>=53:
            coords[i]=rotate(coords[i],2.38*(1-time))
            coords[i,2]+=.96*(1-time)
    return coords/np.sqrt(1-time*budget['numerical_fraction'])


def geometric_limit(steps):
    # The exact binary spatial coefficients are the definition of each map.
    rb=release.rat
    K=arb(1)
    for C,R,V,n in steps:
        A=arb(0);B=arb(0)
        for r,v in zip(R,V):
            m=sum(abs(rb(float(x))) for x in v)/n
            A+=2*m/rb(float(r));B+=8*m/rb(float(r))**2
        if not (A<1):return None
        for j in range(n):K=((1+A)*K+B)/(1-A)**2
    return K


def restore_steps(steps,scale):
    return [(C,R,scale*V,n) for C,R,V,n in steps]


def safe_chain(budget,steps,terminal):
    def ok(s):
        ss=restore_steps(steps,s);K=geometric_limit(ss)
        if K is None or not(K<arb(1007)/1000):return False
        return not terminal or min(point_certificate(budget,ss))>0
    lo=0.;hi=1.
    if ok(hi):lo=hi
    else:
        for j in range(25):
            mid=(lo+hi)/2
            if ok(mid):lo=mid
            else:hi=mid
    ss=restore_steps(steps,lo);K=geometric_limit(ss)
    if K is None or not (K<arb(1007)/1000):raise ValueError('whole ambient curvature transfer failed')
    return lo,ss,release.upper(K)


def fit(o,body,budget,time,cfg,out):
    terminal=time==1.
    args=[(o,time,cfg['work_angles'],cfg['work_gauss'],.239,cfg['clock']),
          (o,time,cfg['held_angles'],cfg['held_gauss'],.713,cfg['clock'])]
    (work,m),(held,nm)=[layout(*q) for q in args]
    scale=1/np.sqrt(1-time*budget['numerical_fraction'])
    work=scale*work;held=scale*held
    rawwork=work.copy();rawheld=held.copy();marks=initial_marks(budget,time)
    r=body['ball_radius'];R0=measured(work,m,r);R1=measured(held,nm,r)
    eps=np.array([max(R0[0],R1[0],1e-5),.012,.006])
    steps=[];hist=[];take=cfg['active'];nothing=(np.zeros((0,3)),np.zeros((0,3)))
    for j in range(cfg['iterations']):
        C,R=centers_of(work,m,marks,r,j);B=columns(work,C,R);m.B=B
        m.D=[joint.mult(B[1],1/m.h),joint.mult(B[2],1/m.p)]
        zero=np.zeros(C.shape)
        v,g,_,mat,rhs=joint.bands(work,zero,m,nothing,r,take,True,probe=(j==0))
        cur=np.maximum(measured(work,m,r),measured(held,nm,r));obj=np.r_[np.zeros(C.size),1/eps]
        ub=[max(cur[0],1e-7)*1.015,.023,.009]
        if terminal:
            room,Z=mark_rows(budget,marks,C,R)
            mat=sparse.vstack([mat,sparse.hstack([sparse.csr_matrix(Z),sparse.csr_matrix((2,3))])],format='csr')
            rhs=np.r_[rhs,.93*room]
        bound=cfg['trust']*min(1.,max(.04,6*time))
        res=linprog(obj,A_ub=mat,b_ub=rhs,bounds=[(-bound,bound)]*C.size+[(0.,x) for x in ub],
                    method='highs',options={'primal_feasibility_tolerance':2e-8,'dual_feasibility_tolerance':2e-8})
        if not res.success:
            hist.append(dict(accepted=False,res=res.message));break
        v=res.x[:-3].reshape(3,-1).T;cost=costs(cur,r,eps).sum();best=None
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            d=a*v
            # Strict rank-one/global C¹ bound in max input direction. Substeps
            # cover each accepted field even when it has many overlapping bumps.
            count=max(1,int(np.ceil(2*np.sum(np.linalg.norm(d,ord=1,axis=1)/R)/.78)))
            Z=step_points(marks,C,R,d,count)
            if terminal and min(mark_rows(budget,Z,C,R)[0])<1e-7:continue
            W=transport(work,C,R,d,count);H=transport(held,C,R,d,count)
            vs=np.maximum(measured(W,m,r),measured(H,nm,r));f=costs(vs,r,eps).sum()
            if f<cost*(1-1e-5) and (best is None or f<best[0]):best=(f,a,d,count,Z,W,H,vs)
        if best is None:
            hist.append(dict(accepted=False,res='no finite two-layout improvement'));break
        f,a,d,count,marks,work,held,vs=best;steps.append((C,R,d,count))
        hist.append(dict(accepted=True,fraction=a,substeps=count,gram=vs[0],bend=vs[1],ball=vs[2]))
    safe,ss,condition=safe_chain(budget,steps,terminal)
    mw,mh=rawwork,rawheld
    for C,R,V,n in ss:
        mw=transport(mw,C,R,V,n);mh=transport(mh,C,R,V,n)
    ans=dict(time=time,start=[R0.tolist(),R1.tolist()],full=[measured(work,m,r).tolist(),measured(held,nm,r).tolist()],
             held_safe=[measured(mw,m,r).tolist(),measured(mh,nm,r).tolist()],safe_fraction=safe,
             outward_inverse_reach_factor=condition,iterations=hist,
             endpoint_motion_raw=point_certificate(budget,steps) if terminal else None,
             endpoint_motion_safe=point_certificate(budget,ss) if terminal else None,
             actual_count=[len(work),len(held)])
    if terminal and min(ans['endpoint_motion_safe'])<=0:raise ValueError(ans)
    serial={'source_work':rawwork,'source_hold':rawheld,'work':work,'held':held,
            'safe_work':mw,'safe_held':mh,'safe_fraction':safe,'time':time}
    for j,(C,R,d,n) in enumerate(steps):
        serial.update({f'centers_{j}':C,f'radii_{j}':R,f'spatial_coefficients_{j}':d,
                      f'safe_spatial_coefficients_{j}':ss[j][2],f'repeats_{j}':n})
    np.savez_compressed(out/f'entire-moving-shell-and-nose-with-free-witnesses-{time:.7f}.npz',**serial)
    return ans


def area_loss_fraction(o):
    from scipy.integrate import quad
    h=o.body;sh=o.cfg['shape'];ro=sh['outer_roll'];b=sh['shell_radius']
    def average(func):
        return quad(func,0.,1.,points=[.024,.976],epsabs=5e-13,limit=150)[0]
    roll=ro*h.full.length*(b+ro*average(lambda t:h.full.curve(t)[0]))
    fl=o.rf*h.flare.length*(h.r1-o.rf*average(lambda t:h.flare.curve(t)[0]))
    cap=o.rn*h.nose.length*(o.a-o.rn*average(lambda t:h.nose.curve(t)[1]))
    chord=o.a*(o.cfg['vertical']+o.cfg['horizontal']+o.R*h.nose.length)
    tail=(h.r0**2-h.r1**2)/2
    for j in range(16):
        ell=.125/2**j
        def extra(v):
            Q=entire.closed.slope_value(ell,v,True,128.)[0];q=.125*ell**2*Q
            return h.r0**2*np.exp(-2*ell*(1+v))*ell*q*q/(1+math.sqrt(1+q*q))
        tail+=quad(extra,0.,1.,points=[.375,.5,.875],epsabs=2e-15)[0]
    return o.a*.96/(roll+fl+cap+chord+b*b-h.r0**2/2+tail)


def run(cfg,old,out):
    ctx.prec=128;out.mkdir(parents=True,exist_ok=True)
    b=json.loads(next(old.rglob('three-rigid-invariant-spatial-motion-budgets.json')).read_text())
    budget=next(v for v in b if v['case']==cfg['case'])
    body=cfg['body'];o=entire.Body(body);data=[]
    target=area_loss_fraction(o)
    if not budget['relative_area_loss_interval'][0]<=target<=budget['relative_area_loss_interval'][1]:raise ValueError('true area scalar outside directed bracket')
    budget['numerical_fraction']=target
    for time in cfg['times']:
        ans=fit(o,body,budget,time,cfg,out);data.append(ans)
        print('ACTUAL_FREE_SHELL_AND_FREE_NOSE',json.dumps(ans),flush=True)
        (out/'nonlinear-ambient-steps-on-complete-closed-surfaces.json').write_text(json.dumps(data,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
