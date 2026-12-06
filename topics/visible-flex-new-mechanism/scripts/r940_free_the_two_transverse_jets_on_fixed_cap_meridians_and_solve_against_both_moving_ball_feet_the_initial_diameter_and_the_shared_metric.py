"""Free both transverse geometric jets of the four prescribed mirror meridians on the actual five cap fillings."""
import json, os, sys, time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
import r940_fit_a_complete_nonflat_polar_disk_to_the_actual_closed_rectifying_rim_with_exact_two_jet_sewing_and_joint_full_triangle_metric_updates as app
r=.991
def outlier(d,n,small=False):
    n=min(len(d),n)
    if n==0:return np.zeros(0,dtype=int)
    return np.argpartition(d,n-1)[:n] if small else np.argpartition(d,len(d)-n)[-n:]
def basis(t,u):
    # All position and longitudinal derivatives vanish on the meridians.
    # Even, second-order factors can change the angular curvature; the odd
    # transverse vector field can change its positive transverse speed.
    knots=np.r_[np.zeros(6),[.008,.02,.043,.075,.115,.17,.24,.33,.43,.53,.63,.73,.815,.88,.929,.965,.985],np.ones(6)]
    n=len(knots)-6;B=BSpline(knots,np.eye(n),5,extrapolate=False)
    radial=[np.nan_to_num(B(t,nu=k))[:,3:-3] for k in range(3)]
    def cosine(w,j):
        return (w**j)*np.cos(w*u+j*np.pi/2)
    def sine(w,j):
        return (w**j)*np.sin(w*u+j*np.pi/2)
    # cos(2 k u)*sin²(2u), sin(2u)*cos(2 k u)
    entries=[]
    for k in range(6):
        h=2*k
        for mode in range(3):
            ph=[]
            for j in range(3):
                if mode<2:
                    def angle(f,m):
                        return .5*f(m,j)-.25*(f(m+4,j)+f(m-4,j))
                    if mode==0:xyz=np.column_stack([angle(cosine,h),np.zeros((len(u),2))])
                    else:xyz=np.column_stack([np.zeros(len(u)),.5*(angle(sine,h+1)-angle(sine,h-1)),.5*(angle(cosine,h+1)+angle(cosine,h-1))])
                else:
                    def om(f,m):
                        return .5*(f(2+m,j)+f(2-m,j))
                    # cos(u) times the odd scalar and -sin(u) times that scalar.
                    Y=.25*(sine(3+h,j)+sine(1+h,j)+sine(3-h,j)+sine(1-h,j))
                    Z=.25*(cosine(3+h,j)-cosine(1+h,j)+cosine(3-h,j)-cosine(1-h,j))
                    xyz=np.column_stack([np.zeros(len(u)),Y,Z])
                ph.append(xyz)
            cols=[radial[a][:,:,None]*ph[b][:,None,:] for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
            entries.append(np.stack(cols))
    return np.concatenate(entries,axis=2)
def apply(W,t,u,c):
    out=W.copy()
    for j in range(0,len(t),96):
        q=slice(j,j+96);out[:,q]+=np.einsum('knmc,m->knc',basis(t[q],u[q]),c)
    return out
def read(w,g,t,u,hard,initial,keep):
    T,G,N,ar,II,K,U=app.fundamental(w);Q=np.linalg.inv(np.linalg.cholesky(g));ev,ve=np.linalg.eigh(Q@G@Q.transpose(0,2,1));X=w[0]
    tree=cKDTree(X);P=hard['X'];V=hard['N'];T0=hard['tree'];contacts=[]
    for s in [-1,1]:
        c=X+s*r*N
        for name,other in [('self',tree),('hard',T0)]:
            d,f=other.query(c);iset=outlier(d,22,True)
            for j in iset:
                p=int(j);q=int(f[j]);end=X[q] if name=='self' else P[q];dv=c[p]-end
                contacts.append((p,q if name=='self' else -1,s,float(d[j]),dv/max(d[j],1e-12),name, end,X[p],N[p]))
        d,f=tree.query(P+s*r*V)
        for j in outlier(d,22,True):
            p=int(j);q=int(f[j]);dv=(P[p]+s*r*V[p])-X[q]
            contacts.append((-1,q,s,float(d[j]),dv/max(d[j],1e-12),'hard-first',X[q],P[p],V[p]))
    contacts.sort(key=lambda z:z[3])
    dp=[];maxD=0.
    if initial:
        allx=np.row_stack((X,hard['hull']));hi=ConvexHull(allx).vertices;h=allx[hi]
        for j in range(0,len(h),128):
            ds=cdist(h[j:j+128],h)
            for k in outlier(ds.ravel(),4):
                i,l=np.unravel_index(k,ds.shape);a=hi[j+i];b=hi[l];d=ds[i,l]
                dp.append((int(a) if a<len(X) else -1,int(b) if b<len(X) else -1,float(d),(allx[a]-allx[b])/max(d,1e-12),allx[a],allx[b]))
        dp.sort(key=lambda z:-z[2]);dp=dp[:30];maxD=dp[0][2]
    score=np.array([abs(K).max(),1-contacts[0][3]/r,abs(ev-1).max(),max(0,maxD-9.91)])
    ik=int(np.unravel_index(abs(K).argmax(),K.shape)[0]);z=contacts[0];report=dict(score=score.tolist(),curvature_extrema=[float(K.min()),float(K.max())],curvature_source=[float(t[ik]),float(u[ik]),X[ik].tolist(),N[ik].tolist()],min_ball=[z[3],z[5],z[2],z[7].tolist(),z[6].tolist(),z[8].tolist()],diameter=maxD,diameter_pair=[dp[0][4].tolist(),dp[0][5].tolist()] if dp else [])
    return (T,G,N,ar,II,K,U,Q,ev,ve,contacts,dp) if keep else report
def make_rows(W,t,u,g,hard,initial,offset):
    T,G,N,ar,II,K,U,Q,ev,ve,contacts,dp=read(W,g,t,u,hard,initial,True)
    ids=np.unique(np.r_[outlier(np.max(abs(K),axis=1),145),outlier(np.max(abs(ev-1),axis=1),90),np.arange(offset%33,len(t),33),[p for row in contacts for p in row[:2] if p>=0],[p for row in dp for p in row[:2] if p>=0]]).astype(int)
    C=basis(t[ids],u[ids]);idx={k:i for i,k in enumerate(ids)};DT=C[1:3].transpose(1,0,2,3);TT=T[ids];NN=N[ids]
    dN=-np.einsum('nij,nja,niM->nMa',np.linalg.inv(G[ids]),TT,np.einsum('niMj,nj->niM',DT,NN))
    rows=[[],[],[],[]];vals=[[],[],[],[]]
    for h in range(2):
        v=U[ids,:,h];lam=K[ids,h];tv=np.einsum('ni,nij->nj',v,TT)
        def second(b):
            a=v[:,0].reshape((-1,)+(1,)*(b.ndim-2));c=v[:,1].reshape((-1,)+(1,)*(b.ndim-2));return a*a*b[3]+2*a*c*b[4]+c*c*b[5]
        H=second(C);A=second(W[:,ids]);V=np.einsum('ni,niMj->nMj',v,DT)
        calc=np.einsum('nj,nMj->nM',A,dN)+np.einsum('nj,nMj->nM',NN,H)-2*lam[:,None]*np.einsum('nj,nMj->nM',tv,V)
        rows[0].extend([calc,-calc]);vals[0].extend([lam,-lam])
        z=np.einsum('nji,nj->ni',Q[ids],ve[ids,:,h]);a=np.einsum('ni,nij->nj',z,TT);dv=np.einsum('ni,niMj->nMj',z,DT);D=2*np.einsum('nj,nMj->nM',a,dv);e=ev[ids,h]-1
        rows[2].extend([D,-D]);vals[2].extend([e,-e])
    def point(p):
        return C[0,idx[p]] if p>=0 else 0
    for p,q,s,d,e,*_ in contacts:
        D=point(p)-point(q)
        if p>=0:D=D+s*r*dN[idx[p]]
        rows[1].append((-(D@e)/r)[None,:]);vals[1].append(np.array([1-d/r]))
    for p,q,d,e,*_ in dp:
        if p<0 and q<0:continue
        rows[3].append(((point(p)-point(q))@e)[None,:]);vals[3].append(np.array([d-9.91]))
    return [None if not a else (np.concatenate(a),np.concatenate(b)) for a,b in zip(rows,vals)]
def getdir(W,L,hard,initial,i):
    left=[make_rows(w,t,u,g,hard,initial,i) for w,(t,u,g) in zip(W,L)];blocks=[];b=[];n=left[0][0][0].shape[1];scale=[]
    for k in range(4):
        pairs=[a[k] for a in left if a[k] is not None]
        if not pairs:scale.append(1);continue
        R=np.row_stack([a for a,v in pairs]);f=np.concatenate([v for a,v in pairs]);s=max([1,.08,.08,.08][k],float(f.max()));scale.append(s)
        slack=np.zeros((len(f),4));slack[:,k]=-1
        blocks.append(np.column_stack((R/s,slack)));b.append(-f/s)
    wt=np.array([1.,1.45,.65,2. if initial else 0]);base=np.zeros(n);bound=[(-.045,.045)]*n+[(0,5)]*4
    lp=linprog(np.r_[base,wt],A_ub=np.row_stack(blocks),b_ub=np.concatenate(b),bounds=bound,method='highs')
    return (lp.x[:n] if lp.success else None),np.array(scale),wt
def main(cfg,out):
    out.mkdir(exist_ok=True);start=time.perf_counter();root=Path(os.environ['RUNNER_TEMP'])/'registered';summary=[]
    for i,l in enumerate(cfg['phases']):
        z=np.load(root/f'retained-source-disks-and-rectifying-annulus-{i}.npz');keys=['upper','lower','original-helical-annulus'];P=np.row_stack([z[k+'_X'] for k in keys]);N=np.row_stack([z[k+'_N'] for k in keys]);hard=dict(X=P,N=N,tree=cKDTree(P),hull=P[ConvexHull(P).vertices])
        W=[];L=[]
        for j in range(2):
            q=np.load(root/f'physical-and-material-whole-cap-{j}-{i}.npz');W.append(q['W']);L.append((q['t'],q['u'],q['reference']))
        initial=i==0;before=[read(w,g,t,u,hard,initial,False) for w,(t,u,g) in zip(W,L)];now=before;hi=[]
        for it in range(cfg['steps']):
            d,sc,weights=getdir(W,L,hard,initial,it)
            if d is None:break
            prev=np.array([z['score'] for z in now]);old=(prev/sc)@weights
            for a in [1.,.5,.25,.10,.04,.015]:
                trial=[apply(w,t,u,a*d) for w,(t,u,g) in zip(W,L)]
                rr=[read(w,g,t,u,hard,initial,False) for w,(t,u,g) in zip(trial,L)];sv=np.array([z['score'] for z in rr])
                if np.all((sv/sc)@weights<old-1e-5) and np.all(sv<prev+np.array([.065*sc[0],.006,.04*sc[2],.025])):break
            else:hi.append([it,'no-accepted-step']);break
            np.savez_compressed(out/f'transverse-shape-field-{i}-{it}.npz',coeff=a*d);W=trial;now=rr;hi.append([it,a,prev.tolist(),sv.tolist()])
            print('CAP_TRUE_MOBILE_FEET',i,it,a,sv.tolist(),flush=True)
        for j,(w,(t,u,g)) in enumerate(zip(W,L)):np.savez_compressed(out/f'full-transverse-freedom-cap-{j}-{i}.npz',t=t,u=u,W=w,reference=g)
        summary.append(dict(phase=l,before=before,after=now,steps=hi));(out/'summary.json').write_text(json.dumps(dict(rows=summary,seconds=time.perf_counter()-start))+'\n')
        print('TRANSVERSE_CAP_FINAL',i,l,[(v['score'],v['min_ball'][:3]) for v in now],len(hi),flush=True)
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
