"""Build actual intermediate support surfaces and use the same initial material metric at the intervening phases."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r939_continue_the_whole_registered_rolling_surface_in_physical_time_while_rebuilding_the_true_polar_port_and_both_zero_acceleration_moments as timing
import r939_transport_complete_center_surfaces_in_height_and_restore_the_moving_polar_donor_over_a_finite_physical_collar as transport
meas=timing.measured;before=meas.before;base=timing.source.base

def area(W,x):
    F=np.cross(W[2],W[1]);dens=np.linalg.norm(F,axis=-1)
    return float(2*np.pi*np.trapezoid(np.mean(dens,axis=1),x[:,0]))

def field(br,lab,x,u):
    A,margin=timing.change.geom.labels.material(x,u,lab)
    W,info=br.field(A[0,0].reshape(x.shape),A[1,0].reshape(x.shape))
    return timing.change.geom.labels.pull(W,A),info

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());q=cfg['time_transfer'];schedule=cfg['pose_transport'];pin=cfg['joint_return'];ret=cfg['moment_return']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='building new intermediate physical supports',center_times=[],material_times=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def put(name,**kw):
        f=a.out/name;np.savez_compressed(f,**kw);b=f.read_bytes();return dict(name=name,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
    try:
        native=before.read(a.input/'native',cfg['native']['samples'])
        nets=[before.read(a.input/'joint_return',pin['net'+str(i)]) for i in range(5)]
        amps=[before.read(a.input/'moment_return',ret['amp'+str(i)])['amp'] for i in range(5)]
        F=transport.Family(native,cfg['shifted']['ring'],nets,amps,cfg['moving_center_spectra'],q['amplitude'],schedule)
        work=before.read(a.input/'moment_return',ret['initial_work']);x0,u0=work['x'],work['u']
        x1,u1=np.meshgrid(np.unique(np.r_[0.,1.,(np.arange(33)+.412)/33,.0044,.012,.031,.057,.945,.972,.992,.997]),2*np.pi*(np.arange(49)+.283)/49,indexing='ij')
        r=q['radius'];r0=F.r;br0,lab0,_=F.field(0.)
        orig,inf=field(br0,lab0,x1,u1);Gref=[work['G'],base.earlier.gram(orig)];area0=[area(work['W'],x0),area(orig,x1)]
        xp=x0.ravel()[[0,75,199,411,-1]];up=u0.ravel()[[0,75,199,411,-1]]
        small,_=field(br0,lab0,xp,up)
        err=abs(small-work['W'].reshape(6,-1,3)[:,[0,75,199,411,-1]]).max(axis=(1,2))
        doc.update(initial_recovery_errors=err.tolist(),registered_label_row_margin=F.label_margin,source_run=ret['run'],amplitude=q['amplitude'],
            reference_area_samples=area0,new_reference=put('new-time-reference-initial.npz',W=orig,G=Gref[1],x=x1,u=u1));write()
        if err.max()>2e-5:raise ArithmeticError('Time continuation failed to recover the selected initial physical surface')
        keep={};rs=[]
        for j in range(1,17):
            t=j/16;br,lab,pr=F.field(t);B=br.B;wd=cfg['moving_center_spectra']['widths']
            z,u=meas.planes(B,r0,wd,True)
            # Include both transported physical knot nets and the stopped-donor and warp boundaries.
            zextra=[B.z1-schedule['depth'],B.z1-2*schedule['depth']]
            for h in (schedule['lock'],schedule['lock']+schedule['ramp']):
                zextra.extend([B.z0+B.span*h,B.z1-B.span*h])
            for src in br.parents:
                targets=np.unique(src.B.z0+src.B.span*src.B.t)
                lo=np.full_like(targets,B.z0);hi=np.full_like(targets,B.z1)
                for it in range(48):
                    zz=(lo+hi)/2;f=transport.axial_weight((zz-B.z0)/B.span,schedule['lock'],schedule['ramp'])[0]
                    smaller=zz+(src.B.z1-B.z1)*f<targets
                    lo=np.where(smaller,zz,lo);hi=np.where(smaller,hi,zz)
                zextra.extend((lo+hi)/2)
            zg=np.unique(np.r_[z,zextra]);ug=np.unique(u);zz,uu=np.meshgrid(zg,ug,indexing='ij')
            z,u=zz.ravel(),uu.ravel();H=br.center(z,u);aa=np.hypot(1.,H[1]);cur=H[2]/aa**3
            info=dict(time=t,source=pr,angular_radius=float(H[5].min()),minimum_actual_height_slope=float((1-r0*cur).min()),minimum_far_height_slope=float((1-(r+r0)*cur).min()))
            try:
                J=np.broadcast_to(np.eye(2),(len(z),2,2));X,N,G,K,_,C,_=base.geom(H,z,u,r0,J)
                pp=H[1];a0=np.hypot(1.,pp);b0=H[4];rho=H[5];al=1/(r+r0)
                room=al*(a0**3+b0*b0/(1/a0+al*rho))-H[2]
                kk=int(np.argmin(room));info.update(exact_parallel_margin_minimum=float(room[kk]),sharp_witness=[float(z[kk]),float(u[kk])])
                info.update(bending=before.sample(H,z,u),field=put(f'intermediate-physical-center-{j}.npz',z=z,theta=u,h=H,k=K,X=X,N=N))
            except np.linalg.LinAlgError as e:info['center_issue']=repr(e)
            legal=info['minimum_actual_height_slope']>.00001 and info['angular_radius']>0 and 'bending' in info
            if legal:rs.append((info['bending']['peak'],j))
            keep[j]=(br,lab,legal);doc['center_times'].append(info);write()
        picks=sorted(set([2,4,6,8,10,12,14,16]+[j for _,j in sorted([z for z in rs if z[1]%2==1],reverse=True)[:2]]))
        for j in picks:
            t=j/16;br,lab,legal=keep[j];b=br.body;row=dict(time=t,layouts=[],status='pending');doc['material_times'].append(row)
            if not legal:
                row['status']='The actual intermediate height or radius failed on its physical grid';write();continue
            try:
                hx,hn=base.earlier.cloud(F.wide,b,native);cz=hx[:,2]-r0*hn[:,2];ok=(cz<=br.B.z0)|(cz>=br.B.z1)
                for m,(x,u) in enumerate(((x0,u0),(x1,u1))):
                    W,chart=field(br,lab,x,u);G=base.earlier.gram(W)
                    rel=base.earlier.relative(Gref[m],W);met=base.earlier.old.earlier.energy.metrics(W,(hx[ok],hn[ok]),r)
                    left=F.wide.raw(np.full(len(u[0]),F.wide.ta),u[0]+b.beta);right=b.cap.upper(np.full(len(u[0]),1.68),u[0],1.68)
                    scale=np.array([1.,1.68,1.,1.68**2,1.68,1.])[:,None,None]
                    hard=[np.max(abs(W[:,k]-v*scale),axis=(1,2)).tolist() for k,v in ((0,left),(-1,right))]
                    row['layouts'].append(dict(relative_to_same_initial_form=rel,quadrature_area_ratio=area(W,x)/area0[m],geometry=met,chart=chart,both_hard_six=hard,
                        field=put(f'intermediate-true-material-{j}-{m}.npz',W=W,G=G,x=x,u=u)));write()
                row['status']='complete';write()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row.update(status='partial',issue=repr(e));write()
        doc.update(status='complete with per-time status',scope='The donor-corrected physical surface varies continuously with rest through second order at the quarter-time nodes. Its true terminal pole is 1.36. All original data on both open collars persist. The two principal curvatures, ordered ball tests and relative metric are finite measurements.');write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
