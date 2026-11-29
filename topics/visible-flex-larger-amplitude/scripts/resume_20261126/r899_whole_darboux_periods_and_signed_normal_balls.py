#!/usr/bin/env python3
"""Periodic target-metric Darboux transport, actual rim jets and every full-sphere normal-ball pair."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
import r899_fixed_initial_geometry_and_cartesian_profiles as ref
from r899_joint_nonparallel_middle_and_full_shoulders import RollGrid,cap_polar,center,flat_ref,metrics,J,jac,hess


def norms(x):
    return np.linalg.norm(x,axis=-1)


def identify(path):
    data=Path(path).read_bytes()
    return dict(file=Path(path).name,bytes=len(data),sha256=sha256(data).hexdigest())


def write(path,obj):
    def plain(v):
        if isinstance(v,np.ndarray):return v.tolist()
        if isinstance(v,np.generic):return v.item()
        raise TypeError(type(v).__name__)
    Path(path).write_text(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False,default=plain)+'\n')
    return identify(path)


def axes(ns,nw,ng,n):
    _,straight,side,P=ref.dimensions(n)
    half=ref.LONG+side
    bends=np.array(ref.P_CUTS)
    ends=np.array([0.,ref.EE,ref.TURN-ref.EE,ref.TURN,ref.TURN+straight,
                   ref.TURN+straight+ref.EE,side-ref.EE,side])
    multi=np.r_[bends,ref.LONG+ends,2*ref.LONG+side-bends,2*ref.LONG+side+ends]
    s=np.unique(np.round(np.r_[np.linspace(0.,P,ns,endpoint=False),multi],13))
    s=s[(s>=0)&(s<P-1e-11)]
    gx,gw=np.polynomial.legendre.leggauss(n)
    s=np.unique(np.round(np.r_[s,ref.LONG*(1+gx)/2],13))
    partner=2*ref.LONG+side-s[(s>=0.)&(s<=ref.LONG+1e-12)]
    s=np.unique(np.round(np.r_[s,partner],13))
    # Both softened radial ends and every actual radial sector are sampled on every spatial level.
    tiny=np.linspace(0.,ref.E,ng+1)
    u=np.unique(np.r_[tiny,np.linspace(0.,ref.SHALLOW,nw+1),ref.SHALLOW+tiny,
                      np.linspace(ref.SHALLOW+ref.E,ref.ROLL-ref.E,nw+1),ref.ROLL-tiny])
    return s,u


def label_geometry(sf,s,u):
    S,U=np.meshgrid(s,u,indexing='ij')
    return {sg:RollGrid(S,U,sg,sf.phase,sf.n,sf.sp) for sg in (1,-1)}


def frame(jet):
    p,t,v=np.moveaxis(jet[...,:3,:],-2,0)
    a=t/np.maximum(norms(t)[...,None],1e-80)
    n=np.cross(t,v);n/=np.maximum(norms(n)[...,None],1e-80)
    b=np.cross(n,a)
    return p,np.stack((a,b,n),axis=-1)


def advance(pos,fr,omega,local,delta):
    w=.5*delta*omega
    h=Rotation.from_rotvec(w.reshape(-1,3)).as_matrix().reshape(fr.shape)
    mid=fr@h
    pos=pos+delta*np.einsum('...ij,...j->...i',mid,local)
    return pos,mid@h


def transfer(sf,s,u,sg,g,F):
    shape=F.shape[:2]
    rr=g.true_ref.reshape(shape+(6,3))
    xx,frame0=frame(F);rx,base=frame(rr)
    n=frame0[...,2];e1=base[...,0];e2=base[...,1]
    X,V=np.moveaxis(rr[...,1:3,:],-2,0)
    ax=norms(X);bx=np.einsum('...i,...i->...',V,e1);cx=np.einsum('...i,...i->...',V,e2)
    II=np.einsum('...jc,...c->...j',F[...,3:,:],n)
    ss,su,uu=np.moveaxis(II,-1,0)
    l1=ss/ax;l2=su/ax
    m1=(su-bx*l1)/cx;m2=(uu-bx*l2)/cx
    al1=np.einsum('...i,...i->...',rr[...,3,:],e2)/ax
    al2=np.einsum('...i,...i->...',rr[...,4,:],e2)/ax
    omS=np.stack((m1,-l1,al1),axis=-1);omU=np.stack((m2,-l2,al2),axis=-1)
    P=ref.dimensions(sf.n)[3]
    pos=xx[0].copy();fr=frame0[0].copy()
    for i,delta in enumerate(np.diff(np.r_[s,P])):
        j=(i+1)%len(s)
        local=np.zeros((len(u),3));local[:,0]=(ax[i]+ax[j])/2
        pos,fr=advance(pos,fr,(omS[i]+omS[j])/2,local,delta)
    period_d=norms(pos-xx[0]);period_r=np.linalg.norm(fr-frame0[0],axis=(-2,-1))
    pos=xx[:,0].copy();fr=frame0[:,0].copy()
    max_pos=np.zeros(len(s));max_rot=np.zeros(len(s))
    for i,delta in enumerate(np.diff(u)):
        local=np.stack((bx[:,i]+bx[:,i+1],cx[:,i]+cx[:,i+1],np.zeros(len(s))),axis=-1)/2
        pos,fr=advance(pos,fr,(omU[:,i]+omU[:,i+1])/2,local,delta)
        max_pos=np.maximum(max_pos,norms(pos-xx[:,i+1]))
        max_rot=np.maximum(max_rot,np.linalg.norm(fr-frame0[:,i+1],axis=(-2,-1)))
    actual=np.zeros((len(s),3))
    actual[:,2]=sg
    L=ref.ROLL
    JJ=center(s,np.zeros_like(s)+sg*ref.B,sf.phase,sf.n)*np.array([1,1,sg,1,sg,1])[None,:,None]
    rim=sf.lip(s,np.zeros_like(s)+L,sg)
    cap_jet=np.max(norms(F[:,-1]-rim),axis=0)
    center_jet=np.max(norms(F[:,0]-JJ),axis=0)
    lens=np.trapezoid(norms(F[:,:,2]),u,axis=1)
    II0=np.einsum('...jc,...c->...j',rr[...,3:,:],base[...,2])
    h0,m0,n0=np.moveaxis(II0,-1,0)
    gauss=(ss*uu-su*su-h0*n0+m0*m0)/(ax*cx)**2
    return dict(angular_rotation=float(max(period_r)),angular_translation=float(max(period_d)),
                radial_end_rotation=float(np.max(np.linalg.norm(fr-frame0[:,-1],axis=(-2,-1)))),
                radial_end_translation=float(max(norms(pos-xx[:,-1]))),
                radial_any_rotation=float(max(max_rot)),radial_any_translation=float(max(max_pos)),
                center_six_jets=center_jet,cap_six_jets=cap_jet,
                measured_shoulder_arclength_error=float(max(abs(lens-L))),
                gauss_on_fixed_metric=float(np.max(abs(gauss))),
                _motion=(fr@frame0[:,-1].transpose(0,2,1),pos,xx[:,-1]),
                _rim_frame=(frame0[:,-1],base[:,-1]),
                signed_material_extrema=[float(np.min(gauss)),float(np.max(gauss))])


def central_transfer(sf,s,begin,end,count):
    y=np.linspace(begin,end,count)
    S,Y=np.meshgrid(s,y,indexing='ij')
    jet=center(S,Y,sf.phase,sf.n)
    original=center(s,np.zeros_like(s),0.,sf.n)
    a=norms(original[:,1])
    p,f=frame(jet)
    ii=np.einsum('...ic,...c->...i',jet[...,3:,:],f[...,2])
    omega=np.stack((ii[...,2],-ii[...,1]/a[:,None],0.*ii[...,2]),axis=-1)
    pos=p[:,0].copy();fr=f[:,0].copy()
    local=np.zeros((len(s),3));local[:,1]=1.
    for j,dy in enumerate(np.diff(y)):
        pos,fr=advance(pos,fr,(omega[:,j]+omega[:,j+1])/2,local,dy)
    rot=fr@f[:,-1].transpose(0,2,1)
    tr=pos-np.einsum('nij,nj->ni',rot,p[:,-1])
    return (rot,tr),dict(start=float(begin),end=float(end),stations=count,
                         rotation=float(np.max(np.linalg.norm(rot-np.eye(3),axis=(1,2)))),
                         translation=float(np.max(norms(pos-p[:,-1]))))


def transverse_period(sf,s,rows,number):
    """Ordered ambient errors around a real loop crossing both disks and both sides of the periodic middle.

    Both caps and both radial shoulders independently integrate physical II
    against the common target connection. Ordered transitions at the true rims
    use the original chart frames. Both intervening material traversals of the
    nonparallel middle integrate their actual mixed and axial second form.
    """
    _,_,side,P=ref.dimensions(sf.n)
    top=np.flatnonzero((s>=0.)&(s<=ref.LONG+1e-12))
    bot=np.abs(s[None,:]-(2*ref.LONG+side-s[top])[:,None]).argmin(axis=1)
    if np.max(abs(s[bot]+s[top]-2*ref.LONG-side))>1e-10:
        raise ValueError("incomplete transverse material loop")
    def mul(a,b):
        r,t=a;v,w=b
        return r@v,t+np.einsum('nij,nj->ni',r,w)
    def inverse(a):
        r,t=a;v=r.transpose(0,2,1)
        return v,-np.einsum('nij,nj->ni',v,t)
    def pick(h,j):
        r,p,x=h
        return r[j],p[j]-np.einsum('nij,nj->ni',r[j],x[j])
    hp=rows['1'].pop('_motion');hm=rows['-1'].pop('_motion')
    fp,rp=rows['1'].pop('_rim_frame');fm,rm=rows['-1'].pop('_rim_frame')
    v,lam=np.meshgrid(s[top],np.linspace(1.,-1.,number),indexing='ij')
    src=ref.raw_cap_long(v,lam,1,0.,sf.n)[...,[0,2]]
    depth=ref.profile(ref.ROLL,sf.n)[0]
    src=np.concatenate((ref.rim(s[top],depth,0.,sf.n)[:,None,:],src,
                        ref.rim(s[bot],depth,0.,sf.n)[:,None,:]),axis=1)
    actual=[];cap_motion={}
    for sg,ff,rr in ((1,fp,rp),(-1,fm,rm)):
        jets=sf.capjet(src[...,0],src[...,1],sg)
        orig=flat_ref(src[...,0],src[...,1],sg,sf.n)
        xx,cf=frame(jets);_,base=frame(orig)
        h=np.einsum('...ic,...c->...i',jets[...,3:,:],cf[...,2])
        # Coordinate transition at the true rim uses the metric of the
        # fixed initial sphere. Any discrepancy in the physical angle is retained.
        fr=ff[top]@rr[top].transpose(0,2,1)@base[:,0]
        pos=xx[:,0].copy()
        for j in range(src.shape[1]-1):
            delta=src[:,j+1]-src[:,j]
            ii=(h[:,j]+h[:,j+1])/2
            X,Z=delta.T
            omega=np.stack((ii[:,1]*X+ii[:,2]*Z,-ii[:,0]*X-ii[:,1]*Z,0.*Z),axis=-1)
            local=np.stack((X,Z,0.*Z),axis=-1)
            pos,fr=advance(pos,fr,omega,local,1.)
        fr=fr@base[:,-1].transpose(0,2,1)@rr[bot]
        rotation=fr@ff[bot].transpose(0,2,1)
        trans=pos-np.einsum('nij,nj->ni',rotation,xx[:,-1])
        cap_motion[sg]=rotation,trans
        jj=metrics(jets,orig)
        bank=np.stack((sf.lip(s[top],np.zeros_like(top)+ref.T,sg)[:,0],
                       sf.lip(s[bot],np.zeros_like(bot)+ref.T,sg)[:,0]),axis=1)
        rim_error=norms(xx[:,[1,-2]]-bank)
        actual.append(dict(sign=sg,sampled_sweep_gram=float(np.max(jj['gram'])),
                           actual_lip_sweep_gap=float(np.max(rim_error)),transport_rotation=float(np.max(np.linalg.norm(rotation-np.eye(3),axis=(1,2)))),
                           transport_position=float(np.max(norms(pos-xx[:,-1]))),
                           min_polyline_length=float(np.min(norms(np.diff(xx,axis=1)).sum(axis=1))),
                           max_polyline_length=float(np.max(norms(np.diff(xx,axis=1)).sum(axis=1)))))
    cdown,down_data=central_transfer(sf,s[bot],ref.B,-ref.B,number)
    cup,up_data=central_transfer(sf,s[top],-ref.B,ref.B,number)
    body=pick(hp,top)
    for motion in (cap_motion[1],inverse(pick(hp,bot)),cdown,pick(hm,bot),inverse(cap_motion[-1]),inverse(pick(hm,top)),cup):
        body=mul(body,motion)
    rotation,translation=body
    x=center(s[top],np.zeros_like(top)+ref.B,sf.phase,sf.n)[:,0]
    delta=np.einsum('nij,nj->ni',rotation,x)+translation-x
    rot=np.linalg.norm(rotation-np.eye(3),axis=(1,2));disp=norms(delta)
    return dict(loops=len(top),disk_stations=number,rotation=float(max(rot)),
                translation=float(max(disp)),origin_translation=float(max(norms(translation))),
                rotation_material=float(s[top[np.argmax(rot)]]),translation_material=float(s[top[np.argmax(disp)]]),
                actual_disks=actual,actual_central_arcs=[down_data,up_data])


def angular_joins(sf,radial):
    """Two independent one-sided evaluations at each genuine long/end sector join."""
    _,_,side,P=ref.dimensions()
    cut=np.array([0.,ref.LONG,ref.LONG+side,2*ref.LONG+side])
    delta=32*np.finfo(float).eps*P
    left=cut-delta;right=cut+delta
    cm=center(left,np.zeros_like(left),sf.phase,sf.n)-center(right,np.zeros_like(left),sf.phase,sf.n)
    output=dict(approach_delta=delta,center_six=np.max(norms(cm),axis=0))
    # Both exact rims and every radial station are tested on the identical
    # periodic coordinate. Lip and disk derivatives are measured separately.
    for sg in (1,-1):
        sl,uu=np.meshgrid(left,radial,indexing='ij')
        sr=np.broadcast_to(right[:,None],sl.shape)
        a=sf.field(sl,uu,sg);b=sf.field(sr,uu,sg)
        lip=sf.lip(left,np.full(4,ref.T),sg)-sf.lip(right,np.full(4,ref.T),sg)
        cs=np.array([0.,P/2]);z=np.linspace(0.,1.,max(9,len(radial)))
        aa,zz=np.meshgrid(cs-delta,z,indexing='ij')
        bb=aa+2*delta
        def polarjet(x):
            q,qs,qss,j,js,jss,k,kp=ref.section_jet(x,0.)
            depth=ref.profile(ref.T)[0];origin=ref.source_core_center()
            ptr=q+depth*j-origin
            ps=qs+depth*js;pss=qss+depth*jss
            pos=origin+zz[...,None]*ptr
            cap=sf.capjet(pos[...,0],pos[...,1],sg)
            v=zz[...,None]*ps
            return J(cap[...,0,:],jac(cap,v),jac(cap,ptr),jac(cap,zz[...,None]*pss)+hess(cap,v,v),
                     jac(cap,ps)+hess(cap,v,ptr),hess(cap,ptr,ptr))
        output[str(sg)]=dict(roll_six=np.max(norms(a-b),axis=(0,1)),lip_six=np.max(norms(lip),axis=0),
                             two_cap_charts_six=np.max(norms(polarjet(aa)-polarjet(bb)),axis=(0,1)))
    return output


def mesh_arrays(sf,s,u,nr):
    """One sphere of shared material vertices, including the two true cap poles, lip joins and periodic seam."""
    p=[];n=[];p0=[];names=[];rings=[];faces=[]
    ns=len(s)
    def put(j,orig,orient,name,ring=True):
        pos,fr=frame(j)
        ids=np.arange(sum(map(len,p)),sum(map(len,p))+len(pos))
        p.append(pos);p0.append(orig[:,0]);n.append(orient*fr[...,2]);names.extend([name]*len(pos))
        if ring:rings.append(ids)
        return ids
    def cap(s,rr,sg):
        xz=cap_polar(s,np.zeros_like(s)+rr,sf.n)
        return sf.capjet(xz[:,0],xz[:,1],sg),flat_ref(xz[:,0],xz[:,1],sg,sf.n)
    def capnodes(r,sg,name,ring=True):
        z=s if ring else s[:1]
        j,a=cap(z,r,sg);return put(j,a,-sg,name,ring)
    negpole=capnodes(0.,-1,"cap-",False)[0]
    radii=np.arange(1,nr+1)/nr
    for v in radii:capnodes(v,-1,'cap-')
    for sg in (-1,1):
        if sg>0:
            for y in np.linspace(-ref.B,ref.B,max(7,nr+1))[1:]:
                put(center(s,y,sf.phase,sf.n),center(s,y,0.,sf.n),1,'center')
        radial=np.r_[u,ref.ROLL+.003,ref.T]
        order=radial[-2::-1] if sg<0 else radial[1:]
        for v in order:
            z=np.zeros_like(s)+v
            if v>ref.ROLL:
                q,t,j,k,kp=ref.section(s,0.,sf.n)
                d=ref.profile(z,sf.n)[:,0];P=q+d[:,None]*j
                j0=sf.lip(s,z,sg)
                o=np.zeros_like(j0);o[:,0]=ref.xyz(P,sg*sf.Y)
                put(j0,o,sg,'lip'+str(sg))
            else:
                gg=RollGrid(s,z,sg,sf.phase,sf.n,sf.sp)
                put(sf.field(s,z,sg,gg),gg.true_ref,sg,'roll'+str(sg))
    # The positive true rim was just reached at T, shared with the cap.
    for r in radii[-2::-1]:capnodes(r,1,'cap+')
    pospole=capnodes(0.,1,"cap+",False)[0]
    for i in range(ns):faces.append((negpole,rings[0][(i+1)%ns],rings[0][i]))
    for a,b in zip(rings,rings[1:]):
        j=np.roll(np.arange(ns),-1)
        faces.extend(np.stack((a,a[j],b[j]),axis=-1))
        faces.extend(np.stack((a,b[j],b),axis=-1))
    for i in range(ns):faces.append((rings[-1][i],rings[-1][(i+1)%ns],pospole))
    return np.concatenate(p),np.concatenate(n),np.concatenate(p0),np.asarray(faces),np.array(names)


def balls(p,n,r):
    tree=cKDTree(p);bad=0;worst=0.;site=(-1,-1,0)
    coinc=0;count=0;max_ratio=0.
    # Dense true micro-collars may have thousands of neighbors per point.
    # Adaptive batches retain every ordered pair without allocating the
    # full candidate list for many simultaneous dense stations.
    a=0
    while a<len(p):
        lengths=tree.query_ball_point(p[a:a+192],2*r+2e-12,return_length=True)
        batch=max(1,int(np.searchsorted(np.cumsum(lengths),210000,side='right')))
        part=tree.query_ball_point(p[a:a+batch],2*r+2e-12)
        start=a;a+=batch
        sizes=np.array([len(x) for x in part])
        i=np.repeat(np.arange(start,start+len(part)),sizes)
        j=np.concatenate(part).astype(int)
        mask=i!=j
        i,j=i[mask],j[mask]
        if not len(i):continue
        d=p[j]-p[i];q=np.einsum('ij,ij->i',d,d)
        coinc+=int(np.sum(q<1e-22));count+=len(i)
        dot=np.einsum('ij,ij->i',d,n[i])
        v=r-np.sqrt(np.maximum(0.,q+r*r-2*r*np.abs(dot)))
        m=int(np.argmax(v));bad+=int(np.sum(v>1e-9))
        if v[m]>worst:worst=float(v[m]);site=(int(i[m]),int(j[m]),int(np.sign(dot[m])))
        max_ratio=max(max_ratio,float(np.max(2*r*abs(dot)/np.maximum(q,1e-24))))
    inner=p-r*n;outer=p+r*n
    dist,index=cKDTree(inner).query(outer,k=2)
    select=np.where(index[:,0]==np.arange(len(p)),1,0)
    d=dist[np.arange(len(p)),select];j=index[np.arange(len(p)),select];m=int(np.argmin(d))
    return dict(radius=r,candidate_ordered_pairs=count,coincident_distinct_material=coinc,
                tangent_intrusion=worst,tangent_site=site,tangent_ratio=max_ratio,
                violating_ordered_pairs=bad,opposite_overlap=max(0.,float(2*r-d[m])),
                opposite_site=[m,int(j[m])])


def meshfile(path,p,faces):
    with Path(path).open('w',encoding='utf8') as f:
        np.savetxt(f,p,fmt='v %.12g %.12g %.12g')
        np.savetxt(f,faces+1,fmt='f %d %d %d')
    return {**identify(path), 'vertices':len(p),'faces':len(faces)}


def image_report(p,n,p0,faces,t):
    a=cKDTree(p0).query(p)[0]
    b=cKDTree(p).query(p0)[0]
    z=2*ref.LONG+ref.dimensions()[2]
    target=float(-ref.Z-center(np.array([z]),np.array([0.]),t,24)[0,0,2])
    tri=p[faces]
    signed=float(np.einsum('ij,ij->',tri[:,0],np.cross(tri[:,1],tri[:,2]))/6)
    return dict(held_sample=max(float(max(a)),float(max(b))),
                directed_new_to_original=float(max(a)),directed_original_to_new=float(max(b)),
                directed_analytic_center_witness=float(target),fixed_grip_diameter=2*ref.B,
                signed_mesh_volume=signed,diameter_upper_initial=67.1)


def normal_summary(row):
    return dict(gram=float(np.max(row['gram'])),principal=float(np.max(abs(row['curv']))),
                min_area=float(np.min(row['area'])),unresolved_count=int(np.sum(row['unresolved'])),
                signed_principal_min=float(np.min(row['curv'])),signed_principal_max=float(np.max(row['curv'])))
