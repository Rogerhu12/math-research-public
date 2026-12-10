"""Change K along a complete shoulder, keeping the swept Beta waist and its material angles."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.special import betainc
from scipy.interpolate import CubicSpline
from r940_continue_the_same_swept_beta_waist_with_new_stronger_constant_negative_radial_profiles import true_prices


def initial(n):
    ang=np.linspace(0,2*np.pi,65537)
    si,co=np.sin(ang),np.cos(ang)
    q=np.clip((np.arcsin(abs(co))-.205)/.04,0,1)
    e=q**4*(35+q*(-84+q*(70-20*q)))
    f=1+(betainc(55,5,si*si)-1)*e
    ix=(len(ang)-1)//4
    amp=.8845/cumulative_simpson(f[:ix+1]*(si[:ix+1]-co[:ix+1]),x=ang[:ix+1],initial=0)[-1]
    rho=.315+amp*f
    arc=cumulative_simpson(rho,x=ang,initial=0)
    x=cumulative_simpson(-rho*si,x=ang,initial=0)
    x-=x[ix]
    y=cumulative_simpson(rho*co,x=ang,initial=0)
    source=np.stack([1/rho,x,y,si,co],axis=1)
    source[-1]=source[0]
    k,x,y,si,co=CubicSpline(arc,source,axis=0,bc_type='periodic')(arc[-1]*np.arange(n)/n).T
    z=np.zeros(n)
    return np.column_stack([k,z,x,y,z,-si,co,z,z,z,z+1,co,si,z]),arc[-1]


def diff(v,h):
    return (np.roll(v,-3,axis=0)-np.roll(v,3,axis=0)-9*(np.roll(v,-2,axis=0)-np.roll(v,2,axis=0))
            +45*(np.roll(v,-1,axis=0)-np.roll(v,1,axis=0)))/(60*h)


def solve(n,par,cfg,initializer=initial):
    controlled=isinstance(par,dict)
    if controlled:
        from scipy.special import comb
        coef=np.asarray(par['controls'])
        degree=len(coef)-1;ii=np.arange(degree+1);bc=comb(degree,ii)
        L=par['L']
    else:d0,dm,d1,L=par
    width=1/131072
    def val(s):
        t=min(s/L,1)
        ease=lambda v:v**3*(10+v*(-15+6*v))
        if controlled:
            x=t*t*(3-2*t)
            d=float(np.dot(coef,bc*x**ii*(1-x)**(degree-ii)))
        else:d=d0+(dm-d0)*ease(2*t) if t<=.5 else dm+(d1-dm)*ease(2*t-1)
        return d*d*(1-min(max((s-L)/width,0),1)**2)
    z,P=initializer(n)
    I=solve_ivp(lambda s,v:[v[1],val(s)*v[0]],[0,L+width],[1,0],method='DOP853',
                rtol=1e-12,atol=3e-14,dense_output=True,max_step=min(.007,L/20))
    def rhs(t,a):
        J,Jp=I.sol(t)
        b=Jp/J
        k,m=a[:,0],a[:,1]
        n0=(m*m-val(t))/k
        dmdu,dndu=diff(np.stack([m,n0],axis=1),P/n).T
        T,V,N=a[:,5:8],a[:,8:11],a[:,11:14]
        return np.column_stack([dmdu/J+b*(n0-k),dndu/J-2*b*m,V,-m[:,None]*N,-n0[:,None]*N,m[:,None]*T+n0[:,None]*V])
    budget=0
    s=0.
    for end in (L,L+width):
        while s<end-1e-15:
            k,m=z[:,0],z[:,1]
            if min(k)<=.012 or np.max(abs(z))>30 or not np.isfinite(z).all():
                return dict(params=par,failed_depth=s),None
            speed=np.max((abs(m)+np.sqrt(val(s)))/k)/I.sol(s)[0]
            h=min(end-s,.7*P/(n*max(speed,.07)),.01)
            a=rhs(s,z)
            b=rhs(s+h/2,z+h*a/2)
            c=rhs(s+h/2,z+h*b/2)
            e=rhs(s+h,z+h*c)
            z+=h*(a+2*b+2*c+e)/6
            s+=h
            n0=(z[:,1]**2-val(s))/z[:,0]
            v=.5*(abs(z[:,0]+n0)+np.hypot(z[:,0]-n0,2*z[:,1]))
            budget=max(budget,float(v.max()))
    k,m=z[:,0],z[:,1]
    X,T,V,N=z[:,2:5],z[:,5:8],z[:,8:11],z[:,11:14]
    J,Jp=I.sol(L+width)
    C=J*P/(2*np.pi);Cp=Jp*P/(2*np.pi)
    O=C*(k[:,None]*V-m[:,None]*T)-Cp*N
    U=diff(X,P/n);UU=diff(U,P/n);UV=diff(V,P/n)
    normal=np.cross(U,V);normal/=np.linalg.norm(normal,axis=1)[:,None]
    dot=lambda a,b:np.einsum('ni,ni->n',a,b)
    g11=dot(U,U);g12=dot(U,V);g22=dot(V,V);det=g11*g22-g12*g12
    s11=-dot(UU,normal);s12=-dot(UV,normal);s22=m*m/k*dot(N,normal)
    tr=(s11*g22+s22*g11-2*s12*g12)/det;ga=(s11*s22-s12*s12)/det
    physical=.5*(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*ga)))
    sinb=N[0,2];den=Cp+sinb
    rise=(X[0,0]-C)*np.sqrt(1-sinb*sinb)/den if den>0 else 100.
    Y=X-.296*N;flow=dot(Y,N);emask=X[:,1]>.001
    ob=dict(params=par,n=n,minimum_y=float(O[emask,1].min()),minimum_y_address=int(np.argmin(np.where(emask,O[:,1],np.inf))),
        min_y_quarter=float(O[:n//4,1].min()),height_rise=float(rise),pole_required=float(rise+X[0,2]),radius=float(C),slope=float(Cp),
        observed_diameter=float(2*np.linalg.norm(X,axis=1).max()),support=float(flow.min()),focal=.296*budget,actual_rim_focal=.296*float(physical.max()),
        compatibility=float(np.max(np.linalg.norm(U-J*T,axis=1))),weighted_support=float((Y[:,0]*N[:,0]+Y[:,1]*N[:,1]+.025*Y[:,2]*N[:,2]).min()),
        minimum_k=float(k.min()),latitude_max=float(N[:,2].max()))
    return ob,dict(X=X,T=T,V=V,N=N,k=k,m=m,kn=m*m/k,tm=np.zeros(n),omega=O,J=J,Jp=Jp,du=P/n)


def score(r):
    if 'failed_depth' in r:return 1e5
    geometry=25*max(0,r['focal']-.985)+15*max(0,-r['support'])+10*max(0,r['observed_diameter']-2.935)
    # A genuinely negative angular velocity evades the sign implication. Otherwise
    # the conditional required pole height must fit the present reflected body.
    sign=min(max(0,r['minimum_y']+.012)/.012,max(0,r['pole_required']-1.467))
    return geometry+sign+.1*r['focal']+.007*min(6,r['pole_required'])


def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    rows=[];allgood=[]
    for p in c['profiles']:
        row,_=solve(c['coarse'],p,c);rows.append(row)
    series=sorted(rows,key=score)
    for s in series[:c['shortlist']]:
        row,f=solve(c['middle'],s['params'],c)
        if f is not None:
            row['additional']=true_prices(f,.296,1.172)
            allgood.append((row,f))
    if not allgood:
        (out/'profile-records.json').write_text(json.dumps(dict(coarse=rows)));return
    def rank(item):
        v=item[0];a=v['additional']
        return score(v)+max(0,.012+a['lowest'][0])+max(0,.012-a['highest'][0])+3*max(0,-a['signed_exposure_ratio'])
    target=min(allgood,key=rank)[0]
    fine,fields=solve(c['fine'],target['params'],c)
    if fields is not None:
        fine['additional']=true_prices(fields,.296,1.172)
        file=out/'nonconstant-negative-profile-new-beta-waist-and-terminal-rotation.npz'
        np.savez_compressed(file,**fields,params=target['params'])
        fine['member']=hashlib.sha256(file.read_bytes()).hexdigest()
    print(json.dumps(dict(coarse_count=len(rows),middle=[x[0] for x in allgood],fine=fine)),flush=True)
    (out/'profile-records.json').write_text(json.dumps(dict(coarse=rows,middle=[x[0] for x in allgood],fine=fine)))
if __name__=='__main__':main()
