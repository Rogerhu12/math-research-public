"""Build one integrable three-dimensional annulus from all of its steered meridians on the retained H42 shape."""
import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
from r935_closed_space_tangent_primitives_on_a_saved_angular_registration import CircleField


def normalize(x):
    d=np.linalg.norm(x,axis=-1,keepdims=True)
    if np.min(d)<=1e-11 or not np.isfinite(d).all():raise ValueError('singular parent meridian frame')
    return x/d


def build(R,q,ref,cfg):
    e=R.cfg['open_fraction'];y=np.linspace(e,1-e,cfg['shoot_radii']);p=np.arange(cfg['shoot_angles'])*2*np.pi/cfg['shoot_angles']
    if len(p)%2!=1:raise ValueError('real odd periodic shooting grid required')
    x=(y-e)/(1-2*e)
    chart=[R.field('bridge',np.full(len(p),t),p,q) for t in y]
    Y=np.stack(chart);M=R.frozen(y,ref)
    m=np.sqrt(M[:,0,0]-M[:,0,1]**2/M[:,1,1])[:,None,None]
    mixed=(M[:,0,1]/np.sqrt(M[:,1,1]))[:,None,None]
    T=normalize(Y[:,:,2])
    A=normalize(Y[:,:,1]-T*(T*Y[:,:,1]).sum(axis=2,keepdims=True))
    B=np.cross(T,A)
    mass=simpson(np.eye(len(y)),x=y,axis=0)
    gate=(64*(x*(1-x))**3)[:,None,None]
    # Dyadic-local turning of the radial conormal. The sign and the winding wave are actual spatial choices.
    cl=np.clip(x/.09,0.,1.);cr=np.clip((1-x)/.09,0.,1.)
    blend=(cl**3*(10+cl*(-15+6*cl))*cr**3*(10+cr*(-15+6*cr)))[:,None,None]
    target=Y[-1,:,0]-Y[0,:,0]
    fields=[];reports=[];tables=[]
    for amp,frequency,cycle,parity in cfg['shoot_modes']:
        theta=amp*np.sin(2*np.pi*cycle*x[:,None]+frequency*p[None,:]+parity)*gate[:,:,0]
        driver=-np.sin(theta)[:,:,None]*A+np.cos(theta)[:,:,None]*B
        lam=np.zeros((len(p),3))
        def calc(v,derivative=False):
            ang=theta+gate[:,:,0]*np.einsum('npd,pd->np',driver,v)
            ce,se=np.cos(ang)[:,:,None],np.sin(ang)[:,:,None]
            V=blend*(mixed*T+m*(ce*A+se*B))+(1-blend)*Y[:,:,1]
            end=np.tensordot(mass,V,axes=(0,0))-target
            if not derivative:return end,V
            Vtheta=blend*m*gate*(-se*A+ce*B)
            jac=np.einsum('n,npa,npb->pab',mass,Vtheta,driver)
            return end,V,jac
        initial=calc(lam)[0];nsteps=np.zeros(len(p),int)
        for _ in range(cfg['shoot_iterations']):
            res,_,J=calc(lam,True)
            vals=np.linalg.norm(res,axis=1);L=J.swapaxes(1,2)
            delta=np.linalg.solve(L@J+cfg['shoot_ridge']*np.eye(3),
                                  np.einsum('pij,pj->pi',L,-res)[:,:,None])[:,:,0]
            delta/=np.maximum(1.,np.linalg.norm(delta,axis=1))[:,None]
            pending=vals>2e-8
            if not np.any(pending):break
            for a in (1.,.5,.25,.125,.0625,.015625):
                test=lam+a*delta
                ok=pending&(np.linalg.norm(calc(test)[0],axis=1)<vals-2e-11)
                lam[ok]=test[ok];nsteps[ok]+=1;pending[ok]=False
                if not np.any(pending):break
        remainder,V=calc(lam)
        # One periodic physical displacement. Remove the residual of the same actual integration rule,
        # including any target/parent nodal quadrature difference, then smooth both open collars.
        primitive=CubicSpline(y,V-Y[:,:,1],axis=0).antiderivative()
        Z=primitive(y)-primitive(y[0])
        enderr=Z[-1].copy()
        step=x**3*(10+x*(-15+6*x))
        Z-=step[:,None,None]*enderr
        coeff=np.fft.rfft(Z,axis=1)/len(p)
        fields.append(CircleField(y,coeff,cfg['shoot_collar']))
        tables.append(coeff)
        reports.append(dict(mode=[amp,frequency,cycle,parity],maximum_initial_endpoint_error=np.linalg.norm(initial,axis=1).max(),
                    maximum_after_shoot=np.linalg.norm(remainder,axis=1).max(),minimum_after_shoot=np.linalg.norm(remainder,axis=1).min(),
                    true_integral_correction=np.linalg.norm(enderr,axis=1).max(),largest_multiplier=np.abs(lam).max(),
                    maximum_iterations=nsteps.max(),maximum_spatial_difference=np.linalg.norm(Z,axis=2).max(),
                    solved_to_2e_8=int((np.linalg.norm(remainder,axis=1)<2e-8).sum()),angles=len(p)))
    return fields,reports,dict(y=y,coefficients=np.stack(tables),width=cfg['shoot_collar'])
