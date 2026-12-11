"""Prove regularity of the actual implicit parallel by enclosing its two signed principal curvatures on S²."""
from pathlib import Path
import sys,json
import numpy as np
from numba import njit
from flint import ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass
from r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie import outward,add,sub,mul,sq,scale

@njit
def sqrt_iv(x):
    return outward(np.sqrt(max(0.,x[0])),np.sqrt(max(0.,x[1])))
@njit
def reciprocal(x):
    assert x[0]>0
    return outward(1/x[1],1/x[0])
@njit
def ab(x):return max(abs(x[0]),abs(x[1]))
@njit
def signed_curv(x):
    U,g,h,a,b,c=x[0],x[1],x[2],x[3],x[4],x[5]
    u2=sq(U);w2=add(u2,add(sq(g),sq(h)));w=sqrt_iv(w2)
    if U[0]<=.03 or w[0]<=.03:return (1e5,1e5,1e5)
    F=mul(U,reciprocal(w));fmax=min(1.,F[1])+1e-12
    # Congruence comparison before the sharper trace/determinant enclosure.
    rad=np.hypot(ab(sub(a,c)),2*ab(b))+1e-11
    pos=max(0.,.5*(a[1]+c[1]+rad))*fmax+1e-9
    neg=max(0.,.5*(-a[0]-c[0]+rad))*fmax+1e-9
    x1=add(mul(u2,add(a,c)),add(mul(a,sq(h)),mul(c,sq(g))))
    tr=mul(sub(x1,scale(mul(b,mul(g,h)),2.)),mul(F,reciprocal(w2)))
    det=mul(sq(sq(F)),sub(mul(a,c),sq(b)))
    disc=sqrt_iv(sub(sq(tr),scale(det,4.)))[1]
    pos=min(pos,max(0.,.5*(tr[1]+disc))+1e-9);neg=min(neg,max(0.,.5*(-tr[0]+disc))+1e-9)
    return pos,neg,w[1]+1e-9

@njit
def grids(A,T,V,n):
    h=np.pi/n
    bank=np.empty((3,n,2*n,6,2))
    for j,X in enumerate((A,T,V)):
        M=np.zeros(6)
        for v in range(6):M[v]=(np.max(np.abs(X[v]))+2e-10)/(1-6*h)+2e-9
        for i in range(n):
            for k in range(2*n):
                for v in range(6):
                    a=X[v,i,k];b=X[v,i+1,k];c=X[v,i,(k+1)%(2*n)];d=X[v,i+1,(k+1)%(2*n)]
                    er=9*M[v]*h*h+1e-9
                    bank[j,i,k,v,0]=min(a,b,c,d)-er;bank[j,i,k,v,1]=max(a,b,c,d)+er
    return bank

@njit
def check(bank,params):
    n=bank.shape[1];out=np.empty((len(params),4));x=np.empty((6,2))
    for s in range(len(params)):
        a,b,c,d,sl,sh,dl,dh=params[s];pm=0.;nm=0.;wm=0.
        for i in range(n):
            for j in range(2*n):
                for k in range(6):
                    y=add(bank[0,i,j,k],add(mul(bank[1,i,j,k],(a-1e-12,b+1e-12)),mul(bank[2,i,j,k],(c-1e-12,d+1e-12))))
                    x[k,0],x[k,1]=y
                pp,nn,ww=signed_curv(x);pm=max(pm,pp);nm=max(nm,nn);wm=max(wm,ww)
        rr=min(sl/max(pm,1e-15)+dl,sl/max(nm,1e-15)-dh,sl/wm+dl)-1e-8
        out[s]=np.array([pm,nm,wm,rr])
    return out

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=160
    source=np.load(next(base.rglob('complete-three-integral-contact-corrected-spherical-motion.npz')))
    data=np.load(next(base.rglob('analytic-reciprocal-sphere-6-0.npz')))
    state=np.load(next(base.rglob('global-two-moment-inverse-and-regular-parallel-boxes.npz')));rows=state['records']
    samples=mass.build_samples(data['axes'],np.vstack((source['coeff'],source['donor'])));assert np.all(rows[:,5]>0)
    paid=np.copy(rows[:,-1]);facts=[];target=cfg['radius']
    def save():
        np.savez_compressed(out/'signed-curvature-and-star-radii-on-the-complete-mass-root.npz',radii=paid,facts=np.array(facts),records=rows)
    for j in range(16):
        ids=np.flatnonzero((rows[:,0]==j)&(paid<=target))
        if not len(ids):continue
        # At every fixed knot segment coarse groups enclose the union of all live boxes.
        for width,n in cfg['levels']:
            if not len(ids):break
            ns=int(n);I=mass.WorldGrid.axes(None,2*ns,False,False)
            X=mass.grid(samples[:,:,j],I);T=mass.grid(samples[:,:,j+1]-samples[:,:,j],I);V=mass.grid(samples[:,:,-1],I)
            bank=grids(X,T,V,ns);groups={}
            for k in ids:
                row=rows[k];key=(int(np.floor((row[1]+1e-11)/width)),int(np.floor((row[3]+1e-11)/width)))
                groups.setdefault(key,[]).append(k)
            params=[]
            for group in groups.values():
                z=rows[group];params.append([z[:,1].min(),z[:,2].max(),z[:,3].min(),z[:,4].max(),z[:,7].min(),z[:,8].max(),z[:,9].min(),z[:,10].max()])
            res=check(bank,np.array(params))
            for ii,group in enumerate(groups.values()):
                pp,nn,ww,rr=res[ii]
                for k in group:
                    # Per-box scale and offset keep their own actual range.
                    r=rows[k];rad=min(r[7]/max(pp,1e-15)+r[9],r[7]/max(nn,1e-15)-r[10],r[7]/ww+r[9])-1e-8
                    paid[k]=max(paid[k],rad)
                facts.append([j,ns,*params[ii],pp,nn,ww,rr])
            ids=ids[paid[ids]<=target];save()
            print('SIGNED SPHERE SECTOR',j,ns,len(params),len(ids),float(min(paid[rows[:,0]==j])),flush=True)
    print('FULL STRICT SIGNED PARALLEL REGULARITY',len(rows),sum(paid<=0),sum(paid<=target),np.min(paid),np.quantile(paid,[0,.01,.1,.5,1]).tolist(),flush=True);save()
if __name__=='__main__':main()
