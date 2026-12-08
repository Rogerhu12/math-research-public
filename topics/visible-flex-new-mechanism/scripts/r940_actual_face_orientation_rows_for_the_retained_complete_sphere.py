"""Actual physical and spherical face orientation rows for the current sphere.

These rows help propose a direction. They never replace the complete actual
mesh gate or certify a continuous immersion/reach. All face indices refer to
the unchanged material triangulation retained in the complete parent.
"""
import numpy as np
from scipy import sparse

def dot(a,b):
    return np.sum(a*b,axis=-1)

def vertex_normal(F,sign):
    tangent=np.asarray(F[:,1:3],dtype=np.longdouble)
    cross=np.cross(tangent[:,0],tangent[:,1])
    length=np.sqrt(dot(cross,cross))
    if np.any(length<=0):
        raise ArithmeticError("A true material tangent frame collapsed")
    return np.asarray(sign,dtype=np.longdouble)[:,None]*cross/length[:,None]

def normal_jvp(F,sign,dF):
    tangent=np.asarray(F[:,1:3],dtype=np.longdouble)
    delta=np.asarray(dF[:,1:3],dtype=np.longdouble)
    cross=np.cross(tangent[:,0],tangent[:,1])
    length=np.sqrt(dot(cross,cross))
    unit=cross/length[:,None]
    dcross=np.cross(delta[:,0],tangent[:,1])+np.cross(tangent[:,0],delta[:,1])
    return np.asarray(sign,dtype=np.longdouble)[:,None]*(dcross-unit*dot(unit,dcross)[:,None])/length[:,None]

def physical_orientation(F,N,faces):
    X=np.asarray(F[:,0],dtype=np.longdouble)
    n=np.asarray(N,dtype=np.longdouble)
    a,b,c=(faces[:,i] for i in range(3))
    return dot(np.cross(X[b]-X[a],X[c]-X[a]),n[faces].sum(axis=1))

def chart_orientation(Q,faces,qsign):
    # det(q0,q1,q2) = det(q0,q1-q0,q2-q0); use the short edges.
    q=np.asarray(Q[:,0],dtype=np.longdouble)
    a,b,c=(faces[:,i] for i in range(3))
    return np.longdouble(qsign)*dot(q[a],np.cross(q[b]-q[a],q[c]-q[a]))

def physical_orientation_jvp(F,N,dF,dN,faces):
    X=np.asarray(F[:,0],dtype=np.longdouble)
    dX=np.asarray(dF[:,0],dtype=np.longdouble)
    a,b,c=(faces[:,i] for i in range(3))
    e1,e2=X[b]-X[a],X[c]-X[a]
    de1,de2=dX[b]-dX[a],dX[c]-dX[a]
    n=np.asarray(N,dtype=np.longdouble)[faces].sum(axis=1)
    dn=np.asarray(dN,dtype=np.longdouble)[faces].sum(axis=1)
    return dot(np.cross(de1,e2)+np.cross(e1,de2),n)+dot(np.cross(e1,e2),dn)

def chart_orientation_jvp(Q,dQ,faces,qsign):
    q=np.asarray(Q[:,0],dtype=np.longdouble)
    dq=np.asarray(dQ[:,0],dtype=np.longdouble)
    a,b,c=(faces[:,i] for i in range(3))
    e1,e2=q[b]-q[a],q[c]-q[a]
    de1,de2=dq[b]-dq[a],dq[c]-dq[a]
    return np.longdouble(qsign)*(dot(dq[a],np.cross(e1,e2))+
        dot(q[a],np.cross(de1,e2)+np.cross(e1,de2)))

def complete_values(M,full):
    F,geo=full["F"],full["geometry"]
    return (physical_orientation(F,geo.N,M.faces),
            chart_orientation(full["metric"].Q,M.faces,M.qsign))

def retain_faces(M,ids):
    old=np.asarray(getattr(M,"retained_orientation_faces",np.zeros(0,int)),dtype=np.int64)
    new=np.setdiff1d(np.asarray(ids,dtype=np.int64),old)
    M.retained_orientation_faces=np.unique(np.r_[old,new]).astype(np.int64)
    return new

def select_current_faces(M,full,cfg):
    p,q=complete_values(M,full)
    if np.any(p<=0) or np.any(q<=0):
        raise ArithmeticError("The accepted parent has a nonpositive true face")
    faces=M.faces
    movable=np.flatnonzero(np.any(~M.hard[faces],axis=1))
    chosen=[]
    count=min(int(cfg["mesh_orientation_seed_faces_per_field"]),len(movable))
    for X,value in ((full["F"][:,0],p),(full["metric"].Q[:,0],q)):
        e1=X[faces[:,1]]-X[faces[:,0]]
        e2=X[faces[:,2]]-X[faces[:,0]]
        scale=np.maximum.reduce([dot(e1,e1),dot(e2,e2),dot(e2-e1,e2-e1)])
        quality=np.asarray(value/np.maximum(scale,1e-300),float)
        chosen.extend(movable[np.argsort(quality[movable])[:count]].tolist())
    retain_faces(M,chosen)
    return p,q

class FaceRows:
    def __init__(self,M,z,full,cfg,View,Metric):
        self.model=M;self.z=np.asarray(z);self.cfg=cfg
        p,q=select_current_faces(M,full,cfg)
        self.face_ids=np.asarray(M.retained_orientation_faces,dtype=np.int64)
        self.vertex_ids=np.unique(M.faces[self.face_ids].ravel())
        self.faces=np.searchsorted(self.vertex_ids,M.faces[self.face_ids])
        self.view=View(M,self.vertex_ids,self.vertex_ids)
        self.F,self.Y,self.a,_,_=self.view.fields(z)
        self.metric=Metric(self.F,self.Y,M.radial,self.a)
        self.sign=np.asarray(full["geometry"].sign[self.vertex_ids])
        self.N=vertex_normal(self.F,self.sign)
        self.pbase=physical_orientation(self.F,self.N,self.faces)
        self.qbase=chart_orientation(self.metric.Q,self.faces,M.qsign)
        if np.any(self.pbase<=0) or np.any(self.qbase<=0):
            raise ArithmeticError("A selected current face lost its orientation")
        # These are current-parent normalizers, held fixed throughout the cone.
        self.base=np.ones(2*len(self.face_ids))
        self.floor=float(cfg["mesh_orientation_linear_retained_fraction"])
    def derivative(self,dz):
        dF,dY,da,_,_=self.view.variation(dz,self.z)
        dN=normal_jvp(self.F,self.sign,dF)
        dQ=self.metric.coordinate_jvp(dY,da)
        p=physical_orientation_jvp(self.F,self.N,dF,dN,self.faces)/self.pbase
        q=chart_orientation_jvp(self.metric.Q,dQ,self.faces,self.model.qsign)/self.qbase
        return np.asarray(np.r_[p,q],dtype=float)
    def audit(self,probe):
        target=self.derivative(probe)
        dF,dY,da,_,_=self.view.variation(probe,self.z)
        fd=[]
        for h in (2e-3,5e-4,1.25e-4):
            values=[]
            for sign in (1.,-1.):
                fp=np.asarray(self.F,np.longdouble)+np.longdouble(sign*h)*np.asarray(dF,np.longdouble)
                np_=vertex_normal(fp,self.sign)
                # The physical field is exactly affine. The actual spherical
                # normalization and modulus are evaluated on both true sides.
                yp=self.Y+sign*h*dY;ap=self.a+sign*h*da
                mp=type(self.metric)(np.asarray(fp,float),yp,self.model.radial,ap)
                values.append(np.asarray(np.r_[
                    physical_orientation(fp,np_,self.faces)/self.pbase,
                    chart_orientation(mp.Q,self.faces,self.model.qsign)/self.qbase],float))
            diff=(values[0]-values[1])/(2*h)
            fd.append(dict(step=h,relative_error=float(np.linalg.norm(diff-target)/
                max(1.,np.linalg.norm(target)))))
        if min(x["relative_error"] for x in fd)>3e-5:
            raise ArithmeticError(("True finite face-orientation JVP failed",fd))
        return dict(material_faces=len(self.face_ids),material_vertices=len(self.vertex_ids),
            centered_true_parameter_derivatives=fd,
            original_complete_nonlinear_mesh_gate_unchanged=True,
            continuous_geometry_certificate=False)

def exchange_direction_faces(M,full,direction,cfg,actual_variation=None):
    p,q=complete_values(M,full)
    dF,dY,da,_=M.variation(direction,full["parameters"]) if actual_variation is None else actual_variation
    dN=normal_jvp(full["F"],full["geometry"].sign,dF)
    dQ=full["metric"].coordinate_jvp(dY,da)
    dp=physical_orientation_jvp(full["F"],full["geometry"].N,dF,dN,M.faces)
    dq=chart_orientation_jvp(full["metric"].Q,dQ,M.faces,M.qsign)
    floor=float(cfg["mesh_orientation_linear_retained_fraction"])
    scores=np.asarray(np.maximum(floor-1-dp/p,floor-1-dq/q),float)
    old=np.asarray(getattr(M,"retained_orientation_faces",np.zeros(0,int)),int)
    missing=np.setdiff1d(np.flatnonzero(scores>cfg["full_linear_exchange_tolerance"]),old)
    count=min(len(missing),int(cfg["mesh_orientation_exchange_faces"]))
    new=retain_faces(M,missing[np.argsort(scores[missing])[-count:]] if count else [])
    return dict(new_face_orientation_constraints=len(new),
        retained_face_orientation_constraints=len(M.retained_orientation_faces),
        maximum_full_linear_relative_face_violation=float(max(0.,scores.max())),
        worst_linear_relative_physical_face=float(np.min(1+dp/p)),
        worst_linear_relative_chart_face=float(np.min(1+dq/q)),
        finite_mesh_gate_still_required=True),new

def retain_actual_bad_faces(M,full,actual_spherical_areas=None):
    p,q=complete_values(M,full)
    X=full['F'][:,0];faces=M.faces
    cross=np.cross(X[faces[:,1]]-X[faces[:,0]],X[faces[:,2]]-X[faces[:,0]])
    original_p=np.einsum('ni,ni->n',cross,full['geometry'].N[faces].sum(axis=1))
    bad_mask=(p<=0)|(q<=0)|(original_p<=0)
    if actual_spherical_areas is not None:bad_mask|=np.asarray(actual_spherical_areas)<=0
    bad=np.flatnonzero(bad_mask)
    new=retain_faces(M,bad)
    return dict(actual_nonpositive_physical_faces=int(np.sum(p<=0)),
        actual_nonpositive_chart_triple_products=int(np.sum(q<=0)),
        newly_retained_bad_faces=int(len(new)),
        retained_face_count=int(len(M.retained_orientation_faces))),bad
