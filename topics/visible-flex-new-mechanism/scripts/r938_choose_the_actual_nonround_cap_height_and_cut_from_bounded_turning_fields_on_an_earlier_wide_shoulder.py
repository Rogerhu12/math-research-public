"""Read actual earlier wide shoulders against changed polar caps using a bounded turning field on every azimuth."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from flint import ctx
import r938_select_an_earlier_native_wide_shoulder_on_a_new_rotational_metric_and_solve_for_its_complete_spatial_annulus as old
import r938_close_every_earlier_wide_meridian_with_two_ordered_bernstein_fields_of_bounded_planar_curvature as turn
from r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock import pull
G=old.G;build=old.build;diam=old.diam

def physical(f,x,u,fixed,fpeak,contacts=True):
    F=f.reshape(6,-1,3);N,_,area,k,_=diam.fit.W.geometry(F)
    r=np.einsum('xui,ui->xu',f[0],np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u))))
    if r.min()<=0:raise ValueError('The true horizontal section touches its polar axis')
    peak=np.unravel_index(abs(k).argmax(),k.shape)[0];i,j=divmod(peak,len(u))
    T,U=F[1:3];tt,tu,uu=F[3:];n=N[peak]
    basic=dict(peak=float(abs(k).max()),area=float(area.min()),at=[float(x[i]),float(u[j])],
             normal_curvature_of_meridian_at_peak=float(n@tt[peak]/(T[peak]@T[peak])),
             normal_curvature_of_parallel_at_peak=float(n@uu[peak]/(U[peak]@U[peak])),
             principal_at_peak=k[peak].tolist(),minimum_radius=float(r.min()),origin=float(np.linalg.norm(F[0],axis=1).max()))
    b=diam.Budget(F,None,fixed,0)
    basic.update(**b.identity(),kirchhoff_product=float(b.r*max(fpeak,abs(k).max())))
    if contacts:basic['balls']=b.balls(b.r)[0]
    return basic

def material(world,t,u):
    fs=[];maps=[];jac=[]
    for station in t:
        v=np.full_like(u,station);a,b=build.material_coordinates(world,v,u)
        F=world.evaluated(a[0],b[0]);fs.append(pull(F,a,b));maps.append([a,b]);jac.append(a[1]*b[2]-a[2]*b[1])
    return np.stack(fs,axis=1),np.array(maps),float(np.min(jac))

def metric(F,ts,profile,state):
    a,p=profile.read(ts,state);v=F[1:3]*np.stack((np.sqrt(a),1/p))[:,:,None,None]
    gram=np.einsum('atui,btui->tuab',v,v);eig=np.linalg.eigvalsh(gram)
    return dict(relative=float(abs(eig-1).max()),rms=float(np.sqrt(np.mean((eig-1)**2))),shear=float(abs(gram[:,:,0,1]).max()))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns();ctx.prec=108
    rec=dict(status='reading the two independent prior fields',screens=[],trial_fields=[],final=[],old_LPs=0,old_shape_trials=0)
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;old.old.geom.write_json(out/'summary.json',rec)
    def load(slot,key):
        ref=cfg[slot][key];p=a.input/slot/ref['name'];data=p.read_bytes()
        if len(data)!=ref['bytes'] or hashlib.sha256(data).hexdigest()!=ref['sha256']:raise ValueError('Different input '+str((slot,key)))
        if p.suffix=='.json':return json.loads(data)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(n,**kw):
        p=out/n;np.savez_compressed(p,**kw);v=p.read_bytes();return dict(name=n,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    save()
    try:
        pre=load('native','samples');definition=load('native','definition');parent=load('early','summary')
        before=load('early','field')
        if parent['status']!='complete' or int(before['cut'])!=parent['selected'] or not np.array_equal(pre['t'],definition['t']):
            raise ValueError('Earlier native cut identity changed')
        f=before['physical'];diag=physical(f,before['x'],before['phi'],(np.empty((0,3)),np.empty((0,3))),0,False)
        if abs(diag['peak']-parent['independent'][1]['physical']['peak'])>1e-8:raise ValueError('Cannot identify the archived principal peak')
        rec['old_principal_pair_at_saved_peak']=dict(location=diag['at'],pair=diag['principal_at_peak'],
              meridian=diag['normal_curvature_of_meridian_at_peak'],parallel=diag['normal_curvature_of_parallel_at_peak']);save()
        L=o['material_length'];lo=o['strip'];hi=1-lo;sources={};caps={};choices=[]
        for j in o['cuts']:
            lower,err=build.trace_table(pre,L,j,lo);P=G.Port(lower,lo);jj=pre['jets'][:j+1,:,::o['hard_stride']]
            F=np.moveaxis(jj,1,0).reshape(6,-1,3);N,_,_,k,_=diam.fit.W.geometry(F)
            z=F[0,:jj.shape[2]].copy();z[:,2]=0
            sources[j]=(lower,P,np.vstack((F[0],z)),np.vstack((N,N[:len(z)])),float(abs(k).max()),err)
        for S,H,cut,h,axis in o['caps']:
            cap=(S,H,cut,h,axis,L);Q=G.Port(None,hi,cap);angles=2*np.pi*np.arange(o['hard_angles'])/o['hard_angles']
            t,u=np.meshgrid(np.linspace(0,cut+L*lo/S,o['hard_rings']),angles,indexing='ij')
            X,N=old.old.actual_disk(S,H,h,axis,t,u)
            caps[cap]=Q,X.reshape(-1,3),N.reshape(-1,3)
        angles=np.arange(o['screen_angles'])*2*np.pi/o['screen_angles'];x=np.linspace(0,1,o['screen_radial'])
        def setup(j,cap,recipe,order):
            src,P,xl,nl,k0,err=sources[j];Q,xr,nr=caps[cap]
            n,B,margin,vmax,smooth,center,nonmirror=recipe
            world=turn.Sections(P,Q,int(n),B,margin,vmax,smooth,center,order,nonmirror)
            return world,(np.vstack((xl,xr)),np.vstack((nl,nr))),k0
        def objective(a):
            return (a['kirchhoff_product']+6*max(q['penetration'] for q in a['balls'])/a['radius']+
                    3*max(0.,a['origin']-o['origin_target']))
        for j in o['cuts']:
            for i,cap in enumerate(caps):
                for k,recipe in enumerate(o['turning']):
                    row=dict(ring=j,cap=i,recipe=k);rec['screens'].append(row)
                    try:
                        w,hard,k0=setup(j,cap,recipe,o['work_order']);a0=w.data(angles)
                        F=w.tensor(x,angles);p=physical(F,x,angles,hard,k0);val=objective(p)
                        row.update(status='closed',physical=p,score=val,curvature_windows=a0['room'],control_turn=a0['turn_control'],
                                   velocity_peak=a0['maxv'],transversality=a0['transversality'],closure_residual=a0['residual'])
                        choices.append((val,j,i,k))
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:row.update(status='unavailable',issue=repr(ex))
                    save()
        if not choices:
            rec.update(status='no full angular velocity interval bracketed the displacement',scope='Only the finite lists of cap parameters and ordered Bernstein velocity pairs were screened.');save();return
        ranked=sorted(choices)
        picks=[ranked[0]]
        for t in ranked:
            if len(picks)>=o['full_candidates']:break
            if not any(q[1:3]==t[1:3] for q in picks):picks.append(t)
        for t in ranked:
            if len(picks)>=o['full_candidates']:break
            if t not in picks:picks.append(t)
        retained=[]
        for _,j,i,k in picks:
            cap=list(caps)[i];S,H,cut,h,axis,_=cap
            row=dict(ring=j,cap=i,recipe=k);rec['trial_fields'].append(row)
            try:
                w,fixed,k0=setup(j,cap,o['turning'][k],o['accurate_order'])
                nu=o['pilot_angles'];u=2*np.pi*(np.arange(nu)+.199)/nu;xs=np.unique(np.r_[np.linspace(0,1,o['pilot_radial']),.073,.039])
                F=w.tensor(xs,u);p=physical(F,xs,u,fixed,k0)
                ts=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,o['pilot_material_rows'])))/2
                M,maps,jac=material(w,ts,u)
                edges=build.Edges(definition['controls'],build.Fraction(float(pre['t'][j]))-build.Fraction(float(L))*build.Fraction(float(lo)),L,S,cut)
                p0=build.Profiles(edges,np.r_[lo,o['metric_inside'],hi],o['metric_K'])
                state=p0.starting_field(ts,old.form(M));cert=p0.certify(state)
                if not cert['passed']:state=p0.initial();cert=p0.certify(state)
                ref=metric(M,ts,p0,state);cost=objective(p)+o['metric_weight']*ref['relative']
                row.update(physical=p,jacobian=jac,material=ref,certificate=cert,metric_LPs=p0.initial_lp,score=cost,cap_geometry=cap[:-1],
                          archive=file('closed-turn-window-%d-%d-%d.npz'%(j,i,k),metric=state,knots=p0.x,cut=j,cap=cap,recipe=o['turning'][k]))
                if jac>0 and cert['passed']:retained.append((cost,j,i,k,p0,state))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:row.update(issue=repr(ex),trace=traceback.format_exc())
            save()
        if not retained:rec.update(status='no measured chart and complete metric certificate shared one polar graph');save();return
        _,j,i,k,profile,state=min(retained,key=lambda z:z[0]);cap=list(caps)[i]
        rec.update(selected=dict(ring=j,cap=cap[:-1],recipe=o['turning'][k]),status='measuring the selected same mathematical graph');save()
        for b,(nx,nu,nt,na,shift,order) in enumerate(o['held']):
            w,fixed,k0=setup(j,cap,o['turning'][k],order)
            xs=np.unique(np.r_[np.linspace(0,1,nx),.039,.073,.091,.107,.963]);u=2*np.pi*(np.arange(nu)+shift)/nu
            F=w.tensor(xs,u);ph=physical(F,xs,u,fixed,k0)
            raw=w.data(u);axes=w.data(np.array([0.,np.pi/2]))
            ts=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nt)))/2;us=2*np.pi*(np.arange(na)+shift)/na
            M,maps,jac=material(w,ts,us);mr=metric(M,ts,profile,state);src=sources[j][0]
            T=G.const(np.full_like(us,hi));T[1,0]=1;U=G.const(us);U[0,1]=1
            Z=w.Q.raw(T,U);end=np.stack((Z[0,0],Z[1,0],Z[0,1],2*Z[2,0],Z[1,1],2*Z[0,2]))
            left=src(np.full_like(us,lo),us)
            row=dict(physical=ph,material=mr,jacobian=jac,continuous_x_sampled_phi_max_turn=raw['turn_control'],
                     mirror_turn=axes['turn_control'],mirrors_lambda=axes['mu'].tolist(),terminal_moment_error=raw['residual'],
                     first_six=np.max(abs(M[:,0]-left),axis=(1,2)).tolist(),last_six=np.max(abs(M[:,-1]-end),axis=(1,2)).tolist(),
                     archive=file('whole-native-wide-turning-field-%d.npz'%b,x=xs,phi=u,t=ts,u=us,physical=F,material=M,maps=maps,metric=state,
                                      lower_coefficients=raw['C'],cap=cap,ring=j,recipe=o['turning'][k]))
            rec['final'].append(row);save();w.clear()
        w,_,_=setup(j,cap,o['turning'][k],o['accurate_order'])
        us=2*np.pi*(np.arange(o['distance_angles'])+.279)/o['distance_angles'];xs=np.linspace(0,1,o['distance_rows'])
        a0=w.P.material(us)[0][0,0];b0=w.Q.material(us)[0][0,0]
        X=np.stack([w.evaluated(np.full_like(us,t),a0+t*np.angle(np.exp(1j*(b0-a0))))[0] for t in xs])
        r=max(q['physical']['radius'] for q in rec['final']);ends=profile.read(np.array([lo,hi]),state)[1]
        rec['distances']=old.routes.screen(X,r,*ends,cap[1],o['distance_levels'],1e-6)
        rec['distances']['archive']=file('wide-turning-field-world-distances.npz',xs=xs,u=us,X=X);save()
        rec.update(status='complete',scope='New finite spectra at the earlier native cut provide the lower open collar. The upper polar parameters are genuine physical variables. Every sampled azimuth has end position and two meridional derivatives from its own ordered velocity equation. The convex-hull derivative control covers the entire radial polynomial at each checked azimuth. All angular directions, two-sided reach on the closed carrier and convergence at the exact initial shoulder require further proof. The material metric is frozen separately for each selected pair and both final layouts use the same pair and state.');save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
