"""Restore actual body coefficient files and move their horizontal sections to new heights."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r939_redistribute_the_true_physical_height_of_each_rolling_center_section_using_the_signed_schur_window_and_an_exact_total_height as physical
import r939_change_both_true_metric_columns_and_real_rolling_spheres_on_three_previously_height_folded_material_frames_with_independent_validation as joint
import r939_recover_the_stored_moving_center_surfaces_change_their_noncollinear_cross_sections_and_register_every_positive_outer_orbit_without_a_height_order_assumption as before
old=before.old;op=before.op;PER=2*np.pi

def mesh(law,x,u):
    z,phi=np.meshgrid(law.zl+law.L*np.unique(x),np.unique(u),indexing='ij')
    z=z.ravel();phi=phi.ravel()
    H=np.concatenate([law.source.center(z[j:j+1200],phi[j:j+1200]) for j in range(0,len(z),1200)],axis=1)
    return law.table(z,phi,H)

def concatenate(law,*parts):
    return law.table(np.concatenate([p[0] for p in parts]),np.concatenate([p[1] for p in parts]),np.concatenate([p[2] for p in parts],axis=1))

def local_search(law,table,seeds,rounds):
    z,u=table[:2];_,_,e=law.evaluate(table);metric=np.c_[(z-law.zl)/law.L,np.cos(u),np.sin(u)]
    picks=[]
    for i in np.argsort(e):
        if not picks or np.linalg.norm(metric[picks]-metric[i],axis=1).min()>.040:picks.append(int(i))
        if len(picks)>=seeds:break
    z=z[picks].copy();u=u[picks].copy();dz=law.L*.007;du=.038
    a,b=np.meshgrid([-1,0,1],[-1,0,1]);a=a.ravel();b=b.ravel()
    for _ in range(rounds):
        zz=np.clip(z[:,None]+dz*a,law.zl,law.zr);vv=np.mod(u[:,None]+du*b,PER)
        t=law.table(zz.ravel(),vv.ravel());v=law.evaluate(t)[2].reshape(len(z),9);ii=v.argmin(axis=1)
        z=zz[np.arange(len(z)),ii];u=vv[np.arange(len(u)),ii];dz*=.55;du*=.55
    return law.table(z,u)

def main():
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,required=True,type=Path)
    a=cli.parse_args();cfg=json.loads(a.config.read_bytes());spec=cfg['orbit_join'];out=a.out;out.mkdir(exist_ok=True)
    source=before.Archive(a.input/'bulk_return');recent=before.Archive(a.input/'fold_response')
    doc=dict(status='begin',frames=[]);start=time.perf_counter_ns()
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**v):
        f=out/name;np.savez_compressed(f,**v);b=f.read_bytes();return dict(name=name,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
    def read(key,k):return op.prior.before.read(a.input/key,cfg[key][k])
    try:
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)];amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        wide=F.wide;u=np.arange(2048)*PER/2048
        P=wide.raw(np.full_like(u,wide.ta),u);N=np.cross(P[2],P[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        oldrow=source.summary['families'][2];par=oldrow['parameters'];r=par['r']
        left=old.ports.Donor(wide,False,r);lo=float(np.max(P[0,:,2]-r*N[:,2])+.0045)
        F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
        init={}
        for j,tau in enumerate(spec['material_times']):
            prev=next(v for v in recent.summary['final_geometry'] if v['time']==tau)
            controls=next(v for v in recent.summary['pre'] if v['time']==tau);original=next(v for v in oldrow['frames'] if v['time']==tau)
            raw,_,_=F.field(tau)
            S=joint.original.Body(raw.body,cfg['round_centers'],tau,par,left,lo,r,cached=(source.member(original['mirror_curve']),original['mirror_displacements']))
            hard=joint.hardcloud(S,n,wide,r)
            frame=joint.model.Frame(S,tau,wide,.18,None,hard)
            frame.set(recent.member(controls['physical_coefficients'])['coeff'])
            law=physical.Height(frame.var,r);ret=recent.member(prev['file'])
            ix=np.arange(0,len(ret['z']),2)
            work=law.table(ret['z'][ix],ret['phi'][ix],ret['H'][:,ix]);crit=prev['physical']['location']
            work=concatenate(law,work,law.table(np.array([crit[0]]),np.array([crit[1]])))
            cuts=np.unique(law.spline_t);left0=cuts[:-1];span=np.diff(cuts)
            angles=np.arange(92)*PER/92
            broad=mesh(law,np.r_[cuts,left0+span*.31,left0+span*.74],angles)
            table=dict(time=tau,source=prev['file'],before=law.report(broad,law.c));doc['frames'].append(table);write()
            table['initial_passes']=law.fit(work,broad,hard,tau==0,spec['height_steps']);write()
            extrema=local_search(law,broad,32,6)
            table['before_local_exchange']=law.report(extrema,law.c)
            local=concatenate(law,work,extrema);table['local_passes']=law.fit(local,concatenate(law,broad,extrema),hard,tau==0,3)
            independent=mesh(law,np.r_[[0.,1.],left0+.15*span,left0+.46*span,left0+.89*span],PER*(np.arange(109)+.379)/109)
            last=local_search(law,independent,44,7)
            table['last_independent']=law.report(independent,law.c);table['last_local']=law.report(last,law.c)
            table['knots']=save('whole-physical-height-speed-'+str(j)+'.npz',knots=law.spline_t,speed=law.c,
                local_Z=last[0],local_phi=last[1],local_support=last[2],local_curvature=law.evaluate(last)[2],
                material_shape=frame.coef())
            table['rational_mass_pivot']=law.exact_pivot
            table['speed_interval']=[float(law.c.min()),float(law.c.max())];table['height_moment_error']=float(law.mass@law.c-1)
            q=np.linspace(law.zl,law.zr,601);zz,_,_=law.image(q);table['largest_vertical_displacement']=float(abs(zz-q).max());write()
            true=before.Physical(S,law)
            g,data=before.paid.measures(true,n,wide,tau,r,63,97,.293);table['outer']=g
            table['physical_file']=save('independent-outer-height-clock-'+str(j)+'.npz',**data);write()
            if min(table['last_local']['factor'],g['smallest_offset_factor'])<=.012:
                table['orbit_issue']='Retained local optimizer or separate actual layout finds a nonpositive or small true focal factor';write();continue
            frame.var=law;table['materials']=[]
            for it,desc in enumerate(spec['layouts']):
                xx,uu=joint.layout(*desc)
                try:
                    W,G,info,_=frame.measure(xx.ravel(),uu.ravel(),False);W=W.reshape((6,)+xx.shape+(3,));G=G.reshape(xx.shape+(2,2))
                    area=op.prior.area(W,xx);one=dict(chart=info,area=area,
                        hard=[float(np.max(abs(W[:,i]-frame.donors[k](xx[i],uu[i])))) for k,i in ((0,0),(1,-1))],
                        file=save('registered-height-clock-'+str(j)+'-'+str(it)+'.npz',W=W,G=G,x=xx,u=uu))
                    if tau==0.:init[it]=(G,area)
                    if it in init:one.update(relative_to_initial=op.prior.base.earlier.relative(init[it][0],W),area_ratio=area/init[it][1])
                    table['materials'].append(one)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:table['materials'].append(dict(issue=repr(e)))
                write()
        doc['status']='complete';write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
