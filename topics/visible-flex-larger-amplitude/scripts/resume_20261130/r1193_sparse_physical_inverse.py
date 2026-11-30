"""Run152 physical rows on a separate frozen target with sparse complete Jacobians.

All three actual Gram rows, peak rows, both full signed-nearest-point checks,
curvature and both-end chord derivatives are evaluated on every current training
phase, including t=0. The finite position envelope is an additional constraint;
it is not called a continuum bound. Held image, D0, quotient and grip are measured
independently on each actual corrected phase-zero surface in the full replay.
"""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator
from scipy.spatial import cKDTree
import sys
from r1193_sparse_cartesian_world import Mesh,Table,base,target,metric_inverse,timeword
from r1036_wide_physical_rows import geometry,principal_rows,normal_adj
original=sys.modules[__name__]

def signed_ball_queries(tree,p,n,radius):
    """Nearest distinct material point for each signed ball, no pair subsampling."""
    count=len(p);origin=np.tile(np.arange(count),2)
    signs=np.r_[np.ones(count),-np.ones(count)]
    centres=p[origin]+(radius*signs)[:,None]*n[origin]
    distances,near=tree.query(centres,k=2)
    take=np.where(near[:,0]!=origin,0,1)
    target=near[np.arange(2*count),take]
    distances=distances[np.arange(2*count),take]
    at=int(np.argmin(distances))
    return dict(origin=origin,target=target,signs=signs,distances=distances,
                minimum=float(distances[at]),worst=at)


class Rows:
    def __init__(self,j,mesh,inv,initial_volume,phase,cfg,initial_surface,baseline_positions):
        self.n=len(j);self.group=[];self.pair=None;self.phase=float(phase)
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
        required=cfg['inverse_radius']
        radius=1./required
        threshold=1./cfg['geometry_buffer_radius']
        tree=cKDTree(p)
        separation=tree.query(p,k=2)[0][:,1]
        if np.any(separation<=1e-12):
            raise ArithmeticError('distinct training vertices collided')
        balls=signed_ball_queries(tree,p,n,radius)
        self.ball_shortfall=max(0.,radius-balls['minimum'])
        self.finite_geometry_violation=max(0.,self.curvature/required-1.,
                                           self.ball_shortfall/radius)
        departure=p-baseline_positions
        lengths=np.linalg.norm(departure,axis=-1)
        at=int(np.argmax(lengths));self.position_departure=float(lengths[at])
        self.position_witness=dict(phase=float(phase),point=mesh.address(at))
        self.finite_geometry_violation=max(self.finite_geometry_violation,
            self.position_departure/cfg["position_envelope"]-1.)
        selected=np.flatnonzero(lengths>cfg["position_buffer"])
        if len(selected):
            weight=cfg["position_weight"]/np.sqrt(self.n)
            gradient=np.zeros_like(j[selected])
            gradient[:,0]=weight*departure[selected]/(
                cfg["position_envelope"]*lengths[selected,None])
            self.add(selected,weight*(lengths[selected]-cfg["position_buffer"])/cfg["position_envelope"],gradient)
        z=balls['worst'];bi=int(balls['origin'][z]);bq=int(balls['target'][z])
        self.ball_witness=dict(phase=float(phase),sign=int(balls['signs'][z]),
            first=mesh.address(bi),second=mesh.address(bq),
            nearest_distinct_distance=balls['minimum'],radius=float(radius))
        buffer_balls=signed_ball_queries(tree,p,n,cfg['geometry_buffer_radius'])
        mask=abs(k)>threshold
        if mask.any():
            ii,kk=np.nonzero(mask);which=np.unique(ii);sub=np.searchsorted(which,ii)
            kr=principal_rows(f[which],second[which],g[which],n[which],area[which],k[which],pv[which],r[which])
            wt=cfg['geometry_weight_multiplier']*cfg['curvature_weight']/np.sqrt(max(1,len(k)*2))
            self.add(ii,wt*(abs(k[ii,kk])-threshold),wt*np.sign(k[ii,kk])[:,None,None]*kr[sub,kk])
        # The original selected quotient rows remain. Add every signed centre's
        # nearest distinct point at the buffer radius before selecting active rows.
        # The independent finite feasibility oracle above covers all point pairs.
        nn=min(9,self.n);near=tree.query(p,k=nn)[1]
        idx=[np.repeat(loc,nn-1),buffer_balls['origin']]
        other=[near[:,1:].ravel(),buffer_balls['target']]
        for dlt in (13,37,71,self.n//3+1):
            idx.extend((loc,loc));other.extend(((loc+dlt)%self.n,(loc-dlt)%self.n))
        upper=np.flatnonzero(mesh.labels=='top')
        lower=np.flatnonzero(mesh.labels=='bottom')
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
            wt=cfg['geometry_weight_multiplier']*cfg['chord_weight']/np.sqrt(total)
            direction=2*(n[i]-signed[:,None]*chord)/d2[:,None]
            ng=2*chord/d2[:,None]
            first=np.zeros_like(j[i]);end=np.zeros_like(j[q])
            first[:,0]=-direction;end[:,0]=direction
            first[:,1:3]=normal_adj(f[i],n[i],area[i],ng)
            sig=wt*np.sign(signed)[:,None,None]
            self.pair=(i,q,first*sig,end*sig,wt*(abs(signed)-threshold))
        self.volume=None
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


def spatial_column_squares(rows,features,tile):
    """Sum the square of every actual sparse row AFTER combining all endpoints."""
    out=np.zeros((features.shape[1],3))
    def accumulation(ids,gradients,ends=None,end_gradients=None):
        for begin in range(0,len(ids),tile):
            stop=min(len(ids),begin+tile);take=ids[begin:stop]
            for component in range(3):
                current=csr_matrix((len(take),features.shape[1]))
                for jet in range(6):
                    current=current+features[take*6+jet].multiply(
                        gradients[begin:stop,jet,component,None])
                    if ends is not None:
                        current=current+features[ends[begin:stop]*6+jet].multiply(
                            end_gradients[begin:stop,jet,component,None])
                out[:,component]+=np.asarray(current.multiply(current).sum(axis=0)).ravel()
    for ids,gradient,values in rows.group:
        accumulation(ids,gradient)
    if rows.pair is not None:
        ids,ends,gradient,end_gradient,values=rows.pair
        accumulation(ids,gradient,ends,end_gradient)
    if rows.volume is not None:
        columns=features[::6].T@rows.volume[1]
        out+=np.asarray(columns)**2
    return out

class TemporalBlocks:
    """S = blockdiag(L^{-T}) in actual (time, mode, component) ordering."""
    def __init__(self, problem, rows):
        w = problem.w
        dimension = w.degree + 1
        features = problem.tab.b
        tile = int(problem.cfg['preconditioner_tile'])
        damping = float(problem.cfg['damping'])
        if tile < 1 or not damping > 0.:
            raise ValueError('The declared positive tile and physical damping are required.')
        spatial = np.stack([spatial_column_squares(r, features, tile) for r in rows])
        blocks = np.einsum('pd,pe,pkc->kcde', problem.tau, problem.tau,
                            spatial, optimize=True) / problem.norm**2
        index = np.arange(dimension)
        diagonal = (problem.reg**2 + damping**2).transpose(1, 2, 0)
        blocks[:, :, index, index] += diagonal
        # Symmetrize the accumulated floating representation of the same
        # analytically symmetric principal block before its Cholesky factor.
        blocks = .5 * (blocks + blocks.swapaxes(-1, -2))
        self.lower = np.linalg.cholesky(blocks)
        self.shape = w.shape
        eigenvalues = np.linalg.eigvalsh(blocks)
        self.report = dict(
            algorithm='all actual residual rows, exact temporal principal blocks',
            block_count=int(w.nfeatures*3), block_dimension=int(dimension),
            included_phases=int(len(rows)), physical_damping=damping,
            block_eigenvalue_min=float(eigenvalues.min()),
            block_eigenvalue_max=float(eigenvalues.max()),
            block_condition_max=float((eigenvalues[..., -1]/eigenvalues[..., 0]).max()),
            model='unchanged ||J dz + residual||^2 + damping^2 ||dz||^2',
            normal_column_squared_sum=float(spatial.sum()),
            coefficient_shape=list(w.shape))

    def forward(self, values):
        right = np.asarray(values, dtype=float).reshape(self.shape).transpose(1, 2, 0)
        answer = np.linalg.solve(self.lower.swapaxes(-1, -2), right[..., None])[..., 0]
        return answer.transpose(2, 0, 1).reshape(-1)

    def transpose(self, values):
        right = np.asarray(values, dtype=float).reshape(self.shape).transpose(1, 2, 0)
        answer = np.linalg.solve(self.lower, right[..., None])[..., 0]
        return answer.transpose(2, 0, 1).reshape(-1)


class Problem:
    def __init__(self,w,cfg):
        self.w,self.cfg=w,cfg
        self.ph=np.linspace(0.,1.,cfg["training_phases"])
        self.mesh=Mesh(cfg["training_radial"],cfg["training_angular"],self.ph)
        m=self.mesh
        self.tab=Table(w,m.labels,m.a,m.u)
        self.inv=metric_inverse(m.labels,m.a,m.u)
        self.vol,_=volume_gradient(self.tab.ref[:,0],m.faces)
        self.initial_surface=(self.tab.ref[:,0],m.faces)
        self.tau=np.stack([timeword(w.degree,t) for t in self.ph])
        self.raw=np.stack([base(m.labels,m.a,m.u,t) for t in self.ph],axis=2)
        self.reg=np.broadcast_to(cfg["regularization"]*
            (1+np.arange(w.degree+1)[:,None,None])*
            w.regularization_weights()[None,:,None],w.shape)
        self.norm=np.sqrt(len(self.ph))
    def apply(self,z):
        effective=np.einsum("pd,dkc->kpc",self.tau,z).reshape(self.w.nfeatures,-1)
        return np.asarray(self.tab.b@effective).reshape(len(self.mesh.a),6,len(self.ph),3)
    def transpose(self,dj):
        effective=np.asarray(self.tab.b.T@dj.reshape(6*len(self.mesh.a),-1)).reshape(
            self.w.nfeatures,len(self.ph),3)
        return np.einsum("pd,kpc->dkc",self.tau,effective)
    def eval(self,z):
        jets=self.raw+self.apply(z)
        rows=[Rows(jets[:,:,i],self.mesh,self.inv,self.vol,t,self.cfg,
                   self.initial_surface,self.raw[:,0,i]) for i,t in enumerate(self.ph)]
        return rows,np.concatenate([r.val/self.norm for r in rows]+[(self.reg*z).ravel()])
    def operator(self,rows,length):
        ends=np.r_[0,np.cumsum([len(r.val) for r in rows])]
        def mat(x):
            x=np.asarray(x).reshape(self.w.shape);dj=self.apply(x)
            return np.concatenate([r.mat(dj[:,:,i])/self.norm for i,r in enumerate(rows)]+[(self.reg*x).ravel()])
        def adj(y):
            dj=np.stack([r.adj(y[ends[i]:ends[i+1]])/self.norm for i,r in enumerate(rows)],axis=2)
            return (self.transpose(dj)+self.reg*y[ends[-1]:].reshape(self.w.shape)).ravel()
        return LinearOperator((length,self.w.z.size),matvec=mat,rmatvec=adj,dtype=float)
    def block_operator(self,rows,residual_length):
        ordinary=self.operator(rows,residual_length)
        blocks=TemporalBlocks(self,rows)
        damping=float(self.cfg["damping"]);size=self.w.z.size
        def mat(values):
            physical=blocks.forward(values)
            return np.r_[ordinary.matvec(physical),damping*physical]
        def adj(values):
            physical=ordinary.rmatvec(values[:residual_length])+damping*values[residual_length:]
            return blocks.transpose(physical)
        return LinearOperator((residual_length+size,size),matvec=mat,rmatvec=adj,dtype=float),blocks
