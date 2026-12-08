"""Simultaneously move the registered world, material map and target against all time-pair tensor lower bounds and the full target strain."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import vstack,csr_matrix
import geometry as E
import joint_all as old
import physical_periods as phys
import log_gn as gn
import fine_space as fine
import restored_cluster as rc

def pair_state(batch,gradients=False):
    G=np.stack([m.G for m in batch.st]);det=np.linalg.det(G);inv=np.linalg.inv(G)
    nt,nn=G.shape[:2];maximum=np.zeros(nn);choice=np.zeros((nn,3),int)
    pairs=[]
    for i in range(nt):
        for j in range(i):
            tr=np.einsum('pij,pij->p',inv[j],G[i]);d=det[i]/det[j]
            hi=(tr+np.sqrt(np.maximum(0,tr*tr-4*d)))/2;lo=d/hi
            lr=np.log(hi);ll=-np.log(lo)
            k=(lr>=ll).astype(int);v=.5*np.maximum(lr,ll)
            mask=v>maximum;maximum[mask]=v[mask]
            choice[mask,0]=i;choice[mask,1]=j;choice[mask,2]=k[mask]
            p=int(v.argmax());pairs.append((v[p],p,i,j,int(k[p])))
    if not gradients:return float(max(maximum))
    local=np.argsort(maximum)[-90:]
    unique={(int(p),*map(int,choice[p])) for p in local}
    for _,p,i,j,k in sorted(pairs,reverse=True)[:65]:unique.add((p,i,j,k))
    rows=[];prices=[];first=None
    for p,i,j,k in sorted(unique):
        lower=G[j,p];Q=np.linalg.inv(np.linalg.cholesky(lower))
        r,V=np.linalg.eigh(Q@G[i,p]@Q.T);d=Q.T@V[:,k]
        a=old.ext(batch.t[i],batch.st[i].metric_row(p,d)/(d@G[i,p]@d))
        b=old.ext(batch.t[j],batch.st[j].metric_row(p,d)/(d@G[j,p]@d))
        sign=1 if k else -1
        v=.5*sign*np.log(r[k]);row=.5*sign*(a-b)
        rows.append(row);prices.append(v)
        if first is None or v>first[0]:first=(v,p,i,j,k,row)
    return float(max(maximum)),np.stack(rows),np.array(prices),first

def direction_test(B,C,rec):
    price,p,i,j,k,row=rec
    direction=np.random.default_rng(621).normal(size=E.NTOTAL);direction[E.NW:E.K]=0
    direction/=np.linalg.norm(direction);c=direction[:E.NK*E.K].reshape(E.NK,E.K);tests=[]
    for eps in (1e-5,2e-6):
        vals=[]
        for sign in (-1,1):
            g=[E.Registered(B.w,B.t[m],E.hats(B.t[m])@(C+sign*eps*c),B.mat).G[p] for m in (i,j)]
            Q=np.linalg.inv(np.linalg.cholesky(g[1]))
            eig=np.linalg.eigvalsh(Q@g[0]@Q.T)
            vals.append(.5*(1 if k else -1)*np.log(eig[k]))
        tests.append(float(abs((vals[1]-vals[0])/(2*eps)-row@direction)))
    return tests

def main():
    E.NU,E.NV,E.NK=16,20,13;E.NCTRL=320;E.NW,E.NR=960,640;E.K=1600;E.NTOTAL=21760;E.Raw=phys.BudgetRaw
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    y=np.load(src/'whole-spectral-restored-world-material-and-target.npz');C=y['controls'].copy();h=y['common_controls'].copy()
    world=E.World(src);W=rc.Waves(world)
    ts=np.linspace(0,1,13);hs=np.linspace(0,1,25)
    a=(E.grid(23,29,.221),E.grid(61,71,.217),E.grid(35,41,.191))
    b=(E.grid(33,41,.313),E.grid(83,91,.291),E.grid(47,55,.273))
    def work(C,h):return phys.BudgetBatch(world,C,h,ts,*a,True)
    def held(C,h):return phys.BudgetBatch(world,C,h,hs,*b)
    B=work(C,h);H=held(C,h);V,R=W.state(C,True)
    price,_,_,record=pair_state(H,True);tests=direction_test(H,C,record)
    if min(tests)>3e-6:raise ArithmeticError('actual pair envelope derivative '+str(tests))
    report=dict(initial=H.info,initial_half_pair_log=price,actual_pair_fd=tests,states=[],attempts=[]);trust=.016
    def save():
        (out/'free-pair-and-fixed-target-physical-continuation.json').write_text(json.dumps(report,indent=1))
        np.savez_compressed(out/'whole-pair-coupled-world-material-and-target.npz',controls=C,common_controls=h)
    def objective(B,H,J):
        A,u,M,w=fine.exchange(B,H,J)
        sr,sb=rc.spectral_rows(V,R,W.times,.92*np.ptp(V,axis=0))
        pp,L,p,_=pair_state(H,True)
        # Equal present maxima price both different tensor constraints in the same epigraph.
        scale=H.info['log']/pp
        return np.vstack((A,sr)),np.r_[u,sb],vstack((M,csr_matrix(L*scale)),format='csr'),np.r_[w,p*scale]
    gn.objective_rows=objective
    save()
    for it in range(6):
        d,e,meta=gn.direction(B,H,C,h,trust,False);trials=[];accepted=False
        if d is not None:
            for alpha in (.375,.25,.125,.0625,.03125,.015625):
                q=C+alpha*d;k=h+alpha*e;series=[]
                for repair in range(3 if alpha>=.125 else 1):
                    Z=held(q,k);y=Z.info;pair=pair_state(Z)
                    ok=(E.chart_bound(q)<.65 and E.target_bound(k)>.38 and y['focal']<.99960 and y['ball']>=-1e-8 and min(y['macro_cap'])>.301 and y['D1']-Z.cap>.077 and np.all(Z.band<=np.maximum(H.band,.00023)+.000003) and y['log']<H.info['log']-1e-6 and y['rms']<H.info['rms']-1e-6 and pair<price-1e-6)
                    v=None
                    if ok:v,_=W.state(q,False);ok=np.all(np.ptp(v,axis=0)<np.ptp(V,axis=0)-1e-8)
                    item=dict(log=y['log'],half_pair=pair,focal=y['focal'],ball=y['ball'],macro=y['macro_cap'],ok=bool(ok))
                    series.append(item)
                    if ok:
                        C,h,H,price=q,k,Z,pair;V,R=W.state(C,True);B=work(C,h)
                        report['states'].append(dict(iteration=it,step=alpha,restores=repair,world=y,half_pair_log=price,clusters=np.ptp(V,axis=0).tolist()))
                        print('accepted free-pair and fixed-target whole physical step',it,alpha,repair,price,y['log'],y['focal'],flush=True);accepted=True;break
                    if repair<2 and alpha>=.125:
                        fine.remember(H,Z);q,k,rec=rc.restore(Z,H,q,k,W,V);item['restoration']=rec
                trials.append([alpha,series])
                if accepted:break
        report['attempts'].append(dict(meta=meta,trials=trials));save()
        if not accepted:trust*=.58
    g=phys.BudgetBatch(world,C,h,np.linspace(0,1,65),E.grid(47,53,.324),E.grid(103,113,.273),E.grid(61,69,.211))
    report['independent']=g.info;report['independent_half_pair_log']=pair_state(g)
    import center
    data=np.stack([x.G for x in g.st],axis=1);ub=lb=0.
    for j in range(0,len(data),75):
        _,v=center.solve(data[j:j+75],stages=((24.,.012),(96.,.0025),(450.,.0005),(1400.,.00015)))
        ub=max(ub,float(max(v['log_upper'])));lb=max(lb,float(max(v['unrestricted_log_lower'])))
    report['independent_free_center_ordinary']=[float(np.tanh(lb)),float(np.tanh(ub))];save()
    print('independent free-pair and complete material tensor',g.info,report['independent_half_pair_log'],report['independent_free_center_ordinary'],flush=True)
if __name__=='__main__':main()
