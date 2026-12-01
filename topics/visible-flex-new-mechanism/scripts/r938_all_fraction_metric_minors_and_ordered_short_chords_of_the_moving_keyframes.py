"""Time-cell Gram bounds on whole finite material nets, with exact rational checks on the recorded danger labels."""
from fractions import Fraction
import numpy as np
from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import (
    curvature_line,ball_line,sign_table,affine,cross,dot,times,minus,factor)
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bound_interval,parameter

def physical_jets(mesh,alpha,controls):
    weight=parameter(alpha)
    return (1-weight)*mesh.f+weight*mesh.rotated+mesh.b@controls

def cell_read(mesh,x0,x1,depth=4):
    a=mesh.W@x0[:,1:3];b=mesh.W@x1[:,1:3]
    lin,upper,s=bound_interval(a,b)
    w0=np.cross(a[:,0],a[:,1]);w2=np.cross(b[:,0],b[:,1])
    w1=(np.cross(a[:,0],b[:,1])+np.cross(b[:,0],a[:,1]))/2.
    stack=[(w0,w1,w2,0.,1.,0)]
    amin=np.full(len(a),np.inf);where=np.zeros(len(a))
    while stack:
        c0,c1,c2,lo,hi,level=stack.pop()
        left=(c0+c1)/2.;right=(c1+c2)/2.;mid=(left+right)/2.
        if level<depth:
            center=(lo+hi)/2
            stack.append((mid,right,c2,center,hi,level+1))
            stack.append((c0,left,mid,lo,center,level+1))
            continue
        denom=np.linalg.norm(mid,axis=1)
        n=np.divide(mid,denom[:,None],where=denom[:,None]>0,out=np.zeros_like(mid))
        lower=np.maximum(0.,np.minimum.reduce([np.einsum('ij,ij->i',n,v) for v in (c0,c1,c2)]))
        changed=lower<amin;amin=np.minimum(amin,lower);where[changed]=(lo+hi)/2
    projection=np.divide(amin**2,upper,out=np.zeros_like(upper),where=upper>0)
    lower=np.maximum(projection,lin)
    i=int(np.argmin(lower));j=int(np.argmax(upper))
    return dict(all_fraction_upper_gram=float(upper[j]),upper_label=mesh.label(j),
        all_fraction_lower_gram=float(lower[i]),lower_label=mesh.label(i),minimum_area_projection=float(amin.min()),
        suggested_fraction=float(where[i] if projection[i]>=lin[i] else s[i]),material_labels=int(len(a)),
        arithmetic='floating Bernstein control hull on every labelled point; no spatial interpolation bound')

def exact(x):
    return np.asarray([Fraction.from_float(float(y)) for y in np.asarray(x).ravel()],dtype=object).reshape(np.shape(x))

def directed_marks(mesh,i,x0,x1,c0,c1,entries,tau,depth):
    """Each coefficient uses exact differences of the two stored binary endpoints."""
    index={tuple(v):j for j,v in enumerate(mesh.labels)};records=[]
    seen=set()
    def append(kind,iden,polys,meaning):
        if (kind,iden) in seen:return
        seen.add((kind,iden))
        records.append(dict(kind=kind,labels=[mesh.label(j) for j in iden],meaning=meaning,
            intervals=sign_table(polys,0,1,depth)))
    fraction=Fraction(str(tau))
    for r in entries:
        j=index[tuple(r['curvature'][1])]
        a=exact(x0[j]);delta=exact(x1[j])-a
        append('curvature',(j,),curvature_line(a,delta,1/fraction),'exact line of the two binary spatial jets')
        p=index[tuple(r['balls'][1])];q=index[tuple(r['balls'][2])]
        for f,z in ((p,q),(q,p)):
            if ('ordered_ball',(f,z)) in seen:continue
            a=exact(x0[f]);d=exact(x1[f])-a
            if (f,z) in mesh.short.index:
                edge,branch=mesh.short.index[f,z]
                tab=mesh.short.tables[-1]
                w0=parameter(mesh.nodes[i]);w1=parameter(mesh.nodes[i+1])
                t0=(1-w0)*tab.start+w0*tab.end+tab.B@c0[:-6]
                t1=(1-w1)*tab.start+w1*tab.end+tab.B@c1[:-6]
                a0=exact(t0[edge,0]);a1=exact(t1[edge,0]);v=affine(a0,a1-a0)
                b0=exact(t0[edge,branch]);b1=exact(t1[edge,branch]);h=affine(b0,b1-b0)
                w=cross(affine(a[1],d[1]),affine(a[2],d[2]));area=dot(w,w);rr=dot(v,v);normal=dot(w,h)
                polys=dict(area_squared=area,chord_squared=rr,
                    both_signed_ball_tests=minus(times(times(rr,rr),area),factor(4*fraction**2,times(normal,normal))))
                meaning='exact polynomial of the binary eight-node-per-panel integrated data; quadrature transfer unresolved'
            else:
                y=exact(x0[z,0]);dy=exact(x1[z,0])-y
                polys=ball_line(a,d,y,dy,fraction,1)
                meaning='exact polynomial on the two binary endpoint positions and source jets'
            append('ordered_ball',(f,z),polys,meaning)
    return records
