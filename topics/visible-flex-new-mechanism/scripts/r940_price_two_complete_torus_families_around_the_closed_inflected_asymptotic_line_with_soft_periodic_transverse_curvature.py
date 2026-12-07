"""Full tori, not just boundary data: proper moving frames at both inflections,
two physically different closed ring constructions, all three Gram entries,
curvatures, sampled ball pairs, actual diameter, and a periodic orbit of jets.
"""
import json
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from r940_integrate_a_closed_inflected_asymptotic_spine_with_a_common_transverse_curvature_jet_and_true_periodic_physical_collars import derivative,primitive,unit


def curve(n,b):
    t=2*np.pi*np.arange(n)/n; c=np.cos(2*t); s=np.sin(2*t)
    def world(a,v,z):
        return np.column_stack([a*np.cos(t)-v*np.sin(t),a*np.sin(t)+v*np.cos(t),z])
    X=world(5+c,0*c,b*s); V=world(-2*s,5+c,2*b*c)
    w=np.linalg.norm(V,axis=1); T=V/w[:,None]
    G=world(-8*b*np.sin(t)*(5-c),-4*b*np.cos(t)*(4+c),6*np.cos(t)*(11-c))
    N=unit(G); e=np.cross(N,T)
    k=np.cos(t)*np.linalg.norm(G,axis=1)/w**3
    Q=b*b*(16*(1-c)*(5-c)**2+4*(1+c)*(c+4)**2)+9*(1+c)*(11-c)**2
    tau=-6*b*(40-31*c+c*c)/Q
    return X,T,e,N,k,tau,w


def geom(Y,r=None):
    Yu=derivative(Y); Yv=derivative(Y.swapaxes(0,1)).swapaxes(0,1)
    Yuu=derivative(Yu); Yuv=derivative(Yv);Yvv=derivative(Yv.swapaxes(0,1)).swapaxes(0,1)
    W=np.stack([Y,Yu,Yv,Yuu,Yuv,Yvv],axis=2)
    n=unit(np.cross(Yu,Yv)); G=np.einsum('...ki,...ji->...kj',W[:,:,1:3],W[:,:,1:3])
    h=np.einsum('...ki,...i->...k',W[:,:,3:],n)
    detg=G[:,:,0,0]*G[:,:,1,1]-G[:,:,0,1]**2
    hk=(h[:,:,0]*G[:,:,1,1]-2*h[:,:,1]*G[:,:,0,1]+h[:,:,2]*G[:,:,0,0])/(2*detg)
    gauss=(h[:,:,0]*h[:,:,2]-h[:,:,1]**2)/detg
    kap=abs(hk)+np.sqrt(np.maximum(0,hk**2-gauss))
    P=Y.reshape(-1,3); N=n.reshape(-1,3); ix=ConvexHull(P).vertices; hP=P[ix]
    diam=max(float(cdist(ch,hP).max()) for ch in np.array_split(hP,max(1,len(hP)//400)))
    if r is None: r=diam/10
    tr=cKDTree(P); plus=P+r*N; minus=P-r*N
    mb=[tr.query(plus)[0]-r,tr.query(minus)[0]-r,cKDTree(minus).query(plus)[0]-2*r]
    margins=[float(a.min()) for a in mb]
    rc=float(np.max(kap))
    row=dict(D=diam,rwork=r,maxk=rc,focal_margin=1/rc-r,balls=margins,min_det=float(detg.min()),
             worst_focal=list(map(int,np.unravel_index(np.argmax(kap),kap.shape))),
             worst_ball_source=[int(np.argmin(a)) for a in mb])
    return row,G,W,n


def axis_diagnostics(A):
    V=derivative(A); speed=np.linalg.norm(V,axis=1)
    T=V/speed[:,None]; acc=derivative(T)/speed[:,None]
    local_radius=1/max(np.linalg.norm(acc,axis=1).max(),1e-14)
    d=A[None,:,:]-A[:,None,:]
    norm2=np.einsum('ijk,ijk->ij',d,d)
    dT=np.einsum('ijk,ik->ij',d,T)
    normal=np.sqrt(np.maximum(0,norm2-dT*dT))
    radii=np.full_like(normal,np.inf)
    np.divide(norm2,2*normal,out=radii,where=normal>1e-11)
    np.fill_diagonal(radii,np.inf)
    return dict(sampled_diameter=float(np.sqrt(norm2.max())),
                sampled_federer_radius_upper=float(min(radii.min(),local_radius)),
                local_curvature_radius=float(local_radius),
                closest_pair=list(map(int,np.unravel_index(np.argmin(radii),radii.shape))))


def build(n,m,b,rho,kind,betas):
    X,T,e,N,k,tau,w=curve(n,b)
    th=2*np.pi*np.arange(m)/m
    sin=np.sin(th)[None,:,None]; loss=(1-np.cos(th))[None,:,None]
    lam=rho*tau
    if kind=='normal_sections':
        E=e;lref=np.full(n,1/rho);speed=np.full(n,rho)
    else:
        E=(e+lam[:,None]*T)/np.sqrt(1+lam**2)[:,None]
        lref=1/rho-rho*tau**2; speed=rho/np.sqrt(1+lam**2)
    axis=axis_diagnostics(X+rho*N if kind=='true_circle_tube' else X)
    Y=X[:,None,:]+rho*sin*E[:,None,:]+rho*loss*N[:,None,:]
    f=-k
    H=np.sqrt(abs(tau))*np.exp(primitive(w*f*lref/tau))
    Jr=w*f*H/(2*tau)
    J=primitive(Jr)
    amax=1/max(np.max(abs(J)),1e-40)
    out=[];sav={}
    for bta in betas:
        a=bta*amax; dl=a*H/(1-a*J)
        Yb=Y+loss*(speed*speed*dl)[:,None,None]*N[:,None,:]
        row,G,W,nn=geom(Yb,None if not out else out[0]['rwork'])
        if bta==0:
            G0=G; inv=np.linalg.inv(np.linalg.cholesky(G))
            m0=Yb.reshape(-1,3)
        C=inv@G@inv.swapaxes(-1,-2); ev=np.linalg.eigvalsh(C)
        A=Yb.reshape(-1,3); A=A-A.mean(axis=0); B0=m0-m0.mean(axis=0)
        u,_,v=np.linalg.svd(B0.T@A); rigid= B0@(u@v)-A
        # N is the signed contact normal, which agrees with the physical orientation
        # for the raw t,theta chart (T cross e=N).
        lat=W[:,0]; g=G[:,0]
        ecomp=(lat[:,2]-(g[:,0,1]/g[:,0,0])[:,None]*lat[:,1])
        Eunit=ecomp/np.linalg.norm(ecomp,axis=1)[:,None]
        cross=g[:,0,1]/g[:,0,0]
        lmeas=np.sum(nn[:,0]*(lat[:,5]-2*cross[:,None]*lat[:,4]+cross[:,None]**2*lat[:,3]),axis=1)/(speed*speed)
        row.update(reference_centerline=axis,beta=bta,gramrange=[float(ev.min()),float(ev.max())],RMS=float(np.sqrt(np.mean(np.sum(rigid**2,axis=1)))),
                   relative_tans=float(np.max(abs(Eunit-e))),contact_l_error=float(np.max(abs(lmeas-lref-dl))),
                   riccati_period=float(2*np.pi*np.mean(Jr)))
        out.append(row)
        if len(betas)>1:
            sav[str(bta)]=W
    return out,sav


def main():
    coarse=[]
    for b in np.linspace(1.25,2.20,8):
        for rho in np.linspace(1.25,2.45,9):
            for kind in ('normal_sections','true_circle_tube'):
                rows,_=build(80,44,float(b),float(rho),kind,[0.])
                row=rows[0]
                score=min(row['focal_margin'],*row['balls'])
                # Ball rows contain exact self-contact zeros. For ties retain
                # the independent focal slack of the complete physical surface.
                coarse.append((score,row['focal_margin'],float(b),float(rho),kind,row))
    best=[]
    for kind in ('normal_sections','true_circle_tube'):
        cand=[a for a in coarse if a[4]==kind]
        best.extend(sorted(cand,key=lambda x:(round(x[0],9),x[1]),reverse=True)[:2])
    fine=[];save={}
    for _,__,b,r,kind,co in best:
        rows,W=build(192,96,b,r,kind,[0.,-.35,.35,-.65,.65])
        tag=f'{kind}-{b:.5f}-{r:.5f}'
        fine.append(dict(tag=tag,b=b,rho=r,kind=kind,rows=rows))
        for a,v in W.items(): save[tag+'-'+a]=v
    with open('two-complete-inflected-spine-tori.json','w') as f:
        json.dump(dict(coarse=coarse,fine=fine),f,separators=(',',':'))
    np.savez_compressed('complete-inflected-torus-measured-physical-six.npz',**save)
    print(json.dumps(dict(coarse=len(coarse),fine=fine),indent=2))


if __name__=='__main__':main()
