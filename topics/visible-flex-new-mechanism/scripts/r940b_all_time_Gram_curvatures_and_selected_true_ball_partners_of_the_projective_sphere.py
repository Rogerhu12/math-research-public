"""Finite material sites over the complete time circle for the actual six-clock spatial field.

The returned lower and upper bounds include interpolation between angular samples. Finite floating
transforms and the spatial label rule are reported explicitly. No continuous spatial claim follows.
"""
import numpy as np


def interpolation_error(samples,degree,operator=False):
    n=len(samples)
    if n<=2*degree+1:raise ValueError('temporal rule does not resolve the stated numerator degree')
    h=2*np.pi/n
    f=np.fft.rfft(samples,axis=0)/n
    if operator:
        amp=np.linalg.norm(f[1:degree+1],ord=2,axis=(-2,-1))
    else:
        amp=np.abs(f[1:degree+1])
    k=np.arange(1,degree+1)
    d2=2*np.einsum('k,k...->...',k*k,amp)
    tail=float(np.max(abs(f[degree+1:]))) if f[degree+1:].size else 0.
    return h*h*d2/8,tail


def complete_time(path,corr,observation,tau,count=128):
    if count<104:raise ValueError('the degree fifty curvature matrix needs at least 104 samples')
    idx={tuple(n):i for i,n in enumerate(path.ch.labels)}
    partners=set()
    for row in observation['phases']:
        _,p,q=row['two_sided_ordered_witness']
        i,j=idx[tuple(p)],idx[tuple(q)]
        if i!=j:partners.update(((i,j),(j,i)))
    pairs=sorted(partners)
    ii=np.array([i for i,j in pairs],int);jj=np.array([j for i,j in pairs],int)
    gram=[];den=[];area=[];curv=[];roll=[];chords=[];qpeak=[]
    for theta in 2*np.pi*np.arange(count)/count:
        y=path.six(theta,corr)
        d=1+path.a[:,0]*np.sin(theta/2.)**2
        U=(path.ch.L@y[:,1:3])*d[:,None,None]**2
        G=U@U.swapaxes(1,2)
        det=G[:,0,0]*G[:,1,1]-G[:,1,0]**2
        N=np.cross(U[:,0],U[:,1])
        # The fixed reference whitening acts on both slots of the material Hessian.
        # Tangent connection terms have zero normal contraction.
        b=np.einsum('nd,njd->nj',N,y[:,3:])*d[:,None]**3
        B=path.ch.L@b[:,[0,1,1,2]].reshape(-1,2,2)@path.ch.L.swapaxes(1,2)
        adj=G[:,::-1,::-1].copy();adj[:,0,1]*=-1;adj[:,1,0]*=-1
        A=det[:,None,None]**2*G-(tau*d[:,None,None])**2*(B@adj@B)
        num=G-d[:,None,None]**4*np.eye(2)
        gram.append(num);den.append(d);area.append(det);curv.append(A)
        qpeak.append(float((np.max(abs(np.linalg.eigvalsh(num)),axis=1)/d**4).max()))
        if pairs:
            denom=d[ii]*d[jj]
            C=(y[jj,0]-y[ii,0])*denom[:,None]
            cc=np.einsum('nd,nd->n',C,C);nc=np.einsum('nd,nd->n',N[ii],C)
            roll.append(cc**2*det[ii]-4*tau**2*denom**2*nc**2);chords.append(cc)
    den=np.asarray(den);gram=np.asarray(gram);area=np.asarray(area);curv=np.asarray(curv)
    gap,gerr=interpolation_error(gram,10,True);q=np.max(abs(np.linalg.eigvalsh(gram)),axis=2)
    qupper=(np.maximum(q,np.roll(q,-1,axis=0))+gap[None])/np.minimum(den,np.roll(den,-1,axis=0))**4
    gev,ae=interpolation_error(area,20);alo=area.min(axis=0)-gev
    cev,ce=interpolation_error(curv,50,True);eig=np.linalg.eigvalsh(curv)[:,:,0];clo=eig.min(axis=0)-cev
    cidx=int(np.argmin(clo));midx=int(np.argmax(qupper.max(axis=0)))
    ans=dict(sample_gram_peak=max(qpeak),between_node_gram_upper=float(qupper.max()),
             gram_peak_label=path.ch.labels[midx],area_squared_numerator_lower=float(alo.min()),
             curvature_PSD_numerator_lower=float(clo[cidx]),curvature_lower_label=path.ch.labels[cidx],
             observed_curvature_PSD_minimum=float(eig.min()),resolved_degree=[10,20,50,40],
             discarded_floating_Fourier_coefficients=[gerr,ae,ce],samples=count,ordered_partner_count=len(pairs),
             continuous_material_or_directed_roundoff_verified=False)
    if pairs:
        roll=np.asarray(roll);chords=np.asarray(chords)
        re,rt=interpolation_error(roll,40);de,dt=interpolation_error(chords,10)
        lower=roll.min(axis=0)-re;j=int(np.argmin(lower));k,l=pairs[j]
        ans.update(ordered_ball_squared_numerator_lower=float(lower[j]),ordered_ball_observed_minimum=float(roll.min()),
                   closest_distinct_chord_squared_numerator_lower=float(np.min(chords.min(axis=0)-de)),
                   ordered_source=path.ch.labels[k],ordered_target=path.ch.labels[l],
                   ordered_ball_and_distinct_chord_roundoff_tails=[rt,dt])
    return ans
