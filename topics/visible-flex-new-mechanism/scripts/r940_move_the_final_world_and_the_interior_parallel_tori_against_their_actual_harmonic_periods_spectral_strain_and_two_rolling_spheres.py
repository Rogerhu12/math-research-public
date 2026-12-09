"""Move actual Cartesian points, including terminal points, with a single
fixed product metric and a fixed registered material chart. Measure the
Dirichlet periods on the same physical fields as all geometry and Gram tests.
"""
from pathlib import Path
import gc,json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from five_time_anchored_product_charts import Surface,mapped
from positive_product_common_tensor import Goal,mat
from compact_world_parallel_repair import covariant,bump,reps,R
from constant_area_parallel_repair import scalar_jets,frame,material,report
from harm_world import Periods

KNOTS=np.array([0.,1/24,.16,.31,.5,.69,.8541666666666666,1.])
def time_weights(t):
    j=min(len(KNOTS)-2,max(0,np.searchsorted(KNOTS,t,side='right')-1))
    x=(t-KNOTS[j])/(KNOTS[j+1]-KNOTS[j]);x=x*x*(3-2*x)
    h=np.zeros(len(KNOTS));h[j]=1-x;h[j+1]=x
    return h
def raw_world(surface,t,p):
    W=covariant(surface.f,t,p,float(surface.off(t)));B=W.copy()
    for a,(ct,h,o,v,d,k,width) in zip(surface.world,surface.spec):
        h=a*bump(t,ct,h)
        if not h:continue
        ids=np.flatnonzero(np.sum((B[:,0]-o)**2,axis=1)<width**2)
        if len(ids):W[ids]+=h*scalar_jets(B[ids],k,o,v,width)[:,:,None]*d
    if t not in surface.norm:surface.metric(t,surface.quad[:1])
    return np.sqrt(surface.norm[t])*W
def registered(s,t,p,layers):
    z,J=mapped(t,p,layers);W=raw_world(s,t,z);old=W.copy();W[:,1:3]=J.transpose(0,2,1)@old[:,1:3]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        a=J[:,:,i];b=J[:,:,j]
        W[:,3+k]=(a[:,0]*b[:,0])[:,None]*old[:,3]+(a[:,0]*b[:,1]+a[:,1]*b[:,0])[:,None]*old[:,4]+(a[:,1]*b[:,1])[:,None]*old[:,5]
    return W
def enumerate_fields(s,p,layers,tg):
    fs=[];I=np.eye(3)
    for ti,t in enumerate(KNOTS[1:],1):
        W=registered(s,t,p,layers);N,rho,g,k,V=frame(W);T=W[:,1:3]
        vv,ev=np.linalg.eigh(tg@g@tg.transpose(0,2,1));ev=tg.transpose(0,2,1)@ev
        def add(c,v,d,kind,width):
            v=v/np.linalg.norm(v);d=d/np.linalg.norm(d)
            if any(ti==a and w==width and kind==j and np.linalg.norm(o-c)<.11 and abs(v@u)>.85 and abs(d@e)>.85 for a,o,u,e,j,w in fs):return
            fs.append((ti,c.copy(),v,d,kind,width))
        for u in range(3):
            for j in range(3):add(np.zeros(3),I[u],I[j],0,3.5)
        for h,sign in ((0,-1),(1,1)):
            for i in reps(sign*(vv[:,h]-1),p,4):
                v=ev[i,:,h]@T[i];add(W[i,0],v,v,0,.71)
            for i in reps(sign*k[:,h],p,4):
                v=V[i,:,h]@T[i];add(W[i,0],v,N[i],1,.43)
    return fs
class Station:
 def __init__(self,s,t,p,shape,layers,Q,fs):
    self.t=t;self.q=p;self.shape=shape;self.n=int(np.prod(shape));self.Q=Q
    self.W=registered(s,t,p,layers);self.count=len(fs);self.ids=[];self.dirs=[];basis=[]
    x=self.W[:,0];weights=time_weights(t)
    for i,(j,c,v,d,k,w) in enumerate(fs):
        h=weights[j]
        if not h:continue
        ids=np.flatnonzero(np.sum((x-c)**2,axis=1)<w*w)
        if not len(ids):continue
        b=np.zeros((len(x),6));b[ids]=h*scalar_jets(self.W[ids],k,c,v,w)
        basis.append(b);self.ids.append(i);self.dirs.append(d)
    self.b=np.stack(basis,axis=1) if basis else np.empty((len(x),0,6));self.dirs=np.array(self.dirs).reshape(-1,3);self.ids=np.asarray(self.ids,int)
 def evaluate(self,c,ref,rows=False):
    W=self.W.copy();a=self.ids;b=self.b;dirs=self.dirs;n=self.n
    if len(a):W+=np.einsum('nis,ic->nsc',b,c[a,None]*dirs,optimize=True)
    N,rho,G,k,V=frame(W);T=W[:,1:3];X=W[:,0];Q=self.Q;dual=np.linalg.solve(G,T)
    eig,U=np.linalg.eigh(Q@G@Q.transpose(0,2,1));U=Q.transpose(0,2,1)@U
    score_g=max(1-eig[:,0].min(),eig[:,1].max()-1);dlt=[];ball=[];near=[]
    for sig in (-1,1):
        _,j=cKDTree(X).query(X+sig*R*N,k=min(24,len(X)));d=X[j]-X[:,None];ds=(d*d).sum(axis=2)
        z=2*sig*R*np.einsum('nki,ni->nk',d,N)/np.maximum(ds,1e-24);z[ds<1e-13]=-np.inf
        h=z.argmax(axis=1);ball.append(z[np.arange(len(X)),h]);near.append(j[np.arange(len(X)),h])
    bl=np.stack(ball,axis=1);area=rho[:n].mean()
    hm=Periods(T[:n].reshape(*self.shape,2,3));H=hm.H
    if ref is None:return H,area
    hq,ar=ref;lam,ve=np.linalg.eigh(hq@H@hq.T);ve=hq.T@ve
    met=np.array([score_g,max(abs(lam-1)),abs(np.log(area/ar)),R*abs(k).max(),bl.max()])
    fv=[abs(k).max(axis=1).argmax(),eig[:,0].argmin(),eig[:,1].argmax(),bl.max(axis=1).argmax()]
    fv+=[int(near[bl[fv[-1]].argmax()][fv[-1]])]
    if not(rows and len(a)):return met,self.q[fv],[],H
    out=[]
    def add(d,s,j):
        vec=np.zeros(self.count);vec[a]=d;out.append((vec,float(s),j))
    for h,sg in [(0,-1),(1,1)]:
        for i in reps(sg*(eig[:,h]-1),self.q,5):
            u=U[i,:,h];add(2*sg*(b[i,:,1:3]@u)*(dirs@(u@T[i])),sg*(eig[i,h]-1),0)
        for i in reps(sg*k[:,h],self.q,5):
            u=V[i,:,h];v=np.array([u[0]**2,2*u[0]*u[1],u[1]**2]);gcor=dual[i]@(v@W[i,3:])
            dy=(dirs@N[i])*(b[i,:,3:]@v-b[i,:,1:3]@gcor)-2*k[i,h]*(b[i,:,1:3]@u)*(dirs@(u@T[i]))
            add(R*sg*dy,sg*R*k[i,h],3)
        for i in reps(bl[:,h],self.q,5):
            j=near[h][i];v=X[j]-X[i];l=v@v;nb=N[i]@v;v0=dual[i]@v
            y=(b[j,:,0]-b[i,:,0])*(dirs@(N[i]-2*nb*v/l))-(b[i,:,1:3]@v0)*(dirs@N[i])
            add(2*R*sg*y/l,bl[i,h],4)
    dg=b[:n,:,1:3];tr=(dg*(dual[:n]@dirs.T).transpose(0,2,1)).sum(axis=2)
    area_row=rho[:n]@tr/rho[:n].sum();la=np.log(area/ar)
    add(area_row,la,2);add(-area_row,-la,2)
    D=hm.D.reshape(n,2,2)
    for h,sg in [(0,-1),(1,1)]:
        P=D@ve[:,h];V0=np.linalg.solve(G[:n],P[:,:,None])[:,:,0]
        energy=(P*V0).sum(axis=1);tv=np.einsum('ni,nic->nc',V0,T[:n])
        stress=tr*energy[:,None]-2*(tv@dirs.T)*np.einsum('nli,ni->nl',dg,V0)
        add(sg*(rho[:n]@stress/n),sg*(lam[h]-1),1)
    return met,self.q[fv],out,H
def bounds(bank,c,ref,jac=False):
    vv=[z.evaluate(c,ref,jac) for z in bank]
    return np.max([p[0] for p in vv],axis=0),np.vstack([p[1] for p in vv]),[u for p in vv for u in p[2]],np.stack([p[3] for p in vv])
def getq(s,p):
    g=Goal(s.f,p,s.dc);H,_=g.at(s.c,s.sc);return np.linalg.inv(np.linalg.cholesky(mat(H)))
def bank(s,ts,shape,offset,extra,layers,fs):
    grid=material(shape,offset);p=np.vstack((grid,extra));Q=getq(s,p)
    B=[Station(s,t,p,shape,layers,Q,fs) for t in ts]
    H,A=Station(s,0.,p,shape,layers,Q,[]).evaluate([],None)
    return B,(np.linalg.inv(np.linalg.cholesky(H)),A)
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);s=Surface(p)
    data=np.load(p/'actual_five_time_anchored_full_material_charts_on_the_compact_world_torus_and_its_fixed_product_metric.npz')
    layers=list(zip(data['axes'],data['decimal']));extra=np.unique(data['held_witness'][:,1:].reshape(-1,2),axis=0)
    q=np.vstack((material((31,37),.271),extra));fs=enumerate_fields(s,q,layers,getq(s,q));cnt=len(fs)
    raw=data['held_after'];sel=np.argsort(np.maximum(1-raw[:,1],raw[:,2]-1))[-28:]
    ts=np.unique(np.r_[KNOTS,np.arange(21)/20,raw[sel,0],s.ts[::33]]);shape=(23,29)
    B,ref=bank(s,ts,shape,.294,extra,layers,fs);v=np.zeros(cnt);hist=[];x,ft,rr,H0=bounds(B,v,ref,True);initial=x.copy()
    endweight=np.array([(.25 if not k else .05)*w*np.linalg.norm(e)*max(1.,np.linalg.norm(u))**(1+k)*(1+2e-14) if j==len(KNOTS)-1 else 0. for j,o,u,e,k,w in fs])
    # Purely algebraic worst endpoint displacement, valid even away from samples.
    macro_cap=.004;price_weight=np.array([1.,7.,3.,0.,0.]);limit=initial.copy()
    for j in range(7):
        x,feet,rr,_=bounds(B,v,ref,True);grad=np.array([r[0] for r in rr]);val=np.array([r[1] for r in rr]);typ=np.array([r[2] for r in rr])
        if j==0:
            st=B[len(B)//2];c0=np.zeros(cnt);rng=np.random.default_rng(173);u=rng.normal(size=cnt)*.001
            m0,_,r0,_=st.evaluate(c0,ref,True)
            def signed(c):
                a,_,rr,_=st.evaluate(c,ref,True);return np.array([r[1] for r in rr if r[2] in (1,2)])
            r0=np.array([r[0]@u for r in r0 if r[2] in (1,2)])
            fd=np.max(abs((signed(1e-4*u)-signed(-1e-4*u))/2e-4-r0))
            if fd>3e-6:raise ArithmeticError(('harmonic and area load',fd))
        slack=np.zeros((len(rr),3));a=typ<3;slack[np.flatnonzero(a),typ[a]]=-1
        lim=np.zeros(len(rr));lim[~a]=np.maximum(.99983,x[typ[~a]]+2e-7)
        A=np.column_stack((grad,-grad,slack));rhs=lim-val
        # Track the actual endpoint budget on current controls plus trial changes.
        A=np.vstack((A,np.r_[endweight,endweight,[0.]*3]));rhs=np.append(rhs,macro_cap-endweight@abs(v))
        bd=[(0,.007)]*(2*cnt)+[(0,x[0]+2e-6),(0,x[1]+2e-7),(0,max(.001,x[2]+3e-6))]
        lp=linprog(np.r_[np.full(2*cnt,1e-5),price_weight[:3]],A_ub=A,b_ub=rhs,bounds=bd,method='highs')
        if not lp.success:hist.append([j,lp.message]);break
        dv=lp.x[:cnt]-lp.x[cnt:2*cnt];tr=[];ok=False
        for h in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((v+h*dv)*2**37)/2**37;u,_,_,_=bounds(B,y,ref)
            tr.append([h,*u])
            if (endweight@abs(y)<macro_cap and price_weight@u<price_weight@x-2e-6 and u[0]<=x[0]+6e-6 and u[1]<=x[1]+6e-6 and max(u[3:])<=max(.99998,max(x[3:])+2e-6)):
                ok=True;v=y;break
        hist.append([j,x.tolist(),ok,tr]);print('actual-volume-and-two-period-step',hist[-1],flush=True)
        if not ok:break
    tsaved=ts.copy();_,ft,_,_=bounds(B,v,ref);del B;gc.collect()
    times=np.unique(np.r_[KNOTS,s.ts,raw[::3,0],(np.arange(65)+.414)/65]);ep=np.unique(np.vstack((extra,ft)),axis=0)
    shape=(37,47);grid=material(shape,.684);q=np.vstack((grid,ep));Q=getq(s,q)
    h0,ar=Station(s,0.,q,shape,layers,Q,[]).evaluate([],None);ref=np.linalg.inv(np.linalg.cholesky(h0)),ar
    audit=[];hw=[];ws=[];per=[]
    for t in times:
        zz=Station(s,t,q,shape,layers,Q,fs);z=[zz.evaluate(c,ref) for c in (v*0,v)]
        audit.append([a[0] for a in z]);ws.extend(z[1][1]);hw.append([a[3] for a in z]);per.append(t)
    d=np.array(audit);worst=d.max(axis=0);coef=np.array([[i,*c,*u,*e,k,w] for i,c,u,e,k,w in fs])
    np.savez_compressed(out/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz',control=v,spec=coef,knot_times=KNOTS,work_times=tsaved,held_times=times,held=d,harmonic=hw,feet=ws,prior_layers=data['decimal'],prior_axes=data['axes'])
    summary=dict(fields=cnt,nonzero=int(np.count_nonzero(v)),work=len(tsaved),held=len(times),material_points=len(q),finite_difference=fd,work_start=initial.tolist(),independent=worst.tolist(),
       endpoint_uniform_displacement=float(endweight@abs(v)),first_signed_lower=(.30213203*2.63241983-macro_cap)/2.63241983,second_signed_lower=(.46694130*2.63241983-macro_cap)/2.63241983,unmarked_absolute_lower=.06782280-macro_cap,history=hist)
    report(out,'harmonic-period-pressure-and-registered-world-curvature-on-the-same-endpoint-free-movie.json',summary)
    print('full-world-with-harmonic-pressure',{k:v for k,v in summary.items() if k!='history'},flush=True)
if __name__=='__main__':main()
