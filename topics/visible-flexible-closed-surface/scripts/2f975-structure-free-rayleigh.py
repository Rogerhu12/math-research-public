"""Nonlinear free-mean Rayleigh exchange on the seven-mesh 512-span waist.

Rayleigh covectors differentiate both physical tangents and both variable
angular means. Curvature covectors use the true generalized principal values.
"""
import argparse
import hashlib
import importlib
import os
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded
from scipy.optimize import minimize

N=importlib.import_module('2f975-structure-nested-free-waist')
C,P,A=N.C,N.P,N.A


def gram_sites(grid,c,desired):
    sites=[]
    for j,entry in enumerate(grid.records):
        _,g,*_=P.record(grid,c,entry)
        # Local cell extremizers retain distinct radial and angular locations.
        for r in range(0,g.shape[0],3):
            for k in range(0,g.shape[1],10):
                block=g[r:r+3,k:k+10]
                ri,ki=np.unravel_index(np.argmax(block),block.shape)
                sites.append((float(block[ri,ki]),j,r+ri,k+ki))
    return sorted(sites,reverse=True)[:desired]


def gram_vector(grid,c,nm,site):
    val,j,i,k=site
    row=grid.records[j]
    z,_,x,y,E,G=P.record(grid,c,row)
    a,b,d=z[i,k];b/=np.sqrt(2)
    vals,dirs=np.linalg.eigh([[a,b],[b,d]])
    ix=np.argmax(np.abs(vals)); lam=vals[ix]
    p,q=dirs[:,ix]
    T=p*x[i,k]+q*y[i,k]
    H,D=grid.harm[0][:,:nm],grid.harm[1][:,:nm]
    ux=x[i,1:-1]; uy=y[i,1:-1]
    avH=np.einsum('ud,ukd->k',ux,H[1:-1])/len(ux)
    avD=np.einsum('ud,ukd->k',uy,D[1:-1])/len(uy)
    endH=2*p*(H[k]@T-(T@x[i,k])*avH)/np.sqrt(E[i,0])
    endD=2*q*(D[k]@T-(T@y[i,k])*avD)/np.sqrt(G[i,0])
    r0,r1=row[2][0][i],row[2][1][i]
    return np.sign(lam)*(r1[:,None]*endH+r0[:,None]*endD).ravel()


def constrained(J,limits,unconstrained,inv):
    Q=np.stack([inv(v) for v in J])
    gram=J@Q.T
    scale=np.sqrt(np.maximum(np.diag(gram),1e-36))
    G=gram/scale[:,None]/scale[None,:]
    G=(G+G.T)/2
    rhs=(J@unconstrained-limits)/scale
    def dual(z):return .5*z@(G@z)-z@rhs,G@z-rhs
    sol=minimize(dual,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',
                 bounds=[(0,None)]*len(rhs),options=dict(ftol=1e-14,gtol=1e-11,maxiter=900,maxcor=25))
    return unconstrained-(sol.x/scale)@Q


def main():
    p=argparse.ArgumentParser()
    for k in ('parent','reference','field','out'):p.add_argument(k,type=Path)
    p.add_argument('--nm',type=int,default=36)
    p.add_argument('--steps',type=int,default=8)
    p.add_argument('--constraints',type=int,default=10)
    p.add_argument('--damping',type=float,default=.00005)
    p.add_argument('--decrease',type=float,default=.12)
    p.add_argument('--cap',type=float,default=2.7)
    p.add_argument('--gauss',action='store_true')
    o=p.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    F=A.W.Waist(o.parent,o.reference)
    if F.field_id!=P.EXPECTED:raise ValueError('foreign starting family')
    raw=np.load(o.field)
    s=A.N.Eq.space(A.N.A,F.m,int(raw['spans']),raw['ks'],3)
    phy=A.N.Physical(s);c=A.unpack(phy,A.N.Eq.load(o.field,s))
    mesh=[(256,61),(293,75),(521,91),(731,123),(519,89),(559,101),(1041,147)]
    grids=[A.Grid(F,s,phy,n,k,.5) for n,k in mesh]
    scores,scans=N.batch_scans(grids,c)
    P.emit(stage='initial',field=P.digest(phy.pack(c)),meshes=mesh,peaks=scores,geometry=[a[1] for a in scans])
    gs=importlib.import_module('2f975-structure-spatial-gauss-pricing') if o.gauss else None
    def gauss_observers(field):
        return {k:gs.scan(grids[k],field,7) for k in (3,6)}
    def gauss_peaks(obs):
        return np.array([max(x[0][0][0] for x in obs.values()),
                         max(x[1][0] for x in obs.values()),
                         *[max(x[2][side][0] for x in obs.values()) for side in range(2)]])
    ga=gauss_observers(c) if gs else None
    if gs:P.emit(stage='gauss',step=0,peaks=gauss_peaks(ga).tolist())
    for step in range(1,o.steps+1):
        peak=max(scores)
        B,R=P.linearize(grids[4],c,o.nm,scores[4])
        B2,R2=P.linearize(grids[5],c,o.nm,scores[5]);B+=B2;R+=R2
        del B2
        for k in (4,5):B+=C.normal_increment(grids[k],c,o.nm,.015)
        B[0]+=o.damping*np.maximum(B[0],1e-17)
        scale=1/np.sqrt(B[0]);B[0]*=scale**2
        for k in range(1,len(B)):B[k,:-k]*=scale[k:]*scale[:-k]
        fac=cholesky_banded(B,lower=True,overwrite_ab=True,check_finite=False)
        def inv(v):return scale*cho_solve_banded((fac,True),scale*v,check_finite=False)
        free=inv(R)
        cg={};gg={}
        for i,g in enumerate(grids):
            for loc in gram_sites(g,c,o.constraints):
                if loc[0]>peak*.65:gg[i,*loc[1:]]=loc
            for loc in scans[i][0][:8]:
                if loc[0]>o.cap-.055:cg[i,*loc[1:]]=loc
        accepted=None
        for pricing in range(5):
            J=[]; limits=[]
            for (m,*_),site in gg.items():
                J.append(gram_vector(grids[m],c,o.nm,site));limits.append((1-o.decrease)*peak-site[0])
            for (m,*_),site in cg.items():
                cgsite=N.build_site(grids[m],c,site)
                J.append(C.contact_vector(cgsite,o.nm,len(c)))
                limits.append(o.cap-.001-cgsite[0])
            if gs:
                for m,(rank,eq,signs) in ga.items():
                    old=gauss_peaks(ga)
                    for loc in rank+[eq]:
                        J.append(gs.covector(grids[m],c,o.nm,loc))
                        limits.append(.86*(old[1] if loc==eq else old[0])-loc[0])
                    for which,point in enumerate(signs):
                        v,_,_,_,kg,k,rec,ia,ua=point
                        if v<=0:continue
                        # The active side of min(Kmean,-Kphys) or its reverse.
                        a=1 if which==0 else -1
                        use_mean=a*kg < -a*k
                        row=gs.covector(grids[m],c,o.nm,(v,rec,ia,ua),'mean' if use_mean else 'physical')
                        J.append((a if use_mean else -a)*row)
                        limits.append(.82*old[2+which]-v)
            dc=constrained(np.stack(J),np.array(limits),free,inv).reshape(len(c),o.nm)
            additions_metric={}; additions_curve={}
            for rate in (1.,.7,.45,.3,.2,.13,.08,.05,.03,.02,.012,.007,.004):
                trial=c.copy();trial[:,:o.nm]+=rate*dc
                new=[P.score(g,trial)['peak'] for g in grids]
                if max(new)>=peak:
                    for m in np.argsort(new)[-2:]:
                        if new[m]<peak:continue
                        for loc in gram_sites(grids[m],trial,2):
                            coord=(m,*loc[1:])
                            if coord in gg:continue
                            row=grids[m].records[loc[1]]
                            val=P.record(grids[m],c,row)[1][loc[2],loc[3]]
                            additions_metric[coord]=(val,*loc[1:])
                    continue
                obs=[]
                for m,g in enumerate(grids):
                    ordered,state=N.rows(g,trial);obs.append((ordered,state))
                    if state['K']>=o.cap:
                        for loc in ordered[:4]:additions_curve[m,*loc[1:]]=loc
                        break
                    if state['support']<=.37 or state['D']>=3.70 or state['offset']>=1.8 or state['rho']<=.4:break
                else:
                    if gs:
                        gat=gauss_observers(trial)
                        if np.any(gauss_peaks(gat)>gauss_peaks(ga)-1.e-9):continue
                    archive=o.out/'candidate.npz'
                    np.savez(archive,c=phy.pack(trial),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
                    mat=A.Witness.compute(archive)['triangle_rms_lower']
                    if Fraction(mat)>Fraction('.1852'):
                        accepted=trial,new,obs,rate,mat,archive
                        if gs:ga=gat
                        break
            if accepted:break
            nadded=len(set(additions_metric)-set(gg))+len(set(additions_curve)-set(cg))
            if not nadded:break
            gg.update(additions_metric);cg.update(additions_curve)
        if accepted is None:P.emit(stage='stop',step=step,metric_sites=len(gg),curve_sites=len(cg));break
        c,scores,scans,rate,mat,archive=accepted
        if gs:P.emit(stage='gauss',step=step,peaks=gauss_peaks(ga).tolist(),signed=[v[2] for v in ga.values()])
        fn=o.out/f'step-{step}.npz';os.replace(archive,fn)
        P.emit(stage='accepted',step=step,field=P.digest(phy.pack(c)),archive=hashlib.sha256(fn.read_bytes()).hexdigest(),
               rate=rate,pricing=pricing,metric_sites=len(gg),curve_sites=len(cg),peaks=scores,
               geometry=[a[1] for a in scans],mat=mat)


if __name__=='__main__':main()
