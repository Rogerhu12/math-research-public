"""Find and keep real off-grid space-time contacts of the saved physical and material sphere."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import minimize,linprog
from scipy.spatial.transform import Rotation
import r940_couple_positive_axial_latitude_changes_to_true_fold_motion_of_the_released_two_endpoint_sphere as lat
tr=lat.tr
def frame(n):return lat.loop.core.frames(np.asarray(n)[None])[0]
class Whole:
    def __init__(self,root,state,cfg,order):
        self.M=lat.Model(root,state,order,state['fold_guide'])
        base=np.load(next(root.rglob('frozen-full-tensor-parallel-physical-and-material-movie.npz')))
        ws=base['weights'];use=ws.max(axis=0)>0;self.weights=ws[:,use];self.marks=base['marked'][use]
        self.L=cfg['levels'];self.R=cfg['diameter_upper']/10;self.initial={};self.cache={}
        self.q0=np.zeros((2,self.M.D.shape[1]));self.c0=np.zeros((6,2,2));self.d0,self.s0,self.m0=self.M.physical(self.q0,0)
        self.X0=self.M.world(0.,self.marks,self.d0,self.s0,self.c0,self.L)[0]
    def phys(self,q,t):
        key=float(t),q.tobytes()
        if key not in self.cache:
            if len(self.cache)>3000:self.cache.clear()
            self.cache[key]=self.M.physical(q,float(t))
        return self.cache[key]
    def output(self,x,t,p):
        q,c=self.M.split(x);d,s,m=self.phys(q,t);_,G,k,h=self.M.world(t,p,d,s,c,self.L)
        key=p.tobytes()
        if key not in self.initial:
            if len(self.initial)>5000:self.initial.clear()
            g0=self.M.world(0.,p,self.d0,self.s0,self.c0,self.L)[1];self.initial[key]=np.linalg.inv(np.linalg.cholesky(g0))
        g=lat.old.specs(G,self.initial[key])
        return np.column_stack((abs(g).max(axis=1),self.R*abs(k).max(axis=1),h-self.R)),m-self.m0
    def signs(self,x):
        q,c=self.M.split(x);d,s,m=self.phys(q,1.);x1=self.M.world(1.,self.marks,d,s,c,self.L)[0]
        return lat.old.signed_values(self.X0,x1,self.weights)-3*self.R
    def dense(self,x,sites,times):
        rows=[];m=[]
        for t in times:
            v,d=self.output(x,t,sites);rows.append(v);m.append(d)
        return np.array(rows),np.asarray(m),self.signs(x)
    def pack(self,x,groups,mt):
        out=[]
        for t,ps,kinds in groups:
            vals,_=self.output(x,t,ps)
            out.extend(vals[np.arange(len(ps)),kinds])
        q,_=self.M.split(x);m=[self.phys(q,t)[2]-self.m0 for t in mt]
        return np.r_[out,m,self.signs(x)]
def starts(v,ts,sites,kind,count):
    a=v[:,:,kind] if kind!=2 else -v[:,:,kind];keep=[]
    for ind in np.argsort(-a.ravel()):
        i,j=np.unravel_index(ind,a.shape);t=ts[i];p=sites[j]
        if any(abs(t-q[0])<.11 and p@q[1]>.965 for q in keep):continue
        keep.append((float(t),p))
        if len(keep)>=count:break
    return keep
def oracle(W,x,v,ts,sites,count,cfg):
    arr=[]
    for k,nc in enumerate(count):
        for t0,p0 in starts(v,ts,sites,k,nc):
            e=frame(p0);sg=-1 if k<2 else 1
            def addr(z):return float(z[2]),lat.unit(p0+e@z[:2])
            def fun(z):
                t,p=addr(z);return sg*W.output(x,t,p[None])[0][0,k]
            ini=np.array([0.,0.,t0]);q=minimize(fun,ini,method='L-BFGS-B',
                bounds=[(-.22,.22),(-.22,.22),(max(0,t0-.09),min(1,t0+.09))],
                options={'ftol':2e-11,'gtol':8e-6,'maxiter':cfg['oracle_iterations'],'maxls':15})
            t,p=addr(q.x if q.fun<=fun(ini) else ini);arr.append((k,t,p))
    return arr
def groups(rows):
    by={}
    for k,t,p in rows:by.setdefault(t,[]).append((k,p))
    return [(t,np.array([p for k,p in data]),np.array([k for k,p in data])) for t,data in sorted(by.items())]
def addrows(bank,new):
    for k,t,p in new:
        if not any(j==k and abs(t-b)<1e-7 and np.dot(p,q)>1-2e-10 for j,b,q in bank):bank.append((k,t,p))
def values(b,ks,mt):
    n=len(ks);return np.array([b[:n][ks==0].max(),b[:n][ks==1].max(),b[:n][ks==2].min(),
              abs(b[n:n+len(mt)]).max(),min(b[-2:])])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    state=np.load(next(root.rglob('actual-sphere-after-changing-its-physical-folds-and-positive-latitude-densities.npz')))
    W=Whole(root,state,cfg,cfg['order']);x=np.r_[state['fold_time_coefficients'].ravel(),state['latitude_and_twist'].ravel()]
    p=lat.loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([.117,.044,-.08]).as_matrix()
    ts=np.linspace(0,1,cfg['times']);mt=list(ts);bank=[];history=[];trials=[];initial=x.copy()
    for step in range(cfg['steps']+1):
        v,m,ss=W.dense(x,p,ts);ad=oracle(W,x,v,ts,p,cfg['contacts'],cfg);addrows(bank,ad)
        for k,n in enumerate(cfg['mesh_contacts']):
            a=(v[:,:,k] if k<2 else -v[:,:,k]);ind=np.argsort(-a.ravel())[:n]
            addrows(bank,[(k,float(ts[i]),p[j]) for i,j in zip(*np.unravel_index(ind,a.shape))])
        G=groups(bank);ks=np.concatenate([g[2] for g in G]);b=W.pack(x,G,mt);v0=values(b,ks,mt)
        print('TRUE SPACE TIME CONTACTS ON THE ACTUAL POSITION',step,len(bank),v0.tolist(),flush=True)
        history.append([step,len(bank),*v0.tolist()]);np.savez_compressed(out/'retained-real-spherical-space-time-contacts.npz',rows=np.array([[k,t,*p0] for k,t,p0 in bank]))
        if step==cfg['steps']:break
        fd=cfg['fd'];J=np.array([(W.pack(x+y,G,mt)-W.pack(x-y,G,mt))/(2*fd) for y in np.eye(len(x))*fd]).T
        A=[];B=[];n=len(ks);T=len(mt)
        for j,(z,row) in enumerate(zip(b,J)):
            if j<n:
                k=ks[j]
                if k==2:A.append(np.r_[-row,0.,0.,0.]);B.append(z-.02)
                else:
                    slack=np.zeros(3);slack[k]=-1
                    A.append(np.r_[row,slack]);B.append(-z)
            elif j<n+T:
                A.extend([np.r_[row,0.,0.,-1.],np.r_[-row,0.,0.,-1.]]);B.extend([-z,z])
            else:A.append(np.r_[-row,0.,0.,0.]);B.append(z-cfg['sign_guard'])
        restore=max(0.,v0[1]-cfg['focal_goal']);w=min(.97,.45+18*restore)
        c=np.r_[np.zeros(len(x)),.83*(1-w)/v0[0],w,.17*(1-w)/v0[3]]
        trust=np.r_[np.full(len(x)-24,cfg['physical_trust']),np.full(24,cfg['material_trust'])]
        lp=linprog(c,A_ub=A,b_ub=B,bounds=[(-v,v) for v in trust]+[(0.,v0[0]-3e-6),(0.,None),(0.,v0[3]-2e-6)],method='highs')
        if not lp.success:
            lp=linprog(c,A_ub=A,b_ub=B,bounds=[(-v,v) for v in trust]+[(0.,v0[0]+1e-10),(0.,None),(0.,v0[3]+1e-10)],method='highs')
        if not lp.success:break
        for a in [1.,.5,.25,.125,.0625,.03125,.015625]:
            y=x+a*lp.x[:-3];q,c0=W.M.split(y)
            if lat.floor_map(c0,W.L)[0]<.3:continue
            nv=values(W.pack(y,G,mt),ks,mt);trials.append([step,a,*nv.tolist()])
            if nv[0]>v0[0]+1e-7 or nv[3]>v0[3]+1e-6 or min(nv[2],nv[4])<=0:continue
            if restore>0 and nv[1]>=v0[1]-1e-6:continue
            if restore==0 and (nv[1]>.999 or nv[0]>=v0[0]-1e-6):continue
            va,ma,sa=W.dense(y,p,ts)
            if va[:,:,0].max()>v0[0]+1e-7 or va[:,:,1].max()>max(nv[1],cfg['focal_goal'])+.0004 or abs(ma).max()>v0[3]+1e-6 or min(sa)<=0:continue
            x=y;break
        else:break
    ac,at=W.M.split(x)
    parts={k:state[k] for k in state.files if k not in ('fold_time_coefficients','latitude_and_twist')}
    np.savez_compressed(out/'actual-repaired-focal-and-material-spherical-contact-position.npz',**parts,fold_time_coefficients=ac,latitude_and_twist=at)
    W=Whole(root,state,cfg,cfg['audit_order']);p=lat.loop.joint.sphere(cfg['audit_level'])[0]@Rotation.from_rotvec([-.076,.031,.119]).as_matrix()
    ts=np.linspace(0,1,cfg['audit_times']);audit=[]
    for y in (initial,x):
        vv,mm,ss=W.dense(y,p,ts);rows=oracle(W,y,vv,ts,p,cfg['audit_contacts'],cfg);gg=groups(rows);kk=np.concatenate([g[2] for g in gg])
        audit.append(values(W.pack(y,gg,ts),kk,ts).tolist()+ss.tolist()+list(lat.floor_map(W.M.split(y)[1],W.L)))
    print('INDEPENDENT SPACE TIME EXTREMUM SEARCH ON EACH COMPLETE SPHERE',audit,flush=True)
    (out/'real-active-contact-history-and-independent-spatial-temporal-search.json').write_text(json.dumps(dict(history=history,trials=trials,audit=audit)))
if __name__=='__main__':main()
