"""Start at the exact saved five-step physical field. Test the full two-Poisson
adjoint independently and accept only actual nonzero world steps with both
geometric macro checks and the rolling sample checked on the held layout."""
import json,math,pathlib
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import r940_differentiate_all_marked_harmonic_torus_area_moments_with_two_periodic_poisson_solutions_on_the_actual_closed_shape as adj
import r940_relabel_the_five_step_physical_torus_by_local_periodic_fields_under_all_time_relative_spectral_constraints as reg
world=reg.world;TWO=2*np.pi
def layout(ns,nu):
    return np.stack(np.meshgrid((np.arange(ns)/ns+1/8)%1,np.arange(nu)/nu,indexing='ij'),axis=-1).reshape(-1,2)
def clock(h):
    x=h/.7
    return np.array([math.comb(4,i)*x**i*(1-x)**(4-i) for i in range(5)])
class Bank:
    def __init__(self,scene,hs,n,m,labels,width):
        self.n=n;self.m=m;self.hs=np.asarray(hs);self.clock=np.array([clock(h) for h in hs]);self.width=width;self.L=scene.L;self.labels=labels
        self.W=[];self.center=[];self.gg=[];self.phi=[];self.T=[];self.mark0=[]
        x=layout(n,m);L=np.array([scene.L,TWO])
        for h in hs:
            st=x*L;W=np.concatenate([scene.six(h,st[k:k+3072,0],st[k:k+3072,1]) for k in range(0,len(st),3072)])
            self.W.append(W);p=scene.six(h,labels[:,0]*L[0],labels[:,1]*L[1])[:,0]
            self.center.append(p);phi,gg,*_=world.phys(W[:,0],p,width)
            self.gg.append(gg);self.phi.append(phi)
            self.T.append(W[:,1:3]*L[None,:,None])
            self.mark0.append(scene.six(h,np.array([L[0]/8,5*L[0]/8]),np.zeros(2))[:,0])
    def model(self,v,j):
        c=np.tensordot(self.clock[j],v,axes=1)
        J=np.eye(3)+np.einsum('pbi,bj->pji',self.gg[j],c)
        t=self.T[j]@J.swapaxes(-1,-2)
        return c,t
    def objective(self,v,orig_area,whiten,need=False):
        P=[]
        for j in range(len(self.hs)):
            c,t=self.model(v,j);P.append(adj.Periods(t.reshape(self.n,self.m,2,3)))
        diag,loads,trans=adj.stress(P,adj.modes(4),orig_area,whiten,loads=need)
        diag['poisson_relative_residual']=max(max(s.stats) for s in P)
        if not need:return diag
        g=np.zeros_like(v)
        for j,w in enumerate(self.clock):
            B=np.einsum('pbd,pid->pib',self.gg[j],self.T[j])
            rhs=np.einsum('pib,pid->bd',B,loads[j].reshape(-1,2,3))
            g+=w[:,None,None]*rhs[None]
        return diag,g,trans
    def geometry(self,v):
        logs=[];rads=[];foc=[];D=[];marks=[]
        for j in range(len(self.hs)):
            c,t=self.model(v,j);logs.append((t@t.swapaxes(-1,-2))[:,(0,0,1),(0,1,1)])
            W=world.composed_six(self.W[j],c,self.center[j],self.width);X=W[:,0];V=W[:,1:3]
            normal=np.cross(V[:,1],V[:,0]);normal/=np.linalg.norm(normal,axis=1)[:,None]
            gram=V@V.swapaxes(-1,-2);inv=np.linalg.inv(np.linalg.cholesky(gram))
            acc=np.einsum('pid,pd->pi',W[:,3:],normal)
            II=acc[:,[0,1,1,2]].reshape(-1,2,2)
            foc.append(float(1/np.max(abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))))));rr,_=world.collect_balls(X,normal);rads.append(rr)
            if j in (0,len(self.hs)-1):
                D.append(float(pdist(X[ConvexHull(X).vertices]).max()))
                yy=self.mark0[j];ph,*_=world.phys(yy,self.center[j],self.width);marks.append(np.linalg.norm(np.diff(yy+ph@c,axis=0)))
        return dict(two_time_log=float(reg.pa.pair_extrema(np.asarray(logs))[0].max()),focal=float(min(foc)),radii=np.min(rads,axis=0).tolist(),
                    initial_D=D[0],final_D=D[-1],marked=abs(marks[0]-marks[-1])/2)
def lip(v,width):
    return max(np.linalg.norm(c[:3])/4+np.exp(-.5)*np.sum(np.linalg.norm(c[3:],axis=1)/width) for c in v)
def main():
    book=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    scene=reg.Scene(book,reg.pa.bsh.prep(384,12288))
    labels=np.array([((i+.35*j)/12%1,(j/3+(i%2)/12)%1) for i in range(12) for j in range(3)])
    width=np.array([1.38 if j%3==0 else 1.75 for j in range(len(labels))])
    tiny=Bank(scene,np.linspace(0,.7,5),33,17,labels,width)
    fit=Bank(scene,np.linspace(0,.7,9),49,23,labels,width)
    held=Bank(scene,np.linspace(0,.7,15),71,33,labels,width)
    phys=Bank(scene,np.linspace(0,.7,25),144,48,labels,width)
    t=tiny.T[0].reshape(tiny.n,tiny.m,2,3);obj=adj.Periods(t);ref=obj.density.mean();whiten=np.linalg.inv(np.linalg.cholesky(obj.H))
    v=np.zeros((5,3+len(labels),3));t0,g,_=tiny.objective(v,ref,whiten,True);rng=np.random.default_rng(31907);fd=[]
    for _ in range(2):
        d=rng.standard_normal(v.shape);d/=np.max(np.linalg.norm(d,axis=-1));analytic=float(np.sum(g*d));rr=[]
        for q in (2e-3,5e-4,1.25e-4):
            n=(tiny.objective(v+q*d,ref,whiten)['J']-tiny.objective(v-q*d,ref,whiten)['J'])/(2*q)
            rr.append([q,float(n),float(abs(n-analytic))])
        assert rr[-1][2]<max(2e-8,abs(analytic)*5e-5)
        fd.append(dict(analytic=analytic,quotients=rr))
    baseline=held.objective(v,ref,whiten);initial_geo=phys.geometry(v);best=baseline;history=[v.copy()];report=[]
    for it in range(4):
        state,g,_=fit.objective(v,ref,whiten,True)
        # Precondition affine and compact translations by their native gradient scale.
        g[:,:3]*=.12;g[:,3:]*=width[None,:,None]**2
        d=-g/max(1e-16,np.max(np.linalg.norm(g,axis=-1)));attempts=[];accepted=None
        for a in (.06,.035,.022,.014,.008,.004,.002,.001,.0004):
            trial=v+a*d;L=lip(trial,width)
            if L>=.65:continue
            coarse=fit.objective(trial,ref,whiten)
            if coarse['J']>=state['J']-2e-10:continue
            q=phys.geometry(trial);r=min(q['focal'],*q['radii'])
            attempts.append([a,L,coarse['J'],q['initial_D'],r,q['marked']])
            if r<=.9495 or q['initial_D']>9.471 or q['marked']<2.90 or q['final_D']-q['initial_D']<2.8:continue
            check=held.objective(trial,ref,whiten)
            if check['J']<best['J']-2e-10:
                best=check;v=trial;history.append(v.copy());accepted=a;break
        report.append(dict(step=it,accepted=accepted,attempts=attempts))
        print('PRESSURE',it,accepted,best['J'],flush=True)
        if accepted is None:break
    geo=phys.geometry(v);hs=np.linspace(0,.7,57);x=layout(96,32);six=[]
    for h in hs:
        p=scene.six(h,labels[:,0]*scene.L,labels[:,1]*TWO)[:,0];W=scene.six(h,x[:,0]*scene.L,x[:,1]*TWO)
        c=np.tensordot(clock(h),v,axes=1);six.append(world.composed_six(W,c,p,width).reshape(96,32,6,3))
    np.savez_compressed('five-step-torus-after-true-harmonic-density-world-pressure.npz',six=np.asarray(six),phase=hs,
         material_coordinates=x,controls=v,history=np.asarray(history),site=labels,width=width,original_world=book['final'])
    out=dict(fd=fd,initial=baseline,final=best,initial_geometry=initial_geo,final_geometry=geo,world_slope_bound=lip(v,width),steps=report)
    with open('actual-world-shape-steps-from-the-two-periodic-poisson-adjoints.json','w') as f:
        json.dump(out,f)
    print('RESULT '+json.dumps(dict(fd=fd,initial_J=baseline['J'],final_J=best['J'],initial_geometry=initial_geo,final_geometry=geo,
             slope=lip(v,width),steps=[q['accepted'] for q in report]),separators=(',',':')))
if __name__=='__main__':main()
