"""Full-circle tensor-pair pressure with an implicit material-foot and Dirichlet derivative."""
import numpy as np
from r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs import marks,branch,scatter_world
from r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric import inverse_marks


def pair_stress(Q,power):
    """Return the smooth log trace-power, a direct pair floor, and all foot stresses."""
    L=np.linalg.inv(np.linalg.cholesky(Q))
    M=L[:,None,:,:,:]@Q[:,:,None,:,:]@L[:,None,:,:,:].swapaxes(-1,-2)
    d,V=np.linalg.eigh(M)
    if np.min(d)<=0:raise ArithmeticError('orbit metric rank')
    log=np.log(d);peak=float(log.max());z=np.exp(power*(log-peak))
    total=z.sum();weight=z/total
    energy=peak+np.log(total/log.size)/power
    B=L[:,None,:,:,:].swapaxes(-1,-2)@V
    top=((B*(weight/d)[...,None,:])@B.swapaxes(-1,-2)).sum(axis=2)
    bottom=((B*weight[...,None,:])@B.swapaxes(-1,-2)).sum(axis=1)
    iz=np.unravel_index(log.argmax(),log.shape)
    return energy,top-bottom,dict(free_metric_pair_lower=float(np.tanh(peak/2)),maximum_log_pair=peak,
                                   log_trace_power=energy,ring_index=int(iz[0]),two_feet=[int(iz[1]),int(iz[2])])


def interp_data(inv,x,force=None,der=None):
    """Exact second partials of this same computed map and its nodal first-jet transpose."""
    r=abs(x);a=np.angle(x)%(2*np.pi);n=len(x);m=inv.m
    H=np.zeros((n,2,2),complex);H[:,0,1]=H[:,1,0]=1j*np.exp(1j*a);H[:,1,1]=-x
    rhs=np.zeros(inv.trace.size,complex)
    j0=np.flatnonzero(r>=.02)
    if len(j0):
        k=np.clip(np.searchsorted(inv.rad,r[j0],side='right')-1,0,len(inv.rad)-2)
        h=inv.rad[k+1]-inv.rad[k];y=(r[j0]-inv.rad[k])/h
        z=a[j0]/inv.h;j=np.floor(z).astype(int)%m;t=z-np.floor(z)
        ids=np.stack((k*m+j,k*m+(j+1)%m,(k+1)*m+j,(k+1)*m+(j+1)%m),axis=1)
        b=np.stack(((1-y)*(1-t),(1-y)*t,y*(1-t),y*t),axis=1)
        br=np.stack((t-1,-t,1-t,t),axis=1)/h[:,None]
        bt=np.stack((y-1,1-y,-y,y),axis=1)/inv.h
        mixed=(inv.trace.ravel()[ids]@np.array([1.,-1.,-1.,1.]))/(h*inv.h)
        H[j0,0,1]+=mixed;H[j0,1,0]+=mixed
        if force is not None:
            dd=b*force[j0,None]+br*der[j0,0,None]+bt*der[j0,1,None]
            np.add.at(rhs,ids.ravel(),dd.ravel())
    for i in np.flatnonzero(r<.02):
        k=inv.k;ak=abs(k);powers=(r[i]/.02)**ak*np.exp(1j*k*a[i])
        d=powers*inv.cf
        H[i,0,0]=d@(ak*(ak-1)/r[i]**2)
        mix=d@(1j*k*ak/r[i]);H[i,0,1]+=mix;H[i,1,0]+=mix
        H[i,1,1]-=d@(k*k)
        if force is not None:
            b=powers*np.sinc(k/m)**2
            for B,weight in ((b,force[i]),(b*ak/r[i],der[i,0]),(b*1j*k,der[i,1])):
                folded=np.zeros(m,complex);np.add.at(folded,k%m,B)
                rhs[:m]+=weight*np.fft.fft(folded).real/m
    return H,rhs


def pressure(mesh,N,m,v,ref,p,co,base,cfg,need_grad):
    inv=marks.Inverse(mesh,N,m,v);nt=cfg['orbit_angles']
    radii=np.r_[np.geomspace(.001,.06,14),np.linspace(.075,.955,17)]
    az=2*np.pi*(np.arange(nt)+.271)/nt
    z=(radii[:,None]*np.exp(1j*az)).ravel();x,err=inverse_marks(inv,z)
    if cfg.get('refine_orbit_foot',False):
        for _ in range(9):
            y,dx,dy=inv.at(x);e=y-z
            if abs(e).max()<2.e-13:break
            det=(dx.conj()*dy).imag
            if min(det)<=0:raise ArithmeticError('local inverse orientation')
            x-=((e.conj()*dy).imag+1j*(dx.conj()*e).imag)/det
        err=float(abs(inv.at(x)[0]-z).max())
        if err>3.e-11:raise ArithmeticError('local inverse residual')
    w=branch.state(ref,cfg,base,np.maximum(abs(x),1.e-13),np.angle(x));F=w.evaluate(p,co)
    _,ux,uy=inv.at(x);t=np.angle(x);basis=z/abs(z)
    a=(np.cos(t)*ux+np.sin(t)*uy)*basis.conj()
    b=abs(x)*(-np.sin(t)*ux+np.cos(t)*uy)*basis.conj()
    J=np.stack((np.stack((a.real,b.real),axis=1),np.stack((a.imag,b.imag),axis=1)),axis=1)
    E=np.linalg.solve(J.swapaxes(1,2),F[:,1:3]);Q=E@E.swapaxes(1,2)
    en,S,rep=pair_stress(Q.reshape(-1,nt,2,2),cfg['orbit_power'])
    rep['harmonic_radius']=float(radii[rep['ring_index']]);rep['inverse_error']=float(err)
    if not need_grad:return en,rep,None,None
    S=S.reshape(-1,2,2)
    load=np.linalg.solve(J,2*S@E);dJ=-E@load.transpose(0,2,1)
    direct=scatter_world(w,p,load,slice(1,3))
    H,_=interp_data(inv,x)
    rotated=H*basis.conj()[:,None,None]
    realH=np.stack((rotated.real,rotated.imag),axis=1)
    Y=np.stack((np.stack((F[:,3],F[:,4]),axis=1),np.stack((F[:,4],F[:,5]),axis=1)),axis=1)
    dx=np.einsum('nai,nabi->nb',load,Y)+np.einsum('nya,nyab->nb',dJ,realH)
    val=-np.linalg.solve(J.swapaxes(1,2),dx[:,:,None])[:,:,0]
    force=(val[:,0]+1j*val[:,1])*basis
    du=(dJ[:,0]+1j*dJ[:,1])*basis[:,None]
    _,rhs=interp_data(inv,x,force,du)
    return en,rep,direct,rhs
