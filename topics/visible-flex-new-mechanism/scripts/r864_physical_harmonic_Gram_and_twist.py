"""Coframe, eikonal, relative lift and three physical metric rows in both directions."""
import numpy as np
from r851_native_paid_book import aid
from r864_fixed_conformal_clock_and_radius import eval_piece
from r864_physical_elliptic_factor_and_shape_responses import actual_metric,conductivity,variation


def positive_chart(space,c,k,scale):
    factor=np.asarray([0.,1.,2*np.pi*k]);a=.75**2/3
    def size(z,angular):
        shape=(space.basis.c.shape[1],2*space.band+1)
        coef=np.asarray(z).reshape(shape)
        wave=space.basis.derivative(0 if angular else 1).c@coef
        mag=np.hypot(wave[:,1::2],wave[:,2::2])
        if angular:return float(np.max(mag@np.arange(1,space.band+1)))
        return float(np.max(abs(wave[:,0])+np.sum(mag,axis=1)))
    xx,yy=c[:,0],c@factor
    xv=space.reference['increasing_clock_numerical_derivative_floor']-scale*size(xx,False)
    ys=(1-3*a)/(1+a)-scale*size(yy,True)
    xs=scale*size(xx,True);yv=1.875*(np.arcsin(a)+2*np.pi*abs(k))+scale*size(yy,False)
    det=xv*ys-xs*yv if min(xv,ys)>0 else -np.inf
    return dict(whole_chart_determinant_numerical_lower=float(det) if np.isfinite(det) else None,
                whole_raw_radius_increase_lower=xv,whole_angular_increase_lower=ys,
                full_numerical_degree_guard=bool(det>0),conversion_and_rounding_certified=False)


def unrestricted_degree(space,c,k,scale,initial=12,depth=7,limit=60000):
    simple=positive_chart(space,c,k,scale)
    if simple['full_numerical_degree_guard']:return dict(simple,method='separated sufficient estimates')
    mode=np.arange(1,space.band+1);a=.75**2/3;span=np.arcsin(a)+2*np.pi*abs(k)
    def bound(co,i,j):
        n=space.basis.c.shape[1];raw=space.basis.derivative(i).c@co.reshape(n,-1)
        mag=np.hypot(raw[:,1::2],raw[:,2::2]);base=abs(raw[:,0]) if not j else 0.
        return float(np.max(base+mag@(mode**j)))
    x=c[:,0];y=c[:,1]+2*np.pi*k*c[:,2]
    x0=space.reference
    XV=np.max(abs(x0['clock_derivative_ranges']))+scale*bound(x,1,0)
    XVV=np.max(abs(x0['clock_second_ranges']))+scale*bound(x,2,0)
    XS=scale*bound(x,0,1);XVS=scale*bound(x,1,1);XSS=scale*bound(x,0,2)
    YV=1.875*span+scale*bound(y,1,0);YVV=6*span+scale*bound(y,2,0)
    YS=1+4*a/(1-a)+scale*bound(y,0,1)
    YVS=1.875*4*a/(1-a)+scale*bound(y,1,1);YSS=16*a/(1-a)**2+scale*bound(y,0,2)
    Lv=XVV*YS+XV*YVS+XVS*YV+XS*YVV
    Ls=XVS*YS+XV*YSS+XSS*YV+XS*YVS
    v=np.linspace(0,1,initial+1);s=np.linspace(0,2*np.pi,initial+1)
    stack=[(v[i],v[i+1],s[j],s[j+1],0) for i in range(initial) for j in range(initial)]
    minimum=np.inf;paid=0;reason='whole rectangle covered';witness=None
    while stack:
        batch=[stack.pop() for _ in range(min(160,len(stack)))]
        mid=np.array([[(a+b)/2,(u+w)/2] for a,b,u,w,_ in batch]);vr,ar=mid.T
        vv=space.lifts(vr,ar,1,0)+scale*space.row(vr,ar,1,0)@c
        ss=space.lifts(vr,ar,0,1)+scale*space.row(vr,ar,0,1)@c
        ds=ss[:,1]+2*np.pi*k*ss[:,2];dv=vv[:,1]+2*np.pi*k*vv[:,2]
        det=vv[:,0]*ds-ss[:,0]*dv;paid+=len(batch)
        for (a,b,u,w,lev),z in zip(batch,det,strict=True):
            floor=z-Lv*(b-a)/2-Ls*(w-u)/2
            if floor>0:minimum=min(minimum,floor);continue
            if z<=0 or lev>=depth or paid>=limit:
                reason='observed nonpositive determinant' if z<=0 else 'budgeted full-domain lower bound unresolved'
                witness=[a,b,u,w,float(z)];break
            if Lv*(b-a)>=Ls*(w-u):
                m=(a+b)/2;stack.extend([(a,m,u,w,lev+1),(m,b,u,w,lev+1)])
            else:
                m=(u+w)/2;stack.extend([(a,b,u,m,lev+1),(a,b,m,w,lev+1)])
        if witness is not None:break
    return dict(method='unrestricted sign of full two-dimensional determinant',evaluated_boxes=paid,
                full_numerical_degree_guard=witness is None,whole_chart_determinant_numerical_lower=
                float(minimum) if witness is None else None,reason=reason,first_unresolved=witness,
                conversion_and_rounding_certified=False)


def at(space,c,dc,scale,v,s,k,i=0,j=0,side='right'):
    # The linear combination retains the entire finite unit-lift field, including
    # its fixed hard extension, with a separately scaled free correction.
    q=space.row(v,s,i,j,side);b=space.lifts(v,s,i,j,side)
    val=b+scale*(q@c);dval=scale*np.einsum('nm,mfp->nfp',q,dc,optimize=True)
    return np.column_stack([val[:,0],val[:,1]+2*np.pi*k*val[:,2]]),np.stack(
            [dval[:,0],dval[:,1]+2*np.pi*k*dval[:,2]],axis=1)


def material_radius(reference,x):
    lo=np.min(x);hi=np.max(x);B=reference['B'];eps=64*np.finfo(float).eps*max(1.,B)
    if lo< -eps or hi>B+eps:raise ValueError('finite physical potential outside target')
    t=np.clip(x,0,B)
    R=eval_piece(reference['x'],reference['radius_controls'],t)
    D=eval_piece(reference['x'],reference['radius_controls'],t,1)
    return R,D


def physical_rows(book,space,world,q,c,dc,scale,r,s,k,cols):
    v=np.repeat(r,len(s));phi=np.tile(s,len(r))
    Y=actual_metric(book,world,q,r,s,[]);A,hi,area=conductivity(Y)
    dY=actual_metric(book,world,q,r,s,cols) if cols else np.empty(Y.shape+(0,))
    dA=variation(Y,dY,A,hi,area)
    hY=np.einsum('naip,nbi->nabp',dY,Y,optimize=True)
    dh=hY+hY.swapaxes(1,2)
    value,dvalue=at(space,c,dc,scale,v,phi,k)
    vv,dvv=at(space,c,dc,scale,v,phi,k,1,0)
    ss,dss=at(space,c,dc,scale,v,phi,k,0,1)
    # rows are raw derivative directions, last index selects potential x or y.
    grad=np.stack([vv,ss],axis=1);dg=np.stack([dvv,dss],axis=1)
    x,y=grad[:,:,0],grad[:,:,1];dx,dy=dg[:,:,0],dg[:,:,1]
    ax=np.einsum('nab,nb->na',A,x)
    dax=np.einsum('nabp,nb->nap',dA,x)+np.einsum('nab,nbp->nap',A,dx)
    co=y+np.stack([ax[:,1],-ax[:,0]],axis=1)
    dco=dy+np.stack([dax[:,1],-dax[:,0]],axis=1)
    gx=np.einsum('nab,nb->na',hi,x)
    g2=np.sum(x*gx,axis=1)
    dg2=2*np.einsum('nap,na->np',dx,gx)-np.einsum('na,nabp,nb->np',gx,dh,gx,optimize=True)
    radius,Rx=material_radius(space.reference,value[:,0])
    dR=Rx[:,None]*dvalue[:,0]
    e=radius**2*g2-1;de=radius[:,None]**2*dg2+2*(radius*g2)[:,None]*dR
    det=x[:,0]*y[:,1]-x[:,1]*y[:,0]
    ddet=dx[:,0]*y[:,1,None]+x[:,0,None]*dy[:,1]-dx[:,1]*y[:,0,None]-x[:,1,None]*dy[:,0]
    if np.min(det)<=0:raise ValueError('folded observed physical harmonic chart')
    # These are the actual marked-world columns divided by the finite R at this point.
    comb=np.stack([np.stack([y[:,1],-y[:,0]],axis=1),np.stack([-x[:,1],x[:,0]],axis=1)],axis=1)
    dcomb=np.stack([np.stack([dy[:,1],-dy[:,0]],axis=1),np.stack([-dx[:,1],dx[:,0]],axis=1)],axis=1)
    den=det*radius
    frame=np.einsum('nka,nai->nki',comb,Y)/den[:,None,None]
    dframe=(np.einsum('nkap,nai->nkip',dcomb,Y)+np.einsum('nka,naip->nkip',comb,dY))/den[:,None,None,None]
    dframe-=frame[...,None]*(ddet/det[:,None]+dR/radius[:,None])[:,None,None,:]
    g=frame@frame.transpose(0,2,1)-np.eye(2);sym=np.einsum('nkip,nli->nklp',dframe,frame)
    dgram=sym+sym.swapaxes(1,2)
    R=np.column_stack([e,co,g[:,0,0],g[:,0,1],g[:,1,1]])
    J=np.concatenate([de[:,None],dco,dgram[:,0,0,None],dgram[:,0,1,None],dgram[:,1,1,None]],axis=1)
    cf=np.einsum('na,nab,nb->n',co,hi,co);delta=np.sqrt(np.maximum(cf,0)/np.maximum(g2,1e-300))
    metrics=np.max(abs(np.linalg.eigvalsh(g)),axis=1)
    j=int(np.argmax(metrics))
    # Charges include both full lifted boundary derivatives and the constant twist.
    # beta_v=-ax_s; a true path integral is approximated independently on s=0.
    return dict(R=R,J=J,det=det,delta=delta,scaled_eikonal=e,actual_Gram=g,beta=np.stack([-ax[:,1],ax[:,0]],axis=1),
                dbeta=np.stack([-dax[:,1],dax[:,0]],axis=1),lift=value,native_parameter=np.stack([v,phi],axis=1),
                peak=dict(eta=float(metrics[j]),v=float(v[j]),s=float(phi[j]),minimum_det=float(np.min(det)),
                          maximum_coframe_ratio=float(np.max(delta)),max_eikonal=float(np.max(abs(e)))))


def twist_quadrature(book,space,world,q,c,dc,rad,w,cols,k):
    # The measured period comes from the original base PDE, before any damping
    # of the open chart used to realize a numerical off-solution physical body.
    r=np.asarray(rad);s=np.array([0.]);Y=actual_metric(book,world,q,r,s,[]);A,hi,area=conductivity(Y)
    dY=actual_metric(book,world,q,r,s,cols) if cols else np.empty(Y.shape+(0,));dA=variation(Y,dY,A,hi,area)
    zeros=np.zeros_like(r);vx,dvx=at(space,c,dc,1.,r,zeros,k,1);sx,dsx=at(space,c,dc,1.,r,zeros,k,0,1)
    gx=np.stack([vx[:,0],sx[:,0]],axis=1);dg=np.stack([dvx[:,0],dsx[:,0]],axis=1)
    Axs=np.einsum('nb,nb->n',A[:,1],gx)
    dAxs=np.einsum('nbp,nb->np',dA[:,1],gx)+np.einsum('nb,nbp->np',A[:,1],dg)
    return float(-w@Axs-2*np.pi*k),-w@dAxs


def unrepaired_rows(book,space,world,q,c,dc,r,s,k,cols):
    # The uncontracted Galerkin fields keep their original coframe, eikonal
    # and overshoot rows, even if their Jacobian changes sign on this candidate.
    v=np.repeat(r,len(s));p=np.tile(s,len(r))
    Y=actual_metric(book,world,q,r,s,[]);A,hi,area=conductivity(Y)
    dY=actual_metric(book,world,q,r,s,cols) if cols else np.empty(Y.shape+(0,));dA=variation(Y,dY,A,hi,area)
    x,dx=at(space,c,dc,1.,v,p,k);x=x[:,0];dx=dx[:,0]
    a,da=at(space,c,dc,1.,v,p,k,1);b,db=at(space,c,dc,1.,v,p,k,0,1)
    v1=np.stack([a[:,0],b[:,0]],axis=1);v2=np.stack([a[:,1],b[:,1]],axis=1)
    dv1=np.stack([da[:,0],db[:,0]],axis=1);dv2=np.stack([da[:,1],db[:,1]],axis=1)
    tv=np.einsum('nab,nb->na',hi,v1);g2=np.sum(v1*tv,axis=1)
    dh=np.einsum('naip,nbi->nabp',dY,Y,optimize=True);dh=dh+dh.swapaxes(1,2)
    dg2=2*np.einsum('na,nap->np',tv,dv1)-np.einsum('na,nabp,nb->np',tv,dh,tv,optimize=True)
    ax=np.einsum('nab,nb->na',A,v1)
    dax=np.einsum('nabp,nb->nap',dA,v1)+np.einsum('nab,nbp->nap',A,dv1)
    cut=np.clip(x,0.,space.B);R,Rx=material_radius(space.reference,cut)
    # A positive C1 continuation has this endpoint logarithmic slope.
    # Both outside-distance rows and the actual extrema are retained.
    slope=Rx/R;R=R*np.exp((x-cut)*slope)
    Rx=np.where((x<0)|(x>space.B),R*slope,Rx)
    e=R**2*g2-1;de=R[:,None]**2*dg2+2*(R*Rx*g2)[:,None]*dx
    co=v2+np.stack([ax[:,1],-ax[:,0]],axis=1);dco=dv2+np.stack([dax[:,1],-dax[:,0]],axis=1)
    low=np.minimum(x,0.);high=np.maximum(x-space.B,0.)
    # Squared positive parts have a unique first derivative also at a hard rim.
    raw=np.column_stack([e,co,low**2,high**2])
    op=np.concatenate([de[:,None],dco,(2*low[:,None]*dx)[:,None],(2*high[:,None]*dx)[:,None]],axis=1)
    return dict(rows=raw,columns=op,potential_range=[float(np.min(x)),float(np.max(x))],
                full_cross_jacobian=a[:,0]*b[:,1]-a[:,1]*b[:,0],coframe=co,
                beta=np.stack([-ax[:,1],ax[:,0]],axis=1))
