"""Choose the relative spindle-cap motion by eliminating interior velocities and prescribing only the pole distance."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.linalg import lstsq
from scipy.sparse.linalg import lsmr
from scipy.spatial.transform import Rotation,RotationSpline

import r939_continue_the_actual_initial_spindle_metric_through_both_moving_polar_caps_with_registered_interior_chords as path
from scipy.special import ellipeinc,ellipkinc
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import Jet,cap_six

lib,ORD,tr=path.lib,path.ORD,path.tr
PRODUCT=(((0,0,1),),((0,1,1),(1,0,1)),((0,2,1),(2,0,1)),
         ((0,3,1),(1,1,2),(3,0,1)),((0,4,1),(1,2,1),(2,1,1),(4,0,1)),((0,5,1),(2,2,2),(5,0,1)))


def real_cap_six(S,h,theta,u):
    if h<=1:
        return cap_six(S,h,0.,theta,u)
    # The incomplete real branch exists when h|sin eta|<1 even for parameter m>1.
    a=Jet(theta,-1/S);v=Jet(u,0,1)
    ca,sa=a.cos(),a.sin();eta=(sa*v.cos()).asin()
    phi=(sa*v.sin()/ca).atan()/h
    sn=np.sin(eta.a[0]);cs=np.cos(eta.a[0]);m=h*h
    den=np.sqrt(1-m*sn*sn);beta=np.arcsin(h*sn)
    E=h*ellipeinc(beta,1/m)+(1-m)/h*ellipkinc(beta,1/m)
    length=eta.chain(E,den,-m*sn*cs/den)
    return np.stack(((S*length).a,(S*h*eta.cos()*phi.sin()).a,(S*h*(eta.cos()*phi.cos()-1)).a),axis=-1)


def multiply(w,y):
    return np.stack([sum(k*w[i,:,None]*y[j] for i,j,k in row) for row in PRODUCT])


def radial_gate(theta,side,S,lo,hi):
    x=np.clip((theta-lo)/(hi-lo),0.,1.)
    w=np.zeros((6,len(theta)))
    w[0]=1-x**3*(10+x*(-15+6*x))
    dx=-side/(S*(hi-lo))
    w[1]=-30*x*x*(1-x)**2*dx
    w[3]=-60*x*(1-x)*(1-2*x)*dx**2
    return w


def fit_rotation(X,Y):
    U,_,V=np.linalg.svd(Y.T@X)
    sign=np.linalg.det(U@V)
    return (U*np.array([1.,1.,1. if sign>0 else -1.]))@V


class CapData:
    def __init__(self):
        with np.load('spindle/input/movie-0.npz') as z, np.load('spindle/new/family-0-controls.npz') as caps:
            self.S,self.pole,self.inner=map(float,(z['S'],z['pole'],z['inner']))
            coeff=caps['coefficients'][:24].reshape(2,3,4)
            self.C=np.stack([z[f'C_{j}'][0] for j in range(2)])
            self.h=[];self.spin=[];self.phase=[]
            for j in range(2):
                h,ph,yaw=z[f'h_phase_yaw_{j}'][0]
                R=(Rotation.from_rotvec(coeff[j,0,:3])*Rotation.from_quat(z[f'quat_{j}'][0])*
                   Rotation.from_rotvec([0,0,ph+yaw]))
                self.h.append(float(h+coeff[j,0,3]));self.phase.append(float(ph));self.spin.append(R.as_matrix())
        self.ell=np.linalg.norm(self.C[1]-self.C[0])
        self.max_theta=self.inner+.15

    def jet(self,i,h,s,u):
        side=2*i-1
        theta=(self.pole-side*s)/self.S
        if h<=0 or not np.max(theta)<np.pi/2 or h*np.sin(np.max(theta))>=.995:
            raise ValueError('spindle parameter outside the regular donor extension')
        y=real_cap_six(self.S,h,theta,side*u-self.phase[i])@self.spin[i].T
        if not np.isfinite(y).all():raise ValueError(f'nonfinite real spindle jet at h={h}')
        y[1:3]*=side
        return y

    def admissible(self,params,B):
        for i in range(2):
            h=self.h[i]+params[5+i]
            if h<=.15 or h*np.sin(self.max_theta)>=.975 or self.inner/h>=np.pi-.025:
                return False
            d=np.sqrt(1-(h*np.sin(self.inner))**2)
            curv=np.array([h,1/h,h*np.cos(self.inner)/d,d/(h*np.cos(self.inner))])/self.S
            old=self.h[i];d0=np.sqrt(1-(old*np.sin(self.inner))**2)
            base=max(old,1/old,old*np.cos(self.inner)/d0,d0/(old*np.cos(self.inner)))/self.S
            if curv.max()>max(B,base+1e-8):return False
        return True


class Gauges:
    def __init__(self,z,caps,cfg):
        self.cap=caps;self.end=float(cfg['terminal_pole_gap'])
        times=z['times'];s=z['s']
        theta=(caps.pole-abs(s))/caps.S
        hards=[np.flatnonzero(((s>0)==bool(i))&(theta<.90*caps.inner)) for i in (0,1)]
        if min(map(len,hards))<6:raise ValueError('too few genuine cap points to construct the reference frames')
        raw=z['physical_world'];src=z['poles']
        initial=[raw[0,0,idx]-src[0,i] for i,idx in enumerate(hards)]
        rg=[];rn=[];frames=[];last=None
        for k,t in enumerate(times):
            R=fit_rotation(raw[k,0,hards[0]]-src[k,0],initial[0]) if k else np.eye(3)
            N=fit_rotation(initial[1],(raw[k,0,hards[1]]-src[k,1])@R.T) if k else np.eye(3)
            direction=R@(src[k,1]-src[k,0]);direction/=np.linalg.norm(direction)
            if k==0:last=np.eye(3)[np.argmin(abs(direction))]
            x=last-(last@direction)*direction;x/=np.linalg.norm(x)
            frame=np.column_stack((x,np.cross(direction,x),direction))
            last=x;rg.append(R);rn.append(N);frames.append(frame)
        self.rg=RotationSpline(times,Rotation.from_matrix(rg))
        self.rn=RotationSpline(times,Rotation.from_matrix(rn))
        self.heading=RotationSpline(times,Rotation.from_matrix(frames))
        self.arrays=dict(times=times,global_frames=np.stack(rg),northern_frames=np.stack(rn),heading_frames=np.stack(frames))

    def pose(self,t,params,ell):
        head=self.heading(t).as_matrix()
        vec=head@np.r_[params[:2]/self.cap.ell,1.]
        unit=vec/np.linalg.norm(vec)
        Rn=Rotation.from_rotvec(params[2:5]).as_matrix()@self.rn(t).as_matrix()
        return self.cap.C[0]+ell*unit,Rn

    def distance(self,t):return self.cap.ell+(self.end-self.cap.ell)*t


class Body:
    def __init__(self,z,gauges,cfg):
        self.z=z;self.g=gauges;self.cap=gauges.cap;self.cfg=cfg
        self.system=path.Spatial(z['s'],z['u'],z['physical_world'][0],cfg)
        self.Y0=self.system.initial;self.section=[]
        s,u=self.system.s,self.system.u
        discrepancy=[]
        for i in range(2):
            side=2*i-1;theta=(self.cap.pole-side*s)/self.cap.S
            ids=np.flatnonzero(theta<cfg['cap_join_end'])
            narrow=np.flatnonzero(theta[ids]<self.cap.max_theta)
            w=radial_gate(theta[ids],side,self.cap.S,self.cap.inner+.012,cfg['cap_join_end'])
            wsmall=radial_gate(theta[ids[narrow]],side,self.cap.S,self.cap.inner+.006,self.cap.max_theta)
            ref=self.cap.jet(i,self.cap.h[i],s[ids[narrow]],u[ids[narrow]])
            hard=theta[ids[narrow]]<self.cap.inner-.004
            if np.count_nonzero(hard)<3:raise ValueError('no true open-cap validation coordinates')
            centered=self.Y0[:,ids[narrow]].copy();centered[0]-=self.cap.C[i]
            discrepancy.append(np.max(abs(centered[:,hard]-ref[:,hard]),axis=(1,2)).tolist())
            self.section.append((ids,narrow,w,wsmall,ref))
        self.cap_errors=discrepancy
        allhard=(self.cap.pole-abs(s))/self.cap.S<self.cap.inner
        bdef=max((abs(b[allhard]).max() for b in self.system.B),default=0.)
        if bdef>1e-12:raise ValueError(f'an interior trial field reached a true hard cap: {bdef}')
        if not np.isfinite(discrepancy).all() or np.max(discrepancy)>5e-7:raise ValueError(f'physical hard-cap six-jet mismatch {discrepancy}')

    def raw(self,it,p,ell=None):
        z=self.z;s,u=self.system.s,self.system.u;t=float(z['times'][it])
        Rg=self.g.rg(t).as_matrix()
        live=z['physical_world'][it]@Rg.T
        live[0]+=self.cap.C[0]-Rg@z['poles'][it,0]
        ell=self.g.distance(t) if ell is None else ell
        Cn,Rn=self.g.pose(t,p,ell)
        C=np.stack((self.cap.C[0],Cn))
        out=live.copy()
        for i,(ids,nar,w,wh,ref) in enumerate(self.section):
            R=np.eye(3) if i==0 else Rn
            target=self.Y0[:,ids].copy();target[0]-=self.cap.C[i]
            if p[5+i]!=0:
                delta=self.cap.jet(i,self.cap.h[i]+p[5+i],s[ids[nar]],u[ids[nar]])-ref
                target[:,nar]+=multiply(wh,delta)
            target=target@R.T;target[0]+=C[i]
            out[:,ids]+=multiply(w,target-live[:,ids])
        normals=z['pole_normals'][0].copy();normals[1]=Rn@normals[1]
        return out,C,normals

    def columns(self,it,p,with_distance=False):
        step=self.cfg['pose_fd'];cols=[]
        if with_distance:
            ell=self.g.distance(float(self.z['times'][it]))
            cols.append((self.raw(it,p,ell+step)[0]-self.raw(it,p,ell-step)[0])/(2*step))
        for j in range(7):
            v=np.zeros(7);v[j]=step
            cols.append((self.raw(it,p+v)[0]-self.raw(it,p-v)[0])/(2*step))
        return np.stack(cols,axis=-1)


def strain_columns(P,vec,D,ids,weights):
    mats=[]
    for v,w in zip(vec,weights):
        Pv=(P[ids]@v[:,:,None])[:,:,0]
        dv=D[1,ids]*v[:,0,None,None]+D[2,ids]*v[:,1,None,None]
        mats.append(2*np.einsum('ni,nik->nk',Pv,dv)*w[:,None])
    return np.vstack(mats)


def choose_vectors(V,ids):
    a,b=V[ids,:,0],V[ids,:,1]
    return [a,b,(a+b)/np.sqrt(2),(a-b)/np.sqrt(2)]


def schur(body,out,report,save):
    sys=body.system;cfg=sys.cfg;P=lib.cap.tangent(sys.initial)
    idx=np.unique(np.linspace(0,len(P)-1,cfg['schur_points']).astype(int))
    A,_,_,V=sys.metric_rows(sys.initial,idx,False)
    A=sparse.vstack(A,format='csr');D=body.columns(0,np.zeros(7),True)
    vec=choose_vectors(V,idx)
    B=strain_columns(P,vec,D,idx,[np.ones(len(idx))]*4)
    coef,_,rank,sigma=lstsq(A.toarray(),-B,cond=1e-10,lapack_driver='gelsd')
    R=A@coef+B
    free,_,rank2,sigma2=lstsq(R[:,1:],-R[:,0],cond=1e-10,lapack_driver='gelsd')
    vel=np.r_[1.,free];res=R@vel;c=coef@vel
    # Check the same selected physical velocity on every original input node.
    ids=np.arange(len(P));As,_,_,V=sys.metric_rows(sys.initial,ids,False)
    Bfull=strain_columns(P,choose_vectors(V,ids),D,ids,[np.ones(len(ids))]*4)
    rr=sparse.vstack(As)@c+Bfull@vel
    theta=(body.cap.pole-abs(sys.s))/body.cap.S;hard=theta<body.cap.inner-.004
    info=dict(points=len(idx),columns=A.shape[1],rank=int(rank),other_pose_rank=int(rank2),hard_nodes=int(hard.sum()),
              reduced_singular_values=np.linalg.svd(R/np.sqrt(len(R)),compute_uv=False).tolist(),
              unit_separation_velocity=vel.tolist(),peak_fit=float(abs(res).max()),rms_fit=float(np.mean(res**2)**.5),
              peak_full=float(abs(rr).max()),rms_full=float(np.mean(rr**2)**.5),
              true_hard_cap_strain_rate=float(abs(rr.reshape(4,-1)[:,hard]).max()),
              fixed_other_pose_rms=float(np.mean(R[:,0]**2)**.5))
    report['schur']=info
    np.savez_compressed(out/'eight-polar-velocity-responses.npz',material_indices=idx,interior_responses=coef,
             reduced_loads=R,chosen_velocity=vel,chosen_interior_velocity=c,full_residual=rr,interior_singular=sigma)
    save();print('FREE_POLAR_POSE_SCHUR',json.dumps(info),flush=True)
    return free,c


def linear_system(body,it,p,c,Y):
    sys=body.system;cfg=sys.cfg
    D=body.columns(it,p);P=lib.cap.tangent(Y)
    e,V=sys.eps(Y)
    ids=np.unique(np.r_[np.arange(0,len(P),cfg['sample_stride']),np.argsort(abs(e).max(axis=1))[-100:]])
    rows,values,_,_=sys.metric_rows(Y,ids)
    vectors=choose_vectors(V,ids);top=max(float(abs(e[ids]).max()),.002)
    weights=[]
    for v in vectors:
        pv=(P[ids]@v[:,:,None])[:,:,0]
        weights.append(.4+2.6*(abs(np.sum(pv*pv,axis=1)-1)/top)**2)
    J=strain_columns(P,vectors,D,ids,weights)
    grade=[sparse.hstack((sparse.vstack(rows),sparse.csr_matrix(J)),format='csr')]
    target=[np.concatenate(values)]
    K,Vk,_,I,N=lib.md.core.prev.shape.principal(Y)
    bends,rhs=sys.curvature_rows(Y);derivs=[]
    for j,sign in ((0,-1.),(1,1.)):
        v=sign*K[:,j];ids=np.flatnonzero(v>cfg['curvature_soft'])
        if not len(ids):continue
        a,b=Vk[ids,:,j].T;Pv=(P[ids]@Vk[ids,:,j,None])[:,:,0]
        acc=a[:,None]**2*Y[3,ids]+2*(a*b)[:,None]*Y[4,ids]+b[:,None]**2*Y[5,ids]
        T=np.linalg.solve(I[ids],tr(P[ids])@acc[:,:,None])[:,:,0]
        accd=D[3,ids]*a[:,None,None]**2+D[4,ids]*(2*a*b)[:,None,None]+D[5,ids]*b[:,None,None]**2
        accd-=D[1,ids]*T[:,0,None,None]+D[2,ids]*T[:,1,None,None]
        tangent=D[1,ids]*a[:,None,None]+D[2,ids]*b[:,None,None]
        derivs.append(cfg['curvature_weight']*(sign*np.einsum('ni,nik->nk',N[ids],accd)-
                       2*v[ids,None]*np.einsum('ni,nik->nk',Pv,tangent)))
    if bends:
        grade.append(sparse.hstack((sparse.vstack(bends),sparse.csr_matrix(np.vstack(derivs))),format='csr'))
        target.append(np.concatenate(rhs))
    zeros=sparse.csr_matrix((sys.smooth.shape[0],7))
    grade.append(sparse.hstack((cfg['path_regularization']*sys.smooth,zeros),format='csr'))
    target.append(-cfg['path_regularization']*(sys.smooth@c))
    grade.append(sparse.diags(np.r_[np.full(sys.D,cfg['path_ridge']),cfg['parameter_ridge']*np.ones(7)]))
    target.append(-np.r_[cfg['path_ridge']*.13*c,cfg['parameter_ridge']*.12*p])
    return sparse.vstack(grade,format='csr'),np.concatenate(target)


def rank_score(summary,cfg):
    return path.merit(summary,cfg)+cfg['contact_weight']*max(0.,summary['ball'])


def evaluate(body,it,p,c):
    raw,poles,normals=body.raw(it,p)
    Y=body.system.jets(raw,c)
    return Y,poles,normals,body.system.summary(Y,poles,normals,True)


def solve(body,cfg,out,report,save):
    sys=body.system;times=body.z['times'];zero=np.zeros(7);zeros=np.zeros(sys.D)
    schur_p,schur_c=schur(body,out,report,save)
    selected=np.unique(np.r_[np.arange(0,len(times),cfg['station_stride']),len(times)-1]).astype(int)
    controls=[zeros];params=[zero];clock=times[selected];start=evaluate(body,0,zero,zeros)[3]
    if start['e']>3e-8:raise ValueError('the initial true induced metric changed')
    report['first']=start;save()
    previous=0.
    for it in selected[1:]:
        t=float(times[it]);c=controls[-1].copy();p=params[-1].copy()
        _,_,_,a=evaluate(body,it,p,c);before=a
        # Use the infinitesimal polar solution as an actual finite trial on the first interval.
        warm=None
        if previous==0:
            delta=body.g.distance(t)-body.cap.ell
            for frac in (1.,.3,.08):
                trial=p+delta*frac*schur_p
                if not body.cap.admissible(trial,cfg['bend_gate']):continue
                cc=c+delta*frac*schur_c
                Y,_,_,check=evaluate(body,it,trial,cc)
                if rank_score(check,cfg)<rank_score(a,cfg):
                    p,c,a=trial,cc,check;warm=frac;break
        row=dict(t=t,pole_gap=body.g.distance(t),transported=before,schur_fraction=warm,steps=[])
        for j in range(cfg['path_sweeps']):
            Y,_,_,a=evaluate(body,it,p,c)
            M,b=linear_system(body,it,p,c,Y)
            ns=np.maximum(np.asarray(M.power(2).sum(axis=0)).ravel()**.5,.008)
            sol=lsmr(M@sparse.diags(1/ns),b,atol=3e-6,btol=3e-6,maxiter=cfg['path_iterations'])
            v=sol[0]/ns;dc=v[:sys.D];dp=v[sys.D:]
            mx=max(np.linalg.norm(dc.reshape(3,-1).T,axis=1).max()/cfg['velocity_trust'],
                   np.max(np.abs(dp)/np.asarray(cfg['pose_limits'])),1.)
            dc/=mx;dp/=mx
            best=rank_score(a,cfg);winner=None
            rec=dict(trials=[],selected=None,krylov=int(sol[2]))
            for frac in cfg['line_search']:
                pp,cc=p+frac*dp,c+frac*dc
                if not body.cap.admissible(pp,cfg['bend_gate']):
                    rec['trials'].append(dict(a=frac,cap_domain=False));continue
                _,_,_,v=evaluate(body,it,pp,cc);value=rank_score(v,cfg)
                rec['trials'].append(dict(a=frac,score=value,e=v['e'],k=v['k'],ball=v['ball']))
                if value<best-1e-8:
                    winner=pp,cc,v;best=value;rec['selected']=frac
            row['steps'].append(rec)
            if winner is None:break
            p,c,a=winner
        controls.append(c);params.append(p);previous=t
        row['final']=a;row['shape_h']=(np.asarray(body.cap.h)+p[5:]).tolist()
        report['stations'].append(row)
        np.savez_compressed(out/'free-polar-pose-path.npz',clock=clock[:len(params)],pose=np.stack(params),
                           interior=np.stack(controls),**body.g.arrays)
        save();print('REAL_POLE_DISTANCE_STATION',json.dumps(dict(t=t,pole_gap=row['pole_gap'],e=a['e'],k=a['k'],
                     ball=a['ball'],h=row['shape_h'],accepted=sum(r['selected'] is not None for r in row['steps']))),flush=True)
    def pick(t):
        i=min(max(0,np.searchsorted(clock,t,side='right')-1),len(clock)-2)
        w=(t-clock[i])/(clock[i+1]-clock[i]);q=w**3*(10+w*(-15+6*w))
        return (1-q)*np.asarray(params[i])+q*np.asarray(params[i+1]),(1-q)*controls[i]+q*controls[i+1]
    return pick


def run(cfg,out):
    rep=dict(source=cfg['shoot_source'],stations=[],families=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save();cap=CapData();cfg['deform_end']=min(cfg['deform_end'],cap.pole-cap.S*cap.inner-.012);z=lib.ray.patch.portable.arrays(Path('pathworld')/cfg['shoot_training'])
    g=Gauges(z,cap,cfg);body=Body(z,g,cfg)
    rep['input']=dict(S=cap.S,pole=cap.pole,inner=cap.inner,h=cap.h,initial_true_pole_distance=float(cap.ell),
        prescribed_terminal=cfg['terminal_pole_gap'],hard_six_recovery=body.cap_errors,
        true_hard_boundary=cap.pole-cap.S*cap.inner)
    save();print('INITIAL_POLAR_REGISTRATION_CHECK',json.dumps(rep['input']),flush=True)
    pick=solve(body,cfg,out,rep,save)
    for tag,file in enumerate([cfg['shoot_training']]+cfg['shoot_held']):
        b=body if tag==0 else Body(lib.ray.patch.portable.arrays(Path('pathworld')/file),g,cfg)
        track=[];world=[];poles=[];normals=[]
        for it,t in enumerate(b.z['times']):
            pp,cc=pick(t); Y,C,N,a=evaluate(b,it,pp,cc)
            world.append(Y);poles.append(C);normals.append(N);track.append(dict(t=float(t),**a,
                       pole_gap=float(np.linalg.norm(C[1]-C[0]))))
        summary=dict(layout=file,times=len(track),e=max(q['e'] for q in track),k=max(q['k'] for q in track),
                     ball=max(q['ball'] for q in track),terminal_gap=track[-1]['pole_gap'])
        rep['families'].append(dict(rows=track,summary=summary,hard_six_recovery=b.cap_errors));save()
        np.savez_compressed(out/f'free-polar-initial-metric-{tag}.npz',times=b.z['times'],s=b.system.s,u=b.system.u,
                    jets=np.stack(world),G=b.system.G,poles=np.stack(poles),pole_normals=np.stack(normals))
        print('FREE_POLAR_FULL_TIME_LAYOUT',json.dumps(summary),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
