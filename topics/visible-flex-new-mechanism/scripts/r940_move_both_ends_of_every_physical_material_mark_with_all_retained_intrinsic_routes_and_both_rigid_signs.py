"""Move both ends of every marked pair and continuously shorten genuine physical surface routes on the fixed thick worlds."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial.transform import Rotation
import r940_match_free_material_points_on_the_two_integral_spheres_by_intrinsic_windows_and_interpolate_them_by_complete_smooth_twists as prior

initial=prior.initial
joint=prior.joint
free=prior.free
R=.80762


def unit(n):
    return n/np.linalg.norm(n,axis=-1)[...,None]


class Surface:
    def __init__(self,axes,coeff,scale,offset):
        self.axes=axes;self.c=np.array(coeff);self.s=scale;self.d=offset
        self.p=[np.polynomial.legendre.Legendre.basis(j) for j in range(7)]
        self.dp=[p.deriv() for p in self.p]
    def evaluate(self,n):
        x=n@self.axes.T;uu=np.zeros(len(n));g=np.zeros_like(n)
        for ell in range(7):
            ii=slice(ell**2,(ell+1)**2);zz=x[:,ii]
            pp=self.dp[ell](zz)*self.c[ii]
            uu+=self.p[ell](zz)@self.c[ii]
            g+=pp@self.axes[ii]-(pp*zz).sum(axis=1)[:,None]*n
        N=unit(uu[:,None]*n+g)
        return self.s*n/uu[:,None]+self.d*N,N


def lower(x,n,i,j):
    v=x[j]-x[i];c=np.linalg.norm(v,axis=1);v/=c[:,None]
    alpha=np.arcsin(np.minimum(1.,np.abs((n[i]*v).sum(axis=1))))
    beta=np.arcsin(np.minimum(1.,np.abs((n[j]*v).sum(axis=1))))
    # Lower lengths in successive passes give disjoint endpoint intervals on every true minimizing geodesic.
    ans=c.copy()
    for _ in range(4):
        f=np.minimum(R,ans/np.maximum(alpha+beta,1e-12))
        a=alpha*f;b=beta*f
        ans=c+a+b-R*(np.sin(alpha)-np.sin(alpha-a/R)+np.sin(beta)-np.sin(beta-b/R))
    return ans


def secant(c):
    # The continuation outside 2R is used only for optimization. Actual routes must have c<2R.
    z=c/(2*R);k=.98
    return 2*R*(np.arcsin(np.minimum(k,z))+np.maximum(0,z-k)/np.sqrt(1-k*k))


class Routes:
    def __init__(self,surface,rays):
        self.surface=surface;self.base=rays;self.xyz=surface.evaluate(rays)[0];self.tree=cKDTree(self.xyz)
        self.e=self.tree.query_pairs(1.72*R,output_type='ndarray');a,b=self.e.T
        self.l=secant(np.linalg.norm(self.xyz[a]-self.xyz[b],axis=1))
    def paths(self,n):
        x=self.surface.evaluate(n)[0];m=len(x);nn=len(self.base)
        aa=self.e[:,0].tolist();bb=self.e[:,1].tolist();ll=self.l.tolist()
        for i,v in enumerate(x):
            ids=self.tree.query_ball_point(v,1.72*R);aa.extend(ids);bb.extend([nn+i]*len(ids));ll.extend(secant(np.linalg.norm(self.xyz[ids]-v,axis=1)).tolist())
        for i in range(m):
            for j in range(i):
                d=np.linalg.norm(x[i]-x[j])
                if d<1.72*R:aa.append(nn+j);bb.append(nn+i);ll.append(float(secant(d)))
        mat=csr_matrix((np.r_[ll,ll],(np.r_[aa,bb],np.r_[bb,aa])),shape=(nn+m,nn+m))
        d,pred=dijkstra(mat,directed=False,indices=np.arange(nn,nn+m),return_predecessors=True)
        out=[];points=np.vstack((self.base,n))
        for i,j in zip(*np.triu_indices(m,1)):
            k=nn+j;a=[]
            while k!=nn+i:
                assert k>=0;a.append(k);k=pred[i,k]
            idx=[nn+i]+a[::-1];out.append(points[idx])
        return out


def shorten(surface,path):
    if len(path)<3:return path
    # Shortening minimizes a sum of certified-radius chord bounds over genuine raw sphere directions.
    n=path[1:-1].copy();E=joint.local_frame(n);xend=surface.evaluate(path[[0,-1]])[0]
    def points(z):return unit(n+np.einsum('nij,nj->ni',E,z.reshape(-1,2)))
    def fun(z):
        pp=points(z);X=surface.evaluate(pp)[0];xy=np.vstack((xend[0],X,xend[1]))
        return secant(np.linalg.norm(np.diff(xy,axis=0),axis=1)).sum()
    z=np.zeros(2*len(n));opt=minimize(fun,z,method='L-BFGS-B',bounds=[(-.08,.08)]*len(z),options=dict(maxiter=14,ftol=2e-9,maxls=12))
    ans=np.vstack((path[0],points(opt.x),path[-1]))
    if np.max(np.linalg.norm(np.diff(surface.evaluate(ans)[0],axis=0),axis=1))>1.94*R:return path
    return ans


class Bank:
    def __init__(self,surface,count):
        self.surface=surface;self.pair=list(zip(*np.triu_indices(count,1)));self.bank=[[] for i in self.pair]
    def add(self,paths):
        for k,q in enumerate(paths):
            assert len(q)>=2
            v=self.surface.evaluate(q)[0]
            if len(v)==2:entry=(None,None,0.)
            else:entry=(v[1].copy(),v[-2].copy(),float(secant(np.linalg.norm(np.diff(v[1:-1],axis=0),axis=1)).sum()))
            if not any((a[0] is None and entry[0] is None) or (a[0] is not None and entry[0] is not None and np.linalg.norm(a[0]-entry[0])+np.linalg.norm(a[1]-entry[1])+abs(a[2]-entry[2])<1e-8) for a in self.bank[k]):self.bank[k].append(entry)
    def margins(self,x,other):
        results=[]
        for k,(i,j) in enumerate(self.pair):
            for a,b,s in self.bank[k]:
                if a is None:
                    dots=np.array([np.linalg.norm(x[j]-x[i])])
                else:dots=np.array([np.linalg.norm(x[i]-a),np.linalg.norm(x[j]-b)])
                # If a trial loses a formerly valid short edge, the route ceases to be a constraint.
                if max(dots)>1.95*R:results.append(2.)
                else:results.append(s+secant(dots).sum()-other[k])
        return np.array(results)
    def minmargin(self,x,other):
        return self.margins(x,other).min()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    get=lambda s:np.load(next(root.rglob(s)))
    saved=get('free-two-way-intrinsic-material-correspondences-and-global-latitude-twist-isotopy.npz')
    world=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz');old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    ch=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    ep=json.loads(next(root.rglob('true-steiner-corrected-terminal-geometry.json')).read_text())
    coeff=old['coeff'];donor=old['donor'];ax=world['axes'];j=ch['interval'];t=ch['local_time']
    C=(1-t)*coeff[j]+t*coeff[j+1]+np.mean(ch['beta'])*donor
    surfaces=[Surface(ax,C,float(arb(ch['s']).mid()),float(arb(ch['d']).mid())),Surface(ax,world['coeff'][-1],float(arb(ep['s']).mid()),float(arb(ep['d']).mid()))]
    n0,n1=saved['initial'].copy(),saved['terminal'].copy();m=len(n0);i,jj=np.triu_indices(m,1)
    fine=joint.sphere(cfg['graph'])[0];graphs=[Routes(s,unit(fine@Rotation.from_rotvec([.021,.062,-.049]).as_matrix())) for s in surfaces]
    banks=[Bank(s,m) for s in surfaces];hist=[];attempts=[];frames=[]
    def local(z,a,b):
        zz=z[:-1].reshape(2,m,2)
        return [unit(p+np.einsum('nij,nj->ni',joint.local_frame(p),d)) for p,d in zip((a,b),zz)]
    def update_graph(ns,round_num):
        for side,(gg,b,q) in enumerate(zip(graphs,banks,ns)):
            paths=gg.paths(q);b.add(paths)
            if round_num in cfg['shorten']:
                shorter=[shorten(surfaces[side],pt) for pt in paths]
                b.add(shorter)
    for it in range(cfg['steps']+1):
        ns=[n0,n1];update_graph(ns,it);xy=[s.evaluate(n) for s,n in zip(surfaces,ns)]
        ws=[free.weights(xy[0][0],xy[1][0],sg,90) for sg in (1,-1)]
        def face(ns,targ):
            (x,n),(y,v)=[s.evaluate(p) for s,p in zip(surfaces,ns)]
            lo=[lower(x,n,i,jj),lower(y,v,i,jj)]
            mag=np.array([free.motion(x,y,w,sg)[0] for w,sg in zip(ws,(1,-1))])
            mar=[banks[0].margins(x,lo[1]),banks[1].margins(y,lo[0])]
            return mag,np.concatenate(mar)
        mag,mar=face(ns,0);score=min(mag)-4*max(0,-mar.min())
        hist.append([it,*mag,mar.min(),score,sum(map(len,banks[0].bank)),sum(map(len,banks[1].bank))]);frames.append(ns)
        print('CONTINUOUS DOUBLE-ENDED CONFIGURATION WITH PHYSICAL PATH EXCHANGE',hist[-1],flush=True)
        np.savez_compressed(out/'continuous-two-ended-marks-and-shortened-physical-route-exchange.npz',frames=frames,history=hist,weights=ws,attempts=attempts)
        if it==cfg['steps']:break
        def fn(z):
            a,rr=face(local(z,n0,n1),z[-1]);return np.r_[a-z[-1],rr+.0000003]
        zero=np.r_[np.zeros(4*m),min(mag)]
        res=minimize(lambda z:-z[-1]+.018*np.dot(z[:-1],z[:-1]),zero,method='SLSQP',bounds=[(-cfg['trust'],cfg['trust'])]*(4*m)+[(.2,4.)],constraints=[dict(type='ineq',fun=fn)],options=dict(maxiter=45,ftol=1e-8,disp=False))
        found=False
        for alpha in [1.,.5,.25,.125,.0625]:
            cand=local(alpha*res.x,n0,n1);a,v=face(cand,0)
            # Price the actual graph on each fresh trial, and keep any newly shorter routes in the next solve.
            for gg,bank,n in zip(graphs,banks,cand):bank.add(gg.paths(n))
            a,v=face(cand,0);after=min(a)-4*max(0,-v.min());attempts.append([it,alpha,int(res.success),*a,v.min(),after])
            if after>score+.000001 and v.min()>=min(-.001,mar.min())-.002:
                n0,n1=cand;found=True;break
        if not found:break
    xy=[s.evaluate(n) for s,n in zip(surfaces,(n0,n1))]
    W=[free.weights(xy[0][0],xy[1][0],sg,130) for sg in (1,-1)]
    dy=initial.dy;axes=[[dy(z) for z in row] for row in ax];b=dy(ch['beta'][0]).union(dy(ch['beta'][1]))
    C=[(1-dy(t))*dy(a)+dy(t)*dy(c)+b*dy(v) for a,c,v in zip(coeff[j],coeff[j+1],donor)];D=[dy(z) for z in world['coeff'][-1]]
    xx=[initial.point(q,C,axes,arb(ch['s']),arb(ch['d'])) for q in n0];yy=[initial.point(q,D,axes,arb(ep['s']),arb(ep['d'])) for q in n1]
    mag=[initial.price.signed(xx,yy,wi,sg) for sg,wi in zip((1,-1),W)]
    print('DIRECTED SIGNED WITNESSES FOR THE TRUE FINAL SIX MARKS',*[str(z) for z in mag],flush=True)
    act,err=prior.make_twists(n0,n1)
    np.savez_compressed(out/'final-six-physical-marks-and-exact-global-twists-after-continuous-exchange.npz',initial=n0,terminal=n1,weights=W,actions=act,error=err,directed=[float(z.lower())-1e-9 for z in mag],attempts=attempts)
if __name__=='__main__':
    main()
