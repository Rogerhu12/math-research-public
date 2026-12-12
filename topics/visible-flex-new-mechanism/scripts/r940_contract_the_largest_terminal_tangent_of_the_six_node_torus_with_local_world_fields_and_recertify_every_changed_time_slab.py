"""Change the actual contractive world at its terminal tangent peak and prove the tube on its changed cells."""
from pathlib import Path
from fractions import Fraction as F
import json
import os
import subprocess
import time
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from flint import ctx
import selective_harmonic_contractions as contraction
import joint_harmonic_area_rows as wave

base=contraction.harmonic
parent=contraction.parent
UNIT=contraction.UNIT
RUN=48944603698
HASH='37fcf53ecbe98a15f694dc5ee12fa5e8f9c753fb39a858ef0812000b6fce7636'
CHOICE=2
OUT='directional_world_changes_at_the_true_terminal_metric_peak_of_the_contractive_harmonic_torus.json'
PAR='actual_quintic_world_lowering_the_fixed_initial_tensor_after_contracting_the_terminal_peak.npz'


def read(p):
    d=json.loads((p/contraction.OUT).read_text());cert=json.loads((p/base.OUT).read_text())
    if not d.get('finished') or not d['all_time_tube'] or d['selected']!=CHOICE or d['source']!=contraction.RUN:
        raise ValueError('wrong certified contracting world')
    K,tk,den,ep,R,cap,_,_,_,guards=base.read(p)
    cells,old,nodes=contraction.unpack(cert,tk)
    with np.load(p/contraction.PAR,allow_pickle=False) as a:
        if int(a['source'])!=contraction.RUN or int(a['denominator'])!=UNIT or not np.array_equal(a['knots'],nodes):
            raise ValueError('different knot scales')
        paths=a['physical_scales'];s=paths[CHOICE].copy();floors=a['certified_floors'].copy()
        if not np.array_equal(old,paths[0]) or np.any(np.minimum(s[:-1],s[1:])<floors) or s[0]!=UNIT or s[-1]*4096!=4055*UNIT:
            raise ValueError('the selected scale law lost its true tube')
    if len(K)!=382 or d['worst'][CHOICE][1][0]!=1.:raise ValueError('different terminal peak')
    return K,tk,den,ep,R,cap,guards,cells,nodes,s,d


def source_at(bank,t,tk):
    k,h=parent.at(t,tk);return (1-h)*bank[k]+h*bank[k+1]


def norm(v):
    return v/np.linalg.norm(v,axis=-1,keepdims=True)


def frame(P):
    T=P[:,1:3];G=T@T.swapaxes(1,2);W=np.linalg.inv(np.linalg.cholesky(G))
    N=norm(np.cross(T[:,0],T[:,1]));b=(P[:,3:]@N[:,:,None])[...,0];B=np.empty_like(G)
    B[:,0,0]=b[:,0];B[:,0,1]=B[:,1,0]=b[:,1];B[:,1,1]=b[:,2]
    ev,V=np.linalg.eigh(W@B@W.swapaxes(1,2))
    return T,N,G,ev,V.swapaxes(1,2)@W


def build(K,tk,den,peak,q,Basis):
    nx,ny=K.shape[1:3];J=Basis(q,nx,ny,2).jets(K[-1].astype(float)/den)
    *_,curv,_=frame(J);strength=np.max(abs(curv),axis=1);foci=[]
    for i in np.argsort(-strength):
        if all(np.linalg.norm((q[i]-z+.5)%1-.5)>.10 for z in foci):foci.append(q[i])
        if len(foci)==3:break
    centers=np.array([peak[1],peak[0],*foci]);center=Basis(centers,nx,ny,1)
    ctrl=np.stack(np.meshgrid(np.arange(nx)/nx,np.arange(ny)/ny,indexing='ij'),axis=-1)
    diff=(ctrl[None]-centers[:,None,None]+.5)%1-.5
    support=lambda j,r:np.maximum(0.,1.-np.sum(diff[j]**2,axis=-1)/r**2)**3
    W=np.linalg.inv(np.linalg.cholesky(center.jets(K[0].astype(float)/den)[:,1:3]@center.jets(K[0].astype(float)/den)[:,1:3].swapaxes(1,2)))
    bank=[]
    for k,t in enumerate(tk):
        P=K[k].astype(float)/den;C=center.jets(P);T=C[:,1:3];Z=W@T;_,V=np.linalg.eigh(Z@Z.swapaxes(1,2))
        e=norm(V[0,:,-1]@Z[0]);l=norm(V[1,:,0]@Z[1]);N=norm(np.cross(T[:,0],T[:,1]))
        taper=np.clip((t-.80)/.16,0,1);taper=taper*taper*(3-2*taper)
        def projected(j,axis):
            return ((P-C[j,0])@axis)[:,:,None]*axis
        high=projected(0,e);low=projected(1,l);f=[-high,-support(0,.23)[:,:,None]*high,-support(0,.41)[:,:,None]*high,
                low,support(1,.31)[:,:,None]*low,-(P-C[0,0])]
        for j in range(2,len(centers)):
            normal=projected(j,N[j]);f.extend([-support(j,.28)[:,:,None]*normal,-support(j,.45)[:,:,None]*normal])
        bank.append(taper*np.stack(f))
    return np.stack(bank),centers


def geometric_rows(z,fields,r):
    T,N,G,ev,dirs=frame(z);P=z[:,0];gi=np.linalg.inv(G)
    D=fields[:,:,1:3];dn=-np.einsum('mbij,bj,bik,bka->mba',D,N,gi,T)
    vals=[];rows=[]
    for k in (0,1):
        v=dirs[:,k];second=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        q=np.einsum('bi,bia->ba',second,z[:,3:]);t=np.einsum('bi,bia->ba',v,T)
        dq=np.einsum('bi,mbia->mba',second,fields[:,:,3:]);dt=np.einsum('bi,mbia->mba',v,D)
        f=r*ev[:,k]
        deriv=r*(np.einsum('mba,ba->mb',dn,q)+np.einsum('ba,mba->mb',N,dq))-2*f*np.einsum('mba,ba->mb',dt,t)
        top=np.argsort(abs(f))[-45:];rows.extend((np.sign(f[top])*deriv[:,top]).T);vals.extend(abs(f[top]))
    tree=cKDTree(P)
    for sign in (-1,1):
        _,ix=tree.query(P+sign*r*N,k=10)
        delta=P[ix]-P[:,None,:];squared=np.sum(delta**2,axis=-1)
        f=2*r*np.sum(delta*N[:,None,:],axis=-1)/np.maximum(squared,1.e-15);f[squared<1.e-10]=0.
        ii,jj=np.unravel_index(np.argsort(abs(f).ravel())[-44:],f.shape);jj=ix[ii,jj]
        d=P[jj]-P[ii];q=np.sum(d*d,axis=1);ratio=2*r*np.sum(N[ii]*d,axis=1)/q
        dd=fields[:,jj,0]-fields[:,ii,0]
        der=(2*r*(np.einsum('mba,ba->mb',dn[:,ii],d)+np.einsum('ba,mba->mb',N[ii],dd))
             -2*ratio*np.einsum('mba,ba->mb',dd,d))/q
        rows.extend((np.sign(ratio)*der).T);vals.extend(abs(ratio))
    return np.array(rows),np.asarray(vals)


def fit(K,tk,den,bank,B,geo,H,nodes,scales,r,trust,extra_rows=()):
    d=bank.shape[1];wl=np.linalg.inv(np.linalg.cholesky(H));rows=[];rhs=[]
    def add(A,b):
        rows.extend(A);rhs.extend(b)
    for t in np.unique(np.r_[np.linspace(.80,1.,12),tk[-14::2],1.]):
        sigma=np.interp(t,nodes,scales)/UNIT
        C=source_at(K,t,tk)/den;V=source_at(bank,t,tk)
        T=sigma*B.jets(C)[:,1:3];Z=wl@T;spec,U=np.linalg.eigh(Z@Z.swapaxes(1,2))
        dz=np.array([wl@(sigma*B.jets(v)[:,1:3]) for v in V])
        for side,sg in ((0,-1),(1,1)):
            v=U[:,:,side];val=sg*(spec[:,side]-1);top=np.argsort(val)[-42:];v=v[top]
            a=np.einsum('bi,bia->ba',v,Z[top]);b=np.einsum('bi,mbia->mba',v,dz[:,top])
            m=2*sg*np.einsum('ba,mba->bm',a,b);add(np.c_[m,-np.ones(len(m))],-val[top])
        z=sigma*geo.jets(C);w=np.array([sigma*geo.jets(v) for v in V])
        m,price=geometric_rows(z,w,r)
        add(np.c_[m,np.zeros(len(m))],np.maximum(0.,.99965-price))
    for gradients,bounds in extra_rows:add(np.c_[gradients,np.zeros(len(gradients))],bounds)
    sol=linprog([*np.zeros(d),1],A_ub=np.asarray(rows),b_ub=np.asarray(rhs),
                bounds=[(-trust,trust)]*d+[(0.,2.)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:d],float(sol.fun)


def certify(K,Y,den,ep,cap,cells,scales,stop,o):
    changed=np.any(Y!=K,axis=(1,2,3));active=[i for i,(j,_,_,_) in enumerate(cells) if changed[j] or changed[j+1]]
    stats=o/'continuous-new-full-step-slab-counts.txt';binary=o/'world-time-spline-sites.bin'
    proof=[];finished=False;w=K[0].size*8
    with binary.open('wb') as f:
        for a in Y:(a.astype('<f8')/den).tofile(f)
    try:
        # The terminal contact and its nearest transitions are tested first.
        for i in reversed(active):
            if time.time()>stop-40:break
            j,v,h,_=cells[i];s=int(min(scales[i:i+2]));z=max(v.denominator,h.denominator)
            if int(np.max(abs(Y[j:j+2])))*z>=2**53:raise ArithmeticError('inexact dyadic subdivision')
            if z>1:
                a,b=int(z*v),int(z*h)
                data=np.stack([(z-a)*Y[j]+a*Y[j+1],(z-b)*Y[j]+b*Y[j+1]])
                with binary.open('r+b') as f:f.seek(w*j);(data.astype('<f8')/(z*den)).tofile(f)
            try:ret=base.repair.run_cell(j,cap,s,stats,stop)
            finally:
                if z>1:
                    with binary.open('r+b') as f:f.seek(w*j);(Y[j:j+2].astype('<f8')/den).tofile(f)
            proof.append([i,s,ret])
            if ret[5] or ret[-1]:break
        else:finished=True
    except (subprocess.TimeoutExpired,TimeoutError):pass
    finally:binary.unlink(missing_ok=True)
    return dict(complete=finished,changed_nodes=int(changed.sum()),changed_cells=len(active),
                inherited_cells=len(cells)-len(active),visited=proof)


def main(read_world=read, field_builder=None, direction_builder=None, anchor_test=None,
         source=RUN, digest=HASH, choice=CHOICE, report=OUT, parameters=PAR):
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=180
    K,tk,den,ep,R,cap,guards,cells,nodes,scales,old=read_world(p);r=float(cap/10)
    site=parent.core.parent.points;Basis=parent.core.parent.geom.Basis;nx,ny=K.shape[1:3]
    peak=np.array(old['worst'][choice])[:,1:]
    q=np.unique(np.vstack([site((39,43),.31),site((31,37),.609),peak]),axis=0)
    extra=[v['q'] for v in R.get('witnesses',[]) if isinstance(v,dict) and np.asarray(v.get('q')).shape==(2,) and np.all(np.isfinite(v['q']))]
    zq=np.unique(np.vstack([site((37,41),.337),site((31,35),.791),peak,*([np.array(extra)] if extra else [])]),axis=0)
    if field_builder is None:bank,centers=build(K,tk,den,peak,zq,Basis)
    else:bank,centers=field_builder(K,tk,den,peak,zq,Basis,ep,guards)
    B=Basis(q,nx,ny,1);geo=Basis(zq,nx,ny,2);T0=B.jets(K[0].astype(float)/den)[:,1:3];H=T0@T0.swapaxes(1,2)
    # Check the focal linearization on the actual terminal surface at a simple principal curvature.
    sigma=float(scales[-1])/UNIT
    z=sigma*geo.jets(K[-1].astype(float)/den)
    dz=sigma*geo.jets(bank[-1,1])
    T,N,G,ev,dirs_at=frame(z);idx=int(np.argmax(ev[:,1]-ev[:,0]))
    v=dirs_at[idx,1];v2=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
    normal_velocity=-(dz[idx,1:3]@N[idx])@np.linalg.solve(G[idx],T[idx])
    derivative=normal_velocity@(v2@z[idx,3:])+N[idx]@(v2@dz[idx,3:])-2*ev[idx,1]*(v@T[idx])@(v@dz[idx,1:3])
    fd_h=2.**-16
    finite=(frame(z[idx:idx+1]+fd_h*dz[idx:idx+1])[3][0,1]-frame(z[idx:idx+1]-fd_h*dz[idx:idx+1])[3][0,1])/(2*fd_h)
    if abs(finite-derivative)>1.e-6*(1+abs(derivative)):raise ArithmeticError(('terminal curvature derivative',finite,derivative))
    if direction_builder is None:
        dirs=[];lin=[]
        for tr in (.025,.085):
            d,val=fit(K,tk,den,bank,B,geo,H,nodes,scales,r,tr);dirs.append(d);lin.append(val)
        simple=np.zeros(len(dirs[0]));simple[1]=.06;dirs.append(simple)
    else:dirs,lin=direction_builder(K,tk,den,bank,B,geo,H,nodes,scales,r,old)
    changes=[np.tensordot(bank,d,axes=(1,0)) for d in dirs]
    del bank
    q0=np.unique(np.vstack([q,site((47,53),.565)]),axis=0);b0=Basis(q0,nx,ny,1)
    v=b0.jets(K[0].astype(float)/den)[:,1:3];white=np.linalg.inv(np.linalg.cholesky(v@v.swapaxes(1,2)))
    early=np.unique(np.r_[tk[tk>=.76],(nodes[:-1][nodes[:-1]>=.77]+nodes[1:][nodes[:-1]>=.77])/2,np.linspace(.77,1.,53)])
    def pre(Y):
        m=np.inf;M=-np.inf
        for t in early:
            s=np.interp(t,nodes,scales)/UNIT;Z=s*(white@b0.jets(source_at(Y,t,tk)/den)[:,1:3]);lo,hi=contraction.generalized(Z)
            m=min(m,lo.min());M=max(M,hi.max())
        return float(max(1-m,M-1))
    reference=pre(K);meta=[];pending=[]
    for j,dK in enumerate(changes):
        for f in (1.,.5,.25,.125,.0625):
            Y=K+np.rint(f*den*dK).astype(np.int64)
            if np.max(abs(Y))>=2**53 or not np.array_equal(Y[0],K[0]):raise ValueError('bad new dyadic world')
            if anchor_test is not None:anchor_test(K,Y,den,ep,guards)
            cost=pre(Y);end=contraction.endpoint_prices(Y,den,ep,guards)(int(scales[-1]))
            idx=len(meta);meta.append(dict(direction=j,fraction=f,pre=cost,endpoint=end))
            if cost<reference-1.e-7 and end['valid']:pending.append((cost,idx))
    D=dict(finished=False,source=source,sha256=digest,parent_choice=choice,initial_diameter_upper=ep['D_rational'],
           unchanged_true_scale_law=True,curvature_differential=[float(derivative),float(finite)],centers=centers.tolist(),linearized=lin,pre_parent=reference,trials=meta)
    def save():(o/report).write_text(json.dumps(D))
    save()
    if not pending:D.update(finished=True,selected=None);save();print('no directional world passed the endpoint and peak pretest',meta,flush=True);return
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    cover=base.repair.cover;cover.DEN=den;cover.OUT=o;cover.prove(K,ep,[],stop,{},lambda:None)
    valid=[];worlds={}
    for _,i in sorted(pending):
        if time.time()>stop-40*60:break
        Y=K+np.rint(meta[i]['fraction']*den*changes[meta[i]['direction']]).astype(np.int64)
        test=certify(K,Y,den,ep,cap,cells,scales,stop-35*60,o);meta[i]['tube']=test;save()
        if test['complete']:
            valid.append(i);worlds[i]=Y
            if len(valid)>=3:break
    D['tested_geometry']=[i for _,i in pending if 'tube' in meta[i]]
    D['unpriced_geometry']=[i for _,i in pending if 'tube' not in meta[i]]
    if not valid:
        D.update(finished=True,selected=None);save();print('no complete geometric successor among the true directional trials',[(i,meta[i].get('tube',{}).get('visited',[])[-1:] ) for _,i in sorted(pending)],flush=True);return
    qf=np.unique(np.vstack([q0,site((67,71),.561),site((61,67),.791),*(np.asarray(v['q']) for v in guards)]),axis=0);bf=Basis(qf,nx,ny,1)
    Z=bf.jets(K[0].astype(float)/den)[:,1:3];wf=np.linalg.inv(np.linalg.cholesky(Z@Z.swapaxes(1,2)))
    ts=np.unique(np.r_[tk,nodes,(tk[1:]+tk[:-1])/2,(np.arange(151)+.321)/151,(np.arange(139)+.765)/139])
    shape=(35,39);qh=site(shape,.489);bh=Basis(qh,nx,ny,1);modes=wave.half_lattice(5)
    result={};allworlds={-1:K,**{i:worlds[i] for i in valid}}
    for j,Y in allworlds.items():
        low=np.inf;high=-np.inf;where=[None,None]
        for t in ts:
            s=np.interp(t,nodes,scales)/UNIT;P=wf@(s*bf.jets(source_at(Y,t,tk)/den)[:,1:3])
            m,M=contraction.generalized(P);a,b=np.argmin(m),np.argmax(M)
            if m[a]<low:low=float(m[a]);where[0]=[float(t),*qf[a].tolist()]
            if M[b]>high:high=float(M[b]);where[1]=[float(t),*qf[b].tolist()]
        vals=[]
        for t in np.unique(np.r_[tk[::13],tk[-1],(np.arange(19)+.393)/19]):
            s=np.interp(t,nodes,scales)/UNIT;T=s*bh.jets(source_at(Y,t,tk)/den)[:,1:3]
            h=wave.Section(T.reshape(*shape,2,3),qh,modes)
            if not vals:init=h;W=np.linalg.inv(np.linalg.cholesky(h.h.H))
            v=wave.price(h,init)[0];E=np.linalg.eigvalsh((W@h.h.H)@W.T)
            vals.append([float(t),v['unsmoothed'],float(np.log(E[-1])),float(h.h.area)])
        result[j]=dict(lower=low,upper=high,peak=max(1-low,high-1),worst=where,
                       waves=max(v[1] for v in vals),period=max(v[2] for v in vals),sections=vals)
    ok=[j for j in valid if result[j]['peak']<result[-1]['peak']-1e-7]
    selected=min(ok,key=lambda j:result[j]['peak'],default=None)
    if selected is not None:np.savez_compressed(o/parameters,source=source,zip=digest,choice=selected,denominator=den,controls=worlds[selected],times=tk,scale_knots=nodes,scale_units=scales)
    D.update(finished=True,selected=selected,independent=[len(ts),len(qf)],actual=result);save()
    for j in [-1,*valid]:print('true directed terminal world with continuous tube',j,result[j]['lower'],result[j]['upper'],result[j]['waves'],result[j]['period'],result[j]['worst'],flush=True)
    if selected is not None:print('selected certified directional world',selected,meta[selected]['tube']['changed_cells'],meta[selected]['endpoint'],flush=True)


if __name__=='__main__':main()
