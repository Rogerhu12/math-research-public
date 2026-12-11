"""Repair the saved finite Hu disks with a fixed radial metric and signed physical contact cones."""
import argparse
import json
import math
import sys
from pathlib import Path

import clarabel
import numpy as np
from scipy import sparse

def load_module(name,path):
    import importlib.util
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def eigen_data(fit,c):
    p=fit.pack
    X,U,V,L,M,N=p.world(c,False)
    T=np.stack((U/np.sqrt(p.E)[:,None],V/p.r[:,None]),axis=1)
    G=T@T.transpose(0,2,1)
    vals,D=np.linalg.eigh(G);inverse=(D/np.sqrt(np.maximum(1e-16,vals))[:,None,:])@D.transpose(0,2,1)
    n=np.cross(U,V);n/=np.maximum(1e-14,np.linalg.norm(n,axis=1)[:,None])
    b=np.empty((len(X),2,2))
    b[:,0,0]=np.sum(n*L,axis=1)/p.E;b[:,1,1]=np.sum(n*N,axis=1)/(p.r*p.r)
    b[:,0,1]=b[:,1,0]=np.sum(n*M,axis=1)/(np.sqrt(p.E)*p.r)
    k,v=np.linalg.eigh(inverse@b@inverse)
    V0=inverse@v
    V0=V0/np.maximum(1e-16,np.linalg.norm(V0,axis=1)[:,None,:])
    horiz=T[:,:,:2];proj=np.linalg.det(horiz)
    return X,T,G,vals,D,k,V0,proj


def prices(fit,c):
    X,T,G,vals,D,k,V0,proj=eigen_data(fit,c)
    gr=G.reshape(fit.nr,fit.na,2,2)
    ev,Q=np.linalg.eigh(gr.mean(axis=1))
    Z=(Q/np.sqrt(np.maximum(ev,1e-15))[:,None,:])@Q.transpose(0,2,1)
    gnew=np.linalg.eigvalsh(Z[:,None,:,:]@gr@Z[:,None,:,:])
    return dict(metric=float(np.max(np.abs(vals-1))),orbit=float(np.max(np.abs(gnew-1))),
                focal=float(.29*np.max(np.abs(k))),projection=float(proj.min()),
                depth=float(X[:,2].min()),height=float(X[:,2].max()),
                envelope=float(np.linalg.norm(X[:,:2],axis=1).max()),marked=float(fit.marked(c,False)))


def valid(v,epsilon):
    return (v['metric']<=epsilon and v['focal']<.9998 and v['projection']>.035
            and v['depth']>-.761 and v['height']<.108 and v['envelope']<1.060000001)


class Bank:
    def __init__(self):self.data={}
    def add(self,i,v,what):
        x,y=v
        if x<0 or (x==0 and y<0):x,y=-x,-y
        # Distinct return angles are retained even on the same physical ring.
        key=(i,round(math.atan2(y,x),6),what)
        self.data[key]=(i,np.array([x,y]),what)
    def update(self,fit,c,extra=12):
        X,T,G,vals,D,k,V0,p=eigen_data(fit,c)
        nf=fit.nr*fit.na
        for j in (0,1):
            for name,score,dirs in [('gram',abs(vals[:,j]-1),D),('focal',abs(k[:,j])*.29,V0)]:
                rows=set(np.argsort(score)[-extra:].tolist())
                rows.update((np.arange(fit.nr)*fit.na+np.argmax(score.reshape(fit.nr,fit.na),axis=1)).tolist())
                for i in rows:self.add(i,dirs[i,:,j],name)
        for i in np.argsort(p)[:extra]:self.add(int(i),[1.,0.],'graph')
        for score in (-X[:,2],X[:,2],np.linalg.norm(X[:,:2],axis=1)):
            for i in np.argsort(score)[-extra:]:self.add(int(i),[1.,0.],'position')


def local_program(fit,c,bank,eps,trust):
    p=fit.pack
    x,b=p.world(c,True)
    # The actual inner plate angle is held throughout this finite convex program.
    # Every remaining variable enters the real Cartesian world affinely.
    keep=np.arange(len(c))!=len(c)-3
    b=b[:,:,:,keep];N=int(keep.sum())
    X,U,V,L,M,Q=x;bX,bU,bV,bL,bM,bQ=b
    vec=[];mats=[];cones=[]
    def cone(v,B,soc=True):
        v=np.atleast_1d(v);B=np.atleast_2d(B)
        vec.append(v);mats.append(-B)
        cones.append(clarabel.SecondOrderConeT(len(v)) if soc else clarabel.NonnegativeConeT(len(v)))
    I=np.eye(N)
    # The whole support is within the closed metric/diameter calculation, and every trial is independently repriced.
    cone(np.full(N,trust),I,False);cone(np.full(N,trust),-I,False)
    seen=set()
    for i,dr,what in bank.data.values():
        a,bb=dr/np.array([math.sqrt(p.E[i]),p.r[i]])
        t=a*U[i]+bb*V[i];dt=a*bU[i]+bb*bV[i]
        g=t@t;dg=2*t@dt
        if what=='gram':
            cone(np.r_[math.sqrt(1+eps),t],np.vstack((np.zeros(N),dt)))
            cone(g-1+eps,dg,False)
        elif what=='focal':
            acc=a*a*L[i]+2*a*bb*M[i]+bb*bb*Q[i]
            dacc=a*a*bL[i]+2*a*bb*bM[i]+bb*bb*bQ[i]
            T=np.stack((U[i],V[i]));al=np.linalg.solve(T@T.T,T@acc)
            v=acc-al@T;dv=dacc-al[0]*bU[i]-al[1]*bV[i]
            cone(np.r_[g,.29*v],np.vstack((dg,.29*dv)))
        if i in seen:continue
        seen.add(i)
        T=np.stack((U[i]/math.sqrt(p.E[i]),V[i]/p.r[i]))[:,:2]
        A,S,B=np.linalg.svd(T);O=(A@B).T
        D=np.stack((bU[i,:2]/math.sqrt(p.E[i]),bV[i,:2]/p.r[i]))
        D=np.einsum('abk,bc->ack',D,O);T=T@O
        cone([T.trace()-.07,T[0,0]-T[1,1],T[0,1]+T[1,0]],
             np.stack((D[0,0]+D[1,1],D[0,0]-D[1,1],D[0,1]+D[1,0])))
        cone(np.r_[1.06,X[i,:2]],np.vstack((np.zeros(N),bX[i,:2])))
        cone([.108-X[i,2],X[i,2]+.761],np.stack((-bX[i,2],bX[i,2])),False)
    _,grad=fit.marked(c,True)
    P=sparse.eye(N,format='csc')*.025/trust
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100
    settings.tol_feas=2e-9;settings.tol_gap_abs=2e-9;settings.tol_gap_rel=2e-9
    sol=clarabel.DefaultSolver(P,-grad[keep],sparse.csc_matrix(np.vstack(mats)),np.concatenate(vec),cones,settings).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return None,str(sol.status)
    ans=np.zeros_like(c);ans[keep]=sol.x
    return ans,str(sol.status)


def main(api,profile,art,out):
    Fin=load_module('finite_hu',api);P=load_module('actual_inner_lobe',profile)
    rad=Fin.Radial(P);data=json.loads(next(art.rglob('finite-physical-hu-disks.json')).read_text())
    opts=[np.array(row['coefficient']) for row in data]
    K,nraw=6,15
    rings=np.unique(np.r_[np.linspace(rad.a,rad.b,36),rad.breaks,np.asarray(rad.g[0][0])+.00025,
                              np.asarray(rad.g[0][0])+.00075,.9997,1.004,1.011,1.028,1.055])
    finer=np.unique(np.r_[.004,.016,.032,.04,rings,np.linspace(rad.a,rad.b,58)+.000019,np.asarray(rad.g[0][0])+.00049])
    work=Fin.Fit(rad,rings,48,nraw,K,8);check=Fin.Fit(rad,finer,74,nraw,K,12)
    for f in (work,check):
        f.fixed[f.fixed[:,2]<-.5,2]=-1.36
        f.nraw=nraw;f.K=K
    Dcap=.58+math.hypot(2.122,.78+.108)
    baseline=np.zeros_like(opts[0])
    records=[]
    def record(c,kind,**kw):
        v=prices(check,c);p=out/('attained-hard-hu-world-%03d.npz'%len(records))
        np.savez_compressed(p,coefficient=c,**kw)
        records.append(dict(kind=kind,values=v,Dcap=Dcap,archive=p.name,extra=kw))
        (out/'hard-feasible-physical-hu-worlds.json').write_text(json.dumps(records,indent=2))
        print('TRUE HARD HU WORLD',len(records)-1,kind,json.dumps(v),flush=True)
        return v
    reference=record(baseline,'unchanged-reference')
    if not valid(reference,.000001):raise ArithmeticError('Literal reference implementation failed independent checks')
    c=baseline.copy();first_eps=.105;best=reference;chosen=None
    for j,V in enumerate(opts[:3]):
        for al in (.40,.30,.22,.16,.12,.09,.06,.03,.015):
            cc=al*V;v=prices(check,cc)
            if valid(v,first_eps) and v['marked']>best['marked']:c,best,chosen=cc,v,(j,al)
    if chosen:
        best=record(c,'finite-attenuation-of-saved-world',source_stage=chosen[0],scale=chosen[1])
    # Every rejected point from the actual exchange grid can be returned verbatim.
    work=check
    bank=Bank()
    for stage,epsilon in enumerate((first_eps,.16,.22)):
        for it in range(12):
            bank.update(work,c,10);made=False
            for trust in (.025,.008):
                d,status=local_program(work,c,bank,epsilon,trust)
                if d is None:
                    print('HARD HU CONE',stage,it,status,flush=True);continue
                for gain in (1.,.5,.25,.125,.0625,.03125,.015625):
                    cc=c+gain*d;v=prices(check,cc)
                    if valid(v,epsilon) and v['marked']>best['marked']+1e-9:
                        c=cc;best=record(c,'finite-hard-world-step',stage=stage,step=it,gain=gain,epsilon=epsilon)
                        made=True;break
                    bank.update(work,cc,5)
                if made:break
            if not made:break
    # Restore the literal deeper lower support when pricing the old helper's bottom points.
    # The entire same-cap chord bank is also reported directly, independent of the graph criterion.
    audited=Fin.Fit(rad,np.unique(np.r_[.003,.012,.025,.039,.045,np.linspace(rad.a,rad.b,69),rad.breaks,
          np.asarray(rad.g[0][0])+.00011,np.asarray(rad.g[0][0])+.00059,.9989,1.0019,1.015,1.039,1.058]),96,nraw,K,14)
    audited.fixed[audited.fixed[:,2]<-.5,2]=-1.36
    audit=prices(audited,c)
    YY,_,_,_,_,_,_,_=eigen_data(audited,c);u=audited.pack.world(c,False)
    n=np.cross(u[1],u[2]);n/=np.linalg.norm(n,axis=1)[:,None]
    from scipy.spatial import cKDTree
    tree=cKDTree(YY);maxr=0.;pair=[]
    for i,ii in enumerate(tree.query_ball_point(YY,.58)):
        d=YY[ii]-YY[i];sq=np.sum(d*d,1);validd=sq>1e-16
        if not validd.any():continue
        ratio=.58*abs(d[validd]@n[i])/sq[validd];j=int(np.argmax(ratio))
        if ratio[j]>maxr:maxr=float(ratio[j]);pair=[i,int(np.asarray(ii)[validd][j])]
    summary=dict(reference=reference,exchange=best,independent=audit,Dcap=Dcap,saved=len(records),
                 ordered_upper_disk_pairs=maxr,worst_upper_pair=pair,saved_parent_stages=len(data))
    (out/'closed-hu-hard-final.json').write_text(json.dumps(summary,indent=2))
    print('COMPLETE HARD HU WORLD',json.dumps(summary),flush=True)


if __name__=='__main__':
    api,profile,art,out=map(Path,sys.argv[1:]);out.mkdir(parents=True,exist_ok=True)
    main(api,profile,art,out)
