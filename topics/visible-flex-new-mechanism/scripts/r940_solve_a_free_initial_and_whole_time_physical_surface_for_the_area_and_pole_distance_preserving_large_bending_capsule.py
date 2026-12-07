"""A joint complete-surface physical search starting from the proven large visible equal-area capsule."""
import json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree,ConvexHull,distance
from scipy.sparse.linalg import LinearOperator,lsmr
import clarabel
from capsule import data,chart,poles,alpha,DIST,ELL,H,R0
from ambient_basis import WholeAmbientBasis,farthest_indices
from metric_kernel import BinaryLogMetric
from geometry_rows import RawGeometryInequalities

DBAR=9.6008;R=DBAR/10;NANCHOR=5
TIME=CubicSpline(np.linspace(0.,1.,NANCHOR),np.eye(NANCHOR),axis=0,bc_type='natural')
def grid(nq,nu,shift):
    q=((np.arange(nq)+.38+shift*.21)/nq-.5)*DIST
    u=2*np.pi*(np.arange(nu)+.14+shift*.31)/nu
    a,b=np.meshgrid(q,u,indexing='ij')
    return np.stack([a.ravel(),b.ravel()],axis=1)
def sections():
    periods=np.linspace(0,1,17)
    extra=[]
    for h in periods:
        a,L,K,k=data(h)
        for s in (L/2-1.7*ELL,L/2-ELL,L/2):
            v=s-a*alpha(s,L,k)
            for side in (-1,1):
                extra.extend([[side*v,u] for u in np.linspace(0,2*np.pi,12,endpoint=False)])
        v=(L-a*K)/2+.55*a*H/R0
        for side in (-1,1):extra.extend([[side*v,u] for u in np.linspace(0,2*np.pi,12,endpoint=False)])
    return np.array(extra)
def source(h,pts):
    w,_=chart(h,pts[:,0],pts[:,1])
    wp=np.stack([poles(h,q,np.zeros((1,2)))[0][0] for q in (-1,1)])
    w=np.concatenate([w,wp])
    # Orient both coordinate charts consistently with the bounded interior.
    w[:-1,2]*=-1;w[:-1,4]*=-1
    return w
def metrics(w):
    v=w[:,1:3];G=v@v.swapaxes(1,2);cross=np.cross(v[:,0],v[:,1]);area=np.linalg.norm(cross,axis=1)
    n=cross/area[:,None];II=-np.einsum('ni,nji->nj',n,w[:,3:])[:,[0,1,1,2]].reshape(G.shape)
    e,U=np.linalg.eigh(G);H=(U/np.sqrt(np.maximum(e,1e-30))[:,None,:])@U.swapaxes(1,2)
    return G,n,np.linalg.eigvalsh(H@II@H),area
def far(X):
    i=ConvexHull(X).vertices;d=distance.cdist(X[i],X[i]);a,b=np.unravel_index(d.argmax(),d.shape)
    return float(d[a,b]),int(i[a]),int(i[b])
def sub(b,ids):
    a=object.__new__(WholeAmbientBasis);a.W=b.W[ids];a.n=len(ids);a.size=b.size;a.shape=b.shape
    a.matrices=[M[ids] for M in b.matrices];return a
def coefficients(z,h,shape):
    return np.einsum('tj,jkc->tkc',TIME(h),z.reshape(shape))
def batch(bases,z,h,shape):
    return np.stack([b.eval(c) for b,c in zip(bases,coefficients(z,h,shape))])
def batch_adj(bases,loads,h):
    v=np.stack([b.transpose(l) for b,l in zip(bases,loads)])
    return np.einsum('tj,tkc->jkc',TIME(h),v).ravel()

class Model:
    def __init__(self):
        g1=grid(25,42,0);g2=grid(33,52,1);ex=sections()
        self.pts=np.concatenate([g1,g2,ex]);self.train=np.arange(len(g1));self.held=len(g1)+np.arange(len(g2))
        self.marks=np.arange(len(self.pts),len(self.pts)+2)
        raw=source(0.,self.pts);self.rate=np.linalg.norm(raw[:,2],axis=1)
        self.rate[self.marks]=1.
        self.area0=np.linalg.norm(np.cross(raw[:,1],raw[:,2]),axis=1)
        samples=np.concatenate([source(h,self.pts)[::6,0] for h in np.linspace(0,1,5)])
        c=farthest_indices(samples,72);self.centers=samples[c];self.origin=samples.mean(axis=0)
        self.archive={};self.hmetric=np.linspace(0,1,9)
        for t in self.hmetric:self.at(float(t))
        self.shape=(NANCHOR,self.archive[0.][1].size,3);self.size=int(np.prod(self.shape))
    def at(self,t):
        t=float(t)
        if t not in self.archive:
            w=source(t,self.pts)
            w[:,2]/=self.rate[:,None];w[:,4]/=self.rate[:,None];w[:,5]/=self.rate[:,None]**2
            b=WholeAmbientBasis(w,self.centers,3.10,origin=self.origin,linear_scale=4.,background=.003)
            self.archive[t]=(w,b)
        return self.archive[t]
    def six(self,z,h,ids=None):
        co=coefficients(z,h,self.shape)
        out=[]
        for t,c in zip(h,co):
            w,b=self.at(t)
            if ids is not None:w=w[ids];b=sub(b,ids)
            out.append(w+b.eval(c))
        return np.stack(out)
    def pair(self,w):
        w0=np.broadcast_to(w[0],w[1:].shape)
        return np.stack([w[1:].reshape(-1,6,3),w0.reshape(-1,6,3)])
    def merit(self,w,ids):
        met=BinaryLogMetric(self.pair(w))
        s=np.sum(met.loge**2,axis=1)
        v=np.tile(self.area0[ids],len(w)-1);v/=v.sum()
        return float(v@(.5*s+.25*s**2)),met.diagnostics()
    def audit(self,z,h):
        states=self.six(z,h);rows=[];failed=[];peak=0.
        for i,(t,w) in enumerate(zip(h,states)):
            G,N,K,area=metrics(w);X=w[:,0]
            ds,js=cKDTree(X).query(X+R*N);dm,jm=cKDTree(X).query(X-R*N)
            do,jo=cKDTree(X-R*N).query(X+R*N)
            score=np.maximum.reduce((R*np.max(abs(K),axis=1)-1,(R-ds)/R,(R-dm)/R,(2*R-do)/R))
            vk=float(score.max());sus=np.flatnonzero(score>2e-7)
            bad=[]
            if len(sus):
                pp=sus[np.argsort(score[sus])[-12:]]
                bad=np.unique(np.r_[pp,js[pp],jm[pp],jo[pp]]).tolist()
            row=dict(t=float(t),kappa=[float(K.min()),float(K.max())],ordinary=float(min(ds.min(),dm.min())),opposite=float(do.min()))
            wh=self.held
            density=area[wh]*self.rate[wh]
            row.update(area=float(density.mean()*DIST*(2*np.pi)),
                negative_gaussian_integral=float((density*np.maximum(-K[wh,0]*K[wh,1],0.)).mean()*DIST*(2*np.pi)))
            if i in (0,len(states)-1):
                d,p,q=far(X);row['diameter']=d
                if i==0:
                    d2,p2,q2=far(X-R*N);d2+=2*R;row['inside_ball_diameter']=d2
                    vk=max(vk,(max(d2,d)-DBAR)/DBAR)
                    if max(d2,d)>DBAR+1e-8:bad+=([p2,q2] if d2>d else [p,q])
            if bad:failed.append((float(t),bad))
            peak=max(peak,vk);rows.append(row)
        D=np.linalg.norm(states[[0,-1],self.marks[0],0]-states[[0,-1],self.marks[1],0],axis=-1)
        macro=float((D[0]-D[1])/2);peak=max(peak,(.3*DBAR-macro)/DBAR)
        return dict(geometric_rows=rows,violation=float(peak),pair_lower=macro,marked_chords=D.tolist(),
            measured_image_diameter_lower=float((rows[0]['diameter']-rows[-1]['diameter'])/2)),failed

class State:
    def __init__(self,m,z,which,ids,geometry_time):
        self.m=m;self.h=m.hmetric;self.gtime=geometry_time;self.which=which;self.geo_ids=ids
        self.b=[sub(m.at(t)[1],which) for t in self.h]
        self.y=np.stack([m.at(t)[0][which] for t in self.h])+batch(self.b,z,self.h,m.shape)
        q=m.pair(self.y);plain=BinaryLogMetric(q);self.m0=plain.diagnostics()
        self.weights=np.tile(m.area0[which],len(self.h)-1)*(1+np.sum(plain.loge**2,axis=1))
        self.met=BinaryLogMetric(q,self.weights);self.r=self.met.residual().ravel()
        self.gb=[sub(m.at(t)[1],ids) for t in self.gtime]
        geom=np.stack([m.at(t)[0][ids] for t in self.gtime])+batch(self.gb,z,self.gtime,m.shape)
        self.rows=[RawGeometryInequalities(w,radius=R,diameter_limit=DBAR if t==0 else None,neighbors=1,rank_floor=.001)
                   for w,t in zip(geom,self.gtime)]
        j=[int(np.flatnonzero(ids==a)[0]) for a in m.marks]
        self.mark_in_geo=j;dx=geom[[0,-1],j[1],0]-geom[[0,-1],j[0],0];ds=np.linalg.norm(dx,axis=1)
        self.unit=dx/ds[:,None]
        extra=.6*DBAR+.001+ds[1]-ds[0]
        self.raw=np.r_[np.concatenate([r.residual() for r in self.rows]),extra]
    def j(self,d):
        dy=batch(self.b,d,self.h,self.m.shape)
        return self.met.jvp(self.m.pair(dy)).ravel()
    def jt(self,l):
        q=self.met.vjp(l.reshape(-1,3));loads=np.zeros_like(self.y);loads[1:]=q[0].reshape(loads[1:].shape)
        loads[0]=q[1].reshape(loads[1:].shape).sum(axis=0)
        return batch_adj(self.b,loads,self.h)
    def a(self,d):
        dw=batch(self.gb,d,self.gtime,self.m.shape);i,j=self.mark_in_geo
        dx=dw[[0,-1],j,0]-dw[[0,-1],i,0];ma=self.unit[-1]@dx[-1]-self.unit[0]@dx[0]
        return np.r_[np.concatenate([r.jvp(q) for q,r in zip(dw,self.rows)]),ma]

def direction(st,last,trust):
    J=LinearOperator((len(st.r),st.m.size),matvec=st.j,rmatvec=st.jt,dtype=float)
    gn=lsmr(J,-st.r,damp=.012,maxiter=36,atol=1e-5,btol=1e-5)[0]
    gr=-st.jt(st.r);dirs=[gn,gr]
    if last is not None:dirs.append(last)
    for d in (gn,gr):
        for t in range(NANCHOR):
            for k in range(3):
                v=np.zeros(st.m.shape);v[t,:,k]=d.reshape(st.m.shape)[t,:,k];dirs.append(v.ravel())
    U,s,_=np.linalg.svd(np.stack(dirs,axis=1),full_matrices=False);U=U[:,s>max(1e-12,1e-7*s[0])]
    n=U.shape[1];js=np.stack([st.j(d) for d in U.T],axis=1);aa=np.stack([st.a(d) for d in U.T],axis=1)
    b=-.83*st.raw;nn=np.linalg.norm(aa,axis=1);keep=(nn>1e-10)&(nn*trust*np.sqrt(n)>=b-1e-9)
    mat=aa[keep]/nn[keep,None];bound=b[keep]/nn[keep]
    A=sparse.csc_matrix(np.vstack([mat,np.eye(n),-np.eye(n)]))
    rhs=np.r_[bound,np.full(2*n,trust)]
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=80
    settings.tol_feas=1e-8;settings.tol_gap_abs=1e-9;settings.tol_gap_rel=1e-8
    ans=clarabel.DefaultSolver(sparse.csc_matrix(np.triu(js.T@js+.0001*np.eye(n))),js.T@st.r,A,rhs,[clarabel.NonnegativeConeT(len(rhs))],settings).solve()
    if ans.x is None:return None,dict(status=str(ans.status))
    d=U@np.asarray(ans.x)
    return d,dict(status=str(ans.status),subspace=n,working_rows=len(st.raw),retained=len(mat),raw_linear_max=float(np.max(st.raw+st.a(d))))

def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic();m=Model();z=np.zeros(m.size)
    h=np.linspace(0,1,25)
    initial,_=m.audit(z,h)
    current=initial
    training=m.train.copy()
    geom=np.unique(np.r_[farthest_indices(m.at(0.)[0][:,0],295),farthest_indices(m.at(1.)[0][:,0],120),m.marks])
    times=m.hmetric.copy();records=[];last=None;fd=[]
    for it in range(28):
        st=State(m,z,training,geom,times);cur,_=m.merit(st.y,training)
        if it==0:
            rng=np.random.default_rng(343553)
            d=rng.normal(size=m.size);d/=np.linalg.norm(d);l=rng.normal(size=len(st.r))
            err=abs(st.j(d)@l-d@st.jt(l))
            delta=2e-6
            v=batch(st.b,d,st.h,m.shape)
            ff=[BinaryLogMetric(m.pair(st.y+sg*delta*v),st.weights).residual().ravel() for sg in (1.,-1.)]
            dg=np.linalg.norm((ff[0]-ff[1])/(2*delta)-st.j(d))/max(1e-12,np.linalg.norm(st.j(d)))
            fd=[err,dg];assert err<1e-8 and dg<2e-5,fd
        d,qp=direction(st,last,.85)
        if d is None:break
        trials=[];caught=[];accepted=False
        for t in (1.,.7,.45,.25,.12,.06,.03,.014,.006,.002):
            zz=z+t*d;ww=st.y+t*batch(st.b,d,st.h,m.shape)
            loss,_=m.merit(ww,training)
            if loss>=cur-1e-10:continue
            audit,bad=m.audit(zz,h);trials.append([t,loss,audit['violation']])
            if audit['violation']<=1.5e-6:
                z=zz;current=audit;accepted=True;last=t*d;break
            caught.extend(bad)
        old=(len(geom),len(times))
        if caught:
            geom=np.unique(np.r_[geom,[j for _,idx in caught for j in idx]]).astype(int)
            ts=np.array([a for a,_ in caught]);counts=np.unique(ts,return_counts=True)
            times=np.unique(np.r_[times,counts[0][np.argsort(counts[1])[-3:]]])
        Y=m.six(z,m.hmetric,m.held);hs,hm=m.merit(Y,m.held)
        train_state=m.six(z,m.hmetric,training);tr,tm=m.merit(train_state,training)
        rec=dict(step=it,accepted=accepted,qp=qp,trials=trials,train=tm,held=hm,score=tr,held_score=hs,
                 pair=current['pair_lower'],geometry=current['violation'],current_working_space=[len(geom),len(times)])
        records.append(rec);print('BIG_ACTUAL_FREE_CLOSED_FACTOR',json.dumps(rec),flush=True)
        if not accepted and old==(len(geom),len(times)):break
        if len(geom)*len(times)>32000:break
    audit,bad=m.audit(z,np.linspace(0,1,49))
    yy=m.six(z,m.hmetric);tm=m.merit(yy[:,m.train],m.train);hm=m.merit(yy[:,m.held],m.held)
    c=z.reshape(m.shape);q0=m.six(z,[0.])[0]
    max_initial_shift=float(np.linalg.norm(q0[:,0]-m.at(0.)[0][:,0],axis=1).max())
    summary=dict(runtime=time.monotonic()-tic,stages=records,initial=initial,final=audit,held_49_violations=bad,
       initial_and_all_positive_time_coefficients_independent=True,moving_initial_maximum_position_change=max_initial_shift,
       train=tm,held=hm,derivative_checks=fd,r=R,Dbar=DBAR,
       scope='Entire analytic base capsule and global smooth physical displacement defined at every material and time, with finite geometry and common-metric checks on independent rings/times. A changed candidate needs new continuous reach certification.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'actual-free-initial-and-later-bending-capsule-surfaces-on-the-complete-registered-material.npz',
       coefficients=c,centers=m.centers,origin=m.origin,support=3.1,background=.003,control_time=np.linspace(0,1,NANCHOR),
       prime_time=m.hmetric,registered_coordinates=m.pts,actual_material_six=yy,base_material_six=np.stack([m.at(t)[0] for t in m.hmetric]),
       pole_indices=m.marks,chart_angular_normalization=m.rate,train=m.train,held=m.held,working_geometry=geom,working_time=times,
       R=R,Dbar=DBAR)
    print('BIG_FREE_INITIAL_WHOLE_SURFACE_RESULT',json.dumps(dict(runtime=summary['runtime'],accepted=sum(int(r['accepted']) for r in records),
          held=hm,train=tm,macro=audit['pair_lower'],diameter_image_lower=audit['measured_image_diameter_lower'],
          geometric_violation=audit['violation'],initial_shift=max_initial_shift,derivative=fd)),flush=True)
if __name__=='__main__':main()
