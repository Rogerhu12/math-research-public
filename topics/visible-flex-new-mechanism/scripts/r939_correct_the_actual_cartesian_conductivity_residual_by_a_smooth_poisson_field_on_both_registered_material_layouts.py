"""Solve a Cartesian Poisson correction for the realized metric conductivity on the free polar annulus.

All derivatives below use the same fixed parent material coordinates. The
source uses only the actual spatial first derivatives. A compact true hard
gate multiplies the finite C2 basis before assembling the weak equations.
"""

import numpy as np
from scipy.linalg import eigh

import r939_decompose_the_full_polar_strain_and_move_the_surface_by_a_smooth_normal_field_and_two_material_coordinates as shared


def modes(j,m):
    if j==2:return 2*np.arange(m+1),np.cos
    return np.arange(1,2*m+1,2),np.sin if j==1 else np.cos


def actual_gate(W,q,hard_end):
    return shared.patches.local.polar_gate(W,q,hard_end)


def table(B,q,a,f,w,gate):
    return shared.product(shared.tensor(B,q,a,f,w),gate[:,:,None])


def projection(sites,forms,clock,hard_end,knots,m=8):
    """Galerkin projection of delta X with <D delta X,A_g D test>=<DX,(A_I-A_g) D test>."""
    B=shared.basis(knots,5,3)
    definition=dict(poisson_knots=np.asarray(knots),poisson_harmonics=m)
    report=[];records={}
    for j in range(3):
        fre,wave=modes(j,m);nb=B.c.shape[1]*len(fre)
        matrix=np.zeros((nb,nb));rhs=np.zeros(nb);layout_terms=[]
        for st,form in zip(sites,forms):
            W,Q,A=st[:3];ids=form.ids;Mh=np.zeros_like(matrix);gh=np.zeros_like(rhs)
            area=0.;total=0.
            for subset in np.array_split(np.arange(len(ids)),max(1,(len(ids)+127)//128)):
                ix=ids[subset];X=W[:,ix];q=Q[0,ix];a=A[0,ix]
                P,lam,*_=clock.first(q)
                T,U=X[1],X[2]
                E=(T*T).sum(-1);F=(T*U).sum(-1);G=(U*U).sum(-1)
                det=np.linalg.norm(np.cross(T,U),axis=1)
                jac=Q[1,ix]*A[2,ix]-Q[2,ix]*A[1,ix]
                if min(jac.min(),det.min(),P.min(),lam.min())<=0:
                    raise ValueError('A material map or a physical tangent plane is singular')
                weight=form.mass[subset]*jac/len(forms)
                gate=actual_gate(X,q,hard_end)
                H=table(B,q,a,fre,wave,gate);Dq,Du=H[1:3]
                aq=P/lam;au=lam/P
                d0=(G/det-aq)*T[:,j]-F/det*U[:,j]
                d1=(E/det-au)*U[:,j]-F/det*T[:,j]
                Mh+=Dq.T@((weight*aq)[:,None]*Dq)+Du.T@((weight*au)[:,None]*Du)
                gh+=Dq.T@(weight*d0)+Du.T@(weight*d1)
                area+=float(weight.sum())
                total+=float(np.sum(weight*(d0*d0/aq+d1*d1/au)))
            matrix+=Mh;rhs+=gh;layout_terms.append((Mh,gh,area,total))
        scale=np.sqrt(np.maximum(np.diag(matrix),np.finfo(float).tiny))
        white=matrix/(scale[:,None]*scale[None,:])
        eigen,Q=eigh(white);keep=eigen>max(1.,eigen[-1])*1.e-10
        if not keep.any():raise ArithmeticError('The Poisson field has no active basis on the free ring')
        co=((Q[:,keep]/eigen[keep])@(Q[:,keep].T@(rhs/scale)))/scale
        definition['poisson_coeff_'+str(j)]=co
        report.append(dict(component=j,rank=int(keep.sum()),degrees=nb,
                           smallest_retained_eigen=float(eigen[keep].min()),largest_eigen=float(eigen[-1]),
                           residual=float(np.linalg.norm((matrix@co-rhs)/scale)),
                           held=[dict(parameter_area=ar,conductivity_dual_energy=t,
                                projected_energy=float(co@M@co),linear_pairing=float(co@g),
                                residual_energy=float(t-2*co@g+co@M@co)) for M,g,ar,t in layout_terms]))
        records['stiffness_'+str(j)]=matrix;records['weak_load_'+str(j)]=rhs
    return definition,report,records


class PoissonBank:
    """Nine independent physical fields sum to the complete Galerkin displacement at unit coefficients."""
    def __init__(self,W,q,a,hard_end,definition):
        self.W=W
        knots=definition['poisson_knots'];m=int(definition['poisson_harmonics'])
        B=shared.basis(knots,5,3);self.size=9
        self.fields=[[] for _ in range(3)]
        for start in range(0,len(q),260):
            ix=slice(start,start+260);gate=actual_gate(W[:,ix],q[ix],hard_end)
            for j in range(3):
                f,w=modes(j,m);H=table(B,q[ix],a[ix],f,w,gate)
                co=definition['poisson_coeff_'+str(j)].reshape(-1,len(f))
                partitions=np.array_split(np.arange(len(f)),3)
                grouped=np.stack([H.reshape(6,len(q[ix]),-1,len(f))[:,:,:,ks].reshape(6,len(q[ix]),-1)
                                  @co[:,ks].ravel() for ks in partitions],axis=2)
                self.fields[j].append(grouped)
        self.fields=np.stack([np.concatenate(v,axis=1) for v in self.fields],axis=2)

    def apply(self,c):
        return self.W+np.einsum('knjt,jt->knj',self.fields,np.asarray(c).reshape(3,3))

    def directions_at(self,ids):
        a=self.fields[:,ids];out=np.zeros((6,a.shape[1],3,self.size))
        for j in range(3):out[:,:,j,3*j:3*j+3]=a[:,:,j]
        return out
