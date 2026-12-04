"""Necessary physical measurements on two changed mirror curves and their common positive radius."""
import numpy as np
from scipy.spatial import cKDTree

ALPHA=np.pi/2
HALF=ALPHA/2


def norm(a):return np.linalg.norm(a,axis=-1)


def two_columns(a,b):
    aa=(a*a).sum(axis=1);bb=(b*b).sum(axis=1);ab=(a*b).sum(axis=1)
    return np.sqrt(np.maximum((aa+bb+np.hypot(aa-bb,2*ab))/2,0.))


def both_signed(graph,profile,ax,beta):
    p,v,a=profile.T
    t=graph['tangents'];n=graph['normals'];D=graph['D'];q=graph['quaternion']
    eta=np.hypot(ax,v);u=HALF*eta;S=np.sinc(u/np.pi)
    sine=HALF*S;cosc=HALF**2/2*np.sinc(u/(2*np.pi))**2
    ip=q[:,0]*np.cos(u)+sine*(q[:,1]*ax+q[:,3]*v)
    ang=np.arccos(np.clip(ip,-1.,1.))
    true_chord=p[:,None]*(sine[:,None]*np.array([-1.,1.,0.])+
                         cosc[:,None]*(v[:,None]*(t[1]-t[0])-ax[:,None]*(n[1]-n[0])))
    beta_plus=np.maximum(beta,0.)
    cap=np.minimum(HALF*beta_plus/2,np.pi)
    bound=np.where(cap<=np.pi/2,ALPHA**2*beta_plus/4*np.sinc(HALF*beta_plus/(4*np.pi))**2,
                   4*(HALF+(2-np.pi)/np.maximum(beta_plus,1e-12)))
    # The full spatial frame uses columns (angular tangent, meridian tangent, outward normal).
    omega=np.column_stack((np.zeros(len(p)),-ax,-v));W=np.zeros((len(p),3,3))
    W[:,0,1]=-omega[:,2];W[:,0,2]=omega[:,1];W[:,1,0]=omega[:,2];W[:,2,0]=-omega[:,1]
    I=np.eye(3)[None,:,:]+cosc[:,None,None]*(W@W)
    E0=I+sine[:,None,None]*W;E1=I-sine[:,None,None]*W
    F0,F1=graph['frames'];A=F1@E1-F0@E0
    k0=np.where(u<.015,HALF**2*(1/6-u*u/120+u**4/5040-u**6/362880),
                (1-S)/np.maximum(eta*eta,1e-24))
    rho=np.sqrt(np.maximum(k0*(1+S),1e-24))
    k=k0[:,None]*W[:,:,0]
    cov=(D-true_chord+p[:,None]*np.einsum('nij,nj->ni',A,k))/(p*rho)[:,None]
    mat=np.concatenate((A,cov[:,:,None]),axis=2)
    joint=np.linalg.svd(mat,compute_uv=False)[:,0]-ALPHA*beta
    return dict(signed_spin=ang-HALF*beta,
                ordinary_spin=np.arccos(np.clip(abs(ip),0.,1.))-HALF*beta,
                both_ends_chord=norm(D-true_chord)-p*bound,
                odd_whole_turn=abs(eta-(2*np.rint((eta-1)/2)+1))-beta,
                joint_frame_chord=joint)


def velocity_on_dyadic_cells(controls,levels):
    """Subdivision of the actual Bernstein velocity with no radial interpolation."""
    v=(len(controls)-1)*np.diff(controls,axis=0);pieces=v[None,:,:]
    for _ in range(levels):
        row=pieces;left=[row[:,0]];right=[row[:,-1]]
        while row.shape[1]>1:
            row=(row[:,:-1]+row[:,1:])/2
            left.append(row[:,0]);right.append(row[:,-1])
        pieces=np.stack((np.stack(left,axis=1),np.stack(right[::-1],axis=1)),axis=1).reshape(-1,*pieces.shape[1:])
    return pieces


def lifted_turn(controls,t,tangent):
    # Each strict coordinate half-plane controls an entire parameter cell, so
    # no winding is inferred solely from the angles at sampled arclengths.
    for levels in (4,6,8,10):
        v=velocity_on_dyadic_cells(controls,levels)
        margins=np.max(np.maximum(np.min(v,axis=1),-np.max(v,axis=1)),axis=1)
        if margins.min()>1e-11:break
    else:raise ValueError('No regular half-plane cover for the physical mirror tangent')
    ends=np.vstack((v[:,0],v[-1,-1]));angles=np.unwrap(np.arctan2(ends[:,0],ends[:,1]))
    j=np.minimum((t*len(v)).astype(int),len(v)-1)
    raw=np.arctan2(tangent[:,0],tangent[:,1])
    continuous=angles[j]+np.arctan2(np.sin(raw-angles[j]),np.cos(raw-angles[j]))
    lifted=continuous+np.pi/2
    lifted-=2*np.pi*np.rint(lifted[-1]/(2*np.pi))
    return lifted,dict(levels=levels,minimum_velocity_component=float(margins.min()))


def physical(shape):
    X=[];T=[];N=[];angles=[];frames=[];lifts=[]
    for i,meridian in enumerate(shape['meridians']):
        def world(field):
            z=np.zeros((len(field),3));z[:,i]=field[:,0];z[:,2]=field[:,1];return z
        x=world(meridian['position']);t=world(meridian['tangent']);n=world(meridian['normal'])
        # The actual preserved rotated positive cap reaches a smooth regular
        # pole with both signed tangent angles -pi/2 and no full meridional turn.
        an,proof=lifted_turn(shape['controls'][i],meridian['original_parameter'],meridian['tangent']);lifts.append(proof)
        e=np.zeros_like(t);e[:,1-i]=1 if i==0 else -1
        frames.append(np.stack((e,t,n),axis=2))
        X.append(x);T.append(t);N.append(n);angles.append(an)
    a,b=angles;d=(a-b)/2;m=(a+b)/2
    q=np.column_stack((np.cos(d),-np.sin(m),np.sin(d),-np.cos(m)))/np.sqrt(2)
    return dict(X=X,D=X[1]-X[0],tangents=T,normals=N,frames=frames,quaternion=q,
                velocity_halfplanes=lifts,max_angle_panel_turn=max(float(np.max(abs(np.diff(z)))) for z in angles))


def sample_cloud(shape,g,hard,shift):
    points=[];normals=[];groups=[]
    def add(x,n,name):
        points.append(x);normals.append(n);groups.extend([name]*len(x))
    for i in range(2):
        x=g['X'][i][1:-1];n=g['normals'][i][1:-1]
        for axial in (1,-1):
            for vertical in (1,-1):
                reflect=np.ones(3);reflect[i]=axial;reflect[2]=vertical
                add(x*reflect,n*reflect,'mirror%d_%d_%d'%(i,axial,vertical))
    for i,(x,n) in enumerate(hard['rims']):
        x=x.copy()
        if i:
            m=len(x)//2;x[:m,2]+=shift-hard['old_shift'];x[m:,2]-=shift-hard['old_shift']
        add(x,n,'hard_rim%d'%i)
    poles=np.array([[0.,0.,1.],[0.,0.,-1.]])
    add((hard['nominal_pole']+shift)*poles,poles,'polar_endpoints')
    X=np.concatenate(points);N=np.concatenate(normals)
    magnitude=norm(X);ii=int(magnitude.argmax())
    # Antipodal symmetry supplies the opposite material point at each sample.
    D=max(hard['prefix_diameter'],2*magnitude[ii],
          hard['old_disk_diameter']-2*abs(shift-hard['old_shift']))
    return X,N,groups,float(D),dict(maximum_origin_site=groups[ii],maximum_origin_radius=float(magnitude[ii]))


def balls(X,N,groups,r):
    tree=cKDTree(X);ib=np.arange(len(X));defects=[];worst=[]
    for sign in (-1,1):
        dist,idx=tree.query(X+sign*r*N,k=2,workers=1)
        take=(idx[:,0]==ib).astype(int);j=idx[ib,take];d=dist[ib,take]
        gap=(r-d)/r;k=int(np.argmax(gap));defects.append(gap)
        worst.append(dict(sign=sign,relative_penetration=float(gap[k]),physical_penetration=float(r-d[k]),
                          source=groups[k],target=groups[j[k]],indices=[k,int(j[k])],
                          source_position=X[k].tolist(),target_position=X[j[k]].tolist(),
                          chord=float(norm(X[k]-X[j[k]]))))
    return defects,worst


def rows(shape,hard,shift,design_radius=None):
    g=physical(shape);X,N,groups,D,meta=sample_cloud(shape,g,hard,shift)
    r=max(D/10.,design_radius or 0.);B=1/r
    prof=shape['physical'];pr,v,a=prof.T;p=np.maximum(pr,.03)
    f0,f1=(m['curvature'] for m in shape['meridians']);z=shape['z_on_nodes']
    eligible=f0*f1>0;positive=(a<0)&eligible
    h=np.sign(f0)*(B*p-a/B)/2;d=(B*p+a/B)/2
    common=p[:,None]*(g['tangents'][1]-g['tangents'][0])-v[:,None]*g['D']
    dn=g['normals'][1]-g['normals'][0]
    rhs=ALPHA*p*d
    issues=dict(nonpositive_radius=.03-pr,
        positive_mirror_radius0=.001-g['X'][0][:,0],positive_mirror_radius1=.001-g['X'][1][:,1],
        slope_axis0=abs(f0)/B-1,slope_axis1=abs(f1)/B-1,
        angular_curvature_axis0=abs(z*f1)/(B*p)-1,angular_curvature_axis1=abs(z*f0)/(B*p)-1,
        gauss_curvature=abs(a)/(p*B**2)-1,
        positive_circle_sign=np.where(eligible,-1.,-a/(p*B**2)),
        quarter_length=norm(g['D'])/(ALPHA*p)-1,
        general_two_column=(two_columns(((p+a/B**2)/2)[:,None]*dn,common)-rhs)/(ALPHA*p),
        positive_two_column=np.where(positive,(two_columns(p[:,None]*dn+h[:,None]*g['D'],common)-rhs)/(ALPHA*p),-1.))
    regular=both_signed(g,np.column_stack((p,v,a)),np.zeros_like(p),B*p)
    active=both_signed(g,np.column_stack((p,v,a)),h,d)
    for name,val in regular.items():
        issues['general_'+name]=val;issues['positive_'+name]=np.where(positive,active[name],-1.)
    # Numerical two-ended Codazzi interval. It is a diagnostic on the sampled
    # hard rims, with the two quadrature estimates retained independently.
    ds=shape['length']/shape['n'];spent=np.r_[0,np.cumsum(ds*(abs(v[:-1])+abs(v[1:]))/2)]
    jl,jr=hard['angular_curvature_moments'];lo=np.maximum(jl-B*spent,jr-B*(spent[-1]-spent))
    hi=np.minimum(jl+B*spent,jr+B*(spent[-1]-spent))
    low=np.where(positive&(f0>0),-a/B,-B*p);high=np.where(positive&(f0<0),a/B,B*p)
    issues['two_rim_Codazzi_interval']=(np.maximum(low,lo)-np.minimum(high,hi))/np.maximum(1.,p*B)
    defects,worst=balls(X,N,groups,r)
    issues['inward_sampled_normal_balls']=defects[0];issues['outward_sampled_normal_balls']=defects[1]
    report=dict(diameter_sample_lower=D,radius=r,B=B,pole_height=hard['nominal_pole']+shift,
        velocity_halfplanes=g['velocity_halfplanes'],axis_nodal_angle_lift_step=g['max_angle_panel_turn'],signed_assumption='Two true Cartesian mirrors lead to the preserved registered regular pole.',
        diameter_site=meta,normal_ball_witnesses=worst,ball_sample_count=len(X),
        minimum_curve_radius=float(min(np.min(v[:,i]) for i,v in enumerate(g['X']))),
        minimum_p=float(pr.min()),K_abs_max=float(np.max(abs(a)/p)),
        numerical_two_rim_Codazzi_endpoint_moments=[jl,jr])
    return issues,report
