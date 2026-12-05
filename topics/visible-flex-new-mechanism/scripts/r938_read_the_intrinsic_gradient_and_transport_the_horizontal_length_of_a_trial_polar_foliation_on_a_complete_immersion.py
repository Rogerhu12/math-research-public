"""Read and vary the intrinsic gradient and Laplacian of one clamped trial radial coordinate."""
import numpy as np

PAIRS=((0,0),(0,1),(1,1))

def fields(W,Q,clock):
    T=W[1:3].transpose(1,0,2)
    H=W[[3,4,5]].transpose(1,0,2)
    inv=np.linalg.inv(T@T.transpose(0,2,1))
    dq=Q[1:3].T
    v=np.einsum('nij,nj->ni',inv,dq)
    b=np.sum(v*dq,axis=1)
    if min(b)<=0:raise ValueError('The trial radius has a critical point')
    V=np.einsum('ni,nic->nc',v,T)
    M=Q[3:6].T-np.einsum('nc,njc->nj',V,H)
    trace=np.column_stack((inv[:,0,0],2*inv[:,0,1],inv[:,1,1]))
    lap=np.sum(trace*M,axis=1)
    P,L,pl,ll=clock.first(Q[0])
    radial=np.log(b*L**2);transverse=lap/b+ll-pl
    return dict(T=T,H=H,inv=inv,v=v,V=V,b=b,M=M,trace=trace,lap=lap,radial=radial,
                transverse=transverse,lapse_log_derivative=ll)

def variation(data,D,dQ,clock_log_ratio_second):
    """D has (6,sites,3,cols), dQ has (6,sites,cols), both in the original coordinates."""
    T,H,inv,v,V,b,M,tr,lap=[data[j] for j in ('T','H','inv','v','V','b','M','trace','lap')]
    dT=D[1:3].transpose(1,0,2,3)
    I0=np.einsum('nic,njck->nijk',T,dT)
    dI=I0+I0.swapaxes(1,2)
    dinv=-np.einsum('nij,njlk,nlm->nimk',inv,dI,inv)
    ddq=dQ[1:3].transpose(1,0,2)
    dv= np.einsum('nij,njk->nik',inv,ddq-np.einsum('nijk,nj->nik',dI,v))
    dV=np.einsum('nic,nik->nck',T,dv)+np.einsum('nick,ni->nck',dT,v)
    db=2*np.einsum('ni,nik->nk',v,ddq)-np.einsum('ni,nijk,nj->nk',v,dI,v)
    dM=dQ[3:6].transpose(1,0,2)-np.einsum('njc,nck->njk',H,dV)-np.einsum('nc,jnck->njk',V,D[3:6])
    dtr=np.stack((dinv[:,0,0],2*dinv[:,0,1],dinv[:,1,1]),axis=1)
    dlap=np.einsum('ni,nik->nk',M,dtr)+np.einsum('ni,nik->nk',tr,dM)
    radial=db/b[:,None]+2*data['lapse_log_derivative'][:,None]*dQ[0]
    transverse=(dlap-(lap/b)[:,None]*db)/b[:,None]+clock_log_ratio_second[:,None]*dQ[0]
    return radial,transverse

def envelope(q,data,bins=128):
    ids=np.minimum(bins-1,np.maximum(0,(q*bins).astype(int)))
    peak=np.zeros(bins);count=np.bincount(ids,minlength=bins)
    np.maximum.at(peak,ids,abs(data['transverse']))
    hot=np.argsort(peak)[-8:][::-1]
    e0=float(abs(data['radial']).max());e1=float(peak.mean())
    return dict(radial_log_max=e0,laplace_peak=float(abs(data['transverse']).max()),
                integral_of_sampled_level_maxima=e1,sampled_log_gram_indicator=e0+2*e1,
                empty_bins=int((count==0).sum()),hot_bins=hot.tolist(),
                hot_absolutes=peak[hot].tolist()),peak
