"""Material secant comparisons across full helical Cartesian time cells."""
import numpy as np
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import L,R,theta
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter

def setup(mesh,tau,relative_reference_error):
    # Each original angular net has its own material labels. Use every mark on
    # its actual transverse rings, plus the material labels of its retained side.
    rows=np.unique(np.concatenate(mesh.ringrows)).astype(int)
    ids=mesh.side[rows]
    n=len(ids)
    u,y,h=mesh.material[ids,0].T
    ang=np.arctan2(h,y)
    a=theta(u)[0]
    height=u+L/2-R*a
    end=L-np.pi*R
    phase=R*(ang+2.4*a)
    i,j=np.triu_indices(n,1)
    delta=(phase[j]-phase[i]+np.pi*R)%(2*np.pi*R)-np.pi*R
    intrinsic=np.minimum.reduce((np.hypot(height[i]-height[j],delta),
                   height[i]+height[j],2*end-height[i]-height[j]))
    scale=max(0.,1.-float(relative_reference_error))*np.sqrt(1.-1/50000.)
    bound=2*tau*np.sin(np.minimum(np.pi/2,scale*np.maximum(intrinsic,0.)/(2*tau)))
    select=bound>.035
    return dict(ids=ids,i=i[select],j=j[select],lower=bound[select],
        anchor=mesh.f[ids,0],shift=mesh.rotated[ids,0]-mesh.f[ids,0],basis=mesh.b[ids,0,:-6],
        represented_reference='analytic side with the measured speed transfer for the specified C1-sewn polynomial companion; the native position and its displayed jets are separate approximations')

def positions(pack,t,q):
    if np.any(q[-6:]):raise ValueError('the actual Cartesian path requires zero angular slots')
    return pack['anchor']+parameter(float(t))*pack['shift']+pack['basis']@q[:-6]

def profiles(pack,first,last):
    i=pack['i'];j=pack['j'];a=first[j]-first[i];c=last[j]-last[i];d=c-a
    sq=np.einsum('nd,nd->n',d,d)
    f=np.divide(-np.einsum('nd,nd->n',a,d),sq,out=np.zeros_like(sq),where=sq>0)
    f=np.clip(f,0.,1.);v=a+f[:,None]*d
    lengths=np.linalg.norm(v,axis=1)
    deficit=(pack['lower']-lengths)/pack['lower']
    return a,c,f,v,lengths,deficit

def brief(mesh,pack,first,last):
    a,c,f,v,n,defects=profiles(pack,first,last)
    k=int(np.argmax(defects));i,j=pack['i'][k],pack['j'][k]
    return dict(relative_deficit=float(defects[k]),minimum_length=float(n[k]),lower=float(pack['lower'][k]),
        affine_fraction=float(f[k]),material=[mesh.label(pack['ids'][p]) for p in (i,j)],
        compared_pairs=len(n),positive_deficit_count=int(np.count_nonzero(defects>0)))

def cuts(pack,first,last,j,active):
    a,c,fr,v,n,defects=profiles(pack,first,last);i0=pack['i'];j0=pack['j']
    chosen=np.argsort(-defects)[:14];rows=[]
    for k in chosen:
        if defects[k]<-.06:continue
        direction=v[k]
        if n[k]<1.e-10:
            direction=a[k] if np.linalg.norm(a[k])>=np.linalg.norm(c[k]) else c[k]
            if np.linalg.norm(direction)<1.e-10:continue
        direction=direction/np.linalg.norm(direction)
        lo=pack['lower'][k]
        gradient=(pack['basis'][j0[k]]-pack['basis'][i0[k]])[:,None]*direction[None,:]/lo
        for node,d in ((j,a[k]),(j+1,c[k])):
            relative_gap=1.-d@direction/lo
            if node in active and relative_gap>-.02:
                rows.append((node,gradient,max(0.,float(relative_gap)),1.5))
    return rows
