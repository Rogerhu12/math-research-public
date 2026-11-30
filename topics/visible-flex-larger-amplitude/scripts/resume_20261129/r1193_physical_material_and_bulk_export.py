"""Material addresses of the true finite R1193 physical pulse/taper lines, plus bulk six-jet export.

Input phases use [0,1]. The CLI evaluates requested whole-chart address batches on
the actual finite field, preserves the input material labels, and includes the
prescribed fixed target and the actual phase-zero position/derivatives separately.
"""
import argparse
from pathlib import Path
import numpy as np
import r1193_axial_packet_native as field
from r1193_balanced_packet_sphere import World,VERTICES,TAU,L,ETA,MARKS,support,disk_pair,gram

def _solve(x,lo,hi,fn):
    x=np.maximum(lo,np.minimum(hi,x))
    for _ in range(64):
        gap,der=fn(x)
        done=(abs(gap)<=4*np.finfo(float).eps)|(np.nextafter(lo,hi)>=hi)
        if np.all(done):break
        lo=np.where((gap<0)&~done,x,lo);hi=np.where((gap>=0)&~done,x,hi)
        n=x-gap/der
        use=(n>lo)&(n<hi)&np.isfinite(n)
        x=np.where(done,x,np.where(use,n,(lo+hi)/2))
    return x

def material_xy(X,Y,t,world):
    """Inverse of the finite unregistered native horizontal position, not a reference guess."""
    X,Y=np.broadcast_arrays(np.asarray(X,float),np.asarray(Y,float))
    shape=X.shape; x=X.ravel().copy(); y=Y.ravel().copy()
    active=(abs(x)<.395)&(abs(y)<3*field.W)
    ids=np.flatnonzero(active)
    if not len(ids):return x.reshape(shape),y.reshape(shape)
    Xp=x[ids].copy();Yp=y[ids].copy()
    f=field.profile(Yp,t)[0]
    b=field.D(.5*f*f)
    def longitudinal(z):
        out,_=field.flow(field.D(z,1.,0.),b,world.flow_steps)
        return out.v-Xp,out.d
    xu=_solve(Xp.copy(),Xp-.001,Xp+.001,longitudinal)
    keys=np.where(abs(xu)<=.14,0.,abs(xu))
    unique,index=np.unique(keys,return_inverse=True)
    yout=np.empty_like(Yp)
    for first in range(0,len(unique),24):
        block=unique[first:first+24]
        take=np.flatnonzero((index>=first)&(index<first+len(block)))
        row=index[take]-first
        gy,I,C=field.prefixes(block,t,world.subdiv,world.flow_steps)
        py=Yp[take]
        col=np.clip(np.searchsorted(gy,py,side="right")-1,0,len(gy)-2)
        pref,_,_=field._read_prefix(gy,I,C,row,col,py)
        a2=.5*field.taper(xu[take])[0]**2
        delta=I[row,-1,0]-a2*field.L2
        R=py+pref[:,0]
        def transverse(z):
            _,_,_,r,_,pr=field.profile(z,t)
            q,qp,_=field.clock(z)
            return (z-R)+a2*pr+delta*q,1+a2*r+delta*qp
        yout[take]=_solve(py.copy(),np.full_like(py,gy[0]),np.full_like(py,gy[-1]),transverse)
    x[ids]=xu;y[ids]=yout
    return x.reshape(shape),y.reshape(shape)

def angular_stations(count=128):
    """Include the narrow normal-angle transition on every real soft polygon edge."""
    out=list(2*np.pi*np.arange(count)/count)
    for v0,v1 in zip(VERTICES,np.roll(VERTICES,-1,axis=0)):
        e=v1-v0
        normal=np.array([e[1],-e[0]])/np.linalg.norm(e)
        center=np.arctan2(normal[1],normal[0])
        angles=center+np.arcsin(np.clip(TAU*np.arange(-18,18.01,.5)/np.linalg.norm(e),-1,1))
        out.extend(angles.tolist())
    for x,y,r in MARKS:
        for c,s in zip(np.cos(np.arange(8)*np.pi/4),np.sin(np.arange(8)*np.pi/4)):
            out.append(disk_pair(x+r*c,y+r*s)[1])
    out.extend(disk_pair(x,field.GRIP_Y)[1] for x in [-.13999,0.,.13999])
    out.append(disk_pair(0.,.75)[1])
    return np.unique(np.mod(out,2*np.pi))
def meridian_stations(count=64):
    half=np.array([0.,ETA,1-ETA,1.])/2
    return np.unique(np.r_[np.linspace(0,1,count+1),half,1-half])
def physical_packet_stations(world,t,subdiv=1):
    """Material Cartesian addresses of actual finite current packet corners, centers and taper jets."""
    Y=np.unique(np.r_[field.grid(subdiv),field.GRIP_Y,0.])
    X=np.unique(np.r_[0.,.14,.1405,.141,.267,.2675,.268,.394,.3945,.395,
                       .1405+.127*np.sqrt(2/3)])
    X=np.unique(np.r_[X,-X])
    xx,yy=np.meshgrid(X,Y,indexing="ij")
    mx,my=material_xy(xx,yy,t,world)
    return dict(physical_x=xx,physical_y=yy,material_x=mx,material_y=my)
def closed_star_layout(nr=36,nphi=96):
    """One periodic indexed mesh, shared top/side/bottom mouths and one vertex per pole.

    Each meridian contains the real material grid crossings on the planar lids.
    Dynamic physical cuts can be added separately with material_xy above.
    """
    angles=angular_stations(nphi);ng=len(angles)
    chart=[];u=[];q=[];faces=[]
    def add(name,r,phi):
        i=len(u);chart.append(name);u.append(r);q.append(phi);return i
    def disk(name):
        pole=add(name,0.,0.)
        all_r=[];all_i=[]
        for ph in angles:
            C=support(ph)[0]
            cuts=list(np.linspace(0,1,nr+1))
            if name=="top":
                for coord,vals in ((C[0],[-.395,-.3945,-.394,-.268,-.2675,-.267,-.141,-.1405,-.14,
                                         .14,.1405,.141,.267,.2675,.268,.394,.3945,.395]),
                                   (C[1],np.r_[field.grid(1),field.GRIP_Y+np.array([-.00015,0.,.00015])])):
                    if abs(coord)>1.e-15:cuts.extend(v/coord for v in vals if 0<v/coord<1)
            else:
                sq=np.dot(C,C)
                for x,y,rr in MARKS:
                    center=np.array([x,y]);z=np.dot(C,center)/sq
                    for size in (rr/2,rr):
                        disc=size**2/sq-(np.dot(center,center)/sq-z*z)
                        if disc>=0:
                            w=np.sqrt(disc)
                            cuts.extend(v for v in (z-w,z,z+w) if 0<v<1)
            cuts=np.unique(np.clip(cuts,0.,1.))
            keep=np.r_[True,np.diff(cuts)>2.e-13]
            cuts=cuts[keep]
            if cuts[-1]<1.-2.e-13:cuts=np.r_[cuts,1.]
            else:cuts[-1]=1.
            ids=[pole]+[add(name,r,ph) for r in cuts[1:]]
            all_r.append(cuts);all_i.append(ids)
        for n in range(ng):
            m=(n+1)%ng; a=all_r[n];b=all_r[m];ia=all_i[n];ib=all_i[m]
            tri=[(pole,ia[1],ib[1])]
            i=j=1
            while i+1<len(a) or j+1<len(b):
                if j+1==len(b) or (i+1<len(a) and a[i+1]<=b[j+1]):
                    tri.append((ia[i],ia[i+1],ib[j]));i+=1
                else:
                    tri.append((ia[i],ib[j+1],ib[j]));j+=1
            faces.extend(tri if name=="top" else [(v[0],v[2],v[1]) for v in tri])
        return np.array([z[-1] for z in all_i],int)
    top=disk("top");bottom=disk("bottom")
    rows=[top]
    for su in meridian_stations(max(16,nr//2))[1:-1]:
        rows.append(np.array([add("side",su,p) for p in angles],int))
    rows.append(bottom)
    for a,b in zip(rows,rows[1:]):
        for j in range(ng):
            m=(j+1)%ng
            faces.extend([(a[j],b[j],b[m]),(a[j],b[m],a[m])])
    return np.array(chart),np.array(u),np.array(q),np.array(faces,dtype=np.int64)

def _main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--addresses",type=Path,help="NPZ with material chart,u,phi arrays; optional faces")
    p.add_argument("--phase-count",type=int,default=69)
    p.add_argument("--nr",type=int,default=36);p.add_argument("--nphi",type=int,default=96)
    p.add_argument("--subdiv",type=int,default=6);p.add_argument("--flow-steps",type=int,default=3)
    a=p.parse_args();world=World(a.subdiv,a.flow_steps);a.out.mkdir(parents=True,exist_ok=True)
    if a.addresses:
        with np.load(a.addresses,allow_pickle=False) as z:
            ch=z["chart"].astype(str);u=z["u"];phi=z["phi"]
            faces=z["faces"] if "faces" in z else np.empty((0,3),int)
    else:ch,u,phi,faces=closed_star_layout(a.nr,a.nphi)
    if ch.ndim!=1 or not (ch.shape==u.shape==phi.shape):raise ValueError("Matching flat address arrays required")
    if not np.all(np.isin(ch,["top","side","bottom"])):raise ValueError("Unknown chart")
    np.savez_compressed(a.out/"material-mesh.npz",chart=ch,u=u,phi=phi,faces=faces)
    G=np.empty((len(u),3));F0=np.empty((len(u),6,3))
    phase_values=np.linspace(0,1,a.phase_count)
    for i,t in enumerate(phase_values):
        J=np.empty_like(F0)
        for name in ("top","side","bottom"):
            ids=np.flatnonzero(ch==name)
            if not len(ids):continue
            J[ids]=world.read(name,u[ids],phi[ids],t)
            if i==0:G[ids]=world.target(name,u[ids],phi[ids])
        if i==0:
            F0[:]=J
            np.savez_compressed(a.out/"frozen-input.npz",g=G,initial_sixjet=F0,phase_values=phase_values)
        np.savez_compressed(a.out/f"phase-{i:03d}.npz",time=t,sixjet=J,actual_gram=gram(J),
                            top_pole_xy=world.top_xy(0.,0.,t),bottom_pole_xy=world.bottom_xy(0.,0.,t),
                            grip_pair=world.grip_pair(t),tip=world.tip(t))
if __name__=="__main__":
    _main()
