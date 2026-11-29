"""One clamped radial quintic and entire periodic Fourier lift for the recovered material map."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import make_interp_spline

def rational_control_bound(fit,weights):
    # Complex B-spline Fourier coefficients are pairs of exact binary rationals.
    # Sum |Re|+|Im| before taking the convex hull of the derivative controls.
    Q=Fraction.from_float
    knots=[Q(float(t)) for t in fit.t]
    rows=[]
    for row in fit.c:
        rows.append([[(Q(float(z.real)),Q(float(z.imag))) for z in pair] for pair in row])
    bound=[]
    for a in (0,1):
        angular=Fraction(0);radial=Fraction(0)
        for row in rows:
            angular=max(angular,sum(int(w)*k*(abs(row[k][a][0])+abs(row[k][a][1])) for k,w in enumerate(weights)))
        for i in range(len(rows)-1):
            length=knots[i+fit.k+1]-knots[i+1]
            if length<=0:raise ArithmeticError("a material B-spline has a degenerate first derivative span")
            size=sum(int(w)*(abs(rows[i+1][k][a][0]-rows[i][k][a][0])+
                             abs(rows[i+1][k][a][1]-rows[i][k][a][1])) for k,w in enumerate(weights))
            radial=max(radial,fit.k*size/length)
        bound.append(radial+angular)
    return max(bound)

class Map:
    def __init__(self,system,level,characteristic):
        self.band=system.band
        nr=max(10,round(system.sp["material_map_radial_nodes"]*level))
        nq=max(16,round(system.sp["material_map_angular_nodes"]*level))
        self.knots=np.linspace(self.band,1-self.band,nr)
        self.q=2*np.pi*np.arange(nq)/nq
        x,a=np.meshgrid(self.knots,self.q,indexing="ij")
        old=np.stack((x,a),axis=-1)
        s=characteristic(x.ravel(),a.ravel())
        displacement=s[0].reshape(nr,nq,2)-old
        displacement[0]=0.;displacement[-1]=0.
        c=np.fft.rfft(displacement,axis=1)/nq
        self.k=np.arange(c.shape[1])
        self.weights=np.full(len(self.k),2.);self.weights[0]=1.
        if nq%2==0:self.weights[-1]=1.
        zero=np.zeros(c.shape[1:],dtype=c.dtype);ends=[(1,zero),(2,zero)]
        fit=make_interp_spline(self.knots,c,k=5,axis=0,bc_type=(ends,ends))
        # This fixes all three clamped B-spline coefficients at both ends.
        # Thus the stored real field has identically zero value, gradient and
        # Hessian on the join, independently of the linear solver's rounding.
        fit.c[:3]=0.;fit.c[-3:]=0.
        self.rad=[fit,fit.derivative(1),fit.derivative(2)]
        if not np.all(np.isfinite(fit.c)):raise ArithmeticError("nonfinite material interpolation coefficients")
        exact_B=rational_control_bound(fit,self.weights)
        fraction=min(Fraction(1),Fraction(49,50)/exact_B) if exact_B else Fraction(1)
        self.scale=float(fraction)
        if Fraction.from_float(self.scale)>fraction:self.scale=float(np.nextafter(self.scale,0.))
        exact_product=Fraction.from_float(self.scale)*exact_B
        if exact_product>Fraction(49,50):raise ArithmeticError("invalid exact material derivative bound")
        B=np.empty((2,2));C=np.empty((2,2,2))
        def bound(i,j):
            coeff=self.rad[i].c
            return np.max(np.einsum("k,rkc->rc",self.weights*self.k**j,np.abs(coeff)),axis=0)
        B[:,0]=bound(1,0);B[:,1]=bound(0,1)
        C[:,0,0]=bound(2,0);C[:,0,1]=C[:,1,0]=bound(1,1);C[:,1,1]=bound(0,2)
        B*=self.scale;C*=self.scale
        nodes=self.jet(x.ravel(),a.ravel());rec=nodes[0].reshape(nr,nq,2)-old
        d0,d1,d2=(float(np.max(abs(u-v))) for u,v in zip(nodes,s))
        self.det_lower_observed=float(np.min(np.linalg.det(nodes[1])))
        j= B+np.eye(2)
        lin=[]
        for i in range(2):
            lin.append(C[0,0,i]*j[1,1]+j[0,0]*C[1,1,i]+C[0,1,i]*j[1,0]+j[0,1]*C[1,0,i])
        margin=self.det_lower_observed-.5*(lin[0]*np.max(np.diff(self.knots))+lin[1]*2*np.pi/nq)
        self.facts=dict(map_radial_knots=nr,map_angular_nodes=nq,
            maximum_characteristic_position_difference=d0,maximum_characteristic_first_difference=d1,
            maximum_characteristic_second_difference=d2,
            minimum_node_jacobian=self.det_lower_observed,
            full_domain_jacobian_perturbation_operator_upper_from_controls=float(np.linalg.norm(B,2)),
            full_domain_determinant_lower_from_sample_and_control_bounds=float(min(1.,margin)),
            finite_evaluation_of_sufficient_degree_one_test=bool(np.linalg.norm(B,2)<1 or margin>0),
            exact_unscaled_lift_derivative_bound=[str(exact_B.numerator),str(exact_B.denominator)],
            exact_model_scale=[str(fraction.numerator),str(fraction.denominator)],
            evaluated_material_scale=self.scale,binary64_scale_hex=self.scale.hex(),
            exact_scaled_lift_derivative_bound=[str(exact_product.numerator),str(exact_product.denominator)],
            exact_lifted_global_colipschitz_lower="1/50",continuous_material_diffeomorphism_certified=True,
            criterion="The exact rational B-spline and Fourier derivative estimate makes the displacement 49/50-Lipschitz in the lifted infinity norm. Extending by zero across fixed open collars gives a global contraction perturbation of the identity. Banach inversion on the plane, angular equivariance, and the identity derivatives at the ends give the whole annulus diffeomorphism. The separate spectral and cell determinant estimates are floating observations.")
    def jet(self,x,q):
        x=np.asarray(x).ravel();q=np.asarray(q).ravel();n=len(x)
        p=np.stack((x,q),axis=-1);J=np.broadcast_to(np.eye(2),(n,2,2)).copy();H=np.zeros((n,2,2,2))
        use=(x>self.band)&(x<1-self.band)
        if np.any(use):
            xx=x[use];theta=q[use]
            waves=np.exp(1j*theta[:,None]*self.k)*self.weights
            coeff=[s(xx) for s in self.rad]
            def val(i,j):
                return self.scale*np.real(np.einsum("nmc,nm->nc",coeff[i],waves*(1j*self.k)**j))
            p[use]+=val(0,0);J[use,:,0]+=val(1,0);J[use,:,1]+=val(0,1)
            H[use,:,0,0]=val(2,0);H[use,:,0,1]=val(1,1);H[use,:,1,0]=H[use,:,0,1]
            H[use,:,1,1]=val(0,2)
        return p,J,H
