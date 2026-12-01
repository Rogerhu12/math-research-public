"""Read the actual corrected fundamental forms and choose a smooth proposed offset from both signed finite tube radii."""
import numpy as np
from fractions import Fraction as Q
from r935_globally_regular_transverse_fields_from_six_rotated_positions_of_the_actual_octic_sphere import Stage
from r935_two_crossed_material_clocks_and_their_actual_cartesian_position_jets import full_numerator
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical


from r935_retained_crossed_clock_material_labels_and_actual_ordered_partners import fixed_points


def observe(grid,tape,ts,parent,live,spec,mat,cfg,role=None,order=0,ix=None,whole=None,history=None,detail=False):
    C,B,R=grid
    models=[full_numerator(c,parent,live,spec) for c in (C,B)]
    eps=float(Q(cfg['regularizer']))
    def at(i,t):return Stage(grid[i],i,t,parent,live,spec,tape,mat,eps,models[i],role,order,ix)
    ends=[at(i,1.) for i in range(2)]
    linear=role is not None
    if linear:
        ax,dD,r,J=anchor(*ends,R,None,cfg,True);dD=ends[0].bind(dD)
        J=ends[0].bind(J) if len(r) else np.zeros((0,len(dD)))
        H=J.T@J;rhs=-J.T@r
    else:ax=anchor(*ends,R,None,cfg,False)
    tau=.1*ax['D'] if whole is None else np.nextafter(float(whole/10),np.inf)
    scores=[];phases=[];old=[]
    for t in ts:
        for i in (0,1):
            a=ends[i] if t==1 else at(i,t)
            if history is not None:
                req=history.get((i,t),())
                if not req:continue
                if linear:
                    hr,hh,rr=fixed_points(a,tau,req,cfg,dD)
                    H+=hh;rhs+=rr
                else:hr=fixed_points(a,tau,req,cfg,detail=detail)
                gg,kk,bb=hr['metrics'];hr.update(physical_leg=i,meridian_load=t);old.append(hr)
                phases.append(dict(eta=gg,curvature_ratio=kk,ball_gap=bb))
                scores.append(np.log1p(gg)+cfg['curvature_weight']*max(0,kk-1)+cfg['ball_weight']*max(0,-bb))
                continue
            if linear:
                rec,r,J,dr=physical(a,None,tau,cfg,True)
                J=a.bind(J)+.1*dr[:,None]*dD[None,:]
                H+=J.T@J;rhs-=J.T@r
            else:rec=physical(a,None,tau,cfg)
            if rec['closest_distinct_sample']<1.e-11:raise ValueError('coincident sampled positions')
            rec.update(physical_leg=i,meridian_load=t);phases.append(rec)
            scores.append(np.log1p(rec['eta'])+.36*np.log1p(rec['rms'])+
                    cfg['curvature_weight']*max(0.,rec['curvature_ratio']-1)+
                    cfg['ball_weight']*max(0.,-rec['ball_gap']))
    eta=max(q['eta'] for q in phases);k=max(q['curvature_ratio'] for q in phases)
    b=min(q['ball_gap'] for q in phases);ratio=ax['material_ratio_to_observed_D']
    score=max(scores)+.22*np.mean(scores)+cfg['amplitude_weight']*max(0.,cfg['goal_fraction']-ratio)
    rec=dict(anchor=ax,radius=tau,phases=phases,historical_rows=old,score=score,metrics=[eta,k,b,ratio])
    return (rec,H,rhs) if linear else rec


def signed_tubes(Y):
    T=Y[:,1:3];A=np.cross(T[:,0],T[:,1]);d=np.linalg.norm(A,axis=1)
    if min(d)<1.e-11:raise ValueError('singular sampled tangent')
    n=A/d[:,None];h=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(h))
    II=np.einsum('nij,nj->ni',Y[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    k=np.linalg.eigvalsh(L@II@L.swapaxes(1,2))
    out=[]
    for sign in (-1,1):
        # Source and target are ordered. Reversing the chord is a separate pairing.
        rate=float(max(0.,(sign*k).max()));where=None
        for a in range(0,len(Y),96):
            end=min(a+96,len(Y));v=Y[None,:,0]-Y[a:end,None,0]
            sq=np.einsum('ijk,ijk->ij',v,v);pr=2*sign*np.einsum('ijk,ik->ij',v,n[a:end])
            table=np.divide(pr,sq,out=np.zeros_like(sq),where=sq>0)
            ix=np.unravel_index(np.argmax(table),table.shape);val=float(table[ix])
            if val>rate:rate=val;where=[int(a+ix[0]),int(ix[1])]
        out.append(dict(sign=sign,inverse_one_sided_radius=rate,ordered_pair=where))
    return out


def proposals(tape,ts,limit,protected):
    ks=(2,3,4) if protected else (1,2,3)
    records=[];fit=np.zeros((2,10,7))
    for side in (0,1):
        observations=[];ts0=[t for t in ts if t>0]
        for t in ts0:
            Y,J=tape[side,t];sides=signed_tubes(Y);m,p=[v['inverse_one_sided_radius'] for v in sides]
            if m==0 and p==0:target=0.
            elif m==0:target=-limit
            elif p==0:target=limit
            else:target=np.clip((1/p-1/m)/2,-limit,limit)
            observations.append(target);records.append(dict(leg=side,load=t,proposed=float(target),sides=sides))
        V=np.array(ts0)[:,None]**np.array(ks)[None,:]
        co=np.linalg.lstsq(np.vstack((V,.09*np.eye(len(ks)))),np.r_[observations,np.zeros(len(ks))],rcond=None)[0]
        co*=min(1.,limit/max(1.e-15,sum(abs(co))))
        fit[side,ks,6]=co
    out=[('balanced_signed_sides',fit),('half_balanced_signed_sides',.5*fit)]
    for sign in (-1,1):
        m=np.zeros_like(fit);m[0,ks[0],6]=sign*limit;m[1,ks[0],6]=-sign*limit
        out.append(('opposite_endpoint_displacements_'+str(sign),m))
    return out,records
