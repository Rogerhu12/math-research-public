"""Build a new true periodic arclength-oriented action on retained whole fields and read one fixed reference."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
import r938_fixed_small_entropy_support_and_convex_physical_plane_coordinates as E
from r938_extended_entropy_arithmetic_for_the_unfinished_actual_height_roots import RecoveredHeightCoordinates
from r938_centered_support_evaluations_at_new_material_angles import FastPreciseSupport
from r938_a_true_periodic_material_clock_from_the_bounded_tangent_primitive import TangentClock,cutoff
from r938_return_the_small_support_to_both_true_open_donors_by_physical_moments import MomentReturn
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain,metric_report,balls

def gram(W):
    a,b=W[1:3];v=np.empty(a.shape[:-1]+(2,2))
    v[...,0,0]=np.sum(a*a,axis=-1);v[...,0,1]=v[...,1,0]=np.sum(a*b,axis=-1);v[...,1,1]=np.sum(b*b,axis=-1)
    return v
def spectrum(W,g):
    I=gram(W);C=np.linalg.inv(np.linalg.cholesky(g))
    ev=np.linalg.eigvalsh(np.einsum('rai,ruij,rbj->ruab',C,I,C)-np.eye(2));k=np.unravel_index(abs(ev).argmax(),ev.shape)
    return dict(maximum_relative_error=float(abs(ev).max()),worst_index=list(map(int,k)),minimum_reference_eigenvalue=float(np.linalg.eigvalsh(g).min()))
class FixedReference:
    def __init__(self,x,W,nr,native,par,L,distance):
        G=gram(W).mean(axis=1);a=np.sqrt(G[:,0,0]);b=G[:,0,1]/a;v=np.column_stack((np.log(a),b,np.log(np.sqrt(G[:,1,1]-b*b))))
        regular=(np.arange(nr)+.419)/nr;ids=np.unique(np.r_[0,[int(np.argmin(abs(x-t))) for t in regular],len(x)-1])
        self.nodes=x[ids];self.values=v[ids];self.curve=make_interp_spline(self.nodes,self.values,k=5)
        self.native,self.par,self.L,self.distance=native,par,L,distance
    def evaluate(self,x):
        v=self.curve(x);eta=cutoff(x,.0008,.008)[0];p0=self.native.p0+self.native.v*(self.distance+self.L*x)
        p1=self.par['S']*np.sin(self.par['alpha']-self.L*(x-1)/self.par['S']);p=np.where(x<.5,p0,p1)
        hard=np.column_stack((np.zeros_like(x),np.zeros_like(x),np.log(p)))
        v=eta[:,None]*v+(1-eta[:,None])*hard;a=np.exp(v[:,0]);b=v[:,1];c=np.exp(v[:,2])
        G=np.empty((len(x),2,2));G[:,0,0]=a*a;G[:,0,1]=G[:,1,0]=a*b;G[:,1,1]=b*b+c*c
        return G
    def save(self,path):
        np.savez_compressed(path,nodes=self.nodes,latent_values=self.values,physical_length=self.L,
            native_flat_distance=self.distance,identity_width=.0008,full_width=.008)

def main():
    c=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_material_fields_recomputed=0,layouts=[],chunks=[],errors=[])
    clock=None;raw=None;outer=None
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('TANGENT_CLOCK_PROGRESS',json.dumps(dict(status=doc['status'],chunks=len(doc['chunks']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('native','paid_native'),('core','paid_core'),('world','paid_world'),('fixed','paid_fixed_definition'),('complete','paid_complete_field')]:
            if info(tmp/folder/c[key]['name'])!=c[key]:raise ValueError('Changed retained input '+key)
        with np.load(tmp/'world'/c['paid_world']['name'],allow_pickle=False) as f:z={k:f[k].copy() for k in f.files}
        with np.load(tmp/'native'/c['paid_native']['name'],allow_pickle=False) as f:native=K.NativeRuling.restore(f)
        with np.load(tmp/'core'/c['paid_core']['name'],allow_pickle=False) as f:
            par={k:float(f[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')};CW=f['six_physical_jets'].copy()
        with np.load(tmp/'fixed'/c['paid_fixed_definition']['name'],allow_pickle=False) as f:
            centers=f['centers'].copy();radius=float(f['radius']);temperature=float(f['temperature'])
        for item in c['paid_recovery_files']:
            if info(tmp/'recovery'/item['name'])!=item:raise ValueError('Changed retained calibration or boundary')
        prior=json.loads((tmp/'recovery'/'summary.json').read_bytes());anchors=[]
        for item in c['paid_recovery_anchors']:
            with np.load(tmp/'recovery'/item['name'],allow_pickle=False) as f:anchors.append({k:f[k].copy() for k in f.files})
        with np.load(tmp/'recovery'/c['paid_calibration']['name'],allow_pickle=False) as f:calibration={k:f[k].copy() for k in f.files}
        L=c['physical_length'];hard=[K.Hard(native,par,L,j,c['native_flat_distance']) for j in range(2)]
        rr=[K.RegisteredRim(z['left_X'],z['left_N'],z['left_u'],radius),K.RegisteredRim(z['right_X'],z['right_N'],z['right_u'],radius)]
        raw=FastPreciseSupport(rr,centers,radius,temperature,c['support_batch'])
        rims=[E.PhysicalRim(hard[j],raw,j,L,c['donor_chart_extent'][j]) for j in range(2)]
        outer=RecoveredHeightCoordinates(raw,hard,rims,c,calibration,anchors,prior['initial_coordinate_report'])
        base=K.World(raw,hard,outer,c);base.rims=rims;base.patches=[MomentReturn(rims[j],c['physical_core'][j],c['physical_return'][j]) for j in range(2)]
        with np.load(tmp/'complete'/c['paid_complete_field']['name'],allow_pickle=False) as f:x0=f['x'].copy();u0=f['u'].copy();W0=f['six_physical_jets'].copy()
        clock=TangentClock(base,x0,u0,W0,c);f=out/'tangent-primitive-periodic-clock.npz';clock.save(f)
        doc['clock_definition']=info(f);doc['clock_fit']=clock.report.copy();save();reference=None
        for j,(nr,nu,shift) in enumerate(c['new_clock_layouts']):
            try:
                x=np.unique(np.r_[0.,(np.arange(nr)+.419)/nr,1e-7/L,2.7e-7/L,.0007,.0031,.0077,.0153,
                    1-np.array([1e-7/L,2.7e-7/L,.0007,.0031,.0077,.0153]),1.])
                u=2*np.pi*(np.arange(nu)+shift)/nu;rows=[]
                for k,value in enumerate(x):
                    parts=[]
                    for q in range(0,len(u),c['clock_evaluation_batch']):
                        v=u[q:q+c['clock_evaluation_batch']];W=clock.evaluate(np.full(len(v),value),v)
                        W[1]/=L;W[3]/=L**2;W[4]/=L
                        f=out/('tangent-clock-layout-'+str(j)+'-row-'+str(k)+'-chunk-'+str(q)+'.npz')
                        np.savez_compressed(f,x=value,u=v,six_physical_jets=W)
                        doc['chunks'].append(dict(layout=j,row=k,first=q,definition=info(f)));parts.append(W);save()
                    rows.append(np.concatenate(parts,axis=1))
                W=np.stack(rows,axis=1)
                if reference is None:
                    reference=FixedReference(x,W,nr,native,par,L,c['native_flat_distance'])
                    f=out/'one-fixed-rotational-reference.npz';reference.save(f);doc['fixed_reference']=dict(definition=info(f),chosen_on_layout=j)
                G=reference.evaluate(x);rep,N=metric_report(W,np.sqrt(G[:,1,1]));gs=spectrum(W,G)
                f=out/('tangent-clock-complete-material-world-'+str(j)+'.npz')
                np.savez_compressed(f,x=x,s=L*x,u=u,six_physical_jets=W,unit_normal=N,fixed_reference_metric=G)
                X=W[0,::4,::7].reshape(-1,3);NN=N[::4,::7].reshape(-1,3)
                CN=np.cross(CW[2],CW[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
                li=np.arange(0,len(z['left_X']),128);X=np.vstack((X,CW[0].reshape(-1,3)[::12],z['left_X'][li],[0.,0.,par['H']]))
                NN=np.vstack((NN,CN.reshape(-1,3)[::12],z['left_N'][li],[0.,0.,1.]))
                refl=np.array([1.,1.,-1.]);X=np.vstack((X,X*refl));NN=np.vstack((NN,NN*refl))
                doc['layouts'].append(dict(definition=info(f),**rep,fixed_reference_spectrum=gs,
                    mixed_world_balls=balls(X,NN,c['test_radius'],128),clock_report=clock.report.copy(),
                    coordinate_report=outer.report.copy(),collar_reports=[a.report.copy() for a in rims]))
                doc['status']='complete_clock_layout_'+str(j);save()
            except Exception as ex:doc['errors'].append(dict(layout=j,error=repr(ex)));traceback.print_exc();save()
        doc['status']='true_periodic_tangent_clock_reads_retained'
        doc['scope']='Same analytic support and same physical collar graph images; a new genuine periodic material map with actual inverse two-jets. The original material angle is exactly retained on open hard strips. The first completed layout selects one explicit positive rotational reference, held fixed on every later layout. A finite positive clock derivative and finite metric/tube readings are not continuum certificates.'
    finally:
        if clock is not None:doc['final_clock_report']=clock.report.copy()
        if outer is not None:doc['final_coordinate_report']=outer.report.copy()
        if raw is not None:doc['precision_report']=raw.precision_report.copy()
        save();print('TANGENT_CLOCK_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
