"""Release the entire material registration of the stored moving capsule after reducing its physical geometry violation."""
import json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree
from ambient_basis import WholeAmbientBasis
from capsule import chart,DIST
from metric_kernel import BinaryLogMetric
import joint
KX=16
KU=12
FREE=np.arange(3,KX-2)
NT=9
N=FREE.size*KU
R=joint.R
def basis1(delta):
    s=np.abs(delta);w=np.maximum(2-s,0)
    small=s<1
    b=np.where(small,2/3-s*s+.5*s**3,w**3/6)
    d=np.where(small,np.sign(delta)*(-2*s+1.5*s*s),-np.sign(delta)*w*w/2)
    e=np.where(small,-2+3*s,w)
    return b,d,e
def shp(x):
    n=len(x);xx=x[:,0]*KX;uu=x[:,1]*KU
    ix=np.floor(xx).astype(int);iu=np.floor(uu).astype(int);j=np.arange(-1,3)
    ix=ix[:,None]+j;iu=iu[:,None]+j
    bx,dx,hx=basis1(xx[:,None]-ix)
    bu,du,hu=basis1(uu[:,None]-iu)
    row=np.broadcast_to(np.arange(n)[:,None,None],(n,4,4))
    col=(ix[:,:,None]-3)*KU+(iu%KU)[:,None,:]
    active=(col>=0)&(col<N)
    A=[]
    for a,b,fac in ((bx,bu,1),(dx,bu,KX),(bx,du,KU),(hx,bu,KX**2),(dx,du,KX*KU),(bx,hu,KU**2)):
        A.append(sparse.csr_matrix((fac*(a[:,:,None]*b[:,None,:])[active],(row[active],col[active])),shape=(n,N)))
    return A
def blend(t,C):
    d=np.clip(t,0,1)*(NT-1);i=min(NT-2,int(np.floor(d)));s=d-i
    p=s**3*(10+s*(-15+6*s))
    return (1-p)*C[i]+p*C[i+1]
def lipschitz(C):
    cc=np.zeros((NT,KX+1,KU,2));cc[:,FREE]=C.reshape(NT,len(FREE),KU,2)
    cx=KX*np.max(abs(np.diff(cc,axis=1)),axis=(1,2))
    cu=KU*np.max(abs(cc-np.roll(cc,1,axis=2)),axis=(1,2))
    return float((cx+cu).max())
def forward(w,D):
    # W: world traces in the source normalized material x,u. D: source coordinates as functions of target.
    y=w.copy();J=D[:,1:3];H=D[:,3:]
    y[:,1:3]=np.einsum('nai,nik->nak',J,w[:,1:3])
    for l,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        y[:,3+l]=np.einsum('ni,nik->nk',H[:,l],w[:,1:3])+(
            (J[:,a,0]*J[:,b,0])[:,None]*w[:,3]+
            (J[:,a,0]*J[:,b,1]+J[:,a,1]*J[:,b,0])[:,None]*w[:,4]+
            (J[:,a,1]*J[:,b,1])[:,None]*w[:,5])
    return y
def ident(x):
    p=np.zeros((len(x),6,2));p[:,0]=x;p[:,1,0]=1;p[:,2,1]=1
    return p
def registered(t,x,layers):
    jac=ident(x)
    for C in reversed(layers):
        xx=jac[:,0];b=shp(xx);d=ident(xx)+np.stack([m@blend(t,C) for m in b],axis=1)
        jac=forward(d,jac)
    return jac
class Body:
    def __init__(self,archive):
        a=np.load(archive);self.c=a['coefficients'];self.centers=a['centers'];self.origin=a['origin'];self.scale=1.
    def raw(self,t,x):
        w=chart(t,(x[:,0]-.5)*DIST,x[:,1]*(2*np.pi))[0]
        for i,f in enumerate([1,DIST,2*np.pi,DIST**2,DIST*2*np.pi,(2*np.pi)**2]):w[:,i]*=f
        co=np.einsum('j,jkc->kc',joint.TIME(t),self.c)*self.scale
        b=WholeAmbientBasis(w,self.centers,3.1,origin=self.origin,linear_scale=4.,background=.003)
        return w+b.eval(co)
    def world(self,t,x,layers):
        m=registered(t,x,layers)
        return forward(self.raw(t,m[:,0]),m)
def grid(nx,nu,shift):
    xx,uu=np.meshgrid((np.arange(nx)+.37+.23*shift)/nx,(np.arange(nu)+.19+.38*shift)/nu,indexing='ij')
    return np.stack([xx.ravel(),uu.ravel()],1)
def normalize(w,scale):
    w=w.copy()
    for i,d in enumerate((1,0,1,0,1,2)):
        if i and d:w[:,i]/=scale[:,None]**d
    return w
def mscore(w,w0,scale):
    y=normalize(w,scale);b=normalize(w0,scale)
    m=BinaryLogMetric(np.stack([y,b]));e=m.loge
    return float(np.mean(.5*(e**2).sum(1)+.25*(e**2).sum(1)**2)),dict(peak_log=float(abs(e).max()),RMS_log=float(np.sqrt(np.mean(e**2))),spectrum=float(np.max(abs(np.exp(e)-1))))
def work(y,w0,B,scale):
    yn=normalize(y,scale);wn=normalize(w0,scale)
    plain=BinaryLogMetric(np.stack([yn,wn]));weights=(1+(plain.loge**2).sum(1))
    m=BinaryLogMetric(np.stack([yn,wn]),weights)
    P=y[:,1:3];hx=y[:,[3,4]];hu=y[:,[4,5]]
    def j(d):
        c=d.reshape(N,2);v=B[0]@c;vx=B[1]@c;vu=B[2]@c
        dX=np.zeros_like(y)
        dX[:,1]=np.einsum('ni,nik->nk',v,hx)+np.einsum('ni,nik->nk',vx,P)
        dX[:,2]=(np.einsum('ni,nik->nk',v,hu)+np.einsum('ni,nik->nk',vu,P))/scale[:,None]
        return m.jvp(np.stack([dX,np.zeros_like(dX)])).ravel()
    def jt(d):
        l=m.vjp(d.reshape(-1,3))[0];lx=l[:,1];lu=l[:,2]/scale[:,None]
        a=np.einsum('nk,nik->ni',lx,hx)+np.einsum('nk,nik->ni',lu,hu)
        b=np.einsum('nk,nik->ni',lx,P);c=np.einsum('nk,nik->ni',lu,P)
        return (B[0].T@a+B[1].T@b+B[2].T@c).ravel()
    rr=m.residual().ravel()
    J=LinearOperator((rr.size,2*N),matvec=j,rmatvec=jt,dtype=float)
    c=lsmr(J,-rr,damp=.045,atol=1e-8,btol=1e-8,maxiter=85)[0].reshape(N,2)
    return c,j,jt,rr
def geo(w):
    # q,u native orientation is inward; all pullbacks have positive determinant.
    flip=w.copy();flip[:,2]*=-1;flip[:,4]*=-1
    G,n,cur,da=joint.metrics(flip);x=w[:,0]
    dp=cKDTree(x).query(x+R*n)[0];dm=cKDTree(x).query(x-R*n)[0];op=cKDTree(x-R*n).query(x+R*n)[0]
    return dict(focal=float(R*np.max(abs(cur))-1),ordinary=float(1-min(dp.min(),dm.min())/R),
          opposite=float(1-op.min()/(2*R)),kappa=[float(cur.min()),float(cur.max())])
def restore(archive):
    model=joint.Model()
    c=np.load(archive)['coefficients'].ravel();h=np.linspace(0,1,49);joint.R=R+.004
    reports=[]
    for f in (1.,.98,.95,.90,.80,.65,.50,.30,0.):
        a,bad=model.audit(f*c,h);reports.append(dict(scale=f,violation=a['violation'],macro=a['pair_lower'],
            D0=a['geometric_rows'][0]['diameter'],D1=a['geometric_rows'][-1]['diameter'],bad_times=[x[0] for x in bad]))
        if a['violation']<2e-9:break
    joint.R=R
    if reports[-1]['violation']>2e-9:raise ArithmeticError(reports)
    return f,reports
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    archive=next(Path('prior').rglob('actual-free-initial-and-later-bending-capsule-surfaces-on-the-complete-registered-material.npz'))
    frac,recovery=restore(archive)
    print('CAPSULE_REPAIRED_PHYSICAL_FRACTION',json.dumps(recovery),flush=True)
    body=Body(archive);body.scale=frac
    fit=grid(30,44,0);held=grid(39,59,1);B=shp(fit)
    ts=np.linspace(0,1,NT);w0=body.raw(0.,fit);h0=body.raw(0.,held)
    def sc(w):return np.maximum(.15,np.linalg.norm(w[:,2],axis=1))
    sc0=sc(w0);sh0=sc(h0)
    L=[];hist=[];fds=[]
    def batchscore(x,y,s,times,layers):
        states=[body.world(t,x,layers) for t in times]
        stats=[mscore(w,y,s) for w in states]
        return np.mean([a for a,_ in stats]),dict(peak_log=max(q['peak_log'] for _,q in stats),RMS_log=float(np.sqrt(np.mean([q['RMS_log']**2 for _,q in stats]))),spectrum=max(q['spectrum'] for _,q in stats)),states
    train,base,y=batchscore(fit,w0,sc0,ts,L)
    prior,hold,_=batchscore(held,h0,sh0,ts,L)
    for it in range(9):
        controls=np.zeros((NT,N,2))
        for i in range(1,NT):
            controls[i],j,jt,rr=work(y[i],w0,B,sc0)
            if it==0 and i==NT-1:
                rng=np.random.default_rng(9283);p=rng.normal(size=2*N);p/=np.linalg.norm(p);q=rng.normal(size=rr.size)
                adj=abs(j(p)@q-p@jt(q));assert adj<1e-8,adj
                D=np.zeros_like(controls);D[i]=p.reshape(N,2);d=1e-7
                wplus=body.world(ts[i],fit,[d*D]);wminus=body.world(ts[i],fit,[-d*D])
                dy=normalize((wplus-wminus)/(2*d),sc0);w=i
                mt=BinaryLogMetric(np.stack([normalize(y[i],sc0),normalize(w0,sc0)]))
                wt=1+np.sum(mt.loge**2,axis=1)
                mt=BinaryLogMetric(np.stack([normalize(y[i],sc0),normalize(w0,sc0)]),wt)
                jtrue=mt.jvp(np.stack([dy,np.zeros_like(dy)])).ravel()
                fe=np.linalg.norm(jtrue-j(p))/max(1.,np.linalg.norm(j(p)))
                fds=[adj,fe];assert fe<.002,fds
        lip=lipschitz(controls);factor=min(1.,.78/max(lip,1e-20))
        got=False
        for step in factor*np.array([1.,.6,.3,.12,.04]):
            lr=L+[step*controls]
            score,stat,yy=batchscore(fit,w0,sc0,ts,lr)
            if score>=train-2e-6:continue
            hs,hm,_=batchscore(held,h0,sh0,ts,lr)
            if hs>=prior-1e-6:continue
            L=lr;train=score;y=yy;prior=hs;got=True
            hist.append(dict(it=it,alpha=step,lip=step*lip,train=score,held=hs,metrics=hm))
            print('CAPSULE_ACTUAL_REGISTERED_STEP',json.dumps(hist[-1]),flush=True)
            break
        if not got:break
    tt=np.linspace(0.,1.,33);hs,hm,W=batchscore(held,h0,sh0,tt,L);rr=[geo(w) for w in W]
    # Each derivative bound is imposed on the continuous whole time cylinder, and the map is identity at both poles.
    comp=1.
    for c in L:comp*=1-lipschitz(c)
    summary=dict(runtime=time.monotonic()-tic,repair=recovery,train_original=base,held_original=hold,history=hist,
         held_33=hm,held_33_geometries=rr,layers=len(L),minimum_global_inverse_lipschitz_product=comp,adjoint_and_finite_difference=fds,
         scope='True smooth material diffeomorphisms of each entire complete physical sphere, with exact pole-collar identity. The physical geometry and shared metric of the changed body have finite audits only.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'actual-complete-registered-capsule-and-whole-time-material-layers.npz',coefficients=body.c*frac,coarse_prior_fraction=frac,
       centers=body.centers,origin=body.origin,material_coefficients=np.array(L),KX=KX,KU=KU,held_x_u=held,held_times=tt,
       six_on_registered_coordinates=np.stack(W),physical_source=np.stack([registered(t,held,L)[:,0] for t in tt]),immutable_poles=np.array([-.5*DIST,.5*DIST]))
    print('TRUE_COMPLETE_MATERIAL_CAPSULE',json.dumps(dict(runtime=summary['runtime'],fraction=frac,layers=len(L),metrics=hm,
       initial_held=hold,minimum_comp=comp,geo_worst=max(max(a[k] for k in ('focal','ordinary','opposite')) for a in rr),fd=fds)),flush=True)
if __name__=='__main__': main()
