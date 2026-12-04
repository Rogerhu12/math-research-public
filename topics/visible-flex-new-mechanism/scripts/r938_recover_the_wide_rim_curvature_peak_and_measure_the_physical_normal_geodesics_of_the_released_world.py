"""Repair the high angular rim traces and measure the same world through its normal geodesics."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_join_both_actual_wide_donors_by_new_nonconvex_fixed_height_meridians_and_test_the_full_material_and_world_charts as old
import r938_preserve_the_two_registered_mirror_lengths_while_releasing_the_other_nonconvex_wide_sections as model
import r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold as fit
G=old.G;mat=old.mat

import r938_confine_the_high_angular_components_of_the_two_true_wide_rim_jets_to_short_physical_collars as cuttail
import r938_follow_the_true_perpendicular_meridians_and_their_jacobi_fields_between_both_wide_material_rims as geo
from r938_fit_the_actual_nonconvex_wide_world_with_just_two_equal_mirror_meridians_and_test_all_registered_offsets import meridians

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring the eight-step physical world',stages=[],new_collars=[],ray_reads=[],old_optimizations=0,old_trials=0)
    def save():
        d['inner_ns']=time.perf_counter_ns()-start;old.geom.write_json(out/'summary.json',d)
    def load(g,k):
        q=cfg[g][k];p=a.input/g/q['name'];b=p.read_bytes()
        assert len(b)==q['bytes'] and hashlib.sha256(b).hexdigest()==q['sha256']
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);b=p.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        prev=load('equal_sections','summary');rec=prev['worlds'][2];assert rec['status']=='complete' and rec['proposal']['bump']==1
        D=load('port','selected')
        _,hard=old.parent.physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        left=hard[0].hard;cc=load('shape','rim');S,H,cut=[float(cc[k]) for k in ('S','H','cut')];L=o['material_length'];r=o['design_reach'];o['necessary_reach']=H/5
        pick=rec['proposal'];h,axis=o['radial_graph_poles'][pick['port']]
        cap=(S,H,cut,h,int(axis),L);lo=o['true_material_strips'];hi=1-lo;P=G.Port(left,lo);Q=G.Port(None,hi,cap)
        b,w=np.polynomial.legendre.leggauss(o['hard_collar_order']);t=lo*(1+b)/2;w=lo*w/2
        edges=[(G.Port(left,x),a) for x,a in zip(t,w)]+[(G.Port(None,1-x,cap),a) for x,a in zip(t,w)]
        seed=G.World(P,Q,G.Bump(*o['controlled_accelerations'][pick['bump']]),False,pick['length'],o['section_order'],edges,pick['end_width'])
        prevnew=load('two_mirrors','summary');assert prevnew['status']=='complete' and len(prevnew['stages'])==8
        v=load('two_mirrors','controls')['controls'];prior=model.Model(model.Family(seed,o['two_mirror_controls'],o['two_mirror_degree'],o['two_mirror_order']),v)
        paid=load('two_mirrors','physical');xi=paid['x'][::15];pu=paid['phi'][::23]
        replay=np.max(abs(prior.evaluate(xi,pu)[0]-paid['six'][:,::15,::23]),axis=(1,2,3))
        assert max(replay)<1e-8
        d['eight_step_replay']=replay.tolist();save()
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles'])
        mask=Xn[:,2]<.325;up,N=old.actual_disk(S,H,h,axis,*np.meshgrid(ox,old.ring(o['hard_angles']),indexing='ij'))
        fixed=(np.vstack((Xn[mask],up.reshape(-1,3))),np.vstack((Nn[mask],N.reshape(-1,3))))
        bank=cuttail.Spectrum(seed,o['rim_spectrum_count'])
        # The two prior fine-grid peaks define actual physical neighborhoods.
        # Include the mirror itself as well as nonzero offsets on both sides.
        hotx,hotu=prevnew['physical'][1]['location']
        def geometry_probe(surface,fine=False):
            dx=np.array([0.,.0008,.002,.004,.008,.013,.02,.033,.048,.065,.085,.108,.16])
            x=np.unique(np.clip(np.r_[np.linspace(0,1,71 if fine else 41),hotx+np.arange(-10,11)*.0017,
                                 dx,1-dx,surface.B.knots,surface.family.knots,.105,.895],0,1))
            offsets=np.array([0.,.0002,.0007,.0016,.003,.0045,.0069,.0092,.013,.018,.026,.039,.055])
            if fine:offsets=np.unique(np.r_[offsets,np.arange(1,24)*.00113])
            ph=np.unique(np.r_[np.linspace(0,np.pi/2,97 if fine else 55),offsets,np.pi/2-offsets,
                              np.pi*1.5-hotu+np.pi/2,hotu-np.pi*1.5])
            ph=ph[(ph>=0)&(ph<=np.pi/2)]
            f,R=surface.evaluate(x,ph);flat=f.reshape(6,-1,3);N,D,ar,cur,ray=old.geometry(flat)
            v=np.unravel_index(abs(cur).argmax(),cur.shape);idx=np.unravel_index(v[0],R.shape)
            return dict(peak=float(abs(cur[v])),location=[float(x[idx[0]]),float(ph[idx[1]])],n_sites=int(R.size),minimum_radial=float(R.min()),origin_radius=float(np.max(np.linalg.norm(flat[0],axis=-1))))
        d['old_peak_exact_neighborhood']=geometry_probe(prior,True);save()
        def grid(layout,world):
            nx,nphi,shift,nmark,nrings=layout
            near=np.array([0.,.0017,.0045,.009,.017,.032])
            x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,world.family.knots,seed.end_width,1-seed.end_width,
                              hotx,np.linspace(.015,.11,13),.305,.41,.442,.879,.973])
            gridu=2*np.pi*(np.arange(nphi)+shift)/nphi
            phi=np.unique(np.mod(np.r_[gridu,*[(j*np.pi/2)+np.r_[-near,near] for j in range(4)]],2*np.pi))
            l,q,need=old.last.registered_points(left,H,S,cut,h,axis,nmark,shift,o)
            rings=np.linspace(.012,.988,nrings);mark=2*np.pi*(np.arange(nmark)+shift)/nmark
            return fit.Grid(world,x,phi,fixed,(rings,mark,l,q,need),o)
        work0=grid(o['rim_work_grids'][0],prior);best=None
        for degree,width,release in o['rim_options']:
            assert 0<=degree<o['rim_spectrum_count']//2
            loc=cuttail.Localized(bank,degree,width,release)
            ff=model.Family(loc,o['two_mirror_controls'],o['two_mirror_degree'],o['rim_root_order'])
            try:
                trial=model.Model(ff,v);locate=geometry_probe(trial);met=work0.read(trial)
                value=met['objective']+1.3*r*max(0.,locate['peak']-met['curvature'])
                row=dict(degree=degree,width=width,amplitude_release=release,probe=locate,work=met,score=float(value))
                if best is None or value<best[0]:best=(value,trial,row)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:row=dict(degree=degree,width=width,amplitude_release=release,issue=repr(ex))
            d['new_collars'].append(row);save()
        if best is None:raise ArithmeticError('No physical collar variant survived')
        _,world,d['selected_collar']=best;fam=world.family
        monitor=grid(o['rim_monitor'],world);grids=[grid(row,world) for row in o['rim_work_grids']]
        d['starting_monitor']=monitor.read(world);d['selected_peak']=geometry_probe(world,True);save()
        def rays(surface,opt,title):
            rays,nt,nang,phase=opt;table=geo.Table(surface,nang)
            rep,arrays=geo.shoot(table,rays,nt,o['ray_arclength_limit'],phase)
            rep.update(kind=title,interpolation_nodes=nang,direct_six_error=table.compare_direct(111),
                       file=file('wide-geodesic-'+title+'.npz',**arrays));d['ray_reads'].append(rep);save()
        rays(prior,o['ray_configs'][0],'eight-step-parent')
        for j,spec in enumerate(o['rim_steps']):
            gridj=grids[j%len(grids)];s,der=gridj.read(world,True);delta,lp=fit.solve(v,der,spec,o)
            stage=dict(index=j,start=s,lp=lp,tests=[],accepted=False);d['stages'].append(stage);save()
            if delta is None:continue
            best=None;reference=monitor.read(world);focal=geometry_probe(world)
            def value(rep,p):return rep['objective']+1.3*r*max(0.,p['peak']-rep['curvature'])
            for weight in o['rim_fractions']:
                row=dict(fraction=weight);stage['tests'].append(row)
                try:
                    trial=model.Model(fam,v+weight*delta);work=gridj.read(trial);p=geometry_probe(trial)
                    row.update(work=work,focused=p)
                    if value(work,p)>=value(s,focal)-1e-5:continue
                    other=monitor.read(trial);row['monitor']=other
                    gain=(value(s,focal)-value(work,p)+value(reference,focal)-value(other,p))/2
                    if value(other,p)<=value(reference,focal)+.002 and gain>1e-5 and (best is None or gain>best[0]):best=(gain,weight,trial)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:row['issue']=str(ex)
            if best:
                _,weight,world=best;v=v+weight*delta;stage.update(accepted=True,selected_fraction=weight)
            stage['controls']=file('wide-angular-rim-tail-controls-%d.npz'%j,controls=v,direction=delta,length=np.array(world.target))
            save()
        d['final_peak']=geometry_probe(world,True);save()
        d['physical']=[];d['materials']=[];d['files']=[];fparts=[]
        d['mirror_lengths']=meridians(world,np.array([0.,np.pi/2]),o['two_mirror_independent_order']).tolist()
        for j,(nx,nu,shift) in enumerate(o['rim_physical_held']):
            phi=2*np.pi*(np.arange(nu)+shift)/nu
            x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,fam.knots,seed.end_width,1-seed.end_width,hotx])
            F,R=world.evaluate(x,phi);xx,uu=np.meshgrid(x,phi,indexing='ij');score,_=old.table(F,xx.ravel(),uu.ravel(),r,nu)
            lengths=meridians(world,phi,o['two_mirror_independent_order']);score.update(section_length_range=[float(min(lengths)),float(max(lengths))],minimum_radius=float(R.min()))
            d['physical'].append(score);fparts.append(F.reshape(6,-1,3));d['files'].append(file('wide-corrected-rim-tail-physical-%d.npz'%j,x=x,phi=phi,six=F,section_lengths=lengths));save()
        n=o['rim_final_marks'];ph=(np.arange(n)+.291)*2*np.pi/n
        le,ri,need=old.last.registered_points(left,H,S,cut,h,axis,n,.291,o)
        points=world.evaluate(np.linspace(.008,.992,27),ph)[0][0].reshape(-1,3)
        d['held_paths']=old.last.chain(np.vstack((le,points,ri)),n,need,H/5)
        W=np.concatenate(fparts,axis=1);N=old.geometry(W)[0];d['physical_balls']=old.paid.old.paid.probe.test_contacts(W[0],N,fixed,[r,H/5]);save()
        for m,(nr,na,shift) in enumerate(o['rim_material_held']):
            ts=np.linspace(lo,hi,nr);u=(np.arange(na)+shift)*2*np.pi/na
            tt,uu=np.meshgrid(ts,u,indexing='ij');fields=[];checks=[]
            for tr,ur in zip(tt,uu):
                F,read=mat.evaluate(world,tr,ur);fields.append(F);checks.append(read)
            Fm=np.stack(fields,axis=1);score,_=old.table(Fm,tt.ravel(),uu.ravel(),r,na)
            score.update(minimum_material_jacobian=min(q['minimum_material_jacobian'] for q in checks),minimum_phi_u=min(q['minimum_phi_u'] for q in checks))
            source=left(tt[0],uu[0]);td=G.const(tt[-1]);td[1,0]=1.;ud=G.const(uu[-1]);ud[0,1]=1.;b=Q.raw(td,ud)
            right=np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]])
            score.update(first_join_six=np.max(abs(Fm[:,0]-source),axis=(1,2)).tolist(),last_join_six=np.max(abs(Fm[:,-1]-right),axis=(1,2)).tolist())
            d['materials'].append(score);d['files'].append(file('wide-corrected-rim-tail-material-%d.npz'%m,t=ts,u=u,six=Fm));save()
        for m,setup in enumerate(o['ray_configs']):rays(world,setup,'new-physical-'+str(m))
        d.update(status='complete',scope='The angular Fourier tables define the smooth part; the original finite lower and analytic upper donor functions supply all remaining hard traces, and the new true meridian roots are solved after changing the physical field. The curvature and reach values are sampled. The normal geodesics and Jacobi fields concern this physical surface with fixed marked rims. They are numerical observations in the indicated angular Hermite interpolant. No finite-tolerance exclusion follows just from a geodesic or Jacobi discrepancy.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
