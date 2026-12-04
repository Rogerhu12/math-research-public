"""Read the paid ring-50 surface, then change its reciprocal radius on the original registered metric."""
import argparse,hashlib,json,time,traceback
import r938_release_the_excluded_material_height_and_azimuth_by_one_ordered_three_component_wide_deformation as move
import r938_control_both_material_stretches_of_an_affine_wide_radius_under_spatial_bending_and_contact_constraints as cone
import r938_bound_the_full_ambient_hessian_on_cross_height_chords_of_the_registered_wide_annulus as level
from pathlib import Path
import numpy as np
from flint import ctx
import r938_change_the_full_horizontal_curvature_numerator_and_the_two_true_spatial_bends_of_the_same_ring_fifty_wide_annulus as polar
avg=polar.paid
P=avg.parent;old=P.old;build=P.build;G=P.G

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);ctx.prec=108
    start=time.perf_counter_ns();rec=dict(status='identifying the existing actual world and its metric',steps=[],final=[],old_heading_screens=0,old_metric_LPs=0)
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;old.old.geom.write_json(out/'summary.json',rec)
    def load(slot,key):
        pin=cfg[slot][key];p=a.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('The archived '+slot+'/'+key+' changed')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data);b=p.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        pre=load('native','samples');de=load('native','definition');before=load('turn','field')
        sr=load('turn','summary');v=load('turn','controls');sel=sr['selected']
        measured=load('changed','field');saved=load('changed','controls');prior=load('changed','summary')
        if (prior['status']!='complete' or len(prior['steps'])!=6 or not np.array_equal(saved['c'],measured['c']) or
            not np.array_equal(saved['metric'],v['metric'])):raise ValueError('The measured transverse body changed')
        j=int(v['cut']);cap=list(map(float,v['cap']));S,H,cut,h,axis,L=cap;cap[4]=int(axis)
        knots=v['knots'];state=v['metric'];recipe=list(v['recipe'])
        if (j!=sel['ring'] or cap[:-1]!=sel['cap'] or not np.array_equal(v['cap'],before['cap']) or
            not np.array_equal(before['metric'],state) or recipe!=sel['recipe'] or
            not np.array_equal(pre['t'],de['t'])):raise ValueError('The paid turning parameters disagree')
        lo,hi=map(float,knots[[0,-1]])
        src,_=build.trace_table(pre,L,j,lo);p=G.Port(src,lo);q=G.Port(None,hi,cap)
        n,B,margin,lim,smooth,center,extra=recipe
        w=P.turn.Sections(p,q,int(n),B,margin,lim,smooth,center,o['order'],extra)
        paid=cfg['recovered_identity']
        if (paid['parent_sha256']!=cfg['turn']['field']['sha256'] or paid['six']!=[0.0]*6 or
            paid['failed_run']!=47403944069):raise ValueError('The saved six-derivative identity receipt changed')
        rec['old_physical_six']=paid['six'];rec['recovered_run']=paid['failed_run']
        edges=build.Edges(de['controls'],build.Fraction(float(pre['t'][j]))-build.Fraction(float(L))*build.Fraction(float(lo)),L,S,cut)
        prof=build.Profiles(edges,knots,o['metric_K']);cert=prof.certify(state)
        if not cert['passed']:raise ValueError('The saved target metric failed its radial certificate')
        jj=pre['jets'][:j+1,:,::o['hard_stride']];F=np.moveaxis(jj,1,0).reshape(6,-1,3)
        N,_,_,k0,_=P.diam.fit.W.geometry(F);k0=max(float(abs(k0).max()),1/(S*h*np.cos((cut+L*lo/S)/h)))
        z=F[0,:jj.shape[2]].copy();z[:,2]=0
        tt,uu=np.meshgrid(np.linspace(0,cut+(1-hi)*L/S,o['hard_rings']),np.arange(o['hard_angles'])*2*np.pi/o['hard_angles'],indexing='ij')
        xp,npole=old.old.actual_disk(S,H,h,axis,tt,uu)
        hard=(np.vstack((F[0],z,xp.reshape(-1,3))),np.vstack((N,N[:len(z)],npole.reshape(-1,3))))
        latest=load('numerator','controls');nf=load('numerator','field');ns=load('numerator','summary')
        if (ns['status']!='complete' or len(ns['steps'])!=7 or len(latest['c'])!=117 or not np.array_equal(latest['c'],nf['c'])
            or not np.array_equal(latest['metric'],state) or not np.array_equal(nf['parent_c'],saved['c'])):
            raise ValueError('The selected 117-control field changed')
        original=avg.Average(w,o);num=polar.Adjustment(original,saved['c'],o);fit=level.LevelSurface(num,latest['c'],o)
        hess=load('hessian','controls');baseworld=load('hessian','field');base_summary=load('hessian','summary')
        if (base_summary['status']!='complete' or len(base_summary['steps'])!=5 or len(hess['c'])!=101
            or not np.array_equal(hess['c'],baseworld['c']) or not np.array_equal(baseworld['parent_c'],latest['c'])
            or not np.array_equal(hess['metric'],state) or not np.array_equal(hess['cap'],latest['cap'])):
            raise ValueError('The last actual cross-height annulus changed')
        fit=cone.Radius(fit,hess['c'],o)
        sv=load('stretch','controls');sm=load('stretch','summary');lastworld=load('stretch','field');proof=load('height','summary')
        if (sm['status']!='complete' or len(sm['steps'])!=5 or proof['status']!='complete'
            or proof['result']['witness']['lower_hundredths']<142 or proof['reference_sha256']!=cfg['stretch']['controls']['sha256']
            or not np.array_equal(sv['metric'],state) or not np.array_equal(sv['c'],lastworld['c'])
            or not np.array_equal(lastworld['parent_c'],hess['c'])):raise ValueError('The previous shape or height proof changed')
        fit=move.Deformation(fit,sv['c'],o);rec['excluded_material_height_witness']=proof['result']['witness']
        c=np.zeros(fit.size);measured=lastworld;rec['old_shape_directions_repeated']=0;rec['old_amplitudes_repeated']=0
        sx,us=measured['x'][::17],measured['phi'][::19]
        chk=np.stack([fit.out(np.full_like(us,val),us,c) for val in sx],axis=1)-measured['physical'][:,::17,::19]
        err=np.max(abs(chk),axis=(1,2,3));rec['old_six_accepted_steps_replayed']=0;rec['old_selected_six']=err.tolist()
        if max(err)>5e-8:raise ValueError('The last stored transverse shape changed')
        rec.update(old_target_verified=cert['passed'],target_controls=state.tolist(),columns=fit.size,old_coefficients=sv['c'].tolist(),status='releasing the obstructed material height')
        save()
        def site(layout,peaks=False):
            nx,nu,nt,na,shift=layout;xs=np.linspace(0,1,nx);us=2*np.pi*(np.arange(nu)+shift)/nu
            if peaks:
                xs=np.unique(np.r_[xs,o['active_x']])
                a0=np.array(o['active_phi']);us=np.unique(np.r_[us,a0,2*np.pi-a0,np.pi-a0,np.pi+a0])%(2*np.pi);us=np.unique(us)
            ts=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nt)))/2
            return avg.Site(fit,xs,us),avg.Site(fit,ts,2*np.pi*(np.arange(na)+shift)/na,True)
        W,M=site(o['work'],True);V,U=site(o['check'],True)
        def measures(wsite,msite,c):
            y,_=old.stats(wsite,c,hard,k0);m,_=old.metric(msite,c,prof,state)
            f=wsite.field(c).reshape(6,-1,3);kh,_=avg.horizontal_rows(f,None,0,None)
            y['fixed_height_normal_curvature']=float(abs(kh).max());return y,m
        rec['initial_height_speeds']=[move.height_speed(z,c,prof,state) for z in (M,U)]
        for i,stage in enumerate(o['vertical_stages']):
            aa,bb=measures(W,M,c);cc,dd=measures(V,U,c)
            h0=move.height_speed(M,c,prof,state);h1=move.height_speed(U,c,prof,state)
            opts=dict(weights=stage[:4],limit=stage[4],trust=o['trust'],trust_rows=o['trust_rows'],exchanges=o['stretch_exchanges'])
            ds,details=move.solve(c,W,M,hard,k0,prof,state,opts)
            record=dict(index=i,work_before=aa,check_before=cc,height_before=[h0,h1],work_material_before=bb,check_material_before=dd,step=details,trials=[],accepted=False,
                        direction_file=file('released-material-height-direction-%d.npz'%i,c=c,ds=ds));rec['steps'].append(record);save()
            winner=None
            for amp in o['amplitudes']:
                t=c+amp*ds
                f,m=measures(W,M,t);f1,m1=measures(V,U,t)
                gains=[old.score(aa,bb,stage[:3])-old.score(f,m,stage[:3]),old.score(cc,dd,stage[:3])-old.score(f1,m1,stage[:3])]
                physical_drift=max(f['k_times_radius']-aa['k_times_radius'],f1['k_times_radius']-cc['k_times_radius'])
                metric_gain=min(bb['peak']-m['peak'],dd['peak']-m1['peak'])
                h2=move.height_speed(M,t,prof,state);h3=move.height_speed(U,t,prof,state)
                hg=np.array([h0['maximum']-h2['maximum'],h1['maximum']-h3['maximum']])
                score=gains+stage[3]*hg
                record['trials'].append(dict(amplitude=amp,weighted_gains=score.tolist(),height_speeds=[h2,h3],
                       maximum_bending_drift=physical_drift,minimum_metric_gain=metric_gain,work=f,check=f1,material=m,held_material=m1))
                if min(score)>1e-6 and physical_drift<o['vertical_bending_slack'] and metric_gain>o['vertical_metric_gain'] and min(hg)>1e-6 and (winner is None or sum(score)>winner[0]):
                    winner=sum(score),amp,t
            if winner:
                _,amp,c=winner;record.update(accepted=True,amplitude=amp)
            record['control_file']=file('actual-released-material-height-%d.npz'%i,c=c,metric=state,knots=knots,cap=cap,ring=j,recipe=recipe);save()
        del W,M,V,U;w.clear()
        rec['independent_height_speeds']=[];rec['full_world_chart_certificate']=fit.certificate(c)
        for i,layout in enumerate(o['held']):
            A,Z=site(layout);F=A.field(c);M=Z.field(c);phys=P.physical(F,A.ts,A.angles,hard,k0)
            kh,_=avg.horizontal_rows(F.reshape(6,-1,3),None,0,None);mr=P.metric(M,Z.ts,prof,state)
            u=Z.angles;T=G.const(np.full_like(u,hi));T[1,0]=1;U=G.const(u);U[0,1]=1
            end=q.raw(T,U);targets=np.stack((end[0,0],end[1,0],end[0,1],2*end[2,0],end[1,1],2*end[0,2]))
            rec['independent_height_speeds'].append(move.height_speed(Z,c,prof,state))
            rr=np.sum(F[0,:,:,:2]**2,axis=-1);xx=F[0,:,:,0];yy=F[0,:,:,1]
            phix=(xx*F[1,:,:,1]-yy*F[1,:,:,0])/rr;phiu=(xx*F[2,:,:,1]-yy*F[2,:,:,0])/rr
            phys['minimum_true_horizontal_radius']=float(np.sqrt(rr).min())
            phys['minimum_true_height_azimuth_jacobian']=float((F[1,:,:,2]*phiu-F[2,:,:,2]*phix).min())
            phys['minimum_true_height_derivative']=float(F[1,:,:,2].min())
            phys['parent_azimuth_at_peak']=phys['at'][1]
            rec['final'].append(dict(physical=phys,material=mr,jacobian=Z.jacobian(),true_height_normal_curvature=float(abs(kh).max()),
                       first_six=np.max(abs(M[:,0]-src(np.full_like(u,lo),u)),axis=(1,2)).tolist(),
                       last_six=np.max(abs(M[:,-1]-targets),axis=(1,2)).tolist(),
                       file=file('whole-released-material-height-wide-body-%d.npz'%i,x=A.ts,phi=A.angles,t=Z.ts,u=u,physical=F,
                                 material=M,maps=np.asarray(Z.maps),metric=state,c=c,parent_c=sv['c'],ring=j,cap=cap,recipe=recipe)))
            save();del A,Z,F,M;w.clear()
        u=2*np.pi*(np.arange(o['distance_angles'])+.374)/o['distance_angles'];xs=np.linspace(0,1,o['distance_rows'])
        ll=p.material(u)[0][0,0];rr=q.material(u)[0][0,0];X=np.stack([fit.out(np.full_like(u,t),ll+t*np.angle(np.exp(1j*(rr-ll))),c)[0] for t in xs])
        r=max(qr['physical']['radius'] for qr in rec['final']);pp=prof.read(np.array([lo,hi]),state)[1]
        rec['distance']=old.routes.screen(X,r,*pp,H,o['distance_levels'],1.e-6)
        rec['distance']['file']=file('released-material-height-wide-distances.npz',x=xs,u=u,X=X);rec.update(status='complete',
                   scope='Every accepted field has two horizontal variations and an independent vertical variation; both original hard collars and the fixed reference are preserved. The world-height and world-azimuth chart is globally ordered by the spline derivative constraints. Actual material height, full metric, full curvature, diameter, contacts and end jets are evaluated independently on every final layout. The original height obstruction does not transfer to this new vertical field.')
        save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
