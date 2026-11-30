"""Joint support-plane steps for physical Cartesian strain and positive material latitude motion."""
import numpy as np
from scipy.optimize import linprog
from r940b_compact_ambient_strains_and_full_support_diameter import Macro,ball_tangents
from r940b_positive_latitude_graphs_and_real_normal_flux_transport import area_graph_derivative
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import build_flux
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def samples(surface,groups):
    rows=[];labels=[]
    for blocks in groups:
        for k,t,p,g in blocks:
            Y=surface.six(k,t,p);A=Y[:,1:3]/np.sqrt(g)[:,:,None]
            e=np.linalg.eigvalsh(A@A.swapaxes(1,2));err=np.max(abs(e-1),axis=1)
            from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal
            _,principal=real_principal(Y);wh=np.argsort(np.max(abs(principal),axis=1))[-min(32,len(t)):]
            pick=np.unique(np.r_[wh,np.argsort(err)[-min(96,len(t)):],np.linspace(0,len(t)-1,min(18,len(t)),dtype=int)])
            rows.extend(zip(Y[pick],g[pick],strict=True))
            labels.extend((k,float(t[j]),float(p[j])) for j in pick)
    Y=np.stack([a for a,g in rows]);g=np.stack([g for a,g in rows])
    return Y,g,labels


def geometry_metrics(surface,space,ambient,groups):
    Y,g,l=samples(surface,groups)
    t=np.array([x[1] for x in l]);p=np.array([x[2] for x in l]);tube=np.array([x[0]=='tube' for x in l])
    v,vt,vp=(space.basis(t,p,i,j)*tube[:,None] for i,j in ((0,0),(1,0),(0,1)))
    dXt=Y[:,3,:,None]*v[:,None,:]+Y[:,1,:,None]*vt[:,None,:]
    dXp=Y[:,4,:,None]*v[:,None,:]+Y[:,1,:,None]*vp[:,None,:]
    mapcols=np.stack((dXt,dXp),axis=1)
    Z=np.stack([ambient.sixcol(i,Y) for i in range(len(ambient.co))],axis=-1)
    d=np.concatenate((mapcols,Z[:,1:3]),axis=-1)/np.sqrt(g)[:,:,None,None]
    A=Y[:,1:3]/np.sqrt(g)[:,:,None]
    h=A@A.swapaxes(1,2);dv=np.einsum('nik,njkm->nijm',A,d)
    dH=dv+dv.swapaxes(1,2)
    es,Q=np.linalg.eigh(h);J=np.einsum('nai,nabk,nbi->nik',Q,dH,Q,optimize=True)
    # Curvature is a physical property at these original labels, independent of
    # the chart chosen. Include both actual principal values with their signs.
    T,P=Y[:,1],Y[:,2];n=np.cross(T,P);ar=np.linalg.norm(n,axis=1);n/=ar[:,None]
    dT,dP=Z[:,1],Z[:,2]
    dN=np.cross(dT.swapaxes(1,2),P[:,None])+np.cross(T[:,None],dP.swapaxes(1,2))
    dN-=np.sum(dN*n[:,None],axis=2)[:,:,None]*n[:,None];dN/=ar[:,None,None]
    hh=Y[:,1:3]@Y[:,1:3].swapaxes(1,2)
    dh=np.einsum('nik,njkm->nijm',Y[:,1:3],Z[:,1:3]);dh+=dh.swapaxes(1,2).copy()
    second=Y[:,[3,4,4,5]].reshape(-1,2,2,3)
    b=np.einsum('nk,nijk->nij',n,second)
    db=np.einsum('nmk,nijk->nijm',dN,second)+np.einsum('nk,nijkm->nijm',n,Z[:,[3,4,4,5]].reshape(len(n),2,2,3,-1))
    W=np.linalg.inv(np.linalg.cholesky(hh));k,q=np.linalg.eigh(W@b@W.swapaxes(1,2));v=W.swapaxes(1,2)@q
    dk=np.einsum('nai,nabm,nbi->nim',v,db,v)-k[:,:,None]*np.einsum('nai,nabm,nbi->nim',v,dh,v)
    return (es-1.).ravel(),J.reshape(-1,d.shape[-1]),k.ravel(),dk.reshape(-1,len(ambient.co)),dict(rows=len(n),labels=l)


@measured('physical_Gram_curvature_sphere_and_diameter_cuts_on_the_registered_body')
def propose(surface,space,ambient,groups,observed):
    n=space.size;m=len(ambient.co);zero=np.zeros(m)
    macro=Macro(surface,observed,ambient);initial=macro.inspect(zero)
    balls=ball_tangents(macro,ambient,initial['D'])
    e,J,k,K,info=geometry_metrics(surface,space,ambient,groups)
    flux=build_flux(surface,[],49);r=flux.value([]).ravel()
    jf=area_graph_derivative(flux,space)
    sx=[]
    for i in range(m):
        z=ambient.sixcol(i,flux.y.reshape(-1,6,3)).reshape(flux.y.shape)
        aa,bb=flux.parts(flux.y,z);sx.append((aa-bb).ravel())
    Jf=np.column_stack((jf,np.stack(sx,axis=1)))
    picks=np.unique(np.r_[np.argsort(abs(k))[-200:],np.argsort(np.max(abs(K),axis=1))[-100:]])
    info.update(initial_macro={a:b for a,b in initial.items() if a not in ('Dcol','Hcol')},
                angular_flux=flux.value([],True),ball_rows=len(balls),spectral_rows=len(e),ranks=[])
    ans=[]
    for wt,margin,trust in ((0.,.25,.75),(.035,.45,.55),(.15,.70,.42)):
        rows=[];rhs=[]
        def add(a,b,c=0.,D=0.,f=0.):
            X=np.atleast_2d(a);ll=len(X)
            rows.append(np.column_stack((X,np.broadcast_to(c,ll),np.broadcast_to(D,ll),np.broadcast_to(f,ll))))
            rhs.append(np.broadcast_to(b,ll))
        add(J,-e,c=-1);add(-J,e,c=-1)
        add(Jf,-r,f=-1);add(-Jf,r,f=-1)
        tau=.1*initial['D']
        cur=np.c_[np.zeros((len(picks),n)),tau*K[picks]]
        cap=max(.996,.965*tau*np.max(abs(k)))
        for sign in (-1,1):add(sign*cur,cap,D=sign*.1*k[picks])
        if balls:
            F=np.array([q[0] for q in balls]);B=np.stack([q[1] for q in balls]);bd=np.array([q[2] for q in balls])
            add(np.c_[np.zeros((len(F),n)),-B],F-bd*initial['D']+1e-8,D=-bd)
        desired=margin*max(0.,initial['margin'])
        current=initial;seen=set();hist=[]
        for it in range(18):
            add(np.r_[np.zeros(n),current['Dcol']],-current['Dbase'],D=-1)
            add(np.r_[np.zeros(n),-current['Hcol']],current['Hbase']-desired,D=.3)
            lp=linprog(np.r_[np.zeros(n+m),1.,1e-7,wt+1e-8],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                bounds=[(-.18*trust,.18*trust)]*n+[(-trust,trust)]*m+[(0,None),(0,2.26/.2),(0,None)],method='highs')
            if not lp.success:hist.append(dict(status=int(lp.status)));break
            b=lp.x[:n];a=lp.x[n:n+m];d=lp.x[-2]
            finite=macro.inspect(a);hist.append(dict(proposed_d=d,diameter=finite['D'],held=finite['held'],margin=finite['margin']))
            if finite['D']<=d+2e-7 and finite['held']>=.3*d+desired-2e-7:
                factor=min(1.,.90/max(space.bound(b),1e-12))
                ans.append((b*factor,a*factor,dict(wt=wt,trust=trust,margin=desired,scale=factor,maximum_graph_speed=space.bound(b*factor),
                    estimated_spatial_Lipschitz=ambient.Lipschitz(a*factor),model_eta=lp.x[-3],model_flux=lp.x[-1])))
                break
            key=(finite['diameter'],finite['antipodal_target'],tuple(np.round(finite['diameter_support'],9)))
            if key in seen:break
            seen.add(key);current=finite
        info['ranks'].append(hist)
    return ans,info

@measured('signed_same_candidate_metric_and_material_circle_area_derivatives')
def check(surface,space,ambient,b,c):
    from r940b_compact_ambient_strains_and_full_support_diameter import Changed
    from r940b_positive_latitude_graphs_and_real_normal_flux_transport import Graph
    from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import target
    t=np.tile(np.linspace(.27,6.24,12),4);p=np.mod(t*1.17+np.repeat(np.arange(4),12),2*np.pi)
    Y=surface.six('tube',t,p);Z=np.zeros_like(Y)
    for i,w in enumerate(c):
        if w:Z+=w*ambient.sixcol(i,Y)
    f=space.basis(t,p)@b;ft=space.basis(t,p,1,0)@b;fp=space.basis(t,p,0,1)@b
    Z[:,1]+=Y[:,3]*f[:,None]+Y[:,1]*ft[:,None]
    Z[:,2]+=Y[:,4]*f[:,None]+Y[:,1]*fp[:,None]
    g=target(t);A=Y[:,1:3]/np.sqrt(g)[:,:,None];B=Z[:,1:3]/np.sqrt(g)[:,:,None]
    d=B@A.swapaxes(1,2);d+=d.swapaxes(1,2).copy()
    flux=build_flux(surface,[],49);jf=(area_graph_derivative(flux,space)@b).reshape(-1,3)
    zz=np.zeros_like(flux.y);ys=flux.y.reshape(-1,6,3)
    for i,w in enumerate(c):
        if w:zz+=w*ambient.sixcol(i,ys).reshape(zz.shape)
    ar,er=flux.parts(flux.y,zz);jf+=ar-er
    report=[]
    for h in (1.2e-4,6e-5):
        hs=[];ff=[]
        for sgn in (-1,1):
            z=Graph(Changed(surface,ambient,sgn*h*c),space,sgn*h*b)
            a=z.six('tube',t,p)[:,1:3]/np.sqrt(g)[:,:,None];hs.append(a@a.swapaxes(1,2))
            ff.append(build_flux(z,[],49).value([]))
        true=(hs[1]-hs[0])/(2*h);actual=(ff[1]-ff[0])/(2*h)
        report.append(dict(h=h,full_metric=float(np.max(abs(true-d))/max(1.,np.max(abs(true)))),
                           circle_Stokes_vs_finite_quadrature=float(np.max(abs(actual-jf)))))
    return report
