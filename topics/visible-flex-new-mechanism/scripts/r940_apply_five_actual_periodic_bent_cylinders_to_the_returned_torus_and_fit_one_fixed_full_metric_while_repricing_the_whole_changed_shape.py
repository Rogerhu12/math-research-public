"""Build entire changed torus images using the accepted period-informed physical parent and exact integrable auxiliary fields."""
from pathlib import Path
import hashlib,json
import numpy as np
from flint import arb,ctx
from affine_conformal_rows import Periods
from fixed_spatial_torus_full_Gram_Gauss_Newton import (load_world,load_actual,accepted,Projector,Frozen,digest,Basis,points,SH,unique_rows,context_at,distances,period_record,report)
from actual_released_physical_bridges_and_terminal_periods import JointTarget
from integrable_rotating_cylinder_world import BentPatch,audit,physical_jets,displacement_bound,covariance
from finite_cylindrical_world_cones import fit,apply,spectrum,shape,shape_derivative,period_data

EL=3/64;SCALE=2**26

def parent(p):
    seed,ts,g,oldtimes=load_world();old,_,_,_,_=accepted();(half,_,_,_),_,_=load_actual();project=Projector()
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    q=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    if q['selected']!=2:raise ArithmeticError('quarter source')
    K=project.world(half,f['selected_ticks']);layers=[prior,f['material_ticks']];proof=q['actual_new_endpoint']
    first=json.loads((p/'prices_of_the_genuinely_changed_cartesian_bridges_with_two_released_physical_endpoints.json').read_text())
    if first['physical_parent']!=digest(K) or first['selected'] is not None:raise ArithmeticError('released endpoint physical source')
    base=Frozen(p,seed,old,half,ts,g,prior)
    if first['frozen_target']!=base.sha:
        base=JointTarget(base,p/'full_positive_additive_static_tensor_on_the_accepted_registered_quarter_step.npz',g['astar'],first['candidate_joint_target_index'])
    j=json.loads((p/'the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json').read_text())
    v=np.load(p/'complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz')
    b=np.load(p/'actual_coframe_initializers_for_local_rank_two_bent_auxiliary_loads.npz')
    if {j['previous_world_sha'],str(b['physical_parent']),str(v['previous_sha'])}!={digest(K)} or j['target_sha']!=base.sha:
        raise ArithmeticError('source identity for parent, coframes and comparison')
    if j['chosen'] is not None:
        K=project.world(K,v['selected_ticks']);layers.append(v['material_ticks']);proof=j['endpoint']
        if digest(K)!=str(v['world_sha']):raise ArithmeticError('actual changed parent integer coefficients')
    g['proof']=proof;g['D']=float(arb(proof['initial_physical_diameter']).upper())
    patches=[BentPatch(x,EL,b['time'],b['increments_'+str(i)],b['rotations_'+str(i)]) for i,x in enumerate(b['centers'])]
    ds=b['centers'][:,None]-b['centers'][None];ds-=np.rint(ds);distance=np.linalg.norm(ds,axis=2);np.fill_diagonal(distance,np.inf)
    if distance.min()<=2*EL+1e-8:raise ArithmeticError('overlap in the compact material supports')
    return K,ts,g,oldtimes,layers,base,patches,proof,v,j['chosen']

def safe_motion(proof,ticks,patches):
    b=arb(0)
    for row in ticks:
        c=[abs(arb(int(x)))/SCALE for x in row]
        # max|x|chi<=.21ell, max|x|^2 chi<=.105ell². L1 majorants.
        w=arb(3)/64*((c[0]+c[1]+c[4]+c[5])*21/100+(c[2]+c[3])*441/20000
                       +(c[6]+c[8])*105/1000+c[7]*105/2000)
        b=max(b,w.upper())
    tree=proof['diameter_tree']
    dl=((arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding'])))*arb(proof['physical_s0'][0])).lower()
    if not dl>0:raise ArithmeticError('initial lower diameter from two true sampled sites')
    ell=arb(3)/64
    D=(arb(proof['initial_physical_diameter'])+2*b).upper();loss=[];motion=[]
    material_anchors=points((25,29))
    for mark in proof['signed']:
        mass=arb(0);squared=arb(0)
        for label,weight in zip(mark['labels'],mark['weights']):
            i,j=divmod(int(label),29)
            exact=(arb(i)/25,arb(j)/29)
            binary=tuple(arb(float(x)) for x in material_anchors[int(label)])
            v=arb(0)
            for q in (exact,binary):
                candidate=arb(0)
                for patch,row in zip(patches,ticks):
                    d=[u-arb(float(cc)) for u,cc in zip(q,patch.center)]
                    d=[x-int(np.rint(float(x.mid()))) for x in d]
                    radius=(d[0]**2+d[1]**2).sqrt()
                    if radius>=ell:continue
                    chi=max(arb(0),(1-(radius/ell)**2).upper())**4
                    phi=(radius*chi).upper();c=[abs(arb(int(x)))/SCALE for x in row]
                    candidate+=phi*((c[0]+c[1])+(c[2]+c[3])*phi/(2*ell)+c[4]+c[5]+(radius/ell)*(c[6]+c[7]/2+c[8]))
                v=max(v,candidate.upper())
            mass+=arb(float(weight));squared+=arb(float(weight))*min(v.upper(),b)**2
        lost=2*(squared/mass).sqrt().upper();loss.append(str(lost))
        motion.append(((arb(mark['lower'])*dl-lost)/D).lower())
    return dict(sup_displacement=str(b),initial_diameter=str(D),original_diameter_lower=str(dl),two_endpoint_mark_displacement=loss,
                signed=[str(x) for x in motion],image=str((arb(proof['image_motion'])-2*b).lower()))

def support_table(patches,q):
    return [p.local(q) for p in patches]

def designs(patches,t,loc):
    return [(a[0],p.design(t,a)) for p,a in zip(patches,loc)]

def target(g,patches,loc,coeff):
    out=g.copy()
    for j,(idx,B) in enumerate(designs(patches,0.,loc)):
        if len(idx):out[idx]+=covariance((B@coeff[j])[:,1:3])
    return out

def sample_disks(patches,n):
    ang=np.arange(n)*2*np.pi/n
    xy=np.stack((np.cos(ang),np.sin(ang)),axis=1)
    return np.vstack([p.center+EL*r*xy for p in patches for r in (.08,.25,.46,.66,.79,.91)] + [np.stack([p.center for p in patches])])%1.

def main():
    ctx.prec=175;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,g,old,layers,ref,patches,proof,prev,sel=parent(p)
    A=Basis(points((97,109),.437),*SH,1);g['BA']=A;D=g['D']
    checks=[audit(z,.731) for z in patches]
    wgrid=(31,37);hgrid=(35,41);hq=points(hgrid);q=unique_rows(np.vstack((points(wgrid,.321),sample_disks(patches,15),prev['work_material'])))
    geo=unique_rows(np.vstack((points((39,45),.537),sample_disks(patches,18),g['q'][::3])))
    Q,G,H=(support_table(patches,x) for x in (q,geo,hq));refq=ref.at(q)
    v=np.arange(10)*np.pi/10;cls=np.stack((np.cos(v),np.sin(v)),axis=-1)
    work=np.unique(np.r_[ts[::19],ts[[0,1,2,3,24,139,140,141,144,164,168,191,192,193,194,195,292,-1]],(np.arange(17)+.317)/17])
    records=[]
    for t in work:
        c=context_at(g,ts,t,layers);W,Y,T=[physical_jets(K,ts,t,c,x,A) for x in (q,geo,hq)]
        records.append((W,refq,designs(patches,t,Q),Y,designs(patches,t,G),g['fun'],T[:,1:3],designs(patches,t,H),hgrid))
    idx=len(records)//2;W,_,d,Y,gd,func,T,hd,shapeh=records[idx]
    h0,_,dh=period_data(T,shapeh,cls,hd);u=np.array([p.numerator for p in patches]);u/=(1+abs(u).max());h=1e-6
    def shifted(T,hd,c):
        z=T.copy()
        for j,(ix,b) in enumerate(hd):z[ix]+=b[:,1:3]@c[j]
        return z
    vp=period_data(shifted(T,hd,h*u),shapeh,cls)[1];vm=period_data(shifted(T,hd,-h*u),shapeh,cls)[1]
    herr=float(np.max(abs((vp-vm)/(2*h)-dh@u.ravel())))
    if herr>2e-6:raise ArithmeticError(('actual harmonic-response derivative',herr))
    prices,geom=shape(Y,func,D/10)
    predicted=sum(shape_derivative(Y,geom,idx,B,D/10)@u[j] for j,(idx,B) in enumerate(gd))
    plus,ogp=shape(apply(Y,gd,h*u),func,D/10);minus,ogm=shape(apply(Y,gd,-h*u),func,D/10)
    fix=np.ones(prices.shape,dtype=bool)
    # A repeated principal curvature need not have a single active eigenvector.
    sep=geom[2][:,1]-geom[2][:,0];fix[:,:2]=(sep>1e-4)[:,None]
    fix[:,2:]=(ogp[4]==geom[4])&(ogm[4]==geom[4])&(geom[6]>1e-7)
    derr=abs((plus-minus)/(2*h)-predicted)
    gerr=float(np.max(derr[fix],initial=0.))
    if gerr>1e-3:raise ArithmeticError(('actual focal and stationary contact response',gerr))
    coeff,program=fit(records,patches,ref.period(hgrid),cls,D);del records
    print('genuine global compact cylindrical response',checks,herr,program,flush=True)
    # A positive sampled fixed target is frozen separately for every candidate.
    gains=[0.,1.,.5,.25,.125,.0625,.03125];ticks=np.rint(np.array(gains)[:,None,None]*coeff[None]*SCALE).astype(np.int64);C=ticks/SCALE
    cert=[safe_motion(proof,row,patches) for row in ticks];shapeh=(49,55);hpts=points(shapeh);hloc=support_table(patches,hpts)
    uniform=points((49,57),.573);q=unique_rows(np.vstack((uniform,prev['held_material'],sample_disks(patches,29))));qref=ref.at(q);loc=support_table(patches,q)
    from scipy.spatial import cKDTree
    ds,ix=cKDTree(q%1.,boxsize=1.).query(uniform)
    if np.max(ds)>1e-8:raise ArithmeticError('uniform held grid')
    gt=np.stack([target(qref,patches,loc,x) for x in C]);mass=np.sqrt(np.linalg.det(gt[:,ix]));mass/=mass.sum(1)[:,None]
    alltime=np.unique(np.r_[ts,old,(np.arange(107)+.463)/107])
    weights=np.diff(np.r_[0.,.5*(alltime[:-1]+alltime[1:]),1.]);rms=np.zeros(len(C));peaks=np.zeros((len(C),2));oldpeak=np.zeros(len(C))
    for t,w in zip(alltime,weights):
        st=context_at(g,ts,t,layers);W=physical_jets(K,ts,t,st,q,A);d=designs(patches,t,loc)
        for i,c in enumerate(C):
            T=apply(W,d,c)[:,1:3];e,_,U,_=spectrum(T,gt[i]);peaks[i]=np.maximum(peaks[i],e.max(0))
            res=covariance(U[ix])-np.eye(2);rms[i]+=w*(mass[i]@np.sum(res*res,axis=(1,2)))
            oldpeak[i]=max(oldpeak[i],spectrum(T,qref)[0].max())
    rms=np.sqrt(rms)
    times=np.unique(np.r_[work,ts[::5],(np.arange(47)+.381)/47]);HH=[[] for _ in C];period_failure={};refH=[]
    for c in C:
        m=target(ref.at(hpts),patches,hloc,c);t=np.linalg.cholesky(m);Z=np.zeros((len(t),2,3));Z[:,:,:2]=t
        refH.append(Periods(Z.reshape(*shapeh,2,3)).H)
    for t in times:
        st=context_at(g,ts,t,layers);W=physical_jets(K,ts,t,st,hpts,A);design=designs(patches,t,hloc)
        for i,c in enumerate(C):
            if i in period_failure:continue
            try:HH[i].append(Periods(apply(W,design,c)[:,1:3].reshape(*shapeh,2,3)).H)
            except (ArithmeticError,np.linalg.LinAlgError) as exc:
                if i==0:raise
                period_failure[i]=[float(t),str(exc)];HH[i]=[]
    hs=[]
    for i,(H,rh) in enumerate(zip(HH,refH)):
        if i in period_failure:hs.append(None);continue
        h=np.array(H);hs.append([float(distances(h,rh).max()),*period_record(h,times,ts),float(distances(h[-1:],h[0])[0])])
    print('fixed whole-torus comparisons on actually changed cylindrical images',peaks,rms,hs,flush=True)
    tryids=[i for i in range(1,len(C)) if np.max(abs(C[i]))>1e-10 and peaks[i].max()<=peaks[0].max()+2e-8 and rms[i]<rms[0]-5e-8 and oldpeak[i]<=oldpeak[0]+2e-8
            and hs[i] is not None and hs[i][0]<hs[0][0] and hs[i][1]<=hs[0][1]+1e-9 and min(map(arb,cert[i]['signed']))>arb(3)/10 and arb(cert[i]['image'])>0]
    geometry={};geometry_failure={};chosen=None
    if tryids:
        geo=unique_rows(np.vstack((geo,points((49,57),.713),sample_disks(patches,34))));L=support_table(patches,geo)
        checktime=np.unique(np.r_[times,ts[::2],ts[190:197],(np.arange(67)+.673)/67])
        for i in [0,*tryids]:geometry[i]=np.zeros(4)
        for t in checktime:
            Y=physical_jets(K,ts,t,context_at(g,ts,t,layers),geo,A);J=designs(patches,t,L)
            for i in geometry:
                if i in geometry_failure:continue
                new=apply(Y,J,C[i]);r=float(arb(cert[i]['initial_diameter']).upper())/10
                try:geometry[i]=np.maximum(geometry[i],shape(new,g['fun'],r)[0].max(0))
                except (ArithmeticError,np.linalg.LinAlgError) as exc:
                    if i==0:raise
                    geometry_failure[i]=[float(t),str(exc)]
        ok=[i for i in tryids if i not in geometry_failure and geometry[i].max()<1]
        if ok:chosen=min(ok,key=lambda i:(peaks[i].max(),rms[i],hs[i][1]))
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    rec=dict(parent=digest(K),physical_artifact_binding=bound,period_failures=period_failure,geometry_failures=geometry_failure,predecessor_selected=sel,fixed_reference_sha=ref.sha,geometry_radius_denominator=10,
             patch_tests=checks,harmonic_derivative_error=herr,geometry_derivative_error=gerr,matched_geometry_rows=int(fix.sum()),program=program,times=len(alltime),material_sites=len(q),harmonic_grid=shapeh,
             gains=gains,metric_sides=peaks.tolist(),rms=rms.tolist(),original_target_peak=oldpeak.tolist(),period=hs,
             endpoint_bounds=cert,physical_selection=chosen,curvature_and_directed_secants={str(k):v.tolist() for k,v in geometry.items()})
    np.savez_compressed(o/'compact_bent_cylinder_world_and_its_one_per_gain_time_independent_material_tensor.npz',
                        raw_coefficients=coeff,coefficients=ticks,denominator=SCALE,radius=EL,centers=np.stack([z.center for z in patches]),
                        parent=digest(K),base_reference=ref.sha,rotation_times=patches[0].curve.t,integer_rotation_quaternions=np.stack([p.curve.q for p in patches]),
                        integer_base_quaternions=np.stack([p.base_ticks for p in patches]),integer_material_axes=np.stack([p.axis_ticks for p in patches]),
                        material_orientation=[p.axis_sign for p in patches],quaternion_denominator=2**40,
                        held_time=alltime,held_material=q,period_time=times,periods=np.stack([np.array(h) if h else np.full((len(times),2,2),np.nan) for h in HH]),target_periods=np.array(refH))
    report(o,'full_world_shape_and_tensor_window_for_rotating_integrable_material_cylinders_on_the_registered_torus.json',rec)
    print('independent torus geometry and actual finite step',geometry,chosen,flush=True)

if __name__=='__main__':main()
