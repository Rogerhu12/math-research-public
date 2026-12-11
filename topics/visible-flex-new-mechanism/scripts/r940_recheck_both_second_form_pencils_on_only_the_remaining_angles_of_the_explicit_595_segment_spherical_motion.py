"""Use both original-form pencils and correlate the two integral polynomials on the actual connected path."""
import json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebval,chebder
from numba import njit
from flint import ctx
import r940_close_the_positive_principal_curvature_window_by_the_two_by_two_original_metric_pencil_on_the_true_spherical_mass_path as pencil
stage,sample,mass=pencil.stage,pencil.sample,pencil.mass

class Univariate:
    def __init__(self,coeff,err):
        self.c=coeff;self.dc=chebder(coeff);self.err=err
        deg=np.arange(len(coeff),dtype=float)
        assert len(coeff)<=64 and np.sum(abs(coeff))<2000
        self.second=(1+1e-12)*((deg**2*(deg**2-1)/3)@abs(coeff))+2e-7
    def linear(self,x,y,dx,dy):
        # No derivative of the unknown quadrature remainder is used.
        T=np.array([float((mass.dy(float(np.clip(x,-1,1))).acos()*j).cos().mid()) for j in range(len(self.c))])
        return self.c@T,np.array([self.dc@T[:len(self.dc)],0.]),self.err+.5*self.second*dx**2+2e-7+4e-6*dx

@njit
def whole(xx,vv,idx,ms,tc,tw,L,H,n):
    rem=[];marg=np.full(3,1e9);h=np.pi/n
    qp=min(10.,1/max(1e-16,-L))-2e-8;qm=min(10.,1/max(1e-16,H))-2e-8
    for i in range(len(idx)):
        x=np.empty((6,2))
        for k in range(6):
            lo=1e9;hi=-1e9
            for pos in idx[i]:
                z=xx[pos,k]+tc*vv[pos,k];v=tw*abs(vv[pos,k]);lo=min(lo,z-v);hi=max(hi,z+v)
            er=9*h*h*ms[k]+2.1e-9;x[k,0]=lo-er;x[k,1]=hi+er
        raw=stage.signed_curv(x);pos=max(qp-raw[0],pencil.lower(x,qp))
        star=1/raw[2]+L-2e-8
        for k in range(3,6):
            v=x[k,0];x[k,0]=-x[k,1];x[k,1]=-v
        neg=max(qm-raw[1],pencil.lower(x,qm))
        marg[0]=min(marg[0],pos);marg[1]=min(marg[1],neg);marg[2]=min(marg[2],star)
        if min(pos,neg,star)<=0:rem.append(i)
    return np.array(rem,dtype=np.int64),marg

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=144
    get=lambda s:np.load(next(root.rglob(s)))
    data=get('explicit-596-physical-rows-for-the-new-affine-segments.npz');old=get('continuous-normal-radius-with-exact-two-steiner-integrals-on-the-connected-physical-spheres.npz')
    axes=get('analytic-reciprocal-sphere-6-0.npz')['axes'];coeff=data['coeff'];ref=[mass.dy(x) for x in data['reference']];delta=float(data['offset'])
    inp=mass.build_samples(axes,coeff);R=q['radius'];oldruns=old['unresolved_runs'];windows=old['windows'];levels=q['levels'];split=q['split'];tiny=mass.WorldGrid.axes(None,192,False,False)
    assert len(windows)==595*4 and R==.82483
    rules={};summary=[];left=[];params=[];overall=np.full(3,1e9)
    for j in np.unique(oldruns[:,0]):
        j=int(j);sub=oldruns[oldruns[:,0]==j]
        c=[old[k+str(j)] for k in ('A','M')];er,n,k=old['errors'+str(j)];err=min(er,1.4e-7+er*(3+np.log(k)+1e-8)/(2*k)+2e-8)
        ps=[Univariate(x,err) for x in c];X=inp[:,:,j];T=inp[:,:,j+1]-X;mx,mt=[mass.bounds(mass.grid(v,tiny),96) for v in (X,T)]
        ids=[];todo=[]
        for b in np.unique(sub[:,1]):
            a,h=windows[4*j+b,1:3];assert np.array_equal(windows[4*j+b,:3],[j,a,h]);coarse=pencil.parent.parents(sub[sub[:,1]==b],levels[0])
            for k in range(split):
                t=a+(k+.5)*(h-a)/split;tw=(h-a)/(2*split)+3e-12
                L,H,E=stage.inverse_bounds(ps,2*t-1,0.,2*tw+1e-10,0.,R,ref,delta);assert E>0
                ids.append(len(params));params.append([j,b,t,tw,L,H,E]);todo.append(coarse)
        for n in levels:
            if not ids:break
            if n>levels[0]:
                nexts=[]
                for cs in todo:
                    a=2*(cs//n);b=2*(cs%n);nexts.append(np.stack([(a+k)*2*n+b+l for k in (0,1) for l in (0,1)],1).ravel())
                todo=nexts
            if n not in rules:rules[n]=mass.WorldGrid.axes(None,2*n,False,False)
            allc=np.unique(np.concatenate(todo));a=allc//(2*n);b=allc%(2*n)
            corners=np.stack([(a+k)*2*n+(b+l)%(2*n) for k in (0,1) for l in (0,1)],1)
            vert,iv=np.unique(corners.ravel(),return_inverse=True);iv=iv.reshape(-1,4)
            xx,vv=[sample.sparse_grid(rules[n],vert,v,n) for v in (X,T)]
            visit=sum(map(len,todo));new=[];keep=[];marg=np.full(3,1e9)
            for i,cs in zip(ids,todo):
                _,_,t,tw,L,H,_=params[i];idx=iv[np.searchsorted(allc,cs)]
                bad,z=whole(xx,vv,idx,mx+(abs(t)+tw)*mt+1e-8,t,tw,L,H,n);marg=np.minimum(marg,z)
                if len(bad):new.append(i);keep.append(cs[bad])
            ids,todo=new,keep;summary.append([j,n,visit,len(ids),sum(map(len,todo)),*marg])
            if not ids:overall=np.minimum(overall,marg)
        for i,cs in zip(ids,todo):
            cs=np.sort(cs);st=np.r_[0,np.flatnonzero(np.diff(cs)!=1)+1];ed=np.r_[st[1:],len(cs)]
            left.extend([j,i,n,int(cs[a]),int(b-a)] for a,b in zip(st,ed))
        if j%12==0 or j==np.max(oldruns[:,0]):
            print('BOTH ORIGINAL PENCILS ON ACTUAL 595-SEGMENT SPHERES',j,len(params),len(left),sum(x[-1] for x in left),overall,flush=True)
            np.savez_compressed(out/'both-principal-form-pencils-on-the-connected-physical-sphere-motion.npz',radius=R,remaining=left,history=summary,parameters=params)
    print('TWO SIGNED PENCILS AND STAR THROUGHOUT THE NEW PHYSICAL MOVIE',R,len(params),sum(x[-1] for x in left),flush=True)
if __name__=='__main__':main()
