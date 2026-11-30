"""Integrate one globally compatible relative frame and fit one closed Cartesian position."""
from types import SimpleNamespace
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import sparse
from scipy.linalg import cho_factor,cho_solve,eigh
from scipy.sparse.linalg import splu
from scipy.spatial.transform import Rotation
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import reference,polar_origin,L
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas
from r940b_two_principal_curvatures_from_a_single_mean_field_on_the_complete_material_sphere import MeanFields,second_form
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def cell_rule():
    return [('lower-flat',np.array([0.,.08,.18,.26,.32])),
            ('lower',np.linspace(1.,0.,12)),
            ('tube',np.unique(np.r_[np.linspace(0.,L,17),.1,.59,2.4246031746031744,4.663,4.75])[::-1]),
            ('upper',np.linspace(0.,1.,12)),('upper-flat',np.array([1.16,1.13])),
            ('upper-disk',np.array([1.13,.92,.64,.38,.305,.265,.205,.15,.08,.016,.001,0.]))]


def pole(w,space,name,k):
    p=np.arange(k)*2*np.pi/k;t=np.zeros(k);y=reference(w,name,t,p).copy();b=space.basis(name,t,p)
    polar_origin(y,np.ones(k,dtype=bool),k)
    v=[b[i][0].copy() for i in range(6)]
    v[2]=b[1][k//4];v[5]=b[3][k//4];v[4]=b[3][k//8]-(v[3]+v[5])/2.
    return y[:1],v


@measured('B11_connected_marked_polar_closure_and_both_ordered_chart_transition_areas')
def quadrature(w,space,donor,k):
    z,weight=leggauss(2);Y=[];B=[[] for _ in range(6)];mass=[];sig=[];nr=0
    def add(y,b,m,s):
        Y.append(y);mass.extend(m);sig.extend([s]*len(y))
        for a,v in zip(B,b,strict=True):a.append(v)
    y,b=pole(w,space,'lower-flat',k);add(y,b,[0.],-1)
    for name,cuts in cell_rule():
        t=((cuts[:-1]+cuts[1:])[:,None]+np.diff(cuts)[:,None]*z)/2
        dt=abs(np.diff(cuts))[:,None]*weight/2
        # Sort in the actual direction around the entire meridian.
        t=t.ravel();dt=dt.ravel();pp=np.tile((np.arange(k)+.27)*2*np.pi/k,len(t));t=np.repeat(t,k)
        y=reference(w,name,t,pp);bs=space.basis(name,t,pp);area=np.linalg.norm(np.cross(y[:,1],y[:,2]),axis=1)
        add(y,bs,np.repeat(dt,k)*area*(2*np.pi/k),-1 if name in ('lower-flat','upper') else 1)
        nr+=len(t)//k
    y,b=pole(w,space,'upper-disk',k);add(y,b,[0.],1)
    y=np.concatenate(Y);n=len(y);g=SimpleNamespace(Y=y,B=[sparse.vstack(p,format='csr') for p in B])
    g.metric=y[:,1:3]@y[:,1:3].swapaxes(1,2);at=Atlas(g,donor,np.arange(n))
    rings=np.arange(1,n-1).reshape(nr,k)
    i=np.r_[rings.ravel(),rings[:-1].ravel(),np.zeros(k,dtype=int),rings[-1]]
    j=np.r_[np.roll(rings,-1,axis=1).ravel(),rings[1:].ravel(),rings[0],np.full(k,n-1)]
    return at,np.array(mass),np.array(sig),i,j


class Integrate:
    @measured('B11_whole_sphere_cartesian_closed_basis_and_edge_primitive_factorizations')
    def __init__(self,w,space,donor,k):
        a,mass,sg,i,j=quadrature(w,space,donor,k);self.a=a;self.i=i;self.j=j;self.n=len(a.Y)
        self.mean=MeanFields(a,mass,sg,donor['ambient_centres'],donor['ambient_widths'],donor['coordinate_origin'])
        self.w=self.mean.mass;self.E=a.L@a.Y[:,1:3]
        self.dx=a.Y[j,0]-a.Y[i,0];length=np.linalg.norm(self.dx,axis=1)
        if np.min(length)<1e-12:raise ValueError('two graph vertices have the same physical reference position')
        self.edge=np.sqrt(np.clip(np.median(length)/length,.15,6.))
        nn=np.arange(len(i));row=np.r_[nn,nn];col=np.r_[i,j];v=np.r_[-self.edge,self.edge]
        J=sparse.csr_matrix((v,(row,col)),shape=(len(i),self.n))
        self.J=J[:,1:];self.root=J[:,:1].toarray();self.posfactor=splu((self.J.T@self.J).tocsc())
        w0=self.w;ev,U=eigh((a.B[0]*w0[:,None]).T@a.B[0]);nz=ev>max(1.e-13,1.e-9*ev[-1]);self.M=U[:,nz]/np.sqrt(ev[nz])
        B=[b@self.M for b in a.B];self.x=B[0]
        d=np.stack(B[1:3],axis=1);self.first=a.L@d
        T=a.Y[:,1:3];H=a.Y[:,[3,4,4,5]].reshape(self.n,2,2,3)
        gamma=np.einsum('nijd,nkd->nijk',H,T)@np.linalg.inv(a.h)[:,None]
        D=np.stack(B[3:],axis=1)[:,[0,1,1,2]].reshape(self.n,2,2,-1)-np.einsum('nijk,nkm->nijm',gamma,d)
        self.second=np.einsum('nai,nbj,nijm->nabm',a.L,a.L,D)
        self.normals=np.arange(len(i))[:,None,None]*3+np.arange(3)[None,:,None]+np.zeros((1,1,3),int)
        self.idx3=i[:,None,None]*3+np.arange(3)[None,None,:]+np.zeros((1,3,1),int)
        self.cache={}
    def frames(self,b):
        m=self.mean;i=self.i;j=self.j
        # The coefficient maps ambient tangent displacements to relative spatial angular rates.
        omega=-np.cross(m.n[:,None,:],b@self.E)
        ci=np.einsum('ni,nai->na',self.dx,self.E[i]);cj=np.einsum('ni,nai->na',self.dx,self.E[j])
        v=.5*(np.einsum('nai,na->ni',omega[i],ci)+np.einsum('nai,na->ni',omega[j],cj))
        C=Rotation.from_rotvec(v).as_matrix();v=-C.swapaxes(1,2)*self.edge[:,None,None]
        r=np.arange(3*len(i));d=(j[:,None]*3+np.arange(3)).ravel()
        M=sparse.csr_matrix((np.r_[v.ravel(),np.repeat(self.edge,3)],(np.r_[self.normals.ravel(),r],
                    np.r_[self.idx3.ravel(),d])),shape=(3*len(i),3*self.n))
        F=M[:,3:];T=splu((F.T@F).tocsc()).solve((-F.T@M[:,:3]).toarray())
        Q=np.vstack((np.eye(3),T)).reshape(-1,3,3).swapaxes(1,2)
        U,s,V=np.linalg.svd(Q);U[:,:,-1]*=np.linalg.det(U@V)[:,None];Q=U@V
        gap=Q[i]@C-Q[j]
        return Q,dict(frame_edge_max=float(np.linalg.norm(gap,axis=(1,2)).max()),raw_frame_smallest_singular=float(s.min()))
    def reconstruct(self,c,ell,seed,seed_weight):
        h=self.mean;b=h.form(c);Q,info=self.frames(b)
        i,j=self.i,self.j;X=self.a.Y[:,0]
        d=.5*np.einsum('nij,nj->ni',Q[i]+Q[j],self.dx)
        x=self.posfactor.solve(self.J.T@(self.edge[:,None]*d-self.root*X[0]))
        x=np.vstack((X[0],x));info['edge_position_rms']=float(np.sqrt(np.mean(np.sum(((x[j]-x[i])-d)**2,axis=1))))
        hnew=h.b0+b;N=np.einsum('nij,nj->ni',Q,h.n);T=self.E@Q.swapaxes(1,2)
        H=hnew[:,:,:,None]*N[:,None,None,:];H0=h.b0[:,:,:,None]*h.n[:,None,None,:]
        E=(T-self.E);H-=H0
        a=self.a;W=self.w;d0=1./a.D**2;d2=(ell*a.D)**2
        # Only a fixed-frame rigid choice is removed. The integrated source remains the same entire sphere.
        z0=a.delta(seed)[:,0];base=x-X;translation=W@(z0-base);base+=translation
        C0=self.x;C1=self.first;C2=self.second;key=(ell,seed_weight)
        if key not in self.cache:
            S=d0*(1+seed_weight)*(C0*W[:,None]).T@C0+np.einsum('nim,n,nik->mk',C1,W,C1,optimize=True)
            S+=d2*np.einsum('nijm,n,nijk->mk',C2,W,C2,optimize=True)
            self.cache[key]=cho_factor(S+1.e-8*np.eye(S.shape[0]))
        rhs=d0*C0.T@(W[:,None]*(base+seed_weight*z0))+np.einsum('nim,n,nid->md',C1,W,E,optimize=True)
        rhs+=d2*np.einsum('nijm,n,nijd->md',C2,W,H,optimize=True)
        q=self.M@cho_solve(self.cache[key],rhs)
        actual=a.Y+a.delta(q);bb,_=second_form(actual,h.sign,a.L)
        info.update(target_curvature_discrepancy=float(np.sqrt(np.einsum('nij,n,nij->',bb-hnew,W,bb-hnew))),
                    position_rms=float(np.sqrt(W@np.sum((actual[:,0]-x-translation)**2,axis=1))),
                    tangent_rms=float(np.sqrt(np.einsum('nid,n,nid->',a.L@actual[:,1:3]-T,W,a.L@actual[:,1:3]-T))))
        return q,info

