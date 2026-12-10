"""Locate spatial mesh vertices on the prescribed-jet chiral cap by offset-polytope feature witnesses and directed primal/dual bounds."""
import hashlib,json,sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.spatial import ConvexHull
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from flint import arb,ctx

def ar(v):
    m,n=float(v).as_integer_ratio();return arb(m)/n
def interval(pair):
    a,b=map(ar,pair);return arb((a+b)/2,((b-a)/2).upper())
def bounds(a):return [np.nextafter(float(a.lower()),-np.inf),np.nextafter(float(a.upper()),np.inf)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):return sum(x*x for x in a).sqrt()
def s5(x):x=np.clip(x,0,1);return x**3*(10+x*(-15+6*x))
def data(geom,gr):
    n,na,off=gr;N=len(geom['X']);assert N%na==0 and 0<=off<N//na;ids=(((np.arange(na)*N)//na)+off)%N
    X=geom['X'][ids].mean(axis=2);O=geom['O'];R=X-O;tab=geom['arclength'][ids].mean(axis=1)/geom['period'].mean()*2*np.pi
    azi=np.unwrap(np.arctan2(R[:,1],R[:,0]));lat=np.arctan2(R[:,2],np.linalg.norm(R[:,:2],axis=1))
    common=geom['X'].mean(axis=2)-O
    base=np.arctan2(common[0,1],common[0,0])
    azi+=2*np.pi*np.rint((base+tab[0]-azi[0])/(2*np.pi))
    ph=tab+base;rel=azi-ph
    if np.abs(rel).max()>np.pi-.02:raise ArithmeticError('angular lift unresolved')
    a=min(.95,.5*float(geom['minimum_colatitude']));rays=[];sval=[];angles=[]
    if a<=0:raise ArithmeticError('invalid central cone')
    for i in range(n):
        rho=1-i/n;shift=s5(rho/.24);close=s5((rho-.24)/.76)
        ang=ph+rel*shift;v=np.pi/2-a*rho-(np.pi/2-lat-a)*close
        rays.append(np.c_[np.cos(v)*np.cos(ang),np.cos(v)*np.sin(ang),np.sin(v)]);sval.extend([rho]*na);angles.extend(tab)
    w=np.vstack(rays+[np.array([[0.,0.,1.]])]);w[:na]=R/np.linalg.norm(R,axis=1)[:,None];sval.append(0);angles.append(0)
    face=[]
    for i in range(n):
        for j in range(na):
            l=i*na+j;k=i*na+(j+1)%na
            face.extend([(l,k,n*na)] if i==n-1 else [(l,k,k+na),(l,k+na,l+na)])
    return dict(w=w,faces=np.array(face,int),rho=np.array(sval),angle=np.array(angles),rimids=ids)

def witnesses(Y,O,w,r):
    # Translate so that all feature formulae use the same true shooting center.
    V=Y-O;ch=ConvexHull(V);tt=ch.simplices.copy();n=ch.equations[:,:3];A=V[tt[:,0]];p=V[tt[:,1]]-A;q=V[tt[:,2]]-A
    area=np.sum(np.cross(p,q)*n,axis=1);B=np.cross(q,n)/area[:,None];C=np.cross(n,p)/area[:,None]
    f0=np.sum(n*A,axis=1)+r;ui=-np.sum(A*B,axis=1);vi=-np.sum(A*C,axis=1)
    ed=np.unique(np.sort(np.vstack([tt[:,[0,1]],tt[:,[1,2]],tt[:,[2,0]]]),axis=1),axis=0);E=V[ed[:,0]];D=V[ed[:,1]]-E;length=np.linalg.norm(D,axis=1);D/=length[:,None]
    x=-np.sum(E*D,axis=1);yp=-E-x[:,None]*D;c=np.sum(yp*yp,axis=1)-r*r
    rs=[];inds=[];weights=[]
    for j in range(0,len(w),16):
        v=w[j:j+16];m=len(v);row=np.arange(m);best=np.repeat(-np.inf,m);ii=np.zeros((m,3),int);ww=np.zeros((m,3))
        b=-(v@V.T);delta=b*b-(np.sum(V*V,axis=1)-r*r);z=np.where(delta>=0,-b+np.sqrt(np.maximum(0,delta)),-np.inf)
        ix=z.argmax(axis=1);best=z[row,ix];ii[:]=ix[:,None];ww[:,0]=1
        wd=v@D.T;aa=np.maximum(1-wd*wd,1e-25);be=v@yp.T;di=be*be-aa*c
        z=(-be+np.sqrt(np.maximum(0,di)))/aa;u=(z*wd+x)/length;z=np.where((di>=0)&(u>=0)&(u<=1),z,-np.inf);ix=z.argmax(axis=1);up=z[row,ix]>best
        best[up]=z[row[up],ix[up]];ii[up,:2]=ed[ix[up]];ww[up,1]=u[row[up],ix[up]];ww[up,0]=1-ww[up,1]
        den=v@n.T;z=f0/np.maximum(den,1e-28);u=z*(v@B.T)+ui;h=z*(v@C.T)+vi
        z=np.where((den>0)&(u>=0)&(h>=0)&(u+h<=1),z,-np.inf);ix=z.argmax(axis=1);up=z[row,ix]>best
        best[up]=z[row[up],ix[up]];ii[up]=tt[ix[up]];ww[up]=np.c_[1-u[row,ix]-h[row,ix],u[row,ix],h[row,ix]][up]
        if not np.all(np.isfinite(best)) or best.min()<=0:raise ArithmeticError('feature search missed a positive exit')
        # Dyadic simplex center gives an algebraic primal witness, regardless of feature-search rounding.
        wd=np.floor(ww[:,1:]*(2**36)).astype(np.int64);wu=np.c_[2**36-wd.sum(axis=1),wd];assert wu.min()>=0
        rs.extend(best);inds.extend(ii);weights.extend(wu)
    ii=np.array(inds);ww=np.array(weights);rs=np.array(rs);cc=np.sum(V[ii]*(ww/2**36)[:,:,None],axis=1)
    normal=rs[:,None]*w-cc;return ii,ww,normal

def certify(geo,w,ids,ints,normals):
    Y=geo['Y'];O=list(map(ar,geo['O']));rlo=ar(geo['rho_inner']);rhi=ar(geo['rho_outer']);Yb=[[interval(v) for v in y] for y in Y]
    extent=np.max(np.abs(Y));assert extent<2 and np.abs(normals).max()<2
    # 3 products and 2 adds of exact binary values. At |Y|,|normal|<2 a 1e-13 pad dominates all IEEE binary64 product/sum rounding, including subnormal or FMA paths.
    upp=[];lo=[];wc=[]
    for j in range(0,len(w),24):
        raw=normals[j:j+24];maxval=np.zeros((len(raw),len(Y)))
        for k in range(3):maxval+=raw[:,k,None]*np.where(raw[:,k,None]>=0,Y[None,:,k,1],Y[None,:,k,0])
        upper=np.nextafter(maxval.max(axis=1)+1e-13,np.inf)
        for i,hp in enumerate(upper,j):
            direction=list(map(ar,w[i]));length=norm(direction);u=[v/length for v in direction];nn=list(map(ar,normals[i]));den=dot(nn,u)
            if not den>0:raise ArithmeticError('unusable upper normal')
            q=[sum(arb(int(b))*Yb[k][d] for k,b in zip(ids[i],ints[i]))/(2**36)-o for d,o in enumerate(O)]
            c=dot(q,u);e2=rlo**2-dot(q,q)+c*c
            if not e2>0:raise ArithmeticError('uncertified inner sphere intersection')
            a=c+e2.sqrt();b=(ar(hp)-dot(O,nn)+rhi*norm(nn))/den
            aa,bb=bounds(a)[0],bounds(b)[1]
            if bb<aa or aa<=0:raise ArithmeticError('invalid directed radial enclosure')
            lo.append(aa);upp.append(bb);wc.append([float(d.mid()) for d in u])
    return np.array(lo),np.array(upp),np.array(wc)

def fem(X,F,trace):
    e=X[F[:,1:]]-X[F[:,:1]];G=e@e.transpose(0,2,1);a=.5*np.sqrt(np.linalg.det(G));gi=np.linalg.inv(G)
    D=np.array([[-1.,1.,0],[-1.,0.,1.]])
    K=(a[:,None,None]*D.T)@gi@D
    T=coo_matrix((K.ravel(),(np.broadcast_to(F[:,:,None],K.shape).ravel(),np.broadcast_to(F[:,None,:],K.shape).ravel())),shape=(len(X),len(X))).tocsc()
    n=len(trace);U=np.empty((len(X),trace.shape[1]));U[:n]=trace;U[n:]=splu(T[n:,n:]).solve(-T[n:,:n]@trace);H=trace.T@(T[:n]@U)
    return (H+H.T)/2,U
def main():
    ctx.prec=160;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    f=next(root.rglob('directed-center-polygon-and-marked-rim-for-the-true-chiral-cap.npz'));g=np.load(f)
    geom={k:g[k] for k in g.files};O=g['O']
    receipt=json.loads(next(root.rglob('directed-inner-and-outer-parallel-center-polygon.json')).read_text())
    assert receipt['polygon']==cfg['polygon_sha']==hashlib.sha256(f.read_bytes()).hexdigest()
    # The entire boundary has norm <1.410; its horizontal distance to O has a separately directed positive lower bound.
    geom['minimum_colatitude']=np.arctan2(receipt['horizontal_chord'],1.410+abs(float(O[2])))
    Y=g['Y'].mean(axis=2);r=(float(g['rho_inner'])+float(g['rho_outer']))/2
    # Winding of the projected center-rim polygon, using exact dyadic coordinates.
    poly=g['X'].mean(axis=2)[:,:2]-O[:2];turn=0
    for a,b in zip(poly,np.roll(poly,-1,axis=0)):
        if a[1]<=0<b[1] or b[1]<=0<a[1]:
            x,y=map(Fraction.from_float,a);v,w=map(Fraction.from_float,b);cross=x*w-y*v
            turn+=int(a[1]<=0<b[1] and cross>0)-int(b[1]<=0<a[1] and cross<0)
    assert turn==1
    for jj,grid in enumerate(cfg['meshes']):
        t=data(geom,grid);na=grid[1];w=t['w'];u=t['angle'];fce=t['faces'];idc,alpha,normal=witnesses(Y,O,w,r);low,high,wn=certify(geom,w,idc,alpha,normal)
        X=O+((low+high)/2)[:,None]*wn;X[:na]=g['X'][t['rimids']].mean(axis=2)
        err=(high-low)/2+2e-14;err[:na]=2e-14+np.linalg.norm((g['X'][t['rimids'],:,1]-g['X'][t['rimids'],:,0])/2,axis=1)
        Q=t['rho'][:,None]*np.c_[np.cos(u),np.sin(u)];o=np.stack([q(k*u[:na])/np.sqrt(np.pi*k) for k in range(1,7) for q in (np.cos,np.sin)],axis=1)
        H,U=fem(X,fce,o);Z,_=fem(Q,fce,o);spectrum=eigh(H,Z,eigvals_only=True)
        E=X[fce[:,1:]]-X[fce[:,:1]];sv=np.linalg.svd(E,compute_uv=False)[:,-1];eta=(np.linalg.norm(err[fce[:,1:]]+err[fce[:,:1]],axis=1)/sv).max()
        G=[]
        for i in range(grid[0]):
            idx=np.arange(i*2*na,min((i+1)*2*na,len(fce)));ff=fce[idx];d=Q[ff[:,1:]]-Q[ff[:,:1]];A=np.linalg.solve(d,E[idx]);mid=Q[ff].mean(axis=1);mid/=np.linalg.norm(mid,axis=1)[:,None];W=np.stack((mid,np.c_[-mid[:,1],mid[:,0]]),axis=1);B=W@A;M=B@B.transpose(0,2,1);v,V=np.linalg.eigh(M.mean(axis=0));L=V@np.diag(v**-.5)@V.T;ev=np.linalg.eigvalsh(L@M@L);G.append([float(ev.min()),float(ev.max())])
        G=np.array(G)
        ans=dict(j=jj,n=len(X),physical_steps=0,rho_spread=float((high-low).max()),inner=int((idc[:,0]!=idc[:,1]).sum()),element_spread=float(eta),energy=[float(spectrum.min()),float(spectrum.max())],full_spectrum=spectrum.tolist(),first_harmonic=(np.pi*H[:2,:2]).tolist(),ring_average_gram=[float(G[:,0].min()),float(G[:,1].max())],boundary_angle_error=float(max(abs(2*arb.pi()*interval(g['arclength'][i])/interval(g['period'])-ar(uu)).upper() for i,uu in zip(t['rimids'],u[:na]))))
        print(json.dumps(ans),flush=True)
        np.savez_compressed(out/f'full-second-jet-physical-chiral-disk-{jj}.npz',position=X,rho=t['rho'],angle=u,faces=fce,target_direction=w,unit_direction=wn,radial_lower=low,radial_upper=high,primal_ids=idc,primal_weights=alpha,dual_normal=normal,dirichlet_fields=U,flat_marking=Q)
        (out/f'prices-{jj}.json').write_text(json.dumps(ans))
if __name__=='__main__':main()
