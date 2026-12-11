"""Choose a continuous ordering of two independently admissible torus clocks on the latest physical world."""
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import arb

import joint_early_frozen_and_late_harmonic_loads_on_one_closed_torus as physical
import compact_material_peak_calibration as phi
import positive_material_on_the_joined_torus as mapped
from selected_positive_landmark_charts_for_the_late_physical_world import ID,ZIP

curved=physical.curved;reg=physical.reg;fit=physical.fit
OUT='two_strictly_increasing_clocks_and_noncontracting_interior_physical_scales_on_the_early_late_changed_torus.json'
PAR='accepted_monotone_physical_and_material_time_vertices_and_actual_similarity_values.npz'


def route(cost,a,b,price_coordinates):
    n,m=cost.shape;peak=np.full((n,m),np.inf);tie=np.full((n,m),np.inf)
    prev=np.full((n,m,2),-1,np.int32);peak[0,0]=cost[0,0];tie[0,0]=0.
    for i in range(n):
        for j in range(m):
            if not i and not j:continue
            best=None
            for di,dj in ((1,1),(1,0),(0,1)):
                ii,jj=i-di,j-dj
                if ii<0 or jj<0:continue
                ce=max(peak[ii,jj],cost[i,j])
                ct=tie[ii,jj]+(abs(a[i]-b[j])+abs(a[ii]-b[jj]))*(a[i]-a[ii]+b[j]-b[jj])/4
                key=(round(ce,9),ct,ce)
                if best is None or key<best[0]:best=(key,ii,jj)
            (key,ii,jj)=best;peak[i,j]=key[-1];tie[i,j]=key[1];prev[i,j]=[ii,jj]
    ij=[];i,j=n-1,m-1
    while True:
        ij.append((i,j))
        if i==j==0:break
        i,j=prev[i,j]
    ij=ij[::-1]
    return np.array([[a[i],b[j],price_coordinates[i,j]] for i,j in ij]),float(peak[-1,-1])


def metric(T,L):
    U=L@T;s=np.linalg.eigvalsh(U@U.swapaxes(1,2))
    return np.array([float(s[:,0].min()),float(s[:,1].max())])


def run():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    binding=read('bound_complete_physical_parent.json');maps=read(mapped.OUT);real=read(physical.OUT)
    if binding['run']!=ID or binding['sha256']!=ZIP or not maps['complete'] or not real['finished'] or maps['world']!=real['source']:
        raise ArithmeticError('physical and material archives do not match')
    model,view=curved.load(p/physical.PAR);ts=model.ts
    if fit.digest(model.K)!=real['world_sha'] or model.extra_pole is not None:
        raise ArithmeticError('wrong actual joined physical torus')
    q=view['price_material'];ref=view['held_reference_tensor'];L=np.linalg.inv(np.linalg.cholesky(ref))
    with np.load(p/mapped.PAR) as qf:
        if str(qf['world'])!=real['source'] or int(qf['denominator'])!=phi.DEN:raise ArithmeticError('wrong positive material maps')
        fields=[(c,float(r),tuple(t),a,float(h)) for c,r,t,a,h in zip(qf['centers'],qf['radii'],qf['clocks'],qf['stretch_ticks'],qf['amplitudes'])]
    because=real['terminal_macro_checks'][str(real['selected']['1'])]
    if not because['valid'] or min(map(arb,because['signed']))<=arb(3)/10 or not arb(because['image'])>0:raise ArithmeticError('new terminal bounds')
    S=dict(world=real['world_sha'],material_source=maps['world'],fixed_tensor=view['reference_sha'],
           signed=because['signed'],image=because['image'],diameter=real['initial_diameter'],trials=[],selected=None,finished=False)
    def save():fit.report(o,OUT,S)
    @lru_cache(maxsize=64)
    def st(s):return model.state(s)
    def chart(u,q,use):
        y,D=phi.chart(q,u,fields) if use else (q,np.eye(2))
        c=fit.context_at(model.g,ts,u,model.layers)
        z,J,_=model.material(y,u,c)
        return reg.Basis(z,*reg.SH,1),D@J
    def tangent(s,material):
        B,J=material;_,P,b,scale=st(float(s))
        return scale*(J@reg.rational_jets(B.jets(P),b)[:,1:3])
    focus=np.unique(np.r_[view['actual_hotspots'][:,1:3],np.array([f[0] for f in fields])],axis=0)
    idx=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//317)),[np.argmin(np.sum(((q-v+.5)%1-.5)**2,axis=1)) for v in focus]]).astype(int)
    tfields=np.array([f[2] for f in fields]).ravel()
    sa=np.unique(np.r_[0.,1.,ts[::7],ts[[1,2,3,4,7,12,25,140,164,315,327,330]],np.linspace(0.,1.,29),tfields])
    mu=np.unique(np.r_[0.,1.,ts[::11],ts[[1,2,3,4,7,12,25,140,164,315,327,330]],np.linspace(0.,1.,29),tfields])
    QQ=q[idx];U=tangent(0.,chart(0.,QQ,True));W0=np.linalg.inv(np.linalg.cholesky(U@U.swapaxes(1,2)))
    ds=np.empty((2,len(sa),len(mu),2))
    # Keep each physical section only once while all registered clocks use different exact pullbacks.
    stock=[st(float(s))[1:] for s in sa]
    for j,u in enumerate(mu):
        B,J=chart(float(u),QQ,True)
        for i,(P,b,scale) in enumerate(stock):
            F=scale*(J@reg.rational_jets(B.jets(P),b)[:,1:3])
            ds[:,i,j]=[metric(F,L[idx]),metric(F,W0)]
    S['training']=[len(sa),len(mu),len(idx)];save()
    proposals=[]
    for f in range(2):
        for release in (False,True):
            m,M=ds[f,:,:,0],ds[f,:,:,1]
            scale=np.maximum(1.,2./(m+M)) if release else np.ones_like(m)
            scale[0,0]=scale[-1,-1]=1.
            cost=np.maximum(1.-scale*m,scale*M-1.)
            nodes,screen=route(cost,sa,mu,scale)
            for smooth in (.0625,.25,.625):
                z=nodes.copy();u=(z[:,0]+z[:,1])/2
                z[:,0]=(1-smooth)*z[:,0]+smooth*u;z[:,1]=(1-smooth)*z[:,1]+smooth*u
                # Positive derivatives of each clock on every edge; no horizontal/vertical dwell remains.
                if np.min(np.diff(z[:,:2],axis=0))<=0:raise ArithmeticError('material/physical clock stopped')
                proposals.append((f,release,smooth,screen,z))
    extra=np.unique(np.r_[(np.arange(127)+.517)/127,*[np.linspace(f[2][0],f[2][-1],17) for f in fields]])
    baseline_times=np.unique(np.r_[view['price_times'],view['geometry_times'],ts,(ts[1:]+ts[:-1])/2,extra])
    # Reuse the baseline on its own new physical world and new spatial registration.
    # Each proposed clock then adds its true corner times and their quarter points.
    lo=tangent(0.,chart(0.,q,True));fullW=np.linalg.inv(np.linalg.cholesky(lo@lo.swapaxes(1,2)))
    def price(z,use,qq,ws,times):
        u=(z[:,0]+z[:,1])/2
        dense=np.unique(np.r_[times,u,*[(1-w)*u[:-1]+w*u[1:] for w in (.25,.5,.75)]])
        sides=np.zeros((2,2));feet=np.zeros((2,2,3))
        for t in dense:
            s,m,w=np.array([np.interp(t,u,z[:,k]) for k in range(3)])
            T=np.sqrt(w)*tangent(float(s),chart(float(m),qq,use))
            for k,A in enumerate(ws):
                F=A@T;v=np.linalg.eigvalsh(F@F.swapaxes(1,2))
                for side,values in enumerate((1-v[:,0],v[:,1]-1)):
                    i=int(np.argmax(values))
                    if values[i]>sides[k,side]:sides[k,side]=float(values[i]);feet[k,side]=[float(t),*qq[i]]
        return sides,feet,len(dense)
    diag=np.array([[0.,0.,1.],[1.,1.,1.]])
    old,foot,count=price(diag,True,q,(L,fullW),baseline_times)
    S['unretimed']=old.tolist();S['unretimed_feet']=foot.tolist();S['unretimed_times']=count;save()
    candidates=[]
    rough_times=np.unique(np.r_[np.linspace(0.,1.,65),extra[::4],view['price_times'][::14]])
    for i,(f,rel,x,h,z) in enumerate(proposals):
        y,pts,n=price(z,True,QQ,(L[idx],W0),rough_times)
        report=dict(objective=f,physical_scale=rel,smoothing=x,node_price=h,screen=y.tolist(),scale_square_max=float(z[:,2].max()))
        S['trials'].append(report);candidates.append((float(max(y[f])),i));save()
    shortlist=set()
    for f in range(2):
        for rel in (False,True):
            good=[v for v in candidates if proposals[v[1]][0]==f and proposals[v[1]][1]==rel]
            if good:shortlist.add(min(good)[1])
    winner=None
    base_extra={}
    def unretimed_on(extra):
        for t in extra:
            key=float(t)
            if key not in base_extra:
                U=tangent(key,chart(key,q,True))
                base_extra[key]=np.array([[1-z[0],z[1]-1] for z in (metric(U,L),metric(U,fullW))])
        return np.maximum(old,np.max(np.array([base_extra[float(t)] for t in extra]),axis=0)) if len(extra) else old
    for i in sorted(shortlist):
        f,rel,x,h,z=proposals[i];r=S['trials'][i]
        y,pts,n=price(z,True,q,(L,fullW),baseline_times)
        u=(z[:,0]+z[:,1])/2
        joint=np.unique(np.r_[u,*[(1-w)*u[:-1]+w*u[1:] for w in (.25,.5,.75)]])
        compare=unretimed_on(np.setdiff1d(joint,baseline_times))
        r['unretimed_on_the_same_times']=compare.tolist()
        r['held']=y.tolist();r['held_feet']=pts.tolist();r['held_size']=[n,len(q)]
        a=float(z[:,2].max());r['area_necessary_error']=(a-1)/(a+1)
        if max(y[0])<max(old[0])-1.e-7 and (winner is None or max(y[0])<winner[0]):
            winner=(float(max(y[0])),i,z)
        save()
    S['selected']=None if winner is None else winner[1];S['finished']=True;save()
    if winner is not None:
        np.savez_compressed(o/PAR,world=real['world_sha'],registered_source=maps['world'],
            material_field_count=len(fields),clocks_and_squared_physical_scale=winner[2],frozen=view['reference_sha'])
    print('positive registered and physical clocks on the true changed torus',
          S['unretimed'],S['unretimed_feet'],S['selected'],[(j,S['trials'][j]) for j in sorted(shortlist)],flush=True)


if __name__=='__main__':run()
