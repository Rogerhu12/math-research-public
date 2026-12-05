"""Free Cartesian velocities, a released spherical receiving disk, and finite true boundary displacements on the repaired spindle."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline, BPoly
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from scipy.optimize import lsq_linear
import r939_taper_the_positive_spectral_factors_of_the_moving_equal_perimeter_waist_before_propagating_the_complete_repaired_shoulder_metric as spec
import r939_build_and_measure_the_whole_spinning_cap_and_equal_perimeter_waist_bridge_with_its_true_material_frame_over_the_complete_closed_spindle as disk

g=spec.gc
end_scale=1.24
DER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
mult=np.array([1.,end_scale,1.,end_scale**2,end_scale,1.])


def developed(W,curve,ts):
    n=960;u=2*np.pi*(np.arange(n)+.131)/n;F=spec.integ.Harmonic(u)
    xx=np.unique(np.r_[np.linspace(0.,W.grid[23],345),W.grid[:24]])
    xx=xx[np.r_[True,np.diff(xx)>1.e-12]]
    def piece(s):return g.geometric(W.raw(np.full(n,s),u))
    left=piece(0.);states=[]
    for t in ts:
        old=left['W'];w=curve.apply(old,t,.018,.82);d=g.geometric(w)
        states.append(dict(q=np.stack((d['II'][2]-left['II'][2],d['II'][1]-left['II'][1])),
                           R=g.frame(w)@g.frame(old).transpose(0,2,1),Y=w[0],wa=w-old,C=[np.zeros_like(w[:3])],t=t))
    ss=[0.]
    for j,dt in enumerate(np.diff(xx)):
        m=piece((xx[j+1]+xx[j])/2);r=piece(xx[j+1])
        keep=j%4==2 or j==len(xx)-2 or np.min(abs(xx[j+1]-W.grid[:24]))<1.e-12
        for f in states:
            q,R,y=g.one(left,m,r,dt,F,f['q'],f['R'],f['Y'])
            f.update(q=q,R=R,Y=y)
            if keep:f['C'].append(spec.integ.row(r,R,q,y,f['wa'],F)[1])
        if keep:ss.append(xx[j+1])
        left=r
    def delta(t,s,theta):
        f=next(x for x in states if x['t']==t)
        a=g.evaluate(W,curve,t,F,ss,f['C'],np.clip(s,0.,W.grid[23]),theta)
        return (a[1]-a[0])*mult[:,None,None,None]
    return delta,W.grid[23]


def parameters(v):
    q=np.zeros(11);q[:3]=[0,0,1.44]+v[:3]
    q[4],q[3],q[5]=v[3:6]
    q[8:11]=v[6:9]
    return dict(q=q.tolist(),h=.69+v[9],pitch=v[10])


def disk_delta(v,t,x,u):
    a,b=np.meshgrid(x,u,indexing='ij');Q=.83+(1-disk.variables(a.ravel(),1))*end_scale/disk.S
    angle=disk.variables(b.ravel(),2)
    old=disk.MovingDisk(0.,parameters(v),30);new=disk.MovingDisk(t,parameters(v),30)
    X=old.material(Q,angle)[0];Y=new.material(Q,angle)[0]
    return disk.pack([y-z for y,z in zip(Y,X)]).reshape(6,len(x),len(u),3)


def mix(lo,hi,x):
    raw=x[0];dv=x[1];d2=x[2]
    A=hi-lo
    out=lo+raw[None,:,None,None]*A
    out[1]+=dv[:,None,None]*A[0]
    out[3]+=2*dv[:,None,None]*A[1]+d2[:,None,None]*A[0]
    out[4]+=dv[:,None,None]*A[2]
    return out


def cutoff(value,rate):
    s=np.clip(value,0.,1.);a=s**3*(10+s*(-15+6*s))
    return a,rate*30*s*s*(1-s)**2,rate**2*60*s*(1-s)*(1-2*s)


class Boundary:
    def __init__(self,ad,end):
        self.ad=ad;self.end=end;self.u0=2*np.pi*np.arange(960)/960
        self.F=spec.integ.Harmonic(self.u0)
        self.h=BPoly.from_derivatives([0.,1.],[np.eye(6)[:3],np.eye(6)[3:]])
        self.cache={}

    def extension(self,t,x,u,v=None):
        left=v is None
        key=(float(t),None if left else tuple(v))
        if key not in self.cache:
            z=self.ad(t,[self.end],self.u0) if left else disk_delta(v,t,[1.],self.u0)
            self.cache[key]=z[[0,1,3],0]
        trace=self.cache[key];z=np.clip(x,0,1);lb=0 if left else 3
        ar=np.stack([[self.F.periodic(a,u,k) for a in trace] for k in range(3)])
        Y=np.stack([np.einsum('xk,kuj->xuj',self.h(z,dx)[:,lb:lb+3],ar[du]) for dx,du in DER])
        if left:
            # Three true evaluations from inside the lower shoulder give the
            # outward C2 extension without any angular derivatives of the boundary Hessian.
            hi=x<=0.;inside=self.end+end_scale*x[hi];Y[:,hi]=self.ad(t,np.maximum(inside,0.),u)
            negative=np.nonzero(hi)[0][inside<0.]
            if len(negative):
                for j in (1,3,4):Y[j,negative]=0.
            active=(x>0)&(x<.012)
            if np.any(active):
                y=x[active];near=0.
                for j,a in ((1,6.),(2,-8.),(3,3.)):
                    val=self.ad(t,self.end-end_scale*j*y,u)
                    near=near+a*val*np.array([1,-j,1,j*j,-j,1])[:,None,None,None]
                Y[:,active]=mix(near,Y[:,active],cutoff(y/.012,1/.012))
            Y[:,x>=1.]=0.
        else:
            hi=x>=1.;Y[:,hi]=disk_delta(v,t,x[hi],u)
            active=(x<1)&(x>.982)
            if np.any(active):
                y=x[active];near=disk_delta(v,t,y,u)
                Y[:,active]=mix(near,Y[:,active],cutoff((1-y)/.018,-1/.018))
            Y[:,x<=0.]=0.
        return Y


def basis(x,u,n,m):
    knots=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
    R=BSpline(knots,np.eye(len(knots)-6),5)
    K=np.arange(-5,m+6)
    E=np.eye(m)[np.arange(len(K)-6)%m]
    A=BSpline(K,E,5);beta=(u%(2*np.pi))*m/(2*np.pi)
    s=np.clip(x,0.,1.);good=(x>0.)&(x<1.)
    def dr(k):
        v=R(s,k)[:,3:-3];v[~good]=0.;v[abs(v)<1.e-14]=0.
        return sparse.csr_matrix(v)
    def du(k):
        v=A(beta,k)*(m/(2*np.pi))**k;v[abs(v)<1.e-14]=0.
        return sparse.csr_matrix(v)
    return [sparse.kron(dr(j),du(k),format='csr') for j,k in DER]


def whiten(W):
    T=W[1:3].reshape(2,-1,3).transpose(1,0,2)
    C=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-2,-1)));return C,C@T


def strain(W,V):
    C,P=whiten(W);dv=V[1:3].reshape(2,-1,3).transpose(1,0,2)
    A=(C@dv)@P.swapaxes(-2,-1);D=A+A.swapaxes(-2,-1)
    return np.stack((D[:,0,0],2**.5*D[:,0,1],D[:,1,1]))


def left(v,A):return A.multiply(v[:,None]).tocsr()


def design(W,B):
    C,P=whiten(W);s=left(C[:,0,0],B[1])+left(C[:,0,1],B[2])
    u=left(C[:,1,0],B[1])+left(C[:,1,1],B[2])
    cols=[]
    for j in range(3):
        a,b=P[:,0,j],P[:,1,j]
        cols.append(sparse.vstack((2*left(a,s),2**.5*(left(a,u)+left(b,s)),2*left(b,u)),format='csr'))
    return sparse.hstack(cols,format='csr')


def surface(B,c,shape):
    v=np.asarray(c).reshape(3,-1).T
    return np.stack([(a@v).reshape(shape[1:]) for a in B])


def report(E,shape,x,u):
    a,b,c=E;rad=np.hypot((a-c)/2,b/2**.5);m=(a+c)/2
    e=np.maximum(abs(m+rad),abs(m-rad));i=int(np.argmax(e));ii,jj=np.unravel_index(i,(len(x),len(u)))
    return dict(rms=float(np.linalg.norm(E)/len(a)**.5),sup=float(e[i]),site=[x[ii],u[jj]])


def weights(W,x,u):
    C,_=whiten(W);ar=1/np.linalg.det(C)
    w=np.sqrt(np.repeat(np.gradient(x),len(u))*ar)
    w/=np.sqrt(np.mean(w*w))
    return np.maximum(.1,w)


def prepare(a,name,bd,amp,dt):
    with np.load(a.input/'saved_reference'/('clean-reference-'+str(0 if name=='work' else 1)+'.npz')) as z:
        x,u,W=z['x'],z['u'],spec.warp(z['W'])
    st=2*bd.extension(amp,x,u)/amp-bd.extension(2*amp,x,u)/(2*amp)
    cols=[]
    for v in np.eye(11):
        p=bd.extension(amp,x,u,v);m=bd.extension(-amp,x,u,v)
        cols.append((p-m)/(2*amp))
    return dict(x=x,u=u,W=W,V=st,bound=np.stack(cols),base=strain(W,st),
                hard=np.stack([strain(W,z) for z in cols]))


def bend_rows(W,B,VV):
    tangent=W[1:3].reshape(2,-1,3).transpose(1,0,2);C,P=whiten(W)
    acc=W[3:].reshape(3,-1,3).transpose(1,0,2)
    N=g.unit(np.cross(tangent[:,1],tangent[:,0]));A=np.einsum('nki,ni->nk',acc,N)
    Q=A[:,[0,1,1,2]].reshape(-1,2,2)
    k,R=np.linalg.eigh(C@Q@C.swapaxes(-1,-2));rays=C.swapaxes(-1,-2)@R
    rows=[];vv=[]
    for j in range(2):
        a,b=rays[:,0,j],rays[:,1,j];p=np.stack((a*a,2*a*b,b*b),axis=1)
        T=np.einsum('ni,nij->nj',rays[:,:,j],tangent)
        H=np.einsum('nk,nkj->nj',p,acc)
        gamma=np.einsum('nij,njk,nk->ni',C.swapaxes(-1,-2),P,H)
        share=left(a,B[1])+left(b,B[2])
        cov=left(p[:,0],B[3])+left(p[:,1],B[4])+left(p[:,2],B[5])-left(gamma[:,0],B[1])-left(gamma[:,1],B[2])
        rows.append(sparse.hstack([left(N[:,i],cov)-left(2*k[:,j]*T[:,i],share) for i in range(3)],format='csr'))
        yr=[]
        for v in VV:
            d=v.reshape(6,-1,3)
            change=np.einsum('nk,knj->nj',p,d[3:])-np.einsum('nk,knj->nj',gamma,d[1:3])
            yr.append(np.sum(N*change,axis=1)-2*k[:,j]*np.sum(T*(a[:,None]*d[1]+b[:,None]*d[2]),axis=1))
        vv.append(np.stack(yr,axis=1))
    return sparse.vstack(rows,format='csr'),np.concatenate(vv),k.T.ravel()


def optimize(charts,lvl,v0,reg):
    A=charts[0];x,u,W=A['x'],A['u'],A['W'];B=basis(x,u,*lvl)
    J=design(W,B);w=np.tile(weights(W,x,u),3);all_columns=np.vstack((A['base'][None],A['hard'])).reshape(12,-1).T
    VV=[A['V'],*A['bound']]
    K,hardK,cur=bend_rows(W,B,VV)
    # The full-geometry first variation at a true principal ray is used as a
    # finite-step guard. Its linear projection is followed by a fresh two-jet evaluation.
    direction=np.random.default_rng(817+lvl[0]).normal(size=J.shape[1]);direction/=np.linalg.norm(direction)
    test=surface(B,direction,W.shape);eps=1.e-7
    strain_error=float(np.max(abs(J@direction-strain(W,test).ravel())))
    def signs(Z):
        C0,_=whiten(Z);T=Z[1:3].reshape(2,-1,3);N=g.unit(np.cross(T[1],T[0]))
        acc=Z[3:].reshape(3,-1,3);ii=np.einsum('kni,ni->nk',acc,N)[:,[0,1,1,2]].reshape(-1,2,2)
        return np.linalg.eigvalsh(C0@ii@C0.swapaxes(-1,-2)).T.ravel()
    analytic=K@direction;fd=(signs(W+eps*test)-signs(W-eps*test))/(2*eps)
    gap=(cur.reshape(2,-1)[1]-cur.reshape(2,-1)[0])>1.e-3
    mask=np.tile(gap,2)
    curv_error=float(np.max(abs(analytic[mask]-fd[mask]))/max(1.,np.max(abs(fd[mask]))))
    limit=np.array([.9,.9,.9,1.5,1.5,1.5,1.5,1.5,1.5,.45,.35])
    bound=1/.29628;load=np.ones_like(w);active=np.array([],dtype=int);choice=np.array([])
    trace=[];best=None;eye=sparse.eye(J.shape[1],format='csc')
    for it in range(3):
        JA=left(w*load,J);Y=(w*load)[:,None]*all_columns
        if len(active):
            d=hardK[active].copy();d[:,0]-=(choice*bound-cur[active])*32
            factor=.7/(32*bound)
            JA=sparse.vstack((JA,factor*K[active]),format='csr')
            Y=np.vstack((Y,factor*d))
        AA=(JA.T@JA).tocsc()+reg*eye
        solve=splu(AA);coef=-solve.solve(np.asarray(JA.T@Y))
        residual=np.vstack((Y+JA@coef,reg**.5*coef))
        sv=np.linalg.svd(residual[:,1:],compute_uv=False)
        result=lsq_linear(residual[:,1:],-residual[:,0],bounds=(-limit,limit),tol=1.e-11)
        v=result.x;col=np.r_[1.,v];value=coef@col
        E=(J@value+all_columns@col).reshape(3,-1);k=cur+(K@value+hardK@col)/32
        sup=report(E,W.shape,x,u)['sup'];bend=float(abs(k).max())
        trace.append(dict(iteration=it,rows=len(active),work_strain=sup,predicted_bend=bend))
        merit=sup+3*max(0.,bend/bound-1)
        if best is None or merit<best[0]:best=merit,v.copy(),value.copy(),coef@np.r_[1.,v0],sv.copy()
        magnitude=np.sqrt(np.sum(E*E,axis=0));cut=np.quantile(magnitude,.85)
        load=np.tile(np.clip(magnitude/max(cut,1.e-8),.65,12.),3)
        eligible=np.flatnonzero(abs(k)>bound*.997)
        active=eligible[np.argsort(-abs(k[eligible]))[:500]]
        choice=np.sign(k[active])
    _,v,value,oldcoef,sv=best
    stats=dict(count=J.shape[1],singular=sv.tolist(),velocity=v.tolist(),original_cap=v0.tolist(),fields=[],stages=trace,actual_strain_column_error=strain_error,simple_curvature_fd_error=curv_error)
    for i,chart in enumerate(charts):
        x,u,W=chart['x'],chart['u'],chart['W'];M=B if i==0 else basis(x,u,*lvl)
        V=chart['V']+np.tensordot(v,chart['bound'],axes=1)+surface(M,value,W.shape)
        old=chart['V']+np.tensordot(v0,chart['bound'],axes=1)+surface(M,oldcoef,W.shape)
        stats['fields'].append(dict(selected=report(strain(W,V),W.shape,x,u),scheduled=report(strain(W,old),W.shape,x,u)))
    return value,v,stats


def two_ball_measure(W,Y,x,u):
    report=g.report(np.stack((W,Y)))
    X=Y[0].reshape(-1,3);N=g.unit(np.cross(Y[2],Y[1])).reshape(-1,3)
    n=len(X);cloud=np.concatenate((X,X*np.array([1.,1.,-1.])))
    tree=cKDTree(cloud);rr=.29628;results=[]
    for side in (-1,1):
        centers=X+side*rr*N;ds,ix=tree.query(centers,k=2)
        pick=(ix[:,0]==np.arange(n)).astype(int)
        near=ds[np.arange(n),pick];target=ix[np.arange(n),pick];i=int(np.argmin(near))
        z=int(target[i]);j,k=np.unravel_index(i,(len(x),len(u)));l,m=np.unravel_index(z%n,(len(x),len(u)))
        results.append(dict(side=side,penetration=float(rr-near[i]),material=[x[j],u[k],x[l],u[m]],reflected=bool(z>=n)))
    report['normal_balls']=results
    return report


def main(a,c):
    start=time.perf_counter();conf=c['shoulder_refinement']
    raw=spec.cv.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=spec.cv.v.yaw.receiver.old.ports.world.Wide(raw,2);W0=spec.Reference(wide)
    curve,_,_=spec.fit_factor(wide,[1,2,3,4,3,2,1])
    amp=1/8192;dt=[1/64,1/32];ad,end=developed(W0,curve,[amp,2*amp,*dt]);bd=Boundary(ad,end)
    v=np.asarray(conf['disk_velocity'])
    charts=[prepare(a,name,bd,amp,dt) for name in ('work','held')]
    out=dict(status='computing',levels=[])
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for lvl in conf['velocity_levels']:
        coeff,velocity,rec=optimize(charts,lvl,v,2.e-7);rec['level']=lvl;out['levels'].append(rec);save()
        rec['coefficients']=spec.save_npz(a.out/('velocity-'+str(lvl[0])+'-'+str(lvl[1])+'.npz'),coef=coeff,v=velocity)
        rec['finite']=[]
        for name,chart in zip(('work','held'),charts):
            x,u,W=chart['x'],chart['u'],chart['W'];B=basis(x,u,*lvl);V=surface(B,coeff,W.shape)
            for t in dt:
                Y=W+bd.extension(t,x,u)+bd.extension(t,x,u,velocity)+t*V
                stat=two_ball_measure(W,Y,x,u);stat.update(layout=name,t=t)
                stat['field']=spec.save_npz(a.out/f'finite-{lvl[0]}-{lvl[1]}-{name}-{t}.npz',x=x,u=u,W=Y)
                rec['finite'].append(stat)
        save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
