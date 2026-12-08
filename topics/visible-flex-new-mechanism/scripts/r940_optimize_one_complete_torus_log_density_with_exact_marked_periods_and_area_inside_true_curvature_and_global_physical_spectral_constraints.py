"""Design an intrinsic target with prescribed marked periods and area under both full tensor inequalities."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack

def grid(n,offset=.5):
    i,j=np.indices((n,n))
    return (np.column_stack((i.ravel(),j.ravel()))+offset)/n

def basis(q,k):
    a=2*np.pi*(q@k.T)
    return np.column_stack((np.cos(a),np.sin(a)))

def price(k,H,A,c,sites,G,ng,ngk,r):
    zgrid=grid(ng);zb=basis(zgrid,k)
    j=np.exp(zb@c);Z=float(np.mean(j))
    mean=(j/j.sum())@zb
    zs=basis(sites,k);lam=A*np.exp(zs@c)/Z
    L=np.linalg.cholesky(np.linalg.inv(H));Q=np.linalg.inv(L)
    ev=np.linalg.eigvalsh(Q@G@Q.T)/lam[None,:,None]
    lo,hi=ev[...,0].min(axis=0),ev[...,1].max(axis=0)
    zc=basis(grid(ngk),k);l=A*np.exp(zc@c)/Z
    alpha=(2*np.pi)**2*np.einsum('ia,ab,ib->i',k,H,k)
    zf=zc*np.tile(alpha,2)
    f=zf@c;scaled=.5*r*r*f/l
    Kjac=.5*r*r*(zf-f[:,None]*(zc-mean))/l[:,None]
    return dict(Z=Z,mean=mean,lo=lo,hi=hi,logJ=zs-mean,curvature=scaled,cjac=Kjac,
                epsilon=float(max(np.max(hi-1),np.max(1-lo))),diameter_radius=r)

def dual(k,H,c,n=40,sg=None):
    z=basis(grid(n),k);alpha=(2*np.pi)**2*np.einsum('ia,ab,ib->i',k,H,k)
    sg=np.sign((z*np.tile(alpha,2))@c) if sg is None else sg
    cell=np.sinc(k[:,0]/n)*np.sinc(k[:,1]/n)
    derivative=.25*np.mean(sg[:,None]*z,axis=0)*np.tile(cell*alpha,2)
    return float(derivative@c),derivative,sg

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    d=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    e=np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz')
    G,z=d['gram'],d['sites'];r=float(d['cap'])/10
    h=e['H'][0];h=h/np.sqrt(np.linalg.det(h));a,b=map(float,h[0])
    H=np.array([[a,b],[b,(1+b*b)/a]])
    A=float(np.mean(np.sqrt(np.linalg.det(G[0,-1147:]))))
    k=np.array([(i,j) for i in range(6) for j in range(-5,6) if i>0 or j>0],int)
    B=basis(z,k)
    # Approximate material density from actual tensors; the zero Fourier mode is fixed by area.
    rhs=.5*np.mean(np.linalg.slogdet(G)[1],axis=0)
    c=np.linalg.lstsq(B,rhs-rhs.mean(),rcond=1.e-8)[0]
    u0=c.copy();sg=None;history=[];strong=4*np.pi*1.02
    def merit(val,mass):
        return val['epsilon']+18*max(0.,np.max(abs(val['curvature']))-.90)+14*max(0.,1.-mass/strong)
    for it in range(25):
        val=price(k,H,A,c,z,G,53,73,r)
        mass,dM,sg=dual(k,H,c,sg=sg)
        K,J=val['curvature'],val['cjac'];hi,lo=val['hi'],val['lo'];L=val['logJ']
        row=dict(iteration=it,epsilon=val['epsilon'],curvature=float(np.max(abs(K))),positive_mass=mass)
        history.append(row)
        np.savez_compressed(out/'fixed-harmonic-class-complete-fourier-torus-log-density.npz',
                            frequencies=k,coefficients=c,H=H,area=A,normalizer=val['Z'],signs=sg.astype(np.int8),r=r)
        (out/'actual-torus-conformal-metric-design.json').write_text(json.dumps(history,indent=2)+'\n')
        print('complete intrinsic target',row,flush=True)
        kh=np.unique(np.r_[np.argsort(K)[:350],np.argsort(K)[-350:]])
        ph=np.argsort(-hi)[:850];pl=np.argsort(lo)[:850]
        def append(mat,extra):
            return np.column_stack((mat,np.broadcast_to(extra,(len(mat),3))))
        rows=[append(-hi[ph,None]*L[ph],[-1,0,0]),append(lo[pl,None]*L[pl],[-1,0,0]),
              append(J[kh],[0,-1,0]),append(-J[kh],[0,-1,0]),append(-dM[None]/strong,[0,0,-1])]
        bvec=np.r_[1-hi[ph],lo[pl]-1,.90-K[kh],.90+K[kh],mass/strong-1]
        caps=np.tile(.018/(1+np.linalg.norm(k,axis=1)),2)
        opt=linprog(np.r_[np.zeros(len(c)),1.,18.,14.],A_ub=np.vstack(rows),b_ub=bvec,
                    bounds=[(-x,x) for x in caps]+[(0,None)]*3,method='highs')
        if not opt.success:break
        step=opt.x[:-3];before=merit(val,mass);best=(before,None)
        for t in [1.,.5,.25,.125,.0625,.03125]:
            x=c+t*step;v=price(k,H,A,x,z,G,53,73,r);m,_,_=dual(k,H,x,sg=sg);value=merit(v,m)
            if value<best[0]-1.e-10:best=value,x
        if best[1] is None:break
        c=best[1]
    val=price(k,H,A,c,z,G,117,151,r)
    mass,_,_=dual(k,H,c,sg=sg)
    np.savez_compressed(out/'fixed-harmonic-class-complete-fourier-torus-log-density.npz',
                        frequencies=k,coefficients=c,H=H,area=A,normalizer=val['Z'],signs=sg.astype(np.int8),r=r)
    final=dict(history=history,epsilon=val['epsilon'],scaled_K=float(np.max(abs(val['curvature']))),
               positive_gauss_dual=mass,marked_H=H.tolist(),area=A)
    (out/'actual-torus-conformal-metric-design.json').write_text(json.dumps(final,indent=2)+'\n')
    print('actual physical spectra and intrinsic requirements',json.dumps({a:b for a,b in final.items() if a!='history'}),flush=True)

if __name__=='__main__':main()
