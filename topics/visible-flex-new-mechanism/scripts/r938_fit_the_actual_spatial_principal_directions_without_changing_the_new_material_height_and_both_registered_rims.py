"""Read the paid ring-50 surface, then change its reciprocal radius on the original registered metric."""
import argparse,hashlib,json,time,traceback
import r938_change_the_actual_low_wide_principal_bends_by_clamped_quadratic_patches_in_physical_height_and_azimuth as bend
import r938_prescribe_a_new_physical_height_speed_on_each_wide_material_meridian_and_invert_the_actual_complete_world as clock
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
        this=load('released','controls');rr=load('released','summary');held=[load('released','field0'),load('released','field')]
        if (rr['status']!='complete' or len(rr['steps'])!=6 or not np.array_equal(this['metric'],state)
            or not all(np.array_equal(this['c'],qf['c']) and np.array_equal(qf['parent_c'],sv['c']) for qf in held)):
            raise ValueError('The released three-component field changed')
        cl=load('height_register','summary')
        ch=[load('height_register','field0'),load('height_register','field')]
        if (cl['status']!='complete' or cl['selected']!=[.28,.17] or not all(np.array_equal(f0['c'],this['c']) and
            np.array_equal(f0['physical'],b0['physical']) for f0,b0 in zip(ch,held))):
            raise ValueError('The two complete registered fields changed')
        fit=bend.Bend(fit,this['c'],ch,o);c=np.zeros(fit.size)
        reg=(clock.Travel(prof,state,2*o['travel_order']),cl['selected'],o['open_label_fraction'])
        rec.update(status='changing the true principal bends on the registered image',
            previous_height_registration_solves=0,old_shape_LPs=0,anchors=fit.selected,patches=fit.windows,columns=fit.size,steps=[],final=[])
        # Both complete fields are reconstructed only on the identity subsets.
        identity=[]
        for b0 in ch:
            X=bend.Site(fit,b0['x'][::22],b0['phi'][::21]);M=bend.Site(fit,b0['t'][::11],b0['u'][::17],True,reg)
            xx=np.max(abs(X.field(c)-b0['physical'][:,::22,::21]),axis=(1,2,3))
            mm=np.max(abs(M.field(c)-b0['material'][:,::11,::17]),axis=(1,2,3))
            if max(np.max(xx),np.max(mm))>5e-8:raise ValueError('The registered physical identity changed')
            identity.append(dict(world=xx.tolist(),material=mm.tolist()))
        rec['identity']=identity;save()
        def site(layout,active=False):
            nx,nu,nt,na,shift=layout;xs=np.linspace(0.,1.,nx);us=2*np.pi*(np.arange(nu)+shift)/nu
            if active:
                xs=np.unique(np.r_[xs,o['fresh_active_x']]);us0=np.array(o['fresh_active_phi'])
                us=np.unique(np.r_[us,us0,2*np.pi-us0,np.pi-us0,np.pi+us0])
            ts=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nt)))/2
            return bend.Site(fit,xs,us),bend.Site(fit,ts,2*np.pi*(np.arange(na)+shift)/na,True,reg)
        W,M=site(o['work'],True);V,U=site(o['check'],True)
        def measures(site,mark,c):
            p,_=old.stats(site,c,hard,k0);m,_=old.metric(mark,c,prof,state)
            return p,m
        for i,stage in enumerate(o['bend_stages']):
            p0,m0=measures(W,M,c);p1,m1=measures(V,U,c)
            opts=dict(weights=stage[:3],limit=stage[3],trust=o['trust'],trust_rows=o['trust_rows'],exchanges=o['bend_exchanges'])
            ds,info=bend.direction(c,W,M,hard,k0,prof,state,opts)
            record=dict(index=i,step=info,work_before=p0,check_before=p1,trials=[],accepted=False,
                       direction_file=file('true-world-principal-patch-direction-%d.npz'%i,c=c,ds=ds))
            rec['steps'].append(record);save();winner=None
            for amp in o['bend_amplitudes']:
                c1=c+amp*ds;p2,m2=measures(W,M,c1);p3,m3=measures(V,U,c1)
                g=[old.score(p0,m0,stage[:3])-old.score(p2,m2,stage[:3]),old.score(p1,m1,stage[:3])-old.score(p3,m3,stage[:3])]
                curv=min(p0['k_times_radius']-p2['k_times_radius'],p1['k_times_radius']-p3['k_times_radius'])
                metric=max(m2['peak']-m0['peak'],m3['peak']-m1['peak'])
                record['trials'].append(dict(amp=amp,gains=g,bending_gain=curv,metric_drift=metric,work=p2,check=p3,work_metric=m2,check_metric=m3))
                if min(g)>0 and curv>0 and metric<o['patch_metric_drift'] and (winner is None or sum(g)>winner[0]):
                    winner=sum(g),amp,c1
            if winner:
                _,amp,c=winner;record.update(accepted=True,amplitude=amp)
            record['controls']=file('actual-selected-wide-principal-patches-%d.npz'%i,c=c,metric=state,cap=cap,knots=knots,
                       ring=j,recipe=recipe,patches=np.array(fit.windows),parent_c=this['c']);save()
        del W,M,V,U;w.clear()
        for i,b0 in enumerate(ch):
            A,Z=bend.Site(fit,b0['x'],b0['phi']),bend.Site(fit,b0['t'],b0['u'],True,reg)
            F=A.field(c);U=Z.field(c);phys=P.physical(F,A.ts,A.angles,hard,k0);m=P.metric(U,Z.ts,prof,state)
            z0,phi0=bend.chart(F.reshape(6,-1,3));det=z0[1]*phi0[2]-z0[2]*phi0[1]
            rec['final'].append(dict(physical=phys,material=m,maximum_height_delta=float(abs(U[:,:,:,2]-b0['material'][:,:,:,2]).max()),
                       height_azimuth_jacobian_min=float(det.min()),relative_radius_bound=fit.room(c),jacobian=Z.jacobian(),
                       first_six=np.max(abs(U[:,0]-b0['material'][:,0]),axis=(1,2)).tolist(),
                       last_six=np.max(abs(U[:,-1]-b0['material'][:,-1]),axis=(1,2)).tolist(),
                       file=file('complete-wide-principal-bends-on-the-new-height-register-%d.npz'%i,physical=F,material=U,x=A.ts,
                                 phi=A.angles,t=Z.ts,u=Z.angles,maps=np.array(Z.maps),c=c,parent_c=this['c'],metric=state,cap=cap,
                                 ring=j,recipe=recipe,patches=np.array(fit.windows),height_widths=cl['selected'])))
            save();del A,Z,F,U;w.clear()
        rec.update(status='complete',scope='The true physical height and azimuth are preserved; the actual physical radial shape changes. Both independently sampled principal curvatures, ordered contacts, material metric and all supplied end jets are read again. The protected original material height calibration and chart stay fixed. No global curvature or reach certificate is inferred from finite extrema.');save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
