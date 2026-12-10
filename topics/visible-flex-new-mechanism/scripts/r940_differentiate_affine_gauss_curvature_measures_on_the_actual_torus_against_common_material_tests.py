"""Curvature measure of an oriented torus under an actual positive affine deformation."""
import numpy as np

WAVES=np.array([[1,0],[0,1],[1,-1],[1,1],[2,0],[0,2],[2,-1],[1,2]],int)


def source(Y,q,radius):
    cross=np.cross(Y[:,1],Y[:,2])
    area=np.linalg.norm(cross,axis=1)
    if np.min(area)<=0:raise ArithmeticError('singular physical tangent frame in the Gaussian measure')
    n=cross/area[:,None]
    b=np.einsum('pij,pj->pi',Y[:,3:],n)
    density=(b[:,0]*b[:,2]-b[:,1]**2)/area
    phase=2*np.pi*q@WAVES.T
    tests=np.column_stack((np.ones(len(q)),density>0,np.cos(phase),np.sin(phase)))
    return n,tests*(density/(4*np.pi*len(q)))[:,None],radius**2*density/area,area


def values(data,P,mats=None):
    n,test,scaled_K,area=data
    inv=np.linalg.inv(P);v=n@inv;d=(n*v).sum(axis=1)
    if np.any(d<=0) or np.linalg.det(P)<=0:raise ArithmeticError('nonpositive physical affine factor')
    w=1/(np.sqrt(np.linalg.det(P))*d**1.5)
    new_area=area*np.sqrt(np.linalg.det(P)*d);weight=new_area/new_area.sum()
    x=scaled_K/(np.linalg.det(P)*d*d)
    powers=np.column_stack((x*x,x*x*x))
    moments=weight@powers;raw=np.r_[w@test,moments]
    if mats is None:return raw
    tr=np.einsum('ij,kji->k',inv,mats)[None,:]
    a=np.einsum('pi,kij,pj->pk',v,mats,v)/d[:,None]
    J=test.T@(w[:,None]*(-.5*tr+1.5*a))
    area_load=.5*(tr-a);curvature_load=-tr+2*a
    dm=(powers-moments).T@(weight[:,None]*area_load)
    dm+=np.array([[2.],[3.]])*(powers.T@(weight[:,None]*curvature_load))
    return raw,np.vstack((J,dm))


def audit(Y,q,mats,radius):
    # Compare the same six spatial derivatives after a genuine non-diagonal physical world map.
    E=np.array([[.13,.03,-.07],[.03,-.04,.05],[-.07,.05,.09]])
    P=np.eye(3)+E
    eig,V=np.linalg.eigh(P);A=(V*np.sqrt(eig))@V.T
    d=source(Y,q,radius);lhs,J=values(d,P,mats)
    rhs=values(source(Y@A,q,radius),np.eye(3))
    err=float(abs(lhs-rhs).max())
    eps=2**-17;D=[]
    for B in mats:D.append((values(d,P+eps*B)-values(d,P-eps*B))/(2*eps))
    fd=float(abs(np.stack(D,axis=-1)-J).max())
    dilation=values(d,P*1.5)
    scalar=float(np.max(abs(dilation[:-2]-lhs[:-2])))
    scalar=max(scalar,float(np.max(abs(dilation[-2:]*np.array([1.5**2,1.5**3])-lhs[-2:]))))
    if err>5e-10 or fd>3e-7 or scalar>5e-11:raise ArithmeticError(('physical Gaussian area and derivative audit',err,fd,scalar))
    return [err,fd,scalar]


def spans(B,times,q,clock,ticks,gains,ids,matrix,curve):
    radius=float(B.cap)/10;first=source(B.jets(0.,q),q,radius);a=curve(ticks,0.,clock)
    target=np.array([values(first,matrix(gains[i]*a)) for i in ids])
    maxima=np.zeros((len(ids),target.shape[-1]));active=np.zeros_like(maxima)
    worst=[0.,0.,0.,0.,0.,0.];largest_fraction=[0.,0.]
    initial_density=first[1][:,0]*(4*np.pi*len(q))
    for t in times:
        z=source(B.jets(t,q),q,radius);u=curve(ticks,t,clock)
        density=z[1][:,0]*(4*np.pi*len(q))
        opposite=initial_density*density<0
        strength=np.where(opposite,np.minimum(abs(initial_density),abs(density)),0.)
        p=int(strength.argmax());fraction=float(opposite.mean())
        if strength[p]>worst[0]:worst=[float(strength[p]),float(t),*map(float,q[p]),float(initial_density[p]),float(density[p])]
        if fraction>largest_fraction[0]:largest_fraction=[fraction,float(t)]
        v=np.abs(np.stack([values(z,matrix(gains[i]*u)) for i in ids])-target)
        active=np.where(v>maxima,t,active);maxima=np.maximum(maxima,v)
    return {'modes':WAVES.tolist(),'data_order':'total, positive, cosine(8), sine(8), all / (4 pi), then area-normalized moments (r^2 K)^2 and (r^2 K)^3','test_radius':radius,
            'opposite_sign_parent_samples':{'strongest_pair':worst,'largest_fraction':largest_fraction},
            'max_per_test':maxima.tolist(),'attaining_times':active.tolist(),'times':len(times),'material_sites':len(q)}
