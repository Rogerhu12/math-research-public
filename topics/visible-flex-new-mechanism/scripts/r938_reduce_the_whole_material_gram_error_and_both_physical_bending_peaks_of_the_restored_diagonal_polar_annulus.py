"""Release the entire free Cartesian annulus on one fixed rotational material metric."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_change_all_three_cartesian_fields_on_the_diagonal_shoulder_annulus_under_its_fixed_material_metric as vary
import r938_restart_the_saved_diagonal_cauchy_fields_and_reconstruct_one_tensor_hermite_negative_shoulder_at_original_material_labels as diagonal
import r938_continue_the_full_larger_negative_shoulder_to_half_arclength_and_replace_the_retired_flat_polar_reference as enlarged
import r938_complete_the_two_extended_diagonal_shoulder_developments_and_the_cartesian_annuli_on_the_frozen_half_arclength_reference as origin
joint=origin.joint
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
    def emit(name,data):print('AFFINE_DIAGONAL_POLAR',name,json.dumps(data,allow_nan=False),flush=True)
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
        r=.36;w=vary.Field(previous,model,op['knots'],op['frequencies']);y=np.zeros(w.size)
        forms.sites=joint.hot_sites
        doc['old_six_recovery']=err.tolist();doc['dimension']=w.size;save()
        def grid(spec):
            n,m,sh,zoom=spec
            x=np.unique(np.r_[np.linspace(0,1,n),model.rk,c.history[::9],w.knots,previous.left,previous.right,
                 previous.left+previous.cwidth*np.array([.09,.211,.45,.72,.92]),previous.right-previous.rwidth*np.array([.09,.211,.45,.72,.92]),
                 op['radial_peaks'],np.clip(np.array(op['radial_peaks'])[:,None]+zoom*np.array([-.0033,.0019,.0053])[None,:],0,1).ravel()])
            ap=np.array(op['angular_peaks'])
            phi=np.unique(np.r_[2*np.pi*(np.arange(m)+sh)/m,joint.orbit_angles(np.r_[0,np.pi/2,ap,ap+.0063*zoom,ap-.0091*zoom])])
            return vary.Grid(w,r,hard,(x,phi),(x,np.unique(np.r_[phi,2*np.pi*(np.arange(m)+sh+.19)/m])))
        work=grid(op['work']);guard=grid(op['guard']);work0,cache=work.read(y);guard0,_=guard.read(y)
        doc['initial']=[work0,guard0];emit('initial',doc['initial']);hist=[y.copy()]
        def train_bounds(grid,dx):
            F=w.values(grid.s,grid.ph,dx)
            return np.max(np.linalg.norm(F,axis=-1),axis=1)
        for i,weights in enumerate(op['weights']):
            rows=work.rows(y,cache);weights=np.asarray(weights);sg=np.array(op['trust'])*op['step_trust'][i]
            dx,log=vary.bounded_step(w,rows,weights,sg,op['l1'])
            maxjet=np.maximum(train_bounds(work,dx),train_bounds(guard,dx))
            frac=min(1.,float(np.min(sg/np.maximum(maxjet,1e-14))))
            dx*=frac;oldscore=vary.merit(work0,weights,r);gscore=vary.merit(guard0,weights,r)
            rec=dict(index=i,origin=hashlib.sha256(y.tobytes()).hexdigest(),direction=hashlib.sha256(dx.tobytes()).hexdigest(),
                     maximum_raw_six=maxjet.tolist(),fraction=frac,weights=weights.tolist(),linear=log,trials=[])
            if any(v['origin']==rec['origin'] and v['direction']==rec['direction'] for v in doc['steps']):break
            # Compare the actual eigenvalues, physical horizontal support and two directed rolling-ball measurements.
            best=None
            for amp in op['amplitudes']:
                trial=y+amp*dx;one,_=work.read(trial);two,_=guard.read(trial);score=vary.merit(two,weights,r)
                rec['trials'].append(dict(amp=amp,work=one,guard=two))
                if vary.merit(one,weights,r)>=oldscore-3e-7 or score>=gscore-3e-7:continue
                if two['curvature']>max(guard0['curvature']*1.025,1/r) or two['max_norm']>max(1.8,guard0['max_norm']+1e-5):continue
                if best is None or score<best[0]:best=(score,amp,trial)
            if best:
                y=best[2];rec['accepted']=best[1];hist.append(y.copy())
                work0,cache=work.read(y);guard0,_=guard.read(y)
            doc['steps'].append(rec);doc['controls']=object_('affine-diagonal-coefficient-history.npz',current=y,history=np.asarray(hist),last_direction=dx)
            save();emit('step',dict(i=i,took=rec.get('accepted'),frac=frac,base=rec['origin'],dir=rec['direction'],
                g=guard0['gram'],k=guard0['curvature'],ordered=guard0['ordered_balls'],xy=guard0['horizontal']))
            if len(doc['steps'])>=2 and all('accepted' not in a for a in doc['steps'][-2:]):break
        for i,spec in enumerate(op['held']):
            held=grid(spec);rep,cache=held.read(y);Z=cache[0]
            rep['object']=object_(f'complete-affine-diagonal-polar-annulus-{i}.npz',parent_sha256=zf['sha256'],collar_sha256=cf['sha256'],
                coefficients=y,knots=w.knots,frequencies_x=w.freq[0],frequencies_y=w.freq[1],frequencies_z=w.freq[2],
                material_x=held.s,material_u=held.ph,material_six=Z,normals=cache[1],measured_P=model.p(held.s)[0])
            doc['held'].append(rep);save();emit('independent',rep)
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
