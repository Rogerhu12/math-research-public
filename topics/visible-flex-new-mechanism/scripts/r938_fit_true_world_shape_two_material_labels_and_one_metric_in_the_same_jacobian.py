"""Joint true-world, two-label, and one-reference residuals, with exact matrix-free adjoints."""
import numpy as np
from scipy.sparse.linalg import LinearOperator
from r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world import metric_rows,gauss_world_gradient
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import dot,norm

class JointObjective:
    def __init__(self,model,grid,labels,reference,geometry,options,c):
        self.model=model;self.grid=grid;self.labels=labels;self.reference=reference
        self.geometry=geometry;self.options=options;self.c=c;self.cache=None
        self.nc=model.nshape;self.nd=labels.size;self.ng=model.ng*3;self.size=self.nc+self.nd+self.ng
        self.reg=np.r_[np.zeros(self.nc),np.full(self.nd,c['label_regularization']),np.full(self.ng,c['metric_regularization'])]
    def split(self,x):
        return (x[:self.nc].reshape(self.model.nr,1,3),
            x[self.nc:self.nc+self.nd].reshape(self.labels.nr,self.labels.na,2),
            x[self.nc+self.nd:].reshape(self.model.ng,3))
    def physical_vector(self,C):return np.r_[C.ravel(),np.zeros(self.ng)]
    def prepare(self,x):
        if self.cache is not None and np.array_equal(x,self.cache['x']):return self.cache
        C,D,G=self.split(x);gx=self.physical_vector(C);geo=self.geometry.prepare(gx)
        physical=geo['state'];chart=self.labels.material(physical['W'],D)
        R=self.reference.evaluate(chart['M'][0,:,0],G);Z=chart['Z'];inv=chart['inv'];n=self.grid.n
        U=(Z[1]-R['a'][:,None]*Z[2])/R['lam'][:,None];V=Z[2]/R['p'][:,None]
        vals,du,dv=metric_rows(U,V,self.c['log_metric_weight'])
        nr=len(vals);T=np.stack((du/R['lam'][None,:,None],
            -R['a'][None,:,None]*du/R['lam'][None,:,None]+dv/R['p'][None,:,None]),axis=2)
        AW=np.einsum('nai,tnac->tnic',inv,T)
        AJ=-np.einsum('tnic,nac->tnia',AW,Z[1:3].transpose(1,0,2))
        ws=np.zeros((nr,6,n,3));ls=np.zeros((nr,3,n,2));gs=np.zeros((nr,3,n,3))
        ws[:,1:3]=AW.transpose(0,2,1,3);ls[:,1:3]=AJ.transpose(0,2,1,3)
        z=Z[2][None]
        dl=-dot(du,U[None]);dp=-dot(dv,V[None]);da=-dot(du,z)/R['lam'][None]
        gs[:,0,:,0]=dl;gs[:,0,:,1]=dp;gs[:,0,:,2]=da
        ls[:,0,:,0]=dl*R['dl'][None]+dp*R['f'][None]+da*R['aq'][None]
        scale=self.options['metric_weight']/np.sqrt(n)
        vals=vals*scale;ws*=scale;ls*=scale;gs*=scale
        values=list(vals);ww=list(ws);ll=list(ls);gg=list(gs)
        K,WK=gauss_world_gradient(physical)
        # Exact Gauss compatibility, independent of which material label is assigned to this physical point.
        s=self.options['gauss_match_weight']*self.c['test_radius']**2/np.sqrt(n)
        L=np.zeros((3,n,2));L[0,:,0]=-R['Kq'];H=np.zeros((3,n,3))
        H[0,:,0]=2*R['K'];H[1,:,0]=-R['f']/R['lam']**2
        H[1,:,1]=(2*R['f']-R['dl'])/R['lam']**2;H[2,:,1]=1/R['lam']**2
        values.append((K-R['K'])*s);ww.append(WK*s);ll.append(L*s);gg.append(H*s)
        # A necessary reference curvature bound remains separate from exact Gauss matching.
        B=1/self.c['test_radius'];active=abs(R['K'])>B*B
        factor=np.where(active,np.sign(R['K'])/(B*B),0.)*self.options['reference_gauss_weight']/np.sqrt(n)
        values.append(np.maximum(abs(R['K'])/(B*B)-1,0)*self.options['reference_gauss_weight']/np.sqrt(n))
        ww.append(np.zeros_like(WK));ll.append(-L*factor[None,:,None]);gg.append(-H*factor[None,:,None])
        local=np.stack(values).ravel()
        residual=np.r_[local,geo['residual'],self.reg*x]
        self.cache=dict(x=x.copy(),residual=residual,w=np.stack(ww),l=np.stack(ll),g=np.stack(gg),
            local_count=len(local),geometry_count=len(geo['residual']),geometry_vector=gx,
            physical=physical,chart=chart,reference=R,U=U,V=V,Kworld=K,chart_guard=self.labels.guard(D))
        return self.cache
    def fun(self,x):return self.prepare(x)['residual']
    def jac(self,x):
        z=self.prepare(x);ng=self.ng;n=self.grid.n;local=z['local_count'];geo_count=z['geometry_count']
        Jg=self.geometry.jac(z['geometry_vector']);B=z['reference']['B']
        def mv(dx):
            dx=np.asarray(dx).reshape(-1);C,D,G=self.split(dx)
            W=self.grid.geometry(C);M=self.labels.values(D)
            H=np.stack([b@G for b in B[:3]])
            v=np.einsum('tknc,knc->tn',z['w'],W)+np.einsum('tknc,knc->tn',z['l'],M[:3])
            v+=np.einsum('tknc,knc->tn',z['g'],H)
            return np.r_[v.ravel(),Jg@self.physical_vector(C),self.reg*dx]
        def rmv(y):
            y=np.asarray(y).reshape(-1);yl=y[:local].reshape(-1,n)
            W=np.einsum('tn,tknc->knc',yl,z['w']);M=np.zeros((6,n,2))
            M[:3]=np.einsum('tn,tknc->knc',yl,z['l']);H=np.einsum('tn,tknc->knc',yl,z['g'])
            C=self.grid.geometry_adjoint(W).ravel()
            C+=Jg.rmatvec(y[local:local+geo_count])[:self.nc]
            D=self.labels.adjoint(M).ravel();G=sum(B[j].T@H[j] for j in range(3)).ravel()
            return np.r_[C,D,G]+self.reg*y[local+geo_count:]
        return LinearOperator((len(z['residual']),self.size),matvec=mv,rmatvec=rmv,dtype=float)
    def summary(self,x):
        z=self.prepare(x);U,V=z['U'],z['V'];A=np.stack((dot(U,U),dot(U,V),dot(U,V),dot(V,V)),axis=1).reshape(-1,2,2)
        ev=np.linalg.eigvalsh(A);j=np.unravel_index(np.argmax(abs(ev-1)),ev.shape)[0]
        k=z['physical']['k'];ki=np.unravel_index(np.argmax(abs(k)),k.shape)[0]
        return dict(maximum_relative_metric_error=float(abs(ev-1).max()),rms_metric_error=float(np.sqrt(np.mean((ev-1)**2))),
            metric_eigenvalue_range=[float(ev.min()),float(ev.max())],
            metric_worst_material=z['chart']['M'][0,j].tolist(),
            metric_worst_working=[float(self.grid.q[j//len(self.grid.u)]),float(self.grid.u[j%len(self.grid.u)])],
            maximum_principal_curvature=float(abs(k).max()),
            curvature_worst_working=[float(self.grid.q[ki//len(self.grid.u)]),float(self.grid.u[ki%len(self.grid.u)])],
            maximum_actual_reference_gauss_error=float(abs(z['Kworld']-z['reference']['K']).max()),
            maximum_reference_gauss=float(abs(z['reference']['K']).max()),
            minimum_material_jacobian=float(z['chart']['det'].min()),global_material_guard=z['chart_guard'],
            minimum_reference_lapse=float(z['reference']['lam'].min()),minimum_reference_radius=float(z['reference']['p'].min()),
            maximum_real_world_displacement=float(norm(self.grid.geometry(self.split(x)[0])[0]).max()))
