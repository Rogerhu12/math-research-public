"""Move disjoint material-bearing regions of one true spindle with a fixed actual initial metric."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import brentq
import r939_change_the_entire_area_balanced_spindle_by_an_angular_spatial_scalar_field_tested_by_finite_bending_and_chord_cones as prior
import r939_restore_the_actual_full_time_movie_and_its_complete_marked_second_jet_after_disjoint_spatial_changes as retained
import r939_deform_the_entire_spindle_in_different_spatial_directions_at_disjoint_curvature_and_energy_hot_zones as parent_entry
import r939_cover_the_actual_marked_stretch_peaks_by_time_local_spatial_shears_with_prescribed_first_and_second_forms as select
import r939_add_true_curvature_and_material_rows_from_the_second_spindle_mesh_to_moving_ambient_strain_patches as fit
import r939_enforce_finite_principal_bending_and_both_ordered_normal_balls_when_the_two_endpoints_move_in_different_spatial_directions as exchange
previous=prior.previous
components=prior.components


def source(m,j,lev,model,folder):
    if j in (4,8,12,16):return previous.horizontal.archive(folder/f'disjoint-true-spindle-{lev}-{j}.npz')
    F=parent_entry.source(m,j,lev,model.parent,folder);s=j/16
    q=s*model.C[0]+4*s*(1-s)*model.C[1]+model.time(s)*model.v
    Y=retained.patch.Patches(F,model.definition).read(q);Y['hard_trace']=F['hard_trace']
    return Y


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['timed_strain_repairs'];start=time.perf_counter();report=[]
    def emit(kind,data):
        report.append(dict(kind=kind,**data));f=out/'summary.tmp';f.write_text(json.dumps(dict(rows=report),default=previous.energy.scalar,allow_nan=False))
        f.replace(out/'summary.json');print('TRUE_MARKED_STRAIN_SHEARS',kind,json.dumps(data,default=previous.energy.scalar,allow_nan=False),flush=True)
    parent=retained.Movie(cfg,folder)
    meshes={l:previous.energy.Mesh(previous.horizontal.archive(folder/f'bounded-reference-{l}-mesh-0.npz'),cfg['single_movie']) for l in ('coarse','fine')}
    m=meshes['coarse'];archives={(j,lev):source(mesh,j,lev,parent,folder) for j in op['work'] for lev,mesh in meshes.items()}
    reg,goals,selection=select.select(cfg,parent.parent,meshes,archives,op);regions,period=reg
    np.savez_compressed(out/'actual-oblique-region-model.npz',centers=regions[0],radii=regions[1],axes=regions[2],
                        first=regions[3],second=regions[4],period=period,goals=goals)
    target=np.zeros((4,len(regions[0]),6));checks=[]
    for ii,rr in enumerate(selection['regions']):
        if rr['kind']!='metric':continue
        F=archives[rr['step'],rr['layout']];idx=rr['index'];p={k:F[k][idx:idx+1] for k in ('X','T','N','II')}
        radius=regions[1][ii];one=tuple(x[ii:ii+1] for x in regions);g0=F['reference_G'][idx]
        exact=select.jet.marked_shear(p['T'][0],p['N'][0],p['II'][0],g0,radius,.97/op['r'],sign=1 if ii%2==0 else -1)
        Y=retained.patch.Patches(p,one).read(goals[ii]);V=exact['basis']
        errors=[float(np.max(abs(V.T@Y['G'][0]@V-exact['c']*np.eye(2)))),float(np.max(abs(V.T@Y['II'][0]@V-exact['desired'])))]
        if max(errors)>2e-8:raise ArithmeticError(f'Center first/second form target mismatch {errors}')
        target[rr['step']//4-1,ii]=goals[ii]/max(1.,np.max(abs(goals[ii]))/op['seed_size'])
        checks.append(dict(index=ii,step=rr['step'],layout=rr['layout'],stretch=exact['before'].tolist(),c=exact['c'],errors=errors))
    seed=target.reshape(4,-1);emit('regions',{**selection,'center_two_jet':checks})
    stages=[fit.Frame(archives[j,'coarse'],m,j,reg,op) for j in op['work']]
    gs=[st.area_gradient(st.F['N']) for st in stages]
    # Find a single positive-area direction across all four frames, with coefficient scale one.
    from scipy.optimize import linprog
    normalized=np.asarray([g/np.linalg.norm(g) for g in gs])
    n=stages[0].b.size
    lp=linprog(np.r_[np.zeros(n),-1.],A_ub=np.c_[-normalized,np.ones(len(stages))],b_ub=np.zeros(len(stages)),bounds=[(-1.,1.)]*n+[(None,None)],method='highs')
    if not lp.success or lp.x[-1]<=1e-5:raise ArithmeticError('No positive common area compensation')
    v=lp.x[:-1]
    for st in stages:st.calibration(v)
    n=stages[0].b.size;C=np.zeros((4,n));weight=np.array(op['weights']);B0=1/op['r']
    ts={j:brentq(lambda t:previous.energy.ease(t)-j/16,0,1) for j in range(1,17)}
    hard={j:parent.hard(t) for j,t in ts.items()}
    def objective(records):
        z=components(records,B0);return float(weight@(z.mean(axis=0)+z.max(axis=0)))
    def balls(Y,i):
        f=stages[i]
        return previous.horizontal.sampled_contacts(f,Y,hard[f.j],op['work_contacts'],4167+f.j)
    fd=prior.fd(stages[-1],C)
    for st in stages:st.probe=fit.Probe(archives[st.j,'fine'],meshes['fine'],st.j,reg,op)
    data=[st.read(C,True,use_archive=True) for st in stages]
    vals=[d[0] for d in data];best=init=objective(vals)
    cb=np.array([balls(d[2],i) for i,d in enumerate(data)])
    emit('start',dict(regions=len(regions[0]),score=best,frames=vals,area_slope=[float(g@v) for g in gs],
                      cols=C.size,balls=cb.tolist(),finite_difference=fd,probe_points={str(f.j):len(f.probe.ids) for f in stages}))
    success=stalls=0
    for k in range(op['steps']):
        PP=[d[2] for d in data];pairs=[exchange.Pairs(f,Y,hard[f.j],op) for f,Y in zip(stages,PP)]
        budgets=[max(B0,rec['peak']+.0006) for rec in vals]
        extra=[];masters=[];trials=[];accepted=False
        for it in range(op['masters']):
            if k==0 and it==0:
                D=seed;pred=None
            else:
                D,pred=exchange.solve(stages,data,C,weight,extra,op['trust'][stalls])
            np.savez_compressed(out/f'strain-stage-{k}-master-{it}.npz',C=C,D=D,cuts=len(extra))
            masters.append(dict(predicted=pred,additional_cuts=len(extra)))
            added=[]
            for rate in op['rates']:
                trial=C+rate*D
                try:cur=[f.read(trial) for f in stages]
                except (ArithmeticError,ValueError) as err:
                    trials.append(dict(master=it,rate=rate,failure=str(err)));continue
                recs=[t[0] for t in cur];merit=objective(recs);why=[]
                err=components(recs,B0).max(axis=0)-components(vals,B0).max(axis=0)
                for h,name in enumerate(('energy','curvature','material')):
                    if err[h]>op['leeway'][h]:why.append(name)
                if any(y['gram']>x['gram']+.0008 for x,y in zip(vals,recs)):why.append('fixed_initial_gram')
                if merit>=best-op['gain']:why.append('objective')
                checks=[]
                for ii,(f,base,t) in enumerate(zip(stages,PP,cur)):
                    zz,rows=exchange.finite(f,base,t[2],pairs[ii],budgets[ii],op['new_cuts'])
                    checks.append(zz)
                    if zz['bending']< -op['bend_eps'] or zz['chord']< -op['chord_eps']:why.append('finite')
                    if rate==op['rates'][0]:
                        ag=f.area_gradient(t[2]['N']);av=ag@v
                        for val,gr in rows:
                            row=(f.band[:,None]*(gr-(gr@v/av)*ag)).ravel()
                            added.append((-row,float(val-row@(rate*D.ravel()))))
                cu=None
                if not why:
                    cu=np.array([balls(t[2],i) for i,t in enumerate(cur)])
                    if np.any(cu>np.maximum(0,cb)+op['ball_leeway']):why.append('full_balls')
                trials.append(dict(master=it,rate=rate,reasons=why,merit=merit,
                                   energy=[max(a['energy']) for a in recs],curvature=[a['peak'] for a in recs],finite=checks))
                if not why:
                    C=trial;cb=cu;best=merit;vals=recs;success+=1;accepted=True;break
                if added and it+1<op['masters']:break
            if accepted:break
            if k==0 and it==0:continue
            if not added:break
            extra.extend(added)
        emit('step',dict(k=k,accepted=rate if accepted else 0,score=best,masters=masters,trials=trials))
        np.savez_compressed(out/f'strain-accepted-field-{k}.npz',C=C,accepted=accepted)
        stalls=0 if accepted else stalls+1
        if stalls==len(op['trust']):break
        if accepted:data=[f.read(C,True) for f in stages]
    roots=[0.]
    for j in range(1,17):
        if j in op['work']:root=vals[op['work'].index(j)]['area_root']
        else:
            F=source(m,j,'coarse',parent,folder);st=fit.Frame(F,m,j,reg,op);st.calibration(v)
            n0=st.normal(st.band@C)
            def fun(d):return st.w@np.linalg.norm(n0+d*st.dn,axis=1)/m.area0-1
            if abs(fun(0.))<2e-13:root=0.
            else:
                x=0.
                for _ in range(20):
                    nn=n0+x*st.dn;l=np.linalg.norm(nn,axis=1);dy=st.w@((nn*st.dn).sum(axis=1)/l)/m.area0
                    if abs(dy)<=1e-10:break
                    x-=fun(x)/dy
                    if abs(fun(x))<2e-13:break
                if abs(fun(x))<=5e-12:root=x
                else:
                    # Preserve the accepted physical trajectory even when a non-working time's area cannot be calibrated.
                    root=0.;emit('unclosed_area_station',dict(step=j,at_zero=fun(0.),last=fun(x)))
        roots.append(root)
    spl=make_interp_spline(np.arange(17)/16,roots,bc_type='natural')
    gauges=np.asarray([retained.patch.gauges(*f) for f in zip(*regions[2:])]);magnitude=(np.max(abs(C),axis=0)+max(abs(spl.c))*abs(v)).reshape(-1,6)
    slope_bound=float(np.max((gauges*magnitude).sum(axis=1)))
    if slope_bound>=1:raise ArithmeticError('Whole-time disjoint embedding speed bound exhausted')
    np.savez_compressed(out/'whole-time-matched-strain-spindle-definition.npz',centers=regions[0],radii=regions[1],axes=regions[2],first=regions[3],second=regions[4],period=period,
                C=C,calibration=v,knots=spl.t,roots=roots,time_control=spl.c,degree=spl.k)
    for lev,m in meshes.items():
        for j in range(1,17):
            F=source(m,j,lev,parent,folder);st=fit.Frame(F,m,j,reg,op);st.calibration(v)
            rec,_,Y,fields,q=st.read(C,fixed=float(spl(j/16)))
            sub=previous.horizontal.fitting.invariants(m,F,fields[0],fields[1],j)
            co=previous.horizontal.sampled_contacts(st,Y,hard[j],op['held_contacts'],9338+j)
            if j in op['keep']:
                U,L,pot,stream,flux=fields;G0=previous.horizontal.fitting.shifted_reference(m,j)
                np.savez_compressed(out/f'matched-strain-spindle-{lev}-{j}.npz',X=Y['X'],T=Y['T'],G=Y['G'],N=Y['N'],K=Y['K'],II=Y['II'],
                    upper=U,lower=L,primal=pot,stream=stream,flux=flux,hard_trace=F['hard_trace'],reference_G=G0,physical_id=st.b.index,
                    **{key:m.d[key] for key in ('x','u','weights','area','triangle','gradient','radial_grid','barycentric')})
            if lev=='fine' and j in (8,16):
                ix=np.unique(np.r_[np.max(abs(Y['K']),axis=1).argmax(),np.linspace(3,len(m.w)-5,13,dtype=int),
                           [ids[len(ids)//2] for ids,*_ in st.b.data if len(ids)]])
                P=parent.eval(ts[j],m.d['x'][ix],m.d['u'][ix]-j*2*np.pi/64,True)
                V=retained.patch.Patches(P,regions).read(q*np.repeat(select.gates(j/16,period),6))
                direct=-np.einsum('nijk,nk->nij',V['acc'],V['N'])
                errors={key:float(abs(V[key]-Y[key][ix]).max()) for key in ('X','T','N','K','II')}
                errors['physical_second_form']=float(abs(direct-V['II']).max())
                if max(errors.values())>9e-7:raise ArithmeticError(f'Common full jet failed: {errors}')
                np.savez_compressed(out/f'original-material-six-jets-{j}.npz',indices=ix,x=m.d['x'][ix],u=m.d['u'][ix]-j*2*np.pi/64,**{k:V[k] for k in ('X','T','acc','G','N','K','II')})
                emit('jet',dict(step=j,errors=errors))
            emit('actual',dict(level=lev,ordered_balls=co,**rec,**sub))
    # These three original-material grids never enter the operating rows, center selection or area root.
    nx,nu=op['third_grid'];xx,uu=np.meshgrid(np.r_[0.,(np.arange(nx)+.381)/nx,1.],(np.arange(nu)+.629)*2*np.pi/nu,indexing='ij')
    x=xx.ravel();u=uu.ravel();anchor=parent.eval(0.,x,u,True);TT=anchor['T'];g0=TT@TT.transpose(0,2,1)
    WL=np.linalg.inv(np.linalg.cholesky(g0))
    for jj in (7,13,16):
        s=jj/16;t=ts[jj];P=parent.eval(t,x,u,True);q=select.clock(s)@C+spl(s)*v
        Y=retained.patch.Patches(P,regions).read(q*np.repeat(select.gates(s,period),6))
        mu=np.linalg.eigvalsh(WL@Y['G']@WL.transpose(0,2,1))
        K=Y['K'];co=previous.horizontal.sampled_contacts(stages[0],Y,hard[jj],len(x),9723+jj)
        np.savez_compressed(out/f'third-original-material-{jj}.npz',x=x,u=u,reference_X=anchor['X'],reference_T=TT,reference_acc=anchor['acc'],
                        **{k:Y[k] for k in ('X','T','acc','G','N','K','II')})
        emit('third',dict(step=jj,n=len(x),gram=float(abs(mu-1).max()),min_eigen=float(mu.min()),max_eigen=float(mu.max()),
                          peak=float(abs(K).max()),ordered_balls=co))
    emit('complete',dict(accepted=success,seconds=time.perf_counter()-start,full_time_minimum_line_derivative=1-slope_bound,
                        initial=init,final=best,files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':main()
