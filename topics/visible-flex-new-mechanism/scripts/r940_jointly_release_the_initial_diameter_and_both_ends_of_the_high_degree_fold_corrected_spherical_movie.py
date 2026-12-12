"""Move both endpoints and the interior of the saved high-degree sphere against its moving initial metric and diameter."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import minimize,linprog
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation
import r940_move_the_entire_sphere_by_a_spectrally_resolved_normal_speed_at_every_parabolic_fold as prior
loop,old=prior.loop,prior.previous
def unit(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
def ease(t):return t**3*(10+t*(-15+6*t))
def saved(delta,t):
    j=min(len(delta)-2,int(t*(len(delta)-1)));v=ease(t*(len(delta)-1)-j)
    return (1-v)*delta[j]+v*delta[j+1]
def clock(t):return np.array([(1-t)**3,t**3,4*t*(1-t)])
class World:
    def __init__(self,root,Q,order):
        self.model=loop.Sphere(root,order);self.P=Q['physical'];self.base=Q['corrections']
        self.modes=prior.HigherModes(int(Q['degrees'][-1]));self.N=len(self.modes.degrees)
        n,self.w=loop.joint.quad(order);self.V=self.modes.jets(n)
    def raw(self,t):return self.model.rawB@(loop.clock(t)@self.P)+self.V@saved(self.base,t)
    def coords(self,t,points):
        b,n,j=self.model.site(t,points)
        v=self.modes.jets(n);raw=b.B@(loop.clock(t)@self.P)+v@saved(self.base,t)
        return n,j,raw,v
    def moment(self,t,extra):return prior.moment(self.raw(t)+self.V@extra,self.w,self.model.target,self.model.offset)
    def guides(self,cfg):
        D=[]
        for t in (0.,1.,.5):
            V=self.raw(t);sec=self.moment(t,np.zeros(self.N))[0]
            guide=prior.fold_guide(V,self.V,self.w,sec,self.modes.degrees,cfg)
            # Include independent long-wave physical shape directions beyond the curvature-fold span.
            low=np.eye(self.N)[:,:cfg['low']]
            U,S,_=np.linalg.svd(np.column_stack((guide,low)),full_matrices=False)
            D.append(U[:,S>.01])
        return D
    def diameter_pairs(self,extra,cfg):
        sec=self.moment(0.,extra)[0]
        def pts(n):
            z=self.coords(0.,n)
            return prior.geometry(z,extra,sec)[0]
        n=loop.joint.sphere(cfg['diameter_level'])[0]@Rotation.from_rotvec([.097,-.033,.061]).as_matrix()
        x=pts(n);ds=cdist(x,x);ds[np.tril_indices(len(ds))]=0
        ii,jj=np.unravel_index(np.argsort(ds.ravel())[::-1][:min(len(ds)**2,4000)],ds.shape)
        pairs=[]
        for i,j in zip(ii,jj):
            if any(max(n[i]@a+n[j]@b,n[i]@b+n[j]@a)>1.985 for a,b in pairs):continue
            pairs.append((n[i],n[j]))
            if len(pairs)>=cfg['diameter_seeds']:break
        out=[]
        for a,b in pairs:
            aa=np.stack((a,b));E=loop.base.normal_frame(aa)
            def rays(v):return unit(aa+np.einsum('nij,nj->ni',E,v.reshape(2,2)))
            def value(v):
                x=pts(rays(v));return -np.linalg.norm(x[0]-x[1])
            res=minimize(value,np.zeros(4),method='L-BFGS-B',bounds=[(-.3,.3)]*4,options={'ftol':4e-13,'maxiter':45})
            out.append(rays(res.x))
        return np.array(out)
class Evaluation:
    def __init__(self,W,guide,cfg,times,grid,pairs,marks,weights):
        self.W=W;self.G=guide;self.cfg=cfg;self.times=times
        self.weights=weights;self.sizes=[v.shape[1] for v in guide];self.d=sum(self.sizes)
        self.quad=[];self.site=[];self.old=[]
        for t in times:
            V=np.column_stack([g*w for g,w in zip(guide,clock(t))])
            self.quad.append(W.V@V);self.old.append(W.raw(t))
            b=W.coords(t,grid);self.site.append((*b[:3],b[3]@V))
        self.ends=[];self.sd=[]
        for t,points in ((0.,marks),(1.,marks),(0.,pairs.reshape(-1,3))):
            b=W.coords(t,points);V=np.column_stack([g*w for g,w in zip(guide,clock(t))])
            self.ends.append((*b[:3],b[3]@V))
    def eval(self,x):
        ms=[];gs=[];ks=[];hs=[];ss=[]
        for i in range(len(self.times)):
            s,m=prior.moment(self.old[i]+self.quad[i]@x,self.W.w,self.W.model.target,self.W.model.offset)
            _,g,k,h=prior.geometry(self.site[i],x,s)
            ms.append(m);gs.append(g);ks.append(k);hs.append(h);ss.append(s)
        u0=prior.geometry(self.ends[0],x,ss[0])[0]
        u1=prior.geometry(self.ends[1],x,ss[-1])[0]
        pairs=prior.geometry(self.ends[2],x,ss[0])[0].reshape(-1,2,3)
        diameter=float(max(np.linalg.norm(pairs[:,0]-pairs[:,1],axis=1)))+self.cfg['diameter_padding']
        mw=old.signed_values(u0,u1,self.weights)
        Wi=np.linalg.inv(np.linalg.cholesky(gs[0]))
        eg=np.array([old.specs(g,Wi) for g in gs])
        return np.array(ms)-ms[0],eg,diameter*np.array(ks)/10.,np.array(hs)-diameter/10.,mw-.3*diameter,diameter,mw,ms
    def summary(self,e):
        m,g,k,h,mar,d,marks,_=e
        return [float(max(abs(m))),float(np.max(abs(g))),float(np.max(abs(k))),float(np.min(h)),float(min(mar)),d,*marks.tolist()]
    def pack(self,e,ids):
        m,g,k,h,mar,*_=e
        return np.r_[m[1:],g.ravel()[ids[0]],k.ravel()[ids[1]],h.ravel()[ids[2]],mar]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    Q=get('actual-all-fold-physical-reciprocal-sphere.npz');parent=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    weights=parent['weights'];use=weights.max(axis=0)>0;marks=parent['marked'][use];weights=weights[:,use]
    W=World(root,Q,cfg['order']);G=W.guides(cfg);d=sum(g.shape[1] for g in G);x=np.zeros(d);z=np.zeros(W.N)
    pairs=W.diameter_pairs(z,cfg);times=np.linspace(0,1,cfg['times']).tolist()
    grid=loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([.069,-.119,.041]).as_matrix()
    E=Evaluation(W,G,cfg,times,grid,pairs,marks,weights);v=E.eval(x);first=E.summary(v);records=[];accepted=[]
    for step in range(cfg['steps']):
        m,g,k,h,mar,*_=v
        ids=[np.argsort(-abs(g).ravel())[:cfg['metric_sites']],np.argsort(-abs(k).ravel())[:cfg['focal_sites']],np.argsort(h.ravel())[:cfg['focal_sites']//4]]
        val=E.pack(v,ids);D=[];delta=cfg['fd']
        for col in np.eye(d)*delta:
            D.append((E.pack(E.eval(x+col),ids)-E.pack(E.eval(x-col),ids))/(2*delta))
        A=[];B=[];start=E.summary(v)
        n0=len(m)-1;n1=n0+len(ids[0]);n2=n1+len(ids[1])
        for i,(vv,row) in enumerate(zip(val,np.array(D).T)):
            if i<n1:
                slack=[-1.,0.] if i<n0 else [0.,-1.]
                A.extend([np.r_[row,slack],np.r_[-row,slack]]);B.extend([-vv,vv])
            elif i<n2:
                A.extend([np.r_[row,0.,0.],np.r_[-row,0.,0.]]);B.extend([cfg['focal']-vv,cfg['focal']+vv])
            else:
                margin=cfg['sign_margin'] if i>=len(val)-2 else cfg['support_margin']
                A.append(np.r_[-row,0.,0.]);B.append(vv-margin)
        sol=linprog(np.r_[np.zeros(d),cfg['mass_weight']/start[0],cfg['metric_weight']/start[1]],A_ub=A,b_ub=B,
                    bounds=[(-cfg['trust'],cfg['trust'])]*d+[(0,None)]*2,method='highs')
        if not sol.success:print('INITIAL AND TERMINAL JOINT LP',sol.message,flush=True);break
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            xx=x+a*sol.x[:-2]
            try:vv=E.eval(xx)
            except (ArithmeticError,ValueError):continue
            ev=E.summary(vv);records.append([step,a,*ev])
            if ev[0]>=start[0]-1e-7 or ev[1]>=start[1]-1e-7 or ev[2]>=1 or ev[3]<=0 or ev[4]<=0:continue
            updated=W.diameter_pairs(G[0]@xx[:G[0].shape[1]],cfg)
            check=Evaluation(W,G,cfg,times,grid,np.concatenate((pairs,updated)),marks,weights)
            nv=check.eval(xx);ne=check.summary(nv)
            if ne[2]>=1 or ne[3]<=0 or ne[4]<=0:continue
            pairs=np.concatenate((pairs,updated));E=check;x,v=xx,nv
            accepted.append([step,a,*ne]);print('ACCEPTED BOTH ENDS AND TRUE INITIAL DIAMETER',accepted[-1],flush=True);break
        else:break
    coefs=[g@v for g,v in zip(G,np.split(x,np.cumsum(E.sizes)[:-1]))]
    np.savez_compressed(out/'actual-fold-sphere-with-both-endpoints-and-own-initial-diameter-released.npz',
        physical=Q['physical'],corrections=Q['corrections'],times=Q['times'],degrees=Q['degrees'],new_polynomial_directions=coefs,diameter_material_pairs=pairs)
    # Independent rotations, quadrature, clocks, and new spatial extremum searches for each initial world.
    F=World(root,Q,cfg['audit_order']);n=loop.joint.sphere(cfg['audit_level'])[0]@Rotation.from_rotvec([-.121,.088,.068]).as_matrix()
    oldpairs=F.diameter_pairs(np.zeros(F.N),cfg);newpairs=F.diameter_pairs(coefs[0],cfg)
    both=np.concatenate((oldpairs,newpairs,pairs));m0=None;data=[]
    for t in np.linspace(0,1,cfg['audit_times']):
        c=clock(t)@np.array(coefs);b=F.coords(t,n);entry=[]
        for j,dx in enumerate((np.zeros_like(c),c)):
            sec,m=F.moment(t,dx);_,gg,kk,hh=prior.geometry(b,dx,sec)
            if t==0:
                if m0 is None:m0=[None,None];wh=[None,None];ds=[None,None];mx=[None,None]
                m0[j]=m;wh[j]=np.linalg.inv(np.linalg.cholesky(gg))
                pts=prior.geometry(F.coords(t,both.reshape(-1,3)),dx,sec)[0].reshape(-1,2,3)
                ds[j]=float(max(np.linalg.norm(pts[:,0]-pts[:,1],axis=1)))+cfg['diameter_padding']
                mx[j]=prior.geometry(F.coords(t,marks),dx,sec)[0]
            sig=[]
            if t==1:sig=old.signed_values(mx[j],prior.geometry(F.coords(t,marks),dx,sec)[0],weights).tolist()
            entry.append([float(m),float(abs(m-m0[j])),float(np.max(abs(old.specs(gg,wh[j])))),float(ds[j]*np.max(abs(kk))/10),
                float(min(hh)-ds[j]/10),ds[j],sig])
        data.append([float(t),*entry])
    summary=[]
    for j in (1,2):summary.append([max(v[j][i] for v in data) for i in (1,2,3)]+[min(v[j][4] for v in data),*data[-1][j][5:]])
    print('INDEPENDENT SPACETIME WITH TWO NEW ENDPOINTS AND MUTABLE DIAMETER',summary,flush=True)
    (out/'both-endpoints-own-physical-diameter-and-frozen-initial-metric.json').write_text(json.dumps(dict(initial=first,trials=records,accepted=accepted,audit=data,summary=summary)))
if __name__=='__main__':main()
