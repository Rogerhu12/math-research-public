"""R898. Append the exact six observed-metric minor rows to the verified original physical model."""
import numpy as np

from r860_marked_shell_and_world_constraints import TAU
from r860_full_cartesian_trial_and_material_forms import forms
from r860_all_physical_gram_curvature_and_geometry_columns import positive,dp
from r851_native_paid_book import aid


def quadrature(t,n):
    t=np.asarray(t,dtype=float)
    delta=np.diff(t)
    if len(t)<2 or n<1 or not np.all(delta>0):
        raise ValueError('invalid material quadrature')
    return np.sqrt(np.r_[delta[0],delta[1:]+delta[:-1],delta[-1]]/(2*n))[:,None,None]


class Center:
    """One paid grid, its actual complete baseline observation, and its weighted old row order."""
    def __init__(self,t,phi,field,observed):
        self.t=np.asarray(t,dtype=float);self.phi=np.asarray(phi,dtype=float)
        if (observed['selected']['t_pin']!=aid(self.t) or observed['selected']['phi_pin']!=aid(self.phi)
            or field['chart']!=observed['branch']):
            raise ValueError('different material labels, source branch or selector')
        F=field['physical'];m,D=field['m'],field['D']
        if F.shape!=(7,len(t),len(phi),3) or m.shape!=D.shape or m.shape!=(len(t),):
            raise ValueError('incomplete seven-jet point or target')
        f=forms(F,m,D,TAU);self.w=quadrature(t,len(phi))
        self.h=np.asarray(f['h'],np.longdouble)
        self.x=-np.asarray(f['signed_form_minors'],np.longdouble)
        # The positive determinant is also |F_t x F_phi|^2/(mD)^2. Re-read
        # this value directly to avoid catastrophic cancellation at a tilted basis.
        a,b=np.asarray(F[1],np.longdouble),np.asarray(F[2],np.longdouble)
        scale=np.asarray(m,np.longdouble)*np.asarray(D,np.longdouble)
        normal=np.cross(a,b)/scale[:,None,None]
        det=np.sum(normal*normal,axis=-1)
        self.b=np.stack((self.h[...,0],self.h[...,2],det),axis=-1)
        if np.any(self.b<=0) or not np.all(np.isfinite(self.b)):
            raise ValueError('nonpositive observed first form')
        self.base_rows=np.asarray(observed['rows'])
        self.block=self.h.size
        gram=(self.w*f['gram']).ravel()
        minor=(self.w*positive(-f['signed_form_minors'])).ravel()
        if not np.array_equal(self.base_rows[:3*self.block],np.r_[gram,minor]):
            raise ValueError('paid complete Gram/minor rows differ at this center')
        self.coeff=np.zeros_like(self.x);self.dbcoeff=np.zeros_like(self.x)
        bp=np.broadcast_to(self.b,self.x.shape);bad=self.x>0
        x=self.x[bad];d=bp[bad];y=x/d
        self.coeff[bad]=((2*d+x)/d)*((1+x)/(d+x))**2/(2+x)
        self.dbcoeff[bad]=-dp(y)*y/d
        self.rows=np.asarray(self.w*positive(np.maximum(self.x,0)/self.b),float).ravel()
        shape=np.maximum(-f['klo'],f['khi'])
        trace=self.h[...,0]+self.h[...,2]
        largest=(trace+np.hypot(self.h[...,0]-self.h[...,2],2*self.h[...,1]))/2
        self.peaks=[]
        for flat in np.argsort(shape.ravel(),kind='stable')[-4:][::-1]:
            i,j=np.unravel_index(flat,shape.shape)
            self.peaks.append(dict(t=float(self.t[i]),phi=float(self.phi[j]),at=[int(i),int(j)],
                principal=[float(f['klo'][i,j]),float(f['khi'][i,j])],
                first_form=[float(z) for z in self.h[i,j]],h_eigenvalues=[float(det[i,j]/largest[i,j]),float(largest[i,j])],
                minors=(-self.x[:,i,j]).astype(float).tolist(),
                normalized_minors=(-self.x[:,i,j]/self.b[i,j]).astype(float).tolist(),
                old_rows=np.reshape(minor,self.x.shape)[:,i,j].tolist(),
                added_rows=self.rows.reshape(self.x.shape)[:,i,j].tolist()))
        if not np.all(np.isfinite(self.rows)) or not np.all(np.isfinite(self.coeff)) or not np.all(np.isfinite(self.dbcoeff)):
            raise ArithmeticError('finite material normalization overflow')

    def column(self,original):
        original=np.asarray(original)
        if original.ndim!=1 or original.shape!=self.base_rows.shape:
            raise ValueError('different complete original column')
        gram=np.asarray(original[:self.block].reshape(self.h.shape),np.longdouble)
        older=np.asarray(original[self.block:3*self.block].reshape(self.x.shape),np.longdouble)
        h=self.h
        wdb=np.stack((gram[...,0],gram[...,2],h[...,2]*gram[...,0]+h[...,0]*gram[...,2]
                      -np.sqrt(np.longdouble(2))*h[...,1]*gram[...,1]),axis=-1)
        y=np.asarray(self.coeff*older+self.dbcoeff*wdb,float).ravel()
        if not np.all(np.isfinite(y)):raise ArithmeticError('nonfinite transformed physical column')
        return y


def independent_rows(t,phi,field):
    """Directly reconstruct both signed physical matrices on each independent real endpoint."""
    F=np.asarray(field['physical'],np.longdouble)
    m=np.asarray(field['m'],np.longdouble)[:,None];D=np.asarray(field['D'],np.longdouble)[:,None]
    if F.shape!=(7,len(t),len(phi),3) or m.shape!=D.shape or m.shape!=(len(t),1):
        raise ValueError('incomplete signed physical endpoint')
    h1=F[1]/m[...,None];h2=F[2]/D[...,None];cross=np.cross(h1,h2)
    norm2=np.sum(cross*cross,axis=-1)
    if np.any(norm2<=0):raise ValueError('singular real signed field')
    N=cross/np.sqrt(norm2)[...,None]
    def dot(x,y):return np.sum(x*y,axis=-1)
    e,f,g=dot(h1,h1),dot(h1,h2),dot(h2,h2)
    l,n12,n22=dot(N,F[3])/(m*m),dot(N,F[4])/(m*D),dot(N,F[5])/(D*D)
    rows=[]
    for sign in (-1,1):
        a=e+sign*TAU*l;b=f+sign*TAU*n12;c=g+sign*TAU*n22
        # x^2/(1+x) on positive violations, evaluated independently of Center's coefficients.
        x=np.maximum(0,-np.stack((a/e,c/g,(a*c-b*b)/norm2),axis=-1))
        rows.append((quadrature(t,len(phi))*(x*x/(1+x))).ravel())
    result=np.concatenate(rows)
    if not np.all(np.isfinite(result)):raise ArithmeticError('nonfinite complete signed endpoint')
    return result
