"""Complete signed material and physical differential of one actual R860 closed surface."""
import numpy as np
from r860_full_cartesian_trial_and_material_forms import forms
from r851_native_paid_book import aid
from r860_marked_shell_and_world_constraints import TAU,RB,RIM,ZTOP,BOTTOM

def dot(a,b):
    return np.einsum('...i,...i->...',a,b)

def dprod(dx,x):
    return np.einsum('...ik,...i->...k',dx,x)

def unit(x):
    n=np.linalg.norm(x)
    return x/n if n else np.zeros_like(x)

def positive(x):
    # C1 piecewise rational positive-part square; derivative stays <=1.
    a=np.maximum(0.,x)
    return a*a/(1+a)

def dp(x):
    a=np.maximum(0.,x)
    return a*(2+a)/(1+a)**2

def real_forms(F,m,D,changes):
    dF,lm,ld=changes
    ds=dF.shape[-1]
    f=forms(F,m,D,TAU);a,b,aa,ab,bb=F[1:6]
    da,db,daa,dab,dbb=dF[1:6]
    n=f['n']
    u=np.cross(np.moveaxis(da,-1,-2),b[...,None,:])+np.cross(a[...,None,:],np.moveaxis(db,-1,-2))
    u=np.moveaxis(u,-2,-1)
    dn=(u-n[...,None]*dprod(u,n)[...,None,:])/f['area'][...,None,None]
    lhs=(2*dprod(da,a),dprod(da,b)+dprod(db,a),2*dprod(db,b))
    rhs=tuple(dprod(dn,old)+dprod(dnew,n) for old,dnew in ((aa,daa),(ab,dab),(bb,dbb)))
    factors=(m*m,m*D,D*D)
    ldims=(2*lm,lm+ld,2*ld)
    def scaled(value,delta):
        return np.stack([dx/fac[:,None,None]-value[...,j,None]*l[:,None,:]
                         for j,(dx,fac,l) in enumerate(zip(delta,factors,ldims,strict=True))],axis=2)
    dh=scaled(f['h'],lhs);dk=scaled(f['k'],rhs)
    gram=dh.copy();gram[:,:,1]*=np.sqrt(2.)
    dmins=[]
    for sg in (-1,1):
        a=f['h']+sg*TAU*f['k'];da=dh+sg*TAU*dk
        det=(da[:,:,0]*a[:,:,2,None]+da[:,:,2]*a[:,:,0,None]-2*da[:,:,1]*a[:,:,1,None])
        dmins.append(np.stack([da[:,:,0],da[:,:,2],det],axis=2))
    dmins=np.stack(dmins)
    return f,gram,dmins,dn

def selector(geometry):
    m0,m1=geometry['mesh'],geometry['opposite_mesh']
    Dkey=max(geometry['diameter'],key=lambda k:geometry['diameter'][k][0][0])
    D=geometry['diameter'][Dkey][0]
    sample=max(geometry['quarter_witnesses'],key=lambda a:a['distance'])
    direction=0 if sample['phase']==0 else 1
    target=(m1,m0)[direction]
    l=m0['label'];start=m0['active_offset'];size=np.prod(m0['active_shape'])
    def pin(mesh,i):
        info=dict(P=mesh['points'][i],N=mesh['normals'][i],i=int(i),local=None,phase=mesh['phase'])
        if start<=i<start+size:
            source_id=int(mesh['permutation'][i]) if 'permutation' in mesh else i
            info['local']=int(source_id-start)
        return info
    pairs=[dict(src=pin(m0,a[1]),dest=pin(m0,a[2]),sign=a[3]) for a in geometry['ordered_nodes']['peak']]
    witness=dict(src=pin((m0,m1)[direction],sample['index']),dest=[pin(target,int(j)) for j in target['faces'][sample['opposite_face']]],
                 bary=sample['bary'])
    rr=np.r_[RB,m0['profile']['radial']];zz=np.r_[ZTOP,m0['profile']['height']]
    hr=np.r_[0.,m0['profile']['nr']];hz=np.r_[1.,m0['profile']['nz']]
    rev=[]
    for name,item in sorted(geometry['revolved'].items()):
        result=dict(name=name,src=pin(m0,item['active']),sign=item.get('sign',1.))
        if 'circle' in item:
            j=item['circle'];result['circle']=[rr[j],zz[j],hr[j],hz[j]]
        rev.append(result)
    return dict(diameter=[Dkey,pin(m0,D[1]),pin(m0,D[2])],nodes=pairs,witness=witness,revolved=rev,
                bottom_outer=rr[-1],original_shape=m0['active_shape'],t_pin=aid(m0['material_t']),phi_pin=aid(m0['material_phi']),original_mesh_counts=[len(l),len(m0['faces'])])

class Features:
    """Freeze original material indices, face and supporting barycentric values for the Jacobian.
    Candidate qualification always queries the complete new surface and reselects its extrema.
    """
    def __init__(self,F,normal,dF,dnormal):
        self.P=F[0].reshape(-1,3);self.N=normal.reshape(-1,3)
        self.dP=dF[0].reshape((len(self.P),3,dF.shape[-1]))
        self.dN=dnormal.reshape(self.dP.shape)
        self.dim=dF.shape[-1]

    def point(self,p):
        j=p['local']
        if j is None:
            zero=np.zeros((3,self.dim))
            return p['P'],p['N'],zero,zero
        a=p['phase'];ca=np.cos(a);sa=np.sin(a)
        R=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1.]])
        return R@self.P[j],R@self.N[j],R@self.dP[j],R@self.dN[j]

    def raw(self,S):
        vals=[];dvals=[]
        def append(y,dy):vals.append(float(y));dvals.append(dy)
        def rz(x,dx):
            return np.asarray([np.linalg.norm(x[:2]),x[2]]),np.stack((unit(x[:2])@dx[:2],dx[2]))
        mode,p,q=S['diameter']
        x,_,dx,_=self.point(p);y,_,dy,_=self.point(q)
        if mode=='mixed_all_azimuth':
            x,dx=rz(x,dx);y,dy=rz(y,dy)
            y=y*np.array([-1,1]);dy=dy*np.array([[-1],[1]])
        d=x-y;diam=np.linalg.norm(d);dd=unit(d)@(dx-dy)
        append(.03*diam/TAU-1,.03*dd/TAU)
        w=S['witness']
        x,_,dx,_=self.point(w['src'])
        r=x.copy();dr=dx.copy()
        for wt,f in zip(w['bary'],w['dest'],strict=True):
            y,_,dy,_=self.point(f);r-=wt*y;dr-=wt*dy
        gap=np.linalg.norm(r);dg=unit(r)@dr
        append(.3-gap/diam,-dg/diam+gap*dd/(diam*diam))
        for pair in S['nodes']:
            x,n,dx,dn=self.point(pair['src']);y,_,dy,_=self.point(pair['dest'])
            u=y-x;du=dy-dx;den=u@u
            if den<1e-25:raise ValueError('coincident frozen physical samples')
            z=2*TAU*pair['sign']*(n@u)/den
            dz=(2*TAU*pair['sign']*(u@dn+n@du)-2*z*(u@du))/den
            append(z-1,dz)
        for v in S['revolved']:
            name=v['name'];sg=v['sign'];x,n,dx,dn=self.point(v['src'])
            if name.startswith('active_'):
                x=x+sg*TAU*n;dx=dx+sg*TAU*dn
            u,du=rz(x,dx)
            if 'circle' in v:
                rr,zz,hr,hz=v['circle']
                if name.startswith('circle_to'):
                    rr=abs(rr+sg*TAU*hr);zz+=sg*TAU*hz
                off=u-np.array([rr,zz]);radius=TAU
            elif name=='central_marked_disk_sufficient':
                off=u-np.clip(u,[0.,BOTTOM-.000025],[.25,BOTTOM]);radius=2*TAU
            else:
                top='top'in name
                lo,hi=(RB,RIM) if top else (.25,S['bottom_outer'])
                z=ZTOP if top else BOTTOM
                if not name.startswith('active_'):z+=sg*TAU*(1 if top else -1)
                off=np.array([u[0]-np.clip(u[0],lo,hi),u[1]-z]);radius=TAU
            append(1-(off@off)/(radius*radius),-2*(off@du)/(radius*radius))
        return np.asarray(vals),np.asarray(dvals)

def rows(trial,q,selected,ids=(),vector=None,field=None):
    if selected['t_pin']!=aid(trial.t) or selected['phi_pin']!=aid(trial.phi):
        raise ValueError('different complete world mesh material labels in the physical Jacobian')
    F,m,D=trial.read(q) if field is None else field
    ids=list(ids)
    if vector is not None:
        if ids:raise ValueError('single full direction or a complete block of columns required')
        active=np.flatnonzero(np.asarray(vector)!=0.)
        # Sum the true physical directions before differentiating nonlinear rows.
        dF=np.zeros(F.shape+(1,));lm=np.zeros((len(m),1));ld=lm.copy()
        for i in active:
            z=trial.basis(i);label=trial.labels[i]
            if z is None:
                (lm if label[1]==0 else ld)[:,0]+=vector[i]*trial.dt[:,label[2]]
            else:
                c,b=z;dF[...,c,0]+=vector[i]*b
        change=dF,lm,ld
    else:
        change=trial.directions(ids,orders=tuple(range(7)))
    f,J,dmins,dn=real_forms(F,m,D,change)
    nr,lenphi=F.shape[1:3]
    widths=np.diff(trial.t)
    if np.any(widths<=0) or len(widths)<1:raise ValueError('nonincreasing true radial integration nodes')
    rad=np.r_[widths[0],widths[1:]+widths[:-1],widths[-1]]/2
    # Fixed quadrature of pulling the prescribed parameter-domain measure back
    # to the working rows, independent of search coordinates.
    weight=np.sqrt(rad/lenphi)[:,None,None]
    dv=change[0].shape[-1]
    feat=Features(F,f['n'],change[0],dn)
    v,dv0=feat.raw(selected)
    minors=f['signed_form_minors']
    b=np.r_[(weight*f['gram']).ravel(),(weight*positive(-minors)).ravel(),positive(v)]
    J=np.concatenate(((weight[...,None]*J).reshape((f['gram'].size,dv)),
             (-weight[...,None]*dp(-minors)[...,None]*dmins).reshape((minors.size,dv)),
             dp(v)[:,None]*dv0),axis=0)
    return b,J,dict(eta=float(f['eta'].max()),minors=float(minors.min()),physical_features=v,
                    curvature=float(np.maximum(-f['klo'],f['khi']).max()))
