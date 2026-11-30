"""Analytic signed strain, curvature and contact directions for one actual physical pose-blended surface."""
from functools import lru_cache
import numpy as np
from scipy.spatial import cKDTree
from scipy.special import expit
from r938_registered_darboux_shooting_and_true_enneper_frames import gram_radius
from r938_periodic_spatial_pose_blend_and_cartesian_six_jets import six,weights,model,bank,columns,mesh_data,L,EPS

TAU=.12


def operands(s,p,q,cols):
    body=six(s,p,q).reshape(6,-1,3)
    variations=np.stack([six(s,p,q,np.eye(36)[j]).reshape(6,-1,3) for j in cols],axis=-1) if cols else np.zeros(body.shape+(0,))
    D=np.repeat(gram_radius(s)[0],len(p))[:,None]
    x,t,v,ss,sp,pp=body;dx,dt,dv,dss,dsp,dpp=variations
    v=v/D;dv=dv/D[:,:,None];sp=sp/D;dsp=dsp/D[:,:,None];pp=pp/D**2;dpp=dpp/D[:,:,None]**2
    cross=np.cross(t,v);area=np.linalg.norm(cross,axis=1)
    if not np.isfinite(area).all() or np.min(area)<1.e-10:raise ValueError('degenerate sampled registered pose-blend')
    n=cross/area[:,None]
    dc=np.cross(np.moveaxis(dt,1,2),v[:,None,:])+np.cross(t[:,None,:],np.moveaxis(dv,1,2))
    dn=np.moveaxis(dc-n[:,None,:]*np.einsum('nij,nj->ni',dc,n)[:,:,None],2,1)/area[:,None,None]
    def dot(a,b):return np.einsum('ij,ij->i',a,b)
    def d(a,b):return np.einsum('ni,nik->nk',a,b)
    G=np.stack((dot(t,t),dot(t,v),dot(v,v)),axis=1)
    dG=np.stack((2*d(t,dt),d(v,dt)+d(t,dv),2*d(v,dv)),axis=1)
    II=np.stack((dot(ss,n),dot(sp,n),dot(pp,n)),axis=1)
    dII=np.stack([d(y,dn)+d(n,dy) for y,dy in ((ss,dss),(sp,dsp),(pp,dpp))],axis=1)
    return x,dx,n,dn,G,dG,II,dII,area


def sym(a):
    return np.stack((a[:,0],a[:,1],a[:,1],a[:,2]),axis=1).reshape(-1,2,2)


@lru_cache(maxsize=24)
def reference(skey,pkey):
    s=np.frombuffer(skey,dtype='<f8');p=np.frombuffer(pkey,dtype='<f8');m=model()[0]
    _,_,M,_,_,_,_,F=bank(pkey)
    i=np.clip(np.searchsorted(m.edges,s,side='right')-1,0,len(m.ds)-1);f=((s-m.edges[i])/m.ds[i])[:,None,None,None]
    V=(1.-f)*F[0,i,:,:,:2]+f*F[0,i+1,:,:,:2]
    T=V[:,:,:,0];T=T/np.linalg.norm(T,axis=-1)[:,:,None]
    B=V[:,:,:,1];B=B-np.sum(B*T,axis=-1)[:,:,None]*T;B=B/np.linalg.norm(B,axis=-1)[:,:,None]
    V=np.stack((T,B),axis=-1)
    return V,M[0][None]@V


def drift(s,p,q,cols):
    sk=columns(s);pk=columns(p);V,MV=reference(sk,pk)
    delta=weights(q,s,p)[0][:,:,None,None];PV=V+delta*MV
    D=gram_radius(s)[0][:,None,None];Y=six(s,p,q);J=np.stack((Y[1],Y[2]/D),axis=-1)
    H=J-PV;dH=[]
    for j in cols:
        d=np.eye(36)[j];dw=weights(q,s,p,d)[0][:,:,None,None]
        dY=six(s,p,q,d);dH.append(np.stack((dY[1],dY[2]/D),axis=-1)-dw*MV)
    error=np.linalg.norm(H,ord=2,axis=(-2,-1))
    loss=np.linalg.norm(PV.swapaxes(-1,-2)@PV-np.eye(2),ord=2,axis=(-2,-1))
    bound=loss+2*np.linalg.norm(PV,ord=2,axis=(-2,-1))*error+error**2
    actual=np.linalg.norm(J.swapaxes(-1,-2)@J-np.eye(2),ord=2,axis=(-2,-1))
    deficit=np.max(actual-bound)
    if not np.isfinite(bound).all() or deficit>2.e-11*(1.+np.max(actual)):
        raise ArithmeticError('actual physical Gram is outside the direct finite matrix bound')
    jac=np.column_stack([a.ravel() for a in dH]) if dH else np.zeros((H.size,0))
    return H.ravel(),jac,dict(physical_gram=float(actual.max()),direct_matrix_bound=float(bound.max()),
         roundoff_deficit=float(deficit),max_physical_column_error=float(error.max()),no_continuous_certification=True)


def selectors(s,p,q):
    x,dx,n,dn,G,dG,II,dII,area=operands(s,p,q,[])
    eig=np.linalg.eigvalsh(sym(G));tr=(G[:,2]*II[:,0]+G[:,0]*II[:,2]-2*G[:,1]*II[:,1])/area**2
    det=(II[:,0]*II[:,2]-II[:,1]**2)/area**2
    disc=np.sqrt(np.maximum(0.,tr**2/4-det));pc=np.maximum(abs(tr/2+disc),abs(tr/2-disc))
    indices=[];directions=[]
    for sign in (1,-1):
        value,vec=np.linalg.eigh(sym(TAU*sign*II-.985*G))
        for i in np.argsort(value[:,1])[-4:]:
            w=vec[i,:,1];indices.append((int(i),sign));directions.append([w[0]**2,2*w[0]*w[1],w[1]**2])
    pairs=cKDTree(x).query_pairs(2*TAU,output_type='ndarray')
    pairs=np.concatenate((pairs,pairs[:,::-1]),axis=0);tags=[];shorts=[];peak=0.
    if len(pairs):
        i,j=pairs.T;d=x[j]-x[i];sq=np.sum(d*d,axis=1);proj=2*TAU*np.einsum('ij,ij->i',n[i],d)
        far=sq>=1.e-25
        if far.any():
            valid=np.flatnonzero(far);ratio=proj[valid]/sq[valid];peak=float(np.max(abs(ratio)))
            for sign in (1,-1):
                for a in valid[np.argsort(sign*ratio)[-4:]]:
                    tags.append((int(i[a]),int(j[a]),sign,float(sq[a])))
        for k in np.flatnonzero(~far):
            a,b=int(i[k]),int(j[k]);ri,ci=divmod(a,len(p));rj,cj=divmod(b,len(p))
            shorts.append(dict(source=[s[ri],p[ci]],target=[s[rj],p[cj]],distance2=sq[k],
                         reserves=[sq[k]-proj[k],sq[k]+proj[k]]))
            for sign in (1,-1):tags.append((a,b,sign,TAU**2))
    stats=dict(relative_gram=float(np.max(abs(eig-1))),maximum_principal=float(np.max(pc)),ordered_ball_ratio=peak,
               short_ordered_count=len(shorts),short_pairs=shorts,min_relative_area=float(area.min()))
    return (indices,np.asarray(directions),tags),stats


def residual(s,p,q,tags,cols):
    x,dx,n,dn,G,dG,II,dII,area=operands(s,p,q,cols)
    gram=G-np.array([1.,0.,1.]);root=np.sqrt(gram.size)
    vals=[gram.ravel()/root];jac=[dG.reshape(gram.size,len(cols))/root]
    def one(v,z):
        vals.append(np.array([np.logaddexp(0.,15*v)/15]));jac.append((expit(15*v)*z)[None,:])
    indices,rays,chords=tags
    for (i,sign),w in zip(indices,rays,strict=True):
        m=TAU*sign*II[i]-.985*G[i];dm=TAU*sign*dII[i]-.985*dG[i]
        one(w@m,w@dm)
    for i,j,sign,scale in chords:
        d=x[j]-x[i];dd=dx[j]-dx[i]
        v=(2*TAU*sign*(n[i]@d)-.985*(d@d))/scale
        z=(2*TAU*sign*(n[i]@dd+d@dn[i])-1.97*(d@dd))/scale
        one(v,z)
    h,dh,_=drift(s,p,q,cols)
    vals.append(.35*h/np.sqrt(h.size));jac.append(.35*dh/np.sqrt(h.size))
    return np.concatenate(vals),np.concatenate(jac,axis=0)


def screen_ok(new,old):
    return (new['short_ordered_count']<=old['short_ordered_count'] and new['min_relative_area']>1.e-8 and
            new['relative_gram']<=old['relative_gram']*(1.+.01)+1.e-10 and
            new['maximum_principal']<=max(1/TAU,1.015*old['maximum_principal']) and
            new['ordered_ball_ratio']<=max(1.,1.015*old['ordered_ball_ratio']))


def scalar_pointwise(s,p,q):
    """Check the rank-one floor at every interior source mark of the finite surface."""
    raw,delta,_,_=mesh_data(columns(s),columns(p));D=gram_radius(s)[0][:,None,None]
    h0=np.stack((raw[1],raw[2]/D),axis=-1);dh=np.stack((delta[1],delta[2]/D),axis=-1)
    Y=six(s,p,q);J=np.stack((Y[1],Y[2]/D),axis=-1);w=weights(q,s,p)[0]
    ans=[];eye=np.eye(2)
    for i,ss in enumerate(s):
        if not EPS<ss<L-EPS:continue
        for j,pp in enumerate(p):
            d=delta[0,i,j];dmax=np.max(abs(d));H=h0[i,j];A=dh[i,j];v=w[i,j]
            here=float(np.linalg.norm(J[i,j].T@J[i,j]-eye,2))
            row=dict(s=float(ss),phi=float(pp),current_blend=float(v),cartesian_eta=here,delta=d.tolist())
            if dmax==0.:
                h=H+v*A;row['zero_displacement_current_gram']=(h.T@h).tolist()
                ans.append(row);continue
            e=d/dmax;e=e/np.linalg.norm(e)
            a=H-np.outer(e,e@H);b=A-np.outer(e,e@A)
            val,V=np.linalg.eigh(np.stack([x.T@x for x in (a,a+b,a+v*b)]))
            witness=None
            for direction in np.vstack((eye,V.transpose(0,2,1).reshape(-1,2))):
                direction=direction/np.linalg.norm(direction)
                u=a@direction;z=b@direction;sq=z@z
                t=0. if sq==0. else np.clip(-(u@z)/sq,0.,1.)
                m=u+t*z;lower=float(m@m)
                if witness is None or lower>witness[0]:witness=(lower,direction.tolist(),float(t))
            need=abs(1-val[2,-1]);low=1-max(val[0,-1],val[1,-1]);high=witness[0]-1
            if need>here+2.e-10*(1.+here):raise ArithmeticError('pointwise rank-one floor exceeds the measured Gram')
            row.update(projected_squared_maxima=val[:,-1].tolist(),fixed_value_gradient_floor=float(need),
                compression_all_blends=float(low),extension_all_blends=float(high),best_test_vector=witness[1],
                segment_minimizer=witness[2],all_blends_floor=max(0.,float(low),float(high)))
            ans.append(row)
    tested=[r for r in ans if 'all_blends_floor' in r]
    return dict(points=ans,largest_current_floor=max(tested,key=lambda z:z['fixed_value_gradient_floor'],default=None),
        largest_all_blends_floor=max(tested,key=lambda z:z['all_blends_floor'],default=None),
        count=len(ans),zero_displacement_count=len(ans)-len(tested),rigorously_enclosed=False)
