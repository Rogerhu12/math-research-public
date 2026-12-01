"""Finite material-axis changes fitted to the actual exterior derivative of the whole rotation coframe."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_high_order_material_rotation_words_for_one_measured_spatial_germ import fit_word
from r940b_project_the_full_rotation_word_and_change_the_actual_material_axes import apply


def retracted(axes,psi,direction,step):
    v=np.einsum('nl,jlc->njc',psi,direction)
    v-=axes*np.sum(axes*v,axis=2,keepdims=True)
    a=axes+step*v
    return a/np.sqrt(np.sum(a*a,axis=2,keepdims=True))


def material_derivatives(chart,powers,scale,ids,direction,step):
    eps=1.e-22;result=[]
    for rows,coord in [((3,4),1),((4,5),2)]:
        tangents=[f[:,1:3].astype(complex)+1j*eps*f[:,rows,:] for f in powers]
        axes,_=fit_word(tangents,scale,rounds=6)
        psi=chart.P[:,0,ids]+1j*eps*chart.P[:,coord,ids]
        result.append(retracted(axes,psi,direction,step).imag/eps)
    return np.stack(result,axis=2)


def action_derivative(a,da,v,c,s):
    return s*np.cross(da,v)+(1-c)*(np.sum(a*v,axis=-1,keepdims=True)*da+
                                   np.sum(da*v,axis=-1,keepdims=True)*a)


def actual_curl(axes,da,theta,tangents):
    """Covectors R X_i and (d_1R)X_2-(d_2R)X_1 in the same native material frame."""
    c,s=np.cos(theta),np.sin(theta);y=tangents.copy();curl=np.zeros_like(y[:,0])
    for j in range(axes.shape[1]-1,-1,-1):
        a=axes[:,j];d=da[:,j]
        curl=(apply(a,c,s,curl[:,None])[:,0]+action_derivative(a,d[:,0],y[:,1],c,s)
              -action_derivative(a,d[:,1],y[:,0],c,s))
        y=apply(a,c,s,y)
    return y,curl


def neutral_bank(U,V):
    """Eight real factors. Its first variation is sin(theta)U+(1-cos(theta))V."""
    n=len(U);eye=np.eye(3);out=[]
    for e,mask in [(eye[2],np.array([1.,1.,0.])),(eye[0],np.array([0.,0.,1.]))]:
        A=U*mask;B=V*mask;eb=np.cross(e,B)
        for base,d in ((e,(A-eb)/2),(-e,(A+eb)/2)):
            a=base+d
            a/=np.sqrt(np.sum(a*a,axis=1,keepdims=True))
            out.append(a);out.append(np.broadcast_to(-base,(n,3)))
    return np.stack(out,axis=1)


def extended(axes,da,jet,coeff,scale):
    fields=np.einsum('nil,hlc->nihc',jet,coeff)*scale
    U=fields[:,:,0];V=fields[:,:,1];new=neutral_bank(U[:,0],V[:,0])
    eps=1.e-22
    diff=np.stack([neutral_bank(U[:,0]+1j*eps*U[:,j],V[:,0]+1j*eps*V[:,j]).imag/eps
                   for j in (1,2)],axis=2)
    return np.concatenate((new,axes),axis=1),np.concatenate((diff,da),axis=1)


def curl_loss(charts,words,ders,count):
    total=0.;peak=0.
    for ch,ax,da in zip(charts,words,ders,strict=True):
        det=np.linalg.det(ch.L);w=ch.weights/np.sum(ch.weights)
        for theta in np.arange(count)*(2*np.pi/count):
            _,c=actual_curl(ax,da,theta,ch.X[:,1:3])
            d=det*np.linalg.norm(c,axis=1);total+=float(w@(d*d))
            peak=max(peak,float(d.max()))
    return total/(count*len(charts)),peak


def direction(charts,axes,ders,ids):
    degree=axes[0].shape[1];count=2*(degree+1)+1
    rank=6*len(ids);H=np.zeros((rank,rank));rhs=np.zeros(rank)
    eye=np.eye(3);loss=0.;peak=0.;total_count=len(charts)*count
    for ch,a,da in zip(charts,axes,ders,strict=True):
        p=ch.P[:,:3,ids];w=np.sqrt(ch.weights/(total_count*np.sum(ch.weights)))*np.linalg.det(ch.L)
        for theta in np.arange(count)*(2*np.pi/count):
            y,c=actual_curl(a,da,theta,ch.X[:,1:3]);r=(c*w[:,None]).ravel()
            # For each constant physical e, differentiate d(omega x R dX) exactly.
            mat=(np.cross(eye[None,:,None,:],c[:,None,None,:])*p[:,0,None,:,None]
                 +np.cross(eye[None,:,None,:],y[:,None,None,1,:])*p[:,1,None,:,None]
                 -np.cross(eye[None,:,None,:],y[:,None,None,0,:])*p[:,2,None,:,None])
            J=(w[:,None,None,None]*mat).transpose(0,3,2,1).reshape(len(c)*3,-1)
            J=np.column_stack((np.sin(theta)*J,(1-np.cos(theta))*J))
            H+=J.T@J;rhs-=J.T@r;loss+=float(r@r)
            peak=max(peak,float(np.max(np.linalg.det(ch.L)*np.linalg.norm(c,axis=1))))
    d=np.sqrt(np.maximum(np.diag(H),1.e-8))
    L=cho_factor(H/d[:,None]/d[None,:]+.065**2*np.eye(len(d)),lower=True)
    co=(cho_solve(L,rhs/d)/d).reshape(2,len(ids),3)
    co*=min(1.,.65/max(1.e-15,np.linalg.norm(co)))
    return co,loss,peak


def proposals(charts,words,ders,ids,scales):
    co,loss,peak=direction(charts,words,ders,ids)
    tests=[];best=None
    for scale in scales:
        arr=[extended(a,d,ch.P[:,:3,ids],co,scale) for ch,a,d in zip(charts,words,ders,strict=True)]
        new=[v[0] for v in arr];nd=[v[1] for v in arr]
        val,pk=curl_loss(charts,new,nd,2*new[0].shape[1]+1)
        tests.append(dict(step=float(scale),normalized_curl_squared_average=val,observed_peak=pk))
        if val<loss and (best is None or val<best[0]):best=(val,new,float(scale))
    return best,dict(old_average=loss,old_peak=peak,true_trials=tests,coefficient_direction=co)
