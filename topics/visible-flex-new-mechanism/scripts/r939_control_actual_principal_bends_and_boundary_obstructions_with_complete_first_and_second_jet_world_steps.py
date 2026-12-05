"""Change the retained complete sphere in true space using paid continuous Q1 normal loads.
All geometry, both harmonic trial fields, and both boundary forms refer to the
same actual XYZ surface. No common reference metric or continuous reach proof
is asserted by this construction step.
"""
import gc,json,sys,time,traceback
from pathlib import Path
import numpy as np
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import StadiumCurve
from r938_rebase_true_spatial_layers_and_material_charts_with_measured_physical_step_limits import (
    compose_saved_ambient,read_retained,transform_retained_mesh)
from r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks import AmbientModel
from r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric import ActualObjective,diverse_pairs
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import ball_pairs,info,plain
from r938_solve_periodic_q1_harmonic_trials_and_dual_boundary_energies_on_the_actual_continuous_annulus import ContinuousAnnulusQ1
from r938_read_actual_continuous_q1_capacity_boundary_couplings_and_true_normal_loads_on_the_complete_retained_sphere import (
    evaluate_chunks,save_form,mask_six)
from r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets import AmbientBasis
from r938_localize_the_true_spatial_normal_loads_of_annular_boundary_energies_and_build_compact_cartesian_bends import normal_load,choose_centers
from r938_differentiate_the_actual_normalized_boundary_obstruction_and_constrain_its_true_shape_step import (
    boundary_obstruction_stress,active_quadratic_step)

from r939_preserve_actual_first_jets_while_changing_principal_bends_and_ball_normals_with_saved_ambient_polynomial_layers import (
    PolynomialAmbientBasis,compose_saved_polynomial_ambient,actual_principal_directions,
    polynomial_centre_identities,true_principal_curvature_row)

TAU=2*np.pi

def norm(x):return np.linalg.norm(x,axis=-1)

def actual_geometry(W):
    P=W[1:3].transpose(1,0,2);I=P@P.transpose(0,2,1);inv=np.linalg.inv(I)
    cr=np.cross(W[1],W[2]);area=norm(cr)
    if area.min()<=0:raise ArithmeticError('A true physical tangent plane vanished')
    N=cr/area[:,None];v=np.einsum('knc,nc->kn',W[3:],N)
    II=np.stack((v[0],v[1],v[1],v[2]),axis=-1).reshape(-1,2,2)
    li=np.linalg.inv(np.linalg.cholesky(I));k=np.linalg.eigvalsh(li@II@li.transpose(0,2,1))
    return dict(P=P,I=I,inv=inv,area=area,N=N,k=k)

def load_npz(row):
    with np.load(read_retained(row),allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}

def save_definition(out,name,model,normals,a,old,c):
    C=(a[:,None]*normals)[:,None,:]
    d=dict(shape_coefficients=C,configuration=np.array(json.dumps(c,sort_keys=True)),
        ambient_centres=model.ambient.centres,ambient_radii=model.ambient.radii,
        clock_count=np.array(0),normal_direction_coefficients=a,normal_directions=normals,
        material_map_kind=np.array('canonical physical chart; no selected common metric in this step'))
    d.update({'base_'+k:v for k,v in old.items()})
    d['geometry_composition_depth']=np.array(int(old.get('geometry_composition_depth',1))+1)
    p=out/(name+'.npz');np.savez_compressed(p,**d);return info(p)

class JointNormalWorld:
    def __init__(self,model,normals,nodes,quads,hard,c,paid_forms):
        self.model=model;self.normals=normals;self.nodes=nodes;self.quads=quads;self.hard=hard;self.c=c
        self.paid_forms=paid_forms;self.geo=[];self.current=None
        self.pairs=[tuple(row) for row in c['boundary_pairs']]
        self.den=[]
        for z in paid_forms:
            U=z['upper'];self.den.append(np.array([np.sqrt(U[i,i]*U[j,j]) for i,j in self.pairs]))
    def C(self,a):return (np.asarray(a)[:,None]*self.normals)[:,None,:]
    def gx(self,a):return np.r_[self.C(a).ravel(),np.zeros(3*self.model.ng)]
    def embed(self,da):return self.gx(da)
    def setup_geometry(self,a,stage):
        self.geo=[];reads=[];gx=self.gx(a);c=self.c
        for grid in self.nodes:
            s=grid.state(gx);X=np.vstack((s['W'][0],self.hard[0]));N=np.vstack((s['N'],self.hard[1]))
            pairs,far,read=diverse_pairs(X,N,c['test_radius'],c['minimum_ball_distance'])
            ii,jj=pairs[:,:2].astype(int).T;D=X[jj]-X[ii];d2=np.sum(D*D,axis=1)
            raw=2*c['test_radius']*pairs[:,2]*np.sum(N[ii]*D,axis=1)-d2
            ratio=raw/np.maximum(d2,1e-14);keep=c['shape_active_pairs']
            ids=np.unique(np.r_[np.argsort(raw)[-keep:],np.argsort(ratio)[-keep:]])
            pairs=pairs[ids];D=X[far[:,1]]-X[far[:,0]]
            far=far[np.argsort(np.sum(D*D,axis=1))[-keep:]]
            mult=1+stage*c['geometry_stage_growth']
            weights=dict(metric=0.,curvature=c['shape_curvature_weight']*mult,radius=0.,
                orientation=4.,gauss=0.,balls=c['shape_ratio_weight']*mult)
            opt=dict(weights=weights,actual_ball_weight=c['shape_ball_weight']*mult,
                diameter_weight=c['shape_diameter_weight']*mult)
            reg=np.r_[np.full(self.model.nshape,c['coefficient_regularization']),np.zeros(3*self.model.ng)]
            self.geo.append(ActualObjective(grid,self.hard,pairs,far,opt,reg,c,None))
            reads.append(dict(**read,selected_pair_count=len(pairs),selected_far_count=len(far)))
        return reads
    def physical(self,a):
        gx=self.gx(a);C=self.C(a);node=[g.state(gx) for g in self.nodes]
        W=[g.W0+g.geometry(C) for g in self.quads]
        quadgeo=[actual_geometry(w) for w in W]
        maxima=[float(abs(s['k']).max()) for s in node+quadgeo]
        mineig=min(float(np.linalg.eigvalsh(s['I']).min()) for s in quadgeo)
        orientation=[]
        for g,w in zip(self.quads,W):
            orientation.append(float(np.min(np.sum(np.cross(w[1],w[2])*g.normal0,axis=1)/g.area0)))
        farmax=0.
        for obj,s in zip(self.geo,node):
            X=np.vstack((s['W'][0],self.hard[0]))
            farmax=max(farmax,float(norm(X[obj.far[:,1]]-X[obj.far[:,0]]).max()))
        return dict(a=np.asarray(a).copy(),gx=gx,node=node,W=W,quadgeo=quadgeo,
            read=dict(maximum_curvature=max(maxima),curvature_by_complete_layout=maxima,
                minimum_quad_metric_eigenvalue=mineig,minimum_original_orientation=min(orientation),
                selected_diameter_lower=farmax,
                maximum_actual_displacement=max(float(norm(g.geometry(C)[0]).max()) for g in self.nodes+self.quads)))
    def evaluate(self,a,physical=None,restore=False):
        z=self.physical(a) if physical is None else physical;forms=[]
        if restore and getattr(self,'initial_forms',None) is not None:
            forms=self.initial_forms;self.initial_forms=None
            if any(not np.array_equal(f.W,W) for f,W in zip(forms,z['W'])):
                raise ArithmeticError('The reused paid forms do not match the actual baseline world')
        else:
            for i,(grid,W) in enumerate(zip(self.quads,z['W'])):
                paid=self.paid_forms[i] if restore else None
                forms.append(ContinuousAnnulusQ1(self.paid_forms[i]['q'],self.paid_forms[i]['u'],W,
                    self.c['boundary_harmonic_modes'],retained=paid))
        z['forms']=forms;z['energy']=[f.record(self.c['target_metric_epsilon']) for f in forms]
        z['read']['maximum_numerical_DN_epsilon']=max(e['boundary_energy']['maximum_numerical_epsilon_lower'] for e in z['energy'])
        z['read']['maximum_capacity_angle_gap']=max(e['mixed']['normalized_energy_product'] for e in z['energy'])
        z['residual']=self.residual(z);z['read']['residual_norm']=float(np.linalg.norm(z['residual']))
        return z
    def functional(self,form,index,linear=False):
        cached=getattr(form,'_actual_shape_functional_cache',None)
        if cached is not None:return cached if linear else (cached[0],None)
        c=self.c;scale=1/np.sqrt(len(self.quads));mixed=form.mixed_read()
        vals=np.linalg.norm(np.asarray(mixed['real_vector']).reshape(-1,2),axis=1)
        rr=[vals*c['shape_mixed_weight']*scale];rows=[]
        grid=self.quads[index]
        def project(stress):
            g=np.einsum('nac,ani->ic',stress,grid.B[1:3],optimize=True)
            return np.sum(g*self.normals,axis=1)
        if linear:
            unused,stress=form.mixed_linear()
            rows.extend([project(v)*c['shape_mixed_weight']*scale for v in stress])
            del stress
        bd=[]
        for (i,j),den in zip(self.pairs,self.den[index]):
            bd.append((form.upper[i,j]+form.lower[i,j])/(2*den)*c['shape_boundary_weight']*scale)
            if linear:
                stress=(form.boundary_stress('upper',i,j)+form.boundary_stress('lower',i,j))/(2*den)
                rows.append(project(stress)*c['shape_boundary_weight']*scale)
        rr.append(np.array(bd));answer=(np.r_[tuple(rr)],np.asarray(rows) if linear else None)
        if linear:form._actual_shape_functional_cache=answer
        return answer
    def residual(self,z):
        rows=[o.fun(z['gx'])/np.sqrt(len(self.geo)) for o in self.geo]
        rows.extend(self.functional(f,i)[0] for i,f in enumerate(z['forms']))
        return np.concatenate(rows)
    def linearization(self,z):
        key=(id(self.geo),z['a'].tobytes());cached=getattr(self,'_actual_linearization_cache',None)
        if cached is not None and cached[0]==key:return cached[1]
        n=len(z['a']);blocks=[];res=[];scale=1/np.sqrt(len(self.geo))
        for obj in self.geo:
            r=obj.fun(z['gx'])*scale;J=obj.jac(z['gx'])
            meta=obj.base.prepare(z['gx']);start=meta['local_count']+meta['ball_count']
            ids=np.unique(np.r_[np.flatnonzero(r!=0),start+np.arange(self.model.nshape)])
            A=np.empty((len(ids),n))
            for j in range(n):
                d=np.zeros(n);d[j]=1;A[:,j]=(J@self.embed(d))[ids]*scale
            blocks.append(A);res.append(r[ids])
        for i,f in enumerate(z['forms']):
            r,J=self.functional(f,i,True);blocks.append(J);res.append(r)
        answer=(np.concatenate(res),np.vstack(blocks));self._actual_linearization_cache=(key,answer)
        return answer
    def constraint_terms(self,z,terms=None,linear=True):
        values=[];rows=[];selected=[]
        if terms is None:
            terms=[]
            for layout,f in enumerate(z['forms']):
                candidates=f.orthogonal_trace_read()['leading_distinct_frequency_pairs']
                for row in candidates[:self.c['constraint_pairs_per_layout']]:
                    if row['numerical_epsilon_lower']>=self.c['constraint_pair_floor']:
                        terms.append((layout,row['i'],row['j']))
        for layout,i,j in terms:
            f=z['forms'][layout];U,L=f.upper,f.lower
            den=np.sqrt(U[i,i]*U[j,j]);di=U[i,i]-L[i,i];dj=U[j,j]-L[j,j]
            value=(abs(U[i,j]+L[i,j])-np.sqrt(di*dj))/(2*den)
            values.append(value);selected.append((layout,i,j))
            if linear:
                unused,stress=boundary_obstruction_stress(f,i,j)
                raw=np.einsum('nac,ani->ic',stress,self.quads[layout].B[1:3],optimize=True)
                rows.append(np.sum(raw*self.normals,axis=1))
        if not values:raise ArithmeticError('No positive active boundary obstruction remains in this construction phase')
        return np.asarray(values),np.asarray(rows) if linear else None,selected

    def trust(self,z,da):
        C=self.C(da);move=0.;derivative=0.
        for grid in self.nodes+self.quads:
            W=grid.W0+grid.geometry(self.C(z['a']));dW=grid.geometry(C)
            P=W[1:3].transpose(1,0,2);T=dW[1:3].transpose(1,0,2)
            inv=np.linalg.inv(P@P.transpose(0,2,1))
            move=max(move,float(norm(dW[0]).max()))
            derivative=max(derivative,float(np.sqrt(np.maximum(0.,np.einsum('nij,nji->n',inv,T@T.transpose(0,2,1)))).max()))
        alpha=min(1.,self.c['shape_maximum_step_position']/max(move,1e-15),
            self.c['shape_maximum_step_derivative']/max(derivative,1e-15))
        return alpha,dict(unscaled_position=move,unscaled_tangential_derivative=derivative,initial_scale=alpha)

def save_complete(out,name,world,z,c,with_balls=True):
    rows=[]
    for index,(grid,s) in enumerate(zip(world.nodes,z['node'])):
        p=out/(name+'-nodes-'+str(index)+'.npz')
        np.savez_compressed(p,q=grid.q,u=grid.u,six_world_jets=s['W'],unit_normal=s['N'],
            principal_curvatures=s['k'],normal_coefficients=z['a'])
        row=dict(definition=info(p),maximum_curvature=float(abs(s['k']).max()))
        if with_balls:
            unused,br=ball_pairs(np.vstack((s['W'][0],world.hard[0])),np.vstack((s['N'],world.hard[1])),
                c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
            row['normal_balls']=br
        rows.append(row)
    forms=[save_form(out,name+'-form-'+str(i),f,dict(physical_normal_coefficients=z['a'].tolist()))
        for i,f in enumerate(z['forms'])]
    return dict(nodes=rows,continuous_forms=forms,physical=dict(z['read']),energies=z['energy'])

def save_trial_coefficients(out,name,z):
    data=dict(normal_coefficients=z['a'],layout_count=np.array(len(z['forms'])))
    for i,f in enumerate(z['forms']):
        pre='layout_'+str(i)+'_'
        fields=dict(q=f.q,u=f.u,primal_coefficients=f.primal_coeff,dual_coefficients=f.dual_coeff,
            dual_periods=f.dual_period,angle_coefficients=f.angle_coeff,upper=f.upper,lower=f.lower)
        data.update({pre+k:v for k,v in fields.items()})
    data['physical_world_definition']=np.array('normal-initial-definition.npz plus these normal_coefficients')
    p=out/(name+'.npz');np.savez_compressed(p,**data);return info(p)

def add_targeted_centres(forms,nodes,pressure,c,seed,out):
    centres=np.empty((0,3));normals=np.empty((0,3));radii=np.empty(0);reads=[]
    dummy=AmbientBasis(np.empty((0,3)),np.empty(0),c,seed.height)
    for layout,form in enumerate(forms):
        W=form.W;free=mask_six(W,dummy)[0]>c['load_free_threshold']
        pairs=[r for r in form.orthogonal_trace_read()['leading_distinct_frequency_pairs']
            if r['numerical_epsilon_lower']>c['relocalized_pair_floor']][:c['relocalized_boundary_pairs']]
        values=[];stress=[]
        for row in pairs:
            v,S=boundary_obstruction_stress(form,row['i'],row['j']);values.append(v);stress.append(S)
        if not stress:raise ArithmeticError('No positive new actual boundary load in this phase')
        N,density,read=normal_load(W,np.stack(stress),form.mass,free,[])
        ec,en,er=choose_centers(W,N,density,form.mass,free,c['relocalized_centres_per_layout'],
            c['relocalized_boundary_radii'],np.eye(3)[None],blocked=centres)
        path=out/('normal-new-pressure-layout-'+str(layout)+'.npz')
        np.savez_compressed(path,density=density,normal=N,free=free,measure=form.mass,
            quadrature_q=form.qg,quadrature_u=form.ug,selected_values=np.array(values),
            selected_pairs=np.array([(r['i'],r['j']) for r in pairs]),
            centres=ec,directions=en,radii=er)
        reads.append(dict(layout=layout,source='restored newly accepted complete true world',
            centres=len(ec),selected_boundary_pairs=pairs,selected_values=values,
            true_normal_load=read,definition=info(path)))
        centres=np.vstack((centres,ec));normals=np.vstack((normals,en));radii=np.r_[radii,er]
    boundary_count=len(centres);orders=[0]*boundary_count;tangents=np.zeros((boundary_count,3))
    wn=np.concatenate([v['six_world_jets'].reshape(6,-1,3) for v in nodes],axis=1)
    nn=np.concatenate([v['unit_normal'].reshape(-1,3) for v in nodes])
    kk=np.concatenate([np.max(abs(v['principal_curvatures'].reshape(-1,2)),axis=1) for v in nodes])
    unused,principal,unused2=actual_principal_directions(wn,nn)
    free=mask_six(wn,dummy)[0]>c['load_free_threshold']
    loads=np.maximum(kk-c['curvature_site_threshold_fraction']/c['test_radius'],0)[None,:]
    kc,kn,kr=choose_centers(wn,nn,loads,np.ones(len(kk)),free,c['extra_curvature_centres'],
        c['extra_curvature_radii'],np.eye(3)[None])
    ids=np.array([int(np.argmin(np.sum((wn[0]-point)**2,axis=1))) for point in kc],dtype=int)
    kt=principal[ids];centres=np.vstack((centres,kc));normals=np.vstack((normals,kn));radii=np.r_[radii,kr]
    tangents=np.vstack((tangents,kt));orders.extend([2]*len(kc))
    path=out/'normal-new-curvature-sites.npz'
    np.savez_compressed(path,actual_peak_curvature=kk,free=free,source_indices=ids,
        centres=kc,directions=kn,radii=kr,principal_tangents=kt)
    curvature_file=info(path);balls=[];hardX,hardN=seed.caps(c['hard_angles'],c['hard_sample_radii'])
    for witness in c.get('paid_ball_witnesses',[]):
        layout=int(witness['layout']);node=nodes[layout]
        XX=np.vstack((node['six_world_jets'].reshape(6,-1,3)[0],hardX))
        NN=np.vstack((node['unit_normal'].reshape(-1,3),hardN))
        i,j=int(witness['source']),int(witness['target']);point=XX[i];normal=NN[i]
        gate=float(dummy.mask(point[None])[0][0])
        if gate<=c['load_free_threshold']:continue
        ray=XX[j]-point;v=ray-float(ray@normal)*normal;length=float(norm(v))
        if length<=1e-10:continue
        v/=length
        for radius in c['ball_patch_radii']:
            for order in (0,1):
                centres=np.vstack((centres,point));normals=np.vstack((normals,normal));radii=np.r_[radii,radius]
                tangents=np.vstack((tangents,v));orders.append(order)
                balls.append(dict(**witness,order=order,radius=radius,actual_gate=gate,
                    source_normal_dot_ray=float(normal@ray),tangent_ray_norm=length))
    c['ambient_patch_orders']=orders;c['ambient_patch_tangents']=tangents.tolist()
    path=out/'normal-new-complete-polynomial-sites.npz'
    np.savez_compressed(path,centres=centres,directions=normals,radii=radii,orders=np.array(orders),
        tangents=tangents,paid_ball_witnesses=np.array(json.dumps(balls,sort_keys=True)))
    identities=polynomial_centre_identities(centres,radii,tangents,np.array(orders),normals,c,seed.height)
    for row in identities.values():
        for name,value in row.items():
            if name!='count' and value>c['polynomial_centre_tolerance']:
                raise ArithmeticError('A genuine polynomial centre jet identity failed: '+name)
    return centres,normals,radii,dict(retained_old_direction_sites=0,layouts=reads,
        new_normalized_boundary_centres=boundary_count,new_principal_second_jet_sites=len(kc),
        new_real_ball_columns=len(balls),ball_witnesses=balls,total_actual_normal_directions=len(centres),
        curvature_definition=curvature_file,complete_basis_definition=info(path),own_centre_jet_identities=identities)

class JointJetGuardedWorld(JointNormalWorld):
    def constraint_terms(self,z,terms=None,linear=True):
        if terms is None:
            boundary_values,boundary_rows,boundary_terms=super().constraint_terms(z,None,linear)
            curvature_terms=[]
            Wlist=[v['W'] for v in z['node']]+z['W']
            states=z['node']+z['quadgeo']
            for layout,(W,state) in enumerate(zip(Wlist,states)):
                free=self.model.ambient.mask(W[0])[0]>self.c['load_free_threshold']
                peaks=np.max(abs(state['k']),axis=1)
                if not np.any(free):raise ArithmeticError('No free actual curvature point remains')
                point=int(np.argmax(np.where(free,peaks,-np.inf)))
                grid=(self.nodes+self.quads)[layout]
                unused,unused2,branch,unused3=true_principal_curvature_row(W,grid.B,self.normals,point)
                curvature_terms.append((layout,-1-branch,point))
        else:
            boundary_terms=[tuple(t) for t in terms if t[1]>=0]
            curvature_terms=[tuple(t) for t in terms if t[1]<0]
            boundary_values,boundary_rows,boundary_terms=super().constraint_terms(z,boundary_terms,linear)
        values=list(boundary_values);rows=list(boundary_rows) if linear else []
        Wlist=[v['W'] for v in z['node']]+z['W'];grids=self.nodes+self.quads
        for layout,negative_branch,point in curvature_terms:
            value,row,unused,unused2=true_principal_curvature_row(
                Wlist[layout],grids[layout].B,self.normals,point,-1-negative_branch)
            values.append(value-1/self.c['test_radius'])
            if linear:rows.append(row)
        return np.asarray(values),np.asarray(rows) if linear else None,boundary_terms+curvature_terms

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='new_actual_principal_and_ball_jet_guarded_world',scope=c['scope'],stages=[],errors=[],
        old_physical_directions_repeated=0,old_initial_harmonic_trial_solves_repeated=0)
    a=None;world=None;model=None;old=None
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('JET_GUARDED_COMPLETE_WORLD_PROGRESS',json.dumps(dict(status=doc['status'],stages=len(doc['stages']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        old=load_npz(c['retained_clock_definition']);paid=[load_npz(r) for r in c['paid_q1_forms']]
        nodefields=[load_npz(r) for r in c['paid_node_fields']];pressure={}
        seed=FoldedStadium(c);curve=compose_saved_polynomial_ambient(StadiumCurve(seed),old,seed)
        initial_forms=[ContinuousAnnulusQ1(z['q'],z['u'],z['six_world_jets'],c['boundary_harmonic_modes'],retained=z) for z in paid]
        centres,normals,radii,basis_read=add_targeted_centres(initial_forms,nodefields,pressure,c,seed,out)
        doc['new_actual_normal_basis']=basis_read;write()
        model=AmbientModel(c,seed,curve,[],centres,radii)
        model.ambient=PolynomialAmbientBasis(centres,radii,c,seed.height);model.new_world_layers=[]
        nodes=[];quads=[]
        for node,z in zip(nodefields,paid):
            q,u=node['q'],node['u'];W=node['six_world_jets'].reshape(6,len(q),len(u),3)
            model.cache[(tuple(q),tuple(u))]=W;nodes.append(model.grid(q,u))
            q,u=z['quadrature_q'],z['quadrature_u'];W=z['six_world_jets'].reshape(6,len(q),len(u),3)
            model.cache[(tuple(q),tuple(u))]=W;quads.append(model.grid(q,u))
        hard=model.caps(c['hard_angles'],c['hard_sample_radii'])
        world=JointJetGuardedWorld(model,normals,nodes,quads,hard,c,paid);world.initial_forms=initial_forms;a=np.zeros(len(centres))
        pairread=world.setup_geometry(a,0);current=world.evaluate(a,restore=True)
        doc['initial_read']=dict(current['read']);doc['initial_energies']=current['energy'];doc['initial_pairs']=pairread
        doc['initial_definition']=save_definition(out,'normal-initial-definition',model,normals,a,old,c)
        doc['retained_fields']=[r for r in c['paid_q1_forms']+c['paid_node_fields']]
        write()
        # This is a new physical direction; all old baseline trial fields are restored.
        rng=np.random.default_rng(c['gradient_seed']);probe=rng.normal(size=len(a));probe/=np.linalg.norm(probe)
        r,J=world.linearization(current);direct=float(r@(J@probe));h=c['gradient_step']
        values,CB,terms=world.constraint_terms(current);constraint_direct=CB@probe
        plus=world.evaluate(a+h*probe);vp=.5*float(plus['residual']@plus['residual'])
        ep=world.constraint_terms(plus,terms,False)[0];doc['new_plus_probe_fields']=save_trial_coefficients(out,'normal-new-plus-probe',plus)
        del plus;gc.collect()
        minus=world.evaluate(a-h*probe);vm=.5*float(minus['residual']@minus['residual'])
        em=world.constraint_terms(minus,terms,False)[0];doc['new_minus_probe_fields']=save_trial_coefficients(out,'normal-new-minus-probe',minus)
        del minus;gc.collect()
        fd=(vp-vm)/(2*h);error=abs(fd-direct)/max(1.,abs(fd),abs(direct));constraint_fd=(ep-em)/(2*h)
        constraint_error=float(norm(constraint_fd-constraint_direct)/max(1.,norm(constraint_fd),norm(constraint_direct)))
        chk=out/'normal-new-full-objective-gradient.npz';np.savez_compressed(chk,probe=probe,analytic=direct,finite_difference=fd,
            boundary_constraint_analytic=constraint_direct,boundary_constraint_difference=constraint_fd)
        doc['new_actual_shape_derivative']=dict(relative_error=error,normalized_boundary_and_true_curvature_constraint_error=constraint_error,definition=info(chk),
            includes_both_continuous_Q1_responses_boundary_forms_and_actual_geometry=True);write()
        if max(error,constraint_error)>c['gradient_tolerance']:raise ArithmeticError('The full true objective or normalized boundary derivative failed')
        initial_max=current['read']['maximum_curvature']
        curvature_ceiling=max(1/c['test_radius'],initial_max*c['shape_curvature_ceiling_factor'])
        gap_ceiling=current['read']['maximum_capacity_angle_gap']*c['shape_gap_ceiling_factor']+1e-5
        damping=c['shape_initial_damping'];seen_directions={};seen_trials={}
        doc['same_world_trial_reads_skipped']=0;doc['identical_directions_skipped']=0
        for stage in range(c['shape_stages']):
            if stage:
                pairread=world.setup_geometry(a,stage)
                current['residual']=world.residual(current);current['read']['residual_norm']=float(np.linalg.norm(current['residual']))
            iterations=[];row=dict(stage=stage,starting_pairs=pairread,iterations=iterations,
                curvature_ceiling=curvature_ceiling,energy_gap_ceiling=gap_ceiling)
            doc['stages'].append(row);write()
            for iteration in range(c['shape_iterations']):
                r,J=world.linearization(current)
                diagonal=np.sqrt(np.maximum(np.sum(J*J,axis=0),1e-12));scale=1/diagonal
                A=J*scale[None,:];H=A.T@A+damping*damping*np.eye(len(a))
                boundary_values,Cboundary,terms=world.constraint_terms(current)
                Cscaled=Cboundary*scale[None,:]
                fractions=np.array([c['constraint_descent_fraction'] if t[1]>=0 else c['curvature_constraint_descent'] for t in terms])
                requested=-fractions*boundary_values;gradient=A.T@r
                linfile=out/('normal-linear-subproblem-'+str(stage)+'-'+str(iteration)+'.npz')
                np.savez_compressed(linfile,parent_normal_coefficients=a,scale=scale,hessian=H,gradient=gradient,
                    boundary_jacobian=Cscaled,boundary_upper=requested,boundary_values=boundary_values,
                    selected_boundary_terms=np.array(terms),active_residual=r,active_jacobian=J)
                dz,qp=active_quadratic_step(H,gradient,Cscaled,requested,c['constraint_qp_tolerance'])
                da=scale*dz;alpha,trust=world.trust(current,da)
                direction_file=out/('normal-new-direction-'+str(stage)+'-'+str(iteration)+'.npz')
                np.savez_compressed(direction_file,parent_normal_coefficients=a,actual_direction=da,initial_scale=alpha,
                    selected_boundary_terms=np.array(terms),boundary_values=boundary_values,actual_boundary_derivative=Cboundary@da)
                previous=float(np.linalg.norm(current['residual']));previous_dn=current['read']['maximum_numerical_DN_epsilon']
                trials=[];accepted=None
                direction_key=(a.tobytes(),da.tobytes());duplicate=seen_directions.get(direction_key)
                if duplicate is None:seen_directions[direction_key]=(stage,iteration)
                else:doc['identical_directions_skipped']+=1
                trial_scales=c['shape_step_scales'] if duplicate is None else []
                for trial_index,shrink in enumerate(trial_scales):
                    amplitude=alpha*shrink;trial_a=a+amplitude*da;trial_key=trial_a.tobytes()
                    if trial_key in seen_trials:
                        paid_trial=seen_trials[trial_key]
                        trials.append(dict(amplitude=amplitude,physical=dict(paid_trial['physical']),
                            status='skipped_already_paid_same_complete_world',previous_evaluation=paid_trial['evaluation_id']))
                        doc['same_world_trial_reads_skipped']+=1;continue
                    physical=world.physical(trial_a);rr=physical['read']
                    tr=dict(amplitude=amplitude,physical=rr,evaluation_id=[stage,iteration,trial_index])
                    trials.append(tr);seen_trials[trial_key]=tr
                    if rr['maximum_curvature']>curvature_ceiling or rr['minimum_original_orientation']<c['minimum_seed_area_ratio']:
                        tr['status']='rejected_actual_geometry';continue
                    candidate=world.evaluate(trial_a,physical=physical);tr['physical']=dict(candidate['read'])
                    tr['paid_harmonic_fields']=save_trial_coefficients(out,'normal-trial-'+str(stage)+'-'+str(iteration)+'-'+str(trial_index),candidate)
                    badgap=candidate['read']['maximum_capacity_angle_gap']>gap_ceiling
                    baddn=candidate['read']['maximum_numerical_DN_epsilon']>previous_dn+c['shape_dn_growth_allowance']
                    if candidate['read']['residual_norm']<previous*(1-1e-8) and not badgap and not baddn:
                        a=trial_a;current=candidate;accepted=amplitude;tr['status']='accepted_actual_world'
                        damping=max(c['shape_minimum_damping'],damping*.7);break
                    tr['status']='rejected_merit_or_complete_boundary_energy';tr['energy_gap_rejected']=badgap;tr['boundary_max_rejected']=baddn
                    del candidate;gc.collect()
                if accepted is None:damping=min(10.,damping*4)
                ir=dict(iteration=iteration,previous_residual=previous,accepted_amplitude=accepted,
                    trust=trust,trials=trials,current=dict(current['read']),damping=damping,
                    constrained_step=qp,linear_subproblem=info(linfile),actual_direction=info(direction_file),
                    duplicate_direction_of=duplicate)
                iterations.append(ir)
                if accepted is not None:
                    ir['definition']=save_definition(out,'normal-stage-'+str(stage)+'-iteration-'+str(iteration),
                        model,normals,a,old,c)
                    ir['current_paid_fields']=save_complete(out,'normal-current',world,current,c,with_balls=False)
                print('JET_GUARDED_COMPLETE_WORLD_ITERATION',json.dumps(plain(ir),allow_nan=False),flush=True);write()
                del J,A,H;gc.collect()
            row['complete_world']=save_complete(out,'normal-stage-'+str(stage),world,current,c);write()
        doc['final_definition']=save_definition(out,'normal-final-complete-definition',model,normals,a,old,c)
        doc['complete_mesh']=transform_retained_mesh(out,'normal-complete-selected-world',model,world.C(a),c)
        if doc['complete_mesh']['bytes']>=5000000:raise ArithmeticError('The complete OBJ exceeds 5 MB')
        qh=np.array([0.,c['hard_coordinate_width']*.37,1-c['hard_coordinate_width']*.41,1.])
        uh=TAU*np.array([.137,.371,.613,.891]);qq,uu=np.meshgrid(qh,uh,indexing='ij')
        base=evaluate_chunks(curve,qq.ravel(),uu.ravel(),c['canonical_world_batch'])
        B,unused=model.ambient.material(base);delta=(B.reshape(6*len(qq.ravel()),model.nr)@world.C(a)[:,0]).reshape(base.shape)
        doc['hard_world_six_change']=float(abs(delta).max())
        if doc['hard_world_six_change']>1e-12:raise ArithmeticError('A true hard collar changed')
        doc['status']='complete_actual_principal_and_ball_jet_guarded_world_retained';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc();raise
    finally:
        if a is not None and model is not None and old is not None:
            doc['last_definition']=save_definition(out,'normal-last-complete-definition',model,normals,a,old,c)
        write();print('JET_GUARDED_COMPLETE_WORLD_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)

if __name__=='__main__':main()
