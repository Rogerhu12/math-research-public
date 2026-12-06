"""Compute the actual initial linearized metric on a whole closed U and price finite continuations.
The two hard graph velocities and their spatial derivatives are differentiated analytically at lambda=1.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse import vstack,hstack,diags
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
import transport as tr
import fitwhole as fit
import body
def axis_dot(x,edge,rate,al,dal):
    d=abs(x);v=rate*np.minimum(d,edge);beta=np.sqrt((1-al)*(1+al));s=np.sinh(v);den=np.hypot(1.,beta*s)
    atan=np.arctan(al*s/den)
    horizontal=dal*(atan-al*(np.arcsinh(beta*s)/beta if beta else s))/rate
    vertical=dal*np.log(np.cosh(v))/rate
    def tangent(z):
        p=np.tanh(rate*body.clip_parameter(z,edge)[0])
        hor=np.sqrt((1-al*p)*(1+al*p))
        return -al*dal*p*p/hor,dal*p
    for l,r in ((edge,edge+body.WIDTH/2),(edge+body.WIDTH/2,edge+body.WIDTH)):
        half=np.clip(d-l,0.,r-l)/2;q=l+half[:,None]*(1+body.NODES)
        h,z=tangent(q);horizontal+=half*(h@body.WEIGHTS);vertical+=half*(z@body.WEIGHTS)
    tail=np.maximum(0.,d-edge-body.WIDTH);hp,vp=tangent(np.full_like(d,edge))
    horizontal+=tail*hp;vertical+=tail*vp
    h1,v1=tangent(x)
    return np.sign(x)*horizontal,vertical,h1,v1
def velocity(state):
    X,A,B,w,wy,D=state
    a=axis_dot(A['xi'],A['edge'],A['rate'],1.,-.98)
    b=axis_dot(B['xi'],B['edge'],B['rate'],body.EPS/body.BETA,.98*body.EPS/body.BETA)
    z=X[:,2]-body.HEIGHT;s=z/D;v=a[1]+b[1];ax=A['der'];by=B['der']
    V=np.c_[w*a[0],w*b[0],w*s*v]
    M=np.zeros((len(X),3,3));M[:,0,0]=w*a[2]*ax;M[:,0,1]=wy*a[0];M[:,1,1]=wy*b[0]+w*b[2]*by
    M[:,2,0]=w*s*(a[3]*ax-v/D*A['baseline'][3]*ax)
    M[:,2,1]=wy*s*v+w*s*(b[3]*by-v/D*B['baseline'][3]*by)
    M[:,2,2]=w*v/D
    return V,M
def strain(P,Q):
    return P.transpose(0,2,1)@Q+Q.transpose(0,2,1)@P
def white(G,P):
    L=np.linalg.cholesky(fit.gram(P));D=np.linalg.solve(L,G)
    return np.linalg.solve(L,D.transpose(0,2,1)).transpose(0,2,1)
def flat(G):
    return np.r_[G[:,0,0],G[:,1,1],np.sqrt(2)*G[:,0,1]]
def peak(G):
    return np.max(abs(np.linalg.eigvalsh((G+G.transpose(0,2,1))/2)),axis=1)
def solve(X,F,mode,spacing,out):
    D=fit.Design(X,F,spacing);V0,J=velocity(tr.active(X,.04,1.10));T=J@F
    C=np.zeros((2,3,D.n));hist=[];K=12
    def evalat(c):
        P=F+D.differential(c[0]);Q=T+D.differential(c[1]);G=strain(P,Q)
        return P,Q,G,peak(white(G,P))
    for it in range(K):
        P,Q,G,pr=evalat(C);e=flat(G);rw=np.tile(np.minimum(3.,.5+np.sqrt(pr+.04)/2),3)
        J0=fit.rows(D.blocks,Q);Jv=fit.rows(D.blocks,P)
        # Freeze the initial reference for the first three velocity solves, then release its true XYZ.
        jf=hstack((J0,Jv),format='csr').multiply(rw[:,None]).tocsr()
        v=np.sqrt(np.asarray(jf.power(2).sum(axis=0)).ravel()+.16)
        weights=np.repeat([(.20 if (it>=3 and mode) else 0.),1.],3*D.n)/v
        ls=lsmr(jf@diags(weights),-e*rw,damp=.055 if it>=2 else .10,maxiter=220,atol=6.e-7,btol=6.e-7)
        d=(ls[0]*weights).reshape(C.shape)
        if mode:
            # Independent trust on reference and velocity prevents a saturated shape budget from freezing the velocity.
            m=fit.norm(D.vector(d[0])).max()
            d[0]*=min(1.,.025/max(m,1.e-12))
        old=np.mean((e*rw)**2);best=None
        for ix in range(9):
            a=.7**ix;c=C+a*d
            if fit.norm(D.vector(c[0])).max()>.072:continue
            p,q,g,px=evalat(c);val=np.mean((flat(g)*rw)**2)
            if val<old*(1-1.e-8):best=(c,val,a,px);break
        if best is None:break
        C,val,a,px=best
        hist.append(dict(it=it,fraction=float(a),before=float(old),after=float(val),peak=float(px.max()),
               median=float(np.median(px)),q90=float(np.quantile(px,.90)),initial_move=float(fit.norm(D.vector(C[0])).max())))
        np.savez_compressed(out/f'velocity-coefficients-{it+1:02}.npz',C=C)
    return C,hist
def sample_geometry(path,mode,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);raw=np.load(path)
    X=raw['X'].astype(float);N=raw['N'];F=tr.frame(N);T=raw['faces'];spacing=.63 if mode else .74
    # Retain actual high-gradient material near every cap switch in addition to the physical cells.
    work=fit.workmask(X,.12);C,hist=solve(X[work],F[work],mode,spacing,out)
    tt=[0.,.00001,.00010,.001,.01,.035];allY={t:[] for t in tt};allM={t:[] for t in tt};grad=[];basegrad=[]
    for j in range(0,len(X),3000):
        x=X[j:j+3000];Fr=F[j:j+3000];state=tr.active(x,.04,1.1);w=fit.Design(x,fit.identity(x),spacing)
        pos=[w.vector(c) for c in C];dj=[w.differential(c) for c in C]
        vv,j0=velocity(state);p=Fr+dj[0]@Fr;q=(j0+dj[1])@Fr
        grad.append(peak(white(strain(p,q),p)));basegrad.append(peak(strain(Fr,j0@Fr)))
        for t in tt:
            y,m=tr.transform(state,1.-.98*t,.2,True)
            allY[t].append(y+pos[0]+t*pos[1]);allM[t].append(m+dj[0]+t*dj[1])
    P0=np.concatenate(allM[0.])@F;X0=np.concatenate(allY[0.]);area=tr.areas(X0,T).sum();ret=[]
    # Independent normal-turn estimate; sphere tests below use the actual image of both true tangent directions.
    D=cKDTree(X).query(X,k=13)[1][:,1:];start=N
    for i,t in enumerate(tt):
        Y=np.concatenate(allY[t]);M=np.concatenate(allM[t]);P=M@F;n=np.cross(P[:,:,0],P[:,:,1]);n/=fit.norm(n)[:,None]
        err=fit.price(P,P0);dg=fit.norm(Y[D]-Y[:,None,:]);turn=fit.norm(n[D]-n[:,None,:])/np.maximum(1.e-8,dg)
        row=dict(t=t,full_metric_max=float(err.max()),quantiles=np.quantile(err,[.5,.9,.99]).tolist(),
            normalized_peak=None if t==0 else float(err.max()/t),min_jac=float(np.linalg.det(M).min()),
            two_ordered=fit.pair_stats(Y,n,.97261),area_ratio=float(tr.areas(Y,T).sum()/area),
            max_normal_turn_on_chords_above_005=float(np.max(np.where(dg>.05,turn,0.))),
            initial_displacement=float(fit.norm(Y-X0).max()))
        ret.append(row);np.savez_compressed(out/f'real-small-continuation-{i}.npz',Y=Y,N=n,G=fit.gram(P),error=err)
    g=np.hstack(grad);old=np.hstack(basegrad);st=tr.active(X[work[:12]],.04,1.1)
    h=1.e-6;Y,M=tr.transform(st,1.-.98*h,.2,True);Y2,M2=tr.transform(st,1.-1.96*h,.2,True)
    V,J=velocity(st);I=fit.identity(st[0]);fd=float(abs((4*(M-I)-(M2-I))/(2*h)-J).max())
    receipt=dict(mode=mode,count=len(X),work=len(work),unknowns=int(C.size),accepted=hist,
             base_strain=np.quantile(old,[.5,.9,.99,1.]).tolist(),final_strain=np.quantile(g,[.5,.9,.99,1.]).tolist(),
             true_six_small_amplitudes=ret,reference_max_move=float(fit.norm(X0-X).max()),physical_speed_Jacobian_FD=fd)
    np.savez_compressed(out/'whole-original-material-speed-and-new-reference.npz',X=X,N=N,faces=T,
               C=C,spacing=spacing,base_strain=old,corrected_strain=g,work=work)
    (out/'complete-initial-strain-and-small-finite-continuation.json').write_text(json.dumps(receipt,separators=(',',':')))
    print('WHOLE_INITIAL_STRAIN',json.dumps({k:v for k,v in receipt.items() if k not in ('accepted','true_six_small_amplitudes')},
                  separators=(',',':')),flush=True)
    for q in ret:print('TRUE_INITIAL_EXTENSION',json.dumps(q,separators=(',',':')),flush=True)
if __name__=='__main__':sample_geometry(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))
