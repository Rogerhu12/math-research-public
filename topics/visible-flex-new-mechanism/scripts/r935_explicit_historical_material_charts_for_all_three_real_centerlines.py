"""Reuse the actual H90 extrema, phase and partner from every completed branch on an explicit label chart."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,jd,unary,labels
from r935_fourier_cartesian_third_and_fourth_fields_on_the_whole_elliptic_material import append
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import rotation_jet
from r935_the_two_parities_of_the_forced_projective_meridian import constants
from r935_finite_curvature_and_contacts_of_a_positive_stretch_centerline import State


def charts_at(world,n,w):
    # Same native/projective source chart as H88, with explicit material labels.
    model=world.model;modes=world.modes;fields=world.fields
    axis=np.ones(3);R=np.diag([-1.,-1.,1.])
    def one(n):
        C=Chart(model,n,w,modes)
        u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
        one=z*0;one[:,0]=1;v=jd(z,z);S=one-v
        b=model['b'];a=model['a'];U=b*one+(1-b)*v+a*jd(v,S)
        bias=model.get('secondary_bias',0.)
        if bias:U+=bias*jd(jd(v,S),2*v-one)
        R0=np.sqrt(U[:,0])
        Rj=unary(U,R0,.5/R0,-.25/R0**3);inv=unary(U,1/R0,-.5/R0**3,.75/R0**5)
        Uv=(1-b+a)*one-2*a*v
        if bias:Uv+=bias*(-one+6*v-6*jd(v,v))
        Rp=jd(jd(z,Uv),inv)
        A0=Legendre(model['A']);at=lambda f:unary(z,f(z[:,0]),f.deriv()(z[:,0]),f.deriv(2)(z[:,0]))
        A=at(A0);Ap=at(A0.deriv());cc=(12*jd(jd(z,Rj),A)-jd(S,jd(Rj,Ap)+8*jd(Rp,A)))/9
        zeta=x+1j*y;z2=jd(zeta,zeta);z3=jd(z2,zeta);z4=jd(z2,z2)
        V=jd(A,z4)/3+2*jd(jd(S,A),z2.conj())/3
        C.X=np.stack((jd(Rj,x),jd(Rj,y),z),axis=-1)*axis
        C.V=np.stack((V.real,V.imag,jd(cc,z3.real)),axis=-1)/axis
        tangent=C.X[:,1:3];C.L=np.linalg.inv(np.linalg.cholesky(tangent@tangent.swapaxes(1,2)))
        for field in fields:append(C,field,axis)
        return C
    C=one(n);B=one(n@R);axis=world.axis
    alpha,c=map(float,constants(model['projective_half_parameter']))
    for chart in (C,B):
        X=chart.X.copy()
        xx,xy,z=X.transpose(2,0,1)
        one=z*0
        one[:,0]=1
        den=one-alpha*z
        a=den[:,0]
        inv=unary(den,1/a,-1/a**2,2/a**3)
        def transport(Y):
            x,y,h=Y.transpose(2,0,1)
            return np.stack((c*jd(inv,x),c*jd(inv,y),h-alpha*jd(inv,jd(xx,x)+jd(xy,y))),axis=-1)/axis
        chart.rotation=rotation_jet(model,axis,chart.labels,X,chart.V)
        chart.V=transport(chart.V)
        for j in range(len(fields)):
            ix=slice(len(modes)+3*j,len(modes)+3*j+3)
            chart.P[:,:,ix]=transport(chart.P[:,:,ix])
        chart.X=np.stack((c*jd(inv,xx),c*jd(inv,xy),jd(inv,z-alpha*one)),axis=-1)*axis
        T=chart.X[:,1:3]
        chart.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    return C,B,R


def key(a):return tuple(float(v) for v in a)


def recover(world,original):
    R=np.diag([-1.,-1.,1.]);n,weights=labels(5,11,.193)
    samples=list(n);weights=list(weights);lookup={key(v):i for i,v in enumerate(n)}
    seeds=[];times=set()
    for j,b in enumerate(original['branches']):
        for scope in ('held','at_whole_D'):
            for row in b[scope]['phases']:
                leg=row['leg'];t=row['load'];times.add(t)
                def add_label(v):
                    a=np.asarray(v,float)
                    if leg:a=a@R
                    tag=key(a)
                    if tag not in lookup:lookup[tag]=len(samples);samples.append(a);weights.append(0.)
                    return lookup[tag]
                i=add_label(row['curvature_label'])
                grams=[(add_label(z['label']),z['spectrum']) for z in row['worst_grams']]
                sign,source,target=row['ball_pair'];source=add_label(source);target=add_label(target)
                seeds.append(dict(old_branch=j,scope=scope,leg=leg,load=t,curvature_material=i,
                       old_curvature_ratio=row['curvature_ratio'],old_tau=b[scope]['tau'],gram_materials=grams,
                       source=source,target=target,sign=int(sign),old_ball_gap=row['ball_gap']))
    grids=charts_at(world,np.asarray(samples),np.asarray(weights))
    return grids,sorted(times),seeds


def historical(grid,items,model,p,pose,D):
    tau=float(np.nextafter(float(D/10),np.inf));result=[];seen={}
    for row in items:
        side=row['leg'];t=row['load'];which=(side,t)
        if which not in seen:
            c=grid[side];Y=State(c,model,p,pose,t).X;T=Y[:,1:3]
            nr=np.cross(T[:,0],T[:,1]);size=np.linalg.norm(nr,axis=1)
            if np.any(size<1.e-12):raise ValueError('singular inherited material sample')
            nr/=size[:,None];L=np.linalg.inv(np.linalg.cholesky(T@T.transpose(0,2,1)))
            II=np.einsum('nkd,nd->nk',Y[:,3:],nr)[:,(0,1,1,2)].reshape(-1,2,2)
            pc=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
            U=c.L@T;gram=np.linalg.eigvalsh(U@U.transpose(0,2,1))
            seen[which]=(Y[:,0],nr,pc,gram)
        y,n,pc,g=seen[which];i=row['source'];j=row['target'];v=y[j]-y[i];s=row['sign']
        r=float(np.dot(v,v)/tau**2);a=np.dot(n[i],v);b=np.dot(n[j],-v);node=row['curvature_material']
        result.append(dict(**row,original_material_label=grid[side].labels[node],
            current_principal_curvatures=pc[node],current_curvature_ratio=float(tau*np.max(abs(pc[node]))),
            current_spectra_on_old_materials=[g[k] for k,_ in row['gram_materials']],
            current_original_signed_gap=float(r-2*s*a/tau),both_source_signs=[r+2*a/tau,r-2*a/tau],
            both_reverse_signs=[r+2*b/tau,r-2*b/tau],new_tau=tau))
    return result
