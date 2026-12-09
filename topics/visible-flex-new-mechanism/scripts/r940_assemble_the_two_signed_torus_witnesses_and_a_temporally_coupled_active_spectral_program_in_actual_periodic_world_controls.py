"""Assemble registered endpoint and active spectral constraints in genuine spline-control directions."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from affine_conformal_rows import Sheet,Basis,time_row,coordinates,points,DEN,SH
from successive_anisotropic_world import signed_distance
from large_periodic_world_loads import Values,Weights,ND,NPTS,GRID

def temporal_support(ts,t,nodes):
    i,alpha=time_row(ts,t);z=alpha[1];h=z*z*(3-2*z);d={}
    for j,b in ((i,1-h),(i+1,h)):
        if not b:continue
        k,a=time_row(nodes,ts[j])
        for v,c in ((k,a[0]),(k+1,a[1])):
            if c:d[v]=d.get(v,0.)+b*c
    if abs(sum(d.values())-1)>2e-14:raise ArithmeticError('time partition')
    return d

def endpoint_positions(st,ids,proj):
    q=points((25,29))[ids];z,_=st.g['material_map'](q,st.t)
    B=Basis(z,*SH,0);X=B.jets(st.raw)[:,0];weights=Weights(B,proj)
    w,_=coordinates(st.b,X);Y=(X-np.sum(X*X,axis=1)[:,None]*st.b)/w[:,None]
    def load(v):
        # World cotangent v includes the signed Procrustes weights.
        wx=2*(st.b2*X-st.b)
        pull=st.s/w[:,None]*(v-2*X*(v@st.b)[:,None]-wx*np.sum(v*Y,axis=1)[:,None])
        return weights.global_row([pull])-.5*np.sum(v*(st.s*Y))*st.da
    return st.s*Y,load

def signed(ends,proj):
    st0,st1=ends;D=st0.g['D'];ans=[]
    for sign,limit,r in zip((1,-1),(.309,.49),st0.g['proof']['signed']):
        x,f=endpoint_positions(st0,r['labels'],proj);y,g=endpoint_positions(st1,r['labels'],proj)
        w=np.array(r['weights']);w/=w.sum()
        a=x-w@x;b=y-w@y;u,s,v=np.linalg.svd((a.T*w)@b)
        rot=(u*np.array([1.,1.,sign*np.linalg.det(u@v)]))@v;d=b-a@rot
        mag=np.sqrt(w@np.sum(d*d,axis=1))
        if abs(mag-signed_distance(x,y,w,sign))>2e-10:raise ArithmeticError('signed metric mismatch')
        force=w[:,None]*d/(mag*D)
        ans.append((mag/D,f(-force@rot.T),g(force),limit))
    return ans

def audit(K,t,g,proj,vs,seed):
    rng=np.random.default_rng(seed);x=Values(K,t,g,proj);ev,em,ei=x.spectral()
    gv,gm,gi,feet=x.geometric();dv,dm,di=x.diam();hv,hm=x.periods(vs)
    standard=Sheet(K/DEN,t,g);standard.ids=feet;standard.ip=di
    oracle=standard.shape(np.zeros(5),True)
    verr=max(np.max(abs(oracle[0].ravel()[ei]-ev)),np.max(abs(oracle[1].ravel()[gi]-gv)),np.max(abs(oracle[2]-dv)))
    if verr>2e-9:raise ArithmeticError('independent world two-jet mismatch '+str(verr))
    ds=[];h=3e-6
    for _ in range(2):
        D=rng.normal(size=(NPTS,3));D/=np.linalg.norm(D,axis=1).max();V=(proj.P@D).reshape(*SH,3)
        traces=[]
        for s in (1,-1):
            v=Values(K+s*h*DEN*V,t,g,proj)
            traces.append([v.spectral(ei)[0],v.geometric(gi,feet)[0],v.diam(di)[0],v.periods(vs)[0]])
        errs=[]
        for a,b,M in zip(traces[0],traces[1],(em,gm,dm,hm)):
            diff=(a-b)/(2*h);errs.append(float(np.max(abs(diff-M@D.ravel()))))
        ds.append(errs)
    if np.max(ds)>3e-5:raise ArithmeticError('world FD '+str(ds))
    print('periodic world independent values and four directional load errors',t,verr,ds,flush=True)
    return [t,float(verr),ds]

def response_spaces(rows,motions,n,rank=24):
    # Normalize rows before forming the local Gram of the active responses.
    # Every candidate is still one integrable 11 by 13 by 3 control array.
    G=np.zeros((n,ND,ND));nrows=np.zeros(n)
    for weights,values,loads in rows:
        items=[]
        for M in loads:
            scale=np.linalg.norm(M,axis=1)
            items.append(M/np.maximum(1e-10,scale[:,None])/np.sqrt(len(M)))
        W=np.concatenate(items);C=W.T@W
        for j,a in weights.items():G[j]+=a*a*C;nrows[j]+=a
    for i in (0,n-1):
        for row in motions:
            v=row[1 if i==0 else 2];G[i]+=np.outer(v,v)/max(1e-12,v@v)
    out=[]
    for i,A in enumerate(G):
        if nrows[i]==0:raise ArithmeticError('inactive physical node')
        eig,P=eigh(A,subset_by_index=[ND-rank,ND-1],driver='evr')
        P=P[:,::-1];P/=np.max(abs(P),axis=0)
        out.append(P)
    return np.stack(out)

def solve(rows,motion,n,trust):
    S=response_spaces(rows,motion,n);r=S.shape[-1];m=len(rows[0][1][3])
    nc=n*r;em=nc;eg=em+1;dg=eg+1;spread=dg+1;low=spread+1;hi=low+m;local=hi+m;nv=local+len(rows)
    rr=[];cc=[];vv=[];rhs=[]
    def add(terms,scalar,target):
        row=len(rhs);rhs.append(float(target))
        for j,v in terms:
            ids=np.flatnonzero(v);rr.extend([row]*len(ids));cc.extend((j*r+ids).tolist());vv.extend(v[ids])
        for j,v in scalar:
            if v:rr.append(row);cc.append(j);vv.append(v)
    geom=max(x[1][1].max() for x in rows);dm=rows[0][1][2].max()
    margin=min(.9995,max(.9984,geom-.00027))
    for k,(sup,vals,loads) in enumerate(rows):
        projected={i:[a*(grad@S[i]) for grad in loads] for i,a in sup.items()}
        def terms(which,j,sign=1):return [(i,sign*q[which][j]) for i,q in projected.items()]
        for j,v in enumerate(vals[0]):
            add(terms(0,j),[(em,-1)],-v);add(terms(0,j),[(local+k,-1)],-v)
        for j,v in enumerate(vals[1]):add(terms(1,j),[(dg,v),(eg,-1)],margin-v)
        if k==0:
            for j,v in enumerate(vals[2]):add(terms(2,j,1/dm),[(dg,-1)],1-v/dm)
        for j,v in enumerate(vals[3]):
            add(terms(3,j),[(hi+j,-1)],-v);add(terms(3,j,-1),[(low+j,1)],v)
    for j in range(m):add([],[(hi+j,1),(low+j,-1),(spread,-1)],0)
    for v,a,b,minv in motion:add([(0,-a@S[0]),(n-1,-b@S[-1])],[(dg,minv)],v-minv)
    for j,P in enumerate(S):
        for v in P:
            add([(j,v)],[],trust);add([(j,-v)],[],trust)
    c=np.zeros(nv);c[em]=1;c[eg]=70;c[spread]=1.1;c[hi+8]=.7;c[low+8]=-.7;c[local:]=.22/len(rows)
    bounds=[(-trust,trust)]*nc+[(0,None),(0,max(0.,geom-margin)+2e-6),(-.012,.012),(0,None)]+[(None,None)]*(2*m)+[(0,None)]*len(rows)
    mat=coo_matrix((vv,(rr,cc)),shape=(len(rhs),nv)).tocsr()
    ans=linprog(c,A_ub=mat,b_ub=rhs,bounds=bounds,method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    X=np.einsum('nij,nj->ni',S,ans.x[:nc].reshape(n,r))
    if abs(X).max()>trust+2e-8:raise ArithmeticError('physical trust')
    print('full spatial control active solve',n,ND,r,mat.shape,mat.nnz,float(ans.fun),flush=True)
    return X,dict(nodes=n,full_spatial_dimension=ND,retained_active_directions=r,objective=float(ans.fun),nnz=mat.nnz,constraints=len(rhs),geometry_slack=float(ans.x[eg]))
