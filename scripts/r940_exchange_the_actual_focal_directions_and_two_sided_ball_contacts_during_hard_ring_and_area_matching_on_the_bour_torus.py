"""Exchange physical focal and rolling-ball constraints before changing either endpoint or the full marked harmonic response."""
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist
from scipy.spatial import ConvexHull
import balanced as b
import scalar_graph as g
import harm_world as h
from sections import local
TAU=2*np.pi
R=.26714
CAP=10*R
ANG=np.arange(65)*TAU/65
LAT=np.arange(79)*TAU/79
def serialize(item):
    if isinstance(item,np.ndarray):return item.tolist()
    if isinstance(item,np.generic):return item.item()
    raise TypeError(type(item).__name__)

def save(out,doc):
    data=json.dumps(doc,default=serialize,indent=1)
    tmp=out/'pending-response.json'
    tmp.write_text(data)
    tmp.replace(out/'constraint-exchange-and-true-world.json')

def six(model,u,q):
    a,v=np.meshgrid(u,q,indexing='ij')
    return g.field(model,a,v,8e-5,.62,False)[0]

def sectors(z,nsec):
    for a in np.array_split(np.arange(z.shape[0]),nsec):
        for bq in np.array_split(np.arange(z.shape[1]),nsec):
            block=z[np.ix_(a,bq)]
            i,j=np.unravel_index(block.argmax(),block.shape)
            yield int(a[i]),int(bq[j])

def focals(W,ell,stations):
    data=W[stations[:,0],stations[:,1]]
    B=ell[stations[:,0],stations[:,1]]
    T=data[:,1:3];G=T@T.transpose(0,2,1)
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=(data[:,3:]@N[:,:,None]).squeeze(-1)[:,[0,1,1,2]].reshape(-1,2,2)
    ev,A=np.linalg.eigh(G);H=(A/np.sqrt(ev)[:,None,:])@A.transpose(0,2,1)
    k,U=np.linalg.eigh(H@II@H);dirs=H@U;i=np.arange(len(stations))
    rows=[];vals=[]
    for side in (0,1):
        t=dirs[:,:,side];kk=k[:,side];sign=np.where(kk>=0,1.,-1.)
        d2=np.column_stack((t[:,0]**2,2*t[:,0]*t[:,1],t[:,1]**2))
        Z=np.einsum('nm,nmk->nk',d2,data[:,3:])
        fac=np.linalg.solve(G,(T@Z[:,:,None]))[:,:,0]
        second=np.einsum('nm,nmb->nb',d2,B[:,3:])-np.einsum('nm,nmb->nb',fac,B[:,1:3])
        first=np.einsum('nm,nmb->nb',t,B[:,1:3])
        tangent=np.einsum('nm,nmk->nk',t,T)
        mat=R*sign[:,None,None]*second[:,:,None]*N[:,None,:]-2*R*abs(kk)[:,None,None]*first[:,:,None]*tangent[:,None,:]
        use=(R*abs(kk)>.55)&(np.max(abs(mat),axis=(1,2))>1e-15)
        if use.any():
            rows.extend(mat[use].reshape(-1,B.shape[-1]*3));vals.extend((R*abs(kk))[use])
    return np.asarray(rows).reshape(-1,B.shape[-1]*3),np.asarray(vals)

def hit_row(W,ell,ij,sg,force):
    i,j=np.unravel_index(ij,W.shape[:2]);T=W[i,j,1:3];L=ell[i,j]
    N=np.cross(*T);N/=np.linalg.norm(N)
    a=np.linalg.solve(T@T.T,T@force)
    return (L[0,:,None]*force-sg*R*(a@L[1:3])[:,None]*N).ravel()
def balls(W,collect=False):
    T=W[:,:,1:3];N=np.cross(T[:,:,0],T[:,:,1]);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    X=W[:,:,0].reshape(-1,3);N=N.reshape(-1,3);P=X+R*N;M=X-R*N
    T0=cKDTree(X);TP=cKDTree(P);vals=[];hits=[]
    for A,B,T,sg,st,req in [(P,X,T0,1,0,R),(M,X,T0,-1,0,R),(M,P,TP,-1,1,2*R)]:
        d,j=T.query(A,workers=2);v=d-req;vals.append(float(v.min()))
        if collect:
            vi=v.reshape(W.shape[:2])
            ids=[np.ravel_multi_index(ij,vi.shape) for ij in sectors(-vi,7)]
            for i in ids:
                k=int(j[i])
                if i!=k and v[i]<-1e-11 and d[i]>1e-12:
                    hits.append((i,k,sg,st,(B[k]-A[i])/d[i],float(v[i])))
    return vals,hits

def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    z=json.loads((root/'all-balanced-physical-graphs.json').read_text())['z']
    fs=sorted(root.glob('scalar-normal-complete-order-256-phase-*.npz'))
    assert len(fs)==7
    with np.load(fs[0]) as f:
        u=f['u'];q=f['q']
    models=[];fine=[];low=[]
    for name in fs:
        with np.load(name) as f:
            mdl=b.build(z,float(f['v']),6144)
            W=six(mdl,u,q)
            assert np.max(abs(W[:,:,:3]-f['physical_W'][:,:,:3]))<3e-6
            models.append(mdl);fine.append(W);low.append(six(mdl,ANG,LAT))
    L=h.basis(ANG,LAT);ell=h.basis(u,q);c=np.zeros((7,L.shape[-1],3))
    ref=h.poisson_features(low[0],L,False)['area']
    work=lambda data,features,cc:[h.world(W,features,a) for W,a in zip(data,cc)]
    history=[];doc=dict(radius=R,cap=CAP,t0_displacement_bound=48*(35/128)**2*np.sqrt(3)*.0001,strict_initial_diameter_before=2.6701439,history=history)
    baseH=[h.poisson_features(W,L,False,ref) for W in low]
    doc['before']=h.compare_shapes(baseH)
    doc['registered_before']=h.get_report(low,c,L,baseH)
    save(out,doc)
    print('new full fine two periods, marked ring, mass and canonical metric',doc['before']['period_area_spread'],doc['before']['hard_rim_rms'],doc['before']['mass_rms'],doc['registered_before'],flush=True)
    for turn in range(4):
        F=[h.poisson_features(W,L,True,ref) for W in work(low,L,c)]
        w=h.weights(F[0]['names']);prev=h.defect(np.stack([f['values'] for f in F]),w)
        if turn==0:
            dr=np.random.default_rng(79065).normal(size=c[0].shape)
            dr/=np.linalg.norm(dr);step=1e-5
            vv=[h.poisson_features(h.world(low[0],L,t*step*dr),L,False,ref)['values'] for t in (-1,1)]
            err=np.max(abs((vv[1]-vv[0])/(2*step)-F[0]['jac']@dr.ravel()))
            print('new full fine physical derivative',err,flush=True)
            if err>1e-6:raise ValueError('full derivative')
        cur=work(fine,ell,c);rows=[];di=h.direct_diameter_row(cur[0],ell)
        for k,W in enumerate(cur):
            score=local(W)[2]
            ii=np.array(list(sectors(score,14)))
            a,v=focals(W,ell,ii)
            # Add every absolute initial coefficient as two inequalities inside the cone.
            if k==0:
                ident=np.eye(c[0].size)
                a=np.vstack([a,ident,-ident])
                v=np.r_[v,.99998-.0001+c[0].ravel(),.99998-.0001-c[0].ravel()]
            rows.append([a,v])
        found=False;rec=dict(outer=turn,old=prev,trials=[]);history.append(rec)
        for exchange in range(8):
            delta,slack,status=h.QP(F,rows,di,CAP,step=.00045)
            if not np.isfinite(delta).all():break
            proposals=[1.] if exchange<5 else [1.,.5,.25,.125,.0625,.03125]
            additions=[[] for _ in cur]
            for factor in proposals:
                step=factor*delta;ct=c+step
                ct[0]=np.clip(ct[0],-.0001,.0001);step=ct-c
                test=work(fine,ell,ct);peak=[];loc=[]
                for W in test:
                    k=local(W)[2]*R
                    peak.append(float(k.max()));loc.append(k)
                note=dict(exchange=exchange,fraction=factor,max_focal=max(peak),slack=slack,status=status)
                rec['trials'].append(note)
                if max(peak)>1.-8e-8:
                    for k,sco in enumerate(loc):
                        if sco.max()<.99996:continue
                        ix=np.asarray([ij for ij in sectors(sco,13) if sco[ij]>.99990])
                        if len(ix):
                            a,v=focals(test[k],ell,ix)
                            additions[k].append((a,v-a@step[k].ravel()))
                    continue
                ball=[];hit=[]
                for W in test:
                    val,pairs=balls(W,True);ball.append(val);hit.append(pairs)
                note['balls']=ball
                if min(map(min,ball))<-2e-10:
                    for k,pp in enumerate(hit):
                        aa=[];vv=[]
                        for i,j,sg,st,n,clear in pp:
                            row=hit_row(test[k],ell,i,sg,n)-hit_row(test[k],ell,j,st,n)
                            aa.append(row);vv.append(.99998-clear-row@step[k].ravel())
                        if aa:additions[k].append((np.asarray(aa),np.asarray(vv)))
                    continue
                ptest=[h.poisson_features(W,L,False,ref) for W in work(low,L,ct)]
                value=h.defect(np.stack([f['values'] for f in ptest]),w)
                note['actual']=value
                if value<prev*(1-1e-8):
                    found=True;c=ct;rec.update(new=value,accepted=factor,stats=h.compare_shapes(ptest),registered=h.get_report(low,c,L,ptest));break
            if found:break
            qty=sum(sum(len(v) for _,v in terms) for terms in additions)
            print('real world constraint exchange',turn,exchange,rec['trials'][-1] if rec['trials'] else {},qty,flush=True)
            if not qty:break
            for k,terms in enumerate(additions):
                if terms:
                    rows[k]=[np.vstack([rows[k][0]]+[a for a,v in terms]),np.r_[tuple([rows[k][1]]+[v for a,v in terms])]]
        doc['controls']=c.tolist();save(out,doc)
        print('actual constrained harmonic step',turn,found,prev,rec.get('new'),rec.get('accepted'),flush=True)
        if not found:break
    # Independent full-precision six jets off the inherited latitude and longitude grid.
    ih=(np.arange(273)+.5)*TAU/273
    qh=np.unique(np.r_[(np.arange(229)+.5)*TAU/229-np.pi,np.geomspace(1e-5,.68,33),-np.geomspace(1e-5,.68,33),np.linspace(8e-5,1.6e-4,13),-np.linspace(8e-5,1.6e-4,13)])
    le=h.basis(ih,qh);res=[]
    for k,model in enumerate(models):
        W=h.world(six(model,ih,qh),le,c[k]);kk=local(W)[2];bv,_=balls(W)
        X=W[...,0,:].reshape(-1,3);D=float(pdist(X[ConvexHull(X).vertices]).max())
        res.append(dict(peak=float(kk.max())*R,D=D,balls=bv))
        np.savez_compressed(out/f'new-full-fine-metric-controlled-phase-{k}.npz',u=ih,q=qh,W=W.astype(np.float32),controls=c[k])
        doc['independent_held']=res;save(out,doc)
        print('new off-grid six jets',k,res[-1],flush=True)
if __name__=='__main__':main()
