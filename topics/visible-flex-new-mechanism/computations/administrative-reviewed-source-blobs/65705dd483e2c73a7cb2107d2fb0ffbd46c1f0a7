"""Conjugated forced meridian equations on a non-even projective image of a quartic sphere."""
from fractions import Fraction
import numpy as np
from scipy.linalg import null_space
from scipy.special import eval_jacobi
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import (
    FixedInverse, first, meridian, targets, works)
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import parts
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi


def constants(t):
    t = Fraction(t)
    return 2*t/(1+t*t), (1-t*t)/(1+t*t)


def horizontal(field, z, p):
    s = np.sqrt(1-z*z)
    radial = np.zeros((len(z), len(p)))
    angular = radial.copy()
    for k, polys in field.items():
        if not k:
            radial += (s*polys[0](z))[:, None]
            continue
        high = s**(k+1)*polys[0](z)
        low = s**(k-1)*polys[1](z)
        radial += (high+low)[:, None]*np.cos(k*p)
        angular += (high-low)[:, None]*np.sin(k*p)
    return radial, angular


def pulled_derivatives(model, field, z, p):
    alpha, c = map(float, constants(model['projective_half_parameter']))
    j = (c/(1-alpha*z))[:, None]
    k = (alpha/(1-alpha*z))[:, None]
    _, S, _, _, radius, slope, _, A, _, _, _, _ = meridian(model, z)
    if field is None:
        R = (S**2*A)[:, None]*np.cos(3*p)
        T = -(S**2*A/3)[:, None]*np.sin(3*p)
        dz, dp = first(model,z,p)
    else:
        R, T = horizontal(field,z,p)
        dz, dp = parts(field,z,p,3)
    r = radius[:,None]
    az = np.stack((j*(dz[:,:,0]+k*R), j*(dz[:,:,1]+k*T),
                   dz[:,:,2]-k*r*dz[:,:,0]-(k*slope[:,None]+k*k*r)*R),axis=-1)
    ap = np.stack((j*dp[:,:,0], j*dp[:,:,1], dp[:,:,2]-k*r*(dp[:,:,0]+T)),axis=-1)
    return az, ap


class AllParities(FixedInverse):
    """The already used even frame and its opposite vertical/meridional parity share old labels."""
    def __init__(self, model, cfg):
        super().__init__(model,cfg)
        z,w = self.z, self.w
        s, _, _, _, radius, slope, *_ = meridian(model,z)
        self.odd = {}
        for k in range(24):
            exps = [k+1,k-1,k] if k else [1,0]
            cols, labels, gauge = [], [], []
            for j,e in enumerate(exps):
                vert = j == len(exps)-1
                a = max(0,e-1)
                for h in range(1-int(vert),cfg['degree']+1,2):
                    if k==0 and vert and h==0:
                        continue
                    f = eval_jacobi(h,a,a,z)
                    df = (h+2*a+1)/2*eval_jacobi(h-1,a+1,a+1,z) if h else 0.
                    v = s**e*f
                    dv = s**e*df-e*z*s**(e-2)*f if e else df+0.*z
                    if vert:
                        E, F, G = 2*dv,-k*v,0*v
                    else:
                        sign = 1-2*j if k else 0
                        E,F,G = 2*slope*dv, radius*sign*dv-slope*(k+sign)*v, 2*radius*(k*sign+1)*v
                    cols.append(np.r_[E/self.speed**2,np.sqrt(2)*F/(self.speed*radius),G/radius**2])
                    labels.append((j,h))
                    if k==1:
                        gauge.append(w@(v*[0.,2*z,-radius][j]))
            Z = null_space(np.array(gauge)[None,:]) if k==1 else np.eye(len(labels))
            mat = np.column_stack(cols)
            D = self.weights[:,None]*(mat@Z)
            norm = np.maximum(np.linalg.norm(D,axis=0),1e-15)
            U,sv,V = np.linalg.svd(D/norm,full_matrices=False)
            keep = sv>cfg['svd']*sv[0]
            inv=(Z@(V[keep].T/norm[:,None]))@(U[:,keep].T/sv[keep,None])
            self.odd[k] = inv,labels,exps,mat,int(keep.sum())

    def solve_both(self, rows, order):
        # Reflect within each of the two quadrature grids (Legendre and reversed cosines).
        n=len(self.z)//2
        reflected=np.r_[np.arange(n-1,-1,-1),np.arange(2*n-1,n-1,-1)]
        even=tuple((v+sg*v[reflected])/2 for v,sg in zip(rows,(1,-1,1)))
        odd=tuple(v-a for v,a in zip(rows,even))
        keep=self.blocks
        even_fields,ea=self.solve(even,order)
        try:
            self.blocks=self.odd
            odd_fields,oa=self.solve(odd,order)
        finally:
            self.blocks=keep
        fields={k:[Jacobi(e.alpha,e.coef+o.coef) for e,o in zip(fs,odd_fields[k])]
                for k,fs in even_fields.items()}
        return fields,dict(even=ea,odd=oa)

    def conjugate_series(self, model, P, top, keep_top=True):
        # The same old fixed inverse applies to every alpha, after dividing the new source by j^2.
        alpha,c=map(float,constants(model['projective_half_parameter']))
        z0,z1=self.z,self.check_z
        multipliers=[((1-alpha*z)/c)[:,None]**2 for z in (z0,z1)]
        fields,work,audit=[],{},{}
        at=[[pulled_derivatives(model,None,z,self.p)] for z in (z0,z1)]
        for n in range(2,top+1):
            forcing=[tuple(v*m for v in targets(e,self.p,P)) for e,m in zip(at,multipliers)]
            if n%2:
                work[n]=works(model,z1,self.check_w,self.p,forcing[1])
            if n==top and not keep_top:
                break
            field,audit[n]=self.solve_both(forcing[0],n)
            fields.append(field)
            for e,z in zip(at,(z0,z1)):
                e.append(pulled_derivatives(model,field,z,self.p))
        return fields,work,audit
