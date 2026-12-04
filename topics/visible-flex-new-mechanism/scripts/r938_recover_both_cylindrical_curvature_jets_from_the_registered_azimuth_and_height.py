"""Recover both formal curvature branches at a simple cylindrical metric-radius root."""
import numpy as np
import r938_read_the_pointwise_unique_horizontal_radius_and_its_actual_gradient_on_a_registered_wide_bridge as roots


def dot(a,b):return np.sum(a*b,axis=-1)


def branches(W,p,ps,pss,lam,root):
    # Output is a necessary pointwise test for this register. The material
    # curvature tensor on an actual non-isometric map need not equal these values.
    _,ph,eta=roots.measured_coordinates(W,lam);g=eta[0];r=root['root_horizontal'];z=g*r**lam
    p=np.asarray(p)[:,None];ps=np.asarray(ps)[:,None];K=-np.asarray(pss)[:,None]/p
    G=root['reference_in_physical_coordinates']
    h1,h2=roots.base(r,g,lam);H=np.zeros_like(G);H[...,0,0]=h1;H[...,1,1]=h2
    eigen,vec=np.linalg.eigh(G-H)
    V=np.stack((r,0*r,lam*z),axis=-1);D=dot(V,V)
    q=vec[...,-1]*np.sqrt(np.maximum(0.,eigen[...,-1])/D)[...,None]
    ao=lam*g*r**(2*lam)/D
    phi_i=(ph[1],ph[2]);eta_i=(eta[1],eta[2]);ii=((0,0),(0,1),(1,1))
    # Frame components below are in the orthonormal cylindrical basis e_r,e_phi,e_z.
    def hessian(f):
        return (f[3],f[4]-(ps/p)*f[2],f[5]+(p*ps)*f[1])
    hph=hessian(ph);he=hessian(eta)
    exact=root['root_gradient_sh_physical']/r[...,None];results=[]
    for sign in (-1,1):
        b=sign*q.copy();b[...,1]-=ao
        rho_i=[b[...,0]*a+b[...,1]*e for a,e in zip(phi_i,eta_i,strict=True)]
        T=[np.stack((r*h,r*phi_i[i],r**lam*eta_i[i]+lam*z*h),axis=-1) for i,h in enumerate(rho_i)]
        cross=np.cross(T[1],T[0]);area=np.linalg.norm(cross,axis=-1)
        N=cross/area[...,None];nv=dot(N,V);U=V-nv[...,None]*N;u2=dot(U,U)
        ok=root['simple']&(u2>1e-12*D)
        denom=np.where(ok,u2,1.)
        lateral=np.cross(N,U)/np.sqrt(denom)[...,None]
        C=[]
        for a,(i,j) in enumerate(ii):
            xy=rho_i[i]*rho_i[j]
            C.append(np.stack((r*(xy-phi_i[i]*phi_i[j]),
                r*(hph[a]+rho_i[i]*phi_i[j]+rho_i[j]*phi_i[i]),
                r**lam*(he[a]+lam*(rho_i[i]*eta_i[j]+rho_i[j]*eta_i[i]))+lam**2*z*xy),axis=-1))
        wc=[-dot(c,U)/denom for c in C]
        form=[dot(c,N)+nv*w for c,w in zip(C,wc,strict=True)]
        spread=np.stack([dot(c,lateral)/scale for c,scale in zip(C,(1.,p,p*p),strict=True)],axis=-1)
        a0,m0,b0=form[0],form[1]/p,form[2]/p**2
        k0=(a0+b0-np.hypot(a0-b0,2*m0))/2;k1=(a0+b0+np.hypot(a0-b0,2*m0))/2
        raw=np.stack((wc[0],wc[1]+ps/p*rho_i[1],wc[2]-p*ps*rho_i[0]),axis=-1)
        dg=b-exact
        slope0=dg[...,0]*ph[1]+dg[...,1]*eta[1];slope1=(dg[...,0]*ph[2]+dg[...,1]*eta[2])/p
        def mask(a):return np.where(ok.reshape(ok.shape+(1,)*(a.ndim-ok.ndim)),a,np.nan)
        results.append(dict(valid=ok,slope_mismatch=mask(np.hypot(slope0,slope1)),tangential_compatibility=mask(spread),
                     principal_candidate=mask(np.stack((k0,k1),axis=-1)),gauss_difference=mask(k0*k1-K),
                     required_material_log_radius_gradient=mask(np.stack(rho_i,axis=-1)),
                     required_material_log_radius_hessian=mask(raw),projected_orbit_speed=np.sqrt(u2)))
    return results
