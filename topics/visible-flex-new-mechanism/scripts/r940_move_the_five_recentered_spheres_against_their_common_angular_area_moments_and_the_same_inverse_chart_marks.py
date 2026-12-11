"""A common rotation acts on all area moments and on the actual material inverse at the terminal sphere."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_change_the_actual_thick_spherical_worlds_using_the_recentered_uniformization_response_of_their_area_covariances as prev
core=prev.core;free=prev.free;joint=prev.joint;smooth=prev.smooth;base=prev.base


def rigid_match(x,y,weights):
    a,_,b=np.linalg.svd((x*weights[:,None]).T@y)
    return a@np.diag([1.,1.,np.linalg.det(a@b)])@b


class AreaSection:
    def __init__(self,world,chart,L):
        self.world=world;self.chart=chart;self.L=L
        self.n,self.frame,wn=smooth.gauss(37,78)
        self.y,D=chart.jets(self.n);ey=core.frames(self.y)
        A=ey.transpose(0,2,1)@D
        self.I=np.linalg.inv(A);self.round=wn*abs(np.linalg.det(A))
        G=self.local(world);self.invG=np.linalg.inv(G)
        self.density=np.sqrt(np.linalg.det(self.I.transpose(0,2,1)@G@self.I))
        self.mu=wn*np.sqrt(np.linalg.det(G));self.mu/=self.mu.sum()
        self.C=(self.y*self.mu[:,None]).T@self.y

    def local(self,sc):
        return self.frame.transpose(0,2,1)@core.physical(sc,self.n)[0]@self.frame

    def moments(self):
        H=smooth.basis(self.y,self.L)[0][:,4:]
        return self.mu@H

    def response(self,ds,order):
        y=self.y;mu=self.mu
        vectors,K,lam=prev.sphere_modes(y,order)
        n=len(y);shapes=len(ds);eta=np.empty((n,shapes));coeff=np.empty((len(lam),shapes))
        for j,(sm,sp,h) in enumerate(ds):
            dG=(self.local(sp)-self.local(sm))/(2*h)
            eta[:,j]=.5*np.einsum('nij,nji->n',self.invG,dG)
            S=(self.I.transpose(0,2,1)@dG@self.I)/self.density[:,None,None]
            S-=np.trace(S,axis1=1,axis2=2)[:,None,None]*np.eye(2)/2
            coeff[:,j]=np.einsum('n,nab,nabk->k',self.round,S,K,optimize=True)/lam
        v=vectors@coeff
        boost=-np.linalg.solve(np.eye(3)-self.C,np.einsum('n,nik->ik',mu,v+y[:,:,None]*eta[:,None,:]))
        v+=boost[None]-y[:,:,None]*(y@boost)[:,None,:]
        H,A,B=smooth.basis(y,self.L);grad=core.frames(y)@np.stack([A[:,4:],B[:,4:]],axis=1)
        Dh=np.einsum('n,nic,nis->cs',mu,grad,v,optimize=True)+(H[:,4:]-self.moments()).T@(mu[:,None]*eta)
        rot=np.einsum('n,nci->ci',mu,np.cross(y[:,None,:],grad.transpose(0,2,1)),optimize=True)
        def at(z):
            _,a,b=smooth.basis(z,order);f=core.frames(z)
            gm=np.stack([a[:,4:],b[:,4:]],axis=1)
            modes=np.concatenate([gm,np.stack([-gm[:,1],gm[:,0]],axis=1)],axis=2)
            return f@modes@coeff+boost[None]-z[:,:,None]*(z@boost)[:,None,:]
        return Dh,rot,at


class HarmonicRotations:
    def __init__(self,L):
        self.L=L;self.n=joint.sphere(2)[0]
        self.inverse=np.linalg.pinv(smooth.basis(self.n,L)[0][:,4:])
    def apply(self,m,R):
        return m@self.inverse@smooth.basis(self.n@R,self.L)[0][:,4:]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def get(s):return np.load(next(root.rglob(s)))
    metric_mode=bool(cfg.get('true_chart_metric_response'))
    if metric_mode:
        import r940_differentiate_both_physical_metric_eigenvalues_under_the_response_of_an_independently_fitted_centered_spherical_chart as chart_metric
        st=np.load(root/'accepted-physical-state'/'different-real-spheres-from-common-area-moments-and-the-same-material-correspondence.npz')
    else:st=get('new-physical-shapes-from-centered-uniformization-responses.npz')
    P=st['physical'].copy();axes=st['axes'];ll=cfg['moments']
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    marks=st if metric_mode else get('literal-physical-movie-and-its-registered-ends.npz')
    m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    quad,quadrature_weights=joint.quad(100);tab=m.tab(quad);B=free.first.last.RawGeometry(axes,quad).B;don=old['donor'];v=B@old['coeff'][0]
    _,_,reference_area,reference_mean,_=free.geo.moments(v,np.zeros_like(v),B@don,quadrature_weights,0.,0.,True)
    def section(c):return free.prev.Section(m,c,float(bal['offset']),tab,quadrature_weights,don,[reference_mean,reference_mean**2-4*np.pi*reference_area])
    times=np.arange(5)/4;mix=np.stack((1-times,times,4*times*(1-times)),axis=1)
    restart=root/'accepted-physical-state'
    saved_state=restart/'different-real-spheres-from-common-area-moments-and-the-same-material-correspondence.npz'
    if saved_state.exists():
        with np.load(saved_state) as saved:
            P=saved['physical'].copy()
            rec=saved['history'].tolist()
            tries=saved['tries'].tolist()
    else:
        rec=[];tries=[]
    worlds=[section(c) for c in mix@P];charts=[];L=cfg['degree']
    for j,sc in enumerate(worlds):
        if saved_state.exists():
            with np.load(restart/f'jointly-centered-and-rotated-physical-section-{j}.npz') as s:
                ch=base.Coordinates.__new__(base.Coordinates)
                ch.c=s['harmonic'].copy();ch.a=s['boost'].copy();ch.phase=s['gauge'].copy()
            ch.L=int(np.sqrt(len(ch.c)))-1;ch.anchor=smooth.gauss(48,103)[0]
        else:
            s=get('continued-centered-true-section-'+str(j)+'.npz')
            ch,_,_=prev.fit(sc,(s['harmonic'],s['boost'],s['gauge']),cfg,cfg['first_steps'])
        charts.append(ch)
    D=prev.movie.Diameter(m,joint.sphere(3)[0]);D.exchange(worlds[0]);diam=max(D.values(worlds[0]))
    guard=[core.ContactBank(axes) for _ in times]
    n0=core.normalize(marks['initial'] if metric_mode else marks['directions'])
    if metric_mode:
        dense_marks=joint.sphere(cfg['additional_marks'])[0]@Rotation.from_rotvec([.037,-.053,.077]).as_matrix()
        n0=np.vstack((n0,dense_marks))
    X=core.physical(worlds[0],n0)[1];target=charts[0].jets(n0)[0]
    search=joint.sphere(5)[0]@Rotation.from_rotvec([.063,-.017,.049]).as_matrix();tri=charts[-1].jets(search)[0];tree=cKDTree(tri)
    sample=core.physical(worlds[-1],search)[1]
    sectors=HarmonicRotations(ll);states=[AreaSection(sc,ch,ll) for sc,ch in zip(worlds,charts)]
    m0=states[0].moments();b0=states[-1].moments()
    blocks=[slice(l*l-4,(l+1)**2-4) for l in range(2,ll+1)]
    norms=np.array([np.sqrt(2*l+1) for l in range(2,ll+1)])
    def gaps(a,b):
        return np.array([np.linalg.norm(a[sl]-b[sl])/w for sl,w in zip(blocks,norms)])
    rotations=[np.eye(3),*Rotation.random(cfg['rotations'],random_state=4972).as_matrix()]
    for s0,st0 in [(states[0],states[-1])]:
        _,initial_axes=np.linalg.eigh(s0.C);_,terminal_axes=np.linalg.eigh(st0.C)
        rotations.extend(terminal_axes@np.diag([a,b,a*b*np.linalg.det(terminal_axes@initial_axes.T)])@initial_axes.T for a in (-1,1) for b in (-1,1))
    recovered=root/'saved-terminal-angle-search'/'terminal-rotation-search-with-the-same-physical-material-endpoints.json'
    if metric_mode:
        real=[[0.,0,[0.,0.],0.,0.]]
    elif recovered.exists():
        real=json.loads(recovered.read_text())
    else:
        coarse=[]
        for i,R in enumerate(rotations):
            Y=sample[tree.query(target@R.T)[1]]
            amps=[core.smooth_motion(X,Y,w,s)[0] for w,s in zip(marks['weights'],(1,-1))]
            val=gaps(m0,sectors.apply(b0,R)).max()
            coarse.append((val+cfg['mark_weight']*max(0.,.3*diam-min(amps)),val,i,min(amps)))
        chosen=list(dict.fromkeys([q[2] for q in sorted(coarse)[:cfg['true_trials']]]+[q[2] for q in sorted(coarse,key=lambda z:z[1])[:4]]))
        real=[]
        for ix in chosen:
            R=rotations[ix];wanted=target@R.T
            u,er=charts[-1].inverse(wanted,search[tree.query(wanted)[1]])
            if er>3e-8:continue
            Y=core.physical(worlds[-1],u)[1]
            ws=[free.weights(X,Y,s,420) for s in (1,-1)]
            amps=[core.smooth_motion(X,Y,w,s)[0] for w,s in zip(ws,(1,-1))]
            gap=gaps(m0,sectors.apply(b0,R)).max();price=gap+cfg['mark_weight']*max(0.,.3*diam+cfg['mark_slack']-min(amps))
            real.append((price,ix,amps,er,gap))
    assert real
    price,ix,amps,er,gap=min(real)
    endrot=rotations[ix];common=(m0+sectors.apply(b0,endrot))/2
    rotations5=[np.eye(3)]
    for i in (1,2,3):
        mx=states[i].moments()
        rotations5.append(min(rotations,key=lambda R:gaps(common,sectors.apply(mx,R)).max()))
    rotations5.append(endrot)
    if not saved_state.exists():
        for ch,R in zip(charts,rotations5):ch.phase=ch.phase@R
    if not metric_mode:
        (out/'terminal-rotation-search-with-the-same-physical-material-endpoints.json').write_text(json.dumps(real))
        print('SAME ROTATION FOR MOMENT SPECTRA AND ACTUAL SIGNED MARKS',min(real),'best moment only',min(real,key=lambda z:z[-1]),flush=True)
    training=joint.sphere(3)[0]@Rotation.from_rotvec([.026,.055,.079]).as_matrix()
    independent=joint.sphere(4)[0]@Rotation.from_rotvec([.03,-.057,.061]).as_matrix()
    def full(P,cs,exchange):
        ws=[section(c) for c in mix@P];qs=[AreaSection(x,y,ll) for x,y in zip(ws,cs)]
        mm=np.stack([q.moments() for q in qs]);tg=cs[0].jets(n0)[0]
        seeds=cs[-1].jets(search)[0]
        where,err=cs[-1].inverse(tg,search[cKDTree(seeds).query(tg)[1]])
        if not np.isfinite(err) or err>=3e-8:raise ArithmeticError(f'terminal inverse residual {err}')
        X,Y=core.physical(ws[0],n0)[1],core.physical(ws[-1],where)[1]
        weights=[free.weights(X,Y,s,500) for s in (1,-1)]
        amp=np.array([core.smooth_motion(X,Y,w,s)[0] for w,s in zip(weights,(1,-1))])
        if exchange:D.exchange(ws[0])
        diam=max(D.values(ws[0]));f=[]
        for g,x in zip(guard,ws):
            if exchange:g.separate(x,.1*diam+cfg['radius_slack'])
            f.append(min(g.budget(x)))
        gap=max(gaps(a,b).max() for i,a in enumerate(mm) for b in mm[:i+1])
        price=gap+cfg['mark_weight']*max(0.,.3*diam+cfg['mark_slack']-min(amp))+cfg['geom_weight']*max(0.,.1*diam+cfg['radius_slack']-min(f))
        if metric_mode:
            samples=[base.prices(x,y,training,cfg['density']) for x,y in zip(ws,cs)]
            scalar=base.fit_scalar(samples,cfg['density'])
            train_peak=max(np.abs(eig+(H@scalar)[:,None]).max() for eig,H,_ in samples)
            price+=cfg['metric_weight']*train_peak
        return price,gap,ws,qs,mm,where,weights,amp,diam,min(f),err
    ns=cfg['columns'];cuts=np.cumsum([0,*ns]);nphys=cuts[-1];nbody=nphys+12
    nscalar=(cfg['density']+1)**2 if metric_mode else 0;N=nbody+nscalar;dh=2e-6
    dirs=np.eye(49)[1:1+max(ns)]
    first=int(rec[-1][0]) if rec else 0
    if rec:rec.pop()  # The inherited end state is rechecked at the identical physical coefficients.
    # The angular basis is evaluated in a longitude frame away from its two coordinate poles.
    fitting_rays=joint.sphere(3)[0]@Rotation.from_rotvec([.026,.055,.079]).as_matrix()
    for step in range(first,cfg['steps']+1):
        cost,gap,ws,qq,mm,where,weights,amp,diam,rr,err=full(P,charts,True)
        train=[base.prices(x,y,fitting_rays,cfg['density']) for x,y in zip(ws,charts)]
        scalar=base.fit_scalar(train,cfg['density']);audit=joint.sphere(4)[0]@Rotation.from_rotvec([.03,-.057,.061]).as_matrix()
        evals=[base.prices(x,y,audit,cfg['density'])[:2] for x,y in zip(ws,charts)]
        metric=[np.abs(eig+(H@scalar)[:,None]).max() for eig,H in evals]
        rec.append([step,cost,gap,*amp,diam,rr,err,*metric])
        print('FULL MOMENTS TRUE ROTATIONS AND THE SAME REGISTERED SCALAR SPHERE',rec[-1],flush=True)
        member=('new-physical-spherical-worlds-from-chart-metric-and-material-advection.npz' if metric_mode
                else 'different-real-spheres-from-common-area-moments-and-the-same-material-correspondence.npz')
        np.savez_compressed(out/member,physical=P,axes=axes,profiles=mm,scalar=scalar,initial=n0,terminal=where,weights=weights,history=rec,tries=np.asarray(tries,dtype=float),times=times)
        for i,c in enumerate(charts):
            np.savez_compressed(out/(f'jointly-centered-and-rotated-physical-section-{i}.npz'),harmonic=c.c,boost=c.a,gauge=c.phase)
        if step==cfg['steps']:break
        pm=[[(section(x.c-dh*d),section(x.c+dh*d),dh) for d in dirs] for x in ws]
        tj=[q.response(p,cfg['response_degree']) for q,p in zip(qq,pm)]
        T=np.zeros((5,len(mm[0]),N+1))
        for i,(df,rot,_) in enumerate(tj):
            for k in range(3):T[i,:,cuts[k]:cuts[k+1]]=mix[i,k]*df[:,:ns[k]]
            if i:T[i,:,nphys+3*(i-1):nphys+3*i]=rot
        rows=[];rhs=[];nx=N+1
        def add(B,b,kind):
            mat=np.pad(B,((0,0),(0,3+int(metric_mode))));mat[:,nx+kind]=-1
            rows.append(mat);rhs.extend(np.atleast_1d(b))
        for i in range(5):
            for j in range(i):
                for sl,scale in zip(blocks,norms):
                    dr=(mm[i,sl]-mm[j,sl])/scale;val=np.linalg.norm(dr)
                    if val>1e-12:add((dr@(T[i,sl]-T[j,sl])/(scale*val))[None],[-val],0)
        dif=lambda values:np.stack([(values(y)-values(x))/(2*h) for x,y,h in pm[0][:ns[0]]],axis=1)
        Drows=np.zeros((len(D.values(ws[0])),nx));Drows[:,:ns[0]]=dif(D.values);Drows[:,N]=-1
        rows.append(np.pad(Drows,((0,0),(0,3+int(metric_mode)))));rhs.extend(diam-D.values(ws[0]))
        if metric_mode:
            for i,(world,ch) in enumerate(zip(ws,charts)):
                E,src,spin,H=chart_metric.components(world,ch,training,scalar,cfg['density'],pm[i],tj[i][2],check=(step==first and i in (0,4)))
                J=np.zeros((*E.shape,nx))
                for k in range(3):J[:,:,cuts[k]:cuts[k+1]]=mix[i,k]*src[:,:,:ns[k]]
                if i:J[:,:,nphys+3*(i-1):nphys+3*i]=spin[:,None,:]
                J[:,:,nbody:N]=H[:,None,:]
                for sign in (-1,1):
                    for which in (0,1):
                        low=np.argsort(sign*E[:,which])[-cfg['metric_active']:]
                        add(sign*J[low,which],-sign*E[low,which],3)
        for i,(g,x) in enumerate(zip(guard,ws)):
            need=.1*diam+cfg['radius_slack'];q=g.fields(g.small.B,x,need);J=np.zeros((*q.shape,nx))
            dg=np.stack([(g.fields(g.small.B,b,need)-g.fields(g.small.B,a,need))/(2*h) for a,b,h in pm[i]],axis=2)
            for k in range(3):J[:,:,cuts[k]:cuts[k+1]]=mix[i,k]*dg[:,:,:ns[k]]
            J[:,:,N]=.1*(g.fields(g.small.B,x,need+.0005)-q)/.0005;add(-J.reshape(-1,nx),q.ravel(),1)
        tg=charts[0].jets(n0)[0];_,Jend=charts[-1].jets(where)
        vm0=tj[0][2](tg)[:,:,:ns[0]];vm1=tj[-1][2](tg)[:,:,:ns[1]]
        basis=core.frames(where);gx=[]
        for j in range(2):
            xp=core.physical(ws[-1],core.normalize(where+dh*basis[:,:,j]))[1]
            xm=core.physical(ws[-1],core.normalize(where-dh*basis[:,:,j]))[1];gx.append((xp-xm)/(2*dh))
        transfer=np.stack(gx,axis=2)@np.linalg.solve(Jend.transpose(0,2,1)@Jend,Jend.transpose(0,2,1))
        def direct(k,n,i):return np.stack([(core.physical(y,n)[1]-core.physical(x,n)[1])/(2*h) for x,y,h in pm[i][:ns[k]]],axis=2)
        dX=direct(0,n0,0);dY=direct(1,where,-1)
        X=core.physical(ws[0],n0)[1];Y=core.physical(ws[-1],where)[1]
        spin=np.stack([np.cross(np.broadcast_to(q,tg.shape),tg) for q in np.eye(3)],axis=2)
        for j,sgn in enumerate((1,-1)):
            w=weights[j];grad0=core.smooth_motion(Y,X,w,sgn)[1];grad1=core.smooth_motion(X,Y,w,sgn)[1]
            row=np.zeros(nx)
            fn=lambda a,b:np.einsum('ni,nik->k',a,b)
            row[:ns[0]]=fn(grad0,dX)+fn(grad1,transfer@vm0)
            row[cuts[1]:cuts[2]]=fn(grad1,dY-transfer@vm1)
            row[nphys+9:nphys+12]=-fn(grad1,transfer@spin);row[N]=-.3
            add(-row[None],[amp[j]-.3*diam-cfg['mark_slack']],2)
        sol=linprog(np.r_[np.zeros(nx),1.,cfg['geom_weight'],cfg['mark_weight'],[cfg['metric_weight']] if metric_mode else []],A_ub=csr_matrix(np.vstack(rows)),b_ub=rhs,bounds=[(-cfg['physical_step'],cfg['physical_step'])]*nphys+[(-cfg['rotation_step'],cfg['rotation_step'])]*12+[(-.15,.15)]*nscalar+[(None,None)]+[(0,None)]*(3+int(metric_mode)),method='highs')
        if not sol.success:break
        accepted=False
        for scale in .5**np.arange(6):
            Pnew=P.copy()
            for j in range(3):Pnew[j,1:ns[j]+1]+=scale*sol.x[cuts[j]:cuts[j+1]]
            centered=[]
            for i,(c,x,q) in enumerate(zip(charts,mix@Pnew,qq)):
                y,_,diag=prev.fit(section(x),(c.c,c.a,c.phase),cfg,cfg['refit'])
                yy=y.jets(q.n)[0];y.phase=y.phase@rigid_match(yy,q.y,q.round)
                if i:y.phase=y.phase@Rotation.from_rotvec(scale*sol.x[nphys+3*(i-1):nphys+3*i]).as_matrix().T
                centered.append(y)
            try:
                trial=full(Pnew,centered,False)
            except (np.linalg.LinAlgError,ArithmeticError) as error:
                print('UNRESOLVED TRIAL ANGULAR INVERSE',step,float(scale),str(error),flush=True)
                tries.append([step,scale,None,None,None,None,None,None])
                continue
            tries.append([step,scale,trial[0],trial[1],*trial[7],trial[8],trial[9]])
            if trial[0]<cost-2e-6:
                P=Pnew;charts=centered;accepted=True;break
        if not accepted:break
if __name__=='__main__':main()
