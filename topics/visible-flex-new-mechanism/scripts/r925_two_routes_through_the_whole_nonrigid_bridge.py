"""Differentiate both full Killing transports of the same sampled Cartesian field."""
import numpy as np
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import radial_cells

GAUSS=np.asarray([.5-np.sqrt(3.)/6,.5+np.sqrt(3.)/6])
TABLE=np.asarray([[.25,.25-np.sqrt(3.)/6],[.25+np.sqrt(3.)/6,.25]])


def dot(x,y):
    return np.sum(x*y,axis=-1)


def normalize(x,dx):
    length=np.linalg.norm(x,axis=-1)
    if np.any(length<=0) or not np.all(np.isfinite(length)):raise ArithmeticError('singular moving frame')
    v=x/length[...,None];dlength=dot(v,dx)
    return v,(dx-v*dlength[...,None])/length[...,None],length,dlength


def connection(Y,dY,axis):
    X,P=Y[...,1,:],Y[...,2,:];dx,dp=dY[...,1,:],dY[...,2,:]
    e1,de1,s,ds=normalize(X,dx)
    n,dn,area,darea=normalize(np.cross(X,P),np.cross(dx,P)+np.cross(X,dp))
    e2=np.cross(n,e1);de2=np.cross(dn,e1)+np.cross(n,de1)
    II=np.sum(Y[...,3:,:]*n[...,None,:],axis=-1)
    dii=np.sum(dY[...,3:,:]*n[...,None,:]+Y[...,3:,:]*dn[...,None,:],axis=-1)
    E,F,G=np.moveaxis(II,-1,0);dE,dF,dG=np.moveaxis(dii,-1,0)
    K=(E*G-F*F)/(area*area)
    dK=(G*dE+E*dG-2*F*dF)/(area*area)-2*K*darea/area
    h,dh=(X,dx) if axis==0 else (P,dp)
    v,dv=Y[...,3+axis,:],dY[...,3+axis,:]
    b=dot(h,e1);c=dot(h,e2)
    db=dot(dh,e1)+dot(h,de1);dc=dot(dh,e2)+dot(h,de2)
    w=dot(v,e2)/s;dw=(dot(dv,e2)+dot(v,de2)-w*ds)/s
    A=np.zeros((*s.shape,3,3));dA=np.zeros_like(A)
    for a,ww,bb,cc,kc,kb in [(A,w,b,c,K*c,K*b),(dA,dw,db,dc,dK*c+K*dc,dK*b+K*db)]:
        a[...,0,1]=ww;a[...,1,0]=-ww;a[...,0,2]=-cc;a[...,1,2]=bb
        a[...,2,0]=kc;a[...,2,1]=-kb
    metric=np.stack([dot(X,X),dot(X,P),dot(P,P)],axis=-1)
    dmetric=np.stack([2*dot(X,dx),dot(X,dp)+dot(P,dx),2*dot(P,dp)],axis=-1)
    return A,dA,metric,dmetric,II,dii


def step(w,dw,blocks,dblocks,h):
    # Stage shapes (...,2,3,3); solve the implicit two-stage Gauss equation.
    A=np.asarray(blocks);dA=np.asarray(dblocks)
    g=np.broadcast_shapes(w.shape[:-1],A.shape[:-3]);eye=np.eye(3)
    lhs=np.broadcast_to(np.eye(6),(*g,6,6)).copy()
    for i in range(2):
        for j in range(2):
            lhs[...,3*i:3*i+3,3*j:3*j+3]-=h*TABLE[i,j]*A[...,i,:,:]
    rhs=np.einsum('...iab,...b->...ia',A,w)
    stage=np.linalg.solve(lhs,rhs.reshape((*g,6,1)))[...,0].reshape((*g,2,3))
    at=w[...,None,:]+h*np.einsum('ij,...ja->...ia',TABLE,stage)
    drhs=np.einsum('...iab,...ib->...ia',dA,at)+np.einsum('...iab,...b->...ia',A,dw)
    dstage=np.linalg.solve(lhs,drhs.reshape((*g,6,1)))[...,0].reshape((*g,2,3))
    return w+h*np.mean(stage,axis=-2),dw+h*np.mean(dstage,axis=-2)


def anglegaps(count,independent):
    if count<5:raise ValueError('incomplete angular grid')
    x=2*np.pi*np.arange(count+1)/count
    if independent:x=x+.19*2*np.pi/count*np.sin(x)
    x[0]=0.;x[-1]=2*np.pi
    return x


def cells_by_patch(cells):
    for name in ('bridge','return','plate'):
        ids=[i for i,row in enumerate(cells) if row[0]==name]
        if ids:yield name,ids


def actual_trials(reader,seed,labels,q,direction,order,count,independent):
    read_six=reader.read_six
    cells=radial_cells(seed,order,independent)
    p=anglegaps(count,independent);ph=p[:-1,None]+np.diff(p)[:,None]*GAUSS
    # Store coordinates at both sides of every patch transition. The true flat plate
    # uses its own inward radial coordinate and its frame agrees with the trim frame.
    wr=np.broadcast_to([0.,.825,0.],(len(p),3)).copy()
    dwr=np.zeros_like(wr);res=[];delta=[];allrad=[];allang=[]
    positions=[];physical=[];dphysical=[];coordinates=[]
    for patch,ids in cells_by_patch(cells):
        bounds=np.asarray([[cells[i][1],cells[i][2]] for i in ids])
        nodes=np.r_[bounds[0,0],bounds[:,1]]
        t=bounds[:,:1]+np.diff(bounds,axis=-1)*GAUSS
        Y,dY=read_six(seed,labels,q,direction,t[...,None],p[None,None,:],patch)
        A,dA,*_=connection(Y,dY,0)
        A=np.moveaxis(A,1,2);dA=np.moveaxis(dA,1,2)
        raw_rad=[wr];der_rad=[dwr]
        for jj,(l,r) in enumerate(bounds):
            wr,dwr=step(wr,dwr,A[jj],dA[jj],r-l)
            raw_rad.append(wr);der_rad.append(dwr)
        raw_rad=np.asarray(raw_rad);der_rad=np.asarray(der_rad)
        Y,dY=read_six(seed,labels,q,direction,nodes[:,None,None],ph[None,...],patch)
        A,dA,g,dg,II,dII=connection(Y,dY,1)
        wa=raw_rad[:,0,:];dwa=der_rad[:,0,:];av=[wa];ad=[dwa]
        for j,width in enumerate(np.diff(p)):
            wa,dwa=step(wa,dwa,A[:,j],dA[:,j],width)
            av.append(wa);ad.append(dwa)
        av=np.stack(av,axis=1);ad=np.stack(ad,axis=1)
        res.append(raw_rad-av);delta.append(der_rad-ad)
        allrad.append(raw_rad);allang.append(av)
        if len(nodes):
            Y0,dY0=read_six(seed,[],[],[],nodes[:,None,None],ph[None,...],patch)
            _,_,g0,_,_,_=connection(Y0,dY0,1)
            pos,spatial,dspatial=physical_arrays(Y,dY,Y0,g,dg,II,dII,g0,.0005)
            positions.append(pos);physical.append(spatial);dphysical.append(dspatial)
        coordinates.extend((patch,float(x)) for x in nodes)
    last_r=allrad[-1];last_dr=der_rad
    target=np.zeros_like(last_r);target[...,1]=(0.8-nodes)[:,None];target[...,2]=-1.
    return dict(residual=np.concatenate(res),direction=np.concatenate(delta),
                cap=last_r-target,cap_direction=last_dr,coordinates=coordinates,
                radial=np.concatenate(allrad),angular=np.concatenate(allang),
                registered_positions=np.concatenate(positions) if positions else None,
                spatial=np.concatenate(physical) if physical else None,
                spatial_direction=np.concatenate(dphysical) if dphysical else None,
                raw_intervals=cells,angles=p,
                continuum_zero_certified=False,continuum_reach_certified=False)


def minors(a,b):
    return np.stack([a[...,0],a[...,2],a[...,0]*a[...,2]-a[...,1]**2],axis=-1),np.stack(
        [b[...,0],b[...,2],b[...,0]*a[...,2]+a[...,0]*b[...,2]-2*a[...,1]*b[...,1]],axis=-1)


def physical_arrays(Y,dY,Y0,g,dg,II,dII,g0,displacement_budget):
    # The four actual principal-minor tests use g for true normal curvature, and g0
    # for the original registration length ratio. Each chosen denominator is fixed.
    means=np.stack([g0[...,0],g0[...,2],g0[...,0]*g0[...,2]-g0[...,1]**2],axis=-1)
    if np.any(means<=0):raise ArithmeticError('source registration is degenerate')
    value=[];change=[]
    for M,dM in [(g,dg),(1.002**2*g0-g,-dg),(g+II/11.1,dg+dII/11.1),(g-II/11.1,dg-dII/11.1)]:
        v,dv=minors(M,dM)
        value.append(v/means);change.append(dv/means)
    displacement=Y[...,0,:]-Y0[...,0,:];dy=dY[...,0,:]
    value.append((1-dot(displacement,displacement)/displacement_budget**2)[...,None])
    change.append((-2*dot(displacement,dy)/displacement_budget**2)[...,None])
    return Y[...,0,:],np.concatenate(value,axis=-1),np.concatenate(change,axis=-1)
