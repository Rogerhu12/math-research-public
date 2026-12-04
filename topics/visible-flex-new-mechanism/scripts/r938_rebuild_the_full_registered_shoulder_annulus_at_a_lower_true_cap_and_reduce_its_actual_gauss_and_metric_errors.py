"""Release the entire free Cartesian annulus on one fixed rotational material metric."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_change_all_three_cartesian_fields_on_the_diagonal_shoulder_annulus_under_its_fixed_material_metric as vary
import r938_restart_the_saved_diagonal_cauchy_fields_and_reconstruct_one_tensor_hermite_negative_shoulder_at_original_material_labels as diagonal
import r938_continue_the_full_larger_negative_shoulder_to_half_arclength_and_replace_the_retired_flat_polar_reference as enlarged
import r938_complete_the_two_extended_diagonal_shoulder_developments_and_the_cartesian_annuli_on_the_frozen_half_arclength_reference as origin
joint=origin.joint
import r938_measure_and_vary_the_actual_two_sided_penetration_depth_on_the_full_material_annulus_after_a_circumference_change as contact
import r938_restore_the_prescribed_circumference_on_complete_physical_latitudes_using_positive_chord_densities_and_their_actual_radial_two_jets as arcs
import r938_vary_the_two_forward_material_labels_and_localized_cartesian_bends_of_the_full_half_shoulder_annulus_together as direct
import r938_apply_registered_chord_length_constraints_to_both_physical_endpoints_and_both_inverse_material_coordinates as pairs
import r938_check_the_two_material_spline_rows_on_every_angular_cell_and_keep_nonlocal_spatial_chord_witnesses_in_the_fit as whole
import r938_translate_the_entire_hard_polar_disk_and_fit_the_gauss_curvature_of_the_lower_registered_annulus as lower
forms=vary.forms

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['operator'];src=Path(sys.argv[2]);out=Path(sys.argv[3])
    start=time.perf_counter_ns();doc=dict(status='entered',steps=[],held=[])
    def object_(name,**values):
        f=out/name;np.savez_compressed(f,**values)
        return dict(name=name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        t=out/'pending.json';t.write_text(json.dumps(doc,allow_nan=False)+'\n');t.replace(out/'summary.json')
    def emit(name,data):print('LOWER_CAP_COMPLETE_ANNULUS',name,json.dumps(data,allow_nan=False),flush=True)
    try:
        zf=op['parent_world'];cf=op['collar'];o=src/zf['name']
        assert hashlib.sha256(o.read_bytes()).hexdigest()==zf['sha256']
        with np.load(o) as z:
            d={k:z[k] for k in ['parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights']}
            modes={k:z[k].tolist() for k in ['shape_knots','label_knots','angle_widths','modes']}
            widths=z['widths'];aw=float(z['axis_width']);s0=float(z['scale']);samples=int(z['axis_samples'])
            co=z['parent_control'];extension=float(z['extension']);q0=float(z['hyperbolic_q']);ret=float(z['return_at'])
            xjoin=z['join'];gamma=float(z['gamma']);spect=int(z['spectrum'])
            assert str(z['collar_sha256'])==cf['sha256']
            xx,uu=z['material_x'],z['material_u'];ids=np.linspace(0,len(xx)*len(uu)-1,151,dtype=int)
            rx,ru=xx[ids//len(uu)],uu[ids%len(uu)];W0=z['material_six'][:,ids]
        cb=src/cf['name'];assert hashlib.sha256(cb.read_bytes()).hexdigest()==cf['sha256']
        c=diagonal.Collar.__new__(diagonal.Collar)
        with np.load(cb) as z:
            c.history=z['x'];c.u=z['u'];c.rho=z['rho'];c.rhot=z['rhot'];c.source=z['initial_six'];c.raw=z['radial_position_velocity_acceleration']
            c.L=float(z['L']);c.n=len(c.u);c.prepare()
        with np.load(src/op['restart']) as z:
            nu=z['u'];A=z['native_six_physical_jets'];ui=z['registered_u'];ai=z['registered_six_physical_jets']
        b,q,h,H,L=d['parameters'][:5];cu=2*np.pi*np.arange(op['cap_angles'])/op['cap_angles'];ca=joint.geom.cap_six(b/h,h,H,h*q,cu)
        oldmodel=joint.shell.Model(d);model=enlarged.Radius(oldmodel,extension,q0,ret)
        base=joint.FixedWorld(oldmodel,joint.geom.Edge(nu,A),joint.geom.Edge(cu,ca),widths,aw,s0,samples)
        old=joint.JointWorld(base,oldmodel,modes);previous=enlarged.Whole(c,model,old,co,xjoin[1],gamma,spect)
        err=abs(previous.evaluate(rx,ru)-W0).max(axis=(1,2));assert max(err)<2e-7,err
        hard=joint.assemble_cloud(src,op,d)
        x,u=np.meshgrid(np.linspace(0,model.xh,19),2*np.pi*(np.arange(191)+.373)/191,indexing='ij')
        Z=c.evaluate(x.ravel(),u.ravel());N=np.cross(Z[2],Z[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        hard=(np.vstack((hard[0],Z[0])),np.vstack((hard[1],N)))
        pr=op['affine_parent'];pf=src/pr['name'];assert hashlib.sha256(pf.read_bytes()).hexdigest()==pr['sha256']
        with np.load(pf) as z:
            pk=z['knots'];fre=[z['frequencies_'+k] for k in ('x','y','z')];yy=z['coefficients']
            ax=z['material_x'];au=z['material_u'];test=np.linspace(0,len(ax)-1,87,dtype=int);frozen=z['material_six'][:,test]
        old_update=vary.Field(previous,model,pk,fre)
        class Fixed:
            def evaluate(self,x,u):return old_update.physical(x,u,yy)
        actual=Fixed();err2=abs(actual.evaluate(ax[test],au[test])-frozen).max(axis=(1,2))
        assert max(err2)<2e-7,err2
        r=.36;forms.sites=joint.hot_sites
        par=op['circumference_parent'];path=src/par['name'];assert hashlib.sha256(path.read_bytes()).hexdigest()==par['sha256']
        with np.load(path) as f:
            pk=f['knots'];freq=[f['frequencies_'+k] for k in ('x','y','z')];keep=f['coefficients'];amp0=float(f['active_amplitude'])
            window=f['correction_window'];rad=int(f['chord_partition'])
            ix=np.linspace(0,len(f['material_x'])-1,147,dtype=int)
            px=f['material_x'][ix];pu=f['material_u'][ix];pW=f['material_six'][:,ix]
        reg=arcs.Registered(actual,model,window,rad,amp0)
        earlier=vary.Field(reg,model,pk,freq)
        class Saved:
            def evaluate(self,x,u):return earlier.physical(x,u,keep)
        body=Saved();err3=abs(body.evaluate(px,pu)-pW).max(axis=(1,2))
        assert max(err3)<2e-7,err3
        unit=op['depth_scale']
        doc.update(old_six_recovery=err.tolist(),affine_six_recovery=err2.tolist(),
                   circumference_six_recovery=err3.tolist(),previous_amplitude=amp0)
        def grid(w,spec):
            n,m,sh,zoom=spec
            x=np.unique(np.r_[np.linspace(0,1,n),model.rk,c.history[::13],w.knots,window,previous.left,previous.right,
                 previous.left+previous.cwidth*np.array([.11,.38,.72,.91]),previous.right-previous.rwidth*np.array([.11,.38,.72,.91]),
                 op['radial_peaks'],np.asarray(op['comparison']['saved_positions'])[:,[0,2]].ravel(),np.clip(np.array(op['radial_peaks'])[:,None]+zoom*np.array([-.0041,.0023])[None,:],0,1).ravel()])
            ap=np.r_[op['angular_peaks'],np.asarray(op['comparison']['saved_positions'])[:,[1,3]].ravel()]
            phi=np.unique(np.r_[2*np.pi*(np.arange(m)+sh)/m,joint.orbit_angles(np.r_[0,np.pi/2,ap,ap+.008*zoom,ap-.0093*zoom])])
            g=lower.Grid(w,r,hard,(x,phi),(x,np.unique(np.r_[phi,2*np.pi*(np.arange(m)+sh+.19)/m])),comparison=op['comparison'],gauss_weight=op['gauss_weight'])
            g.depth_scale=unit;return g
        def measures(grid,rep,cache,position):
            X=cache[7];p=model.p(grid.x)[0]
            f=np.einsum('ni,ni->n',X[1],X[2])/(L*p)
            a=np.sum(X[1]**2,axis=1)/L**2-1;b=np.sum(X[2]**2,axis=1)/p**2-1
            core=(grid.x>=window[1])&(grid.x<=window[2])
            return dict(g=rep['gram'],gauss=rep['gauss_difference'],gauss_site=rep['gauss_site'],polar_wrong=rep['polar_wrong_sign'],registered_gaps=rep['chord_gaps'],curvature=rep['curvature'],horizontal=rep['horizontal'],R=rep['max_norm'],
                metric_entries=[float(np.max(abs(z))) for z in (a,f,b)],inner_angular=float(max(abs(b[core]))),
                actual_pairs=[row for row,_ in contact.deep_pairs(grid,cache,1)],
                position=position)
        w=direct.Joint(body,model,op['knots'],op['shape_centers'],op['shape_width'],op['material_knots'],op['label_modes'])
        parent=op['spatial_label_parent'];fpath=src/parent['name']
        assert hashlib.sha256(fpath.read_bytes()).hexdigest()==parent['sha256']
        with np.load(fpath) as f:
            y=f['coefficients'];ix=np.linspace(0,len(f['working_x'])-1,104,dtype=int)
            tx=f['working_x'][ix];tu=f['working_u'][ix];Q=f['working_six'][:,ix];M=f['material_six'][:,ix]
            R,A=f['material_x_jet'][:,ix],f['material_u_jet'][:,ix]
            assert np.array_equal(w.knots,f['shape_knots']) and np.array_equal(w.centers,f['shape_centers']) and w.width==f['shape_width']
        assert len(y)==w.size
        readback=w.actual_material(tx,tu,y)
        err4=[np.max(abs(w.physical(tx,tu,y)-Q),axis=(1,2)).tolist(),
              np.max(abs(readback[0]-M),axis=(1,2)).tolist(),np.max(abs(readback[2]-R),axis=1).tolist(),np.max(abs(readback[3]-A),axis=1).tolist()]
        assert max(max(e) for e in err4)<2e-7,err4
        doc['full_parent_recovery']=err4
        fixed_left_points=Z[0].copy();fixed_left_normals=N.copy()
        def pose(height,edge):
            dnew=dict(d);dnew['parameters']=d['parameters'].copy();dnew['parameters'][3]=height
            hw=joint.assemble_cloud(src,op,dnew)
            return (lower.Lowered(body,height-float(H),edge),
                    (np.vstack((hw[0],fixed_left_points)),np.vstack((hw[1],fixed_left_normals))))
        gw=op['gauss_weight']
        def merit(rep,weights):
            return lower.score(rep,np.asarray(weights),r,unit,op['comparison']['unit'],gw)
        candidates=[]
        for hn,edge in op['heights_and_windows']:
            w.base,hard=pose(hn,edge)
            trial=grid(w,op['pose_grid']);rep,cache=trial.read(y)
            quality=merit(rep,op['pose_weights'])
            candidates.append((quality,hn,edge))
            row=dict(H=hn,window=edge,score=quality,measured=measures(trial,rep,cache,amp0))
            doc.setdefault('poses',[]).append(row);save();emit('pose',row)
        _,hn,edge=min(candidates,key=lambda q:q[0])
        w.base,hard=pose(hn,edge);doc['selected_height']=hn;doc['height_window']=edge
        io=2*np.pi*(np.arange(397)+.293)/397
        right=joint.geom.cap_six(b/h,h,hn,h*q,io)*np.array([1,L,1,L*L,L,1])[:,None,None]
        left=ai*np.array([1,L,1,L*L,L,1])[:,None,None]
        actual_R=w.actual_material(np.ones_like(io),io,y)[0]
        actual_L=w.actual_material(np.zeros_like(ui),ui,y)[0]
        doc['endpoint_six_errors']=[np.linalg.norm(actual_L-left,axis=-1).max(axis=1).tolist(),
                                      np.linalg.norm(actual_R-right,axis=-1).max(axis=1).tolist()]
        # This test uses the actual operator on the new clock and physical position at the same working point.
        sx=np.linspace(.1831,.9117,33);su=np.mod(.739+np.arange(33)*.4657,2*np.pi)
        dz=1.7e-7
        qx=w.labels(sx,su,y)[0][0];k,dk=lower.target(model,qx)
        gp=lower.target(model,qx+dz)[0];gm=lower.target(model,qx-dz)[0]
        doc['target_derivative_check']=float(np.max(abs((gp-gm)/(2*dz)-dk)))
        assert doc['target_derivative_check']<2e-5,doc['target_derivative_check']
        guarder=whole.Chart(w);doc['initial_chart']=guarder.read(y)
        # This finite difference tests material derivatives on the actual archived world, including P(q).
        px=np.linspace(.19,.88,23);pu=(np.arange(len(px))*1.139+.192)%(2*np.pi)
        rng=np.random.default_rng(497);v=rng.normal(size=w.size)/np.sqrt(w.size)
        v[w.ns:]*=.15
        hfd=2e-6
        _,_,C=w.material(px,pu,y,True)
        left=w.material(px,pu,y-hfd*v)[0][1:3];right=w.material(px,pu,y+hfd*v)[0][1:3]
        doc['maximum_centered_material_column_error']=float(np.max(abs((right-left)/(2*hfd)-C@v)))
        assert doc['maximum_centered_material_column_error']<2e-6,doc['maximum_centered_material_column_error']
        doc['dimensions']=[w.ns,w.nx,w.nu]
        work=grid(w,op['work']);guard=grid(w,op['guard']);work0,cache=work.read(y);guard0,cc=guard.read(y)
        doc['initial']=[measures(work,work0,cache,amp0),measures(guard,guard0,cc,amp0)];emit('initial',doc['initial']);hist=[y.copy()]
        def train_bounds(grid,dx):
            F=w.values(grid.s,grid.ph,dx)
            return np.max(np.linalg.norm(F,axis=-1),axis=1)
        for i,weights in enumerate(op['weights']):
            rows=work.rows(y,cache);weights=np.asarray(weights);sg=np.array(op['trust'])*op['step_trust'][i]
            dx,log=direct.solve(w,rows,weights,sg,op['label_limits'],op['l1'])
            maxjet=np.maximum(train_bounds(work,dx),train_bounds(guard,dx))
            frac=min(1.,float(np.min(sg/np.maximum(maxjet,1e-14))))
            dx*=frac
            change=guarder.read(dx)['lipschitz_upper']
            extra=min(1.,op['label_step_bound']/max(change,1e-15))
            assert extra>0
            dx*=extra;oldscore=merit(work0,weights);gscore=merit(guard0,weights)
            rec=dict(index=i,origin=hashlib.sha256(y.tobytes()).hexdigest(),direction=hashlib.sha256(dx.tobytes()).hexdigest(),
                     maximum_raw_six=maxjet.tolist(),fraction=frac,chart_fraction=extra,label_step=change*extra,weights=weights.tolist(),linear=log,trials=[])
            if any(v['origin']==rec['origin'] and v['direction']==rec['direction'] for v in doc['steps']):break
            # Compare the actual eigenvalues, physical horizontal support and two directed rolling-ball measurements.
            best=None
            for amp in op['amplitudes']:
                trial=y+amp*dx;bounds=guarder.read(trial)
                if min(bounds['determinant_lower'],bounds['radial_derivative_lower'],bounds['angular_derivative_lower'])<.29:
                    rec['trials'].append(dict(amp=amp,rejected_chart=bounds));continue
                one,_=work.read(trial);two,_=guard.read(trial);score=merit(two,weights)
                rec['trials'].append(dict(amp=amp,work=one,guard=two))
                if merit(one,weights)>=oldscore-3e-7 or score>=gscore-3e-7:continue
                if two['curvature']>max(guard0['curvature']*1.035,1/r) or two['max_norm']>max(1.8,guard0['max_norm']+1e-5):continue
                if best is None or score<best[0]:best=(score,amp,trial)
            if best:
                y=best[2];rec['accepted']=best[1];rec['global_chart_bound']=guarder.read(y);hist.append(y.copy())
                work0,cache=work.read(y);guard0,_=guard.read(y)
            doc['steps'].append(rec);doc['controls']=object_('lower-cap-spatial-and-label-controls.npz',current=y,history=np.asarray(hist),last_direction=dx)
            save();emit('step',dict(i=i,took=rec.get('accepted'),frac=frac,base=rec['origin'],dir=rec['direction'],
                g=guard0['gram'],k=guard0['curvature'],gauss=guard0['gauss_difference'],ordered=guard0['ordered_balls'],xy=guard0['horizontal'],gaps=guard0['chord_gaps']))
            if len(doc['steps'])>=3 and all('accepted' not in a for a in doc['steps'][-3:]):break
        for i,spec in enumerate(op['held']):
            held=grid(w,spec);rep,cache=held.read(y);Z=cache[0]
            rep['detailed']=measures(held,rep,cache,amp0)
            trueZ,mdet,radial,phase=w.actual_material(held.s,held.ph,y)
            reverse=forms.pull(trueZ,radial,phase)
            rep['inverse_two_jet_residual']=abs(reverse-Z).max(axis=(1,2)).tolist()
            rep['centered_radius_diameter_witness']=2*float(rep['max_norm'])
            rep['assumed_reach_from_antipodes']=float(rep['max_norm'])/5
            rep['global_chart_boxes']=guarder.read(y)
            rep['material_label_range']=[float(mdet.min()),float(mdet.max())]
            rep['material_metric_site']=[
                float(t[0,0]) for t in w.labels(np.asarray(rep['gram_site'][:1]),np.asarray(rep['gram_site'][1:]),y)]
            assert max(rep['inverse_two_jet_residual'])<2e-9,rep['inverse_two_jet_residual']
            rep['object']=object_(f'complete-lower-cap-spatial-and-material-annulus-{i}.npz',parent_sha256=par['sha256'],joint_parent_sha256=parent['sha256'],
                coefficients=y,pole_height=hn,source_height=H,translation_window=edge,shape_knots=w.knots,shape_centers=w.centers,shape_width=w.width,label_knots=np.asarray(op['material_knots']),
                label_modes=np.asarray(op['label_modes']),working_x=held.s,working_u=held.ph,working_six=Z,
                material_x_jet=radial,material_u_jet=phase,material_six=trueZ,normals=cache[1],measured_P=model.p(radial[0])[0])
            doc['held'].append(rep);save();emit('independent',rep)
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
