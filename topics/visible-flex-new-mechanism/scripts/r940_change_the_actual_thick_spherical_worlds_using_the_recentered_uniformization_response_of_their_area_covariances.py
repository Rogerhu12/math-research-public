"""Refit the conformal charts after real shape changes selected by the round conformal-Killing response."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial.transform import Rotation
import r940_fit_one_positive_conformal_metric_to_independently_parameterized_spheres_on_the_actual_direct_movie as base
import r940_enclose_the_joint_time_and_angle_jacobian_of_the_spherical_movie_with_its_two_certified_marked_ends as previous

core=base.core;joint=base.joint;free=base.free;smooth=base.smooth;movie=base.movie


def fit(world,start,cfg,steps):
    sign=float(np.sign(np.linalg.det(start[2])));L=cfg['degree']
    H=np.zeros(((L+1)**2,3));H[:len(start[0])]=start[0]
    fitting=smooth.Work(world,L,2*L+7,4*L+18)
    for i in range(steps):
        H,z=fitting.update(H,sign,.045,1.,.0008,cfg['linear'],False)
        if not z:break
    fine=smooth.Work(world,L,3*L+9,6*L+20);y=fine.jet(H)[0];v,a,_=smooth.center(y,fine.mu)
    cov=(v*fine.mu[:,None]).T@v;values,U=np.linalg.eigh(cov);diag=fine.evaluate(H,sign)
    chart=base.Coordinates.__new__(base.Coordinates);chart.c=H;chart.L=L;chart.a=a;chart.phase=np.diag([1.,1.,sign]);chart.anchor=fine.n
    return chart,np.array([values[0],values[2]]),diag


def sphere_modes(y,L):
    frame=core.frames(y);_,a,b=smooth.basis(y,L);grad=np.stack((a[:,4:],b[:,4:]),axis=1)
    step=2e-5;blocks=[]
    def gradient(q):
        _,p,r=smooth.basis(q,L);return core.frames(q)@np.stack((p[:,4:],r[:,4:]),axis=1)
    for j in range(2):
        add=np.cos(step)*y+np.sin(step)*frame[:,:,j];sub=np.cos(step)*y-np.sin(step)*frame[:,:,j]
        blocks.append(frame.transpose(0,2,1)@(gradient(add)-gradient(sub))/(2*step))
    Hess=np.stack(blocks,axis=2)
    rot=np.array([[0.,-1.],[1.,0.]])
    D=np.concatenate([Hess,np.einsum('ij,njbk->nibk',rot,Hess)],axis=3)
    K=D+D.transpose(0,2,1,3)-np.einsum('naak,ij->nijk',D,np.eye(2))
    vals=np.concatenate([np.full(2*l+1,l*(l+1)) for l in range(2,L+1)])
    lam=np.tile(2*vals*(vals-2),2)
    modes=np.concatenate([grad,np.einsum('ij,njk->nik',rot,grad)],axis=2)
    return frame@modes,K,lam


def response(world,chart,pert,level):
    n,F,wn=smooth.gauss(35,74);y,J=chart.jets(n);ey=core.frames(y);D=ey.transpose(0,2,1)@J
    def local(sc):return F.transpose(0,2,1)@core.physical(sc,n)[0]@F
    G=local(world);I=np.linalg.inv(D);mu=wn*np.sqrt(np.linalg.det(G));mu/=mu.sum()
    dv=wn*np.abs(np.linalg.det(D));C=(y*mu[:,None]).T@y
    lam,e=np.linalg.eigh(C);P=np.eye(3)-C
    modes,K,div=sphere_modes(y,level)
    loads=[];scalar=[]
    for ix in [0,2]:
        q=e[:,ix];dot=y@q;gradient=2*dot[:,None]*(q-y*dot[:,None])
        corr=np.linalg.solve(P,np.sum(mu[:,None]*gradient,axis=0))
        loads.append(np.einsum('n,ni,nik->k',mu,gradient-corr,modes,optimize=True)/div)
        scalar.append(mu*(dot**2-lam[ix]-y@corr))
    stress=np.einsum('ik,nabk,n->inab',np.asarray(loads),K,dv,optimize=True)
    scalar=np.asarray(scalar);invG=np.linalg.inv(G);scaled=np.sqrt(np.linalg.det(I.transpose(0,2,1)@G@I))
    price=[]
    for sm,sp,h in pert:
        dg=(local(sp)-local(sm))/(2*h)
        eta=.5*np.einsum('nij,nji->n',invG,dg)
        S=(I.transpose(0,2,1)@dg@I)/scaled[:,None,None]
        S-=np.einsum('n,ij->nij',np.trace(S,axis1=1,axis2=2)/2,np.eye(2))
        price.append(scalar@eta+np.einsum('inab,nab->i',stress,S,optimize=True))
    return np.array(price).T


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda k:np.load(next(root.rglob(k)))
    st=get('both-physical-ends-interior-and-the-complete-material-path.npz');old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    field=get('all-time-smooth-material-volume-map-with-the-two-strict-endpoints.npz')['field'].copy()
    marked=get('literal-physical-movie-and-its-registered-ends.npz')
    P=np.array([st[k] for k in ['initial','terminal','middle']]);axes=st['axes']
    if cfg.get('changed_world'):
        new=get('global-spherical-tensor-and-real-joint-physical-movie.npz');P=new['physical'].copy()
        angular=new['material'][0].copy()
    else:angular=None
    m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    quad,wt=joint.quad(100);tab=m.tab(quad);B=free.first.last.RawGeometry(axes,quad).B;d=old['donor'];vv=B@old['coeff'][0]
    _,_,A,M,_=free.geo.moments(vv,np.zeros_like(vv),B@d,wt,0.,0.,True)
    def section(c):return free.prev.Section(m,c,float(bal['offset']),tab,wt,d,[M,M*M-4*np.pi*A])
    ts=np.array([0.,.25,.5,.75,1.]);mix=np.stack((1-ts,ts,4*ts*(1-ts)),axis=1)
    seeds=[]
    for i in range(len(ts)):
        a=get('true-spherical-chart-'+str(i)+'.npz');seeds.append((a['harmonic'],a['boost'],a['gauge']))
    def pack(v):return (v.c.copy(),v.a.copy(),v.phase.copy())
    def states(P,seeds,steps):
        ss=[section(z) for z in mix@P];data=[fit(sc,prev,cfg,steps) for sc,prev in zip(ss,seeds)]
        return ss,[q[0] for q in data],np.stack([q[1] for q in data]),[q[2] for q in data]
    nmark=core.normalize(marked['directions']);last=field[1].copy()
    if angular is not None:last[:len(angular)]+=angular
    mapped=core.normalize(smooth.basis(nmark,8)[0]@last);ww=marked['weights']
    D=movie.Diameter(m,joint.sphere(3)[0]);guards=[core.ContactBank(axes) for t in ts]
    def geometry(ss,exchange):
        if exchange:D.exchange(ss[0])
        diam=max(D.values(ss[0]));rad=.1*diam+cfg['radius_slack']
        if exchange:
            for g,sc in zip(guards,ss):g.separate(sc,rad)
        f=np.array([min(g.budget(sc)) for g,sc in zip(guards,ss)])
        xx,yy=core.physical(ss[0],nmark)[1],core.physical(ss[-1],mapped)[1]
        mag=[core.smooth_motion(xx,yy,w,s)[0] for w,s in zip(ww,(1,-1))]
        return f,mag,diam
    def score(lam,geo):
        f,mag,D=geo
        return np.ptp(lam,axis=0).max()+cfg['wg']*max(0.,.1*D+cfg['radius_slack']-min(f))+cfg['wm']*max(0.,.3*D+cfg['mark_slack']-min(mag))
    ns=np.array(cfg['columns']);cuts=np.cumsum([0,*ns]);N=cuts[-1];ndir=np.eye(49)[1:1+max(ns)]
    hist=[];tries=[];allP=[];ss,charts,lam,diag=states(P,seeds,cfg['refine']);h=2e-6
    for j in range(cfg['steps']+1):
        geo=geometry(ss,True);f,mag,diam=geo;spans=np.ptp(lam,axis=0)
        row=[j,score(lam,geo),*spans,*mag,diam,min(f),max(a[2] for a in diag)];hist.append(row);allP.append(P.copy())
        print('REFITTED UNMARKED SPHERICAL COVARIANCE PHYSICAL MOVIE',row,lam.tolist(),flush=True)
        np.savez_compressed(out/'new-physical-shapes-from-centered-uniformization-responses.npz',physical=P,history=hist,accepted=allP,tries=tries,moments=lam,diagnostics=diag,axes=axes)
        for i,ch in enumerate(charts):np.savez_compressed(out/('continued-centered-true-section-'+str(i)+'.npz'),harmonic=ch.c,boost=ch.a,gauge=ch.phase)
        if j==cfg['steps']:break
        pm=[[(section(sc.c-h*dq),section(sc.c+h*dq),h) for dq in ndir] for sc in ss]
        J=np.stack([response(sc,ch,q,cfg['response_degree']) for sc,ch,q in zip(ss,charts,pm)])
        if j==0:
            # A fresh re-uniformization of both independently perturbed surfaces tests the shape response.
            t=2;rng=np.random.default_rng(856);direction=rng.standard_normal(len(ndir));direction/=np.linalg.norm(direction)
            delta=2e-4;errs=[]
            for zz in [-delta,delta]:
                ws=section(ss[t].c+zz*(direction@ndir))
                a,l,z=fit(ws,pack(charts[t]),cfg,cfg['check_iterations']);errs.append(l)
            print('REFITTED SHAPE DIRECTION versus ROUND RESPONSE',((errs[1]-errs[0])/(2*delta)).tolist(),(J[t]@direction).tolist(),flush=True)
        K=np.zeros((len(ts),2,N+1))
        for i in range(3):K[:,:,cuts[i]:cuts[i+1]]=mix[:,i,None,None]*J[:,:,:ns[i]]
        rows=[];rhs=[];npos=N+1
        def add(B,b,channel):
            z=np.pad(B,((0,0),(0,3)))
            if channel is not None:z[:,npos+channel]=-1
            rows.append(z);rhs.extend(b)
        for i in range(len(ts)):
            for k in range(i):add(K[i]-K[k],lam[k]-lam[i],0);add(K[k]-K[i],lam[i]-lam[k],0)
        vd=D.values(ss[0]);dD=np.stack([(D.values(sp)-D.values(sm))/(2*kk) for sm,sp,kk in pm[0][:ns[0]]],axis=1)
        DD=np.zeros((len(vd),npos));DD[:,:ns[0]]=dD;DD[:,N]=-1;add(DD,diam-vd,None)
        for i in range(len(ts)):
            g=guards[i];r=.1*diam+cfg['radius_slack'];q=g.fields(g.small.B,ss[i],r)
            df=np.stack([(g.fields(g.small.B,sp,r)-g.fields(g.small.B,sm,r))/(2*kk) for sm,sp,kk in pm[i]],axis=2)
            G=np.zeros((*q.shape,npos))
            for k in range(3):G[:,:,cuts[k]:cuts[k+1]]=mix[i,k]*df[:,:,:ns[k]]
            G[:,:,N]=.1*(g.fields(g.small.B,ss[i],r+.0005)-q)/.0005
            add(-G.reshape(-1,npos),q.ravel(),1)
        X=core.physical(ss[0],nmark)[1];Y=core.physical(ss[-1],mapped)[1]
        dd=[np.stack([(core.physical(sp,n)[1]-core.physical(sm,n)[1])/(2*kk) for sm,sp,kk in pm[i][:nn]],axis=2) for n,i,nn in [(nmark,0,ns[0]),(mapped,-1,ns[1])]]
        for i,s in enumerate((1,-1)):
            dX=core.smooth_motion(Y,X,ww[i],s)[1];dY=core.smooth_motion(X,Y,ww[i],s)[1]
            z=np.zeros(npos);z[:ns[0]]=np.einsum('ni,nik->k',dX,dd[0]);z[cuts[1]:cuts[2]]=np.einsum('ni,nik->k',dY,dd[1]);z[N]=-.3
            add(-z[None],np.array([mag[i]-.3*diam-cfg['mark_slack']]),2)
        prog=linprog(np.r_[np.zeros(npos),1.,cfg['wg'],cfg['wm']],A_ub=csr_matrix(np.vstack(rows)),b_ub=rhs,
                     bounds=[(-cfg['physical_step'],cfg['physical_step'])]*N+[(None,None)]+[(0,None)]*3,method='highs')
        if not prog.success:break
        accept=False;warm=[pack(ch) for ch in charts]
        for scale in .5**np.arange(7):
            Pnew=P.copy()
            for k in range(3):Pnew[k,1:ns[k]+1]+=scale*prog.x[cuts[k]:cuts[k+1]]
            ns0,nc,nl,nd=states(Pnew,warm,cfg['refine_trial']);gg=geometry(ns0,False);cost=score(nl,gg)
            tries.append([j,scale,cost,*np.ptp(nl,axis=0),*gg[1],gg[2],min(gg[0])])
            if cost<score(lam,geo)-cfg['minimum'] and max(a[2] for a in nd)<max(.003,1.3*max(a[2] for a in diag)):
                P=Pnew;ss,charts,lam,diag=ns0,nc,nl,nd;accept=True;break
        if not accept:break
if __name__=='__main__':main()
