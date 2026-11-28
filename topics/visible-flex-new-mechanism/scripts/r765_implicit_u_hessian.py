"""Second material derivatives of the *same* two original three-moment inverses on a circular U."""
import numpy as np
import r760_full_annulus_frame as model


def circular_labels(build, labels):
    s=np.asarray(labels,float)
    distance,kind,_=build.ring.label(s)
    u=(distance-np.where(kind==1,2.,4.+build.ring.LU))/build.ring.LU
    k,ks=build.ring.jets(s)[3:]
    if np.any(~np.isin(kind,[1,3])) or np.any((u<=.09)|(u>=.91)) or np.any(ks!=0):
        raise ValueError('R765 circular target Hessian requires its true constant-curvature U support')
    return k


def directional_hessian(p,dp,rule):
    """D²F(p)[dp,dp] on the unchanged, original R760 meridian rule."""
    theta,g,f,weight=rule
    c,b,a=p
    du,dv,dw=dp[0]*theta,dp[1]*f,dp[2]*g
    su,cu=np.sin(c*theta),np.cos(c*theta)
    sv,cv=np.sin(b*f),np.cos(b*f)
    sw,cw=np.sin(a*g),np.cos(a*g)
    uv,uw,vw=2*du*dv,2*du*dw,2*dv*dw
    norm2=du**2+dv**2+dw**2
    return np.array([weight@((du**2+dv**2)*cu*cv-uv*su*sv),
        weight@(-norm2*cu*sv*cw-uv*su*cv*cw+uw*su*sv*sw-vw*cu*cv*sw),
        weight@(-norm2*su*cv*sw-uv*cu*sv*sw+uw*cu*cv*cw-vw*su*sv*cw)])


def from_record(record,rows,k,rule):
    p,dp,J,gs=(record[name][rows] for name in ('parameters','parameter_sigma','jacobian','goal_sigma'))
    # V=C+M N on a constant-k U, where M commutes with YZ rotations,
    # and G=(constant,-V.N,V.T). Derivatives here use original arclength sigma.
    gss=np.stack((np.zeros(len(k)),k*gs[:,2],-k*gs[:,1]),axis=1)
    hess=[];tested=[]
    for v,dv in zip(p,dp,strict=True):
        hh=directional_hessian(v,dv,rule)
        independent=model.triple.values(v+1.e-22j*dv,rule)[1].imag@dv/1.e-22
        hess.append(hh);tested.append(float(np.max(abs(independent-hh))))
    hess=np.asarray(hess);right=gss-hess
    answer=np.linalg.solve(J,right[:,:,None])[:,:,0]
    residual=np.einsum('nij,nj->ni',J,answer)-right
    scale=1.+np.max(abs(right))
    if not np.isfinite(answer).all() or max(max(tested),np.max(abs(residual)))>2.e-11*scale:
        raise ArithmeticError('original three-period material second derivative lost its defining equation')
    return dict(parameter_sigma_sigma=answer,goal_sigma_sigma=gss,directional_hessian=hess,
                equation_residual=residual,independent_hessian_max=max(tested),order=record['order'])


def lookup(paid,build,phase,labels):
    """Add only Hessian units. Recover existing p, p_sigma and J by their actual paid keys."""
    labels=np.asarray(labels,float)
    unique,inv=np.unique(labels,return_inverse=True)
    if not len(unique):return np.zeros((0,3))
    circular_labels(build,unique)
    if not 0.<phase<=.08:return np.zeros((len(labels),3))
    paid.ensure(phase,unique)
    by_key={}
    for i,s in enumerate(unique):
        key=paid.paid_angles[phase,float(s)]
        by_key.setdefault((key[0],tuple(key[1]),*key[2:]),[]).append(i)
    out=np.empty((len(unique),3))
    for frozen,indices in by_key.items():
        key=[frozen[0],list(frozen[1]),*frozen[2:]]
        ss=unique[indices];rows=np.asarray([key[1].index(float(s)) for s in ss],int)
        # One immutable unit per original material label. Different grid batching
        # never triggers a second implicit solve for an already paid label.
        pending=[i for i,s in enumerate(ss) if not paid.filename('r765_u_three_period_hessian',
                                                              [phase,float(s),32,48]).is_file()]
        if pending:
            record=paid.get('r760_three_period_label_batch',key,None)
            rules={o:paid.get('r765_original_Hessian_rule',[o],lambda o=o:model.triple.moment_rule(build,o))
                   for o in (32,48)}
            for i in pending:
                row=np.array([rows[i]]);label=ss[i:i+1];k=circular_labels(build,label)
                def compute():
                    fine=from_record(record['fine'],row,k,rules[48])
                    check=from_record(record['independent'],row,k,rules[32])
                    diff=abs(fine['parameter_sigma_sigma']-check['parameter_sigma_sigma'])
                    if np.max(diff/(1.+abs(fine['parameter_sigma_sigma'])))>3.e-6:
                        raise ArithmeticError('the two original U inverse Hessians disagree')
                    return dict(fine=fine,independent=check,difference=diff,original_label_batch=key,
                                original_index=int(row[0]),true_label=float(label[0]))
                paid.get('r765_u_three_period_hessian',[phase,float(ss[i]),32,48],compute)
        for i,s in enumerate(ss):
            item=paid.get('r765_u_three_period_hessian',[phase,float(s),32,48],None)
            out[indices[i]]=item['fine']['parameter_sigma_sigma'][0]
    return out[inv]
