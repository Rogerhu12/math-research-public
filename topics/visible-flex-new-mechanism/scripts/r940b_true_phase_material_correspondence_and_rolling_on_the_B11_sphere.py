"""Phase sweeps for the B11 body with independent spatial fields, with the frozen source and original target kept separate."""
import numpy as np
from scipy.spatial import cKDTree
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration,rotation,diameter
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import within,between
from r940c_exact_spherical_latitude_twists_and_principal_curvature_rate_intervals import eig
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def pack(A):return np.stack((A[:,0,0],np.sqrt(2.)*A[:,0,1],A[:,1,1]),axis=1)


def spectra(y,g):
    T=y[:,1:3];L=np.linalg.inv(np.linalg.cholesky(g));A=L@T
    E=np.linalg.eigvalsh(A@A.swapaxes(1,2))-1.
    n=np.cross(T[:,0],T[:,1]);ar=np.linalg.norm(n,axis=1)
    if ar.min()<1e-10 or not np.isfinite(ar).all():raise ArithmeticError('nonregular Cartesian sample')
    n/=ar[:,None];I=T@T.swapaxes(1,2)
    h=np.einsum('nd,nid->ni',n,y[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    k,V=eig(h,I)
    return E,k,V,L,n


@measured('B11_directional_angular_variation_and_original_radial_bias_on_true_material_latitudes')
def latitude(d):
    n=d.angles;h=d.metric.reshape(-1,n,2,2);g=d.old.reshape(-1,n,2,2)
    L=np.linalg.inv(np.linalg.cholesky(g));m=h.mean(axis=1)
    dev=np.max(abs(np.linalg.eigvalsh(L@m[:,None]@L.swapaxes(2,3))-1),axis=(1,2))
    ranges=[]
    for i in range(0,len(h),8):
        v=h[i:i+8];Z=np.linalg.inv(np.linalg.cholesky(v))
        pair=Z[:,:,None]@v[:,None]@Z.swapaxes(2,3)[:,:,None]
        lam=np.linalg.eigvalsh(pair)[...,1].reshape(len(v),n*n)
        ids=np.argmax(lam,axis=1);ranges.extend([(float(row[j]),*divmod(int(j),n)) for row,j in zip(lam,ids,strict=True)])
    best=int(np.argmax([e[0] for e in ranges]));ratio,a,b=ranges[best];iu=int(np.argmax(dev))
    return dict(largest_pair_generalized_eigenvalue=ratio,one_body_phase_error_on_this_angular_set=ratio-1.,
                sampled_angular_floor_for_any_single_body_shift=(ratio-1)/(ratio+1),
                worst_pair=[d.names[best*n],d.material[best*n,0],d.material[best*n+a,1],d.material[best*n+b,1]],
                old_radial_bias_at_peak=dev[best],maximum_old_bias={ 'value':dev[iu],
                      'patch':d.names[iu*n],'t':d.material[iu*n,0]},all_latitudes=[
                         [d.names[i*n],d.material[i*n,0],r[0],dev[i]] for i,r in enumerate(ranges)])


def phase_indices(d,k):
    if d.angles%k:raise ValueError('nonmatching time/angle rule')
    return list(range(0,d.angles,d.angles//k))


def label(d,i):return [str(d.names[i]),*d.material[i].tolist()]


@measured('B11_frozen_F0_three_Gram_both_signed_curvatures_whole_time_material_labels_and_all_ordered_ball_partners')
def read(d,co,new,steps,geometry=True,alignment=True,peak_data=False):
    ix=np.arange(d.n);planes=d.parts(co);Y0=d.value(planes,ix,0,new);P0=Y0[:,0];D,dp=diameter(P0)
    if new:D=max(D,10.242913910879034)
    tau=.1*D
    st=dict(target='physical-B11-F0' if new else 'original-R940B',diameter=D,diameter_pair=dp,eta=0.,curvature_ratio=0.,
            material_lower=0.,ball_defect=-np.inf,phases=[],source_patches=6,angles=d.angles,
            exact_metric_verified=False,exact_reach_verified=False,strict_delta_E_verified=False)
    subset=np.unique(np.r_[np.linspace(0,d.n-1,min(d.n,700),dtype=int),np.argmax(P0,axis=0),np.argmin(P0,axis=0),dp])
    for j in phase_indices(d,steps):
        y=d.value(planes,ix,j,new);E,K,_,_,n=spectra(y,d.target(ix,j,new));ev=np.max(abs(E),axis=1);kv=tau*np.max(abs(K),axis=1)
        a=int(np.argmax(ev));b=int(np.argmax(kv));stat=dict(turn=[j,d.angles],eta=float(ev[a]),rms=float(np.sqrt(np.mean(E*E))),
                metric_point=label(d,a),metric_source_label=label(d,int(d.shift(np.array([a]),j)[0])),
                curvature_ratio=float(kv[b]),curvature_point=label(d,b))
        st['eta']=max(st['eta'],stat['eta']);st['curvature_ratio']=max(st['curvature_ratio'],stat['curvature_ratio'])
        if geometry or alignment:
            P=d.world(y[:,0],ix,j);C=d.shift(ix,j)
        if geometry:
            if j:
                dphase,dpair=diameter(P);stat['phase_sampled_diameter']=dphase;stat['phase_diameter_pair']=dpair
            else:stat['phase_sampled_diameter']=D;stat['phase_diameter_pair']=dp
            N=d.world(n*d.orientation[:,None],ix,j)
            M=np.flatnonzero(d.moving);H=np.flatnonzero(~d.moving);X,Z=P[M],P[H]
            mx=cKDTree(X);hx=cKDTree(Z);pairs=[]
            for sign in (-1,1):
                for kind,z,src,tar in [('moving/moving',within(X,mx,N[M],sign*tau),M,M),
                        ('cap/cap',within(Z,hx,N[H],sign*tau),H,H),
                        ('moving/cap',between(X+sign*tau*N[M],hx,False),M,H),
                        ('cap/moving',between(Z+sign*tau*N[H],mx,False),H,M)]:
                    val=tau*tau-z['distance2'];k=int(src[z['source']]);l=int(tar[z['target']])
                    pairs.append(dict(defect=val,kind=kind,sign=sign,source=k,target=l,source_label=label(d,k),target_label=label(d,l)))
            stat['ordered_pairs']=pairs;worst=max(pairs,key=lambda z:z['defect']);st['ball_defect']=max(st['ball_defect'],worst['defect'])
        if alignment and j:
            # The rows represent co-moving angles q; their matched material p is q-beta.
            ids=subset;z=registration(P0[C[ids]],P[ids],22)
            stat['rigid_lower']=z['lower'];stat['finite_rigid_upper']=z['finite_upper']
            if z['lower']>=st['material_lower']:
                st['material_lower']=z['lower'];st['alignment']={'step':j,'sample_rows':ids,'source_rows':C[ids],**z}
        if peak_data:
            stat['metric_active']=np.unique(np.r_[np.argsort(ev)[-34:],np.argsort(kv)[-21:]])
        st['phases'].append(stat)
    st['material_ratio']=st['material_lower']/D
    if not geometry:st['ball_defect']=None
    st['finite_curvature_and_balls']=bool(geometry and st['curvature_ratio']<=1 and st['ball_defect']<=3e-8)
    st['finite_material_lower_and_thickness']=bool(st['finite_curvature_and_balls'] and st['material_ratio']>=.3)
    return st


def merit(v):
    return v['eta']+.9*max(0.,.305-v['material_ratio'])+.85*max(0.,v['curvature_ratio']-.995)+5*max(0.,v['ball_defect'] or 0.)


def better(old,new):
    if not np.isfinite([new[k] for k in ('eta','curvature_ratio','ball_defect','material_ratio')]).all():return False
    if new['ball_defect']>max(3e-8,old['ball_defect']+1e-10) or new['curvature_ratio']>max(1.,old['curvature_ratio']+.0002):return False
    if old['material_ratio']>=.3 and new['material_ratio']<.3:return False
    return new['eta']<=old['eta']+.002 and merit(new)<merit(old)-1e-5
