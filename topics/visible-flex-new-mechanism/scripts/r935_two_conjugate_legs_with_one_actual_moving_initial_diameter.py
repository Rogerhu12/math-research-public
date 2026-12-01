"""One initial noncircular body, its true diameter and a conjugate second leg with the same fixed tensor."""
import numpy as np
from scipy.spatial.distance import pdist
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,labels
from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import rows
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical


def pose_row(C,ids,coeff):
    d=np.zeros((len(ids),6,3));d[:,0]=coeff
    return rows(C,ids,d).sum(axis=0)


def edges(k,n):
    """Indices in scipy's condensed pair array, without a dense distance matrix."""
    k=int(k);starts=np.arange(n)*(2*n-np.arange(n)-1)//2
    i=int(np.searchsorted(starts,k,side='right')-1)
    return np.array([i,i+1+k-int(starts[i])])


def rotations(turn):
    a=2*np.pi*turn;c=np.cos(a);s=np.sin(a)
    return np.array([[c,-s,0],[s,c,0],[0.,0.,1.]])


def charts(model,grid,modes,turn):
    n,w=labels(*grid);Q=rotations(turn)
    return Chart(model,n,w,modes),Chart(model,n@Q,w,modes),Q


def anchor(C,B,Q,q,cfg,linear):
    A=C.six(q)[:,0];Y=B.six(q)[:,0]
    # Rotating the entire terminal cloud by Q is exactly absorbed into its optimal O(3) registration.
    dx=pdist(A);dy=pdist(Y);ia=edges(np.argmax(dx),len(A));D=float(dx.max())
    j=int(np.argmax(abs(dy-dx)));ib=edges(j,len(A));s=float(np.sign(dy[j]-dx[j]))
    chord=float(abs(dy[j]-dx[j])/2)
    reg=registration(A,Y,rounds=cfg['rounds'])
    bound=max(chord,reg['lower'])
    obs=dict(D=D,D_is_lower_sample=True,diameter_material=C.labels[ia],material=bound,
             material_ratio_to_observed_D=bound/D,finite_upper=reg['finite_upper'],
             explicit_pair=dict(bound=chord,material_labels=C.labels[ib],lengths=[dx[j],dy[j]]),
             by_handedness=[dict(parity=v['parity'],lower=np.sqrt(max(0.,v['lower_squared'])),
                              actual_optimal_rotation=Q@v['rotation'],actual_translation=Q@v['translation'])
                           for v in reg['components']])
    if not linear:return obs
    direction=(A[ia[0]]-A[ia[1]])/D
    dD=pose_row(C,ia,np.stack((direction,-direction)))
    r=[];J=[]
    def append(b,g):
        margin=cfg['goal_fraction']+cfg['macro_margin']
        if b/D>=margin:return
        wt=cfg['amplitude_weight']
        r.append(wt*(b/D-margin));J.append(wt*(g/D-b*dD/D**2))
    if chord>=reg['lower'] and min(dx[j],dy[j])>1e-12:
        e=(A[ib[0]]-A[ib[1]])/dx[j];f=(Y[ib[0]]-Y[ib[1]])/dy[j]
        append(chord,(s/2)*(pose_row(B,ib,np.stack((f,-f)))-pose_row(C,ib,np.stack((e,-e)))))
    else:
        for v in reg['components']:
            b=np.sqrt(max(0.,v['lower_squared']))
            if b<1e-12:continue
            ii=v['indices'];diff=Y[ii]-A[ii]@v['rotation'].T-v['translation']
            t=v['weights'][:,None]*diff/b
            append(b,pose_row(B,ii,t)-pose_row(C,ii,t@v['rotation']))
    return obs,dD,np.asarray(r),np.asarray(J).reshape(-1,C.dim)


def patch(base,load,e,m):
    p=[load**j*np.asarray(q,dtype=float) for j,q in enumerate(base)]
    p[3]=p[3]+e+m;p[4]=p[4]-m
    return p


def observe(ch,poly,phases,cfg,linear=None):
    C,B,Q=ch;endpoint=value(poly,1.);use=linear is not None
    if use:
        ax,dD,r,JR=anchor(C,B,Q,endpoint,cfg,True)
        ix=linear;dim=2*len(ix);H=np.zeros((dim,dim));rr=np.zeros(dim)
        if len(r):
            J=np.column_stack((JR[:,ix],np.zeros((len(r),len(ix)))))
            H+=J.T@J;rr-=J.T@r
    else:ax=anchor(C,B,Q,endpoint,cfg,False)
    tau=.1*ax['D'];records=[];losses=[]
    for t in phases:
        q=value(poly,t);w=t**3
        for side,K in enumerate((C,B)):
            if use:
                ob,r,G,R=physical(K,q,tau,cfg,True)
                J=np.column_stack((w*G[:,ix]+.1*R[:,None]*dD[None,ix],w*(1-t)*G[:,ix]))
                H+=J.T@J;rr-=J.T@r
            else:ob=physical(K,q,tau,cfg)
            if ob['closest_distinct_sample']<1e-10:raise ValueError('two sampled distinct material labels have nearly coincident positions')
            ob['physical_leg']=side;ob['meridian_load']=float(t);records.append(ob)
            losses.append(np.log1p(ob['eta'])+.36*np.log1p(ob['rms'])
                    +cfg['curvature_weight']*max(0.,ob['curvature_ratio']-1)
                    +cfg['ball_weight']*max(0.,-ob['ball_gap']))
    merit=max(losses)+.22*np.mean(losses)+cfg['amplitude_weight']*max(0.,cfg['goal_fraction']-ax['material_ratio_to_observed_D'])
    summary=dict(score=float(merit),anchor=ax,radius=tau,phases=records)
    if use:return summary,(H,rr)
    return summary
