"""Register the complete quarter-turned cap, select two physical mirrors and read one whole sphere."""
import argparse
import json
from pathlib import Path
import time
import traceback
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BPoly
import r938_fit_two_independent_physical_mirror_turns_and_one_curvature_compatible_radius_to_the_wide_sphere as axes
import r938_build_one_fourier_hermite_bridge_from_two_physical_mirrors_and_clamp_the_complete_rotated_disk as whole
import r938_choose_a_common_reachable_arclength_and_repair_the_actual_left_peak_and_both_normal_balls as parent
old=parent.old;phys=parent.phys


def clip(J,a,R):
    # For d above a use the integral of (1+q^4)^(-5/4). Three derivatives glue at a.
    X=J[0];r=np.linalg.norm(X,axis=-1);ii=r>a
    out=J.copy()
    if not np.any(ii):return out,0
    A=J[:,ii];x=A[0];rr=r[ii];u=x/rr[:,None];q=(rr-a)/(R-a)
    h=(1+q**4)**(-.25);y=a+(rr-a)*h;f=y/rr;d=h**5;dd=-5*q**3*h**9/(R-a)
    fp=(d-f)/rr;fpp=(dd-2*fp)/rr
    D=lambda v,w:np.sum(v*w,axis=-1)
    rt=D(u,A[1]);ru=D(u,A[2]);out[0,ii]=f[:,None]*x
    for k,z in ((1,rt),(2,ru)):out[k,ii]=f[:,None]*A[k]+(fp*z)[:,None]*x
    for k,i,j,ri,rj in ((3,1,1,rt,rt),(4,1,2,rt,ru),(5,2,2,ru,ru)):
        rij=D(u,A[k])+(D(A[i],A[j])-ri*rj)/rr
        out[k,ii]=(f[:,None]*A[k]+(fp*ri)[:,None]*A[j]+(fp*rj)[:,None]*A[i]+
                   (fpp*ri*rj+fp*rij)[:,None]*x)
    return out,int(np.sum(ii))


def read(J,H,t,u,r):
    n,m=J.shape[1:3];X=J[0];Z=np.stack((J[1],J[2]),axis=-1);G=Z.swapaxes(-1,-2)@Z
    normal=np.cross(J[2],J[1]);area=np.linalg.norm(normal,axis=-1);good=(area>1.e-10)&np.isfinite(area)
    N=normal/np.maximum(area,1.e-100)[...,None]
    D=G/H[:,None,:,None]/H[:,None,None,:];vals=np.linalg.eigvalsh(D)
    metric=abs(vals-1).max(axis=-1)
    B=np.stack([np.sum(J[i]*N,axis=-1) for i in (3,4,4,5)],axis=-1).reshape(n,m,2,2)
    lam=np.linalg.eigvalsh(G);good&=lam[...,0]>1.e-13*np.maximum(1.,lam[...,1])
    k=np.full((n,m),np.nan);kn=np.full_like(k,np.nan)
    if np.any(good):
        L=np.linalg.inv(np.linalg.cholesky(G[good]));eig=np.linalg.eigvalsh(L@B[good]@L.swapaxes(-1,-2))
        k[good]=abs(eig).max(axis=-1);kn[good]=eig.prod(axis=-1)
    support=np.sum((X-r*N)*np.array([1,1,.23])*N,axis=-1)
    def extrem(a,lower=False):
        if not np.any(np.isfinite(a)):return None
        pos=np.unravel_index(np.nanargmin(a) if lower else np.nanargmax(a),a.shape)
        return [float(a[pos]),[float(t[pos[0]]),float(u[pos[1]])]]
    phase=0.;pair=None;missing=0
    for j,g in enumerate(G):
        if not good[j].all():missing+=1;continue
        E,F,G2=g[:,0,0],g[:,0,1],g[:,1,1];val,i,l=old.ordered(E,F,G2)
        if val>phase:phase=float(val);pair=[float(t[j]),float(u[i]),float(u[l])]
    return dict(fixed_g=extrem(metric),ordered_phase=[phase,pair],phase_rows_with_degenerate_points=missing,
        curvature=extrem(k),minimum_sampled_area=extrem(area,True),invalid_shape_locations=int((~good).sum()),
        weighted_transverse=extrem(support,True),centered_diameter_lower=extrem(2*np.linalg.norm(X,axis=-1)),
        first_axis_fixed_g=float(metric[:,0].max()),second_axis_fixed_g=float(metric[:,m//4].max()),
        positive_sampled_K_axis_curvature_sign_failures=int(np.sum((kn[:,0]>1.e-6)&(kn[:,m//4]>1.e-6)&
                    (B[:,0,0,0]*B[:,m//4,0,0]<0))))


def pole_read(z):
    c=z['coefficients'][0];k=np.arange(c.shape[1])
    a=np.array([0.,np.pi/2,np.pi/4]);eu=np.exp(1j*np.outer(a,k))
    T=(eu@c[1]).real;d2=(eu@c[2]).real
    J=T[:2].T;g=J.T@J;n=np.cross(T[0],T[1]);n/=np.linalg.norm(n)
    if n[2]<0:n=-n
    h=d2@n;cross=h[2]-(h[0]+h[1])/2
    C=np.linalg.inv(np.linalg.cholesky(g));sh=C@np.array([[h[0],cross],[cross,h[1]]])@C.T
    return dict(principal_curvatures=np.linalg.eigvalsh(sh).tolist(),unit_cartesian_gram=g.tolist(),
                gram_error=float(np.max(abs(np.linalg.eigvalsh(g)-1))))


def published_p(model,cert,s):
    c=np.array([[float(Q(q)) for q in row] for row in cert['degree_eleven_p_controls']]).T
    return BPoly(c,model.s.x*float(Q(cert['exact_length'])))(s)


def full(op,model,cert,w,W,pt,pu,P,zm,H0,grid,out,serial):
    L=float(w[-2]);dh=float(w[-1]);N,H,J0=grid
    u=2*np.pi*np.arange(N)/N;s=np.unique(np.r_[np.linspace(0,L,H),W.knots,[W.cut,L-W.cut]])
    J=W.jets(s,u);rad=published_p(model,cert,s);Jc,n=clip(J,op['clip_start'],float(Q(op['D_upper']))/2)
    r=op['r'];agg=dict(raw_middle=read(J,np.column_stack((np.ones(len(s)),rad)),s,u,r),
                        bounded_middle=read(Jc,np.column_stack((np.ones(len(s)),rad)),s,u,r),radial_clip_sites=n)
    seams=[]
    t_disk=np.linspace(op['B'],op['T']-.0005,J0)
    D=np.stack([axes.reoriented(parent.original_disk(zm,t,u,op['T']),True,dh) for t in t_disk],axis=1)
    dr=np.array([H0.disk(op['T']-t)[0] for t in t_disk]);D,nd=clip(D,op['clip_start'],float(Q(op['D_upper']))/2)
    agg['whole_disk_without_its_pole']=read(D,np.column_stack((np.ones(len(t_disk)),dr)),t_disk,u,r)
    agg['rotated_disk_clipped_sites']=nd
    # Original prefix labels have their own uniform physical read, separate from a resampling.
    K=min(192,len(pu));ii=np.arange(K)*len(pu)//K
    JJ=P[:,:,ii];pp=H0.neg.at(pt)
    # The native J array contains all 960 points and the chosen integer subgrid is uniform.
    agg['waist_and_original_prefix']=read(JJ,np.column_stack((np.ones(len(pt)),pp)),pt,pu[ii],r)
    pole=np.zeros((6,1,3));pole[0,0,2]=op['height']+dh;pole[1,0,0]=1;pole[2,0,1]=-1
    agg['analytic_pole_heights']=[-float(op['height']+dh),float(op['height']+dh)]
    agg['polar_cartesian_chart']=pole_read(zm)
    cloud=np.concatenate((JJ[:,::3,::2].reshape(6,-1,3),Jc[:,::2,::2].reshape(6,-1,3),
        D[:,::2,::2].reshape(6,-1,3),pole),axis=1)
    cc=np.linalg.norm(np.cross(cloud[2],cloud[1]),axis=-1)>1.e-10
    agg['normal_cloud_invalid']=int((~cc).sum())
    agg['signed_normal_balls']=phys.signed_pairs(cloud[:,cc],r)[0]
    # Full angular finite parent traces were used even when N differs from their native grid.
    for i,e in enumerate((0.,L)):
        val=W.jets(np.array([e]),pu)[:,0]
        ref=P[:,-1] if i==0 else axes.reoriented(parent.original_disk(zm,op['B'],pu,op['T']),True,dh)
        seams.append(np.max(np.linalg.norm(val-ref,axis=-1),axis=-1).tolist())
    agg['two_actual_six_seams']=seams
    agg['full_bridge_file']=old.record(out/f'quarter-turned-full-physical-bridge-{serial}.npz',s=s,u=u,registered_six=Jc,
          p=rad,raw_if_clipped=J if n else np.empty(0),original_prefix_source='6fd6 cut 68',
          rotated_disk_upper_six=D,disk_native_t=t_disk,shift_in_height=dh,physical_length=L)
    return agg


def main():
    pa=argparse.ArgumentParser()
    for k in ('config','input','out'):pa.add_argument('--'+k,type=Path,required=True)
    args=pa.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['model'];out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='entered',previous_LPs_repeated=0,previous_PDEs_repeated=0,angle_option='complete quarter turn')
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'writing.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        parent_data=cfg['parent'];base=args.input/'parent';prior=json.loads(old.checked(base,parent_data['summary']).read_bytes())
        if prior['rims']!=parent_data['rims'] or prior['profile']!=parent_data['profile']:raise ValueError('Different true-rim parent')
        old.checked(base,parent_data['profile'])
        with np.load(old.checked(base,parent_data['rims']),allow_pickle=False) as z:
            u=z['u'].copy();left=z['left_six'].copy();right=z['right_six'].copy();E=z['radius_two_jets'].copy()
        with np.load(old.checked(args.input/'prefix',cfg['prefix']['field']),allow_pickle=False) as z:
            pt=z['t'][:69].copy();pu=z['u'].copy();P=z['jets'][:69].transpose(1,0,2,3).copy()
        if not np.array_equal(pu,u) or not np.array_equal(P[:,-1],left):raise ValueError('Incorrect registered negative donor')
        with np.load(old.checked(args.input/'disk',cfg['disk']['field']),allow_pickle=False) as z:
            zm={k:z[k].copy() for k in ('arc','coefficients','rim','ext_linear','clip_start','series','c','P','W')}
        rimcheck=np.linalg.norm(parent.original_disk(zm,op['B'],u,op['T'])-right,axis=-1).max(axis=-1)
        doc['hard_positive_replay_difference']=rimcheck.tolist()
        if rimcheck.max()>3.e-11:raise ValueError('Incorrect unrotated positive donor')
        H0=parent.prof.HardData(zm,op)
        op=op.copy()
        fixed_ports=[axes.physical_port(u,left),axes.physical_port(u,axes.reoriented(right,True))]
        endpoint_peak=max(abs(v[key]) for group in fixed_ports for v in group for key in ('f','ell'))
        physical_limit=1/op['r'];nominal=op['b']
        doc.update(physical_left=fixed_ports[0],physical_right_rotated=fixed_ports[1],
            hard_mirror_budget=dict(maximum_abs_meridional_or_parallel=endpoint_peak,initial_working_budget=nominal,
                target_curvature_bound=physical_limit,endpoint_Gauss_product_mismatch=[
                abs(v['f']*v['ell']+E[i*3+2]/E[i*3]) for i,g in enumerate(fixed_ports) for v in g]))
        if endpoint_peak>physical_limit:
            doc.update(status='the reported finite endpoint curvatures exceed the requested mirror budget before any new fit',
                       scope='This compares the four registered finite hard jets, conditioned on their supplied position and tangent data.')
            save();return
        op['b']=nominal if endpoint_peak<=nominal else min(physical_limit,max(3.27,endpoint_peak+1.e-5))
        doc['hard_mirror_budget']['selected_working_budget']=op['b'];save()
        M=axes.Axes(u,left,right,E,op,True,op['work_order']);w,rows=M.fit(op)
        doc.update(physical_left=M.A,physical_right_rotated=M.C,turn_fit=rows,old_registered_state=prior['parent_state'])
        save()
        if w is None:raise ArithmeticError('The bounded turning fit returned no physical candidate')
        cert=M.certificate(w);doc['rational_curve_radius']={k:v for k,v in cert.items() if k not in ('degree_eleven_p_controls','rational_f','rational_z')}
        doc['rational_curve_radius']['hard_mirror_budget']=doc['hard_mirror_budget']
        if 'rational_z' not in cert or cert['minimum_p']<=0:
            doc.update(status='completed first mirror/radius search, no positive complete reference');save();return
        MH=axes.Axes(u,left,right,E,op,True,op['held_order']);ee,p,F,Z,a=MH.measures(w)
        doc['independent_endpoint_residual']=ee.tolist()
        doc['field']=old.record(out/'independent-two-mirror-controls-and-common-radius.npz',w=w,knots=M.s.k,
             certificate=json.dumps(cert),model=json.dumps(op),quarter_turn=True,starting_native_u=u)
        save()
        W=whole.Bridge(M,w,cert,u,left,axes.reoriented(right,True,float(w[-1])),op)
        doc['arc_position_quadrature_difference']=W.arc_error;doc['raw_vs_three_trace_fourier_errors']=W.fft_errors
        doc['complete']=[];save()
        for j,grid in enumerate(op['layouts']):
            doc['complete'].append(full(op,M,cert,w,W,pt,pu,P,zm,H0,grid,out,j));save()
        doc['scope']='One fixed finite Cartesian map on the bridge, two complete rigidly transformed polar disks, and the previously registered negative shoulders. The finite middle clamps one Fourier representation of X,X_s,X_ss at each rim; other independently stored angular derivatives are compared separately and any measured mismatch remains. The two independent full angular reads include curvature, signed witnesses, a fixed radius and all observed ordered phases. The rational radius test concerns frozen dyadic endpoint jets. Exact analytic donor matching, the whole circle metric, inter-grid curvature, and global reach still require proof. The axis graph is passed through a two-ended physical Hermite collar and radial bound before assessment.'
        doc['status']='complete';save()
    except Exception as e:
        doc.update(status='partial',exception=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
