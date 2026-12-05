"""Actual registered measurements and linear functionals for finite changes of the polar support."""
import numpy as np
from scipy import sparse
from scipy.linalg import eigh

import r939_redistribute_the_positive_polar_curvature_of_actual_spindle_sections_at_fixed_physical_bearings_for_both_boundary_energy_stresses as section
import r939_apply_registered_shape_steps_to_both_direct_boundary_energy_ratios_with_true_material_and_principal_curvature_constraints as step

phys=section.phys
dn=step.energy.dn


class Points:
    def __init__(self,P,z,beta,J,space,height,post,phase):
        self.P=P;self.z=z;self.beta=beta;self.J=J;self.space=space;self.height=height;self.post=post;self.phase=phase
        self.table=space.table(z,beta);self.ambient=height.table(z)
    def subset(self,indices):
        q=self.__class__.__new__(self.__class__)
        q.__dict__=self.__dict__.copy()
        q.P=self.P[:,indices];q.z=self.z[indices];q.beta=self.beta[indices];q.J=self.J[indices]
        q.table=(self.table[0][:,indices,:],self.table[1][indices,:]);q.ambient=(self.ambient[0][:,indices,:],self.ambient[1][:,indices])
        return q
    def local(self,c):
        P=self.space.read(self.P,self.table,c)
        return P,section.spatial(P,self.z,self.beta)
    def geometry(self,c):
        P,S=self.local(c);Y=phys.move(S,self.ambient,self.post,self.phase)
        Y['physical_chart_I']=Y['I']
        Y['Tmat']=self.J@Y['T'];Y['Imat']=Y['Tmat']@Y['Tmat'].transpose(0,2,1)
        Y['polar_density']=P[0]+P[-1];Y['q']=P[0]
        return Y
    def material(self,c):
        P=self.space.read(self.P,self.table,c)
        T=section.tangents(P,self.z,self.beta,self.J,self.height,self.post,self.phase)
        return P,T
    def pull_stress(self,c,S):
        P=self.space.read(self.P,self.table,c)
        v=section.first_trace_cost(P,self.z,self.beta,self.J,self.height,self.post,self.phase,S)
        return self.space.project_gradient(self.P,self.table,v)


class Energy:
    """Reuse the stored fields at the parent geometry; solve only at a newly changed surface."""
    def __init__(self,d,space,height,post,phase):
        self.tri=d['triangle'];self.grad=d['gradient'];self.area=d['area'];self.P=d['hard_trace']
        self.na=len(self.P)//2;self.n=(len(d['radial_grid']))*self.na;self.nq=len(d['weights'])//len(self.tri)
        self.weights=d['weights'];X=d['base_X'];beta=np.arctan2(X[:,1],X[:,0])
        self.points=Points(section.polar_from_support(d['base_support'].T),X[:,2],beta,d['base_chart'],space,height,post,phase)
        self.rows=np.repeat(self.tri,3,axis=1).ravel();self.cols=np.tile(self.tri,(1,3)).ravel()
        self.origin=dict(U=d['upper'],L=d['lower'],pot=d['primal'],stream=d['stream'],flux=d['flux'],T=d['T'],
                         inv=np.linalg.inv(d['G']),d=d['sqrt_det_G'])
    def solve(self,c):
        if not np.any(c):return self.origin
        P,T=self.points.material(c);G=T@T.transpose(0,2,1);inv=np.linalg.inv(G);d=np.sqrt(np.linalg.det(G))
        A=d[:,None,None]*inv;means=A.reshape(len(self.tri),self.nq,2,2).mean(axis=1)
        local=self.area[:,None,None]*np.einsum('tik,tkl,tjl->tij',self.grad,means,self.grad,optimize=True)
        K=sparse.coo_matrix((local.ravel(),(self.rows,self.cols)),shape=(self.n,self.n)).tocsc()
        v=np.zeros(self.n);np.add.at(v,self.tri.ravel(),(self.area[:,None]*np.einsum('tik,tk->ti',self.grad,means[:,:,1])).ravel())
        mu=self.area@means[:,1,1];U,L,pot,stream,flux,_=dn.solve(K,v,mu,self.P,self.na)
        return dict(U=U,L=L,pot=pot,stream=stream,flux=flux,inv=inv,d=d,T=T)
    def tests(self,c,R,U0,L0):
        val,rows=step.energy.spectrum(R,U0,L0,top=3)
        for row in rows:
            dual=(row['branch']=='moving_dual')
            S=step.energy.Cache.stress(self,R,row['v'],dual)
            g=self.points.pull_stress(c,S)
            row['grad']=g if dual else -row['value']*g
        return val,rows


def make_work(d,space,height,post,phase):
    """Read a registered array of original Cartesian positions and both derivatives."""
    P,J=section.polar_from_cartesian(d)
    X=d['X']
    return Points(P,X[:,2],np.arctan2(X[:,1],X[:,0]),J,space,height,post,phase)


def gauge_energy_test(E,c,U0,L0):
    R=E.solve(c);_,tests=E.tests(c,R,U0,L0)
    row=max(tests,key=lambda w:w['value']);g=row['grad'];v=row['v']
    direction=g/np.linalg.norm(g);h=1.4e-6
    def ray(y):
        S=E.solve(y)
        return (v@S['L']@v)/(v@U0@v) if row['branch']=='moving_dual' else (v@L0@v)/(v@S['U']@v)
    central=(ray(c+h*direction)-ray(c-h*direction))/(2*h);actual=np.sum(g*direction)
    gap=abs(central-actual)
    if gap>max(1.5e-6,1.e-4*max(abs(central),abs(actual))):
        raise ArithmeticError(f'Polar-to-spatial energy stress failed the fixed-Rayleigh test: {central} vs {actual}')
    return dict(branch=row['branch'],analytic=actual,central=central,abs_error=gap)


def material_eigen(G0,F):
    L=np.linalg.inv(np.linalg.cholesky(G0));return np.linalg.eigvalsh(L@F['Imat']@L.transpose(0,2,1))


def compare(F,ref):
    mu=material_eigen(ref,F);r=np.linalg.norm(F['X'],axis=1);K=abs(F['K'])
    return dict(gram=float(abs(mu-1).max()),min_mu=float(mu.min()),max_mu=float(mu.max()),
                curvature=float(K.max()),radius=float(r.max()),min_polar_density=float(F['polar_density'].min()),
                min_q=float(F['q'].min()))


def finite_rows(points,base,c,Gref,op):
    """Finite differences only differentiate the two fixed generalized Rayleigh lines at the current true frame."""
    metric,Pm=step.eig(Gref,base['Imat'])
    def shape(F):return -np.einsum('nijk,nk->nij',F['acc'],F['N'])
    curvature,Pk=step.eig(base['I'],shape(base));rad=np.linalg.norm(base['X'],axis=1)
    lm=[];lk=[];lr=[];e=op['differential']
    for j in range(c.size):
        d=np.zeros_like(c);d.flat[j]=e;plus=points.geometry(c+d);minus=points.geometry(c-d)
        dg=(plus['Imat']-minus['Imat'])/(2*e)
        lm.append(np.einsum('nir,nij,njr->nr',Pm,dg,Pm))
        di=(plus['I']-minus['I'])/(2*e);dii=(shape(plus)-shape(minus))/(2*e)
        lk.append(np.einsum('nir,nij,njr->nr',Pk,dii,Pk)-curvature*np.einsum('nir,nij,njr->nr',Pk,di,Pk))
        lr.append(np.einsum('ni,ni->n',base['X'],(plus['X']-minus['X'])/(2*e))/rad)
    return metric,curvature,rad,np.stack(lm,axis=-1),np.stack(lk,axis=-1),np.stack(lr,axis=-1)
