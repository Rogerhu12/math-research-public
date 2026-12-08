"""Use all scales of the physical visibility ray as exterior witnesses."""
import json
from pathlib import Path
from itertools import product
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import baseline as old
Q=old.Q; R=old.R; L=old.L
O=old.rounded(old.O-old.M,100)
# Exact translated origin can differ by .01 in the 1e5 units.
def dirs(d):
    n=np.linalg.norm(d,axis=-1,keepdims=True)
    return d/np.maximum(n,1e-40)
class Cones:
    def __init__(self,initial):
        self.initial=initial
        b=np.vstack([old.read('hard-outer-samples.txt'),old.read('true-outer-edges.txt')])
        self.b=b
        # Keep the exact coordinates in 1e7 units for final proofs.
        self.br=b[:,:3]-old.O
        self.bq=(b[:,:3]-old.M)/100.
        self.tree=cKDTree(self.bq)
        self.tt=np.array([.38,.55,.69,.76,.82,.87,.91,.94,.965,.985,1.])
    def deficit(self,x):
        shape=x.shape[:-1];q=x.reshape(-1,3)
        oldcost=self.initial.deficit(q)
        oq=(q-O)
        for t0 in self.tt:
            # For the selected real support, minimize |u-a d|-aB analytically.
            _,j=self.tree.query(O+t0*oq)
            dd=self.br[j]/100.;u=(100*q+old.M-old.O)/100.
            len2=np.einsum('ij,ij->i',dd,dd);uv=np.einsum('ij,ij->i',dd,u)/np.sqrt(len2)
            denom=np.maximum(1.,len2-(98000.-self.b[j,3]/100.)**2)
            perp=np.linalg.norm(u-uv[:,None]*dd/np.sqrt(len2)[:,None],axis=1)
            re=98000.-self.b[j,3]/100.
            a=np.maximum(1.,(uv+re*perp/np.sqrt(denom))/np.sqrt(len2))
            dist=np.linalg.norm(u-a[:,None]*dd,axis=1)-a*re+800.
            oldcost=np.minimum(oldcost,dist)
        return oldcost.reshape(shape)
    def witness(self,x,h):
        if self.initial.witness(x,h):return True
        d=100*x+old.M-old.O
        # Select a tentative contact station/scale in floating point.
        # The final strict comparison uses integer units 1e-7 times denominator 4096.
        errcell=old.ceilnorm if hasattr(old,'ceilnorm') else None
        from math import isqrt
        diag=isqrt(3*h*h)
        if diag*diag<3*h*h:diag+=1
        for t in self.tt:
            _,js=self.tree.query(O+t*(x-O),k=3)
            for j in np.atleast_1d(js):
                br=self.br[j];uu=d/100.;w=br/100.;m=np.linalg.norm(w)
                b=98000.-self.b[j,3]/100.;uv=np.dot(uu,w)/m;perp=np.linalg.norm(uu-uv*w/m)
                aa=max(1.,(uv+b*perp/np.sqrt(max(.00001,m*m-b*b)))/m)
                nt=max(1,min(4096,round(4096/aa)))
                # |t d-b| + t hdiag + eb < B-t(R-s), with t=nt/4096.
                cutoff=4096*(9800000-int(self.b[j,3]))-nt*100*(800+diag)
                if cutoff<=0:continue
                v=[nt*int(d[k])-4096*int(br[k]) for k in range(3)]
                if sum(a*a for a in v)<cutoff*cutoff:return True
        return False
def deficit_set(x,ds,c,g):
    pp=x+R*ds
    return np.column_stack([c.deficit(pp),g.deficit(pp)])
def critical(x,c,g,n):
    ds=old.normals(n);v=deficit_set(x,ds,c,g);offs=[];worst=[]
    for k,sites in enumerate((c,g)):
        chosen=[]
        for j in np.argsort(v[:,k])[::-1]:
            if all(np.dot(ds[j],u)<.994 for u in chosen):chosen.append(ds[j])
            if len(chosen)>=8:break
        out=[]
        for u in chosen:
            a=dirs(np.cross(u,[0,0,1]) if abs(u[2])<.85 else np.cross(u,[1,0,0]))
            b=np.cross(u,a)
            def unit(y):return dirs(u+y[0]*a+y[1]*b)
            def obj(y):return -sites.deficit((x+R*unit(y))[None,:])[0]
            f=minimize(obj,np.zeros(2),method='Nelder-Mead',options={'initial_simplex':np.array([[0,0],[.016,0],[0,.016]]),'maxiter':38,'xatol':2e-5})
            out.append((-f.fun,unit(f.x)))
        out.sort(key=lambda t:-t[0]);worst.append(out[0][0]);offs.extend([u for v,u in out])
    return worst,np.array(offs)
def records(x,c,g):
    def rec(aa,r):
        z=aa.shape
    # Subdividing the physical closed ball covers every point, including the interior.
    return {'world_center_1e5_from_M':x.tolist(),
            'core_cover':old.covers(x,c,hmin=50),
            'Gamma_cover':old.covers(x,g,hmin=50)}
def main():
    c,gg=old.setup();g=Cones(gg);doc=json.loads(next(Path('intake').glob('physical-opening-candidates-*.json')).read_text())
    result=Path('result');result.mkdir(exist_ok=True)
    start=np.array([x for x,sc in doc['coarse_to_fine_sites'][-1]],float)
    start=np.vstack([start,[41500,182000,-124500],[36953,188185,-119679]])
    # The radial direction toward a real nearby core site is a necessary constraint
    # even if an angle grid misses the direction of the obstruction.
    cxyz=np.unique(np.vstack([p for p,_,_ in c.bank]),axis=0);ct=cKDTree(cxyz)
    allres=[];out=[]
    for i,x0 in enumerate(start):
        if any(np.linalg.norm(x0-z)<950 for z in out):continue
        out.append(x0.copy());x=x0.copy()
        ds=old.normals(48)
        for k in range(3):
            p,extra=critical(x,c,g,1024 if k==0 else 450)
            if i<2:print('true_cone_profile',i,k,x.tolist(),p,flush=True)
            ds=np.vstack([ds,extra])
            _,ids=ct.query(x,k=5);ds=np.vstack([ds,dirs(cxyz[ids]-x)])
            def obj(q):
                ww=deficit_set(q,ds,c,g)
                mincore=ct.query(q)[0]
                return max(ww.max(),49000-mincore)
            f=minimize(obj,x,method='Nelder-Mead',options={'initial_simplex':np.vstack([x,x+np.eye(3)*[220,340,180][k]]),'xatol':2.,'fatol':2.,'maxiter':58})
            x=f.x
        x=np.rint(x).astype('int64');last,extra=critical(x,c,g,4200)
        row={'x':x.tolist(),'final_actual_station_signed_deficits':last,'nearest_true_core_sample_distance':float(ct.query(x)[0])}
        if max(last)<0:row.update(records(x,c,g))
        allres.append(row)
        print('true_visibility_cone_candidate',json.dumps(row,separators=(',',':')),flush=True)
        if row.get('core_cover',[False])[0] and row.get('Gamma_cover',[False])[0]:break
    (result/'true-rays-complete-opening-verification.json').write_text(json.dumps(allres,indent=1)+'\n')
if __name__=='__main__':main()
