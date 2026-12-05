"""A Cartesian gradient and covariant Hessian projection on the new thick initial spindle."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
import r939_close_the_actual_six_boundary_pose_equations_before_correcting_gauss_codazzi_on_the_compactly_repaired_initial_spindle as strong
import r939_transport_the_moving_waist_to_the_spinning_eccentric_screw_caps_by_a_global_world_coordinate_frame_velocity_with_a_stopped_smooth_inverse as foot

b=strong.b
disk=b.disk
Jet=disk.Jet
SIG=np.array([1.,1.,-1.])


def base_shape(op,c,x,u,W,wa,angle):
    p,n=W.shape[1:3];xs,us=np.meshgrid(x,u,indexing='ij')
    px=strong.warp(W).reshape(6,-1,3);coll=b.disk.vectors(px);s=op.end+1.24*x
    limit=op.end+1.24*x[1+c['bvp']['ring']]
    d=.036;q=np.clip((s-limit)/d,0.,1.);sp=np.where(s<limit,s,limit+d*(q-q**4*(2.5-3*q+q*q)))
    f1=np.where(s<0.,0.,1-q**3*(10-15*q+6*q*q));f2=-1.24/d*30*q*q*(1-q)**2
    D=op.shoulder((np.maximum(0.,sp)-op.end)/1.24,u,wa)
    old=D[1].copy();D[1]*=f1[:,None,None];D[3]=D[3]*f1[:,None,None]**2+old*f2[:,None,None]
    D[4]*=f1[:,None,None]
    low=strong.warp(W+D).reshape(6,-1,3)
    # Recover the material point on the original spherical donor from the
    # original physical XYZ. Its smooth stopped continuation is used off the cap.
    origin=foot.PhysicalFrame(0.,c['fit'],80)
    active=px[0,:,2]>.04;high=low.copy()
    old=disk.MovingDisk(0.,c['fit'],36);new=b.pose_disk(op.t,c)
    for ids in np.array_split(np.flatnonzero(active),max(1,int(active.sum()/800))):
        if not len(ids):continue
        unit=origin.material_foot(px[:,ids]);e=[-unit[1]*v for v in unit];e[1]=e[1]+1
        a=disk.dot(e,e).sqrt();e=[w/a for w in e];f=disk.cross(unit,e)
        def frame(o):
            Y,fr=o.chart(unit,[e,f]);Y=[xx+yy for xx,yy in zip(disk.rotate(o.O,[v-w for v,w in zip(Y,o.origin)]),o.P)]
            return Y,fr+[disk.cross(*fr)]
        xold,E=frame(old);xnew,F=frame(new)
        delta=[v-w for v,w in zip(disk.vectors(px[:,ids]),xold)]
        high[:,ids]=disk.pack([w+v for w,v in zip(xnew,disk.relative_frame(E,F,delta))])
    w=disk.flow.step((coll[2]-.042)/(.919-.042))
    out=disk.pack([v+w*(t-v) for v,t in zip(disk.vectors(low),disk.vectors(high))])
    return out.reshape(W.shape)


class Chart:
    def __init__(self,x,u,W,Y0,c):
        self.x=x;self.u=u;self.shape=W.shape;self.W=W.reshape(6,-1,3);self.Y0=Y0.reshape(6,-1,3)
        self.ng=len(x)*len(u);w=self.W
        self.geom=b.geom(W)
        self.C=self.geom['C'].reshape(-1,2,2);self.gamma=self.geom['gamma'].reshape(-1,3,2)
        self.N=self.geom['N'].reshape(-1,3);self.II=self.geom['II'].reshape(-1,3)
        self.G=self.geom['G'].reshape(-1,2,2)
        self.P=np.moveaxis(w[1:3],0,1)
        nr,na=c['spatial_basis'];Z=Jet(w[:,:,2]);z0,z1=.042,.925
        s=(Z-z0)/(z1-z0);keep=(s.x[0]>0)&(s.x[0]<1);self.keep=keep
        # All nonzero basis functions have support strictly between the two protected bodies.
        if np.any(np.hypot(w[0,keep,0],w[0,keep,1])<.2):raise ArithmeticError('Physical bearing left its safe chart')
        idx=np.flatnonzero(keep);B=disk.flow.argument(Jet(w[:,idx,1]),Jet(w[:,idx,0]))
        s=s.take(idx)
        knots=np.r_[np.zeros(6),np.arange(1,nr)/(nr),np.ones(6)]
        shape=BSpline(knots,np.eye(len(knots)-6),5)
        rows=[s.compose(shape(s.x[0])[:,j],shape(s.x[0],1)[:,j],shape(s.x[0],2)[:,j]) for j in range(3,len(knots)-9)]
        ang=[Jet.constant(np.ones(len(idx)))]
        for k in range(1,na+1):ang.extend((k*B).sincos())
        items=[(f*g).x for f in rows for g in ang];m=len(items);self.m=m
        self.A=np.zeros((6,self.ng,m));self.A[:,idx]=np.stack(items,axis=-1)
        self.d=self.A[[1,2]].transpose(1,0,2)
        self.H=self.A[[3,4,5]].transpose(1,0,2)
        self.Cov=self.H-self.gamma@self.d
        self.uv=np.broadcast_to((x>=c['x_lower']-1.e-12)[:,None]&(x<=1.+1e-12)[:,None],W.shape[1:3]).ravel()
        raw=np.r_[np.diff(x)[0],np.diff(x)]+np.r_[np.diff(x),np.diff(x)[-1]]
        self.weight=np.sqrt((raw[:,None]*self.geom['area']).ravel())
        v=self.weight[self.uv];self.weight/=np.sqrt(np.mean(v*v))
        # Keep true thin fronts visible in the numerical objective.
        self.weight=np.where(self.uv,np.maximum(.25,self.weight),0.)

    def actual(self,K):return self.Y0+np.einsum('qnc,ci->qni',self.A,K,optimize=True)

    def scale_second(self,form):
        f=form[:,[0,1,1,2]].reshape(len(form),2,2,-1)
        a=np.einsum('nki,nijm,nlj->nklm',self.C,f,self.C,optimize=True)
        return np.stack((a[:,0,0],np.sqrt(2.)*a[:,0,1],a[:,1,1]),axis=1)


def sample(v,s,u,x,theta):
    i=np.clip(np.searchsorted(s,x,side='right')-1,0,len(s)-2);f=np.clip((x-s[i])/(s[i+1]-s[i]),0,1)
    V=(1-f[:,None,None])*v[i].reshape(len(x),len(u),-1)+f[:,None,None]*v[i+1].reshape(len(x),len(u),-1)
    return b.modes(V,u,theta)


def linear(chart,ff,c):
    x,u=chart.x,chart.u
    R=sample(ff['rotations'],ff['x'],ff['u'],x,u).reshape(-1,3,3)
    left,sv,right=np.linalg.svd(R);left[:,:,-1]*=np.linalg.det(left@right)[:,None];R=left@right
    h=chart.II+sample(ff['forms'],ff['x'],ff['u'],x,u).reshape(-1,3)
    tar1=np.einsum('nij,nkj->nki',R,chart.P)
    tar2=h[:,:,None]*b.mv(R,chart.N)[:,None,:]
    D=chart.Y0[1:3].transpose(1,0,2);H=chart.Y0[3:].transpose(1,0,2)-chart.gamma@D
    B1=chart.C@chart.d;rhs1=chart.C@(tar1-D)
    B2=chart.scale_second(chart.Cov);rhs2=chart.scale_second(tar2-H)
    t=c['covariant_projection'];w=chart.weight[:,None,None]
    AA=np.concatenate((w*B1,w*t*B2),axis=1);BB=np.concatenate((w*rhs1,w*t*rhs2),axis=1)
    A=AA.reshape(-1,chart.m);D=BB.reshape(-1,3)
    lhs=A.T@A;K=np.linalg.solve(lhs+np.eye(chart.m)*1e-6,A.T@D)
    return K,dict(original=float(np.linalg.norm(D)),projected=float(np.linalg.norm(A@K-D)),min_frame_sigma=float(sv.min()))


def tensor(Y):
    T=Y[[1,2]].transpose(1,0,2);G=T@b.trans(T);ar=np.cross(Y[2],Y[1]);area=np.linalg.norm(ar,axis=-1)
    N=ar/np.maximum(area[:,None],1e-15);A=Y[3:].transpose(1,0,2)
    II=b.mv(A,N);form=II[:,[0,1,1,2]].reshape(-1,2,2)
    return T,G,area,N,A,form


def neighbors(Y,N,r):
    n=len(N);X=Y[0];cloud=np.r_[X,X*SIG];tree=cKDTree(cloud)
    items=[]
    for side in (-1,1):
        Z=X+side*r*N;d,j=tree.query(Z);ix=np.argsort(d)[:96]
        ix=ix[d[ix]<r*1.005];i=ix;j=j[ix];gap=1-d[ix]/r
        items.append((side,i,j,gap))
    return items


def residual(A,K,c,jac):
    Y=A.actual(K);T,G,area,N,acc,form=tensor(Y)
    if np.min(area)<=1e-10:raise ArithmeticError('Nonregular Cartesian candidate')
    B=1/.29629;r=.29629;sqrt2=np.sqrt(2.)
    mu,V=np.linalg.eigh(A.C@G@b.trans(A.C));Jt=b.trans(A.C)@V
    if mu.min()<1.e-10:raise ArithmeticError('Singular material spectrum')
    CC=np.linalg.inv(np.linalg.cholesky(G));cur,E=np.linalg.eigh(CC@form@b.trans(CC));Jc=b.trans(CC)@E
    roll=neighbors(Y,N,r);m=A.m;parts=[];cols=[];wi=A.weight
    def add(raw,dRaw,sc,focus):
        take=np.flatnonzero(A.uv);w=sc*wi[take]/np.sqrt(len(take))
        row=raw[take]*w[:,None];parts.append(row.ravel())
        if jac:cols.append((w[:,None,None,None]*dRaw[take]).reshape(row.size,3*m))
        q=np.linalg.norm(raw[take],axis=1)
        choose=take[np.argsort(q)[-min(96,len(take)):]]
        if not len(choose):return
        w=sc*focus/np.sqrt(len(choose));parts.append((w*raw[choose]).ravel())
        if jac:cols.append((w*dRaw[choose]).reshape(-1,3*m))
    log=.5*np.log(mu)
    # Express the log-tensor and its derivative in the current orthonormal
    # eigenframe. The norm is frame-invariant, including at multiple roots.
    raw=np.c_[log[:,0],0*log[:,0],log[:,1]]
    dt=None
    if jac:
        DF=b.trans(Jt)@A.d;D=b.trans(Jt)@T;dm=mu[:,1]-mu[:,0];ll=np.empty_like(dm)
        ok=dm>1e-7*mu[:,1];ll[ok]=np.log1p(dm[ok]/mu[ok,0])/dm[ok];ll[~ok]=2/(mu[~ok,0]+mu[~ok,1])
        d0=DF[:,0,:,None]*D[:,0,None,:]/mu[:,0,None,None]
        d1=DF[:,1,:,None]*D[:,1,None,:]/mu[:,1,None,None]
        off=(.5*sqrt2*ll[:,None,None])*(DF[:,0,:,None]*D[:,1,None,:]+DF[:,1,:,None]*D[:,0,None,:])
        dt=np.stack((d0,off,d1),axis=1)
    add(raw,dt,c['metric'],c['focus'])
    raw=np.maximum(0.,abs(cur)/B-1.);dc=None
    if jac:
        a,e=Jc[:,0],Jc[:,1];coef=np.stack((a*a,2*a*e,e*e),axis=-1)
        gam=np.linalg.solve(G,T@b.trans(coef@acc))
        den=coef@A.H-b.trans(gam)@A.d
        df=b.trans(Jc)@A.d;Vv=b.trans(Jc)@T
        dc=(np.sign(cur)*(raw>0)/B)[:,:,None,None]*(den[:,:,:,None]*N[:,None,None,:]-2*cur[:,:,None,None]*df[:,:,:,None]*Vv[:,:,None,:])
    add(raw,dc,c['curvature'],c['focus'])
    for side,i,j,gap in roll:
        if not len(i):continue
        nr=A.ng;ii=j%nr;sig=np.where((j>=nr)[:,None],SIG,np.ones(3))
        center=Y[0,i]+side*r*N[i];v=b.unit(center-sig*Y[0,ii]);w=c['ball']/np.sqrt(len(i))
        parts.append(w*np.maximum(0.,gap))
        if jac:
            e=np.linalg.solve(G[i],b.mv(T[i],v)[...,None])[...,0]
            normal=np.einsum('na,nam->nm',e,A.d[i])[:,:,None]*N[i,None,:]
            db=(A.A[0,ii,:,None]*(sig*v)[:,None,:]-A.A[0,i,:,None]*v[:,None,:])/r+side*normal
            cols.append((w*(gap>0)[:,None,None]*db).reshape(len(i),-1))
    if c.get('terminal',False):
        rad=np.linalg.norm(Y[0],axis=-1);ids=np.argsort(rad)[-240:]
        w=c['radius']/np.sqrt(len(ids));parts.append(w*np.maximum(0.,rad[ids]-1.35))
        if jac:
            jradius=(rad[ids]>1.35)[:,None,None]*A.A[0,ids,:,None]*(Y[0,ids,:]/np.maximum(rad[ids,None],1e-15))[:,None,:]
            cols.append(w*jradius.reshape(len(ids),-1))
    w=c['regularization']/np.sqrt(K.size);parts.append((w*K).ravel())
    if jac:cols.append(w*np.eye(K.size))
    report=dict(mu=[float(mu.min()),float(mu.max())],curvature=[float(cur.min()),float(cur.max())],minimum_area=float(area.min()),
                ball=[float(np.max(gap)) if len(gap) else 0. for _,i,j,gap in roll])
    return np.concatenate(parts),np.concatenate(cols) if jac else None,report


def optimize(A,K,c):
    hist=[];damp=3e-3
    def actual_score(K):
        Y=A.actual(K)
        if c.get('terminal',False):Y=disk.reading.compression(Y,1.36,1.42)
        T,G,ar,N,acc,form=tensor(Y);eig=np.linalg.eigvalsh(A.C@G@b.trans(A.C))
        C=np.linalg.inv(np.linalg.cholesky(G));cur=np.linalg.eigvalsh(C@form@b.trans(C))
        a=np.max(abs(np.log(np.maximum(eig,1e-14))),axis=1)
        k=np.maximum(0.,np.max(abs(cur),axis=1)*.29629-1)
        roll=neighbors(Y,N,.29629)
        ball=sum(np.mean(np.maximum(0.,gap)**2) for _,ii,jj,gap in roll if len(ii))
        return float(np.mean(np.sort(a)[-128:]**2)+.3*np.mean(np.sort(k)[-128:]**2)+.8*ball)
    gate=actual_score(K)
    for i in range(c['iterations']):
        rr,J,stats=residual(A,K,c,True);start=rr@rr;lhs=J.T@J;rhs=-J.T@rr
        diagonal=np.maximum(np.diag(lhs),.025)
        if i==0:
            direction=np.random.default_rng(957).normal(size=K.shape);direction/=np.linalg.norm(direction)
            w=1.e-7
            def scalar(v):
                a=residual(A,v,c,False)[0];return a@a
            real=(scalar(K+w*direction)-scalar(K-w*direction))/(2*w);linear=2*rr@(J@direction.ravel())
            stats['directional_objective_derivative']=[float(real),float(linear),float(abs(real-linear)/max(1.,abs(linear)))]
        best=None
        for k in range(3):
            d=np.linalg.solve(lhs+damp*np.diag(diagonal),rhs).reshape(K.shape);d*=min(1.,.10/max(np.linalg.norm(d,axis=1).max(),1.e-15))
            for step in (1.,.57,.29,.13,.06,.025):
                z=K+step*d
                try:q=residual(A,z,c,False)[0];value=q@q
                except (ArithmeticError,np.linalg.LinAlgError):continue
                if value<start-1.e-11:
                    real=actual_score(z)
                    if real<=gate+1e-8:
                        best=[z,float(value),step,real];break
            if best is not None:damp=max(damp*.55,1e-6);break
            damp*=7
        hist.append(dict(iteration=i,before=float(start),accepted=None if best is None else best[1:],stats=stats))
        if best is None:break
        K=best[0];gate=best[3]
    return K,hist


def main(a,c):
    start=time.perf_counter();out=dict(status='computing',frames=[],geometry='compactly expanded shared initial sphere')
    def save():
        out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    for t0 in c['bvp']['times']:
        t=float(t0);op=b.Openings(a,t,c);cn=dict(c['physical_fit'],terminal=t==1.);charts=[]
        for name in ('work','held'):
            x,u,W,wa=b.load_geometry(a,name,t);c['x_lower']=float(x[1+c['bvp']['ring']]);Y0=base_shape(op,c,x,u,W,wa,None)
            charts.append(Chart(x,u,strong.warp(W),Y0,c))
        with np.load(a.input/'prior'/c['prior_controls'][str(t)]['name']) as f:
            fields={k:f[k] for k in ('x','u','rotations','forms')}
        A,B=charts
        K,stat=linear(A,fields,c);frame=dict(t=t,projection=stat,evaluations=[]);out['frames'].append(frame);save()
        def read(tag,K):
            row=dict(tag=tag,fields=[]);frame['evaluations'].append(row)
            row['coefficients']=b.save_npz(a.out/f'physical-covariant-{t}-{tag}.npz',K=K)
            for name,g in zip(('work','held'),charts):
                W=g.W.reshape(g.shape);Y=g.actual(K).reshape(g.shape)
                # The physical gate and the full signed curvatures are read again after the terminal cap.
                if t==1.:Y=disk.reading.compression(Y.reshape(6,-1,3),1.36,1.42).reshape(g.shape)
                rep=b.metrics(W,Y,g.x,g.u);i,j=np.unravel_index(rep['worst_bend_point'],g.shape[1:3])
                row['fields'].append(dict(layout=name,measure=rep,peak=[float(g.x[i]),float(g.u[j])],file=b.save_npz(a.out/f'physical-world-{t}-{tag}-{name}.npz',x=g.x,u=g.u,W=Y)))
            save()
        read('two-donors',np.zeros_like(K));read('covariant-projection',K)
        k0=np.zeros_like(K);o=residual(A,K,cn,False)[0];oo=residual(A,k0,cn,False)[0]
        if oo@oo<o@o:K=k0;frame['selected']='two-donors'
        else:frame['selected']='covariant-projection'
        K,trace=optimize(A,K,cn);frame['trace']=trace;read('direct-spectrum-and-balls',K)
    out['status']='complete';save()


if __name__=='__main__':
    q=argparse.ArgumentParser()
    for k in ('input','out','config'):q.add_argument('--'+k,type=Path,required=True)
    a=q.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
