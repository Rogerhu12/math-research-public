"""Continue accepted physical caps, then build the full middle cap and price all three fixed rim response operators."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from flint import ctx,arb
import r940_move_both_complete_physical_caps_by_the_registered_boundary_energy_forces_against_their_full_metric_and_opposite_ball_fields as old
import r940_free_the_entire_cap_disk_parameterization_beyond_the_true_ear_collar_and_couple_both_actual_physical_parent_meshes as atlas
cap=old.cap;dn=old.dn
def relative_rate(Y,T,d):
    g=cap.p.gradient(Y,T);v=cap.p.frames(d,T,g)
    return float(np.linalg.svd(v,compute_uv=False)[:,0].max())
def midbody(lam,l):
    g=cap.g;k=len(l);w=g.rim_width(l)[0];b=g.Body(lam);W=b.eval(l,0*l);C=W[0];N=np.cross(W[1],W[2]);r=[]
    for d in [0.,.025]:r.append(cap.p.raw(l,w+d,b))
    for h in [.24,.55,1.]:
        y=w+.025+h*(cap.p.H-w-.025);V=cap.p.raw(l,y,b);r.append(V+cap.p.prior.smooth(h)*(C+y[:,None]*np.array([0.,1.,0.])-V))
    for h in np.linspace(0,1,7)[1:]:
        a,y,_,_=cap.p.prior.profile(np.array([h]));r.append(C+a[0]*N+np.array([0.,cap.p.H+y[0],0.]))
    top=cap.refine(cap.p.prior.coord(r[-1]),.38);V,T,UV,sg=top
    oritop=any(any(v==0 and t[(j+1)%3]==1 for j,v in enumerate(t)) for t in T)
    if not oritop:T=T[:,::-1]
    inside=V[k:];X=np.vstack(r+[np.column_stack((inside[:,0],np.full(len(inside),r[-1][0,1]),inside[:,1]))])
    tr=np.vstack([cap.p.prior.strips(j*k,(j+1)*k,k) for j in range(10)]+[T+10*k])
    q=np.linspace(0,g.PERIOD,300,endpoint=False);ww=g.rim_width(q)[0]
    hard=np.concatenate([b.eval(q,h*ww)[0] for h in [-1.,-.5,0.,.5,1.]])
    return X,tr,hard
def signed_table(X,T,H,datasets):
    n=len(H);fields=[[] for x in X];items=[]
    for i in range(len(X)):
        for j in range(len(X)):
            if i==j:continue
            a=datasets[i];b=datasets[j];ev,V=eigh(a[1],b[0]);v=V[:,-1];h=H@v;w=a[3]@v;u=b[2]@v;u[:n]=h
            iw=len(fields[i]);fields[i].append(w);iu=len(fields[j]);fields[j].append(u)
            items.append((i,j,iw,iu,h,w))
    area=[];E=[]
    for Y,tr,fs in zip(X,T,fields):
        a,e=dn.directed_parts(Y,tr,fs);area.append(a);E.append(e)
    result=[]
    for i,j,iw,iu,h,w in items:
        h=[dn.exact(x) for x in h];w=[dn.exact(x) for x in w[:n]]
        B=sum(((h[k]+h[(k+1)%n])*(w[(k+1)%n]-w[k]) for k in range(n)),arb(0))
        r=(B-E[i][iw])/E[j][iu];eps=(r-1)/(r+1)
        result.append(dict(dual=i,primal=j,ratio=str(r),epsilon_lower=float(np.nextafter(float(eps.lower()),-np.inf))))
    return dict(areas=[str(x) for x in area],energy=result)
def main(src,out):
    start=time.perf_counter();ctx.prec=144;z=[np.load(src/f'joint-physical-invariant-corrected-cap-{j}.npz') for j in range(2)]
    oldz=[np.load(src/f'whole-cap-free-domain-material-and-world-{j}.npz') for j in range(2)]
    X=[q['world'] for q in z];T=[q['tri'] for q in z];G=[q['gradient'] for q in z];fix=[q['fixed'] for q in z];l=z[0]['l'];k=len(l)
    hard=[np.load(src/f'full-retained-annulus-{j}.npz')['W'][0] for j in range(2)];P=np.load(src/'all-positive-area-whole-disk-overlaps.npz')['pairs']
    mark=np.load(src/'physical-disk-stress-and-energy-0.npz')['outer_values'];seed=[v.copy() for v in X];log=[]
    initialgeom=old.cap.audit(X,T,G,P,hard)['geom']
    for it in range(32):
        v,ob,rate,ar,model=old.run_model(X,T,G,P,fix,hard,mark)
        sv=max(relative_rate(x,t,d) for x,t,d in zip(X,T,v));scale=min(1.,.45/max(sv,1e-10));new=False;arr=[]
        for h in [1.,.55,.30,.15,.075,.0375,.01875]:
            alpha=h*scale;Y=[x+alpha*d for x,d in zip(X,v)];state=cap.audit(Y,T,G,P,hard);r,a,_,_=old.physical(Y,T,mark);geo=state['geom']
            arr.append(dict(alpha=alpha,ratio=r,areas=a,peak=state['peak'],geometry=geo))
            ok=geo[0]['diameter']<=max(10.,ob['geom'][0]['diameter'])+1e-8 and state['peak']<ob['peak']+.0006
            ok&=abs(np.log(a[0]/a[1]))<=abs(np.log(ar[0]/ar[1]))+.0008
            ok&=all(n['ball']<=min(max(.001,o['ball'])+.0015,s0['ball']+.003) and
                    n['hinge_peak']<=min(max(1.,o['hinge_peak'])*1.025+.008,max(1.,s0['hinge_peak'])*1.08+.02)
                    for s0,o,n in zip(initialgeom,ob['geom'],geo))
            if ok and max(r)<max(rate)-1e-6:X=Y;new=True;break
        log.append(dict(proposal=model,entry_ratios=rate,actual=arr,accepted=new,rate_bound=sv))
        if it%4==0 or not new:
            np.savez_compressed(out/'physical-cap-endpoint-latest.npz',initial=X[0],terminal=X[1],steps=it+1)
        if not new:break
    far=cap.audit(X,T,G,P,hard);end=[dn.solve_disk(x,t,mark) for x,t in zip(X,T)]
    # The actual middle state has its own complete fillet, interior disk and 0.025 true fixed open collar.
    mid,mt,mhard=midbody(.51,l);ma,ms,mg=atlas.chart(mid,mt,l,1.0)
    top=[(None,npz['tri'][2*k:]-k,npz['parameter_after_true_collar'],0) for npz in oldz]
    for j in range(2):
        q=top[j];t=q[1][0];uv=q[2][t];sg=1 if cap.p.orient(*uv.astype(object))>0 else -1;top[j]=(None,q[1],q[2],sg)
    midgrad=np.concatenate((G[0][:2*k],mg));midF=dn.solve_disk(mid,mt,mark)
    coarse=[];over=[]
    for j in range(2):
        orig=int(oldz[j]['integer_scale']);scale=max(orig,ms);q=top[j]
        A=(ma[0],ma[1],ma[2]*(scale//ms),ma[3]);B=(q[0],q[1],q[2]*(scale//orig),q[3]);assert np.array_equal(A[2][:k],B[2][:k])
        pair=np.vstack((np.column_stack((np.arange(2*k),np.arange(2*k))),cap.overlaps(B,A)+2*k))
        F=cap.frames([X[j],mid],[T[j],mt],[G[j],midgrad],pair);L=np.linalg.cholesky(sum(cap.p.fundamental(u) for u in F)/2)
        Q=[np.linalg.solve(L,u) for u in F];d=(cap.p.fundamental(Q[1])-cap.p.fundamental(Q[0]))/2
        err=np.max(abs(np.linalg.eigvalsh(d)),axis=1);coarse.append(dict(physical_state=j,overlaps=len(pair),max=float(err.max()),p95=float(np.quantile(err,.95)),mean=float(err.mean())))
        over.append(pair)
    allX=[X[0],mid,X[1]];allT=[T[0],mt,T[1]];allF=[end[0],midF,end[1]]
    exact=signed_table(allX,allT,mark,allF)
    for j,(x,tr,d,mgr) in enumerate(zip(allX,allT,allF,[G[0],midgrad,G[1]])):
        np.savez_compressed(out/f'three-physical-caps-{j}.npz',world=x,faces=tr,U=d[0],L=d[1],potential=d[2],stream=d[3],gradient=mgr,l=l,trace=mark)
    np.savez_compressed(out/'two-true-middle-material-overlays.npz',initial=over[0],terminal=over[1],mid_parameter=ma[2],scale=ms)
    rec=dict(endpoint_updates=sum(x['accepted'] for x in log),endpoint=far,middle_shape=cap.geometry(mid,mt,mhard),
             middle_pair_spectra=coarse,three_disks=exact,seconds=time.perf_counter()-start)
    (out/'physical-shape-line-searches.json').write_text(json.dumps(log)+'\n')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('TRUE_THREE_CAP',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
