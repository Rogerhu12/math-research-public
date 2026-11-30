"""Real ambient second-jet corrections at physical curvature peaks of the current R940C disk."""
import numpy as np
from scipy.optimize import linprog
from r940c_real_spherical_Dirichlet_response_and_both_principal_curvature_spatial_controls import spectra,gradients
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import power,times,dotjets
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def displacement(Y,center,N,H,radius):
    V=Y.copy();V[:,0]-=center
    d=1.-np.sum(V[:,0]**2,axis=1)/radius**2
    out=np.zeros_like(Y);active=d>0
    if not np.any(active):return out
    V=V[active];z=-dotjets(V,V)/radius**2;z[:,0]+=1.
    poly=.5*dotjets(V,V@H)
    out[active]=times(power(z,4.),poly[:,:,None])[:,:,0,None]*N[None,None,:]
    return out


class CurvatureRepair:
    def __init__(self,w,centers,normal,hessian,radius,weight):
        self.w=w;self.centers=centers;self.normal=normal;self.hessian=hessian;self.radius=radius;self.weight=weight
        self.preview=None
        if np.min(np.linalg.norm(centers-np.array([0.,0.,1.24]),axis=1)-1.14-radius)<0:
            raise ValueError('a spatial repair touches the swept hard cap enclosure')
        nr=np.linalg.norm(hessian,ord=2,axis=(1,2));cost=5*radius*nr*abs(weight)
        active=np.linalg.norm(centers[:,None]-centers[None,:],axis=2)<=radius[:,None]+radius[None,:]+1e-10
        self.lip=float(np.max(active@cost))
        # max z(1-z)^4 on [0,1] is 256/3125. This bounds the complete ambient displacement.
        self.distance_bound=float((128/3125)*np.max(active@(radius**2*nr*abs(weight))))
        if not np.isfinite(self.lip) or self.lip>=.98:raise ValueError('physical repair loses its global inverse bound')
    def six(self,k,t,p):
        Y=self.w.six(k,t,p);out=Y.copy()
        for center,n,h,r,q in zip(self.centers,self.normal,self.hessian,self.radius,self.weight,strict=True):
            if abs(q)>1e-12:out+=q*displacement(Y,center,n,h,r)
        return out


def sites(mer,world,rows,tau):
    from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import target
    groups=[];attrs=[];xs=[];p0=[];seen=set()
    for val in sorted(rows,key=lambda z:z['max_principal'],reverse=True):
        k,t,p=val['curvature_site']
        if (k,t,p) in seen:continue
        seen.add((k,t,p));x=float(mer.chart(k,np.array([t]))[0][0])
        if x<=.0004 or x>=.9997:continue
        xs.append(x);p0.append(p)
    if not xs:return [],[]
    for x,p in zip(xs[:16],p0[:16],strict=True):
        xx,v=np.meshgrid(x+np.array([-.010,-.004,-.0015,0,.0015,.004,.010]),p+np.array([-.09,-.038,0.,.038,.09]),indexing='ij')
        u=np.clip(xx.ravel(),1e-5,1.-1e-6);v=v.ravel()
        for k,idx,t,dt,dd in mer.split(u):
            qq=v[idx];Y=world.six(k,t,qq);g=target(k,t,qq);V,ref=spectra(Y,g,tau)
            groups.append((Y,g,V,ref))
            for i in np.argsort(np.max(V[:,:2],axis=1))[-5:]:
                if np.max(V[i,:2])>.943:attrs.append((float(np.max(V[i,:2])),Y[i],ref[2][i],ref[3][i],ref[4][i],k,t[i],qq[i]))
    return groups,attrs


@measured('C_complete_physical_curvature_peaks_with_zero_metric_jet_and_clamped_ambient_spatial_rescue')
def options(mer,w,rows,tau,eta):
    groups,attrs=sites(mer,w,rows,tau);out=[]
    if not attrs:return out
    for broad in (.22,.43,.68):
        X=[];N=[];H=[];width=[];where=[]
        for _,y,n,k,P,patch,t,p in sorted(attrs,key=lambda z:z[0],reverse=True):
            x=y[0];r=min(broad,.94*(np.linalg.norm(x-np.array([0.,0.,1.24]))-1.14))
            if r<.025 or any(np.linalg.norm(x-a)<.58*min(r,old) for a,old in zip(X,width)):continue
            tangent=y[1:3].T@P
            h=tangent@np.diag(np.clip(k,-.967/tau,.967/tau)-k)@tangent.T
            if np.linalg.norm(h)<1e-10:continue
            X.append(x);N.append(n);H.append(h);width.append(r);where.append((patch,t,p))
            if len(X)==28:break
        if not X:continue
        X,N,H,width=map(np.asarray,(X,N,H,width));A=[];D=[];V0=[]
        for Y,g,V,ref in groups:
            vv=[]
            for x,n,h,r in zip(X,N,H,width,strict=True):
                d=displacement(Y,x,n,h,r);vv.append(gradients(d,ref,tau))
            J=np.stack(vv,axis=-1)
            A.append(J.reshape(-1,len(X)));D.append((np.array([.981,.981,eta,eta])[None,:]-V).ravel());V0.append(V)
        J=np.vstack(A);d=np.concatenate(D);n=len(X)
        result=linprog(np.r_[np.full(n,.0003),1.],A_ub=np.column_stack((J,-np.ones(len(J)))),b_ub=d,
            bounds=[(0.,1.6)]*n+[(0.,None)],method='highs',options={'time_limit':3.})
        choices=[('anchored peak Hessian',np.ones(n))]
        if result.success:choices.append(('neighboring full physical cones',result.x[:-1]))
        for name,z in choices:
            for gain in (1.,.52,.21):
                ww=gain*z
                if not np.any(abs(ww)>1e-10):continue
                try:obj=CurvatureRepair(w,X,N,H,width,ww)
                except ValueError:continue
                meta=dict(real_source_labels=where,cone=name,gain=gain,width=broad,global_lipschitz_upper=obj.lip,global_displacement_upper=obj.distance_bound)
                out.append((obj,meta,(X,N,H,width,ww)))
    return out
