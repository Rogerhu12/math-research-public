"""Read all directed supporting planes of the new actual ruled rim and two genuine receiving caps."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r938_use_an_exact_noncircular_core_and_read_all_remaining_registered_meridian_frames import Core
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra

def norm(v):return np.linalg.norm(v,axis=-1)
def plain(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,dict):return {k:plain(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [plain(x) for x in v]
    return v
def info(path):
    with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=sha)
def verify(path,obj):
    if info(path)!=obj:raise ValueError('Changed paid input '+str(path))
def normal(X):
    cross=np.cross(X[2],X[1]);area=norm(cross)
    if np.min(area)<=0:raise ValueError('Singular incoming actual rim')
    return cross/area[:,None]
def cloud(X,labels,translated=False):
    return dict(X=X[0],N=normal(X),labels=labels,translated=bool(translated))

def ordered(inside,support,radii,height,batch,same=False):
    X,N=inside['X'],inside['N'];Y,M=support['X'],support['N']
    reads=[dict(radius=float(r),maximum=-np.inf,minimum_required_height=-np.inf,
        stable_minimum_required_height=-np.inf,nondecreasing_positive_constraints=0) for r in radii]
    height_difference=int(inside['translated'])-int(support['translated'])
    def pair(i,j,value):
        return dict(value=float(value),inside_index=int(i),support_index=int(j),
            inside_label=inside['labels'][i],support_label=support['labels'][j],
            inside_position=X[i],support_position=Y[j],inside_normal=N[i],support_normal=M[j])
    for first in range(0,len(Y),batch):
        last=min(first+batch,len(Y));V=M[first:last];W=Y[first:last]
        dots=N@V.T;base=X@V.T-np.sum(W*V,axis=1)[None,:];bend=1-dots
        slope=height_difference*V[:,2]
        diagonal=np.zeros(base.shape,dtype=bool)
        if same:
            jj=np.arange(first,last);diagonal[jj,jj-first]=True
        for r,rec in zip(radii,reads,strict=True):
            val=base+r*bend;guard=np.where(diagonal,-np.inf,val)
            i,j=np.unravel_index(np.argmax(guard),guard.shape);value=guard[i,j]
            if value>rec['maximum']:rec.update(maximum=float(value),worst=pair(i,first+j,value))
            if height_difference:
                decreasing=slope<-1e-10
                threshold=np.full_like(val,-np.inf)
                threshold[:,decreasing]=height-val[:,decreasing]/slope[None,decreasing]
                for stable,key in [(False,'minimum_required_height'),(True,'stable_minimum_required_height')]:
                    current=np.where((slope<-.02)[None,:],threshold,-np.inf) if stable else threshold
                    i,j=np.unravel_index(np.argmax(current),current.shape);value=current[i,j]
                    if value>rec[key]:rec[key]=float(value);rec[key+'_pair']=pair(i,first+j,value)
                rec['nondecreasing_positive_constraints']+=int(np.count_nonzero((slope>=-1e-10)[None,:]&(val>0)))
    for rec in reads:
        for key in ('minimum_required_height','stable_minimum_required_height'):
            if not np.isfinite(rec[key]):rec[key]=None
        rec['ordered_pairs']=len(X)*len(Y)-(len(X) if same else 0)
    return reads

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',caps=[],old_shoulder_developments=0,
        old_radial_programs=0,old_Gauss_fits=0,old_surface_steps=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        path=tmp/'ports'/cfg['paid_ports']['name'];verify(path,cfg['paid_ports'])
        with np.load(path,allow_pickle=False) as f:
            u=f['u'].copy();left=f['left'].copy();small_right=f['right'].copy();P=float(f['P']);seam=float(f['seam_s'])
            held_u=f['independent_u'].copy();held_left=f['independent_left'].copy()
        parent=tmp/'framebase'/'summary.json';original_summary=json.loads(parent.read_bytes())
        old_pole=np.asarray(original_summary['pose']['pole']);doc['source_pose']=original_summary['pose']
        small_right[0]+=np.array([0.,0.,cfg['height']])-old_pole
        L=cloud(left,np.column_stack((np.full(len(u),seam),u)))
        G=positive_spectra(left[:,None,:,:],np.array([P]))
        peak=float(np.max(abs(G['k'])));where=np.unravel_index(np.argmax(abs(G['k'])),G['k'].shape)
        cross=left[2,:,0]*left[5,:,1]-left[2,:,1]*left[5,:,0]
        doc['paid_left_rim']=dict(angles=len(u),P=P,seam=seam,maximum_actual_principal_curvature=peak,
            curvature_label=float(u[where[1]]),normal_height_range=[float(L['N'][:,2].min()),float(L['N'][:,2].max())],
            planar_tangent_turn_numerator_min=float(cross.min()),
            pole_height_upper_if_reach_at_least_diameter_over_ten=5/peak,
            scope='The pole-height upper diagnostic uses reflection, D>=2H, and the actual finite rim curvature. It is not a directed true-input bound.')
        doc['left_self_support']=ordered(L,L,cfg['support_radii'],cfg['height'],cfg['support_batch'],True);save()
        small=cloud(small_right,np.column_stack((np.full(len(u),np.sqrt(.075)),u)),True)
        small['X']=np.vstack((small['X'],[0.,0.,cfg['height']]))
        small['N']=np.vstack((small['N'],[0.,0.,1.]))
        small['labels']=np.vstack((small['labels'],[0.,0.]))
        cases=[('paid-small-core-rim',small,None)]
        for cut,h in cfg['new_core_inputs']:
            g=SimpleNamespace(a=.46,b=.77,cut=cut,jet=lambda x:(.46+.77*x,np.zeros_like(x)+.77,np.zeros_like(x)))
            core=Core(g,cfg['height'],h,0.,0.);r=np.sqrt(cut)*np.asarray(cfg['new_core_radius_fractions'])
            new_u=np.unique(np.r_[2*np.pi*(np.arange(cfg['new_core_angles'])+cfg['new_core_angle_shift'])/cfg['new_core_angles'],0.,np.pi/2,np.pi,3*np.pi/2])
            whole=core.physical(r,new_u);flat=whole.reshape(6,-1,3)
            labels=np.column_stack((np.repeat(r,len(new_u)),np.tile(new_u,len(r))))
            c=cloud(flat,labels,True)
            c['X']=np.vstack((c['X'],[0.,0.,cfg['height']]))
            c['N']=np.vstack((c['N'],[0.,0.,1.]))
            c['labels']=np.vstack((c['labels'],[0.,0.]))
            savepath=out/('new-genuine-core-'+str(cut)+'-'+str(h)+'.npz')
            np.savez_compressed(savepath,r=r,u=new_u,six_physical_jets=whole,
                height=cfg['height'],a=.46,b=.77,cut=cut,h=h)
            cases.append(('new-core-'+str(cut)+'-'+str(h),c,info(savepath)))
        for label,c,obj in cases:
            row=dict(label=label,new_core_object=obj,points=len(c['X']),
                normal_height_range=[float(np.min(c['N'][:,2])),float(np.max(c['N'][:,2]))],
                cap_points_in_left_support=ordered(c,L,cfg['support_radii'],cfg['height'],cfg['support_batch']),
                left_points_in_cap_support=ordered(L,c,cfg['support_radii'],cfg['height'],cfg['support_batch']))
            row['same_longitude_outer_rim']=[]
            outer=np.flatnonzero(c['labels'][:,0]==np.max(c['labels'][:,0]))
            for axis in (0.,np.pi/2,np.pi,3*np.pi/2):
                li=int(np.argmin(abs(np.angle(np.exp(1j*(u-axis))))))
                theta=np.arctan2(L['N'][li,1],L['N'][li,0])
                angles=np.arctan2(c['N'][outer,1],c['N'][outer,0])
                ci=int(outer[np.argmin(abs(np.angle(np.exp(1j*(angles-theta)))))] )
                mismatch=float(abs(np.angle(np.exp(1j*(np.arctan2(c['N'][ci,1],c['N'][ci,0])-theta)))))
                if mismatch>2e-11:continue
                pair=dict(left_label=L['labels'][li],right_label=c['labels'][ci],longitude_error=mismatch,
                    left_position=L['X'][li],right_position=c['X'][ci],left_normal=L['N'][li],right_normal=c['N'][ci],
                    normal_height_increase=float(c['N'][ci,2]-L['N'][li,2]),orders=[])
                for p,n,q,m,difference in [(c['X'][ci],c['N'][ci],L['X'][li],L['N'][li],1),
                                          (L['X'][li],L['N'][li],c['X'][ci],c['N'][ci],-1)]:
                    base=float(m@(p-q));bend=float(1-m@n);slope=float(difference*m[2])
                    pair['orders'].append(dict(at_current_height=base,
                        contracted_at_radius=[base+r*bend for r in cfg['support_radii']],
                        height_slope=slope,curvature_radius_slope=bend,
                        reflected_tube_height_constant=base-slope*cfg['height'],
                        reflected_tube_height_coefficient=slope+bend/5))
                row['same_longitude_outer_rim'].append(pair)
            doc['caps'].append(row);save()
        # An independently shifted paid left rim changes only the finite sampling of the same source.
        H=cloud(held_left,np.column_stack((np.full(len(held_u),seam),held_u)))
        doc['independent_left_self_support']=ordered(H,H,cfg['support_radii'],cfg['height'],cfg['support_batch'],True)
        final=out/'all-support-test-clouds.npz'
        arrays=dict(left_X=L['X'],left_N=L['N'],left_labels=L['labels'],independent_left_X=H['X'],independent_left_N=H['N'])
        for index,(_,c,_) in enumerate(cases):
            arrays['cap_'+str(index)+'_X']=c['X'];arrays['cap_'+str(index)+'_N']=c['N'];arrays['cap_'+str(index)+'_labels']=c['labels']
        np.savez_compressed(final,**arrays);doc['all_points']=info(final)
        doc['status']='complete_directed_support_reads_of_the_new_physical_hard_rims'
        doc['scope']='All inequalities use actual physical positions and normals. The small right rim is decoded and translated, not redeveloped. '
        doc['scope']+='The larger true core is a new physical input. r=0 is the convex support condition; r>0 tests the stronger contracted support condition. '
        doc['scope']+='A failed contracted support is not a general normal-ball obstruction unless its normal path stays in a verified positive convex cap. '
        doc['scope']+='These floating-point samples and height thresholds are diagnostics, not interval bounds on true hard data or a completed carrier.'
    finally:
        save();print('NEW_HARD_CAP_SUPPORT_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
