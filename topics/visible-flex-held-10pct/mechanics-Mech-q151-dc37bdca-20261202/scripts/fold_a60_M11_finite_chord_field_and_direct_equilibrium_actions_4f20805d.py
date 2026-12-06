"""Finite free-chord fields in physical jets, with the eight original 60-degree controls."""
from copy import copy
import time

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import fold_a60_M11_original_chord_direct_work_at_its_measured_affine_fields_4f20805d as direct

require, radial = direct.require, direct.radial


def physical_rows(model, displacement):
    """Six pose moments of displacement and the two rotated material-ring harmonics."""
    x = np.asarray(displacement, dtype=np.longdouble)
    w = np.asarray(model.registration_weights, dtype=np.longdouble)
    rev = np.asarray(model.grid.yr[0], dtype=np.longdouble)
    rel = rev - (w[...,None]*rev).sum(axis=(0,1))
    translation = (w[...,None]*x).sum(axis=(0,1))
    rotation = (w[...,None]*np.cross(rel,x)).sum(axis=(0,1))
    u = model.grid.u
    er = np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    ring = (x[model.rings]*er[None,:,:]).sum(axis=-1)
    raw = np.array([2*np.mean(ring*f(2*u)) for f in (np.cos,np.sin)])
    angle = 2*np.deg2rad(60.)
    rotate = np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
    return np.asarray(np.r_[translation,rotation,rotate@raw],float)


class MaterialRelease:
    def __init__(self, a, setup, x, H, spec, data, first_action, d, order, identity):
        self.a, self.model, self.x, self.spec = a, setup[0], x, spec
        self.offset, self.A, L, self.D = setup[1:5]
        self.order, self.identity = order, identity
        self.source = data
        self.scale = data['relaxed_unit_coefficient']['six_jet_rms'][0]
        H = .5*(H+H.T)
        K = self.D.T@(H@self.D)
        self.factor = cho_factor(.5*(K+K.T),lower=True,check_finite=False)
        self.radial = L[:,0]-self.D@self.solve(self.D.T@(H@L[:,0]))
        self.d = d
        self.fixed = self.D@self.solve(self.D.T@first_action)
        require(radial.digest(self.radial)==data['original_section']['tangent_sha256'] and
                radial.digest(self.fixed)==data['original_section']['fixed_response'] and self.fixed[-1]==0.,
                'Different original section factorization or recovered chord action')
        rows = np.vstack((self.model.gauge,self.A))
        scales = np.linalg.norm(rows[:,:-1],axis=1)
        basis = rows[:,:-1]/scales[:,None]
        correction = self.raw_direction(self.model)[0]
        self.row_action = physical_rows(self.model,correction)
        coef = np.linalg.solve(basis@basis.T, self.row_action/scales)
        self.row_correction = np.r_[basis.T@coef,0.]
        self.native_phi = self.direction(self.model)[0]
        self.corrected_rows = physical_rows(self.model,self.native_phi)
        self.q = radial.SplitQuadrature(self.model,setup[-1][order],False)
        self.q.fold_output = a.out/'points'/('free_G'+str(order))
        self.q.fold_external, self.q.fold_coverage = {}, {}
        self.q.fold_skipped_indices, self.q.fold_cost_log = [], []
        self.q.fold_source_contract = dict(study=identity,state=spec['sha'],original_chord=radial.digest(d),
            fixed_response=radial.digest(self.fixed),normalizing_rms_mm=self.scale,
            physical_row_correction=radial.digest(self.row_correction))
        self.baseline_rows = physical_rows(self.model,self.model.basis.apply(x)[0])
        expected = np.r_[np.zeros(6),spec['C']-self.offset[0],-self.offset[1]]
        require(np.max(abs(self.baseline_rows-expected))<1e-8 and self.scale>0,
                'The actual pose or original two-ring amplitude differs at the retained source')

    def solve(self, v):
        return cho_solve(self.factor,v,check_finite=False)

    def raw_direction(self, model):
        raw = direct.rank.jets(model,self.d)[0]
        fixed = direct.rank.jets(model,self.fixed)[0]
        return np.subtract(raw,fixed,dtype=np.longdouble)/self.scale

    def direction(self, model):
        delta = self.raw_direction(model)
        delta -= model.basis.apply(self.row_correction)
        return np.asarray(delta,float)

    def check_control(self, base, z, C):
        # Evaluate the actual finite material displacement, including the huge original chord coefficient
        # through its separately assembled unit jets. No subtraction of large Cartesian coefficient vectors.
        displacement = np.asarray(self.model.basis.apply(base)[0],dtype=np.longdouble) + z*self.native_phi
        measured = physical_rows(self.model,displacement)
        measured[6:] += self.offset
        error = measured-np.r_[np.zeros(6),C,0.]
        require(np.isfinite(measured).all() and max(abs(error))<1e-8,'Finite release left its physical control')
        position=np.asarray(displacement+self.model.grid.y0[0],float)
        cov=np.einsum('ruc,rud,ru->cd',self.model.registration_template,position,self.model.registration_weights)
        registration_min=float(np.linalg.eigvalsh((cov+cov.T)*.5)[0])
        require(registration_min>0,'The finite physical field changed its proper registration branch')
        return dict(pose=measured[:6].tolist(),C_S_mm=measured[6:].tolist(),errors=error.tolist(),
                    registration_min_eigen_mm2=registration_min)

    def evaluate(self, label, base, z, C, h, w, wz, derivative_step=0.):
        controls = self.check_control(base,z,C)
        ratio = h/self.spec['h']
        require(h>0 and base[-1]==self.x[-1] and self.radial[-1]==0. and w[-1]==0.,
                'Different affine base or natural thickness')
        size = len(base)
        def guard():
            if time.monotonic()>=self.a.deadline:
                raise TimeoutError('Time budget ended during the finite material release')
        def update(acc,view,j0,side,index):
            phi = self.direction(view)
            dy = view.basis.apply(w)+wz*phi
            field = view.jets(base) + z*phi
            current = copy(view)
            current.basis = copy(view.basis)
            current.Cm = view.Cm*ratio
            current.Cb = view.Cb*ratio**3
            current.jets = lambda unused:field
            _,jac,e,k = current.forms_at(field)
            acc['energy'] += [current.s.invariant(e,current.Cm)[0].sum(),current.s.invariant(k,current.Cb)[0].sum()]
            acc['minarea'][0] = min(acc['minarea'][0],float(np.min(jac/j0)))
            acc['shape'] += [np.sum(view.s.weights*np.sum(phi[0]**2,axis=-1)),np.sum(view.s.weights)]
            def project(form):
                return np.r_[view.basis.adj(form),direct.contraction(form,phi)[0],direct.contraction(form,dy)[0]]
            current.basis.adj = project
            acc['g'] += current.energy_gradient(base)[1]
            # h affects only the membrane prefactor (linear) and bending prefactor (cubic).
            current.Cb = 0.
            current.basis.adj = lambda form: np.array([direct.contraction(form,dy)[0]])
            acc['membrane_force'] += current.energy_gradient(base)[1]
            current.Cb = view.Cb*ratio**3
            current.basis.adj = project
            current.basis.apply = lambda unused:phi
            acc['HZ'] += current.hessian_action(base)(base)
            current.basis.apply = lambda unused:dy
            acc['HW'] += current.hessian_action(base)(base)
            if derivative_step:
                for j,step in enumerate((-derivative_step,derivative_step,-.5*derivative_step,.5*derivative_step)):
                    variation = field+step*dy
                    current.jets=lambda unused:variation
                    current.basis.adj=lambda form:np.array([direct.contraction(form,dy)[0]])
                    acc['nearby_k'][j] += current.hessian_action(base)(base)[0]
        arrays = dict(g=np.zeros(size+2),HZ=np.zeros(size+2),HW=np.zeros(size+2),
                      energy=np.zeros(2),shape=np.zeros(2),minarea=np.full(1,np.inf),
                      membrane_force=np.zeros(1),nearby_k=np.zeros(4))
        # Include physical scalar controls as signed directions in the tile contract.
        scalars=np.asarray([z,C,h,wz,derivative_step],float)
        data,n = direct.tiles(self.q,label,base,(w,scalars),arrays,guard,update)
        require(n==self.source['original_source']['completed_blocks'] and data['minarea'][0]>0,
                'Incomplete source or collapsed material chart at the finite field')
        cov=self.q.fold_coverage[label]
        return data,dict(physical_rows=controls,source=cov,min_area_ratio=float(data['minarea'][0]),
                         h_mm=h,C_mm=C,field_base=radial.digest(base),normalized_chord=z,
                         actual_chord_coefficient=self.x[-1]+z/self.scale,
                         material_displacement_rms_from_chord_mm=abs(z)*float(np.sqrt(data['shape'][0]/data['shape'][1])),
                         membrane_J=float(data['energy'][0]/1000),bending_J=float(data['energy'][1]/1000),
                         energy_J=float(np.sum(data['energy'])/1000))
