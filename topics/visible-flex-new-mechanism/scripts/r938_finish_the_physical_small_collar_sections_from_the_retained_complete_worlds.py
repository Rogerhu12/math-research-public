"""Finish only new physical thin sections and locate material stretching in retained complete small worlds."""
import json,sys,time
from pathlib import Path
import numpy as np
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain,metric_report,balls

def cross_balls(X,N,Y,M,r):
    best=np.full((2,2),-np.inf)
    for first in range(0,len(X),64):
        d=Y[None]-X[first:first+64,None];d2=np.sum(d*d,axis=-1)
        a=np.einsum('ik,ijk->ij',N[first:first+64],d)
        b=-np.einsum('jk,ijk->ij',M,d)
        for i,q in enumerate((a,b)):
            for j,sg in enumerate((1.,-1.)):best[i,j]=max(best[i,j],float(np.max(2*r*sg*q-d2)))
    return dict(new_to_old=best[0].tolist(),old_to_new=best[1].tolist(),new_points=len(X),old_points=len(Y))

def main():
    c=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_complete_layouts_repeated=0,old_signed_ball_programs_repeated=0,
        old_clock_calibrations_repeated=0,old_derivative_comparisons_repeated=0,old_cut_edges_repeated=0,
        previous_unretained_section_angles_not_repeated=True,material_stretch_locations=[],physical_sections=[],chunks=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('SMALL_COLLAR_SECTION_PROGRESS',json.dumps(dict(status=doc['status'],chunks=len(doc['chunks']),
            sections=len(doc['physical_sections']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for rec in c['paid_completed']:
            if info(tmp/'completed'/rec['name'])!=rec:raise ValueError('Changed retained new world '+rec['name'])
        for folder,key in [('native','paid_native'),('world','paid_world'),('shape','paid_shape'),('core','paid_core')]:
            if info(tmp/folder/c[key]['name'])!=c[key]:raise ValueError('Changed original input '+key)
        with np.load(tmp/'completed'/c['paid_coordinate']['name'],allow_pickle=False) as a:
            clock=(a['clock_angles'].copy(),a['clock_values'].copy())
        world,data=K.restore(tmp,c,clock=clock);doc['restored_coordinate_definition']=c['paid_coordinate']
        old_cloud=None
        for rec in c['paid_material_layouts']:
            with np.load(tmp/'completed'/rec['name'],allow_pickle=False) as a:
                x,u,W,N=(a[k].copy() for k in ('x','u','six_physical_jets','unit_normal'))
            E=np.sum(W[1]**2,axis=-1);C=np.sum(W[2]**2,axis=-1);F=np.sum(W[1]*W[2],axis=-1)
            row=dict(input=rec)
            for key,z in [('radial',E),('angular',C)]:
                i,j=np.unravel_index(np.argmax(z),z.shape)
                row[key]=dict(x=float(x[i]),u=float(u[j]),squared_radial_speed=float(E[i,j]),
                    squared_angular_speed=float(C[i,j]),mixed_product=float(F[i,j]),
                    world_point=W[0,i,j].tolist(),physical_radial_tangent=W[1,i,j].tolist(),angular_tangent=W[2,i,j].tolist())
            doc['material_stretch_locations'].append(row)
            old_cloud=(W[0,::4,::8].reshape(-1,3),N[::4,::8].reshape(-1,3))
        doc['status']='retained_clock_and_two_stretch_locations_read';save()
        fresh=[]
        for side in range(2):
            core=c['physical_core'][side];extent=c['physical_return'][side]
            d=np.unique(np.r_[0.,core*np.array(c['new_section_core_fractions']),extent*np.array(c['new_section_return_fractions'])])
            u=2*np.pi*(np.arange(c['new_section_angles'])+c['new_section_shift'])/c['new_section_angles']
            yy,qq=np.broadcast_arrays(((1-2*side)*d)[:,None],u[None,:]);parts=[]
            for k in range(0,yy.size,c['evaluation_batch']):
                y=yy.ravel()[k:k+c['evaluation_batch']];q=qq.ravel()[k:k+c['evaluation_batch']]
                try:W=world.patches[side].graph(y,q)
                except BaseException:
                    doc['failed_section_chunk']=dict(side=side,first=k,size=len(y),distance_range=[float(y.min()),float(y.max())],
                        original_angle_range=[float(q.min()),float(q.max())]);raise
                f=out/('new-small-physical-section-'+str(side)+'-chunk-'+str(k)+'.npz')
                np.savez_compressed(f,signed_transverse_distance=y,original_rim_angle=q,six_physical_transverse_jets=W)
                doc['chunks'].append(dict(side=side,first=k,definition=info(f)));parts.append(W);save()
            W=np.concatenate(parts,axis=1).reshape(6,len(d),len(u),3)
            rep,N=metric_report(W,np.ones(len(d)))
            f=out/('new-small-true-transverse-collar-section-'+str(side)+'.npz')
            np.savez_compressed(f,signed_transverse_distance=(1-2*side)*d,original_rim_angle=u,six_physical_transverse_jets=W,unit_normal=N)
            doc['physical_sections'].append(dict(side=side,definition=info(f),**rep,report=world.rims[side].report.copy()))
            fresh.append((W[0,:,::3].reshape(-1,3),N[:,::3].reshape(-1,3)))
            doc['status']='new_physical_section_'+str(side)+'_complete';save()
        X=np.vstack([q[0] for q in fresh]);N=np.vstack([q[1] for q in fresh])
        Y,M=old_cloud;C=data['core_W'];CN=np.cross(C[2],C[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
        z=data['definition'];sel=np.arange(0,len(z['left_X']),128)
        Y=np.vstack((Y,C[0].reshape(-1,3)[::12],z['left_X'][sel],[0.,0.,data['par']['H']]))
        M=np.vstack((M,CN.reshape(-1,3)[::12],z['left_N'][sel],[0.,0.,1.]))
        refl=np.array([1.,1.,-1.]);X=np.vstack((X,X*refl));N=np.vstack((N,N*refl));Y=np.vstack((Y,Y*refl));M=np.vstack((M,M*refl))
        doc['new_section_self_and_reflection_balls']=balls(X,N,c['test_radius'],128)
        doc['new_section_against_retained_complete_world_balls']=cross_balls(X,N,Y,M,c['test_radius'])
        doc['status']='both_new_physical_small_collar_sections_and_new_mixed_pairs_complete'
        doc['scope']='Only the stored material clock and original shape definition are restored. Both original complete layouts, derivative comparisons, cut-edge programs and their old-old signed pairs are retained without recomputation. New transverse grids use different angular points from every unretained partial section; every new successful chunk is saved immediately. The plane-foot equations and physical surface are unchanged, with damped Newton for their roots. New rows and mixed pairs are numerical geometry readings, not a continuous reach or common-metric certificate.'
    finally:
        save();print('SMALL_COLLAR_SECTION_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
