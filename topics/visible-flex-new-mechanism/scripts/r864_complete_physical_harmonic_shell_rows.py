"""Fixed 336-column physical input with complete harmonic, material and closed-body rows."""
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid
from r851_marked_closed_shell import sample
from r859_complete_existing_shell_geometry import labeled
from r861_complete_normal_geodesic_shell_rows import Model as OriginalShell
from r861_fixed_arclength_reference_and_error import node_metric
from r864_clamped_physical_harmonic_pair import Space
from r864_physical_elliptic_factor_and_shape_responses import factor,column_block
from r864_physical_harmonic_Gram_and_twist import physical_rows,unrepaired_rows,twist_quadrature,unrestricted_degree
from r864_actual_fixed_label_inverse_and_six import meridian_preimages,material_jet
from r864_fixed_conformal_clock_and_radius import eval_piece


class Model:
    geometry=OriginalShell.geometry

    def __init__(self,book,world,coef,q0,opt,level,ref):
        self.book=book;self.world=world;self.coef=coef;self.q0=q0;self.opt=opt;self.level=level;self.ref=ref
        self.mat=SimpleNamespace(q=q0,design_degree=4,tail=SimpleNamespace(kind='R851'))
        self.breaks=np.unique(np.r_[np.linspace(0.,1.,level['radial_basis']+1),world.cut,.74,.63,.78])
        self.space=Space(self.breaks,level['band'],ref)
        self.quad=np.unique(np.r_[self.breaks,world.knots,.025,
                       1-(1-world.cut)*2.**(-np.arange(1,level['tail_rings']+1))])
        self.gt=np.unique(np.r_[0.,1.,world.cut,.7870063867460947,.7884615384615384,np.linspace(0.,1.,level['shell_r'])])
        self.gs=2*np.pi*np.arange(level['shell_angles'])/level['shell_angles']
        off=level['offset'];self.time=np.unique(np.r_[0.,1.,world.cut,.7870063867460947,.7884615384615384,
                                             (np.arange(level['material_r'])+off)/level['material_r']])
        self.phi=2*np.pi*(np.arange(level['material_phi'])+off)/level['material_phi']
        self.rv=np.unique(np.r_[self.time,.025,.74,.63,.78]);self.rs=self.phi
        self.cached={}

    def solution(self,q):
        key=aid(q)['sha256']
        if key not in self.cached:
            self.cached={key:factor(self.book,self.world,self.space,q,self.quad,self.level)}
        return self.cached[key]

    def derivative(self,q,cols):
        token,nodes,sol=self.solution(q)
        return column_block(self.book,self.world,q,cols,token,nodes,sol)

    def guard(self,q,k,scale):
        token,_,sol=self.solution(q)
        return self.book.unit('R864_full_rectangle_harmonic_coordinate_degree_estimate',token+[k,scale],
               lambda:unrestricted_degree(self.space,sol['c'],k,scale,depth=self.level['degree_depth']))

    def scalar_fields(self,q,cols,k,scale):
        token,nodes,sol=self.solution(q);dc=self.derivative(q,cols);c=sol['c']
        tag=token+[list(cols),int(k),float(scale),aid(self.rv),aid(self.rs)]
        def read():
            z=physical_rows(self.book,self.space,self.world,q,c,dc,scale,self.rv,self.rs,k,cols)
            raw=unrepaired_rows(self.book,self.space,self.world,q,c,dc,self.rv,self.rs,k,cols)
            r,s,w=nodes[:3];weights=w.reshape(len(r),len(s)).sum(axis=1)/(2*np.pi)
            twist,dt=twist_quadrature(self.book,self.space,self.world,q,c,dc,r,weights,cols,k)
            bodyA=float(sol['weights']@sol['area']/(2*np.pi))
            interval=[a/b for a,b in self.ref['area_over_2pi_bounds']]
            guard=self.guard(q,k,scale)
            beta_s=raw['beta'][:,1].reshape(len(self.rv),len(self.rs))
            return dict(radial_energy_over_2piB=sol['radial_energy_over_2piB'],
                 hard_rim_mean_beta_s=[float(np.mean(beta_s[0])),float(np.mean(beta_s[-1]))],repaired=z,original=raw,actual_twist=twist,twist_columns=dt,
                 surface_area_over_2pi=bodyA,true_target_area_over_2pi=interval,
                 shape_condition=sol['condition'],inversion_domain=guard,integer_energies=sol['nearest_integer_energies'],
                 full_spectrum_of_stiffness=sol['eigen'],actual_factor_residual=sol['original_equation_residual'])
        return self.book.unit('R864_all_actual_coframe_eikonal_and_full_twist_rows',tag,read)

    def labels(self,q,cols,k,scale,times,phi):
        token,_,sol=self.solution(q);dc=self.derivative(q,cols);c=sol['c'];records=[]
        t=np.asarray(times,float)
        metric=np.asarray([np.mean(node_metric(self.book,self.mat,self.coef,z),axis=1) for z in t])
        key=token+[int(k),float(scale),aid(t)]
        for angle in phi:
            line_key=key+[float(angle)]
            coords,proof=self.book.unit('R864_inverted_same_physical_two_coordinate_meridian',line_key,
                    lambda:meridian_preimages(self.space,c,scale,k,t,float(angle)))
            def read():
                rows=[]
                for r,pair,target in zip(t,coords,metric,strict=True):
                    args=(self.space,self.world,q,c,dc,k,scale,float(r),float(angle),pair,cols,*target)
                    data=material_jet(*args)
                    if cols and (self.world.at_physical_knot(pair[0]) or np.any(pair[0]==self.ref['t'][1:-1])
                                 or np.any(pair[0]==self.breaks[1:-1])):
                        data['other_spatial_and_coordinate_six_columns']=material_jet(*args,side='left')['six_columns']
                    rows.append(data)
                return rows
            rr=self.book.unit('R864_complete_material_six_and_Gram_on_fixed_original_world_labels',
                              line_key+[list(cols)],read);records.append((rr,proof))
        body=np.transpose(np.asarray([[m['six'] for m in rr] for rr,_ in records]),(2,1,0,3))
        values=np.asarray([[m['gram'] for m in rr] for rr,_ in records])
        d=np.asarray([[m['gram_columns'] for m in rr] for rr,_ in records])
        eta=np.asarray([[m['eta'] for m in rr] for rr,_ in records])
        i,j=np.unravel_index(np.argmax(eta),eta.shape)
        rep=dict(worst_eta=float(eta[i,j]),rms=float(np.linalg.norm(values)/np.sqrt(values.size)),
                 worst_t=float(t[j]),worst_phi=float(phi[i]),
                 max_actual_inverse_residual=max(v[1]['residual'] for rr,steps in records for v in steps),
                 actual_hard_rim_positions=[aid(body[0,0]),aid(body[0,-1])])
        return values.reshape(-1),d.reshape(values.size,len(cols)),rep,body

    def evaluate(self,q,cols,k,scale,geo,tags):
        token,_,sol=self.solution(q);tag=token+[list(cols),k,scale,geo['key'],tags,aid(self.phi),aid(self.time)]
        def run():
            guard=self.guard(q,k,scale)
            if not guard['full_numerical_degree_guard']:raise ValueError('whole candidate chart positive determinant unresolved: '+str(guard))
            z=self.scalar_fields(q,cols,k,scale);o,raw=z['repaired'],z['original'];n=o['R'].shape[0]
            v,d,rep,_=self.labels(q,cols,k,scale,self.time,self.phi)
            y,dy=labeled(self.book,self.world,q,self.gt,self.gs,geo,self.level['rim_order'],self.opt['radius'],tags,cols)
            foot=geo['valley'];tau=24*(foot['conservative_ratio']+.015)
            y=np.r_[y,np.logaddexp(0.,tau)/24];idy=np.asarray(cols,int)
            dy=np.vstack([dy,np.exp(-np.logaddexp(0.,-tau))*foot['all_raw_ratio_columns'][idy]])
            m=self.opt['geometry_weight'];f=np.sqrt(n);f2=self.opt['Gram_weight']/np.sqrt(len(self.phi)*len(self.time))
            rr=np.r_[raw['rows'].ravel()/f,o['R'].ravel()/f,z['actual_twist'],f2*v,m*y]
            J=np.vstack([raw['columns'].reshape(raw['rows'].size,len(cols))/f,o['J'].reshape(o['R'].size,len(cols))/f,
                         z['twist_columns'][None,:],f2*d,m*dy])
            return rr,J,dict(L2=float(np.linalg.norm(rr)),winding=int(k),fraction=float(scale),material=rep,
                         native_radii_potential_peak=o['peak'],potential_range=raw['potential_range'],
                         original_raw_determinant_min=float(np.min(raw['full_cross_jacobian'])),
                         twist=z['actual_twist'],domain=z['inversion_domain'],stiffness_condition=z['shape_condition'],
                         full_energy_candidates=z['integer_energies'],source_area_over_2pi=z['surface_area_over_2pi'],
                         target_area_over_2pi=z['true_target_area_over_2pi'],radial_energy_over_2piB=z['radial_energy_over_2piB'],
                         hard_rim_mean_beta_s=z['hard_rim_mean_beta_s'])
        return self.book.unit('R864_complete_harmonic_eikonal_and_material_equations',tag,run)


def choose_chart(work,fine,q):
    a=work.solution(q)[2];b=fine.solution(q)[2]
    candidates=sorted(set([row[0] for sol in (a,b) for row in sol['nearest_integer_energies']]))
    def energy(z,j):
        rows=z['nearest_integer_energies'];return min((row[1] for row in rows if row[0]==j),default=np.inf)
    ordered=sorted(candidates,key=lambda j:(sum(energy(s,j) for s in (a,b)),energy(a,j),j))
    checks=[]
    for k in ordered:
        for step in range(23):
            scale=2.**(-step);o=work.guard(q,k,scale);p=fine.guard(q,k,scale)
            checks.append(dict(winding=k,scale=scale,work=o,independent=p))
            if o['full_numerical_degree_guard'] and p['full_numerical_degree_guard']:return int(k),scale,checks
    return None,None,checks


def cross_grid_material(work,fine,q,k,scale):
    tag=[work.solution(q)[0],fine.solution(q)[0],k,scale,aid(fine.time),aid(fine.phi)]
    def measure():
        ok=work.guard(q,k,scale)['full_numerical_degree_guard'] and fine.guard(q,k,scale)['full_numerical_degree_guard']
        if not ok:raise ValueError('a full determinant guard failed at common material labels')
        r,_,a,Y=work.labels(q,[],k,scale,fine.time,fine.phi)
        _,_,b,Z=fine.labels(q,[],k,scale,fine.time,fine.phi)
        norm=np.linalg.norm(Y-Z,axis=-1)
        report=dict(same_work_map_independent_eta=a['worst_eta'],same_work_map_independent_rms=a['rms'],
                    independent_reconstructed_map_eta=b['worst_eta'],independent_material_grid_change_in_six=
                    np.max(norm,axis=(1,2)).tolist(),finite_work_chart_positive=True)
        return dict(report=report,work_six=Y,independent_six=Z,work_Gram=r)
    return work.book.unit('R864_same_work_harmonic_chart_on_independent_material_labels',tag,measure)['report']


def snapshots(model,q,k,scale,phases,n):
    phi=2*np.pi*np.arange(n)/n;ans=[]
    for alpha in phases:
        tag=[model.solution(q)[0],k,scale,float(alpha),aid(phi),aid(model.gt)]
        def pose():
            moving=np.mod(phi-alpha,2*np.pi)
            _,_,read,Y=model.labels(q,[],k,scale,model.gt,moving)
            P,N,K,L,F=sample(SimpleNamespace(t=model.gt,s=moving),{'Y':Y},model.level['rim_order'],
                             phase=float(alpha),static_angles=phi)
            return dict(P=P,N=N,K=K,L=L,F=F,t=model.gt,phi=phi,phase=alpha,material=read)
        z=model.book.unit('R864_actual_complete_shell_at_original_material_labels_and_phase',tag,pose)
        ans.append(dict(phase=alpha,points=aid(z['P']),faces=aid(z['F'])))
    return ans
