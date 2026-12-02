"""Physical fifth cofactor work with two real secondary spectral poles removed.

The metric uses the received sigma.  The odd bordered solve and all spatial
derivatives use SpectralGrid.  The product objective is continuous through
the two selected secondary zeros; it is not an interval certificate.
"""
import numpy as np
from scipy.fft import dct, dst
from scipy.linalg import lu_factor, lu_solve

from r935_spectral_half_line_and_consistent_polar_work import SpectralWorks


class SpectralFifth(SpectralWorks):
    def __init__(self, grid, angles, modes, indices, sigma):
        self.indices = dict(zip(modes, indices, strict=True))
        super().__init__(grid, angles, modes, indices, sigma)

    def data(self, extra):
        rec = super().data(extra)
        value = lambda y: float(np.sqrt(2/self.g.n)*np.sum(dct(y, type=4, norm="ortho")))
        ratio = value(self.y[13])/value(self.y[3])
        for root in rec["roots"]:
            root["spectral_equatorial_ratio"] = root["x"]*ratio
        rec["equatorial_13_over_3"] = ratio
        return rec

    def radial(self, a, parity):
        frequency = self.g.frequency.reshape((-1,)+(1,)*(a.ndim-1))
        if parity == 1:
            return -dst(frequency*dct(a,type=4,axis=0,norm="ortho"),
                        type=4,axis=0,norm="ortho")
        return dct(frequency*dst(a,type=4,axis=0,norm="ortho"),
                   type=4,axis=0,norm="ortho")

    @staticmethod
    def angle(a):
        h = np.fft.rfft(a,axis=1)
        k = np.arange(h.shape[1],dtype=float)
        if a.shape[1] % 2 == 0:
            k[-1] = 0
        return np.fft.irfft(h*(1j*k[None,:,None]),n=a.shape[1],axis=1)

    def fields(self, der):
        x,p = der
        xx = np.stack([self.radial(x[:,:,k],-1 if k<2 else 1) for k in range(3)],axis=-1)
        return [x,p,xx,self.angle(x),self.angle(p)]

    def reference_fields(self, P):
        g = self.g
        rxx = g.rho*(g.potential-2*g.l*g.z+2*g.z*g.z-1)
        zero = np.zeros((g.n,len(self.p)))
        def xyz(a,b,c):
            return np.stack((a,b,c),axis=-1)/np.sqrt(P)
        xx = xyz(g.rhox[:,None]*self.cp,g.rhox[:,None]*self.sp,
                 np.broadcast_to(g.u[:,None]**2,zero.shape))
        pp = xyz(-g.rho[:,None]*self.sp,g.rho[:,None]*self.cp,zero)
        xxx = xyz(rxx[:,None]*self.cp,rxx[:,None]*self.sp,
                  np.broadcast_to((-2*g.z*g.u**2)[:,None],zero.shape))
        xxp = xyz(-g.rhox[:,None]*self.sp,g.rhox[:,None]*self.cp,zero)
        xpp = xyz(-g.rho[:,None]*self.cp,-g.rho[:,None]*self.sp,zero)
        return [xx,pp,xxx,xxp,xpp]

    def response(self, T):
        g = self.g
        total = np.zeros_like(self.first[3])
        units,reports = {},{}
        for j in range(1,44,2):
            E,J,G = self.h(T,j)
            rhs = (j*(E+(g.potential-1)*G)/2+self.der(J,-1)+2*g.z*J)/(g.V*g.u**2)
            if j in self.indices:
                lam = g.mode(j,self.indices[j])[0]
                y = self.y[j]*np.sqrt(g.dx)
                projection = float(y@rhs)
                H = g.matrix(j)
                factor = lu_factor(H+(1-lam)*np.outer(y,y),check_finite=False)
                beta = lu_solve(factor,rhs-projection*y,check_finite=False)
                beta -= y*(y@beta)
                physical_projection = projection*np.sqrt(g.dx)
                reports[str(j)] = dict(eigenvalue=lam,rhs_projection=physical_projection,
                    ibp_projection=self.pair(T,j),
                    discrepancy=physical_projection-self.pair(T,j),
                    border_orthogonality=float(y@beta),
                    linear_residual=float(np.linalg.norm(H@beta+projection*y-rhs,np.inf)/
                                          max(1.,np.linalg.norm(rhs,np.inf))))
                ub = g.u*self.y[j]
                ua = -j*ub
                uc = (g.rho*self.der(ub,1)-g.rhox*(j*ua+ub))/(j*g.u**2)
                units[j] = self.wave(j,(ua,ub,uc))
            else:
                beta = g.solve_regular(j,rhs)
            b = g.u*beta
            a = -G/(2*g.rho)-j*b
            c = (g.rho*self.der(b,1)-g.rhox*(j*a+b)+J)/(j*g.u**2)
            total += self.wave(j,(a,b,c))
        return total,units,reports

    @staticmethod
    def dot(a,b):
        return np.einsum("ijq,ijq->ij",a,b)

    @staticmethod
    def contract(a,b):
        return a[0]*b[0]-2*a[1]*b[1]+a[2]*b[2]

    def cofactor(self, V, W, P):
        A=[self.reference_fields(P),self.fields(V*np.sqrt(P)),self.fields(W*np.sqrt(P))]
        N=[sum(np.cross(A[i][0],A[k-i][1]) for i in range(k+1)) for k in range(3)]
        delta=[sum(self.dot(N[i],N[k-i]) for i in range(k+1)) for k in range(3)]
        C=[]
        for k in range(3):
            raw=[sum(self.dot(N[i],A[k-i][j]) for i in range(k+1)) for j in (4,3,2)]
            C.append([(raw[h]-sum(delta[i]*C[k-i][h] for i in range(1,k+1)))/delta[0]
                      for h in range(3)])
        return C,dict(delta1_relative=float(np.max(np.abs(delta[1]/delta[0]))),
                      delta2_relative=float(np.max(np.abs(delta[2]/delta[0]))))

    def value(self, x, q, extra):
        sigma=float(self.sigma)
        P=np.array([sigma+q,sigma-q,1.])
        if np.min(P)<=0:
            raise ValueError("the actual physical tensor is not positive")
        V=self.first[3]+x*self.first[13]
        W=self.second(self.strain(V,V,P,True))
        U,units,reports=self.response(self.strain(V,W,P))
        C,defect=self.cofactor(V,W,P)
        measure=4*np.pi*self.g.dx/len(self.p)
        QW=self.strain(W,W,P,True)
        def density(Z,include_quadratic):
            B=self.strain(V,Z,P)
            if include_quadratic:
                B=[a+b for a,b in zip(B,QW,strict=True)]
            return 2*self.contract(C[2],B)+self.contract(C[1],self.strain(W,Z,P))
        base=density(U,True)
        regular=float(measure*np.sum(base))
        residues={}
        for j in extra:
            dj=density(units[j],False)
            a=reports[str(j)]["rhs_projection"]
            unit=float(measure*np.sum(dj))
            residues[str(j)]=dict(projection=a,unit_work=unit,residue=a*unit,
                residue_square_ratio=(a*unit/((j*j-1)*a*a) if a else None))
        k,l=extra
        lamk,laml=(reports[str(j)]["eigenvalue"] for j in extra)
        rk,rl=(residues[str(j)]["residue"] for j in extra)
        H=lamk*laml*regular+laml*rk+lamk*rl
        full=None if min(abs(lamk),abs(laml))<1.e-8 else regular+rk/lamk+rl/laml
        return dict(x=float(x),q=float(q),regular=regular,
            regular_absolute=float(measure*np.sum(np.abs(base))),
            last_four_rows_regular=float(measure*np.sum(base[-4:])),
            residues=residues,projections=reports,product_objective=H,
            restored_full_work=full,low_order_metric=defect,
            axis_geometry=self.radius_check(q))
