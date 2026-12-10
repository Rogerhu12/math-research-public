"""Finite convex spectrum cuts for world controls with an exactly common quadratic Gram increment."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix

PACK=np.array([0,1,1,2])

def packed(a):
    return a[...,0,0],a[...,0,1],a[...,1,1]

def as_matrix(x):
    return x[...,PACK].reshape(*x.shape[:-1],2,2)

def whitening(H):
    return np.linalg.inv(np.linalg.cholesky(H))

def differential(T,B,L):
    U=L@T
    dU=np.einsum('pij,pjaw->piaw',L,B)
    m=np.einsum('piaw,pja->pijw',dU,U)
    m+=m.swapaxes(1,2).copy()
    return np.stack((m[:,0,0],m[:,0,1],m[:,1,1]),axis=1)

def direction_row(u):
    return np.array([u[0]**2,2*u[0]*u[1],u[1]**2])

class SectionAverage:
    """All time sections use precisely the same globally integrable world vector."""
    def __init__(self,metric,reference_cross,sup_weights,ids):
        self.L=whitening(metric)
        self.cross=reference_cross
        self.weights=np.asarray(sup_weights)
        self.variables=len(self.weights)
        self.sections=ids
        self.table=[]
        self.geometry=[]
        self.energy_rows=[]
        self.H0=np.zeros((self.variables,self.variables))
        self.gradient=np.zeros(self.variables)
        self.base_energy=0.
        self.I=np.array([1.,0.,1.])

    def add(self,T,B,mass):
        U=self.L@T
        value=np.stack(packed(U@U.swapaxes(-1,-2)),axis=1)-self.I
        d=differential(T,B,self.L)-self.cross
        self.table.append((value,d))
        w=np.array([1.,2.,1.])*mass[:,None]
        self.base_energy+=np.sum(w*value*value)
        self.gradient+=np.einsum('pk,pk,pkw->w',w,value,d,optimize=True)
        self.H0+=np.einsum('pk,pkw,pkv->wv',w,d,d,optimize=True)

    def add_upper(self,values,rows,absolute=None):
        if absolute is None: absolute=np.zeros_like(rows)
        self.geometry.append((np.asarray(values),np.asarray(rows),np.asarray(absolute)))

    def add_period(self,residual,J,weight):
        self.energy_rows.append((np.asarray(residual),np.asarray(J),weight))

    def price(self,c,quadratic=None):
        common=self.I+self.cross@c
        if quadratic is not None:
            common=common+quadratic
        inverse=whitening(as_matrix(common))
        peak=0.
        for base,d in self.table:
            M=inverse@as_matrix(base+d@c)@inverse.swapaxes(-1,-2)
            peak=max(peak,float(np.abs(np.linalg.eigvalsh(M)).max()))
        return peak

    def optimise(self,budget,control_limit=.32,rounds=12):
        n=self.variables
        peak=self.price(np.zeros(n))
        # Each signed physical coefficient is split into two nonnegative variables.
        # The sup row includes all controls simultaneously at both endpoints.
        rows=[np.r_[self.weights,self.weights,0.]];rhs=[budget]
        for b,J,pad in self.geometry:
            rows.extend(np.column_stack((J+pad,-J+pad,np.zeros(len(b)))))
            rhs.extend(b)
        rows=np.asarray(rows);rhs=np.asarray(rhs)
        g=self.gradient/max(self.base_energy,1e-7)
        for r,J,w in self.energy_rows:
            g+=w*(r@J)/max(float(r@r),1e-6)
        obj=np.r_[.04*g+1e-6,-.04*g+1e-6,1.]
        bounds=[(0,control_limit)]*(2*n)+[(0,peak)]
        init=np.zeros(n);history=[]
        for it in range(rounds):
            # A fixed epsilon makes both full Loewner cones affine after removing
            # the common PSD quadratic term. The last variable is a common slack
            # against the unperturbed mean Gram. At zero controls it equals peak.
            common_linear=self.cross@init
            cut=[]
            for st,(r,d) in enumerate(self.table):
                for sign in (-1.,1.):
                    A=sign*(r+d@init)-peak*common_linear
                    ev,U=np.linalg.eigh(as_matrix(A))
                    for p in np.argsort(ev[:,-1])[-3:]:
                        v=direction_row(U[p,:,-1]);dr=v@(sign*d[p]-peak*self.cross[p])
                        cut.append((float(ev[p,-1]),np.r_[dr,-dr,-1.],float(-sign*(v@r[p]))))
            height=max(z[0] for z in cut)
            selected=sorted(cut,key=lambda z:-z[0])[:64]
            rows=np.vstack((rows,np.stack([z[1] for z in selected])))
            rhs=np.r_[rhs,[z[2] for z in selected]]
            sol=linprog(obj,A_ub=csc_matrix(rows),b_ub=rhs,bounds=bounds,method='highs')
            if not sol.success:raise ArithmeticError(('common-sectional Gram cone',sol.message))
            cc=sol.x[:n]-sol.x[n:2*n]
            loss=float(self.base_energy+2*self.gradient@cc+cc@self.H0@cc)
            history.append(dict(step=it,largest_full_previous=height,linear_slack=float(sol.x[-1]),exact_unnormalized_tensor_loss=loss))
            delta=np.max(abs(cc-init));init=cc
            if delta<2e-8:break
        # Validate every working matrix at this coefficient vector. The price is
        # an upper bound using only the positive affine denominator, if available.
        try: affine=self.price(init)
        except np.linalg.LinAlgError: affine=None
        return init,dict(parent_peak=peak,affine_working_peak=affine,rounds=history,rows=len(rhs),variables=n)
