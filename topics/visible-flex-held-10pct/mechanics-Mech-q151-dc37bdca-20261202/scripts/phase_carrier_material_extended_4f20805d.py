"""Evaluate the original signed q151 material geometry in extended arithmetic for the added phase carriers."""
import math

import numpy as np
from numpy.polynomial import chebyshev as C, polynomial as P

import q151_geometry as geom

LD=np.longdouble
ORD=geom.JET_ORDERS


def quintic(rep,q,deriv):
    # SharedJetQuintic stores its normalized Hermite polynomial in long double.
    # Keep its result in that precision through the angular Fourier contraction.
    knots=rep.x
    span=np.clip(np.searchsorted(knots,q,side='right')-1,0,len(knots)-2)
    width=np.asarray(knots[span+1]-knots[span],dtype=LD)
    eta=(q-np.asarray(knots[span],dtype=LD))/width
    poly=rep._normalized[:,:,span]
    value=np.zeros(poly.shape[1:],dtype=LD)
    for degree in range(5,deriv-1,-1):
        value=value*eta+(math.factorial(degree)//math.factorial(degree-deriv))*poly[degree]
    value/=width**deriv
    index=np.searchsorted(knots,q)
    exact=(index<len(knots))&(knots[np.minimum(index,len(knots)-1)]==q)
    if np.any(exact):
        value[:,exact]=rep.jets[deriv,:,index[exact]].T
    return value


def shoulder(model,q,u,side):
    data=model.data
    e0=LD(data['chart_warp'].item())
    length=LD(model.L)
    h,hp,hpp=geom._step(np.clip(4*q/length-3,0,1))
    eps,ep,epp=e0*(1-h),-e0*hp*4/length,-e0*hpp*(4/length)**2
    width=LD(data['lift_width'].item())
    if data['chart_Epp'].item()!=0.:
        raise ValueError('Unsupported material chart warp')
    odd,even=data['odd'],data['even']
    coeff=[quintic(model.rep,q,k) for k in range(3)]
    out=np.empty((6,len(q),len(u),3),dtype=LD)
    changing=np.flatnonzero((eps!=e0)&(eps!=0))
    groups=[np.flatnonzero(eps==e0),np.flatnonzero(eps==0),*np.array_split(changing,max(1,(len(changing)+15)//16))]
    for rows in groups:
        if not len(rows):
            continue
        constant=np.all(eps[rows]==eps[rows[0]])
        ee=eps[rows[:1] if constant else rows,None]
        psi=geom._inverse_phi(u[None,:],ee)
        fields=[geom._fourier(coeff[k][:,rows],psi,odd,even,m) for k,m in ORD]
        inlet=q[rows]<=width
        if np.any(inlet):
            theta=psi-e0/2*np.sin(2*psi)
            val,dt,dtt=geom._core(theta,np.asarray(data['core_frequencies'],dtype=LD),
                                 np.asarray(data['core_coefficients'],dtype=LD))
            t1=1-e0*np.cos(2*psi)
            t2=2*e0*np.sin(2*psi)
            target=(val,dt*t1[...,None],dtt*t1[...,None]**2+dt*t2[...,None])
            for j in range(3):
                diff=[]
                for m in range(3):
                    wanted=np.zeros_like(val)
                    if j==0:
                        wanted=target[m]
                    elif j==1 and m==0:
                        wanted[...,2]=1
                    original=geom._fourier(np.asarray(model.rep.jets[j,:,:1],dtype=LD),psi,odd,even,m)
                    diff.append(wanted-original)
                pol=np.asarray(geom.CENTER_HERMITE[j],dtype=LD)
                weights=[width**(j-k)*P.polyval(q[rows[inlet]]/width,P.polyder(pol,k)) for k in range(3)]
                for field,(k,m) in zip(fields,ORD,strict=True):
                    field[inlet]+=weights[k][:,None,None]*diff[m]
        sn,cs=np.sin(2*psi),np.cos(2*psi)
        den=1-ee*cs
        ps=ep[rows,None]*sn/(2*den)
        pu=1/den
        pss=(epp[rows,None]*sn/2+2*ep[rows,None]*cs*ps-2*ee*sn*ps**2)/den
        psu=(ep[rows,None]*cs*pu-2*ee*sn*ps*pu)/den
        puu=-2*ee*sn*pu**2/den
        ps,pu,pss,psu,puu=(v[...,None] for v in (ps,pu,pss,psu,puu))
        x,xs,xp,xss,xsp,xpp=fields
        physical=(x,xs+xp*ps,xp*pu,xss+2*xsp*ps+xpp*ps**2+xp*pss,
                  xsp*pu+xpp*ps*pu+xp*psu,xpp*pu**2+xp*puu)
        for dest,field in zip(out,physical,strict=True):
            dest[rows]=field
    out[...,2]*=side
    return out


def cap(model,q,u,side):
    source=np.empty((6,len(q),len(u),3),dtype=LD)
    near=q<=geom.OUTER
    for axis,(mode,chebs,powers) in enumerate(model.cap_series):
        phase=mode[:,None]*u
        sn,cs=np.sin(phase),np.cos(phase)
        trig=sn if axis==1 else cs
        table=(trig,mode[:,None]*(cs if axis==1 else -sn),-mode[:,None]**2*trig)
        for k,(cheb,power) in enumerate(zip(chebs,powers,strict=True)):
            radial=np.empty((len(q),len(mode)),dtype=LD)
            if np.any(near):
                radial[near]=P.polyval(q[near]/LD(geom.RADIUS),np.asarray(power,dtype=LD)).T
            if np.any(~near):
                radial[~near]=C.chebval(2*q[~near]/LD(geom.RADIUS)-1,np.asarray(cheb,dtype=LD)).T
            for i,(deriv,m) in enumerate(ORD):
                if deriv==k:
                    source[i,...,axis]=radial@table[m]
    source[...,2]*=side
    zeros=np.zeros_like(q)
    flat=np.stack(geom._circle(q,np.ones_like(q),zeros,zeros,zeros,zeros,u))
    delta=source-flat
    v,d,dd=(a[:,None,None] for a in geom._cutoff(q))
    out=flat+v*delta
    out[1]+=d*delta[0]
    out[3]+=2*d*delta[1]+dd*delta[0]
    out[4]+=d*delta[2]
    out[0,...,2]+=side*LD(model.pole)
    marked=q<=geom.INNER
    if np.any(marked):
        for dest,v in zip(out,geom._flat_marker(q[marked],u,side),strict=True):
            dest[marked,:,2]+=v
    return out


def material(old,chart,q,u,side):
    q,u=np.asarray(q,dtype=LD),np.asarray(u,dtype=LD)
    if np.finfo(LD).eps>=np.finfo(np.float64).eps:
        raise ValueError('Extended material arithmetic unavailable')
    if chart not in ('shoulder','cap') or side not in (1,-1) or q.ndim!=1 or u.ndim!=1:
        raise ValueError('Invalid original chart coordinates')
    field=(shoulder if chart=='shoulder' else cap)(old._geom,q,u,side)
    return ((field*LD(150))/LD(old._geom.height))*LD(old.scale)
