"""Mixed physical area moments in two actual annular trial fields, with no prescribed positive radial metric."""
import numpy as np
from scipy.linalg import cho_solve

TAU=2*np.pi


def tests(sol):
    cap=sol['capacity_trial'];w=np.clip(cap,0.,1.);a=sol['angle']
    P=np.stack((np.ones_like(w),np.cos(np.pi*w),np.sin(np.pi*w)),axis=1)
    Pw=np.stack((np.zeros_like(w),-np.pi*np.sin(np.pi*w),np.pi*np.cos(np.pi*w)),axis=1)
    Pw*=((cap>0)&(cap<1))[:,None]
    H=[];Hw=[];Ha=[]
    for m in (2,4,6):
        f=np.stack((np.cos(m*a),np.sin(m*a)),axis=1)
        g=np.stack((-m*f[:,1],m*f[:,0]),axis=1)
        H.append((P[:,:,None]*f[:,None,:]).reshape(len(w),-1))
        Hw.append((Pw[:,:,None]*f[:,None,:]).reshape(len(w),-1))
        Ha.append((P[:,:,None]*g[:,None,:]).reshape(len(w),-1))
    return np.column_stack(H),np.column_stack(Hw),np.column_stack(Ha)


def read(sol,eps=1e-6):
    H,_,_=tests(sol);mass=sol['measure'];w=mass/mass.sum()
    ind=(w@H).reshape(3,3,2);mag=np.linalg.norm(ind,axis=2)
    hi=float(sol['high'][0,0]);lo=float(sol['low'][0,0]);ea=sol['angle_energy']
    if min(hi,lo,ea)<=0:raise ArithmeticError('Nonpositive energy in the angular area comparison')
    k=np.sqrt((1+eps)/(1-eps));tmin=TAU/(k*hi);tmax=TAU*k/lo
    ds=max(0.,hi-lo);da=max(0.,ea-TAU**2/hi)
    br=.5*(k-1+np.sqrt(k*tmax*ds/TAU))
    ba=np.sqrt(1+tmax**2)*((2*k+1)*(k-1)+np.sqrt(k*da/(TAU*tmin)))
    bound=np.array([(eps+np.array([0,np.pi,np.pi])*br+min(2,m*ba))/(1-eps) for m in (2,4,6)])
    return dict(angular_energy=ea,upper_capacity=hi,lower_capacity=lo,conditional_modulus=[tmin,tmax],
          normalized_energy_product=hi*ea/TAU**2-1,angular_dual_identity=ea*lo/TAU**2-1,
          radial_trace_bound=float(br),angular_trace_bound=float(ba),mixed_amplitudes=mag.tolist(),
          finite_limits=bound.tolist(),largest_amplitude=float(mag.max()),largest_excess=float((mag-bound).max()),
          real_vector=ind.ravel().tolist())


def linear(form,sol):
    H,Hw,Ha=tests(sol);mass=sol['measure'];area=mass.sum()
    means=mass@H/area
    zw=cho_solve(sol['stiffness_factor'],form.capacity_basis.T@(mass[:,None]*Hw))
    free=form.full[:-1]
    za=cho_solve(sol['degree_free'],form.degree_basis[:,free].T@(mass[:,None]*Ha))
    gw=np.stack([v[:,form.ii]@zw for v in form.G],axis=1)
    ga=np.stack([v[:,free]@za for v in form.G],axis=1)
    I=sol['inverse'];T=sol['tangent'];frame=I@T;results=[]
    def pair(a,b):
        ai=np.einsum('nij,nj->ni',I,a);bi=np.einsum('nij,nj->ni',I,b)
        av=np.einsum('ni,nic->nc',ai,T);bv=np.einsum('ni,nic->nc',bi,T)
        return np.sum(ai*b,axis=1)[:,None,None]*frame-ai[:,:,None]*bv[:,None,:]-bi[:,:,None]*av[:,None,:]
    for j in range(H.shape[1]):
        stress=(H[:,j]-means[j])[:,None,None]*frame
        stress-=pair(sol['gradient_high'][:,:,0],gw[:,:,j])
        stress-=pair(sol['angle_grad'],ga[:,:,j])
        results.append(stress*mass[:,None,None]/area)
    # The Euclidean magnitude of the cosine-sine pair is independent of an angular gauge.
    # Zero pairs have no distinguished supporting phase and do not supply a positive row.
    out=[];values=[]
    for j in range(0,len(means),2):
        norm=np.linalg.norm(means[j:j+2]);values.append(float(norm))
        rot=means[j:j+2]/max(norm,1e-15)
        out.append(rot[0]*results[j]+rot[1]*results[j+1])
    return np.array(values),np.stack(out)
