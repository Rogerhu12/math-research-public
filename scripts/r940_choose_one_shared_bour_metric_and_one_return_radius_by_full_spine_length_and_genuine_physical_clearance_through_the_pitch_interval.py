"""Choose one metric and one radius for every pitch. Independently price all actual completed surfaces."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.distance import pdist
import free_spine as core
import reduce_initial as old
import physical_area as pa
import scalar_graph as g
from sections import local,log_metric,signed_witness
T=2*np.pi
P=np.array(old.P)
STEP=np.array([.035,.024,.007,.012,.074,.031,.022,.026,.020,.008,.016,.016,.013,.011,.010,.038,.038])
def geometry(p,n,nt):
    ret=core.evaluate(p,n,nt,1,True)
    if ret is None:return None
    z,f=ret
    d0=z['D'][-1];d1=z['D'][0];R=p[9];lengths=np.array(z['raw_centerline_lengths'])
    reach=np.array(z['reach_gamma']);hr=np.array(z['hard_focal_radius'])
    mark=np.array(f['marks']);mat=max(np.max(abs(pdist(mark[0])-pdist(mark[-1])))/2/d0,z['raw_rms_ratio']*z['D0']/d0)
    a=np.log(lengths);a-=a.mean()
    rows=np.r_[R/d0-.10015,(reach-R)/d0-.10015,hr/d0-.1003,mat-.304,(d1-d0)/(2*d0)-.043]
    return dict(z=z,f=f,a=a,g=rows,p=p.tolist(),reach=min(rows[:nt+1])+.10015,macro=mat,D=d0,shape=(d1-d0)/(2*d0))
def stats(x):
    return {k:(x[k].tolist() if isinstance(x[k],np.ndarray) else x[k]) for k in ('a','g','p','reach','macro','D','shape')}
def improve(p,n,nt,iters,out,result):
    bases=[]
    for epoch in range(iters):
        st=geometry(p,n,nt)
        if st is None:raise ValueError('initial regularity')
        a,g0=st['a'],st['g']
        ja=[];jg=[]
        eps=.0007
        for j in range(len(p)):
            h=np.zeros_like(p);h[j]=eps*STEP[j]
            am=geometry(p-h,n,nt);ap=geometry(p+h,n,nt)
            if am is None or ap is None:raise ValueError('insufficient neighborhood around actual seed')
            ja.append((ap['a']-am['a'])/(2*eps));jg.append((ap['g']-am['g'])/(2*eps))
        A=np.array(ja).T;B=np.array(jg).T
        oldspread=float(np.ptp(a));loss=np.mean(a*a)
        oldgap=min(0.,float(g0.min()))
        best=None
        for size in (.8,.33,.13,.05):
            # Continuous true-geometry trust region; transient slack is allowed in the linear problem only.
            lo=np.maximum(-size,(core.lower-p)/STEP);hi=np.minimum(size,(core.upper-p)/STEP)
            init=np.r_[np.zeros_like(p),max(0.,-g0.min())+.000001]
            def fun(y):
                d=y[:-1];v=a+A@d
                return .5*np.dot(v,v)/len(v)+.0000009*np.dot(d,d)+5*y[-1]+2*y[-1]**2
            def jac(y):
                return np.r_[A.T@(a+A@y[:-1])/len(a)+.0000018*y[:-1],5+4*y[-1]]
            cons=dict(type='ineq',fun=lambda y:g0+B@y[:-1]+y[-1],jac=lambda y:np.c_[B,np.ones(len(g0))])
            sol=minimize(fun,init,jac=jac,method='SLSQP',bounds=list(zip(lo,hi))+[(0,.08)],constraints=[cons],options=dict(ftol=1e-13,maxiter=110))
            if not np.isfinite(sol.x).all():continue
            for fac in (1.,.5,.25,.125,.0625,.03125,.015625):
                pp=p+fac*sol.x[:-1]*STEP
                q=geometry(pp,n,nt)
                if q is None:continue
                ng=min(0.,float(q['g'].min()));nl=np.mean(q['a']**2)
                # Before clearing the preliminary reserve, reduce its actual violation first.
                if oldgap<-.000001:ok=(ng>oldgap+2e-8) or (ng>=oldgap-1e-9 and nl<loss*.99997)
                else:ok=ng>=-.000001 and nl<loss*.999999
                if ok and (best is None or 5*(-ng)+nl<best[0]):best=(5*(-ng)+nl,pp,q,fac)
            if best is not None:break
        rec=dict(epoch=epoch,resolution=[n,nt],before=stats(st))
        if best is not None:
            _,p,q,fac=best;rec.update(after=stats(q),factor=fac)
        result['history'].append(rec);result['selected']=p.tolist()
        (out/'fixed-radius-and-common-hard-shape.json').write_text(json.dumps(result,indent=1))
        print('fixed-radius common-hard physical step',n,epoch,oldspread,oldgap,None if best is None else [np.ptp(q['a']),q['g'].min(),q['macro'],fac],flush=True)
        if best is None:break
    return p
def held(p,out,record):
    ctrl=geometry(p,257,33)
    if ctrl is None:raise RuntimeError('independent geodesic continuation')
    record['independent_raw']=stats(ctrl)
    # Rebuild the finite-width hard-preserving complete graph, without replacing it by a round tube.
    zz=dict(par=p.tolist(),side=1)
    start,end=ctrl['z']['pitches'][::-1]
    vv=np.linspace(start,end,17);rows=[];gs=[];marks=[]
    uq=np.arange(151)*T/151;qs=np.unique(np.r_[(np.arange(181)+.31)*T/181-np.pi,0.,np.geomspace(1e-5,.69,27),-np.geomspace(1e-5,.69,27),np.linspace(8e-5,16e-5,9),-np.linspace(8e-5,16e-5,9)])
    qint,wint=pa.profile_angles(7,39);r=None
    for i,v in enumerate(vv):
        m=pa.build(zz,float(v),p[9],4096)
        W=g.field(m,uq[:,None]+np.zeros((len(uq),len(qs))),qs[None,:]+np.zeros((len(uq),len(qs))),8e-5,.62,False)[0]
        D=old.diameter(W,None,None,None,False)
        if i==0:old.RHO=D/10
        ref,N,k,ar=local(W);bb=old.balls(W)
        uz=np.arange(133)*T/133;u,w=np.meshgrid(uz,qint,indexing='ij');Wa=g.field(m,u,w,8e-5,.62,False)[0]
        density=local(Wa)[3];area=float((density*wint).sum()*T/len(uz))
        # All physical latitude lengths are measured separately, for the meridian calibration window.
        merid=np.sum(np.linalg.norm(Wa[...,2,:],axis=-1)*wint,axis=1)
        uu,qq=np.meshgrid(np.arange(67)*T/67,np.unique(np.r_[np.arange(75)*T/75-np.pi,0.,1e-6,-1e-6]),indexing='ij')
        Fr,j,ers=g.field(m,uu,qq,8e-5,.62,True)
        G=local(Fr)[0];gs.append(G)
        if i in (0,len(vv)-1):marks.append(Fr[...,0,:].reshape(-1,3)[::5])
        rows.append(dict(pitch=float(v),D=D,kR=old.RHO*float(k.max()),balls=bb,area=area,meridian_range=[float(merid.min()),float(merid.max())],hardjets=ers,Jac=j))
        record['actual_held']=rows
        (out/'fixed-radius-and-common-hard-shape.json').write_text(json.dumps(record,indent=1))
        print('new common-hard actual full geometry',i,v,D,rows[-1]['kR'],min(bb),area,rows[-1]['meridian_range'],flush=True)
        if i in (0,len(vv)-1):np.savez_compressed(out/f'whole-new-common-hard-constant-radius-{i}.npz',u=uq,q=qs,W=W.astype(np.float32),pitch=v,parameters=p)
    pro=[signed_witness(*marks,sg) for sg in (1,-1)]
    record.update(marked=min(a['lower'] for a in pro)/rows[0]['D'],unmarked=(rows[-1]['D']-rows[0]['D'])/2,full_log=max(float(log_metric(a,b).max()) for i,a in enumerate(gs) for b in gs[:i]),signed=pro)
    print('new fixed-radius whole scientific result',record['marked'],record['unmarked'],record['full_log'],np.ptp([a['area'] for a in rows]),max(a['kR'] for a in rows),min(min(a['balls']) for a in rows),flush=True)
def main():
    out=Path('world');out.mkdir(exist_ok=True);record=dict(history=[])
    p=improve(P.copy(),80,9,35,out,record);p=improve(p,144,15,20,out,record);held(p,out,record)
    (out/'fixed-radius-and-common-hard-shape.json').write_text(json.dumps(record,indent=1))
if __name__=='__main__':main()
