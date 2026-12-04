"""Build and fit one ordered wide annulus from the retained two rim spectra and the returned continuous reference."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
import r938_register_the_two_wide_hard_rims_in_a_cylindrical_chart_with_controlled_azimuth_and_meridian_speed as cyl
import r938_match_the_original_wide_rim_jets_exactly_in_an_ordered_cylindrical_annulus as exact
import r938_bound_the_azimuth_and_height_derivatives_of_the_complete_wide_cylindrical_bridge as proof
import r938_vary_both_mirrors_and_all_three_fields_of_the_ordered_wide_cylindrical_annulus as fit
import r938_evaluate_the_actual_mirror_and_angular_acceleration_traces_in_the_smooth_nonpositive_entrance_chart as ref
import r938_measure_the_two_changed_wide_meridians_against_the_full_spatial_frame_and_chord as world
import r938_make_one_whole_wide_bridge_from_the_two_released_mirrors_and_frequency_resolved_hard_rim_jets as cart


def plain(a):
    if isinstance(a,dict):return {k:plain(v) for k,v in a.items()}
    if isinstance(a,(list,tuple)):return [plain(v) for v in a]
    if isinstance(a,np.ndarray):return a.tolist()
    if isinstance(a,np.generic):return a.item()
    return a


def ident(f):
    return dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())


class Integral:
    def __init__(self,axes):self.obj=axes;self.cache={}
    def __call__(self,x,nu=0):
        x=np.asarray(x);key=(x.shape,x.tobytes())
        if key not in self.cache:self.cache[key]=self.obj.at(x)[1]
        return self.cache[key][nu]*self.obj.L**nu


def actual_mirrors(surface,params,axes,B,x):
    trg,mat=axes.at(x);prop=mat.T
    data,_=surface.jets(x,np.array([0.,np.pi/2]),params)
    A,T,U,H,SU,UU=data
    graph={'D':A[:,1]-A[:,0]};ft=[];ns=[];es=[];cur=[];fcur=[];angs=[];lengths=[]
    gaps=[];dirsign=[];arc=[];orth=[]
    for i in (0,1):
        ref=np.stack([trg[a,b,:,i] for a,b in cart.JETS])
        errors=np.linalg.norm(data[:,:,i]-ref,axis=-1)
        gaps.append([dict(maximum=float(row.max()),fraction=float(x[row.argmax()])) for row in errors])
        speed=np.linalg.norm(T[:,i],axis=1);us=np.linalg.norm(U[:,i],axis=1)
        if min(speed.min(),us.min())<=1e-11:raise ValueError('An actual mirror column collapsed')
        tt=T[:,i]/speed[:,None];ee=U[:,i]/us[:,None]
        nn=np.cross(ee,tt);size=np.linalg.norm(nn,axis=1)
        if size.min()<=1e-11:raise ValueError('An actual mirror tangent plane collapsed')
        nn/=size[:,None];ft.append(tt);ns.append(nn);es.append(ee)
        cur.append(np.sum(nn*H[:,i],axis=1)/speed**2);fcur.append(np.sum(nn*UU[:,i],axis=1)/us**2)
        an=np.unwrap(np.arctan2(tt[:,i],tt[:,2]))+np.pi/2
        an-=2*np.pi*np.rint(an[-1]/(2*np.pi));angs.append(an)
        l=np.r_[0.,np.cumsum(np.diff(x)*surface.L*(speed[:-1]+speed[1:])/2.)]
        lengths.append(float(l[-1]));arc.append(float(np.max(abs(l-x*surface.L))))
        dirsign.append(float(np.min(np.sum(ee*ea,axis=1))))
        orth.append(float(np.max(abs(np.sum(ee*tt,axis=1)))))
    a0,b0=angs;ad=(a0-b0)/2;am=(a0+b0)/2
    graph.update(tangents=ft,normals=ns,quaternion=np.column_stack((np.cos(ad),-np.sin(am),np.sin(ad),-np.cos(am)))/np.sqrt(2),
                frames=[np.stack((e,t,n),axis=2) for e,t,n in zip(es,ft,ns,strict=True)])
    P,V,dd=prop.T;positive=dd<0.;same=cur[0]*cur[1]>0
    az=np.sign(cur[0])*(B*P-dd/B)/2;rad=(B*P+dd/B)/2
    common=P[:,None]*(ft[1]-ft[0])-V[:,None]*graph['D']
    DN=ns[1]-ns[0]
    rr=dict(quarter_chord=np.linalg.norm(graph['D'],axis=1)/(.5*np.pi*P)-1,
            actual_K_sign_mismatch=np.where(positive&~same,-dd/(P*B**2),-1.),
            actual_transverse_curvature=np.maximum(abs(fcur[0]),abs(fcur[1]))/B-1.)
    rr['general_two_column']=(world.two_columns(((P+dd/B**2)/2)[:,None]*DN,common)-.5*np.pi*P*rad)/(.5*np.pi*P)
    rr['positive_two_column']=np.where(positive&same,(world.two_columns(P[:,None]*DN+az[:,None]*graph['D'],common)-.5*np.pi*P*rad)/(.5*np.pi*P),-1.)
    valid_lift=min(dirsign)>.99 and max(orth)<.01
    for name,h,beta in [('general',np.zeros_like(P),B*P),('positive',az,rad)]:
        vals=world.both_signed(graph,prop,h,beta)
        for tag,val in vals.items():
            if tag=='signed_spin' and not valid_lift:continue
            rr[name+'_'+tag]=np.where(positive&same,val,-1.) if name=='positive' else val
    summaries={k:dict(maximum=float(vals.max()),fraction=float(x[vals.argmax()])) for k,vals in rr.items()}
    return dict(original_bezier_and_integral_vs_actual_six_jets=gaps,order=['X','Xs','Xu','Xss','Xsu','Xuu'],
       actual_quarter_reference_test=summaries,each_actual_arclength_quadrature=lengths,integral_meridian_reference_length=float(surface.L),
       maximum_actual_arc_station_difference=arc,minimum_signed_angular_alignments=dirsign,
       tangent_frame_projection=orth,shared_Spin_branch_is_numerical=valid_lift,
       reference="original two angular invariants and arclength integrals",
       scope='The four-column and direction tests use both actual tensor-map endpoints and normalized material directions, tested against its own fixed unit-meridian reference. The new actual curves can differ in physical speed or total length; the six observed errors and integral comparisons are recorded separately. The unwrapped angular lift here is sampled on those curves.')



def snap(graph,axes,C,hard,B,opt,j):
    ns,nu=opt['held'][j];x=np.unique(np.r_[0.,1.,graph.br,(np.arange(ns)+.419)/(ns-1+.838)])
    u=np.unique(np.r_[0.,np.pi/2,(np.arange(nu)+.287)/(nu-1+.574)*np.pi/2])
    rep,X=cart.metrics(graph,x,u,C,B,True)
    _,coord=graph.jets(x,u,C)
    rep.update(azimuth_u=float(np.min(coord['azimuth_u'])),eta_s_fixed_phi=float(np.min(coord['height_s_at_fixed_azimuth'])),
               fixed_p_quarter_diagnostics=actual_mirrors(graph,C,axes,B,x))
    u0=np.arange(hard.shape[2])*2*np.pi/hard.shape[2]
    W,_=graph.jets(np.array([0.,1.]),u0,C)
    rep['returned_raw_hard_six_seams']=np.max(np.linalg.norm(W-hard.transpose(1,0,2,3),axis=-1),axis=2)
    return rep,x,u,X


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_curve_masters=0,old_curve_trials=0,old_cartesian_trials=0,
        attempted_boundary_layouts=[],steps=[],held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'status.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def npz(n,**data):
        f=out/n;np.savez_compressed(f,**data);return ident(f)
    def load(group,item):
        rec=cfg[group][item];f=args.input/group/rec['name']
        if ident(f)!=rec:raise ValueError('Different source member '+str(f))
        if f.suffix=='.json':return json.loads(f.read_bytes())
        with np.load(f,allow_pickle=False) as a:return {k:a[k].copy() for k in a.files}
    save()
    try:
        pay=load('returned','summary');R=load('returned','field');H=load('hard','field');op=cfg['chart'].copy()
        if pay['current_shape']!=cfg['returned']['shape'] or pay['final_curves']['state']!=cfg['returned']['field']:
            raise ValueError('The source curve and the previously tried whole map are not the returned pair')
        if pay['new_curve_candidates']!=12 or pay['new_surface_directions']!=1:raise ValueError('Incomplete paid run')
        old=load('returned','shape');hard=np.stack((H['hard_left'],H['hard_right_rotated']))
        # Preserve the true original orientation and translate both corresponding poles with their disk.
        C0=R['controls'];L=float(R['length']);nr=hard.shape[2]
        shifts=np.array([C0[i,-1,1]-hard[1,0,i*nr//4,2] for i in (0,1)])
        if np.ptp(shifts)>3e-8:raise ValueError('Inconsistent two-axis disk placement')
        dh=float(np.mean(shifts));hard[1,0,:,2]+=dh
        original=json.loads(str(H['certificate']));op['pole_height']=cfg['nominal_height']+float(original['height_shift'])+dh
        B=5/op['ball_radius'];peak=float(pay['source_boundary']['fixed_prefix_peak'])
        if B<=peak:raise ValueError('The new ball budget exceeds the protected shoulder focal witness')
        axes=ref.RadiusAndAxes(C0,L,R['physical'][0],R['knots'],R['W'],R['Q'],R['gate'],
                              cfg['negative_curvature_blend'],cfg['sign_scale'],*op['reference_quadrature'])
        ports=[cyl.Port(v) for v in hard];target=Integral(axes)
        re=R['normalized_stations'];rad=axes.at(re)[1].T
        from scipy.interpolate import BPoly
        qp=BPoly(old['radius_bernstein'],old['station']);x=np.linspace(0,1,1025);jf=axes.at(x)[1]
        doc['source']=dict(state=cfg['returned']['field'],old_shape=cfg['returned']['shape'],radius_input=cfg['hard']['field'],
            pole_height=op['pole_height'],new_bridge_diameter_upper=2*op['ball_radius'],dynamic_curvature_target=B,
            retained_shoulder_focal_witness=peak,arclength=L,true_curve_lengths=axes.lengths,
            radius_integral_on_paid_stations=np.max(abs(rad-R['physical']),axis=0),
            change_from_paid_quintic=np.max(abs(jf-np.stack([qp(x,nu=j)/L**j for j in range(3)])),axis=1),
            original_integral_sampled_K_range=[np.min(-jf[2]/jf[0]),np.max(-jf[2]/jf[0])],
            source_projection_gap=[float(np.max(abs(cyl.cart.transform(h[[0,1,3]])-p.spec))) for h,p in zip(hard,ports)],
            exact_circle_endpoint_height_spread=shifts,minimum_sampled_speed=axes.smallest_speed,arc_inverse_residual=axes.max_inverse)
        save();cached={};g=None;candidate=None
        for rim_width in op['boundary_scales']:
            mid=np.asarray(op['fixed_medium_knots']);w=np.asarray(rim_width)
            br=np.r_[0.,w,mid,1-w[::-1],1.]
            if np.any(np.diff(br)<=0):raise ValueError('Nonmonotone physical knots')
            g=exact.HardControls(ports,L,op['ball_radius'],op['lambda'],br,op['initial_angular_nodes'],op['harmonic_count'],op['angular_probe'])
            g.ref=target;g.dyadic_source_deviation=max(doc['source']['source_projection_gap'])
            c=g.C.copy();row=dict(boundary_knots=br,interior_controls=g.active.tolist(),attempts=[]);doc['attempted_boundary_layouts'].append(row);save()
            for fine,keep in op['interval_levels']:
                try:
                    cert=proof.certificate(g,c,fine,keep,cached)
                except (ValueError,OverflowError) as e:
                    row['attempts'].append(dict(quarters=fine,unresolved=str(e)));save();continue
                row['attempts'].append(cert);save()
                if cert['passed']:
                    candidate=(g,c,cert);break
            if candidate is not None:break
        if candidate is None:
            # Preserve the full physical initial read even when a coarse interval test is inconclusive.
            doc['status']='boundary intervals unresolved'
            for j in range(len(op['held'])):
                rr,x,u,X=snap(g,axes,g.C,hard,B,op,j)
                rr['file']=npz('unresolved-initial-map-%d.npz'%j,x=x,u=u,X=X,p=target(x))
                doc['held'].append(rr);save()
            return
        graph,C,cert=candidate;baseline=C.copy()
        def directed(z):return proof.perturbation_certificate(graph,z,baseline,cert)
        doc['exact_domain']=directed(C)
        doc['finite_coordinate_definition']=npz('registered-cylindrical-boundaries-and-original-spectrum.npz',
            original_left=ports[0].spec,original_right=ports[1].spec,
            inner_baseline=C,radial_knots=graph.t,ball_radius=graph.radius,lam=graph.lam,length=graph.L,
            active=graph.active,meridians=C0,W=R['W'],Q=R['Q'],source_knots=R['knots'],gate=R['gate'])
        save()
        def step(c,h,v):
            doc.update(steps=h,work_and_guard=v,selected_domain=directed(c),
                       retained_controls=npz('actual-cylindrical-controls.npz',C=c,t=graph.t))
            save()
        C,h,v=fit.solve(graph,axes,hard,C,op,directed,step)
        for j in range(len(op['held'])):
            rr,x,u,X=snap(graph,axes,C,hard,B,op,j)
            rr['file']=npz('independent-registered-cylindrical-map-%d.npz'%j,x=x,u=u,X=X,p=target(x))
            doc['held'].append(rr);save()
        doc.update(status='complete',scope='The favorable directed controls certify this annulus for the two registered finite Fourier boundary positions with the stored Cartesian coefficients. Differences from the independent raw six-jet arrays and from the smooth physical donors are separate. The original integral p is evaluated numerically. Curvature, phase, normal balls and frame residuals are sampled; the diameter assertion is for the cylindrical annulus.');save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
