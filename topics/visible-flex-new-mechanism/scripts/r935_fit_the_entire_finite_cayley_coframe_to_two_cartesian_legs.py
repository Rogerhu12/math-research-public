"""Fit the true angular and radial coframe of a material-dependent rational time trajectory."""
import numpy as np
from r935_the_finite_cayley_rotation_of_the_actual_projective_cartesian_taylor_jet import (
    bernstein,coframe_numerator,material_rotation,evaluate)
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import power_six,clock_jet


def convolution(a,b):
    n=b.shape[1]
    out=np.zeros((len(a)+len(b)-1,)+b.shape[1:])
    for i,v in enumerate(a):
        out[i:i+len(b)]+=v.reshape((n,)+(1,)*(b.ndim-2))*b
    return out


def padded(a,degree,shift=0):
    pads=[(shift,degree+1-shift-len(a))]+[(0,0)]*(a.ndim-1)
    return np.pad(a,pads)


def data(chart,base,A,B,order,cuts,degree_index):
    base_six,free_six,actual_six,H=power_six(chart,base,A,B,order)
    u,du=material_rotation(actual_six)
    T=chart.L@chart.X[:,1:3]
    base_T=[chart.L@v[:,1:3] for v in base_six]
    NB,den=coframe_numerator(u,T,base_T)
    one=np.ones(len(H));f=np.array([one*0.,-3*one,3*one])
    h=np.stack((one,-3*H[:,0],3*H[:,0]))
    gradH=(chart.L@H[:,1:3,None])[:,:,0]
    h2=convolution(h,h)
    num=convolution(h2,NB)
    dT=np.asarray([chart.L@v[:,1:3] for v in free_six])
    Z=np.asarray([gradH[:,:,None]*v[:,None,0,:] for v in free_six])
    new=convolution(den,convolution(h,dT)-convolution(f,Z))
    degree=max(len(num),len(new))-1;power=degree_index
    num=padded(num,degree)+padded(new,degree)
    true_den=padded(convolution(den,h2),degree)
    # Controls for the gradient of the displacement and for its value times dH.
    dh=convolution(den,h);df=-convolution(den,f)
    s=padded(dh,degree,power);a=padded(df,degree,power)
    t=padded(dh*H[None,:,0],degree,power);b=padded(den,degree,power)
    order_debt=[]
    act=[chart.L@v[:,1:3] for v in actual_six]
    for k in range(1,order+1):
        G=sum(act[i]@act[k-i].swapaxes(1,2) for i in range(k+1))
        err=np.max(abs(np.linalg.eigvalsh(G)),axis=1)
        nn=np.linalg.norm(num[k],axis=(1,2));i=int(np.argmax(err));j=int(np.argmax(nn))
        order_debt.append(dict(order=k,relative_metric_coefficient=float(err[i]),metric_label=chart.labels[i].tolist(),
                     coframe_numerator_coefficient=float(nn[j]),coframe_label=chart.labels[j].tolist()))
    cells=[];receipt=[]
    for low,high in zip(cuts[:-1],cuts[1:]):
        box=(low,high);bd=bernstein(true_den,box)
        use=np.all(bd>0.,axis=0)
        # h>=1/4 on all times/materials, so the complete positive denominator
        # (1+|u|²)h² is at least 1/16 if some particular Bernstein control is negative.
        divisor=np.where(use[None,:],bd,1./16)
        z=bernstein(num,box)/divisor[:,:,None,None]
        factors=np.stack([bernstein(x,box)/divisor for x in (s,a,t,b)],axis=-1)
        cells.append((z,factors))
        v=np.linalg.norm(z,axis=(-1,-2));j,i=np.unravel_index(np.argmax(v),v.shape)
        receipt.append(dict(interval=box,peak=float(v[j,i]),vertex=int(j),material=chart.labels[i].tolist(),
                            negative_denominator_control_labels=int(np.sum(~use))))
    curl=[]
    det=np.linalg.det(chart.L)
    for t in cuts:
        _,v=evaluate(u,du,t,chart.X);err=det*np.linalg.norm(v,axis=1);i=int(np.argmax(err))
        curl.append(dict(t=t,max_normalized_curl=float(err[i]),label=chart.labels[i].tolist()))
    return cells,dict(coframe=receipt,curl=curl,Taylor_orders=order_debt)


def dictionaries(chart,ix):
    n=len(chart.X);F=np.zeros((n,3,len(ix)));T=np.zeros((n,2,3,len(ix)))
    for j,i in enumerate(ix):
        if i==0:
            F[:,:,j]=chart.V[:,0];T[:,:,:,j]=chart.V[:,1:3]
        else:
            mode,axis=divmod(int(i)-1,3)
            F[:,axis,j]=chart.P[:,0,mode];T[:,:,axis,j]=chart.P[:,1:3,mode]
    g=(chart.L@clock_jet(chart)[:,1:3,None])[:,:,0]
    return (np.einsum('nij,njcd->nicd',chart.L,T).reshape(n,6,len(ix)),
            (g[:,:,None,None]*F[:,None,:,:]).reshape(n,6,len(ix)))


def system(chart,ix,cells,active_weight):
    J,K=dictionaries(chart,ix);n=len(J)
    mat=np.zeros((4,4,n));src=np.zeros((4,n,6))
    density=np.asarray(chart.weights,float).copy()
    if density.min()<0. or density.sum()<=0.:
        raise ValueError('the positive spherical quadrature is required')
    density/=density.sum()
    for z,fac in cells:
        z=z.reshape(z.shape[:2]+(6,));v=np.linalg.norm(z,axis=2);peak=np.max(v)
        w=(density[None,:]+active_weight*(v/max(peak,1.e-14))**8/n)/(len(z)*len(cells))
        mat+=np.einsum('jn,jna,jnb->abn',w,fac,fac,optimize=True)
        src+=np.einsum('jn,jna,jnc->anc',w,fac,z,optimize=True)
    flat=[J.reshape(-1,len(ix)),K.reshape(-1,len(ix))]
    q=[J,K]
    def block(r,s):
        return sum(flat[a].T@(mat[2*r+a,2*s+b,:,None,None]*q[b]).reshape(-1,len(ix))
                   for a in range(2) for b in range(2))
    A=block(0,0);B=block(0,1);C=block(1,1)
    rhs=[-sum(flat[a].T@src[2*r+a].reshape(-1) for a in range(2)) for r in range(2)]
    return np.block([[A,B],[B.T,C]]),np.concatenate(rhs)


def displacement(chart,ix,dx):
    J,K=dictionaries(chart,ix)
    return np.stack([(d@v).reshape(len(J),2,3) for v in dx for d in (J,K)])


def trial_upper(cells,changes,scale):
    upper=0.
    for z,fac in cells:
        v=z+scale*np.einsum('jna,anbc->jnbc',fac,changes,optimize=True)
        upper=max(upper,float(np.linalg.norm(v,axis=(-1,-2)).max()))
    return upper
