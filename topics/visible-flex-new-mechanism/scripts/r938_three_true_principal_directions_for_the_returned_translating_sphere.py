"""Repair the two real tangential stretches and the normal curvature by an ordered ambient composition."""
import numpy as np
from scipy.spatial.transform import Rotation
from r938_local_normal_compression_of_the_translating_sphere_and_its_two_short_chord_moments import changed_table,temporal


def dyadic_frame(v0,v1,n):
    u=v0/np.linalg.norm(v0)
    w=v1-u.dot(v1)*u
    if np.linalg.norm(w)<1.e-10:w=np.cross(n,u)
    w=w/np.linalg.norm(w);d=np.cross(u,w)
    if d.dot(n)<0:w=-w;d=-d
    matrix=np.stack((u,w,d))
    q=Rotation.from_matrix(matrix).as_quat()
    a,b,c,t=map(int,np.rint(((1<<15)-3)*q))
    norm=a*a+b*b+c*c+t*t;den=1<<30
    rows=[[t*t+a*a-b*b-c*c,2*(a*b-t*c),2*(a*c+t*b)],
          [2*(a*b+t*c),t*t+b*b-a*a-c*c,2*(b*c-t*a)],
          [2*(a*c-t*b),2*(b*c+t*a),t*t+c*c-a*a-b*b]]
    if not (0<norm<den) or any(sum(rows[i][k]*rows[j][k] for k in range(3))!=(norm**2 if i==j else 0)
                                 for i in range(3) for j in range(3)):
        raise ArithmeticError('invalid common spherical frame')
    return np.asarray(rows,dtype=float)/den


def plan(mesh,packet,row,kind,net,visit,config):
    if kind=='metric':label=row['gram_peak'][0]
    elif kind=='curvature':label=row['curvature'][1]
    else:label=row['balls'][1]
    Y,N,_,directions,eig,*_=packet;t=float(row['time']);i=mesh.labels.index(tuple(label))
    if t<=0.:return []
    T=Y[i,1:3];n=N[i];U=directions[i].T@T
    E=np.asarray(eig[i])
    if np.min(E)<=0. or not np.all(np.isfinite(E)):return []
    frame=dyadic_frame(U[0],U[1],n);length2=frame[0].dot(frame[0])
    L=np.linalg.cholesky(T@T.T);Ni=Y[i,3:]@n
    h=np.array([[Ni[0],Ni[1]],[Ni[1],Ni[2]]])
    co=np.linalg.solve(L,h);co=np.linalg.solve(L,co.T).T
    k=config['radius']*float(np.max(abs(np.linalg.eigvalsh(co))))
    power=1. if kind=='metric' else config['geometry_tangent_fraction'][visit%len(config['geometry_tangent_fraction'])]
    scales=np.clip(E**(-power/2),.61,1.44)
    goal=max(1.,k,row['balls'][0] if kind=='ball' else 1.)
    normal=float(np.clip(np.min(scales)**2/goal,.24,1.15))
    # The normal underscaling compensates the inverse squared tangent scale in
    # the second form. Both actual normals and all partners are still measured.
    target=[*scales,normal];width=config['spectral_widths'][visit%len(config['spectral_widths'])]
    r=config['terminal_time_width'] if t==1. else min(config['joint_time_widths'][visit%len(config['joint_time_widths'])],.92*t,.92*(1.-t))
    result=[]
    for axis,factor in enumerate(target):
        amp=float((1.-factor)/length2)
        if abs(amp)<1.e-10:continue
        result.append(dict(source_label=list(label),source_kind=kind,source_net=int(net),phase=t,time_radius=float(r),
                   center=Y[i,0].tolist(),axes=frame[[(axis+1)%3,(axis+2)%3,axis]].tolist(),
                   lateral=width[:2],normal_scale=float(width[3] if axis==2 else width[2]),amplitude=amp,
                   coordinate_axis=axis,attained_eigenvalues=E.tolist(),local_curvature_radius_product=k,
                   intended_center_scales=list(map(float,target))))
    return result


def apply_maps(mesh,t,base,specs):
    Y,M=base
    for spec in specs:
        value=spec['amplitude']*temporal(t,spec)
        if value==0.:continue
        dY,dM=changed_table(mesh,Y,M,spec)
        Y=Y+value*dY;M=[a+value*b for a,b in zip(M,dM,strict=True)]
    return Y,M
