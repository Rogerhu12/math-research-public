"""R901. All physical rows in the actual deeper world and an independent finite two-pose secant."""
import numpy as np
from r851_native_paid_book import aid
from r860_all_physical_gram_curvature_and_geometry_columns import Features as OriginalFeatures,unit
from r860_all_physical_gram_curvature_and_geometry_columns import selector as inherited_selector,dp,positive
from r862_finite_secant_of_every_physical_row import Pair,pair,stack,dot,cross,length,rotate,clip,positive as pair_positive
from r862_two_real_signed_worlds_at_the_original_material_labels import raw,target,evaluate_table,relative
from r876_positive_C2_speed_and_C3_Cartesian_preparation import REAL
from r901_deeper_stationary_closure_and_actual_world_mesh import CLOSURE,TAU,RB,RIM,ZTOP,BOTTOM


def selector(geometry):
    if geometry['mesh'].get('stationary_identity')!=CLOSURE:
        raise ValueError('old physical geometry cannot provide stationary selectors')
    return dict(inherited_selector(geometry),stationary_identity=CLOSURE)


class Features(OriginalFeatures):
    def raw(self,S):
        if S.get('stationary_identity')!=CLOSURE:raise ValueError('wrong normal-ball feature family')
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


def physical_rows(lattice,F,m,D,selected,delta=None):
    import numpy as np
    from r851_native_paid_book import aid
    from r860_all_physical_gram_curvature_and_geometry_columns import real_forms,positive,dp
    if selected['t_pin']!=aid(lattice.t) or selected['phi_pin']!=aid(lattice.phi):
        raise ValueError('physical selectors refer to other material nodes')
    if delta is None:
        delta=(np.empty(F.shape+(0,)),np.empty((len(m),0)),np.empty((len(m),0)))
    f,J,dmin,dn=real_forms(F,m,D,delta);nd=delta[0].shape[-1]
    obs,do=Features(F,f['n'],delta[0],dn).raw(selected)
    widths=np.diff(lattice.t)
    wr=np.r_[widths[0],widths[1:]+widths[:-1],widths[-1]]/2
    weight=np.sqrt(wr/len(lattice.phi))[:,None,None]
    minors=f['signed_form_minors']
    b=np.r_[(weight*f['gram']).ravel(),(weight*positive(-minors)).ravel(),positive(obs)]
    J=np.concatenate(((weight[...,None]*J).reshape(f['gram'].size,nd),
                      (-weight[...,None]*dp(-minors)[...,None]*dmin).reshape(minors.size,nd),dp(obs)[:,None]*do))
    return b,J,dict(eta=float(f['eta'].max()),raw_features=obs,minimum_signed_minor=float(minors.min()))


def feature_column(grid,F,dF,selected):
    if selected['t_pin']!=aid(grid.t) or selected['phi_pin']!=aid(grid.phi):
        raise ValueError('physical feature derivative uses different registered nodes')
    a,b=F[1:3];da,db=dF[1:3]
    w=np.cross(a,b);area=np.linalg.norm(w,axis=-1)
    if np.any(area<=0):raise ArithmeticError('singular surface in stationary-feature derivative')
    n=w/area[...,None]
    wprime=np.cross(da,b)+np.cross(a,db)
    nprime=(wprime-n*np.sum(n*wprime,axis=-1)[...,None])/area[...,None]
    values,delta=Features(F,n,dF[...,None],nprime[...,None]).raw(selected)
    return (dp(values)[:,None]*delta)[:,0]


def material_rows(t,F,m,D,selected):
    if selected.get("stationary_identity")!=CLOSURE:raise ValueError("different stationary profile in signed pair")
    a,b,aa,ab,bb=(F[i] for i in range(1,6))
    n=cross(a,b);area=length(n)
    if min(np.min(area.lo),np.min(area.hi))<=1e-12:raise ValueError('singular physical endpoint')
    n=n/area[...,None]
    m=m[:,None];D=D[:,None]
    h=[dot(a,a)/(m*m),dot(a,b)/(m*D),dot(b,b)/(D*D)]
    k=[dot(n,aa)/(m*m),dot(n,ab)/(m*D),dot(n,bb)/(D*D)]
    gram=stack((h[0]-1,np.sqrt(2.)*h[1],h[2]-1))
    delta=np.diff(t);wt=np.sqrt(np.r_[delta[0],delta[1:]+delta[:-1],delta[-1]]/(2*F.lo.shape[2]))[:,None,None]
    slabs=[gram*wt]
    for sign in (-1,1):
        e,f,g=[x+sign*TAU*y for x,y in zip(h,k,strict=True)]
        slabs.append(pair_positive(-stack((e,g,e*g-f*f)))*wt)
    P=F[0].reshape(-1,3);N=n.reshape(-1,3)
    def point(mark):
        idx=mark['local']
        if idx is None:return pair(mark['P']),pair(mark['N'])
        return rotate(P[idx],mark['phase']),rotate(N[idx],mark['phase'])
    def rz(x):return stack((length(x[:2]),x[2]))
    mode,a,b=selected['diameter']
    x,_=point(a);y,_=point(b)
    if mode=='mixed_all_azimuth':x,y=rz(x),rz(y)*np.array([-1.,1.])
    diam=length(x-y);features=[.03*diam/TAU-1]
    w=selected['witness'];x,_=point(w['src'])
    for alpha,mk in zip(w['bary'],w['dest'],strict=True):
        y,_=point(mk);x=x-alpha*y
    features.append(.3-length(x)/diam)
    for q in selected['nodes']:
        x,n=point(q['src']);y,_=point(q['dest']);u=y-x;den=dot(u,u)
        if min(den.lo,den.hi)<1e-25:raise ValueError('coincident physical samples')
        features.append(2*TAU*q['sign']*dot(n,u)/den-1)
    for q in selected['revolved']:
        name=q['name'];x,n=point(q['src']);sign=q['sign']
        if name.startswith('active_'):x=x+sign*TAU*n
        u=rz(x);radius=TAU
        if 'circle' in q:
            rr,z,nr,nz=q['circle']
            if name.startswith('circle_to'):rr,z=abs(rr+sign*TAU*nr),z+sign*TAU*nz
            off=u-np.asarray([rr,z])
        elif name=='central_marked_disk_sufficient':
            off=u-stack((clip(u[0],0.,.25),clip(u[1],BOTTOM-.000025,BOTTOM)));radius=2*TAU
        else:
            top='top' in name;lo,hi=(RB,RIM) if top else (.25,selected['bottom_outer'])
            z=ZTOP if top else BOTTOM
            if not name.startswith('active_'):z+=sign*TAU*(1 if top else -1)
            off=stack((u[0]-clip(u[0],lo,hi),u[1]-z))
        features.append(1-dot(off,off)/(radius*radius))
    slabs.append(pair_positive(stack(features)))
    return Pair(*(np.concatenate([getattr(y,k).reshape(-1) for y in slabs]) for k in ('lo','hi','d')))


def physical_secant(reader,minus,plus,h,control,selected,actual_rows):
    w=reader.world;g=reader.grid
    if selected['t_pin']!=aid(g.t) or selected['phi_pin']!=aid(g.phi):
        raise ValueError('selected operands are on other material labels')
    lo,hi=map(lambda q:np.asarray(q,dtype=REAL),(minus,plus))
    if not control['regular']:return dict(regular=False,reason='changed registered full-circle branch')
    m,D,_=target(g,lo,hi,REAL(h))
    F=raw(g,lo,hi,REAL(h))
    center=w.anchor_field(g)
    # Use the identical fixed physical center. Evaluate only the raw parameter
    # increments to avoid subtracting two nearby raw world positions.
    zero=raw(g,np.asarray(w.anchor,dtype=REAL),np.asarray(w.anchor,dtype=REAL),REAL(1))
    base=w.state(w.anchor)['coeff']
    a,b,c=control['coeff']
    changes=Pair(evaluate_table(w.t,a-base,g),evaluate_table(w.t,b-base,g),evaluate_table(w.t,c,g))
    F=F-pair(zero.lo)+pair(center['physical'])+changes
    rows=material_rows(g.t,F,m,D,selected)
    comparisons=[]
    for x,endpoint,out,mv,Dv,baseline in zip((minus,plus),(F.lo,F.hi),(rows.lo,rows.hi),
                (m.lo,m.hi),(D.lo,D.hi),actual_rows,strict=True):
        actual=reader.field(x)
        comparisons.append(dict(row_relative=relative(out,baseline),
            physical_seven_relative=[relative(jj,nn) for jj,nn in zip(endpoint,actual['physical'],strict=True)],
            metric_relative=[relative(mv,actual['m']),relative(Dv,actual['D'])]))
    return dict(regular=True,rows=[np.asarray(x,float) for x in (rows.lo,rows.hi)],
                secant=np.asarray(rows.d,float),endpoint_comparisons=comparisons)
