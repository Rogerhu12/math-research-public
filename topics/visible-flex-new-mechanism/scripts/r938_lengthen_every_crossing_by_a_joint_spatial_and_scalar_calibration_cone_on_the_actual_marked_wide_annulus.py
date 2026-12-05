"""Increase a boundary separation certified by a scalar Lipschitz bound while bending the entire physical annulus."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as iso
import r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric as shape
import r938_move_the_two_real_earlier_wide_collars_and_the_complete_annulus_using_both_marked_energies_and_normal_balls as bends
import r938_change_the_two_true_marked_polar_worlds_in_cartesian_balls_and_select_two_independent_radial_metric_factors as world

def field(x,u,opts,paired=False):
    B=shape.basis_values(x,u,opts['world_knots'],opts['world_modes'],paired)
    return (B[...,None,None]*np.eye(3)).reshape(B.shape[:-1]+(-1,3))

def move(W,C,coeff,L):
    return bends.add(W,C,coeff,L)

def scalar_basis(x,u,opts):
    b=iso.Basis(x,u,opts['scalar_knots'],opts['scalar_modes'])
    ids=b.active(False)[0]
    du=np.stack([v[:,ids] for v in b.mats[1:3]],axis=1)
    base=np.tile([1.,0.],(b.n,1))
    return np.concatenate((du,base[:,:,None]),axis=2)

def measure(W,L,x,u,opts,z):
    P=iso.geometry(W,L)[0];G=P@P.swapaxes(1,2)
    d=scalar_basis(x,u,opts)@z
    mag=np.einsum('ni,nij,nj->n',d,np.linalg.inv(G),d)
    peak=float(np.sqrt(np.max(mag)))
    return dict(boundary_difference=float(z[-1]),maximum_gradient=peak,
                sampled_crossing_lower=float(z[-1]/peak),peak_material_index=int(np.argmax(mag)))

class Separation:
    def __init__(self,grids,x,u,thin,L,ref,locked,sg,nv,opts,fixed,path,actual,pathr):
        self.opts=opts;self.L=L;self.W=grids[0]
        self.C=[field(x,u,opts)]+[field(X,V,opts,True) for X,V in thin]
        b=iso.Basis(x,u,opts['marked_knots'],opts['marked_modes'])
        F,B=world.frame(self.W,L,b,ref,locked,opts['clock_knots'])
        self.D=scalar_basis(x,u,opts)
        P=iso.geometry(self.W,L)[0]
        G=P@P.swapaxes(1,2)
        C0=np.linalg.inv(np.linalg.cholesky(G))
        self.Z=C0@self.D
        self.nc=self.C[0].shape[-2];self.nz=self.Z.shape[2]
        self.n=self.nc+self.nz+3
        self.J=np.empty((len(P),2,2,self.nc))
        self.kbase=[];self.dk=[];self.mbase=None;self.dm=[];self.ball=None;self.dball=[]
        cases=[shape.curvature(w) for w in grids]
        idx=[np.argsort(-abs(s[3]).max(axis=1))[:opts['peak_sites']] for s in cases]
        rays=[np.argmax(abs(s[3][j]),axis=1) for s,j in zip(cases,idx)]
        self.kbase=np.concatenate([s[3][i,j] for s,i,j in zip(cases,idx,rays)])
        self.ball,vball=bends.contacts(self.W,fixed,actual['radius'],opts['ball_sites'])
        Ji,_,_,U,scale,_=F
        sc=np.stack((np.exp(-B@(sg+nv)),np.exp(-B@sg)),axis=1)
        U=U*sc[:,:,None];E,V=np.linalg.eigh(U@U.swapaxes(1,2));lg=.5*np.log(E)
        im=np.argsort(-abs(lg).max(axis=1))[:opts['metric_sites']]
        jm=np.argmax(abs(lg[im]),axis=1);self.mbase=lg[im,jm]
        self.r=actual['radius']
        ix=np.array(path['indices']);edge=np.diff(self.W[0,ix[:,0],ix[:,1]],axis=0)
        d=np.linalg.norm(edge,axis=-1)
        edge=edge/np.maximum(d*np.sqrt(np.maximum(1-(d/(2*pathr))**2,0)),1e-12)[:,None];self.dpath=[];self.diameter=[]
        far=np.array(actual['points']);axis=(far[0]-far[1])/actual['finite_diameter']
        flat=self.W[0].reshape(-1,3)
        def ixpoint(p):
            refl=np.array([1.,1.,1. if p[2]>=0 else -1.]);v=np.linalg.norm(flat-p*refl,axis=1)
            return (int(v.argmin()),refl) if v.min()<1e-9 else (None,refl)
        ends=[ixpoint(p) for p in far]
        trust=[]
        for j in range(self.nc):
            J=np.stack((self.C[0][1,...,j,:],self.C[0][2,...,j,:]),axis=-2).reshape(-1,2,3)
            dG=J@P.swapaxes(1,2);self.J[:,:,:,j]=C0@(dG+dG.swapaxes(1,2))@C0.swapaxes(1,2)
            dU=Ji.swapaxes(1,2)@J*(scale*sc)[:,:,None]
            dE=np.einsum('nij,nic,nlj,nlc->nj',V,U,V,dU)/E;self.dm.append(dE[im,jm])
            ds=[c[...,j,:].copy() for c in self.C]
            for z in ds:z[[1,4]]/=L;z[3]/=L*L
            self.dk.append(np.concatenate([shape.dcurv(s,z)[ii,k] for s,z,ii,k in zip(cases,ds,idx,rays)]))
            self.dball.append(vball(ds[0]))
            X=ds[0][0,ix[:,0],ix[:,1]];self.dpath.append(np.sum(np.diff(X,axis=0)*edge))
            dflat=ds[0][0].reshape(-1,3);v=[np.zeros(3) if k is None else dflat[k]*f for k,f in ends]
            self.diameter.append(axis@(v[0]-v[1]))
            trust.append(np.max([np.linalg.norm(z.reshape(6,-1,3),axis=2).max(axis=1) for z in ds],axis=0))
        self.dk=np.array(self.dk).T;self.dm=np.array(self.dm).T;self.dball=np.array(self.dball).T
        self.trust=np.array(trust)
        self.peak=np.array(opts['trust'])
        self.diam=actual['finite_diameter']

    def matrices(self,co):
        n=self.nc;k=self.nz
        G=np.tensordot(self.J,co[:n],axes=(-1,0));G[:,0,0]+=1.;G[:,1,1]+=1.
        v=self.Z@co[n:n+k]
        out=np.zeros((len(G),3,3))
        out[:,:2,:2]=G;out[:,:2,2]=v;out[:,2,:2]=v;out[:,2,2]=1.
        return out

    def solve(self,free):
        n,k=self.nc,self.nz;o=self.opts
        obj=np.zeros(self.n);obj[n+k-1]=-1.
        rows=[];rhs=[]
        def append(A,b):rows.extend(np.array(A,copy=True));rhs.extend(np.broadcast_to(b,len(A)))
        def guard(F,y,limit,sl):
            M=np.zeros((len(y),self.n));M[:,:n]=F;M[:,sl]=-1.;append(M,limit-y)
        if free:
            obj[-3:]=o['weights']
            guard(self.r*np.sign(self.kbase)[:,None]*self.dk,abs(self.kbase)*self.r,1.,-3)
            guard(self.dball,self.ball,0.,-2)
            guard(np.sign(self.mbase)[:,None]*self.dm,abs(self.mbase),0.,-1)
            v=np.zeros((1,self.n));v[0,:n]=self.diameter;append(v,.006)
            v[0,:n]=-np.array(self.dpath);append(v,.001)
        cb=np.minimum(o['physical_box'],np.min(self.peak/np.maximum(self.trust,1e-10),axis=1))
        bounds=[(-b,b) if free else (0,0) for b in cb]+[(-.40,.40)]*(k-1)+[(.2,2.3)]+([(0,None)]*3 if free else [(0,0)]*3)
        co=np.zeros(self.n);co[n+k-1]=1.7
        exchange=[]
        for it in range(o['exchanges']):
            A=self.matrices(co);ev,vec=np.linalg.eigh(A);bad=np.flatnonzero(ev[:,0]<-o['tol'])
            exchange.append(dict(step=it,minimum=float(ev[:,0].min()),violations=len(bad),separation=float(co[n+k-1])))
            if not len(bad) and it:break
            if not len(bad):
                bad=np.argsort(ev[:,0])[:o['cuts']]
            # Two selections spread across material radius and angle, plus the global smallest eigenvalues.
            ids=bad[np.argsort(ev[bad,0])[:o['cuts']]]
            if len(bad)>o['cuts']:
                ids=np.unique(np.r_[ids,bad[np.linspace(0,len(bad)-1,o['cuts'],dtype=int)]])
            w=vec[ids,:,0];e=w[:,:2];z=w[:,2]
            M=np.zeros((len(ids),self.n));M[:,:n]=-np.einsum('ni,nijc,nj->nc',e,self.J[ids],e)
            M[:,n:n+k]=-2*z[:,None]*np.einsum('ni,nij->nj',e,self.Z[ids])
            append(M,np.einsum('ni,ni->n',w,w))
            lp=linprog(obj,A_ub=csr_matrix(np.array(rows)),b_ub=np.array(rhs),bounds=bounds,method='highs')
            if not lp.success:raise ArithmeticError(lp.message)
            co=lp.x
        B=self.matrices(co);emin=float(np.linalg.eigvalsh(B)[:,0].min())
        # Globally scale the summed physical change on all work/collar jets, then remeasure the true metric.
        w=co[:n];change=[move(g*0,c,w,self.L) for g,c in zip([self.W]*1,self.C[:1])]
        change.extend(move(np.zeros(c.shape[:-2]+(3,)),c,w,self.L) for c in self.C[1:])
        peak=np.max([np.linalg.norm(d.reshape(6,-1,3),axis=2).max(axis=1) for d in change],axis=0)
        factor=min(1.,float(np.min(self.peak/np.maximum(peak,1e-15))))
        return w*factor,co[n:n+k],dict(exchange=exchange,minimum_before_rescaling=emin,
            combined_scale=factor,actual_jet_peaks=peak.tolist(),length_proposal=float(co[n+k-1]),constraint_rows=len(rows),
            geometric_epigraphs=co[-3:].tolist())

def recalibrate(W,L,x,u,o,guess):
    D=scalar_basis(x,u,o);P=iso.geometry(W,L)[0]
    Q=np.linalg.inv(np.linalg.cholesky(P@P.swapaxes(1,2)))@D
    z=guess.copy();n=len(z);obj=np.zeros(n);obj[-1]=-1
    rows=[];history=[]
    for it in range(o['scalar_exchanges']):
        grad=Q@z;norm=np.linalg.norm(grad,axis=1);history.append(float(norm.max()))
        bad=np.flatnonzero(norm>1+o['tol'])
        if not len(bad) and it:break
        if not len(bad):bad=np.argsort(-norm)[:o['cuts']]
        ids=bad[np.argsort(-norm[bad])[:o['cuts']]]
        if len(bad)>o['cuts']:ids=np.unique(np.r_[ids,bad[np.linspace(0,len(bad)-1,o['cuts'],dtype=int)]])
        vec=grad[ids]/np.maximum(norm[ids,None],1e-15)
        rows.extend(np.einsum('ni,nij->nj',vec,Q[ids]))
        lp=linprog(obj,A_ub=np.array(rows),b_ub=np.ones(len(rows)),bounds=[(-.4,.4)]*(n-1)+[(.2,2.3)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        z=lp.x
    norm=np.linalg.norm(Q@z,axis=1).max()
    z/=max(1.,float(norm))
    return z,dict(history=history,rows=len(rows),rescaling=float(norm),separation=float(z[-1]))
