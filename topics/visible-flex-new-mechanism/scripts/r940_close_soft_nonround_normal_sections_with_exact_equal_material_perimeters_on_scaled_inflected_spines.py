"""Focal-corrected complete material tori on new analytic inflected spines."""
import json
import math
import numpy as np
from r940_integrate_a_closed_inflected_asymptotic_spine_with_a_common_transverse_curvature_jet_and_true_periodic_physical_collars import derivative,primitive,unit
from r940_price_two_complete_torus_families_around_the_closed_inflected_asymptotic_line_with_soft_periodic_transverse_curvature import geom,axis_diagnostics


def spine(n,b,d,h):
    t=2*np.pi*np.arange(n)/n; c=np.cos(2*t); s=np.sin(2*t)
    er=np.column_stack((np.cos(t),np.sin(t),0*t))
    X=(5+c+d*(1+c)**2)[:,None]*er; X[:,2]=b*s*(1+h*(1+c))
    V=derivative(X); A=derivative(V); J=derivative(A); w=np.linalg.norm(V,axis=1)
    Z=np.cross(V,A); ct=np.cos(t); good=abs(ct)>1e-8
    signed=np.empty_like(Z); signed[good]=Z[good]/ct[good,None]
    signed[~good]=-np.cross(V[~good],J[~good])/np.sin(t[~good,None])
    T=V/w[:,None]; N=unit(signed); e=np.cross(N,T)
    k=ct*np.linalg.norm(signed,axis=1)/w**3; tau=np.empty(n)
    tau[good]=np.einsum('ij,ij->i',Z[good],J[good])/np.sum(Z[good]**2,axis=1)
    tau[~good]=(d-3/8)/(b*(1-2*h))
    return t,X,w,T,e,N,k,tau


def arcXY(th,B,D):
    C=B[:,0,None]; arc=C*th; rate=C+0*th
    x=C*np.sin(th); y=C*(1-np.cos(th))
    for j in range(1,B.shape[1]):
        k=2*j; aa=B[:,j,None]; bb=D[:,j,None]
        arc=arc+(aa*np.sin(k*th)+bb*(1-np.cos(k*th)))/k
        rate=rate+aa*np.cos(k*th)+bb*np.sin(k*th)
        sm=np.sin((k-1)*th)/(k-1); sp=np.sin((k+1)*th)/(k+1)
        cm=(1-np.cos((k-1)*th))/(k-1); cp=(1-np.cos((k+1)*th))/(k+1)
        x=x+(aa*(sm+sp)+bb*(cm+cp))/2
        y=y+(aa*(cp-cm)+bb*(sm-sp))/2
    return arc,rate,x,y


def position(S,nt,r,m,frac,tilt,beta,skew):
    t,X,w,T,e,N,k,tau=S
    z=frac*(2*m+1)/(2*m-1); a=r/(1+z/(2*m+1))
    B=np.zeros((len(t),m+1)); B[:,0]=a*(1+z*math.comb(2*m,m)/4**m)
    for j in range(1,m+1):B[:,j]=2*a*z*math.comb(2*m,m-j)/4**m
    D=np.zeros_like(B); lam=r*tilt*tau
    E=(e+lam[:,None]*T)/np.sqrt(1+lam**2)[:,None]
    sigma0=a*(1+z); base=(1+lam**2)/sigma0-2*lam*tau
    H=np.sqrt(abs(tau))*np.exp(primitive(-w*k*base/tau)); drift=-w*k*H/(2*tau)
    J=primitive(drift); par=beta/max(np.max(abs(J)),1e-30); dl=par*H/(1-par*J)
    denom=base+dl+2*lam*tau
    if denom.min()<=0:return None,dict(reason='contact_radius',minimum=float(denom.min()))
    B[:,1]+=(1+lam**2)/denom-sigma0
    D[:,1]=skew*a*(.65+.35*np.cos(2*t))
    jj=2*np.arange(m+1); ang=jj[:,None]*np.linspace(0,2*np.pi,257)[None,:]
    sig=B@np.cos(ang)+D@np.sin(ang)
    lower=(sig.min(axis=1)-np.pi/256*np.sum((abs(B)+abs(D))*jj,axis=1)).min()
    if lower<=1e-5:return None,dict(reason='positive_speed',minimum=float(lower))
    u=2*np.pi*np.arange(nt)[None,:]/nt; target=B[:,0,None]*u
    lo=np.zeros_like(target); hi=lo+2*np.pi; th=np.broadcast_to(u,target.shape).copy()
    for _ in range(27):
        arc,rate,_,__=arcXY(th,B,D); err=arc-target
        hi=np.where(err>0,th,hi);lo=np.where(err<0,th,lo); new=th-err/rate
        th=np.where(abs(err)<2e-14,th,np.where((new>lo)&(new<hi),new,(lo+hi)/2))
    arc,rate,x,y=arcXY(th,B,D)
    Y=X[:,None,:]+x[:,:,None]*E[:,None,:]+y[:,:,None]*N[:,None,:]
    return Y,dict(a=float(a),min_sigma=float(lower),clock=float(abs(arc-target).max()),
                  period=float(2*np.pi*B[0,0]),mean_riccati=float(np.mean(drift)),
                  desired=base+dl,speed=B[:,0]/np.sqrt(1+lam**2))


def evaluate(S,nt,r,m,frac,tilt,beta,skew,G0=None,Y0=None,rwork=None):
    Y,ctr=position(S,nt,r,m,frac,tilt,beta,skew)
    if Y is None:return ctr,None,None
    row,G,W,N=geom(Y,rwork); speed=ctr.pop('speed'); desired=ctr.pop('desired')
    q=G[:,0,0,1]/G[:,0,0,0]; lat=W[:,0]
    measured=np.sum(N[:,0]*(lat[:,5]-2*q[:,None]*lat[:,4]+q[:,None]**2*lat[:,3]),axis=1)/speed**2
    row.update(ctr,l_error=float(abs(measured-desired).max()),
        transverse_gram_error=float(abs(G[:,:,1,1]-(ctr['period']/(2*np.pi))**2).max()))
    if G0 is not None:
        inv=np.linalg.inv(np.linalg.cholesky(G0)); ev=np.linalg.eigvalsh(inv@G@inv.swapaxes(-1,-2))
        P=Y.reshape(-1,3);Q=Y0.reshape(-1,3);P=P-P.mean(axis=0);Q=Q-Q.mean(axis=0)
        u,_,v=np.linalg.svd(Q.T@P)
        row.update(gram=[float(ev.min()),float(ev.max())],RMS=float(np.sqrt(np.mean(np.sum((P-Q@(u@v))**2,axis=1)))))
    return row,W,G


def main():
    axes=[]
    for b in (.8,1.,1.2,1.45,1.7,2.):
        for d in (-.25,-.10,.05,.15,.25,.325):
            for h in (-.4,-.22,0.,.18,.32):
                S=spine(112,b,d,h); t,X,w,T,e,N,k,tau=S
                if not np.all(np.isfinite(tau)) or tau.max()>=-.002:continue
                for r in (1.18,1.32,1.46,1.60,1.76,1.92):
                    axis=axis_diagnostics(X+r*N); D=axis['sampled_diameter']; R=axis['sampled_federer_radius_upper']
                    axes.append(dict(b=b,d=d,h=h,r=r,axis=axis,margin=min(r,R-r)-(D+2*r)/10,
                                     tau=[float(tau.min()),float(tau.max())]))
    axes.sort(key=lambda z:z['margin'],reverse=True)
    rep=[]; used=set()
    for z in axes:
        key=tuple(z[k] for k in ('b','d','h'))
        if key in used:continue
        used.add(key);rep.append(z)
        if len(rep)==15:break
    coarse=[]
    for z in rep:
        b,d,h,r=(z[k] for k in ('b','d','h','r')); S=spine(72,b,d,h)
        for m in (2,5):
            for frac in (.22,.56,1.):
                for tilt in (0.,.55,1.):
                    row,W,G=evaluate(S,48,r,m,frac,tilt,0.,0.)
                    if W is None:continue
                    coarse.append(dict(config=[b,d,h,r,m,frac,tilt],base=row,
                                       score=min(row['focal_margin'],*row['balls'])))
    chosen=sorted(coarse,key=lambda z:(round(z['score'],9),z['base']['focal_margin']),reverse=True)[:5]
    fine=[];data={}
    for j,z in enumerate(chosen):
        b,d,h,r,m,f,v=z['config'];S=spine(192,b,d,h)
        ro,W0,G0=evaluate(S,120,r,m,f,v,0.,0.); Y0=W0[:,:,0]
        out=[];data['Wbase_'+str(j)]=W0
        for bet,sk in ((-.35,0.),(.35,0.),(-.2,-.45),(.2,.45),(0.,-.8),(0.,.8)):
            row,W,G=evaluate(S,120,r,m,f,v,bet,sk,G0,Y0,ro['rwork']);row.update(beta=bet,skew=sk)
            if W is not None:data[f'W_{j}_{bet}_{sk}']=W
            out.append(row)
        fine.append(dict(config=z['config'],base=ro,trial=out))
    result=dict(naxis=len(axes),axis_best=axes[:8],number_soft=len(coarse),selected=fine,
                coarse_pass=sum(z['base']['focal_margin']>0 and min(z['base']['balls'])>=-1e-9 for z in coarse))
    with open('soft-inflected-complete-torus-price.json','w') as f:json.dump(dict(result=result,axes=axes,coarse=coarse),f)
    np.savez_compressed('soft-inflected-true-complete-world-fields.npz',**data)
    print('RESULT '+json.dumps(result,separators=(',',':')))


if __name__=='__main__':main()
