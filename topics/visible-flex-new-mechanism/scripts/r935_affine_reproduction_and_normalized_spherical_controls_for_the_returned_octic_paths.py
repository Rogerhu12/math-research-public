"""An affine-exact, normalized spherical polynomial fit to a complete returned Cartesian position."""
from math import comb
import numpy as np
from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import rows
from r935_paired_open_material_patches_from_a_single_rigidly_placed_reference_sphere import (
    spherical_six,field as donor_piece)
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import displacement


def bernstein(k,t):
    return np.array([comb(k,i)*t**i*(1-t)**(k-i) for i in range(k+1)])


def scalar_chart(c,axes,lam,degree):
    one=np.zeros(c.X.shape[:2]);one[:,0]=1.
    v=one[:,:,None]+lam*(spherical_six(c)@axes.T)
    h=v[:,0];u=v[:,1:3];D=degree
    if h.min()<=0:raise ValueError('nonpositive numerical kernel base')
    B=h**D;g=D*h**(D-1)
    ds=g[:,None,:]*u
    d2=g[:,None,:]*v[:,3:]+(D*(D-1)*h**(D-2))[:,None,:]*u[:,[0,0,1]]*u[:,[0,1,1]]
    total=B.sum(1);g0=B/total[:,None]
    sums=ds.sum(2);g1=(ds-g0[:,None,:]*sums[:,:,None])/total[:,None,None]
    g2=(d2-g0[:,None,:]*d2.sum(2)[:,:,None]
        -g1[:,[0,0,1]]*sums[:,[0,1,1],None]-g1[:,[0,1,1]]*sums[:,[0,0,1],None])/total[:,None,None]
    return np.concatenate((c.X,np.concatenate((g0[:,None,:],g1,g2),axis=1)),axis=2)


class AveragedPath:
    def __init__(self,side_charts,powers,oldfree,spec,patches,degree,lam,order):
        self.K=order;self.degree=degree;self.lam=lam;self.cache={}
        self.axes=[];self.seed=[];self.slope=[];self.affine_ranks=[]
        for side,c in enumerate(side_charts[:2]):
            c.patch_leg=side
            axes=c.labels/(1.+2.**-38)
            self.axes.append(axes)
            X=c.X[:,0];A=np.column_stack((X,np.ones(len(X))))
            qs=np.zeros((order+1,3+len(X),3));ranks=[]
            for i in range(1,order+1):
                t=i/order
                y=donor_piece(c,powers,oldfree,spec,t,None,None,patches).X[:,0]-X
                a,_,rank,_=np.linalg.lstsq(A,y,rcond=1.e-13)
                qs[i,:3]=a[:3]
                # Store the affine translation together with the per-site residual.
                qs[i,3:]=y-X@a[:3]
                ranks.append(int(rank))
            self.affine_ranks.append(ranks);self.seed.append(qs)
            self.slope.append(powers[1]+oldfree[side,1])
        self.seed=np.stack(self.seed)

    def design(self,c):
        key=id(c)
        if key not in self.cache:
            self.cache[key]=scalar_chart(c,self.axes[c.patch_leg],self.lam,self.degree)
        return self.cache[key]

    def piece(self,c,p,controls,keep,t,order,indices):
        side=c.patch_leg;P=self.design(c);weights=bernstein(self.K,t)
        q=np.tensordot(weights,controls[side],axes=(0,0))
        if keep:q-=weights[1]*controls[side,1]
        y=c.X+P@q
        if keep:y+=weights[1]/self.K*displacement(c,self.slope[side])
        z=State();z.X=y;z.L=c.L;z.labels=c.labels;z.weights=c.weights
        if order is not None:
            scale=0. if keep and order==1 else weights[order]
            m=scale*P[:,:,indices];empty=np.zeros_like(m)
            z.P=np.concatenate((m,empty) if side==0 else (empty,m),axis=2)
            z.V=np.zeros_like(c.V);z.dim=1+3*z.P.shape[2]
        return z


class State:
    def six(self,q):return self.X


def singular_rows(state,weight,limit):
    T=state.L@state.X[:,1:3];U,s,V=np.linalg.svd(T,full_matrices=False)
    loss=np.max(abs(np.log(np.maximum(s,1.e-12))),axis=1)
    ii=np.argsort(loss)[-min(limit,len(s)):]
    js=[];rs=[]
    for k in (0,1):
        us=U[ii,:,k];vs=V[ii,k,:];a=(us[:,None]@state.L[ii])[:,0]
        d=np.zeros((len(ii),6,3));d[:,1:3]=a[:,:,None]*vs[:,None,:]
        # Small singular directions retain leverage when the Gram derivative is nearly zero.
        w=weight/np.sqrt(len(ii))
        js.append(w*rows(state,ii,d));rs.append(w*(s[ii,k]-1.))
    J=np.vstack(js);r=np.concatenate(rs)
    return J.T@J,-J.T@r


def all_time_gram(path,c,q,keep,subdivisions):
    """Floating Bernstein enclosures in the native time continuum at these finite genuine labels."""
    K=path.K;side=c.patch_leg;P=path.design(c);T=[]
    for i,v in enumerate(q[side]):
        if keep and i==1:delta=displacement(c,path.slope[side])/K
        elif i==0:delta=np.zeros_like(c.X)
        else:delta=P@v
        T.append(c.L@(c.X[:,1:3]+delta[:,1:3]))
    polys=[]
    for k in range(2*K+1):
        v=sum(comb(K,i)*comb(K,k-i)/comb(2*K,k)*(T[i]@T[k-i].swapaxes(1,2))
              for i in range(max(0,k-K),min(k,K)+1))
        polys.append((v+v.swapaxes(1,2))/2)
    cells=[np.asarray(polys)]
    for _ in range(subdivisions):
        nxt=[]
        for a in cells:
            left=[a[0]];right=[a[-1]]
            while len(a)>1:
                a=(a[1:]+a[:-1])/2;left.append(a[0]);right.append(a[-1])
            nxt.extend((np.asarray(left),np.asarray(right[::-1])))
        cells=nxt
    lower=np.inf;upper=-np.inf;lo=None;hi=None
    for idx,k in enumerate(cells):
        e=np.linalg.eigvalsh(k)
        for sign in (0,1):
            a=e[...,sign];flat=np.argmin(a) if sign==0 else np.argmax(a)
            j,n=np.unravel_index(flat,a.shape);v=float(a[j,n])
            if sign==0 and v<lower:lower=v;lo=[idx,int(j),c.labels[n].tolist()]
            if sign==1 and v>upper:upper=v;hi=[idx,int(j),c.labels[n].tolist()]
    return dict(lower=lower,upper=upper,lower_at=lo,upper_at=hi,cells=len(cells),degree=2*K,
                exact_arithmetic=False,whole_material_sphere=False)
