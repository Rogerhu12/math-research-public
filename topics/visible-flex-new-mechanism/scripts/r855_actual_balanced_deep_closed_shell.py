"""R855 design, fixed-source refinement and paid active-shell continuation on the actual closed body."""
import json
import os
import time
from pathlib import Path
import numpy as np
from scipy.linalg import svd
from r851_native_paid_book import Book,ClockStop,aid,save_json,plain,sha
from r855_outer_positive_meridian_material import PaidOuter,radial_grid,T0
from r855_balanced_real_azimuthal_rays import control_net
from r855_balanced_enneper_world_source import Patch,package,unpack,prolong
from r855_true_material_lengths_and_all_six import physical,derivative
from r855_all_ring_intrinsic_distance_barrier import material
from r855_deep_marked_closed_shell import sample
from r855_deep_wall_physical_inequalities import geometry,operands,observations,geometric_columns

def grids(book,opt,stage,net,material):
    out=[]
    for policy,n,m in [('work',stage['work_r'],stage['work_phi']),
                         ('independent',stage['fine_r'],stage['fine_phi']),
                         ('shell',stage['shell_r'],stage['shell_phi'])]:
        # The finite world surface is identical on train, validation and shell grids.
        # Every metric evaluation retains the same finite primitive and true mark.
        id0=[stage['degree'],opt['design_degree'],policy,n,m,opt['tail_order'],opt['tail_shift']]
        # Separate material rows reuse exact previously requested radii at every level.
        t=book.unit('complete_material_coordinates',id0,lambda:radial_grid(n,policy,stage['degree'][2]+1))
        row=[material.at(v) for v in t]
        p=book.unit('literal_world_field_and_radial_basis',id0,lambda:package(
            Patch(t,np.arange(m if policy=='shell' else opt['mark_phi'])*(2*np.pi/(m if policy=='shell' else opt['mark_phi'])),stage['degree'],opt['design_degree'],net,np.array(row))))
        out.append((unpack(p),id0))
    return out

def public_metric(z):
    return {k:(v.tolist() if isinstance(v,np.ndarray) else v) for k,v in z.items() if k in
            ('peak','rms','component_peaks','witness','inverse_error','ideal_inverse_angle_error_bound',
             'mark_floor','curvature_angular_G_defect','meridian_target_on_this_lattice','meridian_length_error_max','meridian_length_range')}
def violation(rep):
    D=rep['diameter_at_sampled_material_all_phases'];tau=rep['radius_tested']
    return np.array([max(0.,tau*rep['sampled_max_curvature']-1),
        max(0.,max(x[0] if x is not None else 0. for x in rep['both_signs_worst'])-1),
        max(0.,-rep['all_relative_azimuths_mixed_disk_and_rim_sample_radii_minimum']/(2*tau*tau)),
        max(0.,.3*D/max(1.e-14,rep['actual_opposite_triangle_witness'])-1),max(0.,.03*D/tau-1),
        max(0.,2*tau/max(1.e-14,rep['marked_region_separation_for_sampled_moving_points_all_angles'])-1),
        max(0.,tau*tau*rep['designed_actual_absK_max_at_native_radii']-1),
        max(0.,-rep['crossing_distance_minimum_slack']/(2*tau))])
def summary(g,z,f,rank=None):
    return dict(work=public_metric(z),independent=public_metric(f),closed_shell=g,
                geometry_violations=violation(g).tolist(),spectral=rank)
def metric(book,grid,q):
    p,id0=grid
    return book.unit('marked_world_six_and_all_actual_gram',[id0,aid(q)],lambda:physical(p,q,2*np.pi*np.arange(id0[4])/id0[4]))
def state(book,grids,q,opt):
    w,f,h=grids;p,i=h
    z=metric(book,w,q);v=metric(book,f,q)
    g,rows,mesh,angles=geometry(book,p,q,i,opt['tau'],opt['rim_order'])
    return z,v,g,rows,mesh,angles
def geom_op(book,grids,q,mesh,angles,rows,opt):
    p,i=grids[2];key=[i,aid(q),rows,opt['rim_order']]
    return book.unit('labeled_physical_active_operands',key,lambda:operands(p,q,mesh,angles,rows,opt['rim_order']))
def vector(book,grid,q,metric_state,op,rows,opt):
    return book.unit('real_active_merit_rows',[grid[0][1],grid[2][1],aid(q),rows],lambda:
        np.r_[metric_state['residual']/np.sqrt(len(metric_state['residual'])),
        opt['geometry_weight']*observations(op,rows,opt['tau'])/np.sqrt(len(rows))])
def relative(a,b):
    return float(np.linalg.norm(a-b)/max(1.e-12,np.linalg.norm(a),np.linalg.norm(b)))
def compute_model(book,grid,q,s,op,rows,active,opt,checkpoint):
    w,f,h=grid;w,wi=w;h,hi=h
    z=s[0];key=[wi,hi,aid(q),active,rows]
    weights=(1/np.sqrt(len(z['residual'])),opt['geometry_weight']/np.sqrt(len(rows)))
    mats=[];size=opt['column_block']
    for aa in range(0,active,size):
        bb=min(aa+size,active)
        def column_block(aa=aa,bb=bb):
            A=derivative(w,q,z,aa,bb);B=geometric_columns(h,op,rows,opt['tau'],aa,bb)
            return np.vstack((weights[0]*A,weights[1]*B))
        mats.append(book.unit('full_cartesian_and_extrinsic_columns',key+[aa,bb],column_block))
    def whole():
        J=np.hstack(mats);lengths=np.linalg.norm(J,axis=0);scale=np.maximum(lengths,opt['min_column_scale'])
        # Householder QR of the actual rectangular J preserves small directions before the small SVD.
        Q,R=np.linalg.qr(J/scale,mode='reduced');U,D,V=svd(R,full_matrices=False,check_finite=True)
        return dict(scale=scale,Q=Q,U=U,D=D,V=V,shape=list(J.shape),lengths=lengths,
                    current_column_complement=np.sum(lengths==0))
    fac=book.unit('full_householder_operator_and_spectrum',key,whole)
    def direction():
        x=np.random.default_rng(855).normal(size=active)
        return x/np.linalg.norm(x)
    d=book.unit('independent_full_column_direction',key,direction)
    jd=book.unit('actual_independent_full_J_times_direction',key,lambda:sum(m@d[ii*size:ii*size+m.shape[1]] for ii,m in enumerate(mats)))
    base=vector(book,grid,q,z,op,rows,opt);errors=[];all_fd=[]
    nr=len(z['residual'])
    for step in opt['difference_steps']:
        vs=[]
        for sign in (-1,1):
            test=q.copy();test[:active]+=sign*step*d
            zz=metric(book,grid[0],test)
            # All physical labels stay fixed for this derivative test.
            yy=book.unit('original_labeled_world_perturbation',[hi,aid(test),rows],lambda:
                h.field(test)[0][:6,op['ij'][:,0],op['ij'][:,1]])
            ml=book.unit('true_meridian_length_lower_and_upper_ledger',[hi,aid(test[h.nfield:])],lambda:material(h,test))['central_observation']
            vec=book.unit('independent_directional_residual',[key,step,sign],lambda:
                np.r_[weights[0]*zz['residual'],weights[1]*observations(op,rows,opt['tau'],yy,ml)])
            vs.append(vec)
        fd=(vs[1]-vs[0])/(2*step);all_fd.append(fd)
        errors.append([relative(fd,jd),relative(fd[:nr],jd[:nr]),relative(fd[nr:],jd[nr:])])
    receipt=dict(rows=fac['shape'][0],columns=active,
                 singular_min=float(fac['D'][-1]),singular_max=float(fac['D'][0]),
                 machine_rank=int(np.sum(fac['D']>fac['D'][0]*max(fac['shape'])*np.finfo(float).eps)),
                 independent_errors=errors,original_zero_norm_columns=int(fac['current_column_complement']),
                 operator_key=sha(plain(key).encode()))
    checkpoint['last_operator']=receipt
    if any(min(x[k] for x in errors)>opt['difference_tolerance'] for k in range(3)):
        raise ArithmeticError('real fixed-label full J check: '+plain(errors))
    return base,fac,key,receipt
def snapshots(book,grid,q,opt):
    from types import SimpleNamespace
    raw,identity=grid[0]
    m=opt['snapshot_phi'];phi=np.arange(m)*2*np.pi/m
    tags=[]
    for alpha in opt['mesh_phases']:
        key=[identity,aid(q),m,alpha,opt['rim_order']]
        def make(alpha=alpha):
            shifted=np.mod(phi-alpha,2*np.pi)
            z=physical(raw,q,shifted);p=SimpleNamespace(t=raw.t,s=shifted)
            X,N,K,L,F=sample(p,dict(Y=z['six']),opt['rim_order'],alpha,static_angles=phi)
            return dict(vertices=X,faces=F,normals=N,labels=L,alpha=alpha,
                material_angles=phi,material_radial=raw.t,curvature=K,
                fixed_position_formula='Rz(alpha)F(t,phi-alpha); stationary cap at original labels')
        data=book.unit('whole_closed_mesh_at_fixed_material_labels',key,make)
        tags.append(dict(alpha=alpha,vertices=aid(data['vertices']),triangle_count=len(data['faces']),
                         members='whole_closed_mesh_at_fixed_material_labels'))
    return tags

def allowed(old,new,tiny):
    a,b=violation(old),violation(new)
    # Preserve every previously closed physical gate. While a gate is open the worst
    # violation must improve, with a componentwise trust filter for the other gates.
    if np.any((a<=tiny)&(b>tiny)) or np.any(b>a*1.03+tiny):return False
    return float(b.max())<float(a.max())*(1-1e-6)+tiny if a.max()>tiny else bool(b.max()<=tiny)

def solve(book,opt,checkpoint):
    root=book.root
    params=[opt['seed_angles'],opt['seed_meridian'],opt['tail_order'],opt['tail_shift']]
    material=PaidOuter(book,opt['tail_order'],opt['tail_shift'])
    net=control_net(*params,material.at(T0),book.unit)
    first=int(checkpoint.get('stage',0));q=None;prev=None;design=None
    frozen_file=root/'frozen-metric.json'
    if frozen_file.exists():
        meta=json.loads(frozen_file.read_text());design=np.asarray(meta['coefficients'])
        if aid(design)!=meta['identity']:raise ValueError('frozen metric bytes')
    if 'q' in checkpoint:
        q=np.asarray(checkpoint['q'])
        if aid(q)!=checkpoint['q_identity']:raise ValueError('checkpoint q bytes')
    for st,stage in enumerate(opt['stages']):
        if st<first:continue
        grid=grids(book,opt,stage,net,material);p=grid[0][0]
        if q is None:q=np.zeros(p.n)
        elif prev is not None:q=book.unit('exact_nested_all_old_columns',[prev,list(p.degree),aid(q)],lambda:prolong(q,prev,opt['design_degree'],p.degree))
        if not stage['select'] and design is None:
            design=q[p.nfield:].copy()
            save_json(root/'frozen-metric.json',{'coefficients':design.tolist(),'identity':aid(design),
                'metric_definition':'R855 exact positive outer W and central m0/R0 with named log basis',
                'full_family_alpha':[0.,float(np.pi/2)]})
        active=p.n if stage['select'] else p.nfield
        if design is not None and not np.array_equal(design,q[p.nfield:]):raise ValueError('frozen material changed')
        initial_it=int(checkpoint.get('iteration',0)) if st==first else 0
        for it in range(initial_it,stage['steps']+1):
            checkpoint.update(stage=st,iteration=it,q=q.tolist(),q_identity=aid(q),
                              frozen=None if design is None else aid(design),active_columns=active)
            save_json(root/'checkpoint.json',checkpoint)
            s=state(book,grid,q,opt);z,v,g,rows,mesh,angles=s
            checkpoint['readout']=summary(g,z,v);save_json(root/'checkpoint.json',checkpoint)
            if (st==0 and it==0) or (z['peak']<=1.e-6 and v['peak']<=1.e-6 and g['sampled_physical_pass']):
                checkpoint['material_meshes']=snapshots(book,grid,q,opt)
            if it==stage['steps'] or checkpoint.get('level_done')==st:break
            op=geom_op(book,grid,q,mesh,angles,rows,opt)
            base,fac,key,receipt=compute_model(book,grid,q,s,op,rows,active,opt,checkpoint)
            checkpoint['readout']['spectral']=receipt
            save_json(root/'checkpoint.json',checkpoint)
            found=False
            skipped=checkpoint.get('finished_trial_prefix',0);ordinal=0
            for mu in opt['dampings']:
                def getstep():
                    D=fac['D'];step=-(fac['V'].T@((D/(D*D+mu*mu))*(fac['U'].T@(fac['Q'].T@base))))/fac['scale']
                    return step*min(1.,opt['trust']/max(np.linalg.norm(step),1.e-16))
                dx=book.unit('actual_full_column_step',key+[mu],getstep)
                for back in range(opt['backtracks']):
                    ordinal+=1
                    if ordinal<=skipped:continue
                    test=q.copy();test[:active]+=2.**(-back)*dx
                    checkpoint['next_trial']=[mu,back,aid(test)]
                    try:
                        t=state(book,grid,test,opt);zt,vt,gt,_,mt,at=t
                        ot=geom_op(book,grid,test,mt,at,rows,opt)
                        vb=vector(book,grid,test,zt,ot,rows,opt)
                    except (ValueError,FloatingPointError) as ex:
                        checkpoint['last_rejection']=str(ex);checkpoint['finished_trial_prefix']=ordinal
                        save_json(root/'checkpoint.json',checkpoint);continue
                    if np.linalg.norm(vb)>=np.linalg.norm(base) or vt['rms']>max(v['rms']*1.04,1e-8) or vt['meridian_length_error_max']>v['meridian_length_error_max']*1.015+1e-7 or not allowed(g,gt,opt['geometry_tolerance']):
                        checkpoint['finished_trial_prefix']=ordinal
                        save_json(root/'checkpoint.json',checkpoint);continue
                    q=test;found=True
                    checkpoint['accepted'].append(dict(stage=st,iteration=it,q=aid(q),damping=mu,backtrack=back,
                         previous=s[0]['rms'],next=zt['rms'],independent_peak=vt['peak'],physical=violation(gt).tolist()))
                    checkpoint.update(q=q.tolist(),q_identity=aid(q),iteration=it+1,finished_trial_prefix=0,
                        next_trial=None,readout=summary(gt,zt,vt))
                    save_json(root/'checkpoint.json',checkpoint)
                    break
                if found:break
            if not found:
                checkpoint.update(level_done=st,finished_trial_prefix=0,next_trial=None)
                save_json(root/'checkpoint.json',checkpoint);break
        checkpoint['material_meshes']=snapshots(book,grid,q,opt)
        if not any(v['stage']==st for v in checkpoint['levels']):
            checkpoint['levels'].append(dict(stage=st,select=stage['select'],q=aid(q),readout=checkpoint.get('readout')))
        checkpoint['finished_trial_prefix']=0
        save_json(root/'checkpoint.json',checkpoint)
        prev=list(p.degree)
    return dict(completed_schedule=True,finite_candidate_only=True,continuous_qualification=False)

def main():
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--config',required=True);parser.add_argument('--request-path',required=True)
    args=parser.parse_args()
    opt=json.loads(Path(args.config).read_text())
    spec=json.loads(Path(args.request_path).read_text())
    root=Path('r855-paid-state')
    ident={'science':spec['scope']['scientific_bindings'],'config_sha':sha(Path(args.config).read_bytes())}
    book=Book(root,ident,opt['science_seconds'])
    cp_path=root/'checkpoint.json'
    cp=json.loads(cp_path.read_text()) if cp_path.exists() else {'accepted':[],'levels':[]}
    err=None
    try:report=solve(book,opt,cp)
    except ClockStop:report={'completed_schedule':False,'time_limit':True,'next_original_unit':book.next}
    except Exception as ex:
        err=ex;report={'completed_schedule':False,'failure':repr(ex),'next_original_unit':book.next}
    report.update(current=cp,identity=book.ident,new_units=book.saved,reused_original_reads=book.used,
                  scientific_seconds=book.sci,archive_io_seconds=book.io,wall_seconds=time.monotonic()-book.start,
                  no_ancestor_ODE_J_or_trials_replayed=True)
    save_json(root/'final.json',report);print('R855_FINAL '+plain(report),flush=True)
    if err is not None:raise err
if __name__=='__main__':main()
