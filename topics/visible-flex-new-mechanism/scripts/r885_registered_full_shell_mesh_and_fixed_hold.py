"""Registered displays and exact static material labels of the mirrored capped shell."""
import numpy as np
from scipy.spatial import Delaunay
from r885_true_parallel_cap_world_and_polar_registration import HALF,RIM,TOP,static_points,static_height
from r885_whole_closed_shell_and_budget_rows import rot


def disk(phi,sign):
    xy=np.array([RIM*np.cos(phi),RIM*np.sin(phi)]).T.tolist()
    n=len(phi)
    for frac in (.2,.5,.8):
        xy.extend(np.array([RIM*frac*np.cos(phi),RIM*frac*np.sin(phi)]).T.tolist())
    marks=((.010,0),(-.007,.008),(-.007,-.008)) if sign==1 else ((0.,0.),)
    angles=np.linspace(0,2*np.pi,12,endpoint=False)
    for a,b in marks:
        xy.append([a,b])
        for r in (.00075,.0015,.00225,.003):
            xy.extend(np.array([a+r*np.cos(angles),b+r*np.sin(angles)]).T.tolist())
    xy=np.asarray(xy);tri=Delaunay(xy).simplices
    delta=xy[tri[:,1:]]-xy[tri[:,:1]]
    cross=delta[:,0,0]*delta[:,1,1]-delta[:,0,1]*delta[:,1,0]
    if np.any(cross==0):raise ArithmeticError("degenerate fixed disk triangle")
    tri=np.where((sign*cross>0)[:,None],tri,tri[:,[0,2,1]])
    return static_points(xy[:,0],xy[:,1],sign),tri,static_height(xy[:,0],xy[:,1],sign)


def surface(rows,phi,alpha):
    upper=[rot(z[0],alpha) for z in rows]
    lower=[p*np.array([1.,1.,-1.]) for p in reversed(upper)]
    middle=upper[0].copy();middle[:,2]=0.
    rings=lower+[middle]+upper
    n=len(phi);nr=len(rings)
    points=list(np.concatenate(rings));faces=[]
    for r in range(nr-1):
        for j in range(n):
            a=r*n+j;b=r*n+(j+1)%n
            faces.extend(((a,b,b+n),(a,b+n,a+n)))
    held=[];worst=0.;offsets=[0.]*len(points)
    for sign,r in ((-1,0),(1,nr-1)):
        P,tri,dh=disk(phi,sign)
        worst=max(worst,float(np.max(abs(rings[r]-P[:n]))))
        index=np.r_[np.arange(r*n,(r+1)*n),np.arange(len(points),len(points)+len(P)-n)]
        points.extend(P[n:]);faces.extend(index[tri]);offsets.extend(dh[n:])
        held.extend(index)
    F=np.asarray(faces,dtype=np.int32);P=np.array(points)
    ed=np.vstack((F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]))
    un,c=np.unique(np.sort(ed,axis=1),axis=0,return_counts=True)
    if np.any(c!=2) or len(P)-len(un)+len(F)!=2:raise ArithmeticError("mesh combinatorics")
    if worst>1e-10:raise ValueError("hard circle missed the stationary material coordinates")
    return dict(P=P,F=F,hold=np.array(held,dtype=np.int32),marked_height_offset=np.array(offsets),cap_rim_error=np.array(worst))


def ply(record):
    p=np.column_stack((record["P"],record["marked_height_offset"])).astype("<f8")
    f=np.asarray(record["F"],dtype="<i4")
    head=("ply\nformat binary_little_endian 1.0\nelement vertex %d\nproperty double x\n"
          "property double y\nproperty double z\nproperty double marked_height_offset\nelement face %d\n"
          "property list uchar int vertex_indices\nend_header\n"%(len(p),len(f))).encode("ascii")
    data=np.empty(len(f),dtype=[("n","u1"),("j","<i4",(3,))]);data["n"]=3;data["j"]=f
    raw=head+p.tobytes()+data.tobytes()
    if len(raw)>=5_000_000:raise ValueError("display budget")
    return raw
