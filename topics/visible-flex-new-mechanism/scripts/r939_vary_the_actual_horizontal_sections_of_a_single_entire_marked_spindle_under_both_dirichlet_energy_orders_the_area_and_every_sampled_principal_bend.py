"""Finite horizontal shape changes on true marked Dirichlet meshes, including physical curvature and area."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh
from scipy.optimize import linprog

import r939_test_the_full_marked_cap_motion_at_exact_boundary_rotations_and_measure_both_dirichlet_stresses_and_the_area_on_its_unchanged_initial_metric as energy


class SectionField:
    """Every horizontal section undergoes the indicated matrix; the height and both hard collars stay fixed."""
    def __init__(self,z,grid):
        self.grid=np.asarray(grid)
        knots=np.r_[[grid[0]]*5,grid,[grid[-1]]*5]
        full=BSpline(knots,np.eye(len(knots)-6),5,extrapolate=False)
        inside=(z>grid[0])&(z<grid[-1])
        self.table=[]
        for der in range(3):
            a=np.zeros((len(z),len(knots)-6))
            a[inside]=full(z[inside],der)
            self.table.append(a[:,3:-3])
        self.nc=self.table[0].shape[1]

    def apply(self,F,c):
        X,T,N,II=[F[k] for k in ('X','T','N','II')]
        h=X[:,:2];tz=T[:,:,2]
        A,Az,Azz=[np.einsum('nl,lab->nab',v,c,optimize=True) for v in self.table]
        A+=np.eye(2)
        azx=np.einsum('nij,nj->ni',Az,h);azzx=np.einsum('nij,nj->ni',Azz,h)
        out=X.copy();out[:,:2]=np.einsum('nij,nj->ni',A,h)
        Y=T.copy();Y[:,:,:2]=T[:,:,:2]@A.transpose(0,2,1)+tz[:,:,None]*azx[:,None,:]
        b=np.linalg.solve(A.transpose(0,2,1),N[:,:2,None])[:,:,0]
        n=np.column_stack((b,N[:,2]-np.einsum('ni,ni->n',azx,b)))
        gamma=1/np.linalg.norm(n,axis=1);n*=gamma[:,None]
        M=T[:,:,:2]@Az.transpose(0,2,1)
        ht=(tz[:,:,None,None]*M[:,None,:,:]+tz[:,None,:,None]*M[:,:,None,:]
            +tz[:,:,None,None]*tz[:,None,:,None]*azzx[:,None,None,:])
        newII=gamma[:,None,None]*II-np.einsum('nijk,nk->nij',ht,n[:,:2])
        G=Y@Y.transpose(0,2,1); inv=np.linalg.inv(G); d=np.sqrt(np.linalg.det(G))
        white=np.linalg.inv(np.linalg.cholesky(G))
        K,V=np.linalg.eigh(white@newII@white.transpose(0,2,1))
        rays=white.transpose(0,2,1)@V
        dn0=np.zeros_like(N);dn0[:,:2]=np.einsum('nij,nj->ni',A,N[:,:2])+azx*N[:,2,None];dn0[:,2]=N[:,2]
        return dict(X=out,T=Y,N=n,G=G,II=newII,K=K,V=rays,inv=inv,d=d,gamma=gamma,Dn=dn0,ht=ht)

    def pull(self,F,S):
        X,T=F['X'],F['T']
        return (np.einsum('nl,nia,nib->lab',self.table[0],S[:,:,:2],T[:,:,:2],optimize=True)
                +np.einsum('nl,nia,ni,nb->lab',self.table[1],S[:,:,:2],T[:,:,2],X[:,:2],optimize=True))

    def local_columns(self,F,index):
        idx=index
        x=F['X'][idx,:2];t=F['T'][idx];n=F['N'][idx]
        B,Bz,Bzz=(v[idx] for v in self.table)
        # Columns are indexed by (radial basis, horizontal output component, horizontal input component).
        dirs=np.eye(2)
        dT=((B[:,None,None]*t[None,:,:2]+Bz[:,None,None]*t[None,:,2,None]*x[None,None,:])
             [:,:,None,:,None]*dirs[None,None,:,None,:])
        dDn=(B[:,None]*n[None,:2]+Bz[:,None]*n[2]*x[None,:])[:,None,:,None]*dirs[None,:,None,:]
        return dT,dDn,Bz,Bzz

    def bend(self,F,Y,index,k):
        v=Y['V'][index,:,k];kap=Y['K'][index,k];t=F['T'][index]
        tv=v@t;p=v@Y['T'][index];N=Y['N'][index];h=F['X'][index,:2]
        dT,dDn,Bz,Bzz=self.local_columns(F,index)
        dTv=np.einsum('i,liabc->labc',v,dT)
        # dN= -Y^T G^-1 <N,dY_i>. Retain the full three-dimensional tangent plane.
        nder=-np.einsum('id,ij,ljab->labd',Y['T'][index],Y['inv'][index],np.einsum('liabc,c->liab',dT,N[:2]))
        dg=np.einsum('labd,d->lab',nder,Y['Dn'][index])+np.einsum('labc,c->lab',dDn,N[:2])
        hest=np.einsum('i,j,ijc->c',v,v,Y['ht'][index])
        hcol=2*Bz[:,None]*tv[2]*tv[None,:2]+Bzz[:,None]*tv[2]**2*h[None,:]
        return ((v@F['II'][index]@v)*dg-np.einsum('labc,c->lab',nder[:,:,:,:2],hest)
                -N[None,:2,None]*hcol[:,None,:]-2*kap*np.einsum('labc,c->lab',dTv,p[:2]))

    def ray(self,F,Y,index,v):
        dt=self.local_columns(F,index)[0]
        return 2*np.einsum('i,liabc,c->lab',v,dt,(v@Y['T'][index])[:2])


def shifted_reference(mesh,shift):
    na=mesh.na;nr=len(mesh.d['radial_grid'])-1;nq=mesh.nq
    def roll(a):
        return np.roll(a.reshape((2,nr,na,nq)+a.shape[1:]),shift*(na//64),axis=2).reshape(a.shape)
    u=mesh.d['u']
    if max(abs(np.angle(np.exp(1j*(roll(u)-u+2*np.pi*shift/64)))))>2e-10 or max(abs(roll(mesh.d['x'])-mesh.d['x']))>2e-11:
        raise ArithmeticError('The retained physical mesh is not equivariant under the exact marked shift')
    return roll(mesh.d['G'])


def invariants(mesh,source,U,L,j):
    out={}
    for key,ids in [('lower_and_constants',[0,1,2,3,4]),('upper_and_constants',[0,5,6,7,8])]:
        ix=np.ix_(ids,ids)
        out[key]=[float(eigh(L[ix],mesh.U0[ix],eigvals_only=True)[-1]),float(eigh(mesh.L0[ix],U[ix],eigvals_only=True)[-1])]
    # Vary only the upper marked phase, using the actual gauge of the saved trace basis.
    phases=[]
    n=mesh.na;P=source['hard_trace']
    for shift in range(64):
        V=np.r_[P[:n],np.roll(P[n:],shift*(n//64),axis=0)]
        rot=np.linalg.lstsq(P,V,rcond=None)[0]
        if abs(P@rot-V).max()>3e-12:raise ArithmeticError('Upper rotation leaves the saved boundary traces')
        phases.append(max(eigh(rot.T@L@rot,mesh.U0,eigvals_only=True)[-1],
                          eigh(mesh.L0,rot.T@U@rot,eigvals_only=True)[-1]))
    out['upper_phase_min']=float(min(phases));out['upper_phase_max']=float(max(phases));out['best_additional_phase_step']=int(np.argmin(phases))
    return out


class Stage:
    def __init__(self,mesh,source,j,knots,r):
        self.mesh,self.F,self.j,self.s,self.r=mesh,source,j,j/16,r
        self.field=SectionField(source['X'][:,2],knots)
        G=shifted_reference(mesh,j)
        self.white=np.linalg.inv(np.linalg.cholesky(G))

    def read(self,C,need_rows=False,original=False):
        m,F,s=self.mesh,self.F,self.s
        Y=self.field.apply(F,s*C)
        mu,vec=np.linalg.eigh(self.white@Y['G']@self.white.transpose(0,2,1))
        vec=self.white.transpose(0,2,1)@vec
        ratio=m.w@Y['d']/m.area0
        if original:
            U,L,pot,stream,flux=[F[k] for k in ('upper','lower','primal','stream','flux')]
        else:
            A=(Y['d'][:,None,None]*Y['inv']).reshape(-1,m.nq,2,2).mean(axis=1)
            U,L,pot,stream,flux,_=m.solve(A,F['hard_trace'])
        specs=[eigh(L,m.U0),eigh(m.L0,U)]
        pressure=[float(x[0][-1]-1) for x in specs]
        metrics=dict(step=self.j,area_ratio=float(ratio),dirichlet=pressure,kappa=float(abs(Y['K']).max()),
                     gram=float(abs(mu-1).max()),log_gram=float(abs(np.log(mu)).max()),mu=[float(mu.min()),float(mu.max())])
        rows=[]
        if need_rows:
            g_area=s*self.field.pull(F,(m.w*Y['d']/m.area0)[:,None,None]*(Y['inv']@Y['T']))
            for sg in (-1,1):rows.append((0,float(sg*(ratio-1)),sg*g_area))
            gp=m.gradient(pot);gs=m.gradient(stream);gs[:,1]+=flux
            for side,(evals,vv) in enumerate(specs):
                for val,v in zip(evals[-3:],vv[:,-3:].T):
                    g=np.repeat(((gs if side==0 else gp)@v),m.nq,axis=0)
                    p=np.einsum('nij,nj->ni',Y['inv'],g)
                    Q=(m.w*Y['d'])[:,None,None]*(np.einsum('ni,ni->n',g,p)[:,None,None]*Y['inv']-2*p[:,:,None]*p[:,None,:])
                    rows.append((1,float(val-1),s*(-1 if side==0 else -val)*self.field.pull(F,Q@Y['T'])))
            for kind,score in ((2,abs(Y['K']).max(axis=1)),(3,abs(np.log(mu)).max(axis=1))):
                order=np.argsort(score)[::-1]
                # A separate worst point in each physical height/angle box prevents one cluster filling the model.
                X=Y['X'];angle=np.arctan2(X[:,1],X[:,0]);cells=np.c_[np.floor(X[:,2]*32),np.floor((angle+np.pi)*12/np.pi)]
                _,indices=np.unique(cells[order],axis=0,return_index=True)
                for i in order[np.sort(indices)[:135]]:
                    for k in range(2):
                        if kind==2:
                            val=Y['K'][i,k];sg=1 if val>=0 else -1
                            rows.append((2,float(self.r*abs(val)-1),s*self.r*sg*self.field.bend(F,Y,i,k)))
                        else:
                            val=mu[i,k];sg=1 if val>=1 else -1
                            rows.append((3,float(sg*np.log(val)),s*sg*self.field.ray(F,Y,i,vec[i,:,k])/val))
        return metrics,rows,Y,(U,L,pot,stream,flux)


def components(record,r):
    return np.array([abs(record['area_ratio']-1),max(record['dirichlet']),max(0,r*record['kappa']-1),record['log_gram']])


def propose(data,C,trust,weights):
    nc=C.size;nf=len(data);nr=4
    mat=[];rhs=[]
    for j,(_,rows,_,_) in enumerate(data):
        for k,v,dv in rows:
            vec=np.zeros(nc+nf*nr+nr);vec[:nc]=dv.ravel();vec[nc+nr*j+k]=-1
            mat.append(vec);rhs.append(-v)
        for k in range(nr):
            vec=np.zeros(nc+nf*nr+nr);vec[nc+nr*j+k]=1;vec[nc+nf*nr+k]=-1
            mat.append(vec);rhs.append(0.)
    mat=np.array(mat)
    cost=np.r_[np.zeros(nc),np.tile(weights/nf,nf),weights]
    # L1 discourages unused controls from saturating and introducing unnecessary curvature.
    base=len(cost);mat=np.pad(mat,((0,0),(0,nc)))
    E=np.eye(nc);Z=np.zeros((nc,base-nc));extra=np.r_[np.c_[E,Z,-E],np.c_[-E,Z,-E]]
    res=linprog(np.r_[cost,np.full(nc,.003/nc)],A_ub=np.r_[mat,extra],b_ub=np.r_[rhs,np.zeros(2*nc)],
                bounds=[(-trust,trust)]*nc+[(0,None)]*(nr*(nf+1)+nc),method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return res.x[:nc].reshape(C.shape),float(res.fun)
