"""New fixed-center supports with true physical donor collars; no old complete body is reevaluated."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
import r938_fixed_small_entropy_support_and_convex_physical_plane_coordinates as E
from r938_return_the_small_support_to_both_true_open_donors_by_physical_moments import MomentReturn
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain,metric_report,balls

def main():
    c=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_complete_worlds_repeated=0,
        old_calibrations_repeated=0,old_optimizations_repeated=0,old_active_peak_evaluations=0,candidates=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('FIXED_SMALL_SUPPORT_PROGRESS',json.dumps(dict(status=doc['status'],candidates=len(doc['candidates']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('world','paid_world'),('native','paid_native'),('core','paid_core')]:
            if info(tmp/folder/c[key]['name'])!=c[key]:raise ValueError('Changed retained hard definition '+key)
        with np.load(tmp/'world'/c['paid_world']['name'],allow_pickle=False) as a:z={k:a[k].copy() for k in a.files}
        with np.load(tmp/'native'/c['paid_native']['name'],allow_pickle=False) as a:native=K.NativeRuling.restore(a)
        with np.load(tmp/'core'/c['paid_core']['name'],allow_pickle=False) as a:
            par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')};CW=a['six_physical_jets'].copy()
        r=c['new_support_radius'];L=c['physical_length']
        rims=[K.RegisteredRim(z['left_X'],z['left_N'],z['left_u'],r),K.RegisteredRim(z['right_X'],z['right_N'],z['right_u'],r)]
        centers=np.vstack((z['left_X']-r*z['left_N'],z['right_X']-r*z['right_N']))
        hard=[K.Hard(native,par,L,j,c['native_flat_distance']) for j in range(2)]
        p0=native.p0+native.v*c['native_flat_distance'];pref=BPoly.from_derivatives([0.,L],[[p0,native.v,0.],[par['P'],-par['t'],-par['P']/par['S']**2]])
        for ci,temp in enumerate(c['new_temperatures']):
            rec=dict(temperature=temp,status='new_definition',layouts=[],physical_sections=[],cut_edges=[],chunks=[])
            doc['candidates'].append(rec);raw=E.FixedSupport(rims,centers,r,temp,c['support_batch'])
            f=out/('fixed-small-support-definition-'+str(ci)+'.npz')
            np.savez_compressed(f,centers=centers,radius=r,temperature=temp,configuration=json.dumps(c))
            rec['support_definition']=info(f);save()
            try:
                a0,u0=c['local_raw_center'];pts=[(a0,u0)];hs=c['new_local_steps']
                for h in hs:pts.extend(((a0+h,u0),(a0-h,u0),(a0,u0+h),(a0,u0-h)))
                pts=np.asarray(pts);W=raw.geometry(pts[:,0],pts[:,1])[2]
                f=out/('fixed-small-support-new-local-jets-'+str(ci)+'.npz')
                np.savez_compressed(f,raw_coordinates=pts,six_jets=W);rec['local_definition']=info(f)
                rec['new_local_difference_reads']=[]
                for j,h in enumerate(hs):
                    k=1+4*j;fd=np.stack(((W[0,k]-W[0,k+1])/(2*h),(W[0,k+2]-W[0,k+3])/(2*h)))
                    rec['new_local_difference_reads'].append(dict(step=h,first_absolute_errors=np.linalg.norm(fd-W[1:3,0],axis=1).tolist(),
                        position_jump=float(np.max(np.linalg.norm(W[0,k:k+4]-W[0,0],axis=1)))))
                outer=K.EndMatchedCoordinates(raw,hard,c)
                world=K.World(raw,hard,outer,c)
                world.rims=[E.PhysicalRim(hard[j],raw,j,L,c['donor_chart_extent'][j]) for j in range(2)]
                world.patches=[MomentReturn(world.rims[j],c['physical_core'][j],c['physical_return'][j]) for j in range(2)]
                f=out/('fixed-small-support-new-material-clock-'+str(ci)+'.npz')
                np.savez_compressed(f,clock_angles=outer.u,clock_values=outer.values,configuration=json.dumps(c))
                rec['clock_definition']=info(f);rec['initial_clock']=outer.report.copy()
                for side in range(2):
                    u=2*np.pi*(np.arange(c['new_cut_angles'])+.823)/c['new_cut_angles']
                    x=np.full(len(u),c['material_cut'][0] if side==0 else 1-c['material_cut'][1])
                    W=outer.geometry(x,u)[2];y,q=world.rims[side].project(W,u)
                    d=(1-2*side)*y[0];rec['cut_edges'].append(dict(side=side,minimum_physical_distance=float(d.min())))
                    f=out/('fixed-support-cut-'+str(ci)+'-'+str(side)+'.npz')
                    np.savez_compressed(f,x=x,u=u,six_jets=W,transverse=y,rim=q);rec['cut_edges'][-1]['definition']=info(f);save()
                    if d.min()<=1.05*c['physical_return'][side]:raise ArithmeticError('The material cut misses the new physical return')
                for j,(nr,nu,shift) in enumerate(c['new_layouts']):
                    x=(np.arange(nr)+.683)/nr;extra=[]
                    for side in range(2):
                        core=c['physical_core'][side];micro=.025*core
                        d=np.r_[micro*np.array([.27,1.37,2.57]),core*np.array([.23,.47,.83,1.27]),c['physical_return'][side]*np.array([.29,.71,1.19])]
                        extra.extend(d/L if side==0 else 1-d/L)
                    x=np.unique(np.r_[0.,x,extra,1.]);u=2*np.pi*(np.arange(nu)+shift)/nu
                    W=world.physical(L*x,u);rep,N=metric_report(W,pref(L*x))
                    f=out/('fixed-support-true-two-collar-world-'+str(ci)+'-'+str(j)+'.npz')
                    np.savez_compressed(f,x=x,u=u,six_physical_jets=W,unit_normal=N)
                    rec['layouts'].append(dict(definition=info(f),**rep,radial_points=len(x),angles=len(u),
                        coordinate_report=outer.report.copy(),collar_reports=[q.report.copy() for q in world.rims]))
                    rec['status']='complete_layout_'+str(j);save()
                X=W[0,::4,::8].reshape(-1,3);NN=N[::4,::8].reshape(-1,3)
                CN=np.cross(CW[2],CW[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
                li=np.arange(0,len(z['left_X']),128)
                X=np.vstack((X,CW[0].reshape(-1,3)[::12],z['left_X'][li],[0.,0.,par['H']]))
                NN=np.vstack((NN,CN.reshape(-1,3)[::12],z['left_N'][li],[0.,0.,1.]))
                refl=np.array([1.,1.,-1.]);X=np.vstack((X,X*refl));NN=np.vstack((NN,NN*refl))
                rec['new_complete_world_mixed_balls']=balls(X,NN,c['test_radius'],128);save()
                for side in range(2):
                    core=c['physical_core'][side];ret=c['physical_return'][side]
                    d=np.r_[0.,core*np.array([.17,.37,.67,.97,1.37,3.17]),ret*np.array([.173,.479,.827,1.031])]
                    u=2*np.pi*(np.arange(c['new_section_angles'])+.237)/c['new_section_angles']
                    yy,qq=np.broadcast_arrays(((1-2*side)*d)[:,None],u[None,:]);parts=[]
                    for k in range(0,yy.size,c['evaluation_batch']):
                        W=world.patches[side].graph(yy.ravel()[k:k+c['evaluation_batch']],qq.ravel()[k:k+c['evaluation_batch']])
                        f=out/('fixed-support-physical-section-'+str(ci)+'-'+str(side)+'-chunk-'+str(k)+'.npz')
                        np.savez_compressed(f,y=yy.ravel()[k:k+c['evaluation_batch']],q=qq.ravel()[k:k+c['evaluation_batch']],six_physical_jets=W)
                        rec['chunks'].append(info(f));parts.append(W);save()
                    W=np.concatenate(parts,axis=1).reshape(6,len(d),len(u),3);rep,N=metric_report(W,np.ones(len(d)))
                    f=out/('fixed-support-physical-section-'+str(ci)+'-'+str(side)+'.npz')
                    np.savez_compressed(f,y=(1-2*side)*d,u=u,six_physical_jets=W,unit_normal=N)
                    rec['physical_sections'].append(dict(side=side,definition=info(f),**rep,collar_report=world.rims[side].report.copy()))
                    save()
                rec['status']='both_new_complete_worlds_and_true_physical_sections_saved'
            except Exception as exc:
                rec['error']=repr(exc);rec['status']='partial_new_definition';traceback.print_exc()
            finally:save()
        doc['status']='new_fixed_support_definition_trials_retained'
        doc['scope']='The fixed center set and entropy formula are smooth independently of any detected local maxima. The previous radius/temperature bodies, active-peak worlds, positive clocks and all their scientific reads are not repeated. These new actual bodies still require one common metric, continuous hard-input transfer and a whole closed all-time tube certificate.'
    finally:
        save();print('FIXED_SMALL_SUPPORT_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
