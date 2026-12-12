"""Screen two independent endpoint shape amplitudes on the whole movie, then vary the actual path vertices."""
import json,sys
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import r940_change_both_physical_spheres_and_their_competing_marked_routes_while_recomputing_the_initial_diameter as two

mover=two.mover
bank=two.bank


def physical_differential(model,store1,t,d,sq1,coefs,centers,width,sq2):
    old,T0=two.prior_sample(model,store1,t,d,np.ones(len(d)),sq1,return_tangent=True)
    field=mover.WorldFields(old[0],centers,width)
    y,J,N,length=field.raw(coefs,old[1]);T=J@T0
    G0=T0.transpose(0,2,1)@T0
    L=np.linalg.cholesky(G0);oldb=L@old[4]@L.transpose(0,2,1)
    weight=(N@coefs.T)*field.value;xi=field.delta@T0
    hess=np.einsum('nk,nki,nkj->nij',weight,xi,xi)/width**4-weight.sum(axis=1)[:,None,None]*G0/width**2
    B=oldb/length[:,None,None]-hess;g=T.transpose(0,2,1)@T
    s,q=sq2
    tangent=s*(T+q*T@np.linalg.solve(g,B));x=s*(y+q*N)
    return x,tangent,N


def arc_value(c,r):
    z=c/(2*r);b=.985
    safe=np.minimum(z,b)
    val=2*r*np.arcsin(safe)
    slope=1/np.sqrt(1-safe**2)
    high=z>b
    if np.any(high):
        dr=c[high]-2*r*b
        val[high]+=slope[high]*dr+20*dr**2/r
        slope[high]+=40*dr/r
    return val,slope


def optimize_chain(fun,dirs,r,cfg):
    logs=[]
    best_length=np.inf
    best_dirs=dirs.copy()
    for stage in range(cfg['path_rounds']):
        if stage:
            mid=dirs[:-1]+dirs[1:];mid/=np.linalg.norm(mid,axis=1)[:,None]
            dense=np.empty((2*len(dirs)-1,3));dense[::2]=dirs;dense[1::2]=mid;dirs=dense
        first=dirs.copy()
        initialx=fun(first)[0];c=np.linalg.norm(np.diff(initialx,axis=0),axis=1)
        if np.max(c)>=2*r:
            # An inserted chart midpoint may not be a good physical midpoint. Keep the parent valid path.
            if logs:return best_dirs,logs
            raise ValueError('starting physical edge violates the two-reach condition')
        mean=c.mean();worst=2*r*np.arcsin(c/(2*r)).sum()
        if worst<best_length:
            best_length,best_dirs=worst,first.copy()
        if len(first)==2:
            logs.append([stage,2,worst,worst,0])
            continue
        basis=bank.old.lat.loop.core.frames(first[1:-1])
        best=[worst,first.copy()]
        def eval_v(a):
            v=a.reshape(-1,2)
            raw=first[1:-1]+np.einsum('nij,nj->ni',basis,v)
            ln=np.linalg.norm(raw,axis=1);n=raw/ln[:,None]
            current=np.vstack([first[:1],n,first[-1:]])
            x,T,_=fun(current);dx=np.diff(x,axis=0);c=np.linalg.norm(dx,axis=1)
            length,sl=arc_value(c,r)
            if np.max(c)<2*r:
                true=(2*r*np.arcsin(c/(2*r))).sum()
                if true<best[0]:best[:]=[true,current.copy()]
            soft=cfg['spacing']*(c-mean)**2/mean;sl=sl+2*cfg['spacing']*(c-mean)/mean
            edge=sl[:,None]*dx/np.maximum(c[:,None],1e-11);force=edge[:-1]-edge[1:]
            sens=np.einsum('nji,nj->ni',T[1:-1],force)
            local=bank.old.lat.loop.core.frames(n)
            tangent=basis-n[:,:,None]*np.einsum('ni,nij->nj',n,basis)[:,None,:]
            D=local.transpose(0,2,1)@tangent/ln[:,None,None]
            grad=np.einsum('nij,ni->nj',D,sens).ravel()
            return float(np.sum(length+soft)),grad
        res=minimize(eval_v,np.zeros(2*(len(first)-2)),jac=True,method='L-BFGS-B',
                     bounds=[(-cfg['path_box'],cfg['path_box'])]*(2*(len(first)-2)),
                     options={'maxiter':cfg['path_iters'],'ftol':1e-12,'gtol':2e-7,'maxls':14})
        dirs=best[1]
        if best[0]<best_length:
            best_length,best_dirs=best[0],dirs.copy()
        logs.append([stage,len(dirs),worst,best[0],res.nit])
        print('RECURVED MATERIAL SHORTCUT',logs[-1],flush=True)
    return best_dirs,logs


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    first=np.load(next(root.rglob('physical-shortcut-and-chord-correction.npz')))
    inner=np.load(next(root.rglob('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')))
    model=bank.old.Actual(root,cfg)
    centers=inner['centers'];width=float(inner['width']);cc=inner['coeff'];split=int(inner['split'])
    c0=np.zeros_like(cc);c1=np.zeros_like(cc);c0[:split]=cc[:split];c1[split:]=cc[split:]
    tags=inner['marks'];weights=inner['weights']
    uniq,ind=np.unique(tags,axis=0,return_inverse=True);ids=ind.reshape(2,-1)
    fine=bank.old.lat.loop.joint.sphere(cfg['audit_level'])[0]
    fine=np.vstack([uniq,fine[cKDTree(uniq).query(fine)[0]>1e-7]])
    d,w=bank.old.lat.loop.joint.quad(cfg['order_work']);dv,wv=bank.old.lat.loop.joint.quad(cfg['order_verify'])
    times=np.linspace(0,1,cfg['work_times'])
    base=[];norm1=[]
    for t in times:
        sq=two.prior_normalization(model,first,float(t),dv,wv);norm1.append(sq)
        old=two.prior_sample(model,first,float(t),d,w,sq)
        base.append((mover.WorldFields(old[0],centers,width),old,(old[2].sum(),old[2]@np.trace(old[4],axis1=1,axis2=2)/2)))
    def local(q,i):
        F,S,target=base[i];y,n,area,k=F.geometry(q,S);s,r,*_=mover.normalize_steiner((y,n,area,k),target)
        return np.max(abs(k/(s*(1+r*k)))),np.min(np.sum(s*(y+r*n)*n,axis=1)),(s,r)
    endpts=[two.prior_points(model,first,float(i),fine,norm1[-1 if i else 0]) for i in range(2)]
    endcloud=[mover.WorldFields(x,centers,width) for x,n in endpts]
    E=[]
    for i,alist in enumerate([cfg['initial_scales'],cfg['terminal_scales']]):
        bank0={}
        for a in alist:
            cc0=a*(c1 if i else c0)
            k,h,(s,q)=local(cc0,-1 if i else 0)
            y,_,N,_=endcloud[i].raw(cc0,endpts[i][1]);x=s*(y+q*N)
            bank0[a]=(x,N,k,h,s,q)
        E.append(bank0)
    allrows=[]
    for a in cfg['initial_scales']:
        x0,n0,*_=E[0][a];i,j=two.farthest(x0);D=np.linalg.norm(x0[i]-x0[j]);r=D/10
        for b in cfg['terminal_scales']:
            x1,n1,*_=E[1][b];amp=np.min(two.procrustes(x0[ids[0]],x1[ids[1]],weights))
            if amp-.3*D<cfg['macro_margin']:continue
            foc=[];flow=[]
            for i,t in enumerate(times):
                kk,hh,_=local((1-t)*a*c0+t*b*c1,i);foc.append(r*kk);flow.append(hh-r)
            allrows.append([a,b,D,amp,amp-.3*D,max(foc),min(flow)])
    if not allrows:raise ValueError('no endpoint scale keeps the sampled marked margin')
    rows=sorted(allrows,key=lambda z:(z[5],-z[4]))
    # Always retain the original for comparison even when the field scales change.
    original=next(z for z in rows if z[:2]==[1.,1.])
    print('CANDIDATE GEOMETRY SCREEN',len(rows),'best',rows[0],'base',original,flush=True)
    contenders=rows[:cfg['new_pairs']]
    if not any(z[:2]==[1.,1.] for z in contenders):contenders.append(original)
    scores=[]
    for row in contenders:
        a,b,D,amp,delta,_,_=row;r=D/10
        wins=[]
        for i,z in enumerate([a,b]):
            x,n,*_=E[i][z]
            paths=two.path_graph(x,ids[i],r)
            wins.append(two.lower_upper(x,n,ids[i],r,paths))
        slack=min(np.min(two.stretch*wins[0][1]-wins[1][0]),np.min(two.stretch*wins[1][1]-wins[0][0]))
        # First demand all three graph windows, then prefer actual geometric repair.
        scores.append((slack>=cfg['route_margin'],row[5],-slack,row))
        print('ALL MARKED ROUGH WINDOWS OF SCREENED SHAPE',row[:2],slack,flush=True)
    chosen=sorted(scores,key=lambda z:(not z[0],z[1],z[2]))[0][-1]
    a,b=chosen[:2];r=chosen[2]/10
    net=[];profiles=[];sets={}
    for k,t in enumerate(np.linspace(0,1,cfg['verify_times'])):
        pol=two.prior_normalization(model,first,float(t),dv,wv)
        D=two.State(model,first,float(t),dv,wv,fine if t in (0.,1.) else uniq,centers,width,pol)
        coef=(1-t)*a*c0+t*b*c1
        result=D.apply(coef)
        if t==0:
            ix,jx=two.farthest(result[0]);diam=np.linalg.norm(result[0][ix]-result[0][jx]);r=diam/10
        profiles.append([t,r*max(result[2]),min(result[3])-r,*result[4:6],*pol])
        if t==0 or t==1:
            i=int(t);idx=ids[i];x,n=result[:2]
            physical=lambda dirs:physical_differential(model,first,float(t),dirs,pol,coef,centers,width,result[4:6])
            initial=two.path_graph(x,idx,r)
            lo,up=two.lower_upper(x,n,idx,r,initial)
            best=[]
            for e,(ii,jj) in enumerate(combinations(idx,2)):
                print('TRUE PATH STAGE',i,e,lo[e],up[e],len(initial[e]),flush=True)
                dirs,rec=optimize_chain(physical,fine[initial[e]],r,cfg)
                xf=physical(dirs)[0];l=np.linalg.norm(np.diff(xf,axis=0),axis=1)
                if np.max(l)>=2*r:raise ValueError('invalid final physical route')
                price=(2*r*np.arcsin(l/(2*r))).sum()
                best.append(min(up[e],price));sets['path_'+str(i)+'_'+str(e)]=dirs
            net.append((lo,np.array(best),x[idx]))
    amp=two.procrustes(net[0][2],net[1][2],weights)
    gaps=np.r_[two.stretch*net[1][1]-net[0][0],two.stretch*net[0][1]-net[1][0]]
    prof=np.array(profiles)
    print('FULL RECENTERED ACTUAL SPHERE WITH RELAXED CURVES',a,b,diam,r,amp,amp-.3*diam,
          'focal and support',prof[:,1].max(),prof[:,2].min(),'six new margins',gaps,flush=True)
    np.savez_compressed(out/'two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz',
                         scales=[a,b],diameter=diam,amplitudes=amp,profiles=prof,labels=inner['labels'],
                         marks=tags,weights=weights,gaps=gaps,work=np.asarray(rows),nets=np.asarray([q[:2] for q in net]),**sets)
if __name__=='__main__':main()
