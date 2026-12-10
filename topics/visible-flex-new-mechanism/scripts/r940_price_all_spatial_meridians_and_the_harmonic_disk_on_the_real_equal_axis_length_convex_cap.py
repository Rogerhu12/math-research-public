"""Use one position-preserving spatial chart on the completed positive cap. Measure all meridian path lengths, the actual finite Dirichlet matrix and the full harmonic-coordinate metric."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.special import betaln,betainc
from r940_register_and_price_the_whole_elliptic_belt_and_rolling_cap_by_one_global_spatial_ray_map import Complete,invU,sphere,unit,vecdot
from r940_complete_mutually_supported_elliptic_meridians_with_boundary_only_contact_and_close_their_actual_lengths import BoundaryOnly,Controls

class Actual(Complete):
    def __init__(self,data,c):
        self.S=BoundaryOnly(data,float(c['r']),*c['profile']);self.C=Controls(int(c['radial']),int(c['modes']));self.coef=c['coefficients'].copy()
        self.waist=data['waist'] if 'waist' in data else None
        self.N=len(data['world']);self.th=np.arange(self.N+1)*2*np.pi/self.N;X=self.S.co[0](self.th);self.azi=np.unwrap(np.angle(X[:,0]+1j*X[:,1]))
        self.latnormal=np.arcsin(unit(np.cross(self.S.co[0](self.th,1),self.S.co[1](self.th)))[:,2])
        assert np.diff(self.azi).min()>0

def start_angle(W,u):
    if W.waist is None:return invU(u)[0]
    a,b,c=W.waist;ib=1-np.exp(betaln(a+.5,b)-betaln(a,b));ia=np.exp(betaln(a,b+.5)-betaln(a,b));scale=.8845/(ia-ib)
    t=W.th[:-1];rho=c+scale*betainc(a,b,np.sin(t)**2);h=np.fft.rfft(rho)/len(rho);mean=h[0].real;k=np.arange(1,2*int(a+b)+1);ck=2*h[k]/(1j*k)
    def arc(t):return mean*t+np.real((np.exp(1j*np.outer(t,k))-1)@ck)
    goal=mean*u;v=np.interp(goal,np.r_[arc(t),2*np.pi*mean],W.th)
    for _ in range(3):v-=(arc(v)-goal)/(c+scale*betainc(a,b,np.sin(v)**2))
    return v

def triangulate(n,m):
    tri=[];top=n*m
    for i in range(m):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n
            if i==m-1:tri.append([a,b,top])
            elif (i+j)%2:tri.extend(([a,b,b+n],[a,b+n,a+n]))
            else:tri.extend(([a,b,a+n],[b,b+n,a+n]))
    return np.array(tri)

def mesh_world(W,n,m):
    u=np.arange(n)*2*np.pi/n;t=start_angle(W,u);edge=W.S.co[0](t);z=edge[:,0]+1j*edge[:,1];ph0=u+np.angle(z*np.exp(-1j*u))
    rings=[];norms=[];speeds=[];res=[];angles=[];supports=[];prev=None;curv=[];worst=[]
    for s in np.arange(m)/m:
        sm=s**3*(10-15*s+6*s*s);ds=30*s*s*(1-s)**2
        ph=ph0+sm*(u-ph0);phs=ds*(u-ph0);th,b,normal=W.rimray(ph)
        P=W.S.co[0](th);d=W.S.co[0](th,1);xy=P[:,0]+1j*P[:,1];dxy=d[:,0]+1j*d[:,1];R=abs(xy);dR=(dxy/xy).real*R
        bl=(R*d[:,2]-P[:,2]*dR)/vecdot(P,P)/(dxy/xy).imag
        lat=(1-s)*b+s*np.pi/2;vs=np.pi/2-b+(1-s)*bl*phs
        ray,e,v=sphere(ph,lat);rs=np.cos(lat)[:,None]*phs[:,None]*e+vs[:,None]*v
        if s==0:
            X=P;N=normal;er=np.zeros(n);ub,E=W.S.rim(np.arctan2(N[:,1],N[:,0]));K=1/np.linalg.eigvalsh(E['R'])
        else:
            X,N,K,er=W.find_cap(ray,e,v,prev if prev is not None else normal,55)
            ids=np.flatnonzero(er>5e-7)
            if len(ids):
                guess=unit((1-s)*normal[ids]+s*np.array([0.,0.,1.]))
                x2,n2,k2,r2=W.find_cap(ray[ids],e[ids],v[ids],guess,90);use=r2<er[ids];j=ids[use]
                X[j],N[j],K[j],er[j]=x2[use],n2[use],k2[use],r2[use]
        if s>0 and (er>5e-7).any():
            bad=np.flatnonzero(er>5e-7);keep=W.S.temp;prevmax=float(er[bad].max())
            cand=unit(ray[bad]+normal[bad])
            for temp in [max(keep,.0003),max(keep,1e-5),max(keep,6e-7),keep]:
                W.S.temp=temp
                try:fx,fn,fk,fr=W.find_cap(ray[bad],e[bad],v[bad],cand,65)
                finally:W.S.temp=keep
                cand=fn
            good=fr<er[bad];ix=bad[good];X[ix],N[ix],K[ix],er[ix]=fx[good],fn[good],fk[good],fr[good]
            worst.extend([(float(er[ii]),float(s),int(ii),float(prevmax)) for ii in bad])
        den=vecdot(ray,N);rho=vecdot(ray,X);rhos=-rho*vecdot(rs,N)/den
        speeds.append(np.linalg.norm(rhos[:,None]*ray+rho[:,None]*rs,axis=1))
        rings.append(X);norms.append(N);prev=N;res.extend(er);curv.extend(abs(K).max(axis=1));supports.extend(vecdot(X,N));angles.append(np.stack((ray[:,0],ray[:,1],ray[:,2]),1))
    pole=np.array([[0.,0.,1.]]);X,h,N,E,V,R=W.support(pole);z=X[0,2]
    terminal=np.pi/2-W.rimray(u)[1];speeds.append(z*terminal)
    G=np.array(speeds);L=(.5*(G[0]+G[-1])+G[1:-1].sum(axis=0))/m
    return (np.vstack([*rings,X]),np.vstack([*norms,N]),np.vstack([*angles,pole]),triangulate(n,m),L,
            dict(worst_queries=sorted(worst,reverse=True)[:5],inverse_max=float(max(res)),misses=int(np.sum(np.array(res)>5e-7)),min_support=float(min(supports)),max_abs_k=float(max(curv))))
def stiffness(X,tri):
    d1=X[tri[:,1]]-X[tri[:,0]];d2=X[tri[:,2]]-X[tri[:,0]];g=np.stack((vecdot(d1,d1),vecdot(d1,d2),vecdot(d1,d2),vecdot(d2,d2)),axis=1).reshape(-1,2,2)
    wedge=(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0]) if X.shape[1]==2 else np.linalg.norm(np.cross(d1,d2),axis=1)
    a=np.abs(wedge)*.5
    if a.min()<1e-18:raise ValueError(f'physical zero-area triangle {a.argmin()} with area {a.min()}')
    adj=g[:,::-1,::-1].copy();adj[:,0,1]*=-1;adj[:,1,0]*=-1
    A=adj/(4*a[:,None,None]);B=np.array([[-1.,-1.],[1,0],[0,1]]);K=B@A@B.T
    i=np.broadcast_to(tri[:,:,None],K.shape);j=np.broadcast_to(tri[:,None,:],K.shape)
    return coo_matrix((K.ravel(),(i.ravel(),j.ravel())),shape=(len(X),len(X))).tocsc(),g,a
def solve_maps(X,tri,n,m):
    u=2*np.pi*np.arange(n)/n
    modes=np.concatenate([np.stack((np.cos(k*u),np.sin(k*u)),axis=1) for k in range(1,7)],axis=1)
    K,g,area=stiffness(X,tri)
    def harmonic(K):
        return np.vstack([modes,splu(K[n:,n:]).solve(-(K[n:,:n]@modes))])
    U=harmonic(K);E=U.T@(K@U)
    flat=np.vstack([np.stack((np.cos(u),np.sin(u)),axis=1)*(1-i/m) for i in range(m)]+[np.zeros((1,2))])
    KF,_,_=stiffness(flat,tri);UF=harmonic(KF);EF=UF.T@(KF@UF);W=np.linalg.inv(np.linalg.cholesky(EF))
    ep=np.linalg.eigvalsh(W@E@W.T);U=U[:,:2];X0=U[tri];H=np.stack((X0[:,1]-X0[:,0],X0[:,2]-X0[:,0]),axis=2);sign=np.linalg.det(H)
    xy=X0.mean(axis=1);z=xy[:,0]+1j*xy[:,1];mom=[abs(area@(z**k*abs(z)**(2*j)))/area.sum() for j in range(3) for k in [2,4,6]]
    row=dict(energy=[ep[0],ep[-1]],flat_frobenius=float(np.linalg.norm(W@E@W.T-np.eye(len(ep)))),min_harmonic_det=float(sign.min()),reversed=int(np.sum(sign<=0)),area_moments=mom)
    if (sign<=0).any():return row,U
    iv=np.linalg.inv(H);G=iv.transpose(0,2,1)@g@iv;ev=np.log(np.linalg.eigvalsh(G));rad=np.minimum(abs(z)**2,1.)
    knots=np.r_[[0]*3,np.linspace(0,1,15),[1]*3];B=BSpline.design_matrix(rad,knots,3).toarray();N=B.shape[1];one=-np.ones((len(z),1))
    res=linprog(np.r_[np.zeros(N),1.],A_ub=np.vstack([np.c_[-B,one],np.c_[B,one]]),b_ub=np.r_[-ev[:,1],ev[:,0]],bounds=[(None,None)]*N+[(0,None)],method='highs')
    if not res.success:raise ArithmeticError(res.message)
    row.update(harmonic_radial_epsilon=float(np.tanh(res.x[-1])),radial_log_controls=res.x[:-1].tolist())
    return row,U

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};rows=[];saved=[]
    for sha in cfg['members']:
        f=files[sha];sc=next(fi for fi in files.values() if fi.name==f'boundary-only-elliptic-rolling-cap-with-actual-equal-meridians-{sha[:8]}-0.15.npz');S=Actual(np.load(f),np.load(sc))
        for n,m in cfg['grids']:
            X,N,R,tri,L,q=mesh_world(S,n,m);u=np.arange(n)*2*np.pi/n
            area=np.linalg.norm(np.cross(X[tri[:,1]]-X[tri[:,0]],X[tri[:,2]]-X[tri[:,0]]),axis=1)*.5
            jj=int(np.argmin(area));q.update(minimum_triangle_area=float(area[jj]),worst_triangle=tri[jj].tolist(),worst_triangle_points=X[tri[jj]].tolist())
            print(json.dumps(dict(physical=sha,grid=[n,m],preliminary=True,**q)),flush=True)
            raw=out/f'before-harmonic-solve-{sha[:8]}-{n}-{m}.npz';np.savez_compressed(raw,position=X,normal=N,ray=R,tri=tri,meridian_lengths=L)
            if q['misses'] or area.min()<1e-18:
                v={'certified_inverse_gate':False};U=np.zeros((len(X),2))
            else:
                v,U=solve_maps(X,tri,n,m);v['certified_inverse_gate']=True
            row=dict(physical=sha,grid=[n,m],control_sha256=hashlib.sha256(sc.read_bytes()).hexdigest(),length_range=[float(L.min()),float(L.max())],axes=L[[0,n//4]].tolist(),length_modes=[float(abs(2*np.mean(L*np.exp(1j*j*u)))) for j in [2,4,6,8]],diameter=2*np.linalg.norm(X,axis=1).max(),**q,**v)
            f2=out/f'actual-single-ray-and-harmonic-disk-{sha[:8]}-{n}-{m}.npz';np.savez_compressed(f2,position=X,normal=N,ray=R,tri=tri,harmonic=U,meridian_lengths=L)
            saved.append([f2.name,hashlib.sha256(f2.read_bytes()).hexdigest()]);rows.append(row);print(json.dumps(row),flush=True)
            (out/'complete-ray-and-harmonic-metric-prices-for-equal-axis-caps.json').write_text(json.dumps(dict(rows=rows,members=saved)))
if __name__=='__main__':main()
