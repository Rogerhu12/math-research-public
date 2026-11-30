# Run146: the same full physical inverse and zero target on the R1155 carrier.
# The terminal held residual also admits the actual reverse -E support witness;
# this finite training residual is not a continuous Hausdorff or reach certificate.
"""Matrix-free full Cartesian Gauss-Newton on the single R1152 moving-parallel target and complete chart set."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'resume_20261129'))
from r1036_wide_physical_rows import geometry,principal_rows,normal_adj
from r1155_parallel_world import Mesh,Table,base,timeword
from r1155_unit_speed_neutral_axis import ANGLE

HELD_DIRECTION=np.array([0.,-np.cos(ANGLE),np.sin(ANGLE)])


class Rows:
    def __init__(self,j,mesh,inv,initial_volume,phase,cfg,initial_held_support):
        self.n=len(j);self.group=[];self.pair=None
        p=j[:,0];r=np.ones(self.n)
        f,second,g,_,n,area,k,pv=geometry(j,r)
        u=inv@f
        true=u@u.transpose(0,2,1)-np.eye(2)
        ev,vec=np.linalg.eigh(true);pick=np.argmax(abs(ev),axis=1)
        loc=np.arange(self.n);worst=ev[loc,pick];v=vec[loc,:,pick]
        self.peak=float(np.max(abs(worst)));self.curvature=float(np.max(abs(k)))
        scale=np.sqrt(1./self.n)
        for a,b,fac in ((0,0,1.),(0,1,np.sqrt(2.)),(1,1,1.)):
            grad=np.zeros_like(j)
            grad[:,1:3]=(inv[:,a,:,None]*u[:,b,None,:]+inv[:,b,:,None]*u[:,a,None,:])*fac
            self.add(loc,scale*fac*true[:,a,b],scale*grad)
        count=min(self.n,max(12,int(cfg['peak_fraction']*self.n)))
        take=np.argpartition(abs(worst),-count)[-count:]
        d=np.einsum('ni,nij->nj',v[take],inv[take])
        tangent=np.einsum('ni,nij->nj',v[take],u[take])
        grad=np.zeros_like(j[take]);grad[:,1:3]=2*d[:,:,None]*tangent[:,None,:]
        wt=cfg['peak_weight']/np.sqrt(count)
        self.add(take,wt*worst[take],wt*grad)
        threshold=cfg['inverse_radius']
        mask=abs(k)>threshold
        if mask.any():
            ii,kk=np.nonzero(mask);which=np.unique(ii);sub=np.searchsorted(which,ii)
            kr=principal_rows(f[which],second[which],g[which],n[which],area[which],k[which],pv[which],r[which])
            wt=cfg['curvature_weight']/np.sqrt(max(1,len(k)*2))
            self.add(ii,wt*(abs(k[ii,kk])-threshold),wt*np.sign(k[ii,kk])[:,None,None]*kr[sub,kk])
        # Training uses true distinct material ordered samples; terminal visits every pair.
        nn=min(9,self.n);near=cKDTree(p).query(p,k=nn)[1]
        idx=[np.repeat(loc,nn-1)];other=[near[:,1:].ravel()]
        for dlt in (13,37,71,self.n//3+1):
            idx.extend((loc,loc));other.extend(((loc+dlt)%self.n,(loc-dlt)%self.n))
        upper=np.flatnonzero(np.char.startswith(mesh.labels.astype(str),'upper'))
        lower=np.flatnonzero(np.char.startswith(mesh.labels.astype(str),'lower'))
        for bank in (upper,lower):
            if len(bank):
                vtx=bank[cKDTree(p[bank]).query(p,k=1)[1]]
                idx.extend((loc,vtx));other.extend((vtx,loc))
        i,q=np.unique(np.column_stack((np.concatenate(idx),np.concatenate(other))),axis=0).T
        keep=i!=q;i,q=i[keep],q[keep]
        chord=p[q]-p[i];d2=(chord*chord).sum(1)
        if np.any(d2<=1e-24):raise ArithmeticError('distinct training vertices collided')
        signed=2*np.sum(chord*n[i],axis=1)/d2
        self.chord=float(np.max(abs(signed)))
        active=abs(signed)>threshold
        if active.any():
            total=len(i);i,q,chord,d2,signed=(x[active] for x in (i,q,chord,d2,signed))
            wt=cfg['chord_weight']/np.sqrt(total)
            direction=2*(n[i]-signed[:,None]*chord)/d2[:,None]
            ng=2*chord/d2[:,None]
            first=np.zeros_like(j[i]);end=np.zeros_like(j[q])
            first[:,0]=-direction;end[:,0]=direction
            first[:,1:3]=normal_adj(f[i],n[i],area[i],ng)
            sig=wt*np.sign(signed)[:,None,None]
            self.pair=(i,q,first*sig,end*sig,wt*(abs(signed)-threshold))
        self.volume=None
        if phase==1:
            # Same task distance, two genuine directions. The first is the original
            # current-to-initial +Y support witness. The second is the initial-to-
            # current -E_terminal witness used by the R1155 carrier. Both use the
            # unchanged F0; the current maximum is the complete training mesh.
            # Between mesh vertices this is a finite optimization residual only.
            tip=int(np.argmax(p[:,1]))
            forward=p[tip,1]-(.237+.95)
            projection=p@HELD_DIRECTION
            reverse_tip=int(np.argmax(projection))
            reverse=initial_held_support-projection[reverse_tip]
            if reverse>forward:
                tip=reverse_tip;gap=reverse;gradient=HELD_DIRECTION
            else:
                gap=forward;gradient=np.array([0.,-1.,0.])
            self.held_gap=float(gap)
            miss=.20*8.65-gap
            if miss>0:
                row=np.zeros((1,6,3));row[0,0]=cfg['held_weight']*gradient
                self.add(np.array([tip]),np.array([cfg['held_weight']*miss]),row)
            tri=mesh.faces;vol,gv=volume_gradient(p,tri)
            difference=vol-initial_volume
            delta=.02-abs(difference)
            if delta>0:
                sign=1. if difference>0. else -1.
                self.volume=(cfg['volume_weight']*delta,-sign*cfg['volume_weight']*gv)
        vals=[g[-1] for g in self.group]
        if self.pair is not None:vals.append(self.pair[-1])
        if self.volume is not None:vals.append(np.array([self.volume[0]]))
        self.val=np.concatenate(vals)
    def add(self,ids,values,gradient):
        self.group.append((ids,gradient,values))
    def mat(self,dj):
        vals=[np.einsum('nij,nij->n',h,dj[i]) for i,h,_ in self.group]
        if self.pair is not None:
            i,q,h,g,_=self.pair;vals.append(np.sum(h*dj[i]+g*dj[q],axis=(1,2)))
        if self.volume is not None:vals.append(np.array([np.sum(self.volume[1]*dj[:,0])]))
        return np.concatenate(vals)
    def adj(self,y):
        out=np.zeros((self.n,6,3));off=0
        for ids,h,values in self.group:
            m=len(values);np.add.at(out,ids,h*y[off:off+m,None,None]);off+=m
        if self.pair is not None:
            i,q,h,g,values=self.pair;m=len(values);w=y[off:off+m,None,None]
            np.add.at(out,i,h*w);np.add.at(out,q,g*w);off+=m
        if self.volume is not None:out[:,0]+=y[off]*self.volume[1]
        return out


def volume_gradient(p,tri):
    a,b,c=(p[tri[:,k]] for k in range(3))
    v=float(np.sum(a*np.cross(b,c))/6)
    d=np.zeros_like(p)
    for k,h in enumerate((np.cross(b,c),np.cross(c,a),np.cross(a,b))):
        np.add.at(d,tri[:,k],h/6)
    return v,d


class Problem:
    def __init__(self,w,cfg):
        self.w=w;self.cfg=cfg;self.mesh=Mesh(cfg['training_radial'],cfg['training_angular'])
        m=self.mesh;self.tab=Table(w,m.labels,m.a,m.u)
        f=self.tab.ref[:,1:3];self.inv=np.linalg.inv(np.linalg.cholesky(f@f.transpose(0,2,1)))
        self.vol,_=volume_gradient(self.tab.ref[:,0],m.faces)
        self.initial_held_support=float(np.max(self.tab.ref[:,0]@HELD_DIRECTION))
        self.ph=np.linspace(0.,1.,cfg['training_phases'])
        self.tau=np.stack([timeword(w.degree,t) for t in self.ph])
        self.raw=np.stack([base(m.labels,m.a,m.u,t) for t in self.ph],axis=2)
        modes=np.linalg.norm(np.asarray(w.keys)[:,:3]*np.array([.5,1.,.25]),axis=1)
        freq=1+modes*modes
        self.reg=np.broadcast_to(cfg['regularization']*(1+np.arange(w.degree+1)[:,None,None])*
                                 freq[None,:,None],w.shape)
        self.norm=np.sqrt(len(self.ph))
    def apply(self,z):
        w=self.w;m=self.mesh
        effective=np.einsum('pd,dkc->kpc',self.tau,z).reshape(len(w.keys),-1)
        return (self.tab.b@effective).reshape(len(m.a),6,len(self.ph),3)
    def transpose(self,dj):
        eff=(self.tab.b.T@dj.reshape(6*len(self.mesh.a),-1)).reshape(len(self.w.keys),len(self.ph),3)
        return np.einsum('pd,kpc->dkc',self.tau,eff)
    def eval(self,z):
        j=self.raw+self.apply(z)
        rows=[Rows(j[:,:,i],self.mesh,self.inv,self.vol,t,self.cfg,self.initial_held_support) for i,t in enumerate(self.ph)]
        vec=np.concatenate([r.val/self.norm for r in rows]+[(self.reg*z).ravel()])
        return rows,vec
    def operator(self,rows,length):
        ends=np.r_[0,np.cumsum([len(r.val) for r in rows])]
        nw=self.w.z.size
        def mat(x):
            x=x.reshape(self.w.shape);delta=self.apply(x)
            return np.concatenate([r.mat(delta[:,:,i])/self.norm for i,r in enumerate(rows)]+[(self.reg*x).ravel()])
        def adj(y):
            dj=np.stack([r.adj(y[ends[i]:ends[i+1]])/self.norm for i,r in enumerate(rows)],axis=2)
            return (self.transpose(dj)+self.reg*y[ends[-1]:].reshape(self.w.shape)).ravel()
        return LinearOperator((length,nw),matvec=mat,rmatvec=adj,dtype=float)


def train(w,cfg,seed,jitter,progress=None):
    p=Problem(w,cfg);z=w.z.copy();hist=[];rng=np.random.default_rng(seed)
    if jitter:
        z+=rng.normal(size=z.shape)*cfg['jitter']/(1+p.reg/cfg['regularization'])/np.sqrt(z.size)
    rows,res=p.eval(z);cost=float(res@res)
    for it in range(cfg['iterations']):
        op=p.operator(rows,len(res))
        ans=lsmr(op,-res,damp=cfg['damping'],atol=1e-7,btol=1e-7,maxiter=cfg['krylov'])
        step=ans[0].reshape(w.shape)
        moved=p.apply(step)[:,0]
        maxmove=float(np.linalg.norm(moved,axis=-1).max());scale=min(1.,cfg['position_trust']/max(1e-30,maxmove))
        before=cost;used=0.;errors=[]
        for factor in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            weight=scale*factor;candidate=z+weight*step
            try:
                nxt,nres=p.eval(candidate);objective=float(nres@nres)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                errors.append(dict(type=type(exc).__name__,message=str(exc)));continue
            if np.isfinite(objective) and objective<cost:
                z,rows,res,cost=candidate,nxt,nres,objective;used=weight;break
        row=dict(iteration=it,objective_before=before,objective_after=cost,accepted_scale=used,
            peak_gram=max(r.peak for r in rows),principal_absmax=max(r.curvature for r in rows),
            ordered_training_inverse=max(r.chord for r in rows),
            terminal_held_support_gap=max(r.held_gap for r in rows if hasattr(r,'held_gap')),
            lsmr_iterations=int(ans[2]),
            lsmr_stop=int(ans[1]),position_trial=maxmove,trial_errors=errors)
        hist.append(row)
        if progress:progress(dict(optimization=row))
    return z,hist
