"""Enclose every ordered rolling-center contact of one C3 interpolated position with its actual C2 normal."""
from pathlib import Path
import hashlib,json,sys
import numpy as np

def dn(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def lit(x):return (x,x)
def add(x,y):return (dn(x[0]+y[0]),up(x[1]+y[1]))
def neg(x):return (-x[1],-x[0])
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    a=x[0]*y[0];b=x[0]*y[1];c=x[1]*y[0];d=x[1]*y[1]
    return dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d)))
def div(x,y):
    if np.any(y[0]<=0):raise ValueError('positive denominator required')
    return mul(x,(dn(1/y[1]),up(1/y[0])))
def sq(x):
    lo=np.where(x[0]>0,x[0]**2,np.where(x[1]<0,x[1]**2,0.))
    return np.maximum(0,dn(lo)),up(np.maximum(x[0]**2,x[1]**2))
def comp(x,k):return x[0][...,k],x[1][...,k]
def stack(vec,axis=-1):return tuple(np.stack([v[k] for v in vec],axis=axis) for k in range(2))
def expand(x):return x[0][...,None],x[1][...,None]
def dot(x,y):return add(add(mul(comp(x,0),comp(y,0)),mul(comp(x,1),comp(y,1))),mul(comp(x,2),comp(y,2)))
def norm(x):
    t=add(add(sq(comp(x,0)),sq(comp(x,1))),sq(comp(x,2)))
    return np.maximum(0,dn(np.sqrt(np.maximum(0,t[0])))),up(np.sqrt(t[1]))
def cross(x,y):
    return stack([sub(mul(comp(x,(i+1)%3),comp(y,(i+2)%3)),mul(comp(x,(i+2)%3),comp(y,(i+1)%3))) for i in range(3)])
def roll(x):return tuple(np.roll(v,-1,axis=0) for v in x)
def hull(x,y):return np.minimum(x[0],y[0]),np.maximum(x[1],y[1])
def at(x,i):return x[0][i],x[1][i]
def deriv_coeff(x):
    k=x[0].shape[1]-1
    return mul(lit(float(k)),sub((x[0][:,1:],x[1][:,1:]),(x[0][:,:-1],x[1][:,:-1])))
def bounds(x):return np.min(x[0],axis=1),np.max(x[1],axis=1)
def half(x):
    z=x;left=[];right=[]
    while z[0].shape[1]:
        left.append((z[0][:,0],z[1][:,0]));right.append((z[0][:,-1],z[1][:,-1]))
        if z[0].shape[1]==1:break
        z=mul(lit(.5),add((z[0][:,1:],z[1][:,1:]),(z[0][:,:-1],z[1][:,:-1])))
    a=stack(left,1);b=stack(right[::-1],1)
    return tuple(np.stack([a[k],b[k]],axis=1).reshape(-1,len(left),3) for k in range(2))
def as_bern(z):
    n=len(z);kk=2*np.pi*np.fft.fftfreq(n);ff=np.fft.fft(z,axis=0)
    ds=[np.fft.ifft(ff*(1j*kk[:,None])**j,axis=0).real for j in (1,2,3)]
    x=lit(z);d,e,f=[lit(v) for v in ds]
    def scale(v,a,b=1):return div(mul(v,lit(float(a))),lit(float(b)))
    b1=add(x,scale(d,1,7));b2=add(add(x,scale(d,2,7)),scale(e,1,42));b3=add(add(add(x,scale(d,3,7)),scale(e,1,14)),scale(f,1,210))
    c1=sub(x,scale(d,1,7));c2=add(sub(x,scale(d,2,7)),scale(e,1,42));c3=sub(add(sub(x,scale(d,3,7)),scale(e,1,14)),scale(f,1,210))
    return stack([x,b1,b2,b3,roll(c3),roll(c2),roll(c1),roll(x)],1),ds
def price_cells(x,z,r):
    X=bounds(x);D=deriv_coeff(x);X1=bounds(D);X2=bounds(deriv_coeff(D))
    V=bounds(z);V1=bounds(deriv_coeff(z))
    U=cross(X1,V);D=cross(X2,V);E=cross(X1,V1);U1=add(D,E);w=norm(U)
    N=div(U,expand(w));N1=div(sub(U1,mul(N,expand(dot(N,U1)))),expand(w))
    Y=sub(X,mul(lit(r),N));Y1=sub(X1,mul(lit(r),N1))
    return dict(N=N,dN=N1,Y=Y,dY=Y1,X=X,w=w)
def levels(x):
    out=[x];v=x
    while len(v[0])>1:
        v=np.minimum(v[0][::2],v[0][1::2]),np.maximum(v[1][::2],v[1][1::2])
        out.append(v)
    return out[::-1]
def visit(bb):
    N=levels(bb['N']);Y=levels(bb['Y']);D=levels(bb['dN']);E=levels(bb['dY']);m=len(N)-1;M=2**m
    i=np.array([0],int);j=i.copy();used=0;near=0;far=0;bound=np.inf
    for l in range(m+1):
        sz=2**l;used+=len(i)
        d=np.minimum((i-j)%sz,(j-i)%sz)
        skip=np.zeros(len(i),bool)
        sh=np.ceil(np.log2(d+1)).astype(int)
        for t in np.unique(sh):
            ids=np.flatnonzero((sh==t)&(d<=sz//4))
            if not len(ids):continue
            ai=i[ids]>>t;aj=j[ids]>>t
            # Along the shorter arc the two ancestors coincide or are adjacent.
            n1=hull(at(D[l-t],ai),at(D[l-t],aj));y1=hull(at(E[l-t],ai),at(E[l-t],aj));lo=dot(n1,y1)[0]
            good=lo>0;skip[ids[good]]=True;near+=int(good.sum())
            if np.any(good):bound=min(bound,float(dn(dn(dn(lo[good].min()*M)*M)/49)))
        i=i[~skip];j=j[~skip]
        if not len(i):return dict(success=True,boxes=used,near=near,far=far,angular_lower=bound)
        v=dot(at(N[l],i),sub(at(Y[l],i),at(Y[l],j)))
        bad=np.flatnonzero(v[1]<0)
        if len(bad):
            k=bad[0]
            return dict(success=False,boxes=used,negative=[l,int(i[k]),int(j[k]),float(v[1][k])])
        good=v[0]>0;far+=int(good.sum())
        if np.any(good):bound=min(bound,float(dn(.5*v[0][good].min())))
        i=i[~good];j=j[~good]
        if not len(i):return dict(success=True,boxes=used,near=near,far=far,angular_lower=bound)
        if l==m:break
        i=(2*i[:,None]+np.array([0,0,1,1])).ravel()
        j=(2*j[:,None]+np.array([0,1,0,1])).ravel()
    return dict(success=False,boxes=used,unresolved=int(len(i)),first=[int(i[0]),int(j[0])])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    st=dict(np.load(f));S=st['state'];X,T,V,N=np.split(S[:,4:],4,axis=1);Z=V-S[:,1,None]*T
    x,xj=as_bern(X);z,zj=as_bern(Z)
    ff=out/'literal-rim-and-transverse-velocity-with-periodic-physical-septic-jets.npz'
    np.savez_compressed(ff,X=X,Z=Z,Xd=xj,Zd=zj,source=cfg['sha'])
    rows=[]
    # Exact rational upper rounding makes the decimal candidate radius stricter.
    for rr in cfg['radii']:
        r=float(np.nextafter(rr,np.inf));xx=x;zz=z
        for k in range(cfg['max_subdivisions']+1):
            bb=price_cells(xx,zz,r);test=visit(bb);N=bb['N'];D=bb['dN']
            azi=sub(mul(comp(N,0),comp(D,1)),mul(comp(N,1),comp(D,0)))
            h=norm(bb['Y'])[1].max()
            nd=comp(N,2);donor=cfg['donor_height'];X0=sub(bb['Y'],lit(np.array([0.,0.,donor])))
            xpos=comp(N,0);ypos=comp(N,1)
            crossings=(xpos[1]>=0)&(ypos[0]<=0)&(ypos[1]>=0)
            runs=int(np.count_nonzero(crossings&~np.roll(crossings,1)))
            if not crossings.any():runs=0
            strict_half=bool(np.all(xpos[0][crossings]>0))
            # Include intervals with no root but adjacent crossings as separate runs; a coarser sign chart is checked below.
            ncell=len(xpos[0]);east=np.arange(ncell);near=((east+ncell//4)%ncell)<ncell//2
            azcert=bool(np.min(azi[0])>0 and not np.any(crossings&~near) and np.min(xpos[0][crossings],initial=1)>0)
            # On the entire possible-root block require Nx strictly positive.
            if crossings.any():
                ids=np.flatnonzero(np.roll(crossings,ncell//2));lo=ids.min();hi=ids.max()
                block=np.roll(xpos[0],ncell//2)[lo:hi+1]
                azcert=azcert and np.all(block>0)
                before=np.roll(ypos[1],ncell//2)[(lo-1)%ncell];after=np.roll(ypos[0],ncell//2)[(hi+1)%ncell]
                azcert=bool(azcert and before<0 and after>0)
            else:azcert=False
            Xh=stack([comp(N,0),comp(N,1),lit(0*np.asarray(comp(N,0)[0]))])
            Yh=stack([comp(bb['Y'],0),comp(bb['Y'],1),lit(0*np.asarray(comp(N,0)[0]))])
            hs=dot(Xh,Yh);yheight=comp(bb['Y'],2);ymin=float(yheight[0].min());ymax=float(yheight[1].max())
            eps=lit(.025);lowterm=sub(yheight,mul(sub(lit(1.),eps),lit(ymin)))
            late=add(hs,mul((np.minimum(nd[0],0),np.minimum(nd[1],0)),lowterm))
            neg_bound=float(late[0].min())
            pos_bound=float(dn(dn(r-np.nextafter(.2948,np.inf))*.025))
            row=dict(r=r,subdivision=k,negative_azimuth_flow=neg_bound,positive_hemisphere_flow=pos_bound,
                     horizontal_rim_support=float(hs[0].min()),center_heights=[ymin,ymax],normalized_radius=float(up(2*up(h+r))),raw_normal_z=[float(nd[0].min()),float(nd[1].max())],
                     min_normal_az_per_cell=float(azi[0].min()),normal_winding_one=azcert,root_groups=runs,
                     donor_exposure=float(dot(N,X0)[0].min()),donor_radius=float(up(donor+r)),test=test)
            rows.append(row)
            if test.get('success') or test.get('negative') or k==cfg['max_subdivisions']:break
            xx=half(xx);zz=half(zz)
        if test.get('success'):break
    ans=dict(rows=rows,member=hashlib.sha256(ff.read_bytes()).hexdigest())
    (out/'all-ordered-rolling-center-pairs-of-the-literal-smooth-mouth.json').write_text(json.dumps(ans))
    print(json.dumps(ans),flush=True)
if __name__=='__main__':main()
