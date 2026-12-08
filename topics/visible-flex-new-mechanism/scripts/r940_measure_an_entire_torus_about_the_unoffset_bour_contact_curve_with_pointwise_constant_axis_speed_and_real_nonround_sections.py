"""Build a different whole torus around the Bour contact curve itself and compare round and nonround fibers."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial.distance import pdist
from scipy.spatial import cKDTree,ConvexHull
from free_spine import data,metric_speed,diff,primitive,norm,lower,upper,move
from sections import signed_witness,log_metric,local
import scalar_graph as g
import balanced as bal

TAU=2*np.pi
def center(p,n,vv):
    u=np.arange(n)[None,:]*2*np.pi/n;k=np.fft.fftfreq(n,d=1/n)
    f,d,e,_,w,wp,_=data(u,p);m=np.hypot(d,w);fmin=p[0]-abs(p[1])-abs(p[2])
    if fmin<.25 or m.min()<.2:return None
    vs=np.asarray(vv)[:,None]
    if np.max(abs(vs))>.92*fmin:return None
    sample=np.linspace(-np.pi/2,np.pi/2,65)[None,:];S=metric_speed(sample,vs,p)
    root=sample[0,S.argmax(1)][:,None]
    if np.abs(root).max()>.53:return None
    for j in range(4):
        val,dp,dd=metric_speed(root,vs,p,True)
        if np.any(dd>-.15):return None
        root-=np.clip(dp/dd,-.05,.05)
    val,dp,dd=metric_speed(root,vs,p,True)
    if np.abs(dp).max()>.00001 or (len(vs)>1 and np.max(np.abs(np.diff(root[:,0])))>.18):return None
    if np.min(val[:,0]-np.max(np.where(abs(sample-root)>.34,S,-np.inf),axis=1))<.005:return None
    om=np.sqrt(val);r=np.sqrt(f*f-vs*vs)/om;dr=f*d/(om*om*r)
    hh=np.sign(np.sin(u-root))*np.sqrt(np.maximum(0,m*m-dr*dr));hh=np.where(abs(vs)<1e-13,-w,hh)
    # Remove the double zero before taking a square root for fine polar derivatives.
    if n>=384:
        nodes,weights=np.polynomial.legendre.leggauss(10)
        for i,(vc,rc) in enumerate(zip(vs[:,0],root[:,0])):
            x=(u[0]-rc+np.pi/2)%np.pi-np.pi/2; ix=abs(x)<.045
            _,_,sd=metric_speed(rc+x[ix,None]*(1+nodes)/2,vc,p,True)
            fac=-(sd@(weights*(1-nodes)/4))/val[i,0]
            if np.min(fac,initial=1)<=0:return None
            hh[i,ix]=np.sign(np.sin(u[0,ix]-rc))*abs(x[ix])*m[0,ix]*np.sqrt(fac)
    pu=vs*hh/(f*r);zu=-om*r*hh/f
    Sg=[p[i] for i in [4,5,6,11,13]];Cg=[p[i] for i in [7,8,10,12,14]]
    g=sum(Sg[i]*np.sin((i+1)*u)+Cg[i]*np.cos((i+1)*u) for i in range(5))
    gp=sum((i+1)*(Sg[i]*np.cos((i+1)*u)-Cg[i]*np.sin((i+1)*u)) for i in range(5))
    th=primitive(pu,k)+om*g;z=primitive(zu,k)+vs*g;c=np.cos(th);s=np.sin(th)
    C=np.stack([r*c,r*s,z],axis=-1)
    nr=(om*r*zu-vs*r*pu)/(f*m);na=vs*dr/(f*m);nz=-om*r*dr/(f*m)
    N=np.stack([nr*c-na*s,nr*s+na*c,nz],axis=-1)

    Cu=diff(C,k,1);T=Cu/norm(Cu)[...,None];N-=np.sum(N*T,axis=-1)[...,None]*T;N/=norm(N)[...,None]
    return dict(C=C,N=N,T=T,B=np.cross(T,N),speed=norm(Cu),true_speed=np.sqrt(m*m+f*f*gp*gp)[0],
                u=u[0],v=vs[:,0],omega=om[:,0],root=root[:,0],period=float(max(abs(pu.mean(1)).max(),abs(zu.mean(1)).max())))
def pitches(p,nt):
    return np.linspace(p[15],p[16],nt)*(p[0]-abs(p[1])-abs(p[2]))
def tube_marks(c,i,R):
    w=np.arange(12)*TAU/12
    C,N,B=[c[z][i,::max(1,c[z].shape[1]//32)] for z in ['C','N','B']]
    return (C[:,None]+R*(N[:,None]*np.cos(w)[None,:,None]+B[:,None]*np.sin(w)[None,:,None])).reshape(-1,3)
def assess(p,n,nt,full=False):
    vv=pitches(p,nt);c=center(p,n,vv)
    if c is None or abs(vv[-1]-vv[0])<.04:return None
    C,T=c['C'],c['T'];k=np.fft.fftfreq(n,1/n)
    curvature=norm(np.cross(diff(C,k,1),diff(C,k,2)))/c['speed']**3
    ii,jj=np.triu_indices(n,1);reach=[];D=[]
    for x,t,ku in zip(C,T,curvature):
        dx=x[ii]-x[jj];dd=(dx*dx).sum(-1);q=np.maximum(norm(np.cross(dx,t[ii])),norm(np.cross(dx,t[jj])))
        reach.append(min(1/ku.max(),np.min(dd/np.maximum(2*q,1e-18))));D.append(np.sqrt(dd.max()))
    R=min(reach)/2;d0=min(D[0],D[-1])+2*R;ge=R/d0
    if R<=0 or not np.isfinite(ge):return None
    i0=-1 if D[-1]<D[0] else 0;i1=0 if i0==-1 else -1
    x,y=[tube_marks(c,i,R) for i in (i0,i1)]
    # Every individual chord change gives a valid two-mark certificate for both orthogonal branches.
    chord=np.max(abs(pdist(x)-pdist(y)))*.5/d0
    centered=[z-z.mean(axis=0) for z in [x,y]]
    sv=np.linalg.svd(centered[0].T@centered[1]/len(x),compute_uv=False)
    rms=np.sqrt(max(0.,sum(np.mean((z*z).sum(-1)) for z in centered)-2*sv.sum()))/d0
    shape=abs(D[0]-D[-1])/(2*d0)
    out=dict(parameter=p.tolist(),pitch=vv.tolist(),initial=i0,radius=R,D0=d0,
             diameter=(np.array(D)+2*R).tolist(),center_reach=reach,reach_fraction=ge,
             chord=float(chord),rms=float(rms),shape=float(shape),score=0.)
    out['macro']=max(out['chord'],out['rms'])
    if full:
        W=[signed_witness(x,y,sg) for sg in (1,-1)]
        out['weights']=W;out['macro']=max(out['macro'],min(z['lower'] for z in W)/d0)
        out.update(pointwise_speed_error=float(abs(c['speed']-c['true_speed']).max()),
                   area=TAU**2*R*c['true_speed'].mean(),meridian=TAU*R,
                   center_length=TAU*c['true_speed'].mean(),period=c['period'])
    out['score']=min(.01,ge-.101)*4+min(.035,out['macro']-.307)+min(.02,shape)
    return out
class Tube:
    def __init__(self,p,v,R,ell,n=1024):
        f=center(p,n,[v]);self.C=g.curve(f['C'][0]);self.Cu=self.C.derivative();self.omega=f['omega'][0];self.R=R;self.v=v
        self.ell=ell
        # Nonround sections of the same intrinsic perimeter, expressed in the inherited normal frame.
        a,b=np.exp([ell,-ell]);theta=np.arange(4096)*TAU/4096;scale=R/np.mean(np.hypot(a*np.sin(theta),b*np.cos(theta)))
        self.ab=np.array([a,b])*scale
    def field(self,u,w):
        uu,ww=np.broadcast_arrays(u,w);U=g.J(uu,1.,0.);W=g.J(ww,0.,1.)
        C=g.get(self.C,U);Cu=g.get(self.Cu,U);mag=bal.length(Cu);T=[z/mag for z in Cu]
        S=[-self.omega*C[1],self.omega*C[0],self.v+U*0]
        N=bal.cross(S,Cu);mag=bal.length(N);N=[z/mag for z in N];B=bal.cross(T,N)
        a,b=self.ab;X=[x+a*g.W.cs(W)*y+b*g.W.sn(W)*z for x,y,z in zip(C,N,B)]
        return g.asarray(X,uu.shape)
def check(p,raw,out,tag):
    R=raw['radius'];vs=raw['pitch'] if raw['initial']==0 else raw['pitch'][::-1]
    us=(np.arange(131)+.2)*TAU/131;ws=(np.arange(99)+.31)*TAU/99
    for e in (0.,.035,-.035,.08):
        rows=[];grams=[];ends=[]
        for i,v in enumerate(vs):
            m=Tube(p,v,R,e);z=m.field(us[:,None],ws[None,:]);A=z[...,1,:];B=z[...,2,:]
            G=np.stack([(A*A).sum(-1),(A*B).sum(-1),(B*B).sum(-1)],-1);grams.append(G)
            N=np.cross(A,B);ar=norm(N);N/=ar[...,None];N=N.reshape(-1,3)
            x=z[...,0,:].reshape(-1,3);H=x[ConvexHull(x).vertices];D=np.sqrt(pdist(H,'sqeuclidean').max())
            if i==0:r=D/10
            tree=cKDTree(x);ball=min(tree.query(x+sg*r*N)[0].min()-r for sg in (1,-1))
            opp=cKDTree(x+r*N).query(x-r*N)[0].min()-2*r
            rows.append(dict(v=v,D=D,area=ar.mean()*TAU**2,meridian_error=float(abs(norm(B).mean(1)*TAU-R*TAU).max()),
                             focal=float(local(z)[2].max()*r),ball=float(ball),opposite=float(opp)))
            if i in (0,len(vs)-1):
                ends.append(z[::4,::3,0,:].reshape(-1,3))
                np.savez_compressed(out/f'{tag}-ellipticity-{e}-endpoint-{i}.npz',u=us,w=ws,W=z,parameters=p,R=R,v=v,ab=m.ab)
        marks=[signed_witness(*ends,sg) for sg in (1,-1)]
        total=dict(rows=rows,weights=marks,macro=min(x['lower'] for x in marks)/rows[0]['D'],
            maximum_pair_log=float(max(log_metric(x,y).max() for i,x in enumerate(grams) for y in grams[:i])),
            area_range=float(np.ptp([i['area'] for i in rows])),unmarked_lower=abs(rows[0]['D']-rows[-1]['D'])/2)
        (out/f'{tag}-ellipticity-{e}.json').write_text(json.dumps(total,indent=1))
        print('complete unoffset body',tag,e,total['macro'],total['unmarked_lower'],total['maximum_pair_log'],total['area_range'],max(x['focal'] for x in rows),min(min(x['ball'],x['opposite']) for x in rows),flush=True)
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    p=np.array([1.0452110403813963,0.31807054136181295,-0.006982015727655463,0.029349320350420195,1.1252274715993116,-0.25510090476425257,-0.04170874138316143,-0.27134088042310617,0.06067661340946321,0.2683941618330342,0.05938261620589232,0.0066256605022413035,-0.013172503795656527,-0.008053318069059179,-0.0050268644807046,-0.6616636459683186,0.42381543078421907])
    other=np.array(json.loads((Path('previous')/'fixed-radius-and-common-hard-shape.json').read_text())['selected'])
    rng=np.random.default_rng(240871);parents=[p,other];hist=[]
    for start in parents[:2]:
        now=start.copy();base=assess(now,72,7);hist.append(base)
        for amp in (1.3,.78,.47,.30,.17,.095):
            trial=[]
            for j in range(62):
                pp=np.clip(now+amp*move*rng.normal(size=len(p)),lower,upper)
                if j%4==0:pp[15:]+=rng.normal(0,.09,2)
                z=assess(pp,72,7)
                if z:trial.append(z)
            if trial:
                best=max(trial,key=lambda z:z['score'])
                if best['score']>base['score']:base=best;now=np.array(base['parameter'])
                hist.append(base)
        parents.append(now)
    rec=[]
    for i,pp in enumerate(parents):
        a=assess(pp,384,25,True);rec.append(a)
        print('actual unoffset center',i,a['reach_fraction'],a['macro'],a['shape'],a['D0'],a['radius'],a['pointwise_speed_error'],flush=True)
    (out/'all-unoffset-centerlines.json').write_text(json.dumps(dict(rows=rec,accepted=hist),indent=1))
    best=max(range(len(parents)),key=lambda i:rec[i]['score'])
    for idx in sorted(set([0,best])):
        check(parents[idx],rec[idx],out,str(idx))
if __name__=='__main__':main()
