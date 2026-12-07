"""Actual whole-surface geometric loads with an explicit outward normal and moving hard pieces.

Both hard position and hard normal loads are returned, so a rigid moving
receiver participates in every real normal-ball constraint. Diameter is
optional per time: only the initial diameter enters the problem's scale.
The historical radial-length penalty must be disabled for a general common metric.
"""
import numpy as np
from scipy.spatial import ConvexHull,cKDTree,distance
from physical import flat_normals,apply_normal_load,setup_form,actual_eigenpairs,form_load,diameter

def objective(J,guide,hardX,hardN,weights=None,radial_quadrature=None,*,radius,diameter_limit=None,outward_sign=1,focal_growth='quadratic'):
    R=float(radius);LIMIT=None if diameter_limit is None else float(diameter_limit)
    if R<=0 or outward_sign not in (-1,1):raise ValueError('Positive radius and explicit global normal orientation required')
    weight=dict(focal=4.,pencil=2.,rank=1.,ordinary=4.,opposite=3.,diameter=3.,length=0.)
    if weights:weight.update(weights)
    shape=J.shape
    Y=J.reshape(-1,6,3)
    b=np.broadcast_to(guide,shape[:-2]).reshape(-1)
    b=np.maximum(b,.2);sf=np.stack((b*0+1,b*0+1,1/b,b*0+1,1/b,1/(b*b)),1)
    X=Y*sf[:,:,None];n=len(X);N,area=flat_normals(X);N*=outward_sign
    G,II=setup_form(X,N)
    k,V=actual_eigenpairs(X,N,area,II)
    cost=0.;L=np.zeros_like(X);LN=np.zeros_like(N);summary={}
    def rows(unit,diff,key):
        nonlocal cost
        w=weight[key]/len(unit);cost+=.5*w*np.sum(unit**2)
        return w*unit*diff
    summary['kmin']=float(k.min());summary['kmax']=float(k.max())
    summary['max_abs_k']=float(np.max(np.abs(k)))
    summary['min_area_scaled']=float(area.min())
    ii,jj=np.unravel_index(np.argmax(np.abs(k)),k.shape)
    summary['worst_curvature_node']=list(map(int,np.unravel_index(ii,shape[:2])))
    summary['curvature_at_worst']=k[ii].tolist()
    for j in (0,1):
        kr=k[:,j];kbar=np.abs(kr)*R-1
        # asinh tempers singular initial jets, while the feasible set stays exact.
        v=np.maximum(0,kbar)
        if focal_growth=='quadratic':du=rows(v,R*np.sign(kr),'focal')
        elif focal_growth=='asinh':du=rows(np.arcsinh(v),R*np.sign(kr)/np.sqrt(1+v*v),'focal')
        else:raise ValueError('Unknown physical focal penalty')
        form_load(X,N,V[:,:,j],du,-kr,np.ones(n),L,LN)
    for sign in (-1,1):
        eig,Q=np.linalg.eigh(G+sign*R*II)
        val=eig[:,0];eff=np.minimum(0,val)
        du=rows(eff,np.ones(n),'pencil')
        form_load(X,N,Q[:,:,0],du,np.ones(n),np.full(n,sign*R),L,LN)
    vals,Q=np.linalg.eigh(G);mineig=vals[:,0];gap=np.minimum(0,mineig-.040)
    summary['min_scaled_G']=float(mineig.min())
    form_load(X,N,Q[:,:,0],rows(gap,np.ones(n),'rank'),np.ones(n),np.zeros(n),L,LN)
    pos=np.vstack((X[:,0],hardX));nor=np.vstack((N,hardN));I=np.arange(len(pos))
    LP=np.zeros_like(pos);LG=np.zeros_like(pos);tree=cKDTree(pos)
    def add(dst,idx,values):np.add.at(dst,idx,values)
    for sign in (-1,1):
        center=pos+sign*R*nor;ds,other=tree.query(center,k=1)
        delta=center-pos[other]
        val=(R*R-ds*ds)/(2*R);summary['ordinary_'+str(sign)]=float(np.max(val))
        peak=int(np.argmax(val));summary['ordinary_pair_'+str(sign)]=[peak,int(other[peak])]
        lam=rows(np.maximum(val,0),np.ones(len(val)),'ordinary')
        grad=(-lam/R)[:,None]*delta
        LP+=grad;add(LP,other,-grad);LG+=sign*R*grad
    po=pos+R*nor;mi=pos-R*nor
    def opposite(cent,other,sgn):
        ds,j=cKDTree(other).query(cent,k=1);D=cent-other[j]
        val=(4*R*R-ds*ds)/(4*R);grad=(-rows(np.maximum(val,0),np.ones(len(ds)),'opposite')/(2*R))[:,None]*D
        LP[:]+=grad;add(LP,j,-grad);LG[:]+=sgn*R*grad;add(LG,j,sgn*R*grad)
        peak=int(np.argmax(val));summary['opposite_pair_'+str(sgn)]=[peak,int(j[peak])]
        return float(np.max(val))
    summary['opposite_plus']=opposite(po,mi,1);summary['opposite_minus']=opposite(mi,po,-1)
    diameter_sets=[('point_D',pos,0,0),('inside_ball_D',mi,2*R,-R)] if LIMIT is not None else []
    for key,P,extra,normal in diameter_sets:
        i,j,ds,delta,eps=diameter(P,extra,LIMIT)
        summary[key]=float(max(ds)+extra)
        im=int(np.argmax(ds));summary[key+'_pair']=[int(i[im]),int(j[im])]
        # The maximum is over a fixed physical point set, even when its hull changes.
        # Average active supporting pairs at a tie to choose a subgradient.
        margin=float(max(ds)+extra-LIMIT)
        valid=ds>=np.max(ds)-2e-12
        i=i[valid];j=j[valid];ds=ds[valid];delta=delta[valid]
        amount=weight['diameter']*max(margin,0.)/len(i)
        cost+=.5*weight['diameter']*max(margin,0.)**2
        grad=(amount/np.maximum(ds,1e-14))[:,None]*delta
        add(LP,i,grad);add(LP,j,-grad)
        if normal:
            add(LG,i,normal*grad);add(LG,j,-normal*grad)
    if radial_quadrature is not None:
        v1=Y[:,1];v2=Y[:,2];bb=np.maximum(1e-16,np.einsum('ij,ij->i',v2,v2))
        f=np.einsum('ij,ij->i',v1,v2)/bb
        v=v1-f[:,None]*v2;vv=np.linalg.norm(v,axis=1)
        rq=np.asarray(radial_quadrature)[:,None]
        gv=vv.reshape(shape[:2]);length=np.sum(rq*gv,axis=0)
        first=np.linalg.norm(v1,axis=1).reshape(shape[:2])
        summary['orthogonal_meridian_integrals']=[float(length.min()),float(length.mean()),float(length.max())]
        summary['axis_material_lengths']=[float(np.sum(rq[:,0]*first[:,i])) for i in (0,shape[1]//4)]
        shapeE=np.mean(first**2,axis=1)
        shapeF=np.mean(np.einsum('ij,ij->i',v1,v2).reshape(shape[:2]),axis=1)
        shapeG=np.mean(bb.reshape(shape[:2]),axis=1)
        summary['angular_average_metric_normal_length']=float(np.sum(rq[:,0]*np.sqrt(np.maximum(0,shapeE-shapeF**2/shapeG))))
        residual=np.maximum(0,5.89-length)
        dl=-rows(residual,np.ones(len(length)),'length')
        dg=(rq*dl[None,:]).ravel()[:,None]*v/np.maximum(vv[:,None],1.e-12)
        L[:,1]+=dg
        L[:,2]-=(f*b)[:,None]*dg
    L[:,0]+=LP[:n];LN+=LG[:n]
    apply_normal_load(X,N,area,outward_sign*LN,L)
    summary['loss']=float(cost)
    summary.update(radius=R,outward_sign=int(outward_sign),diameter_constrained=LIMIT is not None,focal_growth=focal_growth)
    return cost,(L*sf[:,:,None]).reshape(shape),summary,LP[n:].copy(),LG[n:].copy()


def cross_matrix(w):
    w=np.asarray(w,float)
    return np.array([[0.,-w[2],w[1]],[w[2],0.,-w[0]],[-w[1],w[0],0.]])

def rotation_and_right_jacobian(w):
    w=np.asarray(w,float);t=float(np.linalg.norm(w));A=cross_matrix(w);A2=A@A
    if t<1.e-4:
        z=t*t
        sinc=1-z/6+z*z/120-z*z*z/5040
        omc=.5-z/24+z*z/720-z*z*z/40320
        tms=1/6-z/120+z*z/5040-z*z*z/362880
    else:
        sinc=np.sin(t)/t;omc=(1-np.cos(t))/(t*t);tms=(t-np.sin(t))/(t*t*t)
    return np.eye(3)+sinc*A+omc*A2,np.eye(3)-omc*A+tms*A2

def rotate_vectors(V,R):
    return np.asarray(V)@R.T

def rigid_load(reference,R,Jr,loads):
    back=np.asarray(loads)@R
    return Jr.T@np.cross(np.asarray(reference),back).reshape(-1,3).sum(axis=0)
