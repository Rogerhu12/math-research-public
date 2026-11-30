"""Fit one complete two-jet Cartesian map to a synchronized tangent phase and its physical normals."""
import numpy as np
from r935_tangent_phase_and_normal_area_on_the_material_annulus import normal_data,select_normal,frame,phase,weighted_geometry


def target(Y,F,y,p,desc,D0,adjust):
    if adjust:N,info=select_normal(Y,F,y,p,desc,.1*D0)
    else:
        a,b,c,floor=normal_data(Y);N=(a,b,c);info=dict(source='actual normal map',regular_cross_floor=floor)
    a=frame(Y,N,y,p,F);P,T,z=phase(a,y,p,desc)
    D,m,Dy,my=a['D'][...,None],a['m'][...,None],a['Dy'][...,None],a['my'][...,None]
    n,ny,np_=N;dot=lambda a,b:np.sum(a*b,axis=-1,keepdims=True)
    A=m*P;B=D*T
    hyy=-m*dot(P,ny);hyp=-(D*dot(T,ny)+m*dot(P,np_))/2;hpp=-D*dot(T,np_)
    Hyy=my*P+hyy*n
    Hyp=Dy*T+hyp*n
    Hpp=-D*Dy/m*P+hpp*n
    normal_mixed=D*dot(T,ny)-m*dot(P,np_)
    project=np.stack((A,B,Hyy,Hyp,Hpp),axis=2)
    idx=np.unravel_index(np.argmax(abs(normal_mixed[:,:,0])),normal_mixed.shape[:2])
    info.update(unit_phase=z,maximum_signed_normal_mixed=float(normal_mixed[idx][0]),
                normal_peak_label=[float(y[idx[0]]),float(p[idx[1]])])
    return project,info


def physical_step(S,grids,phases,D0,desc,cloud,adjust):
    d=S.basis.n;normal=np.zeros((2,d,d));rhs=np.zeros((2,d,3));report=[]
    for g in grids:
        (D,_,_,m,_),_,wt=weighted_geometry(S.base,g.y,len(g.p));m=m[...,None];D=D[...,None]
        a=np.sqrt(wt[...,None]*m*D);h=desc['two_jet_weight']
        weights=[a/m,a/D,h*a/(m*m),np.sqrt(2.)*h*a/(m*D),h*a/(D*D)]
        for beta in phases:
            C=cloud(S,g,float(beta))
            for s,ids in enumerate((C.upper,C.lower)):
                nr,np_=len(g.y),len(g.p);Y=C.Y[ids].reshape(nr,np_,6,3)
                goal,info=target(Y,S.base,g.y,g.p,desc,D0,adjust)
                report.append(dict(grid=g.id,source_phase=float(beta),side=1-2*s,fit=info))
                mat=S.basis.jet(C.y[ids],C.p[ids]).reshape(nr,np_,d,6)
                for k,w in enumerate(weights):
                    A=(mat[:,:,:,k+1]*w).reshape(-1,d)
                    res=((goal[:,:,k]-Y[:,:,k+1])*w).reshape(-1,3)
                    normal[s]+=A.T@A;rhs[s]+=A.T@res
    for s in (0,1):
        normal[s]+=desc['spatial_ridge']*np.eye(d)
    dq=np.linalg.solve(normal,rhs)
    scale=1.
    for row in dq:
        scale=min(scale,desc['cap_step']/max(np.linalg.norm(row[0]),1.e-16))
        scale=min(scale,desc['cartesian_sum']/max(np.sum(np.linalg.norm(row[1:],axis=1)),1.e-16))
    return (scale*dq).ravel(),dict(spatial_columns=2*3*d,direction_scale=float(scale),actual_normal_area_update=adjust,
        linear_residuals=[float(np.linalg.norm(normal[s]@dq[s]-rhs[s])) for s in (0,1)],readings=report)
