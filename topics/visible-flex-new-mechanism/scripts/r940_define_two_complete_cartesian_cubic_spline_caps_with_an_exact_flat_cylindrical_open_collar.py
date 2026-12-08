"""C2 Cartesian cap fields on two fixed disks with explicit flat cylindrical boundary data."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve


def basis_1d(x, cells):
    u = (x+1)*cells/2
    i = np.clip(np.floor(u).astype(int), 0, cells-1)
    t = u-i
    wt = np.stack([(1-t)**3, 4-6*t*t+3*t**3, 1+3*t+3*t*t-3*t**3, t**3],axis=1)/6
    dt = (cells/2)*np.stack([-3*(1-t)**2, -12*t+9*t*t, 3+6*t-9*t*t,3*t*t],axis=1)/6
    dd = (cells/2)**2*np.stack([1-t, -2+3*t,1-3*t,t],axis=1)
    return i[:,None]+np.arange(4)[None,:],(wt,dt,dd)


class CardinalDiskField:
    def __init__(self, cells, coefficients=None):
        self.cells = int(cells)
        self.side = self.cells+3
        self.coefficients = coefficients

    def rows(self, z, max_order=2):
        ix,x = basis_1d(z.real,self.cells)
        iz,y = basis_1d(z.imag,self.cells)
        col=(ix[:,:,None]*self.side+iz[:,None,:]).reshape(-1,16)
        powers=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        vals=[(x[a][:,:,None]*y[b][:,None,:]).reshape(-1,16)
              for a,b in powers if a+b<=max_order]
        return col,vals

    def evaluate(self, z):
        col,vals = self.rows(z)
        coeff = self.coefficients[col]
        return np.stack([np.einsum('ni,nij->nj',v,coeff) for v in vals],axis=1)

    def design(self, z):
        cols,values = self.rows(z,1)
        ptr=np.arange(0,cols.size+1,16)
        return [sparse.csr_matrix((val.ravel(),cols.ravel(),ptr),
                shape=(len(z),self.side**2)) for val in values]

    def difference(self):
        n=self.side
        full=np.arange(n*n).reshape(n,n)
        parts=[]
        for a,b,c in ((full[:-2,:],full[1:-1,:],full[2:,:]),
                      (full[:,:-2],full[:,1:-1],full[:,2:])):
            cols=np.stack([a.ravel(),b.ravel(),c.ravel()],axis=1)
            dat=np.tile([1.,-2.,1.],len(cols))
            parts.append(sparse.csr_matrix((dat,cols.ravel(),np.arange(0,len(dat)+1,3)),shape=(len(cols),n*n)))
        return sparse.vstack(parts,format='csr')

    def reflect_coefficients(self, horiz_signs):
        n=self.side
        initial=self.coefficients.reshape(n,n,3)
        out=initial+initial[::-1,:,:]*horiz_signs[0]+initial[:,::-1,:]*horiz_signs[1]+initial[::-1,::-1,:]*(horiz_signs[0]*horiz_signs[1])
        self.coefficients=(out/4).reshape(-1,3)


class ClosedDiskCarrier:
    """The same smooth north cap and its equatorial reflection, with true prescribed waist and flat seats."""
    def __init__(self, gamma, period, h, extension, transition, field):
        self.gamma=gamma
        self.period=period
        self.sigma=2*np.pi/period
        self.h=h
        self.extension=extension
        self.transition=transition
        self.field=field

    def collar(self, z):
        n=len(z)
        jet=np.zeros((n,6,3))
        mix=np.zeros((n,6));mix[:,0]=1.
        # The log and argument are evaluated only where the actual cylindrical function has nonzero weight.
        mask=abs(z)>np.exp(-self.sigma*(self.extension+self.transition))
        if not np.any(mask):return jet,mix
        v=z[mask]
        l=-np.log(abs(v))/self.sigma
        s=np.mod(np.angle(v),2*np.pi)/self.sigma
        g,gs,gss=self.gamma(s)
        Y=self.h+l
        inv=1/v
        dlog=np.column_stack((inv,1j*inv,-inv**2,-1j*inv**2,inv**2))
        sj=dlog.imag/self.sigma;yj=-dlog.real/self.sigma
        jet[mask,0]=g+Y[:,None]*np.array([0.,1.,0.])
        for j in range(2):
            jet[mask,1+j]=gs*sj[:,j,None]+yj[:,j,None]*np.array([0.,1.,0.])
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            jet[mask,3+k]=gss*(sj[:,a]*sj[:,b])[:,None]+gs*sj[:,2+k,None]+yj[:,k+2,None]*np.array([0.,1.,0.])
        u=np.clip((l-self.extension)/self.transition,0.,1.)
        H=u**3*(10-15*u+6*u*u)
        Hp=30*u*u*(1-u)**2/self.transition
        Hpp=60*u*(1-u)*(1-2*u)/self.transition**2
        mix[mask,0]=H
        for j in range(2):mix[mask,1+j]=Hp*yj[:,j]
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            mix[mask,3+k]=Hpp*yj[:,a]*yj[:,b]+Hp*yj[:,k+2]
        return jet,mix

    def evaluate(self, z, hemisphere=1):
        base,mix=self.collar(z)
        P=self.field.evaluate(z)-base
        out=base+mix[:,:1,None]*P
        for j in range(2):out[:,1+j]+=mix[:,1+j,None]*P[:,0]
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            out[:,3+k]+=mix[:,3+k,None]*P[:,0]+mix[:,1+a,None]*P[:,1+b]+mix[:,1+b,None]*P[:,1+a]
        out[:,:,1]*=hemisphere
        return out

    def affine_basis(self, z):
        # Raw coefficient columns are common to all XYZ components; the lower y column carries a minus.
        ids,values=self.field.rows(z)
        _,H=self.collar(z)
        v=np.stack(values,axis=1)
        out=H[:,:1,None]*v
        for j in range(2):out[:,1+j]+=H[:,1+j,None]*v[:,0]
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            out[:,3+k]+=H[:,3+k,None]*v[:,0]+H[:,1+a,None]*v[:,1+b]+H[:,1+b,None]*v[:,1+a]
        return ids,out

    def fit(self, z, target, node_area, derivative_length, fairness, reflection):
        # target stores actual world position and its two Cartesian disk derivatives.
        flat,mix=self.collar(z)
        E=self.field.design(z);n=self.field.side**2
        A0=E[0].multiply(mix[:,:1])
        A=[A0]
        rhs=[target[:,0]-(1-mix[:,:1])*flat[:,0]]
        for j in range(2):
            A.append(E[1+j].multiply(mix[:,:1])+E[0].multiply(mix[:,1+j,None]))
            rhs.append(target[:,1+j]-(1-mix[:,:1])*flat[:,1+j]+mix[:,1+j,None]*flat[:,0])
        G=sparse.csc_matrix((n,n));g=np.zeros((n,3))
        for j,(shape,f) in enumerate(zip(A,rhs)):
            weight=node_area*(1. if j==0 else derivative_length**2)
            G+=shape.T@shape.multiply(weight[:,None])
            g+=shape.T@(weight[:,None]*f)
        # Extension to the corner knots outside the physical disk is selected by a bending norm.
        # The diagonal floor only resolves uncoupled affine degrees of freedom of this finite fit.
        D=self.field.difference()
        G+=fairness*(self.field.cells/2)**2*(D.T@D)+1e-12*sparse.eye(n,format='csc')
        self.field.coefficients=spsolve(G.tocsc(),g)
        self.field.reflect_coefficients(reflection)
        return self.field.coefficients
