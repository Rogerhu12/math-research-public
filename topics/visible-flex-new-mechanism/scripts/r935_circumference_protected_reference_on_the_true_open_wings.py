"""An angular mass chart at unchanged radial labels and one fixed material with a lower bound on circumference."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r933_positive_fourier_density_and_both_marginals import Field
from r933_two_positive_area_inverses_and_physical_pullback import Coordinates,periodic_inverse,fixed_tensor
from r935_two_true_hard_wings_and_one_calibrated_core_metric import World,source_descriptor
from r935_compact_angular_material_displacements_on_the_r937_core import controls
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import labels as original_labels

MATERIAL='R935-R937-identity-radius-and-frozen-reference-latitude-v1'


class AngularMass(Coordinates):
    def inverse(self,y,alpha):
        y,alpha=np.broadcast_arrays(np.asarray(y,float),np.asarray(alpha,float))
        shape=y.shape;t=y.ravel();alpha=alpha.ravel()
        if t.size==0 or not np.isfinite(t).all() or np.any((t<0)|(t>1)) or not np.isfinite(alpha).all():
            raise ValueError('invalid core label for the fixed chart')
        U=self.n;coeff=U.coefficients(t);nz=U.ks!=0;ik=1j*U.ks[nz]
        normalized=coeff[:,nz]/(ik[None,:]*coeff[:,U.m,None].real)
        def angular(v):
            return v+np.real(np.sum(normalized*np.expm1(v[:,None]*ik),axis=1))
        p=periodic_inverse(angular,alpha)
        edge=(t==0.)|(t==1.)
        # Both endpoint angular densities are constant and their first two radial derivatives are constant.
        p=np.where(edge,alpha,p)
        a,ay,ap,ayy,ayp,app=self.angle(t,p,True)
        if not np.isfinite(ap).all() or np.any(ap<=0):raise ArithmeticError('nonpositive inverse angular derivative')
        py=-ay/ap;pa=1./ap
        pyy=-(ayy+2*ayp*py+app*py*py)/ap
        pya=-(ayp+app*py)*pa/ap
        paa=-app*pa*pa/ap
        J=np.zeros((len(t),2,2));J[:,0,0]=1.;J[:,1,0]=py;J[:,1,1]=pa
        H=np.zeros((len(t),2,2,2));H[:,1,0,0]=pyy;H[:,1,0,1]=pya;H[:,1,1,0]=pya;H[:,1,1,1]=paa
        hard=np.r_[np.abs(J[edge]-np.eye(2)).ravel(),np.abs(H[edge]).ravel()]
        if not np.isfinite(a).all() or not np.isfinite(J).all() or not np.isfinite(H).all():
            raise ArithmeticError('nonfinite angular inverse or two-jet')
        J[edge]=np.eye(2);H[edge]=0.
        defect=U.value(t,p)*J[:,1,1]-U.row(t)
        return dict(x=t.reshape(shape),theta=p.reshape(shape),J=J.reshape(*shape,2,2),H=H.reshape(*shape,2,2,2),
                    hard_roundoff=float(hard.max()) if hard.size else 0.,angular_inverse_gap=float(np.max(abs(a-alpha))),
                    radial_inverse_gap=0.,finite_area_identity_debit=float(np.max(abs(defect))))


def protected_radius(measured,r):
    u=np.clip((measured-r)/r,0.,1.)
    s=u**3*(10.+u*(-15.+6.*u))
    return (1.-s)*(1.25*r)+s*measured


class CircumferenceWorld(World):
    def __init__(self,book,desc,frozen=None):
        super().__init__(book,desc,frozen)
        if desc.get('material_identity')!=MATERIAL or np.any(self.q) or np.any(self.area) or self.rule['winding']!=0:
            raise ValueError('the reference and unchanged base chart must be the specified zero-control physical input')
        if frozen is not None and self.desc!=frozen.desc:raise ValueError('different physical reference')
    def prepared(self):
        if self._chart is not None:return self._chart
        data=self.density_data();u=Field(data['cuts'],data['parts'])
        self._mass=Field(u.cuts,[p[:,u.m:u.m+1].copy() for p in u.parts])
        delta=float(self.rule['delta'])
        self._chart=AngularMass(u,u,lambda t,d:np.zeros_like(t),
            dict(nu_floor=delta,positive_n_floor=delta,radial_coordinate_is_identity=True,
                 directed_conversion_certified=False))
        return self._chart
    def reference(self,y):
        if self.frozen is not None:return self.frozen.reference(y)
        y=np.asarray(y,float);count=self.desc['circumference_nodes'];r=self.desc['minimum_radius']
        if y.ndim!=1 or not (count>=16 and 0<r<.39):raise ValueError('invalid reference query or fixed material rule')
        def read():
            p=2*np.pi*np.arange(count)/count
            raw=self.raw(y[:,None],p[None,:]);speed=np.linalg.norm(raw[...,2,:],axis=-1)
            if not np.isfinite(speed).all() or np.min(speed)<=0:raise ArithmeticError('singular reference parallel')
            n=self.prepared().n
            # A change of variables from registered alpha to the original theta gives the physical angular
            # mean of the mixed Gram. The quadrature in this definition is fixed at ALL levels.
            a,ay,ap,_,__,___=self.prepared().angle(y[:,None],p[None,:],True)
            raw_mixed=np.sum(raw[...,1,:]*raw[...,2,:],axis=-1)
            mixed=np.mean(raw_mixed-(ay/ap)*speed**2,axis=1)
            arc=np.mean(speed,axis=1);radius=protected_radius(arc,r)
            G=radius**2;m=n.row(y)
            if not np.isfinite(np.r_[arc,radius,mixed,m]).all() or np.any(m<=0) or np.any(radius<r):
                raise ArithmeticError('invalid fixed circumference or area density')
            return dict(G=G,F=mixed,m=m,M=fixed_tensor(G,mixed,m),raw_quadrature_radius=arc,
                        material_radius=radius,angles=p,weights=np.full(count,1./count),source_tag=self.tag())
        return self.book.unit('R935 actual circumference and angular mixed Gram in the new fixed metric',
                              [self.tag(),aid(y),count,r],read)


def fixed_pair(book,cfg):
    rule=cfg['base_rule'];labs=original_labels(0,1)
    desc=source_descriptor(labs,np.zeros(len(labs)),np.zeros(len(controls(rule))),rule)
    desc.update(material_identity=MATERIAL,circumference_nodes=cfg['circumference_nodes'],
                minimum_radius=cfg['minimum_radius'],radial_chart='x=y',mixed_rule='fixed-raw-angle-change-of-variables')
    F=CircumferenceWorld(book,desc);F.prepared()
    return CircumferenceWorld(book,desc,F),F
