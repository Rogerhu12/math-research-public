"""Fit a movable true reference and terminal spindle, checking the whole marked metric at every saved time."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
import r939_select_a_joint_physical_change_of_the_diameter_bounded_reference_and_the_terminal_disk_from_every_marked_spindle_frame as joint
import r939_restore_the_cartesian_spindle_movie_and_evaluate_a_common_material_cap_phase_on_its_initial_induced_metric as movie
import r939_change_the_complete_marked_spindle_cap_anisotropy_by_a_globally_invertible_triangular_map_of_space_and_differentiate_its_full_two_jet as cap
import r939_close_one_area_equation_while_varying_the_complete_spindle_cap_and_measure_the_actual_capacity_derivative_on_the_same_area_level as level

core=joint.core;previous=core.previous;root=movie.root


class End:
    def __init__(self,world,definition):
        self.world=world
        self.h,self.offset,self.angle=[float(definition[k]) for k in ('h','lift','angle')]
        self.phase_window=definition['phase_window']
        self.model=cap.Replacement(*definition['cap_model'],definition['cap_range'],definition['shape_window'],float(definition['open_pad']))
        self.lift=level.Lift(*definition['height_window'])
        self.hard=world.hard_normals(self.model,self.h,self.offset,self.lift)

    def transform(self,F):
        Y=self.model.bind(F).read(self.h)
        return level.pose.vertical_state(Y,self.lift.table(Y['X'][:,2]),np.array([self.offset]))

    def eval(self,x,u):
        return self.transform(self.world.eval(x,u,True))


def native(a):
    return {k:a[k] for k in ('X','T','acc','N','I','K')}


def read_held(folder,i):
    rows=[]
    for j in range(2):
        with np.load(folder/f'joint-independent-material-{i}-{j}.npz') as d:
            rows.append({k:d[k] for k in ['x','u','target_x','target_u','target_J','target_G','X','T','acc','N','I','K']})
    return {k:np.concatenate([a[k] for a in rows]) for k in rows[0]}


def add_phase(x,u,J,angle,window):
    if not angle:return x,u,J
    t=level.Lift(*window).table(x)
    H=J.copy();H[:,:,1]+=angle*t[1,:,0,None]*J[:,:,0]
    return x,u+angle*t[0,:,0],H


def open_mesh(folder,lev,i):
    path=folder/(f'cartesian-spindle-quadrature-{lev}-0.npz' if i==0 else
        ('distinct-physical-true-terminal-energy-geometry.npz' if lev==2 else 'distinct-physical-coarse-energy-geometry.npz'))
    with np.load(path) as data:d={k:data[k] for k in data.files}
    if 'physical_acc' not in d:return d,None,None
    F=dict(X=d['X'],T=d['physical_T'],N=d['N'],acc=d['physical_acc'])
    return d,F,d['physical_J']


def mesh_from_data(d,F,J,sp,phase=0.):
    W=sp.make(F)
    P=d['hard_trace'];forms=tuple(d[k] for k in ('upper','lower','primal','stream','flux'))
    if phase:
        shift=int(round(phase*64/(2*np.pi)))
        if abs(phase-2*np.pi*shift/64)>1e-12:raise ValueError('Phase is outside native trace symmetry')
        rot=movie.trace_rotation(P,shift)
        U,L,pot,stream,flux=forms
        forms=(rot.T@U@rot,rot.T@L@rot,pot@rot,stream@rot,flux@rot)
        d=dict(d,hard_trace=P@rot)
    return W,previous.metrics.Energy(d,W,J,forms)


def save_mesh(path,d,J,F,R,P):
    T=J@F['T'];II=J@(-np.einsum('nijk,nk->nij',F['acc'],F['N']))@J.transpose(0,2,1)
    np.savez_compressed(path,X=F['X'],T=T,G=T@T.transpose(0,2,1),II=II,N=F['N'],K=F['K'],
        physical_T=F['T'],physical_acc=F['acc'],physical_J=J,hard_trace=P,
        upper=R['U'],lower=R['L'],primal=R['pot'],stream=R['stream'],flux=R['flux'],
        **{k:d[k] for k in ('x','u','weights','area','triangle','gradient','radial_grid','barycentric')})


def cov_grid(op):
    n=op['cover_bearing']
    t=np.unique(np.r_[np.linspace(0,.036,29),np.linspace(.036,.15,23),np.linspace(.15,.86,45),np.linspace(.86,.96,18),np.linspace(.96,1,17)])
    x,u=np.meshgrid(t,2*np.pi*(np.arange(n)+.337)/n,indexing='ij')
    return x.ravel(),u.ravel()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    op=cfg['moving_reference'];folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    book={'rows':[]};start=time.perf_counter()
    def emit(k,b):
        row=dict(kind=k,**b);book['rows'].append(row)
        s=json.dumps(book,default=root.scalar,allow_nan=False)
        p=out/'summary.tmp';p.write_text(s);p.replace(out/'summary.json')
        print('MOVING_TRUE_REFERENCE',k,json.dumps(b,default=root.scalar,allow_nan=False),flush=True)
    old=movie.restored.restore(cfg,folder,emit)
    worlds=[movie.World(folder,a,i) for i,a in enumerate(old)]
    with np.load(folder/'distinct-physical-terminal-cap-definition.npz') as d:terminal=End(worlds[4],d)
    hard=[worlds[0].hard,terminal.hard]
    spaces=[]
    for i,W in zip((0,4),(worlds[0],worlds[4])):
        z=hard[0 if i==0 else 1][0][:,2]
        lo=max(W.space.lo,float(z[z<.65].max())+op['pad'])
        hi=min(W.space.hi,float(z[z>.65].min())-op['pad'])
        args=(lo,hi,op['knots'],op['na'],op['radial'])
        spaces.append(core.BallField(*args,op['initial_radius'],op['ball_window']) if i==0 else core.ambient.Ambient(*args))
    C=[np.zeros(s.shape) for s in spaces]
    marked=[];geom=[[],[]];meshes=[];saved=[]
    qx,qu=cov_grid(op)
    for i in range(5):
        h=read_held(folder,i)
        F=native(h)
        if i==4:F=terminal.transform(F)
        if i:
            x,a,J=add_phase(h['target_x'],h['target_u'],h['target_J'],terminal.angle if i==4 else 0.,terminal.phase_window)
            F0=worlds[0].eval(x,a,True)
            G=J@F0['T'];G=G@G.transpose(0,2,1)
            err=float(abs(G-h['target_G']).max())
            if (not terminal.angle or i<4) and err>5e-7:raise ArithmeticError(f'Incoming common metric differs: {err}')
            pair=core.MarkedPair(i,spaces[1].make(F) if i==4 else F,spaces[0].make(F0),J)
            marked.append(pair)
            emit('incoming_reference_check',dict(frame=i,sites=len(x),initial_pullback_change=err))
        if i in (0,4):
            j=i//4
            geom[j].append(spaces[j].make(F))
            extra=worlds[0].eval(qx,qu,True) if i==0 else terminal.eval(qx,qu)
            geom[j].append(spaces[j].make(extra))
            d,Ffine,J=open_mesh(folder,2,i)
            fine,m=mesh_from_data(d,Ffine,J,spaces[j],terminal.angle if i==4 else 0.)
            geom[j].append(fine);meshes.append(m);saved.append((d,J,fine))
    problem=joint.Joint(marked,geom,meshes,hard,op)
    first,_=problem.read(C)
    emit('initial_coupling',dict(cap_h=terminal.h,cap_lift=terminal.offset,cap_phase=terminal.angle,
              rows_per_frame=[len(p.J) for p in marked],extra_material_cover=len(qx),**first))
    emit('both_endpoint_derivatives',problem.certify_direction(C))
    stalls=0
    for it in range(op['iterations']):
        new,D,report=problem.step(C,[1.,.38,.12][stalls])
        C=new
        np.savez_compressed(out/f'two-real-endpoint-step-{it}.npz',initial=C[0],terminal=C[1],d_initial=D[0],d_terminal=D[1],rate=report['accepted'])
        emit('actual_step',dict(iteration=it,**report))
        stalls=0 if report['accepted'] else stalls+1
        if stalls>=3:break
    final,state=problem.read(C,True);emit('final_coupling',final)
    for j,frame in enumerate((0,4)):
        sp=spaces[j];d,J,W=saved[j];Y=W.read(C[j]);R=state[0][j]
        np.savez_compressed(out/f'bounded-reference-endpoint-{frame}.npz',coeff=C[j],knots=sp.knots,angular=sp.na,
              radial=[sp.ra,sp.rb],initial_radius=op['initial_radius'],initial_cut_width=op['ball_window'])
        save_mesh(out/f'bounded-reference-fine-mesh-{frame}.npz',d,J,Y,R,meshes[j].P)
        d,Fc,Jc=open_mesh(folder,1,frame)
        if Fc is None:
            with np.load(folder/'physical-dirichlet-quadrature-1-4.npz') as parents:
                orig,Jc=worlds[4].body.quadrature(parents)
            Fc=terminal.transform(worlds[4].space.make(orig).read(worlds[4].c))
            er=float(abs(Jc@Fc['T']-d['T']).max())
            if er>4e-8:raise ArithmeticError(f'Coarse terminal physical tangent recovery: {er}')
        cw,m=mesh_from_data(d,Fc,Jc,sp,terminal.angle if frame else 0.)
        rc=m.read(C[j]);Y=cw.read(C[j])
        save_mesh(out/f'bounded-reference-coarse-mesh-{frame}.npz',d,Jc,Y,rc,m.P)
        if j==0:r0=rc
        else:emit('coarse_energy',dict(area=[r0['area'],rc['area']],capacity=[r0['U'][0,0],rc['U'][0,0]],
            ratios=previous.prior.compare(rc['U'],rc['L'],r0['U'],r0['L'])))
    for ix,lay in enumerate(op['independent']):
        x,u=root.old.compare.old.layout(*lay)
        for i,w in enumerate(worlds):
            F=w.eval(x,u,True)
            Y=spaces[0].make(F).read(C[0]) if i==0 else (spaces[1].make(terminal.transform(F)).read(C[1]) if i==4 else F)
            q,a,J,_=w.layer.jet(x,u)
            q,a,J=add_phase(q,a,J,terminal.angle if i==4 else 0.,terminal.phase_window)
            Z=spaces[0].make(worlds[0].eval(q,a,True)).read(C[0])
            T=J@Z['T'];G=T@T.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(G))
            v=np.linalg.eigvalsh(L@Y['I']@L.transpose(0,2,1))
            h=hard[1] if i==4 else w.hard
            cloud=previous.prior.phys.cloud(Y['X'],Y['N'],h,op['r'])
            report=dict(frame=i,index=ix,gram=float(abs(v-1).max()),mu=[v.min(),v.max()],peak_curvature=abs(Y['K']).max(),
                        maximum_sample_radius=np.linalg.norm(Y['X'],axis=1).max(),cloud=cloud)
            np.savez_compressed(out/f'bounded-reference-material-{i}-{ix}.npz',X=Y['X'],T=Y['T'],N=Y['N'],acc=Y['acc'],K=Y['K'],G=G,
                I=Y['I'],x=x,u=u,reference_x=q,reference_u=a,reference_J=J)
            emit('independent_material',report)
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,
        sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
