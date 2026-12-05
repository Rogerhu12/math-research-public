"""Variations on the fixed physical FEM chart and on an independently moving material correspondence."""
import numpy as np
from scipy import sparse
import r939_restore_the_whole_curvature_redistributed_spindle_bridge_at_arbitrary_material_points_through_the_true_cap_height_change as restored

prior=restored.prior
dn=prior.full.dn
energy=prior.full.step.energy


class Energy:
    def __init__(self,archive,field,J,original):
        self.field,self.J=field,J
        self.tri=archive['triangle']
        self.grad=archive['gradient']
        self.area=archive['area']
        self.weights=archive['weights']
        self.P=archive['hard_trace']
        self.na=len(self.P)//2
        self.n=len(archive['radial_grid'])*self.na
        self.nq=len(self.weights)//len(self.area)
        self.rows=np.repeat(self.tri,3,axis=1).ravel()
        self.cols=np.tile(self.tri,(1,3)).ravel()
        self.original=original

    def read(self,c):
        X,T=self.field.first(c)
        T=self.J@T
        I=T@T.transpose(0,2,1)
        inv=np.linalg.inv(I)
        d=np.sqrt(np.linalg.det(I))
        if np.any(d<=0):
            raise ValueError('Degenerate actual annulus')
        if not np.any(c):
            U,L,pot,stream,flux=self.original
        else:
            A=(d[:,None,None]*inv).reshape(-1,self.nq,2,2).mean(axis=1)
            local=self.area[:,None,None]*np.einsum('tik,tkl,tjl->tij',self.grad,A,self.grad,optimize=True)
            K=sparse.coo_matrix((local.ravel(),(self.rows,self.cols)),shape=(self.n,self.n)).tocsc()
            period=np.zeros(self.n)
            np.add.at(period,self.tri.ravel(),(self.area[:,None]*np.einsum('tik,tk->ti',self.grad,A[:,:,1])).ravel())
            U,L,pot,stream,flux,_=dn.solve(K,period,self.area@A[:,1,1],self.P,self.na)
        return dict(U=U,L=L,pot=pot,stream=stream,flux=flux,T=T,inv=inv,d=d,area=float(self.weights@d))

    def pull(self,S):
        return self.field.pull(self.J.transpose(0,2,1)@S)

    def scalars(self,R,initial,derivatives):
        ratio,tests=energy.spectrum(R,initial['U'],initial['L'],top=3)
        a=R['area']/initial['area']-1
        cap=R['U'][0,0]/initial['U'][0,0]-1
        val=dict(full_ratio=ratio,area_error=a,capacity_error=cap)
        if not derivatives:
            return val,{}
        Garea=(self.weights*R['d']/initial['area'])[:,None,None]*(R['inv']@R['T'])
        rows=dict(area=self.pull(Garea),energy=[])
        v=np.zeros(len(R['U']));v[0]=1
        rows['capacity']=self.pull(energy.Cache.stress(self,R,v,False))/initial['U'][0,0]
        for item in tests:
            dual=item['branch']=='moving_dual'
            S=energy.Cache.stress(self,R,item['v'],dual)
            g=self.pull(S)
            rows['energy'].append((item['value']-1,g if dual else -item['value']*g))
        return val,rows


class Material:
    """The forward map sends the moving registered annulus to the actual initial one."""
    def __init__(self,reference,x,u,layer,base):
        self.reference,self.x,self.u=reference,x,u
        self.layer=layer
        self.B,self.Bx,self.Bu,*_=layer.tensor_basis(x,u)
        self.scale=np.array([1.,2*np.pi])
        self.base=base
        self.cached=None

    def target(self,a):
        if self.cached is not None and np.array_equal(a,self.cached[0]):
            return self.cached[1]
        v=a*self.scale
        J=np.stack((self.Bx@v,self.Bu@v),axis=1)
        J[:,0,0]+=1
        J[:,1,1]+=1
        if not np.any(a):
            raw=self.base
        else:
            shift=self.B@v
            raw=self.reference.eval(self.x+shift[:,0],self.u+shift[:,1],True)
        T=J@raw['T']
        G=T@T.transpose(0,2,1)
        value=(G,np.linalg.inv(np.linalg.cholesky(G)),J,raw,T)
        self.cached=(a.copy(),value)
        return value

    def read(self,a,I):
        G,L,J,F,T=self.target(a)
        mu,V=np.linalg.eigh(L@I@L.transpose(0,2,1))
        return mu,L.transpose(0,2,1)@V

    def row(self,j,v,lam,W,field,a):
        G,L,J,F,ref=self.target(a)
        r0,r1=field.single(1,j),field.single(2,j)
        tv=v@W['T'][j]
        physical=2*(v[0]*r0+v[1]*r1)[:,None]*tv
        jv=v@J[j];target_v=v@ref[j]
        cJ=F['T'][j]@target_v
        drift=np.einsum('i,ijk,k->j',jv,F['acc'][j],target_v)
        b=self.B.getrow(j).toarray().ravel()
        dv=(v[0]*self.Bx.getrow(j)+v[1]*self.Bu.getrow(j)).toarray().ravel()
        label=-2*lam*self.scale*(b[:,None]*drift+dv[:,None]*cJ)
        return physical,label
