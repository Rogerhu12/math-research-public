"""Use the physical height of the upper cap to match area and annular modulus of two genuinely different bridges."""
import math
import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.sparse.linalg import spsolve
from scipy.special import betainc

import r939_compare_true_initial_annular_dirichlet_energies_under_the_simultaneous_hard_circle_rotations_forced_by_two_spatial_mirrors as dn


class Profile:
    def __init__(self,lo,hi,degree,indices):
        self.lo=lo;self.hi=hi;self.degree=degree;self.indices=np.array(indices)
        if any(k<2 or degree-k<2 for k in indices) or not hi>lo:
            raise ValueError('Height speed and its derivative must vanish on both true open collars')
    def table(self,z):
        L=self.hi-self.lo;t=np.clip((z-self.lo)/L,0.,1.);result=[]
        for k in self.indices:
            a=k;b=self.degree-k
            scale=(a/self.degree)**a*(b/self.degree)**b
            val=t**a*(1-t)**b/scale
            der=(a*t**(a-1)*(1-t)**b-b*t**a*(1-t)**(b-1))/(scale*L)
            mean=1/(scale*math.comb(self.degree,k)*(self.degree+1))
            primitive=L*mean*betainc(a+1,b+1,t)
            result.append((primitive,val,der))
        return np.array(result).transpose(1,2,0)


def vertical_state(F,table,c):
    value,speed,slope=table@c;speed=1+speed
    if speed.min()<=0:raise ValueError('Ambient vertical reparameterization reverses the hard collars')
    X=F['X'].copy();T=F['T'].copy();A=F['acc'].copy();N=F['N'].copy()
    Z=T[:,:,2].copy();X[:,2]+=value
    A[:,:,:,2]=A[:,:,:,2]*speed[:,None,None]+slope[:,None,None]*Z[:,:,None]*Z[:,None,:]
    T[:,:,2]*=speed[:,None];N[:,2]/=speed;N/=np.linalg.norm(N,axis=1)[:,None]
    I=T@T.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(I));II=-np.einsum('nijk,nk->nij',A,N)
    K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1));return dict(X=X,T=T,acc=A,N=N,I=I,K=K)


class Mesh:
    def __init__(self,points,T,forms,table):
        self.points=points;self.Q=table;self.T=T;self.base=forms
        self.G=T@T.transpose(0,2,1);self.inv=np.linalg.inv(self.G);self.d=np.sqrt(np.linalg.det(self.G))
        self.weight=points['weights'];self.mass=self.weight*self.d
        self.z=T[:,:,2];self.v=np.einsum('nij,nj->ni',self.inv,self.z)
        self.w=np.einsum('ni,ni->n',self.v,self.z)
        if self.w.min()<-1e-11 or self.w.max()>1+1e-10:raise ArithmeticError('The physical height gradient exceeds one')
        self.tri=points['triangle'];self.grad=points['gradient'];self.area=points['area']
        self.P=points['hard_trace'];self.na=len(self.P)//2;self.n=forms['primal'].shape[0]
        self.nr=len(points['radial_grid']);self.nq=len(self.w)//len(self.area)
        self.row=np.repeat(self.tri,3,axis=1).ravel();self.col=np.tile(self.tri,(1,3)).ravel()
        self.energies=[]
        for field,key in ((forms['primal'][:,0],'primal'),(forms['stream'][:,0],'dual')):
            g=np.einsum('ti,tij->tj',field[self.tri],self.grad)
            if key=='dual':g[:,1]+=forms['flux'][0]
            g=np.repeat(g,self.nq,axis=0);dg=np.einsum('nij,nj->ni',self.inv,g)
            self.energies.append((np.einsum('ni,ni->n',g,dg),np.einsum('ni,ni->n',g,self.v)**2))
        self.zlower=np.arange(self.na);self.zupper=self.n-self.na+self.zlower
    def speed(self,c):
        return 1+self.Q[1]@c
    def factors(self,c):
        m=self.speed(c)
        if np.min(m)<=0:raise ValueError('Nonpositive physical height speed')
        sigma=(m-1)*(m+1);D=np.sqrt(1+sigma*self.w)
        return m,sigma,D
    def area_read(self,c):
        return float(self.mass@self.factors(c)[2])
    def scalar(self,c):
        m,sigma,D=self.factors(c)
        delta=[float(self.mass@((D-1)*e-(sigma/D)*g)) for e,g in self.energies]
        return np.array([self.base['upper'][0,0]+delta[0],self.base['lower'][0,0]-delta[1]])
    def derivatives(self):
        val=self.Q[1];dm=(self.mass*self.w)@val;e,g=self.energies[0]
        return dm,((self.mass*(self.w*e-2*g))@val)
    def assembly(self,c):
        m,sigma,D=self.factors(c)
        conductivity=(self.d*D)[:,None,None]*self.inv-(self.d*sigma/D)[:,None,None]*self.v[:,:,None]*self.v[:,None,:]
        A=conductivity.reshape(len(self.tri),self.nq,2,2).mean(axis=1)
        local=self.area[:,None,None]*np.einsum('tik,tkl,tjl->tij',self.grad,A,self.grad,optimize=True)
        K=sparse.coo_matrix((local.ravel(),(self.row,self.col)),shape=(self.n,self.n)).tocsc()
        return K,A
    def true_upper(self,c):
        if not np.any(c):return float(self.base['upper'][0,0])
        K,_=self.assembly(c);bd=np.r_[self.zlower,self.zupper];free=np.arange(self.na,self.n-self.na)
        u=np.zeros(self.n);u[bd]=self.P[:,0]
        u[free]=spsolve(K[free][:,free],-K[free][:,bd]@u[bd])
        return float(u@(K@u))
    def optimized(self,c,force=False):
        if not force and not np.any(c):return {k:self.base[k] for k in ('upper','lower','primal','stream','flux')}
        K,A=self.assembly(c);v=np.zeros(self.n)
        np.add.at(v,self.tri.ravel(),(self.area[:,None]*np.einsum('tik,tk->ti',self.grad,A[:,:,1])).ravel())
        mass=self.area@A[:,1,1];U,L,pot,stream,flux,_=dn.solve(K,v,mass,self.P,self.na)
        return dict(upper=U,lower=L,primal=pot,stream=stream,flux=flux)


def area_root(mesh,A0,a,i,j,bound):
    c=np.zeros(mesh.Q.shape[-1]);c[i]=a
    def g(b):
        c[j]=b
        return mesh.area_read(c)-A0
    gl=g(-bound);gh=g(bound)
    if gl>0 or gh<0:return None
    c[j]=brentq(g,-bound,bound,xtol=1.5e-12)
    return c


def candidates(mesh,A0,C0,op):
    n=mesh.Q.shape[-1];step=op['profile_bound'];target=C0.diagonal()[0];da,de=mesh.derivatives();a0=mesh.area_read(np.zeros(n))
    pairs=[]
    for i in range(n):
        for j in range(i+1,n):
            determinant=da[i]*de[j]-da[j]*de[i]
            pairs.append((abs(determinant)/(abs(da[i]*de[j])+abs(da[j]*de[i])+1e-15),i,j))
    selected=[];observed=[]
    for rank,i,j in sorted(pairs,reverse=True)[:op['area_pairs']]:
        samples=[]
        for a in np.linspace(-step,step,op['scan_count']):
            c=area_root(mesh,A0,a,i,j,step)
            if c is None:continue
            upper,lower=mesh.scalar(c);samples.append((a,c,upper,lower))
        if not samples:continue
        for a,c,upper,lower in samples:
            observed.append((abs((upper+lower)/2-target),np.linalg.norm(c),i,j,a,c,upper,lower))
        for left,right in zip(samples,samples[1:]):
            if (left[2]-target)*(right[2]-target)>0 and (left[3]-target)*(right[3]-target)>0:continue
            selected.append((min(np.linalg.norm(left[1]),np.linalg.norm(right[1])),i,j,left[0],right[0]))
    if not observed:return [],dict(base_area=a0,reason='No admissible area root in the selected positive speed box')
    # Pursue actual optimized upper roots, independent of a change in the frozen trial functions.
    selected.extend((o[1]+.75,o[2],o[3],max(-step,o[4]-2*step/(op['scan_count']-1)),
                     min(step,o[4]+2*step/(op['scan_count']-1))) for o in sorted(observed,key=lambda x:x[:2])[:4])
    tested=set();out=[]
    for _,i,j,lo,hi in sorted(selected)[:op['genuine_brackets']]:
        tag=(i,j,lo,hi)
        if tag in tested:continue
        tested.add(tag)
        c0=area_root(mesh,A0,lo,i,j,step);c1=area_root(mesh,A0,hi,i,j,step)
        if c0 is None or c1 is None:continue
        g0=mesh.true_upper(c0)-target;g1=mesh.true_upper(c1)-target
        if g0*g1>0:continue
        def f(a):return mesh.true_upper(area_root(mesh,A0,a,i,j,step))-target
        x=brentq(f,lo,hi,xtol=op['capacity_xtol'])
        c=area_root(mesh,A0,x,i,j,step)
        out.append(dict(controls=c,columns=[i,j],upper_difference=f(x),area_difference=mesh.area_read(c)-A0,
                        endpoint_upper_differences=[g0,g1],endpoint_frozen_bounds=[mesh.scalar(c0),mesh.scalar(c1)],
                        endpoint_controls=[c0,c1],matched_upper=True))
    for o in sorted(observed,key=lambda x:x[:2])[:op['fallback_candidates']]:
        c=o[5];out.append(dict(controls=c,columns=[o[2],o[3]],upper_difference=mesh.true_upper(c)-target,
                              area_difference=mesh.area_read(c)-A0,matched_upper=False))
    return out,dict(base_area=a0,base_capacity=mesh.base['upper'][0,0],target_capacity=target,area_derivatives=da,
                    capacity_derivatives=de,best_relative_determinants=sorted(pairs,reverse=True)[:4],
                    trial_combinations=len(observed),genuine_bracket_count=len(tested))
