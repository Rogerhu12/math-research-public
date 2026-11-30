"""Joint finite raw-coordinate spatial and positive-angular steps on the same broad-shoulder material."""
import numpy as np
from scipy import sparse as sp
from scipy.optimize import linprog
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_whole_core_sparse_cartesian_spline_differential import scaled,component_columns
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap
from r937_minimax_angular_registration_by_the_two_true_spectral_cones import solve_angular,canonical
from r935_joint_material_bonds_and_finite_cartesian_curvature_cones import Sample,Supports,rows_at,tangent_cones


class RadialClock:
    def __init__(self,basis):
        self.basis=basis;self.n=basis.radial_count
    def rows(self,y):
        return [self.basis.radial(y,nu=k) for k in range(3)]


class Registered:
    def __init__(self,parent,basis,shape,angular_count,angular):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.basis=basis
        self.shape=np.array(shape,float).reshape(basis.size,3)
        self.chart=AngularMap(RadialClock(basis),angular_count,canonical(np.array(angular,float)))
        if not np.isfinite(self.shape).all():raise ArithmeticError('nonfinite physical shape')
        self._tag=['R935 simultaneous Cartesian and longitude update on final material',parent.tag(),basis.name,
                   int(angular_count),aid(self.shape),aid(self.chart.q)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):
        # Set distance for diameter and held images. The coordinate map is onto every old longitude circle.
        return self.parent.added_displacement()+float(np.max(np.linalg.norm(self.shape,axis=1)))
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));dims=y.shape
        def read():
            xs=y.ravel();ps=p.ravel()+beta;all_six=[]
            for start in range(0,len(xs),224):
                u=xs[start:start+224];a=ps[start:start+224]
                th,ty,ta,tyy,tya,taa=self.chart.inverse(u,a)
                ty,ta,tyy,tya,taa=(x[:,None] for x in (ty,ta,tyy,tya,taa))
                six=self.parent.orbit(u,th,0.)['six']+self.basis.value(u,th,self.shape)
                z,du,dv,duu,duv,dvv=six.transpose(1,0,2)
                out=np.stack((z,du+ty*dv,ta*dv,duu+2*ty*duv+ty**2*dvv+tyy*dv,
                              ta*(duv+ty*dvv)+tya*dv,ta**2*dvv+taa*dv),axis=1)
                all_six.append(rotate(out,beta))
            full=np.concatenate(all_six).reshape(dims+(6,3))
            if not np.isfinite(full).all():raise ArithmeticError('nonfinite jointly registered physical two-jet')
            return dict(six=full)
        return self.book.unit('joint Cartesian field and inverse positive material potential',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


class GeometricHistory:
    """The updated shape at every material label of an earlier accepted mesh."""
    def __init__(self,source,operations):
        self.parent=source;self.base=source.base;self.book=source.book
        self.ops=list(operations)
        if not self.ops:raise ValueError('a nonempty registered history is required')
        self._tag=['R935 Cartesian replay on preceding raw angular labels',source.tag(),
            [[op.basis.name,aid(op.shape),None if i==len(self.ops)-1 else [op.chart.n,aid(op.chart.q)]]
             for i,op in enumerate(self.ops)]]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.ops[-1].added_displacement()

    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));dims=y.shape
        def read():
            xs=y.ravel();ps=p.ravel()+beta;ans=[]
            for start in range(0,len(xs),224):
                u=xs[start:start+224];th=ps[start:start+224].copy()
                one=np.ones_like(u);zero=np.zeros_like(u)
                ty,ta,tyy,tya,taa=zero,one,zero,zero,zero
                v=np.array(self.parent.orbit(u,th,0.)['six'],copy=True)
                for i,op in enumerate(self.ops):
                    if np.any(op.shape):
                        c,du,dp,duu,dup,dpp=op.basis.value(u,th,op.shape).transpose(1,0,2)
                        sy,sa,syy,sya,saa=[a[:,None] for a in (ty,ta,tyy,tya,taa)]
                        v+=np.stack((c,du+sy*dp,sa*dp,duu+2*sy*dup+sy*sy*dpp+syy*dp,
                                    sa*(dup+sy*dpp)+sya*dp,sa*sa*dpp+saa*dp),axis=1)
                    if i==len(self.ops)-1 or not np.any(op.chart.q):continue
                    t,a,b,aa,ab,bb=op.chart.forward(u,th).T
                    th,ty,ta,tyy,tya,taa=(t,a+b*ty,b*ta,aa+2*ab*ty+bb*ty*ty+b*tyy,
                                             ta*(ab+bb*ty)+b*tya,bb*ta*ta+b*taa)
                ans.append(rotate(v,beta))
            z=np.concatenate(ans).reshape(dims+(6,3))
            if not np.isfinite(z).all():raise ArithmeticError('invalid geometry at earlier labels')
            return dict(six=z)
        return self.book.unit('actual earlier labels on the entire updated surface',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


class RawGrid:
    def __init__(self,d,chart,diameter,cutoff):
        self.d=d;g=d.grid;L=g.L
        if np.any(L[:,0,1]) or np.any(L[:,1,0]):raise ValueError('a diagonal fixed warped material is required')
        m,D=L[:,0,0],L[:,1,1]
        Xy,Xp=d.six[:,1],d.six[:,2];length=np.linalg.norm(Xp,axis=1)
        if min(length.min(),m.min(),D.min())<=0:raise ValueError('irregular actual material')
        shear=np.einsum('ni,ni->n',Xy,Xp)/length**2
        speed=np.linalg.norm(Xy-shear[:,None]*Xp,axis=1)
        if speed.min()<=0:raise ValueError('degenerate radial perpendicular speed')
        self.original=dict(m=m,D=D,c=np.zeros_like(m),mu=speed,v=length,q=shear)
        pt,pp=chart.matrices(g.y,g.p)
        self.gates=(scaled(pt,D/m),pp)
        self.geom=Sample(d,diameter,cutoff)

    def fields(self,shape,angular):
        prop=self.d.grid.B+np.stack([u@shape for u in self.d.units],axis=1)
        nr=len(prop);T=np.zeros((nr,2,2));T[:,0,0]=1
        T[:,0,1]=self.gates[0]@angular.ravel()
        T[:,1,1]=1+self.gates[1]@angular.ravel()
        return prop,T

    def actual(self,shape,angular):
        A,T=self.fields(shape,angular)
        if np.min(T[:,1,1])<=0:raise ArithmeticError('angular map folded at a material sample')
        B=np.linalg.solve(T,A)
        eig=np.linalg.eigvalsh(B@B.swapaxes(1,2))
        i,j=np.unravel_index(np.argmax(abs(eig-1)),eig.shape)
        return dict(eta=float(abs(eig[i,j]-1)),eigenvalues=eig[i].tolist(),
                    at=[self.d.grid.y[i],self.d.grid.p[i]],min_forward_speed=float(T[:,1,1].min()))

    def cuts(self,shape,angular,anchor,eta,cuts):
        A,T=self.fields(shape,angular);As,Ts=anchor
        C=A@A.swapaxes(1,2);G=T@T.swapaxes(1,2)
        A0=As@A.swapaxes(1,2);A0=A0+A0.swapaxes(1,2)-As@As.swapaxes(1,2)
        G0=Ts@T.swapaxes(1,2);G0=G0+G0.swapaxes(1,2)-Ts@Ts.swapaxes(1,2)
        x=np.r_[shape.T.ravel(),angular.ravel()]
        for side,matrix,ax,tx,ks,kt in (
               ('upper',C-(1+eta)*G0,A,Ts,2.,-2*(1+eta)),
               ('lower',(1-eta)*G-A0,As,T,-2.,2*(1-eta))):
            ev,U=np.linalg.eigh((matrix+matrix.swapaxes(1,2))/2)
            v=U[:,:,1]
            ap=ks*np.einsum('ni,nij->nj',v,ax)
            # Only the second target coframe component varies.
            tp=kt*np.einsum('ni,ni->n',v,tx[:,:,1])
            def row(ix):
                pos=rows_at(self.d.units,ap,v,ix)
                ang=scaled(self.gates[0][ix],(tp*v[:,0])[ix])+scaled(self.gates[1][ix],(tp*v[:,1])[ix])
                return sp.hstack((pos,ang),format='csr')
            cuts.check('coupled true Gram '+side,ev[:,1],row,x)


def solve(grids,shape_basis,nangle,diameters,physical,rules):
    chart=AngularMap(RadialClock(shape_basis),nangle)
    data=[RawGrid(j,chart,D,rules['curvature_on']) for j,D in zip(grids,diameters,strict=True)]
    hints,angular_log=solve_angular([(s.original,s.d.grid.y,s.d.grid.p) for s in data],chart)
    n=3*shape_basis.size;zero=np.zeros((shape_basis.size,3));cshape=chart.q.shape;na=chart.q.size
    anchors=[('identity',chart.q)]
    if hints:anchors.append(('R937 pure angular minimax',hints[-1][1]))
    seeds=[];records=[]
    for how,qbase in anchors:
        if how!='identity':
            seeds.append((zero.copy(),qbase.copy(),dict(method='R937 full positive angular minimax at the actual fixed shape',
                         raw_gram=[s.actual(zero,qbase) for s in data])))
        anchors_at=[s.fields(zero,qbase) for s in data]
        base=max(s.actual(zero,qbase)['eta'] for s in data)
        for proportion,rho,budget in rules['joint_domains']:
            eta=min(.9999,max(1.e-6,proportion*base));P,b=physical
            # Each density row has arithmetic mean one. Its negative control bound gives full-circle positivity.
            ids=np.arange(na).reshape(cshape)[:,1:]
            E=sp.csr_matrix((np.ones(ids.size),(np.repeat(np.arange(cshape[0]),cshape[1]-1),ids.ravel())),shape=(cshape[0],na))
            E=sp.hstack((sp.csr_matrix((cshape[0],n)),E,sp.csr_matrix((cshape[0],1))),format='csr')
            bnd=budget/np.sqrt(3)
            bounds=[(-bnd,bnd)]*n
            for i,c in enumerate(qbase.ravel()):
                span=rules['angular_trust']
                lim=(-2*np.pi,2*np.pi) if i%cshape[1]==0 else (-.955,5.)
                bounds.append((max(lim[0],c-span),min(lim[1],c+span)))
            bounds.append((0.,None))
            mats=[sp.hstack((P,sp.csr_matrix((len(b),na+1))),format='csr')];rhs=[b]
            shape=zero.copy();ang=qbase.copy();initial=None;best=None;history=[]
            for iteration in range(rules['cuts']+1):
                active=iteration<rules['cuts'];con=Supports(rules['tol'],rules['rows_per_sign'],active)
                geom=Supports(rules['tol'],rules['rows_per_sign'],active)
                for s,anc in zip(data,anchors_at,strict=True):
                    s.cuts(shape,ang,anc,eta,con);m=s.geom
                    if not len(m.ids):continue
                    tangent_cones(m.old,m.dm,m.old,shape,geom,'principal frame',rho)
                    invK=.03*(m.D+2*budget)
                    for i,(h,dv) in enumerate(m.hess):
                        v=(h+dv@shape)*invK;norm=np.linalg.norm(v,axis=1)
                        orient=invK*v/np.maximum(norm[:,None],1e-30)
                        geom.check('actual curv corner '+str(i),norm-rho**2,
                            lambda ix:component_columns((dv[ix],),(orient[ix],)),shape.T.ravel())
                scores={**con.peaks,**geom.peaks};err=max(scores.values());rec=dict(peak=err,by_family=scores)
                history.append(rec)
                if initial is None:initial=err
                elif err<initial and (best is None or err<best[0]):best=(err,shape.copy(),ang.copy())
                if err<=rules['tol'] or not active:break
                for mat,bb in zip(geom.matrices,geom.rhs,strict=True):
                    con.matrices.append(sp.hstack((mat,sp.csr_matrix((mat.shape[0],na))),format='csr'));con.rhs.append(bb)
                if not con.matrices:break
                J=sp.vstack(con.matrices,format='csr')
                mats.append(sp.hstack((J,sp.csr_matrix(-np.ones((J.shape[0],1)))),format='csr'))
                rhs.append(np.concatenate(con.rhs))
                opt=linprog(np.r_[np.zeros(n+na),1.],A_ub=sp.vstack(mats,format='csr'),b_ub=np.concatenate(rhs),
                       A_eq=E,b_eq=np.zeros(cshape[0]),bounds=bounds,method='highs')
                rec['lp_status']=int(opt.status)
                if not opt.success:break
                shape=opt.x[:n].reshape(3,-1).T
                ang=canonical(opt.x[n:n+na].reshape(cshape));rec['support_slack']=float(opt.x[-1])
            records.append(dict(anchor=how,eta=eta,rho=rho,budget=budget,history=history))
            if best is not None:
                err,shape,ang=best
                seeds.append((shape,ang,dict(method='joint raw-coordinate finite Cartesian and longitude cones',
                   anchor=how,eta=eta,model_residual=err,
                   raw_gram=[s.actual(shape,ang) for s in data],geometry_bound_on_old_raw_grid=True)))
    return seeds,dict(pure_angular=angular_log,coupled_cones=records)
