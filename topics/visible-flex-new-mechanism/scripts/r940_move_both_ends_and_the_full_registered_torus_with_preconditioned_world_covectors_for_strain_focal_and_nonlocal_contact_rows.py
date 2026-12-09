"""Move a complete dyadic torus using the world adjoints of its worst constraints.

The finite subspace uses independent Cartesian control fields at every
selected time. Each contact covector is smoothed in material coordinates.
The material metric controls remain shared by every time.
"""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter,terminal
from eight_actual_world_and_one_full_tensor import Stage,material_target,control_decay,TARGET,NC
from joint_after_post_parallel import compiled
from constant_area_parallel_repair import report

def rowjet(basis,site,loads,rows,sign=1.):
    for n,c in enumerate(loads):
        if not np.any(c):
            continue
        a=basis.b[n].getrow(site)
        rows[a.indices]+=a.data[:,None]*(sign*c)

def spatial_reps(data,coords,count):
    chosen=[]
    for i in np.argsort(-data):
        if chosen and np.min(np.linalg.norm((coords[i]-coords[chosen]+.5)%1.-.5,axis=1))<.055:
            continue
        chosen.append(i)
        if len(chosen)==count:break
    return chosen

def covectors(s,b,per_kind):
    # All derivatives here are in the true Cartesian control grid.
    V=[];bounds=[];types=[];truth=[];targets=[]
    ntot=SH[0]*SH[1]
    zero=np.zeros(3)
    G=s.T@s.T.swapaxes(1,2)
    for col,sg in ((0,-1.),(1,1.)):
        for typ,a in ((0,sg*(s.e[:,col]-1)),(1,sg*s.r*s.k[:,col]),(2,sg*s.r*s.edge[:,col])):
            ix=spatial_reps(a,s.q,per_kind)
            for i in ix:
                R=np.zeros((ntot,3))
                C=np.zeros(3*NC)
                N=s.N[i];T=s.T[i]
                if typ==0:
                    v=s.v[i,:,col];u=s.p[i].T@v
                    Tang=u@T
                    rowjet(b,i,[zero,2*u[0]*Tang,2*u[1]*Tang],R,sg)
                    c=s.b.getrow(i);P=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    C.reshape(-1,3)[c.indices]=(-sg*s.e[i,col])*c.data[:,None]*P
                elif typ==1:
                    v=s.d[i,:,col];k=s.k[i,col];Tg=v@T
                    Q=[v[0]**2,2*v[0]*v[1],v[1]**2]
                    Z=Q@s.W[i,3:]
                    eta=np.linalg.solve(G[i],T@Z)
                    rowjet(b,i,[zero,-eta[0]*N-2*k*v[0]*Tg,-eta[1]*N-2*k*v[1]*Tg,
                                Q[0]*N,Q[1]*N,Q[2]*N],R,sg*s.r)
                else:
                    j=int(s.ids[i,col]);d=s.X[j]-s.X[i];dd=d@d;k=s.edge[i,col]
                    if dd<1e-13:continue
                    M=2*(N-k*d)/dd
                    h=2*np.linalg.solve(G[i],T@d)/dd
                    rowjet(b,i,[-M,-h[0]*N,-h[1]*N],R,sg*s.r)
                    rowjet(b,j,[M],R,sg*s.r)
                V.append(R);bounds.append(a[i]);types.append(typ);targets.append(C);truth.append((i,col))
    return np.stack(V),np.array(bounds),np.array(types),np.stack(targets),truth

def directions(raw,bounds,types,loc):
    # Every retained vector is an integrable, periodic displacement of the
    # complete world; SVD is done on the small normalized row Gram only.
    R=raw.reshape(-1,*SH,3)
    D=[]
    for typ,band,n in ((0,2.8,10),(1,1.8,10),(2,2.1,8)):
        ix=np.flatnonzero(types==typ)
        smooth=gaussian_filter(R[ix],(0.,band,band,0.),mode='wrap',truncate=3.7).reshape(len(ix),-1)
        norms=np.linalg.norm(smooth,axis=1);good=norms>1.e-10
        if not np.any(good):continue
        smooth=smooth[good]/norms[good,None]
        w,E=np.linalg.eigh(smooth@smooth.T)
        for i in np.argsort(-w)[:n]:
            if w[i]<1.e-6:continue
            d=(E[:,i]@smooth).reshape(*SH,3)
            d/=np.max(np.linalg.norm(d,axis=-1));D.append(d)
    while len(D)<28:D.append(np.zeros((*SH,3)))
    return np.stack(D)

def budget_from_knots(f,sec):
    index=int(sec['selected']);h,num=f['lambdas'][index]
    base=f['controls']+(num*f['raw_direction'][h]+128)//256
    v=sec['prices'];ep=np.maximum(1-v[:,:,0].min(1),v[:,:,1].max(1)-1)
    geom=v[:,:,2:4].max(axis=(1,2));macro=sec['macro'][:,:2].min(1)
    valid=(geom<=1.)&(macro>.301)
    score=ep+20*np.maximum(0.,geom-.999)+20*np.maximum(0.,.302-macro)
    i=int(np.where(valid,ep,np.inf).argmin()) if np.any(valid) else int(score.argmin())
    amp=int(sec['amplitude'][i])
    K=base+(amp*sec['world_increment']+128)//256
    return i,K,sec['target']*(amp/256.)

def cpread():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'direct_periodic_harmonic_material_cartesian_torus_with_two_integrable_world_corrections.npz')
    sec=np.load(p/'actual_full_harmonic_torus_eight_world_directions_and_one_globally_positive_common_tensor.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    return o,f,sec,old
def addrow(rows,rhs,loc,base,x,other=()):
    a=np.zeros(base)
    for start,v in loc:
        a[start:start+len(v)]+=v
    for i,value in other:a[i]+=value
    rows.append(csr_matrix(a[None,:]));rhs.append(float(x))

def directional_check(s,B,smooth,R,V,kind,info,ct,old):
    d=B.jets(smooth[0]);h=3.e-7
    ans=[]
    for w in (s.W+h*d,s.W-h*d):
        T=w[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        G=T@T.swapaxes(1,2);S=s.p@G@s.p.swapaxes(1,2)
        C=s.b@ct.reshape(-1,3);C=C[:,[0,1,1,2]].reshape(-1,2,2)+np.eye(2)
        hess=w[:,3:]@N[:,:,None];hess=hess[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
        dval=[]
        for k,(i,col) in zip(kind,info):
            sg=2*col-1.
            if k==0:
                v=s.v[i,:,col];a=(v@S[i]@v)/(v@C[i]@v)-1
            elif k==1:
                v=s.d[i,:,col];a=s.r*(v@hess[i]@v)/(v@G[i]@v)
            else:
                j=s.ids[i,col];dx=w[j,0]-w[i,0];a=s.r*2*(dx@N[i])/(dx@dx)
            dval.append(sg*a)
        ans.append(np.array(dval))
    expected=R.reshape(len(R),-1)@smooth[0].ravel()
    return float(np.max(abs((ans[0]-ans[1])/(2*h)-expected)/(1+abs(expected))))

def main():
    ctx.prec=180;o,f,sec,old=cpread();baseidx,K,ct=budget_from_knots(f,sec)
    original_times=f['time'];times=f['tau'];clock=f['shift']
    v=sec['prices'][baseidx];cp=sec['feet'][baseidx]
    extra=np.unique(cp[::3].reshape(-1,2),axis=0)
    hot=Path('previous/between_site_true_contact_prices_at_the_actual_new_initial_chord.json')
    psite=[];tadd=[]
    if hot.exists():
        hotdata=json.loads(hot.read_text())
        for case in hotdata['cases']:
            for i,row in enumerate(case['material_fraction_and_ray']):
                if len(row)<6:continue
                j=int(row[0]);frac=float(row[1]);psite.append(row[2:4])
                from scipy.optimize import brentq
                u=brentq(lambda v:v*v*(3-2*v)-frac,0.,1.,xtol=1e-15)
                tadd.extend((float(original_times[j]),float(original_times[j+1]),
                             float(original_times[j]+u*(original_times[j+1]-original_times[j]))))
                if i==1:
                    psite.append(row[4:6])
                    psite.append((np.array(row[2:4])+.5*((np.array(row[4:6])-row[2:4]+.5)%1.-.5))%1.)
    extra=np.vstack([extra,*([np.array(psite)] if psite else [])])
    ts=np.unique(np.r_[original_times,tadd])
    if len(ts)>len(original_times):
        K=np.stack([np.rint(mix(original_times,t,K)).astype(np.int64) for t in ts])
    axis=np.unique(np.r_[np.searchsorted(ts,original_times[np.round(np.linspace(0,len(original_times)-1,39)).astype(int)]),
                          np.searchsorted(ts,np.asarray(tadd,dtype=float))])
    tk=ts[axis];nt=len(tk)
    q=np.vstack((points((35,41),.425),extra));B=Basis(q,*SH,2)
    signs=(np.array([1.,-1.]));ND=28;ncoef=nt*ND+3*NC+3
    rows=[];rhs=[];saved=[];test=[];cur=[];ri=direct_diameter(K[0])
    D=ri[0]/ri[1];r=D/10;fun=compiled()
    ends=[];lend=[];dam=None
    for j,ii in enumerate(axis):
        w=B.jets(K[ii].astype(float)/DEN);z=(q-mix(times,tk[j],clock))%1.
        stage=Stage(w,None,q,z,material_target(z,old),ct,r,fun)
        R,rval,kt,tar,info=covectors(stage,B,10);smooth=directions(R,rval,kt,info)
        if j in (0,nt//2,nt-1):test.append(directional_check(stage,B,smooth,R,rval,kt,info,ct,old))
        work=R.reshape(len(R),-1)@smooth.reshape(ND,-1).T
        for y,g,typ,cc in zip(rval,work,kt,tar):
            if typ==0:
                addrow(rows,rhs,[(j*ND,g),(nt*ND,cc)],ncoef,-y,[(-3,-1.)])
            else:
                addrow(rows,rhs,[(j*ND,g)],ncoef,-y,[(-2,-1.),(-1,y/D)])
        if j in (0,nt-1):
            qend=points((25,29))+mix(times,tk[j],clock)
            bb=Basis(qend,*SH,0)
            ends.append(bb.jets(K[ii].astype(float)/DEN)[:,0])
            lend.append(np.stack([bb.jets(A)[:,0] for A in smooth]))
        if j==0:
            from scipy.spatial import ConvexHull,distance
            X=(K[0].astype(float)/DEN).reshape(-1,3);hull=ConvexHull(X).vertices
            dd=distance.cdist(X[hull],X[hull]);L=dd.max()
            a,b=np.nonzero(np.triu(dd>=L-.001,1))
            for i,k in zip(hull[a],hull[b]):
                diff=X[i]-X[k];n=diff/np.linalg.norm(diff)
                ft=smooth.reshape(ND,-1,3)
                addrow(rows,rhs,[(0,(ft[:,i]-ft[:,k])@n)],ncoef,D-np.linalg.norm(diff),[(-1,-1.)])
        saved.append(smooth.astype(np.float32));cur.append(stage.price)
    if max(test)>2.e-4:raise ArithmeticError('physical full covector FD failed '+repr(test))
    for sg,pw in zip(signs,old['motion_weights']):
        val,dzero,done=control_decay(*ends,pw,sg)
        addrow(rows,rhs,[(0,-np.einsum('ni,ani->a',dzero,lend[0])),
                         ((nt-1)*ND,-np.einsum('ni,ani->a',done,lend[1]))],ncoef,val-.308*D,[(-1,.308)])
    # The actual mode fields differ between adjacent sections. Limit their
    # predicted world changes at the same 11x13 control stations.
    psi=np.stack(saved)
    for j in range(1,nt):
        for a in range(4,SH[0],7):
            for b in range(3,SH[1],7):
                for c in range(3):
                    v=psi[j,:,a,b,c];u=psi[j-1,:,a,b,c]
                    for sg in (1.,-1.):
                        addrow(rows,rhs,[(j*ND,sg*v),((j-1)*ND,-sg*u)],ncoef,.0028)
    prior=np.array(cur);geo=prior[:,2:].max()
    Cbound=[(max(-.09,-.18-a),min(.09,.18-a)) for a in ct.ravel()]
    obj=np.r_[np.zeros(nt*ND+3*NC),1.,8.,.002]
    bounds=[(-.0035,.0035)]*(nt*ND)+Cbound+[(.0,None),(min(.992,geo-.0009),None),(-.009,.009)]
    sol=linprog(obj,A_ub=vstack(rows,format='csr'),b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(str(sol.message))
    coeff=sol.x[:nt*ND].reshape(nt,ND)
    dw=np.einsum('jk,jkxyc->jxyc',coeff,psi,optimize=True)
    drift=np.asarray([np.rint(DEN*mix(tk,t,dw)).astype(np.int64) for t in ts])
    tensor=np.rint(sol.x[nt*ND:-3].reshape(*TARGET,3)*2**32)/2**32
    tx=np.unique(np.r_[tk,(ts[:-1:3]+ts[1::3])/2 if len(ts[:-1:3])==len(ts[1::3]) else [],
                          (np.arange(193)+.347)/193,1.])
    hq=np.vstack((points((48,55),.211),extra));BB=Basis(hq,*SH,2)
    macro=[];bank=[];caps=[];feet=[]
    for step in (0,8,24,64,128,256):
        trial=K+(step*drift+128)//256
        n,den=direct_diameter(trial[0]);m=terminal(trial,old['motion_weights'],clock[-1],arb(n)/den)
        vals=[];bad=[]
        for t in tx:
            w=BB.jets(mix(ts,t,trial)/DEN);z=(hq-mix(times,t,clock))%1.
            st=Stage(w,None,hq,z,material_target(z,old),ct+tensor*step/256,n/(den*10),fun)
            vals.append(st.price)
            i,j=np.unravel_index(np.argmax(abs(st.edge)),st.edge.shape)
            bad.append(hq[[st.e[:,0].argmin(),st.e[:,1].argmax(),np.argmax(abs(st.k))//2,i,st.ids[i,j]]])
        P=np.array(vals);bank.append(P);caps.append(n);macro.append(m);feet.append(bad)
        print('localized world covectors finite shape joint step',step,n,m,
              [P[:,0].min(),P[:,1].max(),P[:,2].max(),P[:,3].max()],flush=True)
    np.savez_compressed(o/'world_covector_joint_torus_actual_controls_metric_and_independent_extrema.npz',
                         baseidx=baseidx,time=ts,base_world=K,world_increment=drift,tensor=ct,delta_tensor=tensor,
                         steps=[0,8,24,64,128,256],time_nodes=tk,local_coefficients=coeff,
                         checks=tx,feet=feet,prices=bank,D_numerators=caps,macro=macro)
    report(o,'joint_shape_step_using_true_world_covectors_at_missing_and_ordinary_material_contacts.json',
           dict(baseidx=baseidx,control_dimension=nt*ND+3*NC,full_physical_fields=nt*ND,epigraph=sol.x[-3:].tolist(),
                JVP_relative=test,geometric_training_peak=geo,diameters=caps,motion=macro))
if __name__=='__main__':main()
