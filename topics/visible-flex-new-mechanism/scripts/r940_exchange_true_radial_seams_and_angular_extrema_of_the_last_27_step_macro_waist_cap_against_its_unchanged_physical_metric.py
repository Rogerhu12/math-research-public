"""Exchange true curvature maxima of the complete 0.15 cap against its fixed physical initial metric."""
import sys,json,time
from pathlib import Path
import numpy as np
from scipy import sparse,ndimage
from scipy.optimize import minimize,minimize_scalar
import clarabel
from r940_move_both_entire_caps_on_the_macro_preserving_convex_space_waist_using_actual_principal_curvature_rows import World,Waist,Cap,ROLL,norm
def arrays(c,x):
    vals=[]
    for i in range(len(c.y)):
        X,N,k,ev,area,R=c.station(i,x)
        vals.append(np.column_stack((ROLL*abs(k[:,0]),ROLL*abs(k[:,1]),1-ev[:,0],ev[:,1]-1,np.einsum('ij,ij->i',X,N))))
    return np.array(vals)
def prices(v):
    return dict(focal=float(v[:,:,:2].max()),peak=float(v[:,:,2:4].max()),support=float(v[:,:,4].min()))
def fill(c,w,x):
    v=arrays(c,x);p=prices(v);n=len(c.th);seeds=[]
    for k in range(4):
        a=v[:,:,k];local=a==ndimage.maximum_filter(a,size=(11,11),mode=('nearest','wrap'))
        yy,uu=np.where(local);order=np.argsort(a[yy,uu])[::-1][:60]
        seeds.extend((k,float(c.y[yy[j]]),float(c.th[uu[j]]),float(a[yy[j],uu[j]])) for j in order)
    return p,seeds
class Exchange:
    def __init__(self,w,waist,n,m):
        self.w=w;self.waist=waist;self.n=n;self.m=m
        self.store={}
    def obj(self,y,u):
        key=(float(y),float(u%(2*np.pi)))
        if key not in self.store:
            if len(self.store)>1000:self.store.clear()
            self.store[key]=Cap(self.w,self.waist,np.array([key[0]]),np.array([key[1]]),.15,self.n,self.m)
        return self.store[key]
    def prices(self,y,u,x):
        c=self.obj(y,u);X,N,k,ev,a,rr=c.station(0,x)
        return np.array([ROLL*abs(k[0,0]),ROLL*abs(k[0,1]),1-ev[0,0],ev[0,1]-1,float(X[0]@N[0])])
    def refine(self,seeds,x):
        extra=[]
        for k in range(4):
            group=[s for s in seeds if s[0]==k][:7]
            for i,(_,y,u,val) in enumerate(group):
                # Boundary maxima in y are retained separately. Find one actual nearby maximum on each true Hermite cell.
                dy=1/512;du=2*np.pi/287
                fun=lambda z:-self.prices(float(np.clip(y+dy*z[0],0,1-1e-7)),u+du*z[1],x)[k]
                sol=minimize(fun,[0.,0.],method='Nelder-Mead',options=dict(initial_simplex=[[0.,0.],[.52,0.],[0.,.62]],xatol=.004,fatol=1e-6,maxiter=62))
                yn=float(np.clip(y+dy*sol.x[0],0,1-1e-7));un=float((u+du*sol.x[1])%(2*np.pi));extra.append((k,yn,un,float(-sol.fun)))
                if i<4:
                    for y0 in {y,float(np.clip(round(512*yn)/512,0,1-1.e-7)),float(np.clip(round(self.n*yn)/self.n,0,1-1.e-7))}:
                        ss=minimize_scalar(lambda z:-self.prices(y0,un+du*z,x)[k],bounds=(-1.4,1.4),method='bounded',options=dict(xatol=.0015,maxiter=24));extra.append((k,y0,float((un+du*ss.x)%(2*np.pi)),float(-ss.fun)))
        return extra
    def linear(self,sites,x,world_phase,caps,trust):
        n=len(x);gr=[];foc=[];yu=[]
        for y,u in sorted(sites):
            c=self.obj(y,u);st,A,e,ids=c.station(0,x,True)
            if not len(ids):continue
            X,N,k,ev,ar,R=st;G=R[0]+np.eye(2);w=1+min(2.,np.linalg.norm(R[0]));M=A[:3]/w
            _,V=np.linalg.eigh(G)
            directions=[V[:,0],V[:,1]]
            if np.ptp(ev[0])<.005:directions.extend([np.array([1,0]),np.array([0,1]),np.array([1,1])/np.sqrt(2),np.array([1,-1])/np.sqrt(2)])
            for v in directions:
                e0=v@R[0]@v;g=(v[0]**2*M[0]+np.sqrt(2)*v[0]*v[1]*M[1]+v[1]**2*M[2])
                for sign in (1,-1):
                    z=np.zeros(n);z[ids]=sign*g;gr.append((z,float(sign*e0)))
            ii=3
            for j in (0,1):
                b=ROLL*abs(k[0,j])
                if b>.92:
                    ww=3*np.clip((b-.92)/.08,.15,3);z=np.zeros(n);z[ids]=A[ii]/ww;foc.append((z,b));ii+=1
        if not gr or not foc:raise ValueError('missing true active rows')
        gs=np.stack([a for a,_ in gr]);fs=np.stack([a for a,_ in foc]);g=np.array([a for _,a in gr]);f=np.array([a for _,a in foc])
        col=np.maximum(1.,np.maximum(np.max(abs(gs),axis=0),np.max(abs(fs),axis=0)));scale=trust/col
        ga=sparse.csc_matrix(gs*scale);fa=sparse.csc_matrix(fs*scale)
        def aug(A,b):return sparse.hstack((A,sparse.csc_matrix(b[:,None])),format='csc')
        I=sparse.eye(n,format='csc');A=sparse.vstack([aug(ga,-np.ones(len(g)) if not world_phase else np.zeros(len(g))),aug(fa,-np.ones(len(f)) if world_phase else np.zeros(len(f))),aug(I,np.zeros(n)),aug(-I,np.zeros(n))],format='csc')
        rhs=np.r_[(0. if not world_phase else caps['g'])-g,(0. if world_phase else caps['f'])-f,np.ones(2*n)]
        H=sparse.diags(np.r_[np.full(n,.00035),0.],format='csc');q=np.r_[np.zeros(n),1.]
        cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=130
        res=clarabel.DefaultSolver(H,q,A,rhs,[clarabel.NonnegativeConeT(len(rhs))],cfg).solve()
        if str(res.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(res.status),rows=len(rhs))
        z=np.asarray(res.x);return scale*z[:-1],dict(status=str(res.status),rows=len(rhs),epigraph=float(z[-1]),step=float(np.linalg.norm(scale*z[:-1])))
def run(root,out):
    out.mkdir(exist_ok=True);world,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');saved=list(root.rglob('actual-015-closed-cap-after-focal-exchange.npz'));data,=saved or list(root.rglob('actual-cap-015-geometry-return.npz'));w=World(world);waist=Waist(w);sv=np.load(data)
    if float(sv['t'])!=.15:raise ValueError('wrong physical time')
    x=sv['world'].copy();ns=int(sv['ns']);mm=int(sv['mm'])
    # Include every original within-material Hermite seam as well as its center and every soft field seam. Store in chunks.
    y=np.unique(np.r_[np.arange(1024)/1024,np.arange(ns)/ns,1-1e-7]);th=2*np.pi*(np.arange(287)+.267)/287
    banks=[Cap(w,waist,j,th,.15,ns,mm) for j in np.array_split(y,12)]
    ex=Exchange(w,waist,ns,mm);sites=set();history=[];trust=.085
    if saved:
        prior,=root.rglob("actual-015-focal-exchange.json");old=json.loads(prior.read_text());sites.update((float(z[1]),float(z[2])) for row in old["history"] for z in row["worst"]);print("RESTORED PHYSICAL COEFFICIENTS AND PREVIOUS ACTIVE MATERIAL ADDRESSES",len(sites),flush=True)
    def wide(x,refine=False):
        seeds=[];p=dict(focal=0.,peak=0.,support=1e10)
        for c in banks:
            q,local=fill(c,w,x);p['focal']=max(p['focal'],q['focal']);p['peak']=max(p['peak'],q['peak']);p['support']=min(p['support'],q['support']);seeds.extend(local)
        seeds=[z for k in range(4) for z in sorted((s for s in seeds if s[0]==k),key=lambda s:-s[3])[:55]]
        extra=ex.refine(seeds,x) if refine else []
        for k,yy,uu,val in extra:
            tag='focal' if k<2 else 'peak';p[tag]=max(p[tag],val)
        return p,seeds+extra
    p,ss=wide(x,True);print('RESTORED TRUE CONTINUOUS EXTREMA SEARCH',json.dumps(dict(price=p,worst=[max((t for t in ss if t[0]==k),key=lambda t:t[3]) for k in range(4)])),flush=True)
    for it in range(24 if saved else 20):
        sites.update((y,u) for k,y,u,v in ss);phys=p['focal']>.981
        caps=dict(g=(min(.087,p['peak']+.001) if saved else max(.087,p['peak']+.002)),f=.989)
        dx,lp=ex.linear(sites,x,phys,caps,trust);accepted=False
        if dx is not None:
            for j in range(10):
                a=2.**-j;v=x+a*dx
                # Previously active continuous maxima participate in the initial nonlinear test.
                ap=np.stack([ex.prices(y,u,v) for y,u in sites]);af=ap[:,:2].max();ag=ap[:,2:4].max()
                if (phys and (af>=p['focal']-1.e-6 or ag>caps['g'])) or (not phys and (ag>=p['peak']-1e-6 or af>caps['f'])):continue
                q,trial=wide(v,False)
                if (phys and (q['focal']>=p['focal']-1.e-6 or q['peak']>caps['g'])) or (not phys and (q['peak']>=p['peak']-1e-6 or q['focal']>caps['f'])):
                    ss+=trial[:10];continue
                rr=ex.refine(trial,v)
                for k,yy,uu,z in rr:q['focal' if k<2 else 'peak']=max(q['focal' if k<2 else 'peak'],z)
                ok=(q['focal']<p['focal']-1e-6 and q['peak']<=caps['g']) if phys else (q['peak']<p['peak']-1e-6 and q['focal']<=caps['f'])
                if not ok or q['support']<.25:ss+=rr;continue
                accepted=True;p=q;x=v;ss=trial+rr
                row=dict(it=it,alpha=a,price=q,LP=lp,world_phase=phys,sites=len(sites),worst=[max((t for t in ss if t[0]==k),key=lambda t:t[3]) for k in range(4)])
                history.append(row);np.savez_compressed(out/'actual-015-closed-cap-after-focal-exchange.npz',world=x,t=.15,ns=ns,mm=mm,waist=sv['waist']);print('ACCEPTED TRUE FOCAL EXCHANGE',json.dumps(row,separators=(',',':')),flush=True);trust=min(.15,trust*1.25);break
        if not accepted:
            trust*=.35;print('NO TRUE FOCAL EXCHANGE',it,lp,trust,flush=True)
            if trust<.0003:break
    h=Cap(w,waist,np.r_[0.,(np.arange(229)+.533)/229,1-1.3e-7],2*np.pi*(np.arange(351)+.317)/351,.15,ns,mm)
    fine=h.audit(x,True);import hashlib
    target=out/'actual-015-closed-cap-after-focal-exchange.npz'
    if target.exists():print("FINAL PHYSICAL COEFFICIENT SHA256",hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)
    last=dict(history=history,price=p,independent=fine);(out/'actual-015-focal-exchange.json').write_text(json.dumps(last,separators=(',',':')));print('INDEPENDENT ACTUAL FOCAL EXCHANGE RETURN',json.dumps(dict(steps=len(history),price=p,fine=fine)),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
