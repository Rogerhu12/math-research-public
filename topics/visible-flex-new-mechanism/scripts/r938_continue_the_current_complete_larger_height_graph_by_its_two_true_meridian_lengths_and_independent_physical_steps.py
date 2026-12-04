"""Continue one actual complete Cartesian graph on the marked larger waist, retaining both true end two-jets."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as graph
import r938_change_the_true_two_mirror_lengths_and_local_bending_on_the_larger_waist_with_a_fresh_material_diffeomorphism as core

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());arena=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    o=cfg['operator'];start=time.perf_counter_ns();doc=dict(status='entered',stages=[])
    def plain(v):
        if isinstance(v,dict):return {k:plain(t) for k,t in v.items()}
        if isinstance(v,(list,tuple)):return [plain(t) for t in v]
        if isinstance(v,np.ndarray):return plain(v.tolist())
        if isinstance(v,np.generic):return v.item()
        return v
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;tmp=out/'next.json'
        tmp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def emit(k,g):print('LARGER_REGISTERED_MIRROR_LENGTHS',k,json.dumps(plain(g),allow_nan=False),flush=True)
    def arc(k,**arrays):
        p=out/k;np.savez_compressed(p,**arrays)
        with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        return dict(name=k,bytes=p.stat().st_size,sha256=sha)
    save()
    try:
        with np.load(arena/o['restart']) as f:orig=f['native_six_physical_jets'];old_u=f['u'];left=graph.Edge(old_u,orig);cu=f['registered_u'];cr=f['registered_six_physical_jets']
        with np.load(arena/cfg['parent_definition']['name']) as f:
            design=f['design'];S,h,r=f['S_h_r'];cut,H,L=design[:3];u0=graph.PER*np.arange(int(f['cap_native']))/int(f['cap_native'])
            cap=graph.cap_six(S,h,H,cut,u0);right=graph.Edge(u0,cap)
            parent=graph.Cylinder(left,right,L,design[3:5],f['phase_width'],f['density_width'],design[5:])
            clock=BPoly(f['metric_logbernstein'],f['metric_knots'])
        with np.load(arena/cfg['previous_actual']['name']) as f:
            old=f['parameters']
            world=core.Composed(parent,clock,o['controls'],o['harmonics'],old,o['local_control_knots'])
            y=world.start.copy()
            xx,uu=np.meshgrid(f['x'][1::19],f['u'][2::41],indexing='ij')
            test=world.material(xx.ravel(),uu.ravel(),y)[0].reshape(6,*xx.shape,3)
            repeat=np.max(abs(test-f['registered_six'][:,1::19,2::41]),axis=(1,2,3))
            if repeat.max()>1e-8:raise ValueError('Saved six and the starting Cartesian graph disagree')
        hard=[[],[]]
        for k in o['cloud_stations']:
            with np.load(arena/f'larger-shoulder-16384-station-{k:03}.npz') as f:
                hard[0].append(f['frame'][0,::o['cloud_stride']]);hard[1].append(-f['frame'][3,::o['cloud_stride']])
        b,u=np.meshgrid(cut*np.linspace(0,1,16)[1:],np.arange(233)*graph.PER/233,indexing='ij')
        P=graph.cap_six(S,h,H,b,u);N=np.cross(P[2],P[1]);N/=np.linalg.norm(N,axis=-1)[...,None]
        hard[0].extend((P[0].reshape(-1,3),np.array([[0.,0.,H]])));hard[1].extend((N.reshape(-1,3),np.array([[0.,0.,1.]])))
        hard=tuple(np.vstack(q) for q in hard)
        def layout(spec):
            n,m,shift=spec
            xx=np.unique(np.r_[np.linspace(0,1,n),o['controls'],.285,.3453,.64,.88])
            u=np.unique(np.r_[graph.PER*(np.arange(m)+shift)/m,np.arange(4)*np.pi/2,.28504,.421719])
            return xx,u
        layouts=[core.MirrorLayout(world,r,hard,layout(a),layout(b)) for a,b in o['layouts']]
        edges=np.unique(np.r_[o['controls'],o['local_control_knots'][0]])
        for layout0,order in zip(layouts,[15,24]):layout0.install(edges,order)
        train,ind=layouts
        q=np.sin(np.arange(world.size)+.72);q/=np.linalg.norm(q);eps=3e-6
        t=np.array([.035,.127,.334,.57,.769,.941]);u=np.array([.14,.53,1.12,2.31,3.7,4.81])
        _,C=world.physical(t,u,y,True);delta=(world.physical(t,u,y+eps*q)-world.physical(t,u,y-eps*q))/(2*eps)
        _,_,M=world.material(t,u,y,True);deltaM=(world.material(t,u,y+eps*q)[0][1:3]-world.material(t,u,y-eps*q)[0][1:3])/(2*eps)
        _,Am=ind.arcs.read(world,y,True)
        df=(ind.arcs.read(world,y+eps*q)[0]-ind.arcs.read(world,y-eps*q)[0])/(2*eps*L)
        mirror_error=np.max(abs(df-Am@q[:world.ns]))
        physical_error=np.max(abs(delta-np.einsum('anij,j->ani',C,q[:world.ns])),axis=(1,2))
        material_error=np.max(abs(deltaM-np.einsum('anij,j->ani',M,q)),axis=(1,2))
        doc['identity']=dict(replay=repeat,physical_columns=world.ns,first_label_columns=world.nx,angular_columns=world.nu,
            physical_derivative=physical_error,material_derivative=material_error,mirror_derivative=mirror_error,parent=cfg['parent_definition'],previous_actual=cfg['previous_actual'],prior_label_bound=world.old_bound)
        if physical_error.max()>3e-5 or material_error.max()>2e-4 or mirror_error>2e-6:raise ValueError('Independent shape or material derivative disagrees')
        before,_=ind.read(y);doc['starting']=before;emit('start',before);save()
        current=None
        for st,option in enumerate(o['stages']):
            weights=np.array(option[0]);bounds=option[1]
            wr,cache=train.read(y);hr,_=ind.read(y)
            rows=train.rows(y,cache);direction,diag=core.proposal(world,y,rows,weights,bounds)
            max_scale=1.
            stage=dict(index=st,weights=weights,trust=bounds,work_start=wr,independent_start=hr,
                proposal=diag,scale=max_scale,rows=[],accepted=0.,source=arc(f'local-curvature-and-mirror-length-direction-{st:02}.npz',initial=y,direction=direction,scale=max_scale))
            doc['stages'].append(stage);save()
            best=None
            for amp in o['amplitudes']:
                a=amp*max_scale;trial=y+a*direction
                if a<1e-7:continue
                rr,_=train.read(trial);dw=core.merit(wr,weights,r)-core.merit(rr,weights,r)
                row=dict(amplitude=a,work_gain=dw,work=rr);stage['rows'].append(row)
                if dw<=2e-5 or rr['minimum_material_jac']<=0:continue
                ih,_=ind.read(trial);dh=core.merit(hr,weights,r)-core.merit(ih,weights,r)
                row.update(independent_gain=dh,independent=ih)
                if ih['minimum_material_jac']<=0 or dh<-.003 or dw+dh<=1e-4:continue
                if best is None or dw+dh>best[0]:best=(dw+dh,a,ih)
            if best:
                _,a,current=best;y+=a*direction;stage['accepted']=a
            else:current=hr
            stage['result']=current;stage['selected_parameters']=arc(f'local-curvature-and-mirror-length-state-{st:02}.npz',parameters=y)
            emit('stage',dict(index=st,accepted=stage['accepted'],result=current,object=stage['selected_parameters']));save()
        doc['final']=[]
        for i,(ps,ms) in enumerate(o['finals']):
            physical=layout(ps);material=layout(ms);check=core.MirrorLayout(world,r,hard,physical,material)
            check.install(edges,36+i*8)
            report,cache=check.read(y);W,N,area,kap,ray,support,nr,Z,Q,eig,*_=cache
            obj=arc(f'complete-larger-waist-with-composed-labels-final-{i}.npz',parameters=y,original_state=old,control_knots=o['controls'],modes=o['harmonics'],local_knots=o['local_control_knots'][0],angular_knots=o['local_control_knots'][1],
                x=material[0],u=material[1],registered_six=Z.reshape((6,len(material[0]),len(material[1]),3)),
                t=physical[0],phi=physical[1],physical_six=W.reshape((6,len(physical[0]),len(physical[1]),3)),
                principal_curvatures=kap,centered_support=support,relative_metric_eigenvalues=eig,old_design=design)
            doc['final'].append(dict(measures=report,object=obj));emit('final',doc['final'][-1]);save()
        def edge(v,u):
            return world.material(np.full_like(u,v),u,y)[0]/np.array([1.,L,1.,L**2,L,1.])[:,None,None]
        doc['seams']=dict(original_shoulder=np.max(abs(edge(0.,old_u)-orig),axis=(1,2)),
            independent_shoulder=np.max(abs(edge(0.,cu)-cr),axis=(1,2)),core=np.max(abs(edge(1.,u0)-cap),axis=(1,2)))
        doc['status']='complete';save();emit('seams',doc['seams'])
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
