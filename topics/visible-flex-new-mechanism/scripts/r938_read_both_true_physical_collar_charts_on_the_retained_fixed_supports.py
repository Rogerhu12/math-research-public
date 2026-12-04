"""Read new physical collar charts and inverse boundary maps on retained fixed smooth support bodies."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
import r938_fixed_small_entropy_support_and_convex_physical_plane_coordinates as E
import r938_physical_plane_inverse_jets_with_the_actual_parameter_maps as J
from r938_return_the_small_support_to_both_true_open_donors_by_physical_moments import MomentReturn
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain,metric_report,balls

def inverse_chart(rim,y,q):
    g,e,ee,N=rim.frame(q);target=np.stack((g[0]+y[:,None]*ee[0],ee[0],g[1]+y[:,None]*ee[1],np.zeros_like(g[0]),ee[1],g[2]+y[:,None]*ee[2]))
    plane=[np.stack((a,b),axis=1) for a,b in zip(e,ee)]
    a,u=rim.raw.plane_coordinates(plane,target,rim.raw.rims[rim.side].lift(q),rim.report)
    W,maps=J.plane_foot(lambda a,u:rim.raw.geometry(a,u)[2],plane,target,a,u,-2.,3.,rim.report,return_maps=True)
    return W,maps

def main():
    c=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    started=time.perf_counter_ns();doc=dict(status='entered',old_local_difference_programs_repeated=0,old_material_clocks_repeated=0,
        old_cut_edges_repeated=0,old_active_peak_programs_repeated=0,candidates=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('FIXED_SUPPORT_CHART_PROGRESS',json.dumps(dict(status=doc['status'],candidates=len(doc['candidates']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('native','paid_native'),('core','paid_core'),('world','paid_world')]:
            if info(tmp/folder/c[key]['name'])!=c[key]:raise ValueError('Changed hard definition '+key)
        with np.load(tmp/'world'/c['paid_world']['name'],allow_pickle=False) as f:z={k:f[k].copy() for k in f.files}
        with np.load(tmp/'native'/c['paid_native']['name'],allow_pickle=False) as f:native=K.NativeRuling.restore(f)
        with np.load(tmp/'core'/c['paid_core']['name'],allow_pickle=False) as f:
            par={k:float(f[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')};CW=f['six_physical_jets'].copy()
        L=c['physical_length'];hard=[K.Hard(native,par,L,j,c['native_flat_distance']) for j in range(2)]
        for ci,definition in enumerate(c['paid_fixed_definitions']):
            path=tmp/'fixed'/definition['name']
            if info(path)!=definition:raise ValueError('Changed retained fixed support')
            with np.load(path,allow_pickle=False) as f:C=f['centers'].copy();r=float(f['radius']);temp=float(f['temperature'])
            rr=[K.RegisteredRim(z['left_X'],z['left_N'],z['left_u'],r),K.RegisteredRim(z['right_X'],z['right_N'],z['right_u'],r)]
            raw=E.FixedSupport(rr,C,r,temp,c['support_batch']);rims=[E.PhysicalRim(hard[j],raw,j,L,c['donor_chart_extent'][j]) for j in range(2)]
            patches=[MomentReturn(rims[j],c['physical_core'][j],c['physical_return'][j]) for j in range(2)]
            rec=dict(input=definition,temperature=temp,anchors=[],physical_sections=[],chunks=[],raw_layouts=[],errors=[])
            doc['candidates'].append(rec);save()
            for side in range(2):
                try:
                    u=2*np.pi*(np.arange(c['anchor_angles'])+.113)/c['anchor_angles']
                    for distance in (0.,c['physical_return'][side]):
                        y=np.full(len(u),(1-2*side)*distance);pieces=[];mp=[[],[]]
                        for k in range(0,len(u),c['evaluation_batch']):
                            W,m=inverse_chart(rims[side],y[k:k+c['evaluation_batch']],u[k:k+c['evaluation_batch']])
                            pieces.append(W);mp[0].append(m[0]);mp[1].append(m[1])
                        W=np.concatenate(pieces,axis=1);a,b=(np.concatenate(q,axis=1) for q in mp)
                        f=out/('fixed-support-physical-anchor-'+str(ci)+'-'+str(side)+'-'+str(int(distance>0))+'.npz')
                        np.savez_compressed(f,physical_y=y,original_u=u,six_physical_jets=W,raw_radial_inverse_six=a,raw_angle_inverse_six=b)
                        g,e,ee,N=hard[side].frame(u)
                        rec['anchors'].append(dict(side=side,physical_distance=distance,definition=info(f),
                            raw_radial_coordinate_range=[float(a[0].min()),float(a[0].max())],
                            minimum_gauss_angle_derivative=float(b[2].min()),maximum_gauss_angle_derivative=float(b[2].max()),
                            maximum_plane_height=float(np.max(abs(np.sum((W[0]-g[0]-y[:,None]*ee[0])*N[0],axis=1)))),
                            report=rims[side].report.copy()));save()
                except Exception as ex:rec['errors'].append(dict(stage='anchors',side=side,error=repr(ex)));traceback.print_exc();save()
                try:
                    core=c['physical_core'][side];ret=c['physical_return'][side]
                    d=np.r_[0.,core*np.array([.17,.37,.67,.97,1.37,3.17]),ret*np.array([.173,.479,.827,1.031])]
                    u=2*np.pi*(np.arange(c['new_section_angles'])+.237)/c['new_section_angles']
                    yy,qq=np.broadcast_arrays(((1-2*side)*d)[:,None],u[None,:]);parts=[]
                    for k in range(0,yy.size,c['evaluation_batch']):
                        y=yy.ravel()[k:k+c['evaluation_batch']];q=qq.ravel()[k:k+c['evaluation_batch']]
                        W=patches[side].graph(y,q)
                        f=out/('new-fixed-support-section-'+str(ci)+'-'+str(side)+'-chunk-'+str(k)+'.npz')
                        np.savez_compressed(f,y=y,q=q,six_physical_jets=W);rec['chunks'].append(dict(side=side,first=k,definition=info(f)))
                        parts.append(W);save()
                    W=np.concatenate(parts,axis=1).reshape(6,len(d),len(u),3);rep,N=metric_report(W,np.ones(len(d)))
                    f=out/('new-fixed-support-physical-section-'+str(ci)+'-'+str(side)+'.npz')
                    np.savez_compressed(f,y=(1-2*side)*d,u=u,six_physical_jets=W,unit_normal=N)
                    X=W[0].reshape(-1,3);NN=N.reshape(-1,3);R=np.array([1.,1.,-1.])
                    rec['physical_sections'].append(dict(side=side,definition=info(f),**rep,
                        own_and_reflection_balls=balls(np.vstack((X,X*R)),np.vstack((NN,NN*R)),c['test_radius'],128),
                        report=rims[side].report.copy()));save()
                except Exception as ex:rec['errors'].append(dict(stage='physical_section',side=side,error=repr(ex)));traceback.print_exc();save()
            for j,(nr,nu,shift) in enumerate(c['new_raw_layouts']):
                try:
                    a=(np.arange(nr)+.413)/nr;u=2*np.pi*(np.arange(nu)+shift)/nu
                    aa,uu=np.broadcast_arrays(a[:,None],u[None,:]);W=raw.geometry(aa.ravel(),uu.ravel())[2].reshape(6,nr,nu,3)
                    rep,N=metric_report(W,np.ones(nr));f=out/('new-fixed-support-raw-annulus-'+str(ci)+'-'+str(j)+'.npz')
                    np.savez_compressed(f,raw_radial=a,raw_angle=u,six_jets=W,unit_normal=N)
                    rec['raw_layouts'].append(dict(definition=info(f),**rep,minimum_height_derivative_at_fixed_gauss_longitude=float(W[1,:,:,2].min())))
                    save()
                except Exception as ex:rec['errors'].append(dict(stage='raw_layout',layout=j,error=repr(ex)));traceback.print_exc();save()
            rec['status']='independent_physical_charts_and_raw_support_retained';save()
        doc['status']='all_new_chart_reads_retained'
        doc['scope']='Physical sections are read directly in signed transverse distance and the original rim angle. The failed material clock is not used. Exact raw inverse parameter two-jets are retained for constructing a new global chart. Fixed-support convexity does not prove that the subsequent collar modification preserves the same tube, nor that the whole body has a rotational metric.'
    finally:
        save();print('FIXED_SUPPORT_CHART_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
