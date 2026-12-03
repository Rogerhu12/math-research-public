"""Place whole independent polar donors above the true J12 shoulder and build clamped physical bridges.

No old bridge field is integrated. For finite candidates the Hermite bridge is a single
world-position field, glued to one rigid copy of the independently developed donor.
"""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist

import r938_join_short_true_rim_bridges_to_complete_expanding_even_polar_disks as prev
from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import clean,digest,dump,unit

def waist():
    m=12
    aj=[sum(max(0,m-abs(i))*max(0,m-abs(k-i)) for i in range(-m,m+1)) for k in range(23)]
    def h(which):
        return 1+sum(2*Q(16,25)*Q((-1)**k*aj[k],aj[0]*(1-4*k*k))*(which**k) for k in range(1,23))
    A,B=h(1),h(-1)
    return A,B,(A-B)/Q(3,10)

def inputs(o,cfg):
    base=json.loads(o.parent_summary.read_bytes());left=json.loads(o.rim_summary.read_bytes())
    if (digest(o.parent_summary)!=cfg['parent_summary_sha256'] or base['source_sha256']!=cfg['parent_source_sha256']
            or digest(o.rim_summary)!=cfg['rim_summary_sha256'] or left['registered_sixjet_file']['sha256']!=digest(o.xyz)):
        raise ValueError('different actual eight or true-rim box parent')
    with np.load(o.xyz,allow_pickle=False) as q:
        lo,hi=q['lower'],q['upper']
        if (lo.shape!=(256,8,3) or (lo>hi).any() or list(q['quantity_order'])!=['X','Xt','Xu','Xtt','Xtu','Xuu','e','N']
            or not np.array_equal(q['original_material_pi_numerator'],np.arange(256)) or int(q['original_material_pi_denominator'])!=256):
            raise ValueError('wrong true physical material sixjet')
        Y=(lo.astype(float)+hi.astype(float))/2;ts=float(Q(str(q['exact_time'])))
    Y=np.concatenate([Y,Y*np.array([-1.,-1.,1.])])
    return base,Y,ts

def disk_from_file(path,expected):
    if digest(path)!=expected:raise ValueError('different independent donor')
    with np.load(path,allow_pickle=False) as f:
        rows=f['spatial_ring_indices'].astype(int)
        if rows[0]!=0 or rows[-1]!=len(f['p'])-1 or np.any(np.diff(rows)<=0):raise ValueError('missing pole or final ring')
        a={k:f[k][rows].copy() for k in ('s','travel','p','v','w','ell','m','n')}
        a.update(position=f['position'].copy(),frame=f['frame'].copy(),c=float(f['c']),source_sha256=expected)
    return a

def shallow(P,V,tau,sign,path):
    # The regular scalar from the eighth study is shared. This is a new parameter,
    # including receiving negative V. No previously developed polar disk is rerun.
    want=2*(1+V);lo=tau+1.e-6;hi=max(1.,tau+1.)
    for _ in range(12):
        if prev.solve_radial(hi,tau,2e-12)[0]>want:break
        hi*=1.45
    else:raise ArithmeticError('could not bracket new positive polar level')
    W=brentq(lambda w:prev.solve_radial(w,tau,2e-12)[0]-want,lo,hi,xtol=4e-13,rtol=2e-13)
    b,sol,S=prev.solve_radial(W,tau,2e-12)
    c=S*np.exp(tau/2)/(2*P)
    cap=SimpleNamespace(V=V,tau=tau,sign=sign,W=W,b=b,sol=sol,s=S,c=c)
    rings=prev.cap_rings(cap,193)
    _,_,note=prev.read_disk(cap,rings,path)
    return disk_from_file(path/note['file']['file'],note['file']['sha256']),note

def support_centers(donor):
    X=donor['position'];F=donor['frame'];N=-F[:,:,:,2]
    kmax=np.max(donor['c']*(1+np.exp(-donor['w'])))
    ctr=N[0,0]
    out=[]
    for beta in (0.5,.625,.75,.875,1.0):
        O=X[0,0]-beta*ctr/donor['c']
        val=np.sum((X-O)*N,axis=-1)
        out.append(dict(beta=beta,minimum=float(val.min()),offset_budget=float(min(val.min(),1/kmax)),
                        worst=np.unravel_index(val.argmin(),val.shape)))
    return out

def mat(theta,mirror,sz):
    c,s=np.cos(theta),np.sin(theta)
    return np.array([[c,-mirror*s,0],[s,mirror*c,0],[0,0,sz]])

def fixed_rim(d,sign,mirror,phase,theta,h):
    sig=sign*mirror
    ids=(sig*np.arange(512)+phase)%512
    R=mat(theta,mirror,sign)
    p=d['position'][-1,ids]@R.T+np.array([0.,0.,h])
    T=d['frame'][-1,ids,:,1]@R.T;N=d['frame'][-1,ids,:,2]@R.T
    return p,T,d['n'][-1,ids,None]*N

def vertical_cone(z0,z1,L,r):
    # Exact unit-speed g-geodesics obey |T'| <= 1/r. Integrate the two angular
    # cones at midpoint nodes with the universal Lipschitz quadrature allowance.
    a=np.arccos(np.clip(z0,-1.,1.));b=np.arccos(np.clip(z1,-1.,1.))
    n=32;t=(np.arange(n)[:,None]+.5)*L/n
    small=np.maximum(0,np.maximum(a-t/r,b-(L-t)/r))
    large=np.minimum(np.pi,np.minimum(a+t/r,b+(L-t)/r))
    guard=L*L/(4*n*r)
    return L*np.cos(large).mean(axis=0)-guard,L*np.cos(small).mean(axis=0)+guard

def centers(d,Y,L,Dcap,Dlo,cfg):
    # Relax D and r in opposite directions on each true-diameter interval. All
    # angular pose/phase choices made here are finite and their failures are reported as such.
    x0=Y[:,0];T0=unit(Y[:,1]); X=d['position'];z_d=X[:,:,2];rh2=np.sum(X[:,:,:2]**2,axis=2)
    shape=d['frame'].shape
    if d['frame'].ndim!=4 or shape[:2]!=X.shape[:2] or shape[2:]!=(3,3):
        raise ValueError('wrong complete disk frame dimensions')
    absnz=np.abs(d['frame'][:,:,2,2]);pr=d['position'][-1];fr=d['frame'][-1]
    yaw=2*np.pi*np.arange(cfg['yaw_steps'])/cfg['yaw_steps']
    select=np.arange(0,512,cfg['pose_stride']);rows=[];counts={}
    bins=np.linspace(Dlo,Dcap,cfg['diameter_bins']+1)
    for sign in (-1,1):
        for j,(dl,du) in enumerate(zip(bins[:-1],bins[1:],strict=True)):
            r=.1*dl
            if rh2.max()>(du/2)**2:
                counts[str((sign,j))]=dict(no_horizontal_support=True);continue
            h0=float(np.max(r*absnz-sign*z_d))
            h1=float(np.min(np.sqrt(np.maximum(0,(du*.5)**2-rh2))-sign*z_d))
            # This positive-z assembly is symmetric across the waist plane.
            # Include its lower sphere bound via z >= r|Nz| >= 0.
            counter=dict(global_h=[h0,h1],tried=0,admitted=0,best_violation=None)
            for mirror in (-1,1):
                sig=mirror*sign
                for phase in range(0,256,cfg['phase_stride']):
                    ids=(sig*select+phase)%512
                    a=x0[select];b=pr[ids]
                    t0=T0[select];t1=fr[ids,:,1]
                    hz=b[:,2]*sign
                    dzmin,dzmax=vertical_cone(t0[:,2],t1[:,2]*sign,L,r)
                    lower=max(h0,float((a[:,2]+dzmin-hz).max()))
                    upper=min(h1,float((a[:,2]+dzmax-hz).min()))
                    # Loop over yaw only after all yaw-independent real projections.
                    for theta in yaw:
                        R=mat(theta,mirror,sign);x=b@R.T;tg=t1@R.T
                        dh=(x[:,:2]-a[:,:2]);len2=(dh**2).sum(axis=1)
                        dz=np.sqrt(np.maximum(0,L*L-len2))
                        l=max(lower,float((a[:,2]-dz-hz).max()))
                        u=min(upper,float((a[:,2]+dz-hz).min()))
                        tgerr=float(np.arccos(np.clip((t0*tg).sum(axis=1),-1,1)).max()-L/r)
                        viol=max(0.,l-u,float(np.sqrt(len2.max())-L),r*tgerr)
                        if counter['best_violation'] is None or viol<counter['best_violation']:counter['best_violation']=viol
                        counter['tried']+=1;counter['admitted']+=int(viol<=1e-10)
                        # Projection of the minimum cubic-Hermite bending discrepancy
                        # onto this interval. For an empty interval retain its midpoint
                        # and the explicit positive violation for new-profile design.
                        shift=np.mean(a[:,2]-hz+L*(t0[:,2]+tg[:,2])/2)
                        h=float(np.clip(shift,l,u)) if l<=u else float((l+u)/2)
                        wd=x+np.array([0.,0.,h])-a
                        bend=(12*np.mean(np.sum((wd/L-(t0+tg)/2)**2,axis=1))
                              +np.mean(np.sum((tg-t0)**2,axis=1)))/L**2
                        rows.append((viol,bend,h,theta,mirror,sign,phase,j,l,u))
            counts[str((sign,j))]=counter
    # Keep different actual rigid placements. Near-infeasible values remain
    # available even if every pose fails one of the necessary tests.
    rows.sort(key=lambda v:(round(v[0],8),v[1]))
    selected=[];seen=set()
    for row in rows:
        key=(round(row[2],2),row[3],row[4],row[5],row[6])
        if key in seen:continue
        selected.append(row);seen.add(key)
        if len(selected)>=cfg['pose_shortlist']:break
    return selected,counts

def angular(X,order):
    n=X.shape[-2];m=np.fft.fftfreq(n)*n
    return np.fft.ifft((1j*m[:,None])**order*np.fft.fft(X,axis=-2),axis=-2).real

def jets(Y,d,L,row,nt,nu):
    viol,bend,h,theta,mirror,sign,phase,*_=row
    xr,tr,xxr=fixed_rim(d,sign,mirror,phase,theta,h)
    inp=[Y[:,0],Y[:,1],Y[:,3]]
    # Both endpoint two-jets refer to physical arclength t directed into the cap.
    pol=BPoly.from_derivatives([0,L],[inp,[xr,tr,xxr]])
    t=np.linspace(0.,L,nt)
    X=pol(t);Xt=pol(t,1);Xtt=pol(t,2)
    # Differentiate the full 512-label interpolant before subsampling.
    ss=slice(None,None,512//nu)
    Xu=angular(X,1)[:,ss];Xuu=angular(X,2)[:,ss];Xtu=angular(Xt,1)[:,ss]
    X=X[:,ss];Xt=Xt[:,ss];Xtt=Xtt[:,ss]
    return t,X,Xt,Xu,Xtt,Xtu,Xuu

def readings(J):
    t,X,T,U,TT,TU,UU=J
    dot=lambda a,b:np.sum(a*b,axis=-1)
    a,b,c=dot(T,T),dot(T,U),dot(U,U);jac=np.cross(U,T);area=np.linalg.norm(jac,axis=-1)
    N=jac/np.maximum(area,1e-14)[:,:,None]
    aa,bb,cc=dot(TT,N),dot(TU,N),dot(UU,N)
    det=np.maximum(area**2,1e-28)
    H=(c*aa-2*b*bb+a*cc)/(2*det);K=(aa*cc-bb*bb)/det
    Kmax=np.abs(H)+np.sqrt(np.maximum(0,H*H-K))
    A,B,C=[y.mean(axis=1,keepdims=True) for y in (a,b,c)]
    D=np.maximum(A*C-B*B,1e-28)
    tr=(a*C+c*A-2*b*B)/D;dc=det/D
    low=tr/2-np.sqrt(np.maximum(0,tr*tr/4-dc))
    high=tr/2+np.sqrt(np.maximum(0,tr*tr/4-dc))
    err=np.maximum(abs(low-1),abs(high-1))
    # Pair of observed full phases: high in one direction / low along the same
    # coordinate direction. This is a genuine finite necessary lower bound for
    # these placements, with arbitrary phase-invariant positive target matrix.
    lower=0.
    for q in np.linspace(0,np.pi,41,endpoint=False):
        qg=a*np.cos(q)**2+2*b*np.sin(q)*np.cos(q)+c*np.sin(q)**2
        ratio=np.max(qg,axis=1)/np.maximum(np.min(qg,axis=1),1e-28)
        lower=max(lower,float(np.max((ratio-1)/(ratio+1))))
    return N,dict(kappa=Kmax.max(),kappa_worst=np.unravel_index(Kmax.argmax(),Kmax.shape),
        K_range=[K.min(),K.max()],minimum_area=area.min(),
        common_mean_relative_Gram=err.max(),all_phase_common_lower_sampled_directions=lower,
        mean_common_p_squared=C[:,0],mean_common_radial=A[:,0],mean_common_cross=B[:,0],
        orientation_support_origin=dot(X,N).min(),largest_origin_radius=np.linalg.norm(X,axis=-1).max(),
        squared_sigma_min=np.min((a+c)/2-np.hypot((a-c)/2,b)))

def transition_gate(X0,T0,U0,N0,X1,T1,U1,N1):
    return [np.linalg.norm(a-b,axis=-1).max() for a,b in ((X0,X1),(T0,T1),(U0,U1),(N0,N1))]

def partial_cloud(prefix,Y,d,L,row,J,N):
    viol,bend,h,theta,mir,sign,phase,*_=row;R=mat(theta,mir,sign)
    X=J[1];dc=d['position']@R.T+np.array([0.,0.,h]);dn=-d['frame'][:,:,:,2]@R.T
    # Exclude common rims and duplicate pole coordinates in the contact bank.
    xs=[prefix[0],X[1:-1:2,::4].reshape(-1,3),dc[1::2,::4].reshape(-1,3),dc[0,:1]]
    ns=[prefix[1],N[1:-1:2,::4].reshape(-1,3),dn[1::2,::4].reshape(-1,3),dn[0,:1]]
    xs.append(Y[::4,0]);ns.append(-unit(np.cross(Y[::4,1],Y[::4,2])))
    x=np.vstack(xs);n=np.vstack(ns)
    if len(x)!=len(n):raise ValueError('point/normal pairing')
    support=np.sum(x*n,axis=1)
    central_radius=np.linalg.norm(x,axis=1).max()
    # Every retained material position has its spatial antipode in the reflected
    # half-turn assembly. The witness here is a lower bound for the sampled diameter.
    xs2=np.r_[x,x*np.array([1.,1.,-1.])];ns2=np.r_[n,n*np.array([1.,1.,-1.])]
    # KD queries evaluate representative true ordered normal chords. Exact vertex
    # coincidences and many close material neighbors are retained and counted.
    tree=cKDTree(xs2);dist,idx=tree.query(xs2,k=14,workers=1)
    rows=np.arange(len(xs2))[:,None]
    chord=xs2[idx]-xs2[:,None]
    dn=np.abs(np.einsum('ijk,ik->ij',chord,ns2))
    rat=np.divide(dist**2,2*dn,out=np.full_like(dist,np.inf),where=(dn>1e-16)&(idx!=rows))
    i,j=np.unravel_index(np.argmin(rat),rat.shape)
    return dict(sampled_diameter_antipodal=2*central_radius,minimum_origin_support=support.min(),
        min_upper_height=x[:,2].min(),mirror_ball_margin=(x[:,2]-.1*(2*central_radius)*abs(n[:,2])).min(),
        minimum_selected_ordered_normal_chord=rat[i,j],ordered_indices=[int(i),int(idx[i,j])],
        coincident_distinct_positions=int(np.count_nonzero((dist<=1e-13)&(idx!=rows))),
        samples_with_reflection=len(xs2),
        scope='Finite physical candidate using stored shoulder samples, joined rims, bridge and one disk. Unsampled interval between the two certified shoulder outlets and the normal cone of a separate patch are outside this point-pair read.')

def archive_prefix(path):
    with np.load(path,allow_pickle=False) as f:
        six=f['world_sixjets']
        if six.ndim!=4 or six.shape[1]!=6 or six.shape[-1]!=3:raise ValueError('wrong actual shoulder sixjets')
        a=six[::4,:,::max(1,six.shape[2]//96),:]
        if (a[0,0,:,2].mean()<0 or max(f['t'])<.326):raise ValueError('different physical upper shoulder')
    x=a[:,0].reshape(-1,3);n=unit(np.cross(a[:,2],a[:,1])).reshape(-1,3)
    return (np.r_[x,x*np.array([-1,-1,1])],np.r_[n,n*np.array([-1,-1,1])])

def geom_describe(row):
    return dict(finite_pose_violation=row[0],cubic_bending_score=row[1],height=row[2],yaw=row[3],
        horizontal_mirror=int(row[4]),vertical_sign=int(row[5]),material_phase_grid_index=int(row[6]),
        diameter_bin=int(row[7]),axial_window=[row[8],row[9]])

def trim(read):
    return {k:v for k,v in read.items() if not k.startswith('mean_common')}

def analyze(o,base,Y,prefix,ts,cfg,d,path,L,Dcap,Dlo):
    selected,counts=centers(d,Y,L,Dcap,Dlo,cfg)
    res=dict(meridian_length=L,axis_diameter_bins=counts,integrated_old_shoulder_steps=0,
             physical_new_seeds=[])
    dump(path/'completed-finite-placement.json',dict(selected=[list(q) for q in selected],bins=counts))
    if not selected:
        res['status']='no candidate from sampled diameter and pose window';return res
    ranked=[]
    for row in selected:
        J=jets(Y,d,L,row,cfg['rank_radial'],cfg['rank_angles']);N,read=readings(J)
        xp=d['position']@mat(row[3],row[4],row[5]).T+np.array([0.,0.,row[2]])
        diam=2*max(read['largest_origin_radius'],np.linalg.norm(xp,axis=-1).max(),Dlo/2)
        R=.1*diam
        score=(read['all_phase_common_lower_sampled_directions']+min(10.,read['common_mean_relative_Gram'])+
              min(30.,max(0.,R*read['kappa']-1))+.8*max(0.,diam-Dcap)+min(10.,row[0]))
        ranked.append((float(score),row,dict(coarse=trim(read),pose=geom_describe(row),diameter=diam)))
    ranked.sort(key=lambda z:z[0]);res['all_ranked']=[dict(score=x[0],**x[2]) for x in ranked]
    for i,(_,row,_) in enumerate(ranked[:cfg['fine_candidates']]):
        J=jets(Y,d,L,row,cfg['fine_radial'],512);N,read=readings(J)
        rd=partial_cloud(prefix,Y,d,L,row,J,N)
        sig=row[4]*row[5];ids=(sig*np.arange(512)+row[6])%512
        R=mat(row[3],row[4],row[5]);e=d['frame'][-1,ids,:,0]@R.T*sig
        T=d['frame'][-1,ids,:,1]@R.T;Ni=d['frame'][-1,ids,:,2]@R.T;P=d['p'][-1];V=d['v'][-1]
        xs,xt,xu,xtt,xtu,xuu=J[1:]
        nl=unit(np.cross(Y[:,1],Y[:,2]))
        right_Xtt=d['n'][-1,ids,None]*Ni
        right_Xtu=V*e+P*(d['m'][-1,ids]*sig)[:,None]*Ni
        right_Xuu=P*(-V*T+P*d['ell'][-1,ids,None]*Ni)
        end_errors=[np.linalg.norm(q,axis=-1).max() for q in
            (xs[0]-Y[:,0],xt[0]-Y[:,1],xu[0]-Y[:,2],xtt[0]-Y[:,3],xtu[0]-Y[:,4],xuu[0]-Y[:,5],
             xt[-1]-T,xu[-1]-P*e,xtt[-1]-right_Xtt,xtu[-1]-right_Xtu,xuu[-1]-right_Xuu)]
        # Save the two full endpoint XYZ, velocity, acceleration arrays; they
        # define the complete quintic without exporting redundant interior cells.
        state=path/('world-Hermite-'+str(i)+'.npz')
        np.savez_compressed(state,left=np.array([xs[0],xt[0],xtt[0]]),right=np.array([xs[-1],xt[-1],xtt[-1]]),
                  pose=np.array(row),physical_length=L,uniform_original_material_u=np.arange(512)*np.pi/256,
                  gtt=read['mean_common_radial'],gtu=read['mean_common_cross'],guu=read['mean_common_p_squared'],
                  donor_source_sha256=d['source_sha256'],shoulder_end_time=ts)
        res['physical_new_seeds'].append(dict(pose=geom_describe(row),fine=trim(read),assembled=rd,
            sixjet_endpoint_errors=end_errors,endpoint_normal_agreement=[np.min(np.sum(N[0]*(-nl),axis=1)),
              np.min(np.sum(N[-1]*(-Ni),axis=1))],field_state=prev.prior.meta(state)))
    res['status']='physical directly glued candidate fields read'
    return res

def main():
    ap=argparse.ArgumentParser()
    for a in ('config','parent-summary','rim-summary','xyz','shoulder','disk-dir','out'):
        ap.add_argument('--'+a,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());o.out.mkdir(exist_ok=True,parents=True)
    t0=time.perf_counter_ns()
    rep=dict(status='started',source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),
        repeated_old_disk_solves=0,repeated_old_bridge_integrations=0,repeated_old_shoulder_solves=0,donors=[],
        scope='Whole-position trials use one rigid cap per bridge and clamped true material endpoints. Finite poses, directions and quadratures only. The certified original shoulder is reinstated in the analytic design; its initial archived xyz rings and final outlet enter the finite point set, not a new integration of the last .028. No exact fixed common g, reach, or unmarked motion certified.')
    def save(stage,small):
        rep['science_ns']=time.perf_counter_ns()-t0
        dump(o.out/'summary.json',rep)
        print('POSE_PLACEMENT_STAGE',stage,json.dumps(clean(small),allow_nan=False,separators=(',',':')),flush=True)
    try:
        base,Y,ts=inputs(o,cfg)
        if digest(o.shoulder)!=cfg['shoulder_sha256']:raise ValueError('different archived real shoulder')
        prefix=archive_prefix(o.shoulder)
        A,B,D=waist();Dcap=float(D);Dlo=float(2*A)
        rep.update(waist_A=str(A),waist_B=str(B),certified_witness_D_design_ceiling=str(D),exact_waist_D_lower=str(2*A))
        for i,spec in enumerate(cfg['donors']):
            path=o.out/('pose-donor-'+str(i));path.mkdir(exist_ok=True)
            rec=dict(index=i,spec=spec,bridges=[]);rep['donors'].append(rec)
            if 'archive_index' in spec:
                j=spec['archive_index'];name=spec['input_file']
                d=disk_from_file(o.disk_dir/name,base['designs'][j]['disk']['file']['sha256'])
                rec['kind']='previous independent whole polar disk'
            else:
                d,rec['new_donor_development']=shallow(*spec['new_polar_parameters'],path)
                rec['kind']='new shallow receiving disk'
            rec['physical_disk_sha256']=d['source_sha256']
            if i==0:
                checkpoint=cfg['completed_initial_center_checkpoint']
                if (checkpoint['disk_sha256']!=d['source_sha256'] or
                    [z['beta'] for z in checkpoint['rows']]!=[.5,.625,.75,.875,1.]):
                    raise ValueError('wrong completed initial center checkpoint')
                rec['support_center_reads']=checkpoint['rows']
                rec['restored_center_checkpoint']={k:v for k,v in checkpoint.items() if k!='rows'}
            else:
                rec['support_center_reads']=support_centers(d)
            save('donor',dict(index=i,kind=rec['kind'],centers=rec['support_center_reads']))
            for j,L in enumerate(spec['bridge_lengths']):
                out=path/('length-'+str(j));out.mkdir(exist_ok=True)
                row=analyze(o,base,Y,prefix,ts,cfg,d,out,L,Dcap,Dlo);rec['bridges'].append(row)
                key=out/'full-placement-and-physical-candidates.json'
                dump(key,row)
                rec['bridges'][-1]={k:v for k,v in row.items() if k not in ('all_ranked','axis_diameter_bins')}
                counter=list(row['axis_diameter_bins'].values())
                rec['bridges'][-1].update(profile=prev.prior.meta(key),tested_finite_poses=sum(x.get('tried',0) for x in counter),
                    admitted_finite_poses=sum(x.get('admitted',0) for x in counter),
                    best_pose_violation=min([x['best_violation'] for x in counter if x.get('best_violation') is not None],default=None))
                save('physical-clamped-bridge',dict(index=i,L=L,read=rec['bridges'][-1]))
        rep['status']='completed archived and new independent-donor placements with actual closed-position trials'
        save('complete',rep['status'])
        print('POSE_PLACEMENT_RETURN',json.dumps(clean(rep),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as e:
        rep.update(status='partial; finite actual states retained',error=repr(e));save('error',repr(e));raise

if __name__=='__main__':main()
