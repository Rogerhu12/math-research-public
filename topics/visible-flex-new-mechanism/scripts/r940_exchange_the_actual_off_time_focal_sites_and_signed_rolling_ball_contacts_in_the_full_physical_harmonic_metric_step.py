"""Carry off-grid times, focal sites, both directed point balls and opposite normal balls into the physical joint step."""
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix,diags,vstack,eye
import osqp
import joint_asym as J
from signed import weightval,direction
from sections import signed_witness,local
import support as S
T=2*np.pi
def hats(t):return np.maximum(0,1-6*abs(t-np.arange(7)/6))
def coords(n,m,off):
    u,x=np.broadcast_arrays(*S.grid(n,m,off));return np.stack([u.ravel(),x.ravel()],-1)
def norms(w):
    cr=np.cross(w[...,1,:],w[...,2,:]);return cr/np.linalg.norm(cr,axis=-1)[...,None]
def pair_values(X,N,r,I,Jt,k):
    d=X[I]-X[Jt];dd=np.maximum(np.einsum('ij,ij->i',d,d),1e-14)
    nn=np.where(k[:,None]==2,N[I]+N[Jt],np.where(k[:,None]==1,N[I],-N[I]))
    v=d+r*nn;baseline=np.where(k==2,4*r*r,r*r)
    return (np.einsum('ij,ij->i',v,v)-baseline)/dd
class Geometry:
    def __init__(self,m,t,raw,r,x):
        self.t=t;self.raw=raw;self.src=m.source(t);self.z=m.z(t);self.center=m.c(t);self.tar=m.target;self.r=r;self.x=x
        b,a=self.body(raw);self.w=b.six(*x.T,self.z,a);W=self.w;X=W[:,0,:];N=norms(W);self.D,self.diam=J.diameter(X)
        self.k=local(W)[2].ravel();self.areaerr=abs(b.support(self.z,125,93)(a)-m.target)
        tr=cKDTree(X);NQ=cKDTree(X-r*N)
        A=[];B=[];K=[];dist=[]
        for k,tree,cen,rq in ((0,tr,X-r*N,r),(1,tr,X+r*N,r),(2,NQ,X+r*N,2*r)):
            ds,idx=tree.query(cen,k=8);ii=np.repeat(np.arange(len(X)),idx.shape[1]);jj=idx.ravel();valid=ii!=jj
            ii=ii[valid];jj=jj[valid];dk=np.full(len(ii),k);score=pair_values(X,N,r,ii,jj,dk);w=np.argsort(score)[:14]
            A.extend(ii[w]);B.extend(jj[w]);K.extend(dk[w]);dist.append(ds.min()-rq)
        self.I=np.array(A);self.J=np.array(B);self.kind=np.array(K);self.values=pair_values(X,N,r,self.I,self.J,self.kind);self.ball=min(dist)
        self.which=np.argsort(self.k)[-20:]
    def body(self,q):
        b=J.asym.Asymmetric(self.src.build(self.center+(q*J.steps)[:12]),(q*J.steps)[12:20]);return b,b.solve(self.z,self.tar)
    def rows(self):
        ids,inv=np.unique(np.r_[self.which,self.I,self.J,self.diam],return_inverse=True);n=len(self.which);q=len(self.I)
        ii,jj,k0=inv[n:n+q],inv[n+q:n+2*q],inv[-2:]
        def val(v):
            b,a=self.body(v);W=b.six(*self.x[ids].T,self.z,a);X=W[:,0,:];N=norms(W)
            return np.r_[self.r*local(W)[2].ravel()[inv[:n]],pair_values(X,N,self.r,ii,jj,self.kind),np.linalg.norm(X[k0[0]]-X[k0[1]])]
        base=val(self.raw);d=np.zeros((len(base),22));eps=1e-4
        for j in range(20):
            v=np.eye(22)[j]
            d[:,j]=(val(self.raw+eps*v)-val(self.raw-eps*v))/(2*eps)
        return base,d,n
def metrics(m,C,times,work,ys):
    return [J.State(m,t,C(t),*work,ys,25,33) for t in times]
def extend(d,p,i):return (hats(i)[:,None]*d[None,:]).ravel()
def sample_geo(m,C,ts,x,r):
    return [Geometry(m,t,C(t),r,x) for t in ts]
def inspect(st,g):
    z=J.report(st)
    z.update(D0=g[0].D,D1=g[-1].D,focal=max(max(v.k)*v.r for v in g),ball=min(v.ball for v in g),distinct_ball=min(v.values.min() for v in g),area=max(v.areaerr for v in g),critical_t=float(max(g,key=lambda a:max(a.k)).t),critical_pair_t=float(min(g,key=lambda a:a.values.min()).t),diameter_change=abs(g[0].D-g[-1].D)/2)
    # J.report uses the phase's coarser geometry. Price the same signed witnesses with the held initial diameter.
    z['marked']=[signed_witness(st[0].X,st[-1].X,k)['lower']/g[0].D for k in (1,-1)]
    return z
def propose(st,gs,lim,sgn,baseline,ridge,trust):
    ns=len(st);nc=7*22;rows=[];ub=[];basis=np.eye(22);blocks=[]
    def put(row,b,t=0):rows.append(np.r_[row,t]);ub.append(float(b))
    for o in st:
        cols=[o.column(v) for v in basis];blocks.append(tuple(np.stack(col,axis=-1) for col in zip(*cols)))
    for i,(g,dd) in enumerate(zip(st,blocks)):
        for j,h in enumerate(st[:i]):
            l,pa,pb=direction(g.G,h.G)
            for k in np.argsort(l)[-22:]:
                put(extend(pa[k]@dd[0][k],None,g.t)+extend(pb[k]@blocks[j][0][k],None,h.t),-l[k],-1)
            for n in range(2):
                val=g.inv[n]-h.inv[n];der=extend(dd[4][n],None,g.t)-extend(blocks[j][4][n],None,h.t)
                for s in (-1,1):put(s*der,max(abs(val)+.00035,baseline[n]+.00035)-s*val)
    # The incoming centers are the actual argmin pairs from each part of the time interval.
    pool={0,len(gs)-1}
    for js in np.array_split(np.arange(len(gs)),8):
        pool.add(max(js,key=lambda j:max(gs[j].k)))
        pool.add(min(js,key=lambda j:gs[j].values.min()))
    dD={}
    for j in sorted(pool):
        g=gs[j];base,d,n=g.rows()
        for v,row in zip(base[:n],d[:n]):put(extend(row,None,g.t),.9980-v)
        for v,row in zip(base[n:-1],d[n:-1]):put(-extend(row,None,g.t),v-.0005)
        if j in (0,len(gs)-1):dD[j]=extend(d[-1],None,g.t)
    jend=len(gs)-1;put(dD[0],lim-gs[0].D)
    put(-sgn*(dD[jend]-dD[0]),sgn*(gs[-1].D-gs[0].D)-.074)
    for sg in (-1,1):
        x=st[0].X;y=st[-1].X;w=signed_witness(x,y,sg);val=weightval(x,y,w);D=0
        for i in [0,ns-1]:
            p=blocks[i][1];lo=[]
            for a in np.moveaxis(p,-1,0):
                eps=.0001
                z=((weightval(x+eps*a,y,w)-weightval(x-eps*a,y,w)) if i==0 else (weightval(x,y+eps*a,w)-weightval(x,y-eps*a,w)))/(2*eps)
                lo.append(z)
            D+=extend(np.array(lo),None,st[i].t)
        put(.305*dD[0]-D,val-.305*gs[0].D)
    A=csr_matrix(rows);M=vstack([A,eye(nc+1)],format='csc');low=np.r_[np.full(len(ub),-np.inf),np.full(nc,-trust),0.];high=np.r_[ub,np.full(nc,trust),np.inf]
    solver=osqp.OSQP();solver.setup(P=diags(np.r_[np.full(nc,ridge),1e-8],format='csc'),q=np.r_[np.zeros(nc),1.],A=M,l=low,u=high,verbose=False,eps_abs=2e-6,eps_rel=2e-6,max_iter=35000,polishing=True)
    sol=solver.solve()
    if sol.x is None or not sol.info.status.lower().startswith('solved'):return None,dict(status=sol.info.status,rows=len(ub))
    return sol.x[:-1].reshape(7,22),dict(rows=len(ub),status=sol.info.status,epigraph=sol.x[-1],geometry_times=[gs[j].t for j in sorted(pool)],norm=float(np.linalg.norm(sol.x[:-1])))
def main():
    prior=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    reg=json.loads((prior/'complete-harmonic-metric-physical-shapes-and-witnesses.json').read_text())
    ax=json.loads((prior/'released-spatial-axes-and-both-true-periods.json').read_text())
    model=J.Model(ax);old=np.array(reg['coeff']);new=np.zeros((7,22));ts=np.linspace(0,1,65);gm=coords(65,77,.327);work=(37,43);y=J.samples(19,25,.23);ht=np.linspace(0,1,17)
    rd=reg['final_independent']['D0']*1.0018/10
    def C(t):return J.weights(t)@old+hats(t)@new
    # Register the omitted colliding time on the saved candidate before changing any physical direction.
    gs=sample_geo(model,C,ts,gm,rd);print('immutable prior finer physical and actual contacts',max(max(a.k)*rd for a in gs),min(a.ball for a in gs),min(a.values.min() for a in gs),flush=True)
    startold=old.copy();bracket=[]
    for fac in (1.,.82,.65,.45,.25,0.):
        old[:,:20]=fac*startold[:,:20]
        startD=Geometry(model,0.,C(0.),rd,gm).D
        current_r=max(rd,startD*1.0003/10)
        if fac!=1 or current_r!=rd:gs=sample_geo(model,C,ts,gm,current_r)
        rd=current_r
        st=metrics(model,C,ht,work,y);r=inspect(st,gs);bracket.append([fac,r])
        print('restored actual joint physical point',fac,r,flush=True)
        if r['focal']<=.996 and r['distinct_ball']>0 and min(r['marked'])>.302:break
    else:raise RuntimeError('no actual feasible jointly marked starting state in explicit restoration segment')
    lim=max(gs[0].D,10*rd)*1.00015;rd=lim/10;gs=sample_geo(model,C,ts,gm,rd)
    mesh=J.samples(27,33,.37);sgn=np.sign(gs[-1].D-gs[0].D);independent=metrics(model,C,ht,(49,59),mesh)
    val=inspect(independent,gs);rep=dict(radius=rd,limit=lim,restoration=bracket,base=old.tolist(),initial=val,knots=new.tolist(),accepted=[])
    save=lambda:(out/'late-contact-corrected-full-common-torus-metric.json').write_text(json.dumps(rep,indent=1))
    save()
    for it in range(6):
        # Keep the physical phases with the largest actual two-time tensor discrepancy in addition to all knots.
        idx=set(range(0,len(ht),2))|{0,len(ht)-1}
        vals=sorted(((float(direction(g.G,h.G)[0].max()),i,j) for i,g in enumerate(st) for j,h in enumerate(st[:i])),reverse=True)
        for sc,i,j in vals[:3]:idx.update((i,j))
        wr=[st[i] for i in sorted(idx)]
        d,diag=propose(wr,gs,lim,sgn,np.array(val['period']),.013,.32)
        print('all recovered physical pairs and epigraph',it,diag,flush=True)
        if d is None:break
        cur=new.copy();accepted=False
        for f in (1.,.5,.25,.125,.0625):
            new[:]=cur+f*d
            cand=sample_geo(model,C,ts,gm,rd)
            if max(max(z.k)*rd for z in cand)>.999 or min(z.values.min() for z in cand)<0 or cand[0].D>lim:continue
            if sgn*(cand[-1].D-cand[0].D)<.073:continue
            ss=metrics(model,C,ht,work,y);kk=inspect(ss,cand)
            if min(kk['marked'])<.302:continue
            ind=metrics(model,C,ht,(49,59),mesh);fine=inspect(ind,cand)
            if min(fine['marked'])<.302 or fine['log']>=val['log']-1e-6:continue
            st,gs,val=ss,cand,fine;rep['accepted'].append(dict(factor=f,held=val,model=diag));rep['knots']=new.tolist();save();accepted=True;print('true repaired accepted field',f,val,flush=True);break
        if not accepted:new[:]=cur;break
    # The last grid is a further independent test; a failure remains in the result.
    gg=sample_geo(model,C,np.linspace(0,1,129),coords(89,103,.213),rd)
    sf=metrics(model,C,np.linspace(0,1,33),(55,67),J.samples(31,37,.35))
    rep['finer_independent']=inspect(sf,gg);rep['worst_real_contacts']=dict(t=min(gg,key=lambda x:x.values.min()).t,k_t=max(gg,key=lambda x:x.k.max()).t);save()
    print('independent 129-time geometry and 33-time inverse common metric',rep['finer_independent'],flush=True)
    for i in (0,len(sf)-1):
        obj=sf[i];np.savez_compressed(out/f'actual-canonical-physical-torus-{i}.npz',W=obj.wg,canonical_x=obj.X,canonical_g=obj.G,y=obj.y,correction=obj.V)
if __name__=='__main__':main()
