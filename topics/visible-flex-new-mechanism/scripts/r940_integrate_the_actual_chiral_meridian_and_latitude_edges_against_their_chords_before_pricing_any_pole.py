"""Use the same true velocity for both attained polar worlds and adapt each path panel against its own chord and chord subdivisions."""
import json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial.distance import cdist
from r940_recover_a_smooth_positive_material_chart_from_two_full_disk_elliptic_maps_of_the_attained_fourteenth_polar_cap import mesh,ContactSupport,IntegralClock,TAU
from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import sphere_fields,sphere
def raw(S,C,xs,a,b,w,z,t):
    p=a+(b-a)*t;v0=w+(z-w)*t;bd=S.boundary(p);h=v0*v0*(np.pi/2-bd['b'])
    q=bd['b']+h;X=bd['X'].copy();V=bd['Xphi'][1]*(b-a)[:,None]
    pos=h>0
    if pos.any():
        ii=np.flatnonzero(pos);sec={k:g[ii] if isinstance(g,np.ndarray) and g.shape[0]==len(q) else g for k,g in bd.items()}
        # Only X,N,k,q,C,bp,bpp enter this support call. C has derivative-index first.
        sec['C']=bd['C'][:,ii]
        P,N,R,e,f=S.world(p[ii],h[ii],sec)
        dl=(1-v0[ii]**2)*bd['bp'][ii]*(b[ii]-a[ii])+2*v0[ii]*(z[ii]-w[ii])*(np.pi/2-bd['b'][ii])
        da=np.cos(q[ii])*(b[ii]-a[ii]);X[ii]=P
        V[ii]=(R[:,0]*dl+R[:,1]*da)[:,None]*e+(R[:,1]*dl+R[:,2]*da)[:,None]*f
    Y=X-C.O;r=np.linalg.norm(Y,axis=1);om=Y/r[:,None];az=np.arctan2(om[:,1],om[:,0]);el=np.arcsin(np.clip(om[:,2],-1,1))
    _,ev,ep=sphere(az,el);G=sphere_fields(az,el,C)[:,:3]@xs.T
    ans=[];spd=[]
    for j in range(len(xs)):
        psi=G[:,0,j];g=ev*G[:,1,j,None]+ep*G[:,2,j,None];den=1+psi*r
        dv=psi*(om*V).sum(axis=1)+(g*V).sum(axis=1)
        ans.append(C.O+Y/den[:,None]);spd.append(np.linalg.norm(V/den[:,None]-Y*(dv/den**2)[:,None],axis=1))
    return np.stack(ans,axis=1),np.stack(spd,axis=1)
def integrate(S,C,xs,edges,lo,hi,ids,tol):
    nedge=len(edges);length=np.zeros((nedge,len(xs)));tot=0;unresolved=0
    x4,w4=leggauss(4);x8,w8=leggauss(8);nodes=np.r_[0.,.5,1.,(x4+1)/2,(x8+1)/2]
    for depth in range(19):
        ids2=[];lo2=[];hi2=[]
        for ii in range(0,len(ids),40):
            ix=ids[ii:ii+40];l=lo[ii:ii+40];h=hi[ii:ii+40];n=len(ix);sz=len(nodes)
            e=np.repeat(edges[ix],sz,axis=0);at=(l[:,None]+(h-l)[:,None]*nodes).ravel()
            X,V=raw(S,C,xs,*e.T,at);X=X.reshape(n,sz,len(xs),3);V=V.reshape(n,sz,len(xs))
            ch=np.linalg.norm(X[:,1]-X[:,0],axis=2)+np.linalg.norm(X[:,2]-X[:,1],axis=2)
            q4=np.einsum('jnk,n->jk',V[:,3:7],w4)*(h-l)[:,None]/2
            q8=np.einsum('jnk,n->jk',V[:,7:],w8)*(h-l)[:,None]/2
            diff=np.maximum(ch-q8,abs(q8-q4)).max(axis=1)
            ok=diff<tol*(h-l)+2e-10
            if depth==18:unresolved+=int((~ok).sum());ok[:]=True
            np.add.at(length,ix[ok],np.maximum(q8[ok],ch[ok]));bad=~ok;mid=(l+h)/2
            ids2.extend(np.repeat(ix[bad],2));lo2.extend(np.c_[l[bad],mid[bad]].ravel());hi2.extend(np.c_[mid[bad],h[bad]].ravel());tot+=n
        if not ids2:break
        ids=np.asarray(ids2,int);lo=np.asarray(lo2);hi=np.asarray(hi2)
    return length,tot,unresolved
def go(S,C,Xall,xs,nr,n,tol,off):
    az=(np.arange(n)+off)*TAU/n;w=np.sqrt(np.arange(nr+1)/nr)
    edges=[];start=[];end=[]
    for m in range(nr):
        for j in range(n):
            i=m*n+j;start.extend((i,i));end.extend((m*n+(j+1)%n,min(i+n,nr*n)))
            edges.extend(((az[j],az[j]+TAU/n,w[m],w[m]),(az[j],az[j],w[m],w[m+1])))
    edges=np.array(edges);start,end=np.array(start),np.array(end)
    ids=[];lo=[];hi=[]
    for i,(a,b,v,z) in enumerate(edges):
        spl=[0,1e-7,1e-5,.001,.03,1] if v==0 and z>0 else [0,1]
        ids.extend([i]*(len(spl)-1));lo.extend(spl[:-1]);hi.extend(spl[1:])
    lens,total,bad=integrate(S,C,xs,edges,np.array(lo),np.array(hi),np.array(ids),tol)
    ars=S.boundary(az)['parameter'];tests=[]
    for j,xt in enumerate(Xall):
        X,f,s,u,bd=mesh(S,C,xt,n,nr,off);length=lens[:,j];wt=coo_matrix((np.r_[length,length],(np.r_[start,end],np.r_[end,start])),shape=(len(X),len(X))).tocsr()
        paths=dijkstra(wt,directed=False,indices=np.arange(n))
        dist=paths.min(axis=0);chord=cdist(X,X[:n]).max(axis=1);eps=(chord**2-dist**2)/(chord**2+dist**2)
        pmin=int(np.argmin(eps));ar=np.arange(193)*TAU/193;xx=S.X(ar);best=(-1.,)
        for i in range(n):
            sep=ars-ars[i];ch=np.linalg.norm(xx[None,:,:]-S.X(ar[None,:]+sep[:,None]),axis=2)
            hi=ch.max(axis=1);ds=paths[i,:n];ee=np.divide(hi**2-ds**2,hi**2+ds**2,out=np.zeros(n),where=(hi+ds)>0);ee[i]=-1;idx=ee.argmax()
            if ee[idx]>best[0]:best=(float(ee[idx]),i,int(idx),float(hi[idx]),float(ds[idx]),float(sep[idx]),float(ar[ch[idx].argmax()]))
        tests.append(dict(min_edge_excess=float((length-np.linalg.norm(X[start]-X[end],axis=1)).min()),apex=[float(chord[-1]),float(dist[-1]),float(eps[-1])],
          min_on_nodes=[pmin,float(chord[pmin]),float(dist[pmin]),float(eps[pmin])],passes=int(np.sum(eps<=0)),boundary_pair=best))
    return dict(grid=[nr,n],panels=total,unresolved=bad,tolerance=tol,tests=tests)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    x0=np.load(f('attained-physical-reciprocal-radius-material-clock-and-comparison-spd.npz'))['coefficients']
    x1=np.load(f('complete-physical-dirichlet-cap-and-invertible-material-chart.npz'))['x']
    S=ContactSupport(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    C=IntegralClock(S,{**cfg,'velocity_width':.08});rows=[]
    for nr,n,tol in cfg['adaptive_routes']:
        rows.append(go(S,C,[x0,x1],np.stack((x0[:63],x1[:63])),nr,n,tol,.317))
        (out/'actual-curved-edge-and-boundary-pair-tests-on-two-physical-caps.json').write_text(json.dumps(rows))
        print(json.dumps(rows[-1]),flush=True)
if __name__=='__main__':main()
