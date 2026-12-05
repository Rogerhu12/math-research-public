"""Choose the physical horizontal direction at the real curvature hot zones, then move the entire film."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import brentq
import r939_take_whole_time_steps_on_the_area_balanced_spindle_with_two_independent_triangular_shears_and_a_distributed_positive_height_speed as previous
import r939_restore_the_entire_positive_height_and_two_shear_movie_in_its_original_material_coordinates_and_test_the_exact_vertical_curvature_intervals as retained
import r939_calibrate_each_actual_scalar_spatial_field_against_the_complete_annular_area_and_both_true_boundary_energy_orders as fit
import r939_exchange_all_sampled_double_curvature_pencils_and_physical_ordered_ball_chords_in_a_finite_one_direction_spatial_step as exchange


def source(m,j,lev,model,folder):
    if j in (4,8,12,16):return previous.horizontal.archive(folder/f'positive-two-shear-{lev}-{j}.npz')
    F=previous.source(m,lev,j,model.parent,folder);t=brentq(lambda t:previous.energy.ease(t)-j/16,0,1)
    c,p=model.parameters(t)
    Y=retained.shear.Shear(F,c,model.z_grid,model.horizontal_grid).Y
    W=retained.speed.PositiveHeight(Y['X'][:,2],model.speed_grid).apply(Y,p)
    W['hard_trace']=F['hard_trace'];return W


def components(r,B):return np.array([[max(f['energy'])-1,max(0.,f['peak']/B-1),f['loggram']] for f in r])


def fd(st,C):
    rng=np.random.default_rng(939022);D=rng.normal(size=C.shape);D/=np.linalg.norm(D);center=.00127*D
    rec,rows,Y,_,_=st.read(center,True);eps=1.7e-6;both=[st.read(center+sg*eps*D) for sg in (1,-1)]
    errs={};v=st.band@D
    for kind in (0,1,2):
        sel=[r for r in rows if r[0]==kind]
        for side in range(2 if kind==0 else 1):
            if kind==0:
                r=sel[3*side+2];dy=(both[0][0]['energy'][side]-both[1][0]['energy'][side])/(2*eps)
            elif kind==1:
                r=max(sel,key=lambda x:x[1]);idx=np.unravel_index(abs(Y['K']).argmax(),Y['K'].shape)
                dy=st.r*np.sign(Y['K'][idx])*(both[0][2]['K'][idx]-both[1][2]['K'][idx])/(2*eps)
            else:
                r=max(sel,key=lambda x:x[1]);dy=(both[0][0]['loggram']-both[1][0]['loggram'])/(2*eps)
            analytic=r[2]@v;errs[f'{kind}_{side}']=abs(analytic-dy)/max(1.,abs(analytic),abs(dy))
    if max(errs.values())>7e-5:raise ArithmeticError(str(errs))
    return errs


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['scalar_spatial'];start=time.perf_counter();report=[]
    def emit(kind,data):
        report.append(dict(kind=kind,**data));f=out/'summary.tmp';f.write_text(json.dumps(dict(rows=report),default=previous.energy.scalar,allow_nan=False))
        f.replace(out/'summary.json');print('FINITE_SCALAR_WORLD',kind,json.dumps(data,default=previous.energy.scalar,allow_nan=False),flush=True)
    parent=retained.Movie(cfg,folder)
    meshes={l:previous.energy.Mesh(previous.horizontal.archive(folder/f'bounded-reference-{l}-mesh-0.npz'),cfg['single_movie']) for l in ('coarse','fine')}
    m=meshes['coarse'];sources=[source(m,j,'coarse',parent,folder) for j in op['work']]
    scoremat=np.zeros((2,2))
    for F in sources:
        hot=np.max(abs(F['K']),axis=1);mask=(F['X'][:,2]>op['z_grid'][0])&(F['X'][:,2]<op['z_grid'][-1])
        ix=np.flatnonzero(mask);ix=ix[np.argsort(hot[ix])[-120:]]
        weights=(.03+np.maximum(0,hot[ix]-1/op['r']))**2
        N=F['N'][ix,:2];scoremat+=N.T@(weights[:,None]*N)/max(weights.sum(),1e-12)
    _,eig=np.linalg.eigh(scoremat);e=np.r_[eig[:,-1],0.]
    if e[np.argmax(abs(e))]<0:e=-e
    stages=[fit.Frame(F,m,j,e,op) for F,j in zip(sources,op['work'])]
    gs=[st.area_gradient(st.F['N']) for st in stages];v=np.mean([g/np.linalg.norm(g) for g in gs],axis=0);v/=max(abs(v))
    for st in stages:st.calibration(v)
    n=stages[0].b.size;C=np.zeros((2,n));weight=np.array(op['weights']);B0=1/op['r']
    ts={j:brentq(lambda t:previous.energy.ease(t)-j/16,0,1) for j in range(1,17)}
    hard={j:parent.hard(t) for j,t in ts.items()}
    def objective(records):
        z=components(records,B0);return float(weight@(z.mean(axis=0)+z.max(axis=0)))
    def balls(Y,i):
        f=stages[i]
        return previous.horizontal.sampled_contacts(f,Y,hard[f.j],op['work_contacts'],4167+f.j)
    data=[st.read(C,True,use_archive=True) for st in stages]
    vals=[d[0] for d in data];best=init=objective(vals)
    cb=np.array([balls(d[2],i) for i,d in enumerate(data)])
    emit('start',dict(direction=e.tolist(),score=best,frames=vals,area_slope=[float(g@v) for g in gs],
                      cols=C.size,balls=cb.tolist(),finite_difference=fd(stages[-1],C)))
    success=stalls=0
    for k in range(op['steps']):
        PP=[d[2] for d in data];pairs=[exchange.Pairs(f,Y,hard[f.j],op) for f,Y in zip(stages,PP)]
        budgets=[max(B0,rec['peak']+.0006) for rec in vals]
        extra=[];masters=[];trials=[];accepted=False
        for it in range(op['masters']):
            D,pred=exchange.solve(stages,data,C,weight,extra,op['trust'][stalls])
            np.savez_compressed(out/f'scalar-stage-{k}-master-{it}.npz',C=C,D=D,cuts=len(extra))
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
            if accepted or not added:break
            extra.extend(added)
        emit('step',dict(k=k,accepted=rate if accepted else 0,score=best,masters=masters,trials=trials))
        np.savez_compressed(out/f'scalar-accepted-field-{k}.npz',C=C,accepted=accepted)
        stalls=0 if accepted else stalls+1
        if stalls==len(op['trust']):break
        if accepted:data=[f.read(C,True) for f in stages]
    acc=0.;roots=[0.]
    for j in range(1,17):
        st=fit.Frame(source(m,j,'coarse',parent,folder),m,j,e,op);st.calibration(v)
        if j in op['work']:root=vals[op['work'].index(j)]['area_root']
        else:
            c=st.band@C;_,g,_=st.b.evaluate(c,0.);nn=(1+g@e)[:,None]*st.F['N']-(st.F['N']@e)[:,None]*g
            def fun(d):return st.w@np.linalg.norm(nn+d*st.dn,axis=1)/m.area0-1
            if fun(0.)==0:root=0.
            else:
                lo,hi=-.003,.003
                for _ in range(9):
                    if fun(lo)<=0<=fun(hi):break
                    lo*=1.8;hi*=1.8
                root=brentq(fun,lo,hi,xtol=5e-14)
        roots.append(root)
    spl=make_interp_spline(np.arange(17)/16,roots,bc_type='natural')
    upper=np.max(np.abs(C[0])+np.abs(C[1])+np.max(abs(spl.c))*np.abs(v))
    coef=st.b.m.sum()*(abs(e[0])*np.ptp(op['x_centers'])/(4*op['wx']**2)+abs(e[1])*np.ptp(op['y_centers'])/(4*op['wy']**2))
    if upper*coef>=1:raise ArithmeticError('All-time ambient injectivity failed')
    np.savez_compressed(out/'whole-time-angular-scalar-world.npz',C=C,direction=e,calibration=v,knots=spl.t,roots=roots,time_control=spl.c,degree=spl.k)
    for lev,m in meshes.items():
        for j in range(1,17):
            F=source(m,j,lev,parent,folder);st=fit.Frame(F,m,j,e,op);st.calibration(v)
            rec,_,Y,fields,q=st.read(C,fixed=float(spl(j/16)))
            G0=previous.horizontal.fitting.shifted_reference(m,j)
            ratios,ev=np.linalg.eigh(st.white@Y['G']@st.white.transpose(0,2,1))
            ri,rk=np.unravel_index(abs(ratios-1).argmax(),ratios.shape)
            ray=st.white[ri].T@ev[ri,:,rk];_,fg,_=st.b.site(ri)
            cov=2*(ray@Y['T'][ri]@e)*(fg[:-1]@(ray@F['T'][ri]))
            rec['material_extreme']=dict(x=float(m.d['x'][ri]),u=float((m.d['u'][ri]-j*2*np.pi/64)%(2*np.pi)),
                         z=float(Y['X'][ri,2]),N=Y['N'][ri].tolist(),values=ratios[ri].tolist(),reference_ray=ray.tolist(),
                         min_eigen=float(ratios[:,0].min()),max_eigen=float(ratios[:,1].max()),raw_shape_gradient_norm=float(np.linalg.norm(cov)))
            sub=previous.horizontal.fitting.invariants(m,F,fields[0],fields[1],j)
            co=previous.horizontal.sampled_contacts(st,Y,hard[j],op['held_contacts'],9338+j)
            if j in op['keep']:
                U,L,pot,stream,flux=fields
                np.savez_compressed(out/f'angular-scalar-world-{lev}-{j}.npz',X=Y['X'],T=Y['T'],G=Y['G'],N=Y['N'],K=Y['K'],II=Y['II'],
                    upper=U,lower=L,primal=pot,stream=stream,flux=flux,hard_trace=F['hard_trace'],reference_G=G0,
                    **{key:m.d[key] for key in ('x','u','weights','area','triangle','gradient','radial_grid','barycentric')})
            if lev=='fine' and j in (8,16):
                ix=np.unique(np.r_[np.max(abs(Y['K']),axis=1).argmax(),np.linspace(3,len(m.w)-5,13,dtype=int)])
                P=parent.eval(ts[j],m.d['x'][ix],m.d['u'][ix]-j*2*np.pi/64,True)
                bb=fit.spatial.Basis(P['X'],op['z_grid'],op['x_centers'],op['y_centers'],op['wx'],op['wy'])
                f,g,h=bb.evaluate(q,0.)
                V=fit.cone.field(P['X'],P['T'],P['N'],P['II'],e,f,g,h,P['acc'])
                direct=-np.einsum('nijk,nk->nij',V['acc'],V['N'])
                errors={key:float(abs(V[key]-Y[key][ix]).max()) for key in ('X','T','N','K','II')}
                errors['physical_second_form']=float(abs(direct-V['II']).max())
                if max(errors.values())>9e-7:raise ArithmeticError(f'Common full jet failed: {errors}')
                emit('jet',dict(step=j,errors=errors))
            emit('actual',dict(level=lev,ordered_balls=co,**rec,**sub))
    emit('complete',dict(accepted=success,seconds=time.perf_counter()-start,full_time_minimum_line_derivative=1-upper*coef,
                        initial=init,final=best,files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':main()
