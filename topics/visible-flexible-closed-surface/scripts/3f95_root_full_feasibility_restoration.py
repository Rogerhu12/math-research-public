"""Full-metric nonlinear restoration from an actually infeasible closed parent.

Every candidate is evaluated on all original complete grids. The merit
includes metric error and geometric violations; a restoration acceptance
does not assert any final geometric hypothesis or strict metric improvement.
"""
import argparse
import gc
import importlib.util
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack


def components(space,rows,material):
    values=dict(metric=max(float(x['peak']) for x in rows),
        curvature=max(0.,max(x['K'] for x in rows)/space.curvature_search-1),
        coorientation=max(float(x.get('coorientation_max_debt',0.)) for x in rows)/space.curvature_search,
        normal_pose=max(float(x.get('normal_pose_max_debt',0.)) for x in rows)/4,
        material=max(0.,(space.material_floor+space.material_headroom-material['material_lower'])/space.material_floor),
        diameter=max(0.,max(x['diameter_sample'] for x in rows)/space.diameter_search-1),
        support=max(0.,(.373-min(x['support'] for x in rows))/.373),
        radial_hole=max(0.,(.40-min(x['rho_min'] for x in rows))/.40),
        angular_offset=max(0.,max(x['offset'] for x in rows)/space.offset_search-1))
    if not all(np.isfinite(x) for x in values.values()):
        raise ArithmeticError('nonfinite actual feasibility component')
    values['merit']=max(values.values())
    return values


def contact_class(C):
    class Contacts(C.Contacts):
        def price_restore(self,newton,scale,material,gradient,merit):
            entries=list(self.metric.values())
            nmetric=len(entries)
            for key,(row,bias) in self.walls.items():
                factor=1/self.gs[0].s.curvature_search
                if key[0]=='normal-pose':
                    # A common smaller scale is conservative for the inside
                    # diameter residual and matches the nonlinear observer.
                    factor=.25
                entries.append((row*factor,bias*factor))
            space=self.gs[0].s
            entries.append((csr_matrix(-gradient.reshape(1,-1)/space.material_floor),
                (space.material_floor+space.material_headroom-material)/space.material_floor))
            jac=vstack([x[0] for x in entries],format='csr')
            bias=np.asarray([x[1] for x in entries])
            context=getattr(C.S.solve_direction,'contact_riesz',None)
            if context is None:
                raise ValueError('restoration requires the literal full normal inverse')
            gram,combine=context.contact_map(jac,self.c,scale)
            error=float(np.max(abs(gram-gram.T))/max(1.,np.max(abs(gram))))
            if error>3e-11:
                raise ArithmeticError(('actual restoration Riesz symmetry',error))
            norm=np.sqrt(np.maximum(np.diag(gram),1e-22))
            if nmetric==0:
                raise ArithmeticError('no actual metric contact in restoration')
            normalizer=merit/np.median(norm[:nmetric])/norm
            green=gram*normalizer[None,:]
            nv=np.asarray(jac@newton.ravel()).ravel()
            n=len(bias)
            # All constraint types share the same normalized merit epigraph.
            A=np.column_stack((green,-green,nv,-np.ones(n)))/merit
            A=np.vstack((A,np.r_[np.ones(2*n),0.,0.]))
            objective=np.r_[np.full(2*n,1e-5),0.,1.]
            bounds=[(0.,None)]*(2*n)+[(-1.,1.),(0.,None)]
            C.R.emit('actual-complete-restoration-contact-pricing',metric_rows=nmetric,
                geometry_rows=n-nmetric,unknowns=self.c.size,gram_symmetry=error,
                full_normal_inverse=True,all_constraints_have_explicit_merit_slack=True)
            def propose(radius):
                result=linprog(objective,A_ub=A,b_ub=np.r_[-bias/merit,radius],
                    bounds=bounds,method='highs',
                    options=dict(threads=1,primal_feasibility_tolerance=1e-9,
                                 dual_feasibility_tolerance=1e-9))
                if not result.success:
                    C.R.emit('no-full-restoration-linear-proposal',radius=radius,
                        status=int(result.status),message=str(result.message))
                    return None
                z=result.x
                weights=(z[:n]-z[n:2*n])*normalizer
                direction=combine(weights).reshape(self.c.shape)+float(z[-2])*newton
                return direction,float(z[-1]),float(z[-2])
            return propose
    return Contacts


def direction(C,gs,obs,c,regularization,hot,iterations):
    R=C.R
    space=gs[0].s
    oldmat=space.material(c)
    old=components(space,[x[0] for x in obs],oldmat)
    newton=C.S.solve_direction(gs,obs,c,regularization,hot,iterations)
    R.differential(space,c,newton,gs[0],obs[0])
    diagonal=sum(g._diagonal for g in gs)/len(gs)
    scale=1/np.sqrt(diagonal+regularization**2)
    material,gradient=space.optimization_material(c,True)
    contacts=contact_class(C)(gs,c,space.curvature_search)
    contacts.add(c)
    best=None
    for exchange in range(3):
        propose=contacts.price_restore(newton,scale,material,gradient,max(old['merit'],1e-12))
        rejected=[]
        for radius in (2.,12.,48.):
            proposal=propose(radius)
            if proposal is None:
                continue
            change,predicted,newton_weight=proposal
            for alpha in (1.,.5,.25):
                candidate=c+alpha*change
                rows=[g.evaluate(candidate) for g in gs]
                mm=space.material(candidate)
                score=components(space,rows,mm)
                regular=(min(x['minimum_area'] for x in rows)>1e-4 and
                         min(x['rho_min'] for x in rows)>.05)
                accepted=regular and score['merit']<old['merit']*(1-1e-7)
                R.emit('actual-complete-feasibility-restoration-trial',exchange=exchange,
                    radius=radius,alpha=alpha,predicted_merit=predicted,
                    full_newton_weight=newton_weight,old=old,actual=score,
                    accepted_restoration=bool(accepted),
                    original_geometric_search_passed=bool(R.geometry_ok(space,rows,mm)),
                    whole_continuous_proof=False)
                if accepted and (best is None or score['merit']<best[0]):
                    best=(score['merit'],candidate,rows,mm,score,alpha,radius,exchange)
                if alpha==1.:
                    rejected.append((score['merit'],candidate))
            if best is not None and best[0]<.98*old['merit']:
                break
        if best is not None:
            return best
        for _,candidate in sorted(rejected,key=lambda x:x[0])[:2]:
            contacts.add(candidate)
        if not rejected:
            break
    R.emit('no-actual-full-restoration-merit-decrease',old=old,
           metric_rows=len(contacts.metric),geometry_rows=len(contacts.walls),
           exact_nonlinear_convergence_certified=False)
    return None


def main(C):
    R=C.R
    p=argparse.ArgumentParser()
    for name in ('shoulder','parent','out'):
        p.add_argument('--'+name,required=True,type=Path)
    for name,default in (('spans',24),('modes',13),('time-degree',3),
                         ('radial',32),('angles',173),('phases',11),
                         ('steps',6),('iterations',180)):
        p.add_argument('--'+name,type=int,default=default)
    for name,default in (('material-floor',.19185),('material-headroom',.00003),
                         ('diameter-search',3.835),('curvature-search',2.6075),
                         ('offset-search',1.8)):
        p.add_argument('--'+name,type=float,default=default)
    p.add_argument('--warm',type=Path)
    p.add_argument('--observe',type=Path)
    p.add_argument('--inspect',action='store_true')
    p.add_argument('--include-independent-fit',action='store_true')
    p.add_argument('--exchange-radial',type=int,default=43)
    p.add_argument('--exchange-angles',type=int,default=115)
    p.add_argument('--exchange-phases',type=int,default=15)
    p.add_argument('--additional-fit',nargs=3,type=int,action='append',default=[],
                   metavar=('RADIAL','ANGLES','PHASES'))
    o=p.parse_args()
    if not (o.material_floor>.05*o.diameter_search and o.material_headroom>=0 and
            0<o.curvature_search<1/(.1*o.diameter_search) and 0<o.offset_search<2):
        raise ValueError('fixed final search guards must retain the stated goals')
    o.out.mkdir(parents=True,exist_ok=True)
    s=R.Space(o.shoulder,o.parent,o.spans,o.modes,o.time_degree)
    for name in ('material_floor','material_headroom','diameter_search','curvature_search','offset_search'):
        setattr(s,name,getattr(o,name))
    c=np.zeros(s.shape)
    if o.warm or o.observe:
        c=R.load_field(o.observe or o.warm,s,bool(o.observe))
    if o.inspect:
        R.differential(s,c,np.random.default_rng(1201260523).normal(size=c.shape)*.001)
        return
    if o.observe:
        grid=R.B.Grid(s,o.radial+17,o.angles+31,o.phases+6,.137,'independent-restoration')
        rows=[grid.evaluate(c)]
        mat=s.material(c)
        R.emit('independent-complete-feasibility-restoration-field',field=R.sha(c),
            observation=rows[0],material=mat,merit_components=components(s,rows,mat),
            final_geometric_search_passed=bool(R.geometry_ok(s,rows,mat)),
            **s.identity(),whole_continuous_proof=False)
        return
    grids=[R.B.Grid(s,o.radial+j,o.angles+k,o.phases+l,offset,name)
           for j,k,l,offset,name in ((0,0,0,.5,'restore-fit0'),
                                    (5,13,2,.231,'restore-fit1'),
                                    (11,25,4,.137,'restore-fit2'))]
    if o.include_independent_fit:
        grids.append(R.B.Grid(s,o.exchange_radial,o.exchange_angles,o.exchange_phases,
                            .137,'restore-former-independent'))
    for index,(nr,nu,nt) in enumerate(o.additional_fit):
        if min(nr,nu,nt)<2:
            raise ValueError('additional full material grids need positive resolution')
        grids.append(R.B.Grid(s,nr,nu,nt,.137,'restore-additional-'+str(index)))
    rows=[g.evaluate(c) for g in grids]
    mat=s.material(c)
    archive=R.save(o.out/'field-0.npz',s,c)
    R.emit('actual-complete-feasibility-restoration-start',field=R.sha(c),archive=archive,
        unknowns=s.size,rows=rows,material=mat,merit_components=components(s,rows,mat),
        all_metric_points_retained=True,all_time_angular_Cartesian_coefficients_free=True,
        fixed_final_geometry_targets=True,**s.identity(),whole_continuous_proof=False)
    accepted=0
    for iteration in range(o.steps):
        obs=[g.evaluate(c,True) for g in grids]
        best=None
        for reg,hot in ((.001,24.),(.02,8.),(.15,48.)):
            best=direction(C,grids,obs,c,reg,hot,o.iterations)
            if best is not None:
                break
        for grid,ob in zip(grids,obs,strict=True):
            grid.release_linear(ob)
        del obs
        gc.collect()
        if best is None:
            break
        _,c,rows,mat,merit,alpha,radius,exchange=best
        accepted+=1
        archive=R.save(o.out/('field-%d.npz'%accepted),s,c)
        R.save(o.out/'field.npz',s,c)
        R.emit('accepted-complete-feasibility-restoration-step',step=accepted,
            field=R.sha(c),archive=archive,rows=rows,material=mat,merit_components=merit,
            regularization=reg,hot=hot,alpha=alpha,contact_radius=radius,exchange=exchange,
            final_geometric_search_passed=bool(R.geometry_ok(s,rows,mat)),
            exact_nonlinear_convergence_certified=False,**s.identity(),
            whole_continuous_proof=False)
    archive=R.save(o.out/'field.npz',s,c)
    rows=[g.evaluate(c) for g in grids]
    mat=s.material(c)
    R.emit('complete-feasibility-restoration-terminal',accepted_restoration=accepted,
        field=R.sha(c),archive=archive,rows=rows,material=mat,
        merit_components=components(s,rows,mat),
        final_geometric_search_passed=bool(R.geometry_ok(s,rows,mat)),
        exact_nonlinear_convergence_certified=False,**s.identity(),
        whole_continuous_proof=False)
