# Run146: the same full physical inverse and zero target on the R1155 carrier.
# The terminal held residual also admits the actual reverse -E support witness;
# this finite training residual is not a continuous Hausdorff or reach certificate.
"""Matrix-free full Cartesian Gauss-Newton on the single R1152 moving-parallel target and complete chart set."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261130_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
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
        return _material_formulas_v2.mat(np, self, dj)
    def adj(self,y):
        return _material_formulas_v2.adj(np, self, y)


def volume_gradient(p,tri):
    return _material_formulas_v2.volume_gradient(np, p, tri)


class Problem:
    def __init__(self,w,cfg):
        return _material_formulas_v2.init(HELD_DIRECTION, Mesh, Table, base, np, timeword, volume_gradient, self, w, cfg)
    def apply(self,z):
        return _material_formulas_v2.apply(np, self, z)
    def transpose(self,dj):
        return _material_formulas_v2.transpose(np, self, dj)
    def eval(self,z):
        return _material_formulas_v2.eval(Rows, np, self, z)
    def operator(self,rows,length):
        return _material_formulas_v2.operator(LinearOperator, np, self, rows, length)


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
