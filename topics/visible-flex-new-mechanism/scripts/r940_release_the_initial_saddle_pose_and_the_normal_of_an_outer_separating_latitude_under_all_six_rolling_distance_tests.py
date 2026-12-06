"""Design an initial separating latitude against real hard caps, with a free initial saddle pose."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
import search

R=.465
D=.3
MODES=[(0,0,0,0,0),(.08,0,0,0,0),(-.08,0,0,0,0),(0,.08,0,0,0),(0,-.08,0,0,0),
       (.17,0,0,0,0),(-.17,0,0,0,0),(0,.17,0,0,0),(0,-.17,0,0,0),
       (0,0,0,.06,-.04),(0,0,0,-.06,-.04),(0,0,.08,0,-.07),(0,0,-.08,0,-.07),
       (.12,0,0,-.12,-.05),(-.12,0,0,.12,-.05),(0,.12,-.12,0,-.05),(0,-.12,.12,0,-.05),
       (0,0,0,0,-.11),(0,0,0,0,.08),(.24,0,0,-.18,-.10),(-.24,0,0,.18,-.10),
       (0,.24,-.18,0,-.10),(0,-.24,.18,0,-.10),(.0,0,.14,0,0),(0,0,-.14,0,0),(0,0,0,.14,0),(0,0,0,-.14,0),(0,0,.29,0,-.03),(0,0,-.29,0,-.03),(0,0,0,.29,-.03),(0,0,0,-.29,-.03)]
CONSTRAINTS=[(-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2)]
def physical(mode,p,u):
    a,b,dx,dy,dz=mode
    A=Rotation.from_rotvec([a,b,0]).as_matrix()
    X,N=search.cap(p,u,0)
    X=X.copy();X[:,2]-=search.H
    return X@A.T+np.array([dx,dy,search.H+dz]),N@A.T
def film(mode,p,u,t):
    # In the stationary lid frame the upper pole follows Rot(-t)d. The cap itself has its true
    # intrinsic phase u+t, followed by the fixed initial tilt and the extrinsic rotation about the lid.
    Rz=Rotation.from_rotvec([0,0,-t]).as_matrix()
    X,N=physical(mode,p,u+t)
    return X@Rz.T,N@Rz.T
def prices(mode,p,u,Y,M):
    chord=np.zeros((len(p),len(Y)));tangent=chord.copy()
    for t in np.linspace(0,np.pi/2,97):
        X,N=film(mode,p,u,t);d=X[:,None,:]-Y[None,:,:];L=search.norms(d);n=d/L[:,:,None]
        chord=np.maximum(chord,L)
        along=L+search.loss(np.sum(n*N[:,None,:],axis=2))+search.loss(np.sum(n*M[None,:,:],axis=2))
        vert=abs(d[:,:,2])+search.loss(N[:,2])[:,None]+search.loss(M[:,2])[None,:]
        tangent=np.maximum(tangent,np.maximum(vert,along))
    # For all listed poses |dot X|<=5, |ddot X|<=12, |X-Y|<=6, so |(|X-Y|²)''|<=194.
    safe=np.sqrt(chord**2+200*(np.pi/192)**2/8)+1e-5
    return safe,np.maximum(tangent,safe)
def pack(X,N):
    return [(np.linalg.norm((X+s*R*N)[:,:2],axis=1),(X+s*R*N)[:,2]) for s in (-1,0,1)]
def true_lid_limit(X,N):
    # Whole static exterior enclosed by upper annular and lower vertical half-spaces. This conservative
    # comparison covers every lower bearing and both sides of every actual rounded lip.
    vals=[]
    for s,t,k in CONSTRAINTS:
        C=X+s*R*N
        dh=np.maximum(0,search.HOLE-np.linalg.norm(C[:,:2],axis=1))
        top=np.hypot(dh,np.maximum(0,C[:,2]-t*R))
        bot=np.maximum(0,C[:,2]+2*search.RROLL+search.SIDE+t*R)
        vals.append(min(np.min(top),np.min(bot))-k*R)
    return float(min(vals))
def hard_diameter(X,N):
    # The inner normal centers of the stationary lid fit a horizontal disk Minkowski-summed with
    # [0,c ey]. Along each rounded arc the remaining radial increment is at most rs-r+ramp.
    C=X-R*N
    horiz=np.maximum(np.linalg.norm(C[:,:2],axis=1),np.hypot(C[:,0],C[:,1]-search.CENTER))
    horiz+=search.ELL+(search.RROLL-R)+search.TAU+1e-4
    zm=-2*(search.RROLL+search.TAU)-search.SIDE+R;zp=-R
    zz=np.maximum(abs(C[:,2]-zm),abs(C[:,2]-zp))
    return max(4.42,float(np.hypot(horiz,zz).max()+2*R))
def inspect(r,z,angle,balls,dh):
    # Separation from every point of the proposed circle is exact in its own angular coordinate.
    # A constant angle of the normal is a candidate field perpendicular to the curve tangent.
    z=np.atleast_1d(z)
    ca,sa=np.cos(angle),np.sin(angle)
    gap=np.full(len(z),np.inf)
    for s,t,k in CONSTRAINTS:
        H,Z=balls[t+1]
        val=(r+s*R*ca-H[None,:])**2+(z[:,None]+s*R*sa-Z[None,:])**2
        gap=np.minimum(gap,np.sqrt(val.min(axis=1))-k*R)
    rn=r-R*ca;zn=z-R*sa
    h,Z=balls[0]
    diam=np.maximum(2*(abs(rn)+R),np.sqrt(np.max((rn+h[None,:])**2+(zn[:,None]-Z[None,:])**2,axis=1))+2*R)
    return gap,np.maximum(diam,dh)
def material_vertical(X0,Y0):
    # Finite vertical-coordinate range. It is an observable diagnostic until the minimizing sphere of
    # row directions is given its own continuous bound. A fitted orthogonal pose is never a lower bound.
    ii=49+np.array([0,6,12,18]);initial=X0[ii];terminal=Y0[ii,2]
    g=search.RROLL;L=search.ELL+g
    d=np.linspace(-1,1,321);u=np.arange(144)*2*np.pi/144
    dz=np.repeat(d,len(u));s=np.sqrt(1-dz**2);az=np.tile(u,len(d))
    V=np.stack([s*np.cos(az),s*np.sin(az),dz],axis=1)
    f=terminal[:,None]-initial@V.T
    low=np.minimum(f.min(axis=0),-g*(1-dz)-L*s)
    high=np.maximum(f.max(axis=0),-g*(1-dz)+L*s)
    return float(.5*np.min(high-low))
def run_one(index,data,out):
    mode=MODES[index]
    p,u=search.upper_labels();X0,N0=physical(mode,p,u)
    Xt,Nt=film(mode,p,u,np.pi/2)
    # All-phase chord envelope for the original terminal upper orientation (including its middle phase).
    Y=data['lower']*1e-6;M=data['lower_normal']*1e-6;M/=np.linalg.norm(M,axis=1)[:,None]
    req,mu=prices(mode,p,u,Y,M)
    cg,ag=np.meshgrid(np.linspace(0,search.Q,12),np.arange(64)*np.pi/32,indexing='ij')
    X,N=physical(mode,cg.ravel(),ag.ravel());dd=hard_diameter(X,N)
    baseclear=true_lid_limit(X,N)
    P=np.r_[X,Y[::3]];nn=np.r_[N,M[::3]];balls=pack(P,nn)
    macro=material_vertical(X0,Xt)
    best=[];near=[];total=0
    heights=np.arange(.20,2.451,.05)
    for r in np.arange(1.84,2.321,.04):
        for angle in np.arange(-1.40,1.401,.14):
            gap,diam=inspect(r,heights,angle,balls,dd)
            for j in np.where((diam<4.65)&(gap>-.03))[0]:
                near.append((float(gap[j]),r,heights[j],angle,float(diam[j])))
            for j in np.where((diam<4.65)&(gap>.00005))[0]:
                best.append((float(gap[j]),r,heights[j],angle,float(diam[j])))
            total+=len(heights)
    # Every finalist is independently checked on a denser cap and the full true lower cloud.
    cg,ag=np.meshgrid(np.linspace(0,search.Q,32),np.arange(192)*np.pi/96,indexing='ij')
    X,N=physical(mode,cg.ravel(),ag.ravel());dh=hard_diameter(X,N);baseclear=true_lid_limit(X,N)
    balls=pack(np.r_[X,Y],np.r_[N,M]);circ=search.Circle(X0,Y,req,96)
    choose=[]
    if not best:best=sorted(near,reverse=True)[:12]
    # At most two normal choices for the same physical latitude before full path prices.
    unique={}
    for row in best:
        v,r,z,a,D=row
        key=(r,z)
        if key not in unique or row[0]>unique[key][0]:unique[key]=row
    for row in unique.values():
        g,r,z,a,dim=row
        actual,di=inspect(r,z,a,balls,dh)
        if di[0]>=4.65 or actual[0]<-.002:continue
        vals,_=circ.value(r,z)
        choose.append((float(vals.min()),float(actual[0]),r,z,a,float(di[0])))
    choose.sort(reverse=True);report=[]
    for val,gap,r,z,a,di in choose[:2]:
        cc=search.Circle(X0,Y,req,512)
        v,t=cc.value(r,z);i=int(np.argmin(v))
        cs=search.Circle(X0,Y,mu,512);vv,tt=cs.value(r,z);j=int(np.argmin(vv))
        item=dict(r=r,z=z,normal_angle=a,measured_hard_cross=gap,hard_diam=di,
                  all_time_chord_clearance=float(v[i]),chord_active=cc.pairs[i].tolist(),
                  chord_positive=int(np.sum(v>0)),discrete_tangent_clearance=float(vv[j]),
                  tangent_active=cs.pairs[j].tolist(),tangent_positive=int(np.sum(vv>0)))
        report.append(item)
    dataout=dict(pose_index=index,initial_pose=mode,measured_static_hard_cross=baseclear,
                 hard_diam_base=dh,three_axis_vertical_diagnostic=macro,searches=total,geometry_count=len(best),
                 unique_lats=len(unique),held_geometry=len(choose),max_near=sorted(near,reverse=True)[:1],choices=report)
    (out/f'pose-{index:02d}.json').write_text(json.dumps(dataout))
    print('INITIAL_HARD_POSE_AND_SEPARATOR',json.dumps(dataout),flush=True)
def main(src,out,group):
    out.mkdir(exist_ok=True,parents=True)
    with np.load(src) as f:dat={k:f[k] for k in ('lower','lower_normal')}
    for index in range(group,len(MODES),4):run_one(index,dat,out)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
