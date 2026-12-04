"""Join two archived open physical collars to one material surface through shared tangent-plane coordinates."""
import math
import numpy as np
from scipy.interpolate import BSpline
import r938_resolve_the_true_wide_canal_collar_and_optimize_both_full_material_coordinates_on_its_physical_image as paid

TRACES=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def wave(co,u,j):
    k=np.arange(co.shape[-2])
    phase=np.exp(1j*u[:,None]*k)*(1j*k)**j
    return np.einsum('nm,nmd->nd',phase,co).real

def bezier(t,co):
    deg=co.shape[1]-1
    weights=np.stack([math.comb(deg,k)*t**k*(1-t)**(deg-k) for k in range(deg+1)],axis=1)
    return np.einsum('ni,nimc->nmc',weights,co)

class Collar:
    def __init__(self,arc,nodes,rate,offset,side):
        self.arc=np.asarray(arc);self.rate=rate;self.offset=offset;self.side=side
        h=np.diff(self.arc)[:,None,None]
        p,v,a=nodes[:-1].transpose(1,0,2,3);q,w,b=nodes[1:].transpose(1,0,2,3)
        if np.any(h<=0):raise ValueError('Source radial stations must be strictly ordered')
        s=4*(w-v)/h-a-b;m=20*((q-p)/h-v)/h-4*a-b
        acc=np.stack([a,m-2*s,3*s-m,b],axis=1)
        vel=np.concatenate((v[:,None],v[:,None]+np.cumsum(h[:,None]*acc/4,axis=1)),axis=1)
        pos=np.concatenate((p[:,None],p[:,None]+np.cumsum(h[:,None]*vel/5,axis=1)),axis=1)
        self.controls=(pos,vel,acc)
    def coefficients(self,x):
        s=self.offset+self.rate*(x-self.side)
        if np.min(s)<self.arc[0]-1e-12 or np.max(s)>self.arc[-1]+1e-12:raise ValueError('A plane foot left its archived donor')
        i=np.clip(np.searchsorted(self.arc,s,side='right')-1,0,len(self.arc)-2)
        t=(s-self.arc[i])/(self.arc[i+1]-self.arc[i])
        return [bezier(t,c[i])*self.rate**j for j,c in enumerate(self.controls)]
    def __call__(self,x,u):
        chunks=[]
        for a in range(0,len(x),48):
            m=slice(a,a+48);c=self.coefficients(x[m])
            chunks.append(np.stack([wave(c[i],u[m],j) for i,j in TRACES]))
        return np.concatenate(chunks,axis=1)
    def plane(self,u):
        x=np.full(len(u),self.side,dtype=float);c=self.coefficients(x[:1])
        def series(i,start):
            a=np.broadcast_to(c[i],(len(u),)+c[i].shape[1:])
            return [wave(a,u,j) for j in range(start,start+3)]
        e=normalise(series(0,1));t=series(1,0)
        n=normalise(cross_series(e,t));conormal=cross_series(n,e)
        return [np.stack((a,b),axis=1) for a,b in zip(e,conormal)]

def cross_series(a,b):
    cross=np.cross
    return [cross(a[0],b[0]),cross(a[1],b[0])+cross(a[0],b[1]),
        cross(a[2],b[0])+2*cross(a[1],b[1])+cross(a[0],b[2])]

def normalise(v):
    dot=lambda a,b:np.sum(a*b,axis=1,keepdims=True)
    length=np.sqrt(dot(v[0],v[0]));d=dot(v[0],v[1])/length
    dd=(dot(v[1],v[1])+dot(v[0],v[2])-d*d)/length
    n=v[0]/length;dn=(v[1]-d*n)/length
    return [n,dn,(v[2]-dd*n-2*d*dn)/length]

def restore(o,ends,c,h):
    S=paid.S;J=paid.first
    r=o['auxiliary_radius'];length=o['material_length']
    base=type('Base',(),dict(r=r,rims=[S.Rim(z,r,o['boundary_angles']) for z in ends]))()
    rings=[paid.circles.Circle(z,r,o['circle_nodes'],o['stationary_grid']) for z in ends]
    world=paid.crown.Crown(base,ends,rings,dict(o,canal_core_fraction=float(c['core'])),
        dict(cross_width=.14,same_width=.0015,section_width=o['section_width']))
    def periodic(knots,v):
        return [BSpline(knots,row,5,extrapolate='periodic') for row in v]
    first=object.__new__(J.Registered);first.world=world;first.r=r;first.L=length;first.rims=J.IDENT
    first.speed=periodic(c['first_knots'],c['first_speed']);first.twist=periodic(c['first_knots'],c['first_twist']);first.angle_width=float(c['first_width'])
    second=object.__new__(paid.second.SecondCoordinates);second.world=first;second.r=r;second.rims=J.IDENT;second.L=length
    second.radial=periodic(c['second_knots'],c['second_speed']);second.angular=periodic(c['second_knots'],c['second_twist']);second.width=c['second_width']
    def coordinate(key,angular):
        f=paid.H.Coordinate(h['spline_knots'][6:-6],h['angular_modes' if angular else 'radial_modes'],angular)
        f.c=h[key];return f
    old=paid.H.Map(second,coordinate('radius',False),coordinate('angle',True))
    return old

def mix(a,b,c,dc,ddc):
    delta=b-a
    f=a+delta*c[None,:,None]
    f[1]+=dc[:,None]*delta[0]
    f[3]+=2*dc[:,None]*delta[1]+ddc[:,None]*delta[0]
    f[4]+=dc[:,None]*delta[2]
    return f

def apply(p,v):
    return np.einsum('nki,ni->nk',p,v)

def plane_foot(fun,frame,target,x,u,lo,hi,report):
    p,du,ddu=frame
    a=x.copy();v=u.copy()
    for j in range(12):
        f=fun(a,v);d=f[0]-target[0];res=apply(p,d)
        err=np.linalg.norm(res,axis=1)
        if float(max(err))<2.5e-13:break
        jac=np.stack((apply(p,f[1]),apply(p,f[2])),axis=-1)
        step=np.linalg.solve(jac,res[:,:,None])[:,:,0]
        # A fraction-to-boundary step keeps the root iterate inside this signed collar.
        da=step[:,0];room=np.where(da>0,a-lo,hi-a)
        frac=np.minimum(1.,.9*np.maximum(room,0.)/np.maximum(abs(da),1e-30))
        frac=np.minimum(frac,.04/np.maximum(abs(step[:,1]),1e-30))
        a-=frac*da;v-=frac*step[:,1]
    else:
        f=fun(a,v);d=f[0]-target[0];err=np.linalg.norm(apply(p,d),axis=1)
    mx=float(max(err));report['max_plane_residual']=max(report['max_plane_residual'],mx)
    if mx>4e-10:raise ValueError('Plane foot residual '+str(mx))
    jac=np.stack((apply(p,f[1]),apply(p,f[2])),axis=-1)
    det=np.linalg.det(jac);report['minimum_plane_orientation']=min(report['minimum_plane_orientation'],float(min(-det)))
    # Rows are e, conormal and columns are radial, angular, so the determinant is negative.
    if np.any(det>=-1e-12):raise ValueError('The chosen local graph reversed its tangent-plane orientation')
    dx=np.stack((apply(p,target[1]),apply(p,target[2])-apply(du,d)),axis=-1)
    g=np.linalg.solve(jac,dx)
    grad=np.einsum('nai,ank->ink',g,f[1:3])
    ans=[f[0],*grad]
    for i,j,l in ((0,0,3),(0,1,4),(1,1,5)):
        s0,s1=g[:,:,i].T;t0,t1=g[:,:,j].T
        h=s0[:,None]*t0[:,None]*f[3]+(s0*t1+s1*t0)[:,None]*f[4]+s1[:,None]*t1[:,None]*f[5]
        rhs=apply(p,target[l]-h)
        if i:rhs-=apply(du,grad[j]-target[1+j])
        if j:rhs-=apply(du,grad[i]-target[1+i])
        if i and j:rhs-=apply(ddu,d)
        q=np.linalg.solve(jac,rhs[:,:,None])[:,:,0]
        ans.append(h+q[:,0,None]*f[1]+q[:,1,None]*f[2])
    report['maximum_foot_motion']=max(report['maximum_foot_motion'],float(max(abs(a-x))),float(max(abs(v-u))))
    return np.stack(ans)

class OpenRims:
    def __init__(self,parent,hard,L,width,flat):
        self.parent=parent;self.hard=hard;self.L=L;self.width=width/L;self.flat=flat
        self.report=dict(max_plane_residual=0.,minimum_plane_orientation=1e6,maximum_foot_motion=0.)
    def evaluate(self,x,u,old=None):
        oldfun=lambda a,b:self.parent.geometry(a,b)[2]
        out=np.empty((6,len(x),3))
        far=np.minimum(x,1-x)>=self.width
        if np.any(far):
            out[:,far]=old[:,far] if old is not None else oldfun(x[far],u[far])
        for side,hard in enumerate(self.hard):
            d=(x if side==0 else 1-x)/self.width
            core=d<=self.flat
            if np.any(core):out[:,core]=hard(x[core],u[core])
            trans=(d>self.flat)&(d<1)&(~far)
            for group in np.array_split(np.flatnonzero(trans),max(1,int(np.ceil(sum(trans)/64)))):
                if not len(group):continue
                a=x[group];b=u[group];z=(d[group]-self.flat)/(1-self.flat)
                dz=(1-2*side)/(self.width*(1-self.flat))
                w=z**3*(10-15*z+6*z*z);dw=30*z*z*(1-z)**2*dz;ddw=60*z*(1-z)*(1-2*z)*dz**2
                h0=hard(a,b);p0=old[:,group] if old is not None else oldfun(a,b)
                target=mix(h0,p0,w,dw,ddw);frame=hard.plane(b)
                extended=self.width*1.24
                lo,hi=(0.,extended) if side==0 else (1-extended,1.)
                hs=plane_foot(hard,frame,target,a,b,lo,hi,self.report)
                ps=plane_foot(oldfun,frame,target,a,b,lo,hi,self.report)
                out[:,group]=mix(hs,ps,w,dw,ddw)
        return out
