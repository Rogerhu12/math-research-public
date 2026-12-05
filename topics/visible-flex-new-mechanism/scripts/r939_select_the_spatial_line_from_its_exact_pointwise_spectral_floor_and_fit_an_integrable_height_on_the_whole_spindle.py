"""Select a spatial line from the true pointwise spectral relaxation and solve the scalar position field on that line."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog, minimize
from scipy.spatial import cKDTree

import r939_exchange_the_finite_metric_bending_and_separated_chord_constraints_on_the_actual_pole_separated_spindle as space

base,lib,des=space.lie,space.lib,space.des
tr=space.tr


def mul(A,v):
    return A.multiply(np.asarray(v)[:,None]).tocsr()


def upper_error(C,e):
    p=np.einsum('nik,i->nk',C,e)
    G=tr(C)@C-p[:,:,None]*p[:,None,:]
    h=(G[:,0,0]+G[:,1,1]+np.hypot(G[:,0,0]-G[:,1,1],2*G[:,0,1]))/2
    return abs(h-1.)


def choose_direction(zs,cfg,last):
    blocks=[]
    for z in zs:
        for it in base.select_times(z,cfg['axis_times']):
            blocks.append(lib.cap.tangent(z['jets'][it])@z['whiten'])
    C=np.concatenate(blocks)
    def stats(e):
        v=upper_error(C,e)
        return np.array([v.max(),np.partition(v,-40)[-40:].mean(),np.mean(v**2)**.5])
    def merit(v):return v[0]+.12*v[1]+.08*v[2]
    values=[]
    k=cfg['axis_candidates']
    for i in range(k):
        y=(i+.5)/k;phi=i*np.pi*(3-np.sqrt(5))
        e=np.array([np.sqrt(1-y*y)*np.cos(phi),np.sqrt(1-y*y)*np.sin(phi),y])
        values.append((merit(stats(e)),e))
    for e in np.eye(3):values.append((merit(stats(e)),e))
    if last is not None:values=[v for v in values if abs(v[1]@last)<.9]
    e=min(values,key=lambda z:z[0])[1]
    a=np.cross(e,np.eye(3)[np.argmin(abs(e))]);a/=np.linalg.norm(a);b=np.cross(e,a)
    def vec(q):
        d=e+q[0]*a+q[1]*b
        return d/np.linalg.norm(d)
    def objective(q):
        d=vec(q)
        return merit(stats(d))+(max(0.,abs(d@last)-.92) if last is not None else 0.)
    ans=minimize(objective,[0.,0.],method='Nelder-Mead',options={'maxiter':55,'initial_simplex':[[0,0],[.07,0],[0,.07]]})
    e=vec(ans.x)
    return e,dict(direction=e.tolist(),pointwise_relaxed_statistics=stats(e).tolist(),nodes=len(C),scanned=len(values))


class Frame:
    def __init__(self,z,it,e,cfg):
        self.z,self.it,self.e,self.cfg=z,it,e,cfg
        self.B=z['basis'];self.w=base.temporal(z['times'][it])
        self.Y=z['jets'][it];self.P=lib.cap.tangent(self.Y)
        G=tr(self.P)@self.P
        self.W=tr(np.linalg.inv(np.linalg.cholesky(G)))
        self.T=self.P@self.W
        self.N=np.cross(self.T[:,:,0],self.T[:,:,1]);self.n=self.N@e
        self.p=np.einsum('nki,k->ni',self.T,e)
        h=self.Y[[3,4,5]].transpose(1,2,0)
        self.connection=np.linalg.solve(G,tr(self.P)@h)
        second=np.einsum('nki,nk->ni',h,self.N)
        self.K=self.white(second)
        self.X=np.vstack((self.Y[0],z['poles'][it]))
        old=base.repair.frame(z,it,cfg)
        N=np.vstack((self.N,z['pole_normals'][it]))
        pts=cKDTree(self.X)
        pairs=[]
        for sign in [-1,1]:
            _,nb=pts.query(self.X+sign*cfg['radius']*N,k=5)
            a=np.broadcast_to(np.arange(len(N))[:,None],nb.shape)
            pairs.append(np.column_stack((a.ravel(),nb.ravel())))
        pairs.extend((np.column_stack((np.arange(len(N)),old['opp'])),np.column_stack((old['opp'],np.arange(len(N))))))
        a,b=np.unique(np.vstack(pairs),axis=0).T
        d=self.X[b]-self.X[a];rr=np.einsum('ni,ni->n',d,d)
        good=(rr>1e-10)&(a<len(self.P));a,b,d,rr=a[good],b[good],d[good],rr[good]
        self.pa,self.pb,self.d,self.d2=a,b,d,rr
        self.plus=np.cross(e,self.T[:,:,1]);self.minus=np.cross(self.T[:,:,0],e)
        self.ii=np.arange(len(self.P))
        self.apair=np.arange(len(a))

    def white(self,v):
        y=np.empty((len(v),2,2),dtype=float)
        y[:,0,0],y[:,1,1]=v[:,0],v[:,2]
        y[:,0,1]=y[:,1,0]=v[:,1]
        return tr(self.W)@y@self.W

    def first(self,ids,d):
        return mul(self.B[1][ids],d[:,0])+mul(self.B[2][ids],d[:,1])

    def second(self,ids,d):
        a,b=d.T;w=np.column_stack((a*a,2*a*b,b*b))
        tang=(self.connection[ids]@w[:,:,None])[:,:,0]
        return mul(self.B[3][ids],w[:,0])+mul(self.B[4][ids],w[:,1])+mul(self.B[5][ids],w[:,2])-self.first(ids,tang)

    def temporal(self,M):
        return sparse.hstack([c*M for c in self.w],format='csr')

    def separate(self,x):
        cfg=self.cfg;e=self.e;B=cfg['axis_bend_target'];r=cfg['radius'];m=cfg['axis_cut_count'];rows=[];vals=[];types=[]
        def save(M,v,kind,scale):
            rows.append(self.temporal(M)/scale);vals.extend(v/scale);types.append((kind,float(v.max())))
        c=self.w@x.reshape(3,-1);f=np.array([v@c for v in self.B]);df=f[1:3].T
        actual=self.P+e[None,:,None]*df[:,None,:];C=self.z['whiten'];T=actual@C;T0=self.P@C
        up=tr(T)@T;lo=tr(T0)@T+tr(T)@T0-tr(T0)@T0
        for A,sg in ((up,1),(lo,-1)):
            eig,V=np.linalg.eigh(A);j=1 if sg==1 else 0
            v=sg*(eig[:,j]-1)-cfg['axis_metric_target'];ids=np.argsort(v)[-m:]
            d=(C[ids]@V[ids,:,j,None])[:,:,0]
            pv=((actual if sg==1 else self.P)[ids]@d[:,:,None])[:,:,0]
            save(mul(self.first(ids,d),2*sg*(pv@e)),v[ids],'upper' if sg==1 else 'lower',cfg['axis_metric_scale'])
        u=(tr(self.W)@df[:,:,None])[:,:,0];a=1+np.einsum('ni,ni->n',self.p,u)
        hess=self.white(f[[3,4,5]].T-np.einsum('ni,nik->nk',df,self.connection))
        D=self.K*a[:,None,None]+self.n[:,None,None]*hess
        Ppair=2*np.eye(2)+self.p[:,:,None]*u[:,None,:]+u[:,:,None]*self.p[:,None,:]
        for sg in (-1,1):
            M=np.zeros((len(a),4,4))
            M[:,:2,:2]=B*Ppair+sg*D;M[:,2:,2:]=a[:,None,None]*np.eye(2)
            M[:,:2,2:]=M[:,2:,:2]=np.sqrt(B)*np.eye(2)
            eig,V=np.linalg.eigh(M);v=-eig[:,0]
            ids=np.argsort(v)[-m:];g=V[ids,:2,0];w=V[ids,2:,0]
            d=(self.W[ids]@g[:,:,None])[:,:,0];dp=(self.W[ids]@self.p[ids,:,None])[:,:,0]
            gK=np.einsum('ni,nij,nj->n',g,self.K[ids],g)
            row=mul(self.first(ids,d),-2*B*np.sum(g*self.p[ids],axis=1))
            row+=mul(self.first(ids,dp),-sg*gK-np.sum(w*w,axis=1))
            row+=mul(self.second(ids,d),-sg*self.n[ids])
            save(row,v[ids],'bend'+str(sg),cfg['axis_bend_scale'])
        ii,jj=self.pa,self.pb;diff=self.d;rr=self.d2
        pos=np.r_[f[0],[0.,0.]];dpos=pos[jj]-pos[ii];de=diff@e
        ni=self.N[ii]+u[ii,0,None]*self.plus[ii]+u[ii,1,None]*self.minus[ii]
        nbase=np.sum(ni*diff,axis=1)+self.n[ii]*dpos
        for sg in (-1,1):
            v00=2+2*de*dpos/rr+sg*2*r*nbase/rr
            M=np.zeros((len(ii),2,2));M[:,0,0]=v00;M[:,0,1]=M[:,1,0]=1;M[:,1,1]=a[ii]
            eig,V=np.linalg.eigh(M);v=-eig[:,0]
            ids=np.argsort(v)[-m:]
            # Keep long interactions alongside local ones in the same physical direction.
            far=np.flatnonzero(rr>r*r*.50)
            if len(far):ids=np.unique(np.r_[ids,far[np.argsort(v[far])[-m:]]])
            ni,nj=ii[ids],jj[ids];g,w=V[ids,0,0],V[ids,1,0]
            pdir=(self.W[ni]@self.p[ni,:,None])[:,:,0]
            factors=np.column_stack((np.sum(self.plus[ni]*diff[ids],axis=1),np.sum(self.minus[ni]*diff[ids],axis=1)))
            cov=(self.W[ni]@factors[:,:,None])[:,:,0]
            bm=space.sparse_point(self.z,nj)-space.sparse_point(self.z,ni)
            row=mul(bm,-g*g*2*(de[ids]+sg*r*self.n[ni])/rr[ids])
            row+=mul(self.first(ni,cov),-g*g*sg*2*r/rr[ids])
            row+=mul(self.first(ni,pdir),-w*w)
            save(row,v[ids],'ordered_ball'+str(sg),cfg['axis_ball_scale'])
        return sparse.vstack(rows,format='csr'),np.array(vals),types


def advance(z,e,x):
    c=x.reshape(3,-1);Y=z['jets'].copy()
    for it,t in enumerate(z['times']):
        q=base.temporal(t)@c
        for j,B in enumerate(z['basis']):
            Y[it,j]+=(B@q)[:,None]*e
    if not np.array_equal(Y[0],z['jets'][0]):raise ValueError('initial immersion moved')
    return {**z,'jets':Y}


def short(v):return {k:v[k] for k in ('e','k','ball','k0')}


def run(cfg,out):
    zs=[des.arrays(Path('strong')/'changed-whole-family'/f'whole-spindle-{i}.npz') for i in range(5)]
    for z in zs:
        z['whiten']=des.whiten(z['jets'][0]);z['basis']=base.basis(z,cfg)
    rep=dict(source=47543284864,stages=[],complete=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    train=[zs[i] for i in (0,2,3)];last=None
    for k in range(cfg['axis_stages']):
        direction,record=choose_direction(train,cfg,last);last=direction
        frames=[Frame(z,it,direction,cfg) for z in train for it in base.select_times(z,cfg['axis_times'])]
        n=3*zs[0]['basis'][0].shape[1];probe=np.zeros(n);mat=[];rhs=[]
        record.update(models=[],trials=[],accepted=None);rep['stages'].append(record);save()
        init=space.aggregate(zs,cfg);basegeo=base.repair.compact([init[i] for i in (0,2,3)])
        record['original']=[short(v) for v in init];winner=None
        best=basegeo['e']+.20*basegeo['k']+2.2*basegeo['ball']
        for it in range(cfg['axis_exchange']):
            metrics=[]
            for f in frames:
                A,v,which=f.separate(probe);mat.append(A);rhs.extend(A@probe-v);metrics.extend(which)
            A=sparse.vstack(mat,format='csr');J=sparse.hstack((A,-np.ones((A.shape[0],1))),format='csr')
            b=np.asarray(rhs);limit=cfg['axis_scalar_box']
            sol=linprog(np.r_[np.zeros(n),1.],A_ub=J,b_ub=b,bounds=[(-limit,limit)]*n+[(0,None)],method='highs',
                        options={'time_limit':cfg['axis_lp_seconds']})
            directory=out/f'scalar-cone-{k}-{it}';directory.mkdir(exist_ok=True)
            sparse.save_npz(directory/'matrix.npz',J);np.save(directory/'rhs.npy',b)
            model=dict(status=int(sol.status),rows=len(b),columns=n,peak_by_kind={k:max(v for g,v in metrics if k==g) for k,v in metrics})
            record['models'].append(model);save()
            if not sol.success:break
            probe=sol.x[:-1];model['objective']=float(sol.fun)
            np.savez_compressed(directory/'sol.npz',x=probe,dual=sol.ineqlin.marginals,slack=sol.slack)
            for a in cfg['axis_scales']:
                test=[advance(z,direction,a*probe) for z in train]
                v=base.repair.compact(space.aggregate(test,cfg))
                sc=v['e']+.20*v['k']+2.2*v['ball']
                record['trials'].append(dict(exchange=it,scale=a,**v))
                if (v['e']<=basegeo['e']+.0001 and v['k']<=basegeo['k']+.0002 and
                    v['ball']<=basegeo['ball']+.00003 and sc<best-5e-6):
                    best=sc;winner=a*probe;record['accepted']=record['trials'][-1]
            save()
        if winner is not None:
            zs=[advance(z,direction,winner) for z in zs];train=[zs[i] for i in (0,2,3)]
            np.savez_compressed(out/f'accepted-scalar-{k}.npz',e=direction,coefficients=winner)
            for i,z in enumerate(zs):
                np.savez_compressed(out/f'line-corrected-spindle-{i}.npz',**{key:v for key,v in z.items() if key not in ('basis','whiten')})
        print('WHOLE_LINE_EXCHANGE',json.dumps({key:v for key,v in record.items() if key not in ('trials','original')}),flush=True)
    rep['complete']=[short(v) for v in space.aggregate(zs,cfg)];save()
    print('WHOLE_LINE_FINAL',json.dumps(rep['complete']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))