"""Construct smooth material clocks on the positive-orbit sphere and price the full pointwise strain.

Only the physical shape and the tangent minimizer of the preceding job are
restored. No preceding tangential finite-element system is solved again.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.sparse.linalg import lsqr
from scipy.spatial import cKDTree

from plane_world import Seat
from ray_world import dot,world,scalar_jets,PAIRS
from whole_korn import read,full_data,R


def shape(inp,cfg):
    d,A,_,starts,ends=full_data(inp,cfg)
    s=read(inp,cfg,'korn_archive','actual-whole-sphere-killing-reduction-world-state.npz')
    S=scalar_jets(d,s['centers'],s['widths'],s['axes'])
    b=world(d,A,S,s['coeff']); del S
    if max(abs(b['vals']-s['geometry']))>3e-8:raise ArithmeticError('different fifty-fourth shape')
    T=b['F'][:,0];T=T/np.linalg.norm(T,axis=1)[:,None]
    frame=np.stack((T,np.cross(b['N'],T)),axis=1);C=frame@b['F'].swapaxes(1,2)
    inv=np.linalg.inv(C);B=inv.swapaxes(1,2)@b['shape']@inv
    return b['P'],b['N'],frame,B,A,starts,ends,d['depth'],d['theta']


def clock_geometry(X,N,frame,B,A,seat):
    # On the exact waist, polar angle of the horizontal position increases
    # strictly along the convex origin-containing curve. Interpolate only to
    # initialize the actual curve solve, then evaluate its derivatives.
    count=16384;s=np.arange(count+1)*seat.period/count
    G,T,_=seat.gamma(s);angles=np.unwrap(np.arctan2(G[:,2],G[:,0]))
    if np.min(np.diff(angles))<=0:raise ArithmeticError('waist polar angle')
    theta=angles[0]+(np.arctan2(X[:,2],X[:,0])-angles[0])%(2*np.pi)
    ss=np.interp(theta,angles,s);rad=np.hypot(X[:,0],X[:,2]);rs=np.maximum(rad,.15)
    for _ in range(3):
        G,T,Acc=seat.gamma(ss);want=np.arctan2(G[:,2],G[:,0]);rg=np.hypot(G[:,0],G[:,2])
        deriv=(G[:,0]*T[:,2]-G[:,2]*T[:,0])/rg**2
        mismatch=np.arctan2(np.sin(want-theta),np.cos(want-theta))
        ss=(ss-mismatch/deriv)%seat.period
    G,T,Acc=seat.gamma(ss);rg=np.hypot(G[:,0],G[:,2]);deriv=(G[:,0]*T[:,2]-G[:,2]*T[:,0])/rg**2
    if np.max(abs(np.sin(np.arctan2(G[:,2],G[:,0])-theta)))>2e-12:raise ArithmeticError('waist inverse')
    ds=(X[:,0,None]*frame[:,:,2]-X[:,2,None]*frame[:,:,0])/rs[:,None]**2/deriv[:,None]
    dr=(X[:,0,None]*frame[:,:,0]+X[:,2,None]*frame[:,:,2])/rs[:,None]
    ratio=rad/rg;dratio=dr/rg[:,None]-rad[:,None]*dot(G,T)[:,None]*ds/rg[:,None]**3
    v=np.clip((rad-.32)/.48,0.,1.);chi=v**3*(10-15*v+6*v**2)
    chip=30*v**2*(1-v)**2/.48
    rot=lambda x:np.stack((-x[...,2],np.zeros_like(x[...,0]),x[...,0]),axis=-1)*(2*np.pi/seat.period)
    roundU=rot(X);seatU=ratio[:,None]*T
    base=roundU+(seatU-roundU)*chi[:,None]
    dseat=dratio[:,:,None]*T[:,None,:]+(ratio[:,None]*ds)[:,:,None]*Acc[:,None,:]
    dbase=rot(frame)*(1-chi[:,None,None])+chi[:,None,None]*dseat+(chip[:,None]*dr)[:,:,None]*(seatU-roundU)[:,None,:]
    # A C2 function of world position, flat to second order on the entire
    # cylinder. Angular dependence disappears near the vertical axis.
    delta=(1-chi)+chi*(ratio-1)
    ddelta=chi[:,None]*dratio+(chip*(ratio-2))[:,None]*dr
    y=np.maximum(X[:,1]-1.08,0.)
    s0=delta**4+y**4; ds0=4*delta[:,None]**3*ddelta+4*y[:,None]**3*frame[:,:,1]
    k=.10**4; beta=s0/(s0+k);db=k/(s0+k)[:,None]**2*ds0
    Y=X*A;a=dot(N,Y);b=np.einsum('ni,nji->nj',Y,frame)
    if a.min()<=.02:raise ArithmeticError('positive-orbit tangent graph')
    dN=B@frame; da=np.einsum('ni,nji->nj',Y,dN)+np.einsum('ni,nji->nj',N,frame*A)
    coeff=N/a[:,None]
    dc=dN/a[:,None,None]-da[:,:,None]*N[:,None,:]/a[:,None,None]**2
    # V_i = W_i U, e_ij = C_ij U + (W_i D_j U + W_j D_i U)/2.
    W=frame-b[:,:,None]*coeff[:,None,:]
    AT=frame@(frame*A).swapaxes(1,2)
    C=np.stack([-coeff*AT[:,i,j,None]-.5*(b[:,i,None]*dc[:,j]+b[:,j,None]*dc[:,i])
                for i,j in PAIRS],axis=1)
    return W,C,base,dbase,beta,db


def smooth_bank(X,T,beta,db):
    ctr=[];width=[];tree=cKDTree(X)
    for w in (.46,1.05,2.4):
        indices=np.flatnonzero(beta>1e-9)
        # One actual vertex per world voxel, followed by a separation test
        # within this scale. All columns are regular at the polar center.
        key=np.floor(X[indices]/(.35*w)).astype(int)
        _,first=np.unique(key,axis=0,return_index=True)
        chosen=[]
        for i in indices[first]:
            if chosen and np.linalg.norm(np.asarray(chosen)-X[i],axis=1).min()<.44*w:continue
            chosen.append(X[i].copy())
        ctr.extend(chosen);width.extend([w]*len(chosen))
    ctr=np.asarray(ctr);width=np.asarray(width)
    rr=[];cc=[];vs=[[],[],[]]
    for k,(center,w) in enumerate(zip(ctr,width)):
        ix=np.array(tree.query_ball_point(center,w),int)
        D=X[ix]-center;t=np.maximum(1-dot(D,D)/w**2,0.)
        f=t**5; df=-10*t[:,None]**4*np.einsum('ni,nji->nj',D,T[ix])/w**2
        jets=(beta[ix]*f,beta[ix]*df[:,0]+db[ix,0]*f,beta[ix]*df[:,1]+db[ix,1]*f)
        rr.append(ix);cc.append(np.full(len(ix),k))
        for v,j in zip(vs,jets):v.append(j)
    index=(np.concatenate(rr),np.concatenate(cc))
    matrices=[sparse.csr_matrix((np.concatenate(v),index),shape=(len(X),len(ctr))) for v in vs]
    return ctr,width,matrices


def quantities(S,W,C,U,DU,coef):
    c=coef.reshape(3,-1).T
    f=U+S[0]@c;df=DU+np.stack((S[1]@c,S[2]@c),axis=1)
    vel=np.einsum('nij,nj->ni',W,f)
    e=np.stack([dot(C[:,h],f)+(dot(W[:,i],df[:,j])+dot(W[:,j],df[:,i]))/2
                for h,(i,j) in enumerate(PAIRS)],axis=1)
    # Matrix norm, using both signs at every station.
    mid=(e[:,0]+e[:,2])/2; off=(e[:,0]-e[:,2])/2
    sigma=abs(mid)+np.hypot(off,e[:,1])
    return vel,e,sigma


def strain_matrix(ix,t,S,W,C):
    x,y=t.T
    val=x[:,None]**2*C[ix,0]+2*(x*y)[:,None]*C[ix,1]+y[:,None]**2*C[ix,2]
    z=x[:,None]*W[ix,0]+y[:,None]*W[ix,1]
    blocks=[]
    for k in range(3):
        blocks.append(S[0][ix].multiply(val[:,k,None])+S[1][ix].multiply((x*z[:,k])[:,None])+
                      S[2][ix].multiply((y*z[:,k])[:,None]))
    return sparse.hstack(blocks,format='csr')


def group_worst(sigma,depth,theta,n,slack):
    order=np.argsort(sigma)[::-1];best=[];seen=set();peak=sigma[order[0]]
    for i in order:
        if sigma[i]<peak-slack:break
        key=(int(depth[i]/.032),int((theta[i]%(2*np.pi))*32/(2*np.pi)))
        if key in seen:continue
        seen.add(key);best.append(int(i))
        if len(best)==n:break
    return np.asarray(best,dtype=int)


def vector_fit(inp,cfg,X,fr,S,W,C,U,DU):
    k=read(inp,cfg,'korn_archive','actual-area-weighted-whole-cap-killing-clock-and-world-load-1.npz')
    ids0=k['material_ids'];tri=k['faces'];xx=X[ids0]
    area=np.linalg.norm(np.cross(xx[tri[:,1]]-xx[tri[:,0]],xx[tri[:,2]]-xx[tri[:,0]]),axis=1)/2
    nodal=np.bincount(tri.ravel(),np.repeat(area/3,3),minlength=len(xx))
    rid=np.unique(np.r_[np.arange(0,len(xx),7),len(xx)-1]);ids=ids0[rid]
    sw=np.sqrt(nodal[rid]/np.mean(nodal[rid]));sv=S[0][ids]
    v,e,_=quantities(S,W,C,U,DU,np.zeros(3*S[0].shape[1]))
    diff=np.einsum('nij,nj->ni',fr[ids],k['velocity'][rid])-v[ids]
    mats=[];rhs=[]
    for j in range(2):
        mats.append(sparse.hstack([sv.multiply((sw*W[ids,j,k])[:,None]) for k in range(3)],format='csr'))
        rhs.append(sw*diff[:,j])
    for t in ((1.,0.),(0.,1.),(2**-.5,2**-.5)):
        vdir=np.tile(t,(len(ids),1))
        w=.85*sw
        mats.append(strain_matrix(ids,vdir,S,W,C).multiply(w[:,None]))
        rhs.append(-w*(t[0]**2*e[ids,0]+2*t[0]*t[1]*e[ids,1]+t[1]**2*e[ids,2]))
    D=sparse.vstack(mats,format='csr');rhs=np.concatenate(rhs)
    G=(D.T@D).tocsc();scale=np.sqrt(np.maximum(G.diagonal(),.025));iv=sparse.diags(1/scale)
    from scipy.sparse.linalg import spsolve
    v=spsolve((iv@G@iv+1e-5*sparse.eye(G.shape[0])).tocsc(),(D.T@rhs)/scale)/scale
    print('SMOOTH_SPHERICAL_CLOCK_FROM_RETAINED_KORN_VELOCITIES',len(ids),D.shape,
          float(np.linalg.norm(D@v-rhs)/np.linalg.norm(rhs)),float(abs(v).max()),flush=True)
    return v


def run():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    X,N,fr,B,A,starts,ends,dep,theta=shape(inp,cfg)
    raw=read(inp,cfg,'parent_archive',cfg['parent_member']);period=2*np.pi*raw['arc_constants'][1]
    seat=Seat(inp,period);W,C,U,DU,beta,db=clock_geometry(X,N,fr,B,A,seat)
    ctr,width,S=smooth_bank(X,fr,beta,db)
    warm=vector_fit(inp,cfg,X,fr,S,W,C,U,DU)
    base=quantities(S,W,C,U,DU,np.zeros_like(warm))
    vel,e,peak=quantities(S,W,C,U,DU,warm);c=warm.copy()
    rim=np.arange(starts[0],ends[0]);_,tc,_=seat.gamma(period*theta[rim]/(2*np.pi))
    V=np.einsum('ni,nij->nj',vel[rim],fr[rim])
    if np.max(abs(V-tc))>3e-9 or np.max(peak[rim])>1e-6:
        raise ArithmeticError(('hard arc clock',np.max(abs(V-tc)),np.max(peak[rim])))
    print('FULL_SMOOTH_CAP_ACTION_REFERENCE_AND_WARM_SUP_STRAIN',len(X),len(ctr),
          base[2].max(),peak.max(),np.quantile(peak,[.5,.95,.99]),np.max(abs(V-tc)),np.max(peak[rim]),flush=True)
    # Independently test the two exact directional strain components.
    rng=np.random.default_rng(187);ids=rng.choice(len(X),127,replace=False)
    ang=rng.uniform(0,np.pi,len(ids));t=np.stack((np.cos(ang),np.sin(ang)),axis=1)
    mat=strain_matrix(ids,t,S,W,C);v=rng.normal(size=len(c));v/=np.linalg.norm(v)
    hs=1e-4; ep=quantities(S,W,C,U,DU,c+hs*v)[1][ids];em=quantities(S,W,C,U,DU,c-hs*v)[1][ids]
    ed=(ep-em)/(2*hs);fd=(t[:,0]**2*ed[:,0]+2*t[:,0]*t[:,1]*ed[:,1]+t[:,1]**2*ed[:,2])
    er=float(np.max(abs(fd-mat@v)));print('TRUE_SMOOTH_SPHERICAL_CLOCK_STRAIN_LINEARIZATION',er,flush=True)
    if er>2e-7:raise ArithmeticError('smooth strain linearization')
    active={};nc=len(c);history=[]
    def insert(i,v):
        a=float(np.arctan2(v[1],v[0])%np.pi)
        key=(int(i),round(a,6))
        active.setdefault(key,(int(i),np.array((np.cos(a),np.sin(a)))))
    # The LP is solved in changes from the smooth fit. Full spectral prices
    # are reevaluated over every real material station before acceptance.
    for ix in np.unique(np.r_[np.linspace(0,len(X)-1,430,dtype=int),rim[::16]]):
        for a in (0.,np.pi/4,np.pi/2):insert(ix,(np.cos(a),np.sin(a)))
    scale_bound=.75
    for it in range(cfg['clock_iterations']):
        ixs=group_worst(peak,dep,theta,220,max(.10,.85*peak.max()))
        ixs=np.unique(np.r_[ixs,np.argsort(peak)[-55:]])
        for i in ixs:
            h=np.array([[e[i,0],e[i,1]],[e[i,1],e[i,2]]]);_,vv=np.linalg.eigh(h)
            insert(i,vv[:,0]);insert(i,vv[:,1])
        ii=np.array([i for i,v in active.values()]);tt=np.array([v for i,v in active.values()])
        L=strain_matrix(ii,tt,S,W,C)
        fixed=(tt[:,0]**2*base[1][ii,0]+2*tt[:,0]*tt[:,1]*base[1][ii,1]+tt[:,1]**2*base[1][ii,2]+L@warm)
        one=sparse.csr_matrix(-np.ones((len(ii),1)))
        pp=sparse.hstack((L,-L,one),format='csr');mm=sparse.hstack((-L,L,one),format='csr')
        from scipy.optimize import linprog
        opt=linprog(np.r_[np.full(2*nc,1.8e-6),1.],A_ub=sparse.vstack((pp,mm)),
               b_ub=np.r_[-fixed,fixed],bounds=[(0,scale_bound)]*(2*nc)+[(0,None)],method='highs',
               options={'time_limit':120.})
        if not opt.success:
            print('SMOOTH_CLOCK_ACTUAL_LP_STATUS',it,opt.status,opt.message,flush=True);break
        trial=warm+opt.x[:nc]-opt.x[nc:2*nc];vt,et,st=quantities(S,W,C,U,DU,trial)
        added=0
        for i in np.unique(np.r_[group_worst(st,dep,theta,130,.85*st.max()),np.argsort(st)[-55:]]):
            old=len(active);_,vv=np.linalg.eigh([[et[i,0],et[i,1]],[et[i,1],et[i,2]]])
            insert(i,vv[:,int(np.argmax(abs(np.linalg.eigvalsh([[et[i,0],et[i,1]],[et[i,1],et[i,2]]]))))])
            added+=len(active)-old
        old=float(peak.max());weight=0.;best=old
        for h in (1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            te=(1-h)*e+h*et
            mx=float(np.max(abs((te[:,0]+te[:,2])/2)+np.hypot((te[:,0]-te[:,2])/2,te[:,1])))
            if mx<best:best=mx;weight=h
        if weight:
            c=(1-weight)*c+weight*trial;vel,e,peak=quantities(S,W,C,U,DU,c)
            history.append([it,weight,peak.max(),len(active)])
            np.savez_compressed(out/'last-improved-smooth-clock.npz',coeff=c,centers=ctr,widths=width)
        print('SMOOTH_CLOCK_COMPLETE_CAP_SPECTRAL_EXCHANGE',it,opt.x[-1],st.max(),old,best,weight,added,
              len(active),flush=True)
        if not added and not weight:break
    V=np.einsum('ni,nij->nj',vel,fr)
    q,sph,six,J,_=__import__('ray_world').true_ray_six(X,N,fr,B,A)
    K=J@vel[:,:,None]
    SQ=np.einsum('ni,nij->nj',K[:,:,0],sph)
    np.savez_compressed(out/'actual-smooth-clock-on-the-positive-orbit-sphere.npz',coeff=c,centers=ctr,widths=width,
                 spectrum_bound_at_vertices=peak,three_strains=e,world_velocity=V,
                 sphere_coordinate=q,sphere_velocity=SQ,material_depth=dep,material_theta=theta,
                 lower_reflection=np.array([1.,-1.,1.]),reference_radius=3.,ray_diagonal=A)
    (out/'smooth-clock-spectral-result.json').write_text(json.dumps(dict(history=history,base=base[2].max(),
           achieved=peak.max(),q95=np.quantile(peak,.95),material_at_max=[dep[np.argmax(peak)],theta[np.argmax(peak)]],
           clock_to_world_tangency=float(np.max(abs(dot(V,N))))))+'\n')
    print('TRUE_DIFFERENTIABLE_GLOBAL_CLOCK_WITH_THE_EXACT_RIGID_SEAT',
          json.dumps(dict(peak=float(peak.max()),q95=float(np.quantile(peak,.95)),
          rms=float(np.sqrt(np.mean(e[:,0]**2+2*e[:,1]**2+e[:,2]**2))),
          material_at_peak=[float(dep[np.argmax(peak)]),float(theta[np.argmax(peak)])],
          rim_velocity_error=float(np.max(abs(V[rim]-tc))),rim_strain=float(peak[rim].max()),
          tangency=float(abs(dot(V,N)).max()))),flush=True)


if __name__=='__main__':run()
