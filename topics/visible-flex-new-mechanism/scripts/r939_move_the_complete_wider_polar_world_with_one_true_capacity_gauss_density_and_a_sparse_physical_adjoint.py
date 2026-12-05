"""Move a retained whole sphere by a one-capacity Gauss-density shape residual.
The existing Q1 fields are restored, and each new functional uses one sparse
Dirichlet adjoint. Every measured field and derivative is retained. Finite Q1
and quadrature reads do not assert an exact common metric or continuous reach.
"""
import gc,json,sys,time
from pathlib import Path
import numpy as np
import r939_control_actual_principal_bends_and_boundary_obstructions_with_complete_first_and_second_jet_world_steps as base
import r938_measure_the_signed_gauss_area_in_intrinsic_capacity_coordinates_and_differentiate_its_complete_shape_and_trial_fields as signed
import r938_measure_the_entire_intrinsic_metric_defect_from_one_capacity_potential_and_project_the_signed_gauss_density_onto_radial_functions as metric

OUT=None
CURRENT=None
EXT=dict(status='preparing_new_one_capacity_physical_world',measurements=[],derivatives=[],
         old_capacity_trial_solves_repeated=0,finite_trial_and_quadrature_only=True)
ORIGINAL_CENTRES=base.add_targeted_centres
ORIGINAL_TRIAL_SAVE=base.save_trial_coefficients
ORIGINAL_COMPLETE_SAVE=base.save_complete

def prepare(form,c):
    data=getattr(form,'_one_capacity_physical_data',None)
    if data is None:
        sol=dict(capacity_trial=form.capacity_trial,gradient_high=form.primal_grad,
            measure=form.mass,inverse=form.inv,tangent=form.P,high=form.upper)
        geo=signed.geometry(form.W,form.weights)
        read,d=metric.measure(sol,geo,degree=c['gauss_radial_degree'])
        data=dict(sol=sol,geo=geo,read=read,data=d,gradient=None,record=None)
        form._one_capacity_physical_data=data
    return data

def add_gauss_centres(forms,nodes,pressure,c,seed,out):
    centres,normals,radii,read=ORIGINAL_CENTRES(forms,nodes,pressure,c,seed,out)
    orders=list(c['ambient_patch_orders']);tangents=np.asarray(c['ambient_patch_tangents'])
    newC=[];newN=[];newR=[];newT=[];newO=[];details=[]
    dummy=base.AmbientBasis(np.empty((0,3)),np.empty(0),c,seed.height)
    for layout,form in enumerate(forms):
        data=prepare(form,c);geo=data['geo'];d=data['data'];W=form.W
        free=base.mask_six(W,dummy)[0]>c['load_free_threshold']
        N=geo['normal']
        kvalues,principal,unused2=base.actual_principal_directions(W,N)
        densities=abs(d['delta'])*np.sqrt(d['b'])*np.max(abs(kvalues),axis=1)
        ec,en,er=base.choose_centers(W,N,densities[None,:],form.mass,free,
            c['gauss_centres_per_layout'],c['gauss_patch_radii'],np.eye(3)[None],blocked=centres)
        ids=np.array([int(np.argmin(np.sum((W[0]-point)**2,axis=1))) for point in ec],dtype=int)
        selected=np.cross(N[ids],principal[ids])
        for point,normal,radius,tangent in zip(ec,en,er,selected):
            for order in (0,2):
                newC.append(point);newN.append(normal);newR.append(radius)
                newT.append(tangent if order else np.zeros(3));newO.append(order)
        total=float(np.dot(form.mass*d['b'],d['delta']**2))
        freepart=float(np.dot((form.mass*d['b'])[free],d['delta'][free]**2))
        p=out/('one-capacity-selected-sites-'+str(layout)+'.npz')
        np.savez_compressed(p,source_indices=ids,centres=ec,normals=en,radii=er,
            gauss_sensitive_principal_tangents=selected,free=free,weighted_density=densities,quadrature_q=form.qg,quadrature_u=form.ug)
        details.append(dict(layout=layout,centres=len(ec),read=dict(data['read']),
            free_squared_residual_fraction=freepart/max(total,1e-300),definition=base.info(p)))
    if newC:
        nc=np.asarray(newC);nn=np.asarray(newN);nr=np.asarray(newR);nt=np.asarray(newT)
        local=dict(c,ambient_patch_orders=newO,ambient_patch_tangents=nt.tolist())
        identities=base.polynomial_centre_identities(nc,nr,nt,newO,nn,local,seed.height)
        for item in identities.values():
            for name,value in item.items():
                if name!='count' and value>c['polynomial_centre_tolerance']:
                    raise ArithmeticError('A new Gauss-density centre jet identity failed: '+name)
        centres=np.vstack((centres,nc));normals=np.vstack((normals,nn));radii=np.r_[radii,nr]
        tangents=np.vstack((tangents,nt));orders+=newO
    else:identities={}
    c['ambient_patch_orders']=orders;c['ambient_patch_tangents']=tangents.tolist()
    p=out/'one-capacity-complete-combined-basis.npz'
    np.savez_compressed(p,centres=centres,normals=normals,radii=radii,tangents=tangents,orders=np.array(orders))
    read.update(gauss_density_sites=details,new_gauss_columns=len(newO),
        total_actual_normal_directions=len(centres),combined_basis=base.info(p),gauss_centre_jet_identities=identities)
    EXT['basis']=read
    return centres,normals,radii,read

class OneCapacityWorld(base.JointJetGuardedWorld):
    def __init__(self,*args,**kwargs):
        global CURRENT
        super().__init__(*args,**kwargs)
        self.gauss_normalizers=[None]*len(self.quads);self.gauss_serial=0
        self.initial_gauss=None;self.fd_fields={};CURRENT=self
    def measure(self,form,index):
        data=prepare(form,self.c)
        if data['record'] is None:
            d=data['data'];serial=self.gauss_serial;self.gauss_serial+=1
            root=float(np.sqrt(max(0.,d['R'])))
            if self.gauss_normalizers[index] is None:
                self.gauss_normalizers[index]=max(root,self.c['gauss_normalizer_floor'])
            data['normalizer']=self.gauss_normalizers[index]
            data['normal_coefficients']=self.evaluating_a.copy()
            data['serial']=serial
            p=OUT/('one-capacity-'+str(serial)+'-layout-'+str(index)+'-measure.npz')
            np.savez_compressed(p,normal_coefficients=data['normal_coefficients'],
                capacity_coefficients=form.primal_coeff[:,0],q=form.q,u=form.u,
                quadrature_q=form.qg,quadrature_u=form.ug,physical_measure=form.mass,
                physical_gauss_curvature=d['K'],squared_capacity_speed=d['b'],capacity_trial=d['v'],
                projected_radial_density=d['g'],projected_radial_derivative=d['gp'],
                physical_density_residual=d['delta'],radial_coefficients=d['coeff'],
                capacity=d['capacity'],conformal_length=d['T'],signed_square_residual=d['R'],
                fixed_normalizer=data['normalizer'])
            data['record']=dict(serial=serial,layout=index,**data['read'],
                fixed_normalizer=data['normalizer'],definition=base.info(p))
            EXT['measurements'].append(data['record'])
        return data
    def gauss_row(self,form,index,linear):
        data=self.measure(form,index);d=data['data']
        root=float(np.sqrt(max(0.,d['R'])))
        factor=self.c['shape_gauss_density_weight']/np.sqrt(len(self.quads))/data['normalizer']
        if not linear:return factor*root,None
        if data['gradient'] is None:
            sol,geo=data['sol'],data['geo']
            load,weighted,explicit=metric.variation_parts(sol,geo,d)
            rhs=np.asarray(form.B[:,form.ii].T@load).ravel()
            for j in (0,1):
                rhs+=np.asarray(form.G[j][:,form.ii].T@weighted[:,j]).ravel()
            adjoint=np.zeros(form.nn);adjoint[form.ii]=form.dirichlet.solve(rhs)
            gradient_adjoint=np.stack([G@adjoint for G in form.G],axis=1)
            stress=metric.finish_variation(sol,d,explicit,gradient_adjoint)
            projected=np.einsum('nac,ani->ic',stress,self.quads[index].B[1:],optimize=True)
            gradient=np.sum(projected*self.normals,axis=1)
            data['gradient']=gradient
            p=OUT/('one-capacity-'+str(data['serial'])+'-layout-'+str(index)+'-adjoint.npz')
            np.savez_compressed(p,normal_coefficients=data['normal_coefficients'],
                adjoint_coefficients=adjoint,adjoint_gradient=gradient_adjoint,
                weighted_value_load=load,weighted_gradient_load=weighted,
                complete_five_jet_stress=stress,projected_normal_gradient=gradient,
                signed_square_residual=d['R'],fixed_normalizer=data['normalizer'])
            receipt=dict(serial=data['serial'],layout=index,definition=base.info(p),
                projected_gradient_norm=float(np.linalg.norm(gradient)),
                includes_capacity_scaling_radial_projection_envelope_and_sparse_trial_response=True)
            data['record']['derivative']=receipt;EXT['derivatives'].append(receipt)
            del load,weighted,explicit,adjoint,gradient_adjoint,stress,projected
        row=factor*data['gradient']/(2*max(root,self.c['gauss_derivative_floor']))
        return factor*root,row
    def functional(self,form,index,linear=False):
        value,jac=super().functional(form,index,linear)
        extra,row=self.gauss_row(form,index,linear)
        return np.r_[value,extra],np.vstack((jac,row[None,:])) if linear else None
    def evaluate(self,a,physical=None,restore=False):
        self.evaluating_a=np.asarray(a).copy()
        z=super().evaluate(a,physical,restore)
        records=[self.measure(f,i)['record'] for i,f in enumerate(z['forms'])]
        for energy,record in zip(z['energy'],records):energy['one_capacity_metric_density']=record
        z['read']['maximum_one_capacity_root_residual']=max(r['root_mean_residual'] for r in records)
        z['read']['one_capacity_root_residuals']=[r['root_mean_residual'] for r in records]
        if restore:
            self.initial_gauss=[self.measure(f,i) for i,f in enumerate(z['forms'])]
            EXT['initial_physical']=dict(z['read'])
        self.latest_physical=dict(z['read'])
        return z
    def check_new_gauss_probe(self):
        plus=self.fd_fields['normal-new-plus-probe'];minus=self.fd_fields['normal-new-minus-probe']
        h=self.c['gradient_step'];probe=(plus['a']-minus['a'])/(2*h)
        analytic=np.array([float(d['gradient']@probe) for d in self.initial_gauss])
        difference=(plus['R']-minus['R'])/(2*h)
        error=abs(difference-analytic)/np.maximum(1.,np.maximum(abs(difference),abs(analytic)))
        roots=np.array([np.sqrt(d['data']['R']) for d in self.initial_gauss])
        analytic_root=analytic/(2*np.maximum(roots,self.c['gauss_derivative_floor']))
        difference_root=(np.sqrt(plus['R'])-np.sqrt(minus['R']))/(2*h)
        error_root=abs(difference_root-analytic_root)/np.maximum(1.,np.maximum(abs(difference_root),abs(analytic_root)))
        p=OUT/'one-capacity-independent-new-physical-gradient-check.npz'
        np.savez_compressed(p,probe=probe,analytic=analytic,finite_difference=difference,
            root_analytic=analytic_root,root_finite_difference=difference_root,
            relative_errors=error,root_relative_errors=error_root,
            plus_normal_coefficients=plus['a'],minus_normal_coefficients=minus['a'])
        EXT['new_one_capacity_derivative_check']=dict(squared_relative_errors=error.tolist(),
            root_relative_errors=error_root.tolist(),definition=base.info(p),
            no_additional_old_or_new_Q1_solves_for_this_check=True)
        print('ONE_CAPACITY_PHYSICAL_DERIVATIVE_CHECK',json.dumps(EXT['new_one_capacity_derivative_check']),flush=True)
        if max(float(error.max()),float(error_root.max()))>self.c['gauss_gradient_tolerance']:
            raise ArithmeticError('The separate one-capacity physical derivative failed')
        self.fd_fields.clear()

def save_trial(out,name,z):
    record=ORIGINAL_TRIAL_SAVE(out,name,z)
    record['one_capacity_measurements']=[f._one_capacity_physical_data['record'] for f in z['forms']]
    if name in ('normal-new-plus-probe','normal-new-minus-probe'):
        CURRENT.fd_fields[name]=dict(a=z['a'].copy(),
            R=np.array([f._one_capacity_physical_data['data']['R'] for f in z['forms']]))
        if len(CURRENT.fd_fields)==2:CURRENT.check_new_gauss_probe()
    return record

def save_complete(out,name,world,z,c,with_balls=True):
    record=ORIGINAL_COMPLETE_SAVE(out,name,world,z,c,with_balls)
    record['one_capacity_measurements']=[f._one_capacity_physical_data['record'] for f in z['forms']]
    EXT['last_saved_complete_world']=dict(name=name,physical=dict(z['read']),
        one_capacity_measurements=record['one_capacity_measurements'])
    return record

def main():
    global OUT
    OUT=Path(sys.argv[2]);OUT.mkdir(exist_ok=True);start=time.perf_counter_ns()
    base.add_targeted_centres=add_gauss_centres
    base.JointJetGuardedWorld=OneCapacityWorld
    base.save_trial_coefficients=save_trial
    base.save_complete=save_complete
    EXT['status']='running_new_one_capacity_complete_physical_steps'
    try:
        base.main();EXT['status']='complete_new_one_capacity_complete_physical_steps'
    except BaseException as exc:
        EXT.update(status='partial',error=repr(exc));raise
    finally:
        EXT['outer_extension_elapsed_ns']=time.perf_counter_ns()-start
        if CURRENT is not None:EXT['latest_evaluated_physical']=getattr(CURRENT,'latest_physical',None)
        p=OUT/'one-capacity-physical-extension-summary.json'
        p.write_text(json.dumps(base.plain(EXT),allow_nan=False)+'\n')
        print('ONE_CAPACITY_PHYSICAL_EXTENSION_RESULT',json.dumps(base.plain(EXT),allow_nan=False),flush=True)

if __name__=='__main__':main()
