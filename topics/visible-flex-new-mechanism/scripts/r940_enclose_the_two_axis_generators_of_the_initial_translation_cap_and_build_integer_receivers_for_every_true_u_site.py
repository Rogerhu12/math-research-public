"""Independent Arb axes and all true rectangle node receivers for the lambda=1 hard translation disk."""
from fractions import Fraction as F
from functools import lru_cache
from bisect import bisect_right
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from scipy.spatial import cKDTree
import body
R=1.005;h=body.HEIGHT;r=.97402;ctx.prec=112
def ar(q):
    q=F(q);return arb(q.numerator)/q.denominator
def clamp_s(q,edge,width):
    u=(q-edge)/width
    if u<=0:return ar(q)
    if u>=1:return ar(edge)
    t=ar(u);v=2*t if u<=F(1,2) else 2*t-1
    p=v**3*(1-v/2)
    a=t-3*p/4 if u<=F(1,2) else arb(1)/8-(t-arb(1)/2)/2+p/4
    return ar(edge)+ar(width)*a
def axis_arrays(x,which):
    edge,rate,alpha=(F(16,5),F(99,100),F(1)) if which==0 else (F(17,20),F(3,10),F(1,75))
    width=F(1,50);kk=ar(rate);al=ar(alpha);beta=(1-al*al).sqrt()
    @lru_cache(maxsize=None)
    def tan(q):
        v=al*(kk*clamp_s(q,edge,width)).tanh()
        return ((1-v*v).sqrt(),v)
    @lru_cache(maxsize=None)
    def segment(l,u):
        if u<=l:return arb(0),arb(0)
        n=max(1,int(np.ceil(float((u-l)*60000))));d=(u-l)/n
        ax=arb(0);az=arb(0)
        for j in range(n):
            b,c=tan(l+F(2*j+1,2)*d);ax+=b;az+=c
        return ax*ar(d),az*ar(d)
    @lru_cache(maxsize=None)
    def element(a):
        d=min(a,edge);v=kk*ar(d);sh=v.sinh();den=(1+beta*beta*sh*sh).sqrt()
        x=(beta*(beta*sh).asinh()+al*(al*sh/den).atan())/kk
        z=(al/kk)*v.cosh().log()
        for l,u in ((edge,edge+width/2),(edge+width/2,edge+width)):
            b,c=segment(l,min(a,u));x+=b;z+=c
        b,c=tan(a)
        if a>edge+width:x+=ar(a-edge-width)*b;z+=ar(a-edge-width)*c
        return x,z,b,c
    vals=[];spread=0.
    for t in x:
        q=F.from_float(float(t));a,z,b,c=element(abs(q));ss=-1 if q<0 else 1
        row=[ss*a,z,b,ss*c];vals.append([float(v.mid()) for v in row])
        spread=max(spread,*[float(v.rad().upper()) for v in row])
    assert spread<1.e-19
    # Independent midpoint integration: max panel length <=1/60000, covered width <=.02, |generator'''|<32.
    # The entire coordinate quadrature remainder is <=32*.02/(24*60000^2)<7.5e-12.
    return np.array(vals),spread
def file4(out,name,A,w):
    data=np.empty((len(A),4),dtype='<f8');data[:,:3]=A;data[:,3]=w
    data.tofile(out/(name+'.bin'))
def stackcoords(f,g):
    z=f[:,1,None]+g[None,:,1];o=np.zeros_like(z)
    P=np.stack((o+f[:,0,None],o+g[None,:,0],z),axis=-1)
    n=np.stack((f[:,3,None]*g[None,:,2],f[:,2,None]*g[None,:,3],
                -f[:,2,None]*g[None,:,2]),axis=-1)
    n/=np.linalg.norm(n,axis=2)[:,:,None]
    return P,n
def mirrored(x):
    v=x.copy();v[:,2]=2*h-x[:,2];return v
def backing(A,w,y,n,radius,nearest):
    a=y-R*n;s=np.sqrt(2)*R;b=np.sqrt(2*(R**2+r**2));z=np.zeros(len(a))
    ids=np.hstack([nearest.query(np.c_[a-t*n,z],k=6)[1] for t in (0.,s,(s+b)/2,b)])
    d=A[ids]-a[:,None,:];q=np.sum(d*d,axis=2);v=2*np.einsum('nki,ni->nk',d,n)
    # One witness throughout both homotopy endpoints and the low-radius terminal interval.
    x0=q-2*w[ids]**2
    xs=q+s*v-2*(w[ids]**2-R**2);xb=q+b*v-2*(w[ids]**2-R**2)
    mx=np.maximum.reduce((x0,xs,xb));j=mx.argmin(axis=1)
    i=ids[np.arange(len(a)),j]
    # A single box also bounds both changes in a and n in the squared-distance tests.
    far=np.maximum.reduce([np.linalg.norm((a-t*n)-A[i],axis=1) for t in (0.,s,b)])
    cost=mx[np.arange(len(a)),j]+2*far*radius+radius**2+1.e-7
    return cost,i
def run(path,grid,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);z=np.load(path);A=z['true_centers'];w=z['weights'];old=int(z['old_count'])
    g=np.load(grid);x=g['x'];y=g['y'];f,xf=axis_arrays(x,0);g,yf=axis_arrays(y,1)
    # Verify all three numerical one-dimensional quantities which generated the physical grid.
    oldx=body.planar_generator(x,body.X_SWITCH,body.K,1.)[:4]
    oldy=body.planar_generator(y,body.Y_SWITCH,body.BETA,body.EPS/body.BETA)[:4]
    discrepancy=max(abs(f-np.array(oldx).T).max(),abs(g-np.array(oldy).T).max())
    assert discrepancy<3.2e-11
    P,N=stackcoords(f,g);inside=P-R*N;outside=P+R*N
    file4(out,'old-both-worlds',np.vstack((A[:old],mirrored(A[:old]))),np.tile(w[:old],2))
    file4(out,'outside',outside.reshape(-1,3),R);file4(out,'inside',inside.reshape(-1,3),R)
    # For diameter only use all vertices of physical cells that can intersect the true p128 superellipse.
    # The downward perturbation is harmless, and cells with boundary equality are kept.
    def minabs(q):
        out=[]
        for a,b in zip(q[:-1],q[1:]):
            zmin=0 if a*b<=0 else min(F.from_float(float(abs(a))),F.from_float(float(abs(b))))
            out.append(max(F(0),zmin-F(1,2**36)))
        return out
    xm=minabs(x);ym=minabs(y);fy=[v**128 for v in ym];order=sorted(range(len(fy)),key=fy.__getitem__);sorted_f=[fy[j] for j in order]
    yes=np.zeros((len(xm),len(ym)),bool)
    for i,v in enumerate(xm):yes[i,order[:bisect_right(sorted_f,1-(v/F(33,10))**128)]]=True
    keep=np.zeros(P.shape[:2],bool)
    for i in (0,1):
        for j in (0,1):keep[i:i+len(xm),j:j+len(ym)]|=yes
    iv=inside[keep];file4(out,'donor-physical',iv,R);file4(out,'donor-mirror',mirrored(iv),R)
    # Envelope widths for squared-distance interpolation. At a clip transition the fine-grid width controls the larger x Hessian.
    xx=np.diff(x);yy=np.diff(y);xc=((x[:-1]<3.22+1e-13)&(x[1:]>3.2-1e-13))|((x[:-1]<-3.2+1e-13)&(x[1:]>-3.22-1e-13))
    mx=np.where(xc,32.,6.1);maxcoord=max(np.linalg.norm(A[:old],axis=1).max(),np.linalg.norm(mirrored(A[:old]),axis=1).max())
    dist=maxcoord+max(np.linalg.norm(outside,axis=2).max(),np.linalg.norm(inside,axis=2).max())+.02
    assert dist<13
    interp=float(np.max((2*2.02**2+2*13*mx)*xx**2)/8+
                 np.max((2*1.011**2+2*13*1.08)*yy**2)/8+1.e-7)
    spaceerr=float(np.max(mx*xx**2)/8+np.max(1.08*yy**2)/8+1.e-8)
    assert interp<.00029 and spaceerr<.00004
    # Independent coarse grid for the interior-site backing proof. Select a true original site, never an optimization direction alone.
    xx=np.linspace(-3.3,3.3,181);yy=np.linspace(-1.,1.,75);fx,_=axis_arrays(xx,0);gy,_=axis_arrays(yy,1)
    pc,nc=stackcoords(fx,gy);pc=pc.reshape(-1,3);nc=nc.reshape(-1,3)
    weights=np.sqrt(np.maximum(0.,2*(w.max()**2-w**2)))
    tree=cKDTree(np.c_[A,weights]);Rtol=.97402
    radius=(2.02+2.02*1.005)*(.5*np.diff(xx).max())+(1.011+2.02*.0042)*(.5*np.diff(yy).max())+1e-7
    cup,ids=backing(A,w,pc,nc,radius,tree);nl=nc.copy();nl[:,2]*=-1
    cdn,jds=backing(A,w,mirrored(pc),nl,radius,tree)
    u=2*np.pi*np.arange(256)/256;zz,uu=np.meshgrid(np.linspace(-.20,.20,11),u,indexing='ij')
    jc,ncy=body.cylinder(zz,uu);cy=jc[...,0,:].reshape(-1,3);ncy=ncy.reshape(-1,3)
    # For a-sN, the radius about this axis has magnitude at most s+R+a, and z is independent.
    rc=(2.02+R+1.15)*np.pi/256+.02000001
    cyl,cids=backing(A,w,cy,ncy,rc,tree)
    # Near old enlarged balls for the outward branch of the shrinking hard weights.
    avec=np.vstack((pc-R*nc,mirrored(pc-R*nc),cy-R*ncy))
    nd=cKDTree(A).query(avec)[0].max()+max(radius,rc)
    # Exact comparisons for each selected backing witness. Two integer units per component cover both coordinate roundings
    # and the independent Arb construction error. Geometric motion within the whole parameter cell is charged separately.
    def certify_back(y,n,ids,spatial):
        unit=1<<24;ir=F(201,200);target=F(48701,50000);assert target==F(97402,100000)
        qa=np.rint(A[ids]*unit).astype(np.int64);ww=np.floor(w[ids]*unit).astype(np.int64)
        av=y-R*n;fail=[];pad=int(np.ceil(spatial*unit))+2
        for k,t in enumerate((0.,np.sqrt(2)*R,np.sqrt(2*(R*R+Rtol*Rtol)))):
            qw=np.rint((av-t*n)*unit).astype(np.int64);ds=((abs(qw-qa)+2)**2).sum(axis=1)
            extra=(2*int(target*unit)**2 if k==2 else 0)
            for i,(d,W) in enumerate(zip(ds,ww)):
                d=int(d);S=2*int(W)**2+extra;H=S-d-pad*pad
                if H<=0 or H*H<=4*pad*pad*d:fail.append([k,i])
        return fail[:12]
    check_back=[certify_back(pc,nc,ids,.090),certify_back(mirrored(pc),nl,jds,.090),certify_back(cy,ncy,cids,.073)]
    rec=dict(inward_integer_failures=check_back,x_nodes=len(x),y_nodes=len(y),old=old,total=len(A),nodes_each_rectangle=len(x)*len(y),
          true_domain_center_nodes=len(iv),arb_radii=[xf,yf],numeric_axis_discrepancy=float(discrepancy),
          hard_sample_spatial_error=1e-8,squared_distance_interpolation=interp,material_site_interpolation=spaceerr,
          upper_backing=float(cup.max()),lower_backing=float(cdn.max()),cylinder_backing=float(cyl.max()),
          backing_spatial_allowance=float(radius),cylinder_spatial_allowance=float(rc),near_old_for_small_weights=float(nd),
          max_legacy_norm=float(maxcoord))
    gamma=np.hypot(A[:old,0],A[:old,1]-body.OFFSET);dz=abs(A[:old,2]-h)
    cr=(gamma-body.CYLINDER_RADIUS-R)**2+np.maximum(0.,dz-body.LENGTH)**2
    cv=(gamma-body.CYLINDER_RADIUS+R)**2+np.maximum(0.,dz-body.LENGTH)**2
    rr=np.sqrt((gamma+body.CYLINDER_RADIUS-R)**2+(dz+body.LENGTH)**2)+R+w[:old]
    drad=np.hypot(iv[:,0],iv[:,1]-body.OFFSET);dmax=np.sqrt((drad+body.CYLINDER_RADIUS-R)**2+(abs(iv[:,2]-h)+body.LENGTH)**2)+2*R
    rec.update(cylinder_squared_gap_lower=float((cr-2*w[:old]**2-2*R**2).min()-1e-9),
       cylinder_weight_spread_lower=float((cv/2-(w[:old]-R)**2).min()-1e-9),
       cylinder_ball_diam_above=float(rr.max()+1e-8),cylinder_disk_ball_diameter=float(dmax.max()+spaceerr+1e-8))
    # Compare every stored dyadic auxiliary site directly with the intended full opening. Compute all ideal material labels afresh.
    ts=sorted(set([F(93*i,100*256) for i in range(257)]+[F(93,100)+F(6*i,100*128) for i in range(129)]+[F(99,100)+F(i,100*64) for i in range(65)]))
    exact_xy=[]
    for t in ts:
        at=ar(t);fac=(-(1+at**128).log()/128).exp()
        for sx in (-1.,1.):
            for sy in (-1.,1.):
                exact_xy.extend([[float((ar(F(33,10))*fac*sx).mid()),float((fac*at*sy).mid())],
                                 [float((ar(F(33,10))*fac*at*sx).mid()),float((fac*sy).mid())]])
    exact_xy=np.array(exact_xy);actual_xy=z['rim_material_xy'];material_error=max(cKDTree(actual_xy).query(exact_xy)[0].max(),cKDTree(exact_xy).query(actual_xy)[0].max())+4e-15
    assert material_error<2e-14
    fx,_=axis_arrays(actual_xy[:,0],0);gy,_=axis_arrays(actual_xy[:,1],1)
    rp=np.c_[fx[:,0],gy[:,0],fx[:,1]+gy[:,1]]
    rn=np.c_[fx[:,3]*gy[:,2],fx[:,2]*gy[:,3],-fx[:,2]*gy[:,2]]
    rn/=np.linalg.norm(rn,axis=1)[:,None];pred=rp-(R+1e-8)*rn
    cyl_aux=[]
    for lev in (-1,1):
        for ind in range(1024):
            ang=2*arb.pi()*ind/1024;rad=ar(F(115,100)-F(201,200)-F(1,100000000))
            cyl_aux.append([float((rad*ang.cos()).mid()),float((ar(F(44,10))-rad*ang.sin()).mid()),float(ar(F(-203,200)-F(lev,5)).mid())])
    predicted=np.vstack((pred,mirrored(pred),np.array(cyl_aux)))
    actual_delta=float(np.linalg.norm(z['new_rim']-predicted,axis=1).max())
    # Each axis has <=7.5e-12 quadrature radius. For y the sharper |F'''|<1.08 gives <2.6e-13.
    # Propagate their true components into the Euclidean position. The true normal uses elementary derivative enclosures only.
    rim_error=actual_delta+1.8e-11+4*material_error+3e-14
    assert rim_error<1e-10
    rec.update(rim_material_error=float(material_error),rim_measured_dyadic_discrepancy=actual_delta,rim_verified_error_upper=rim_error)
    np.savez_compressed(out/'all-backing-witnesses.npz',upper=ids,lower=jds,cylinder=cids,x=xx,y=yy,
          upper_margin=cup,lower_margin=cdn,cylinder_margin=cyl)
    (out/'true-axis-and-continuous-backing.json').write_text(json.dumps(rec,separators=(',',':')))
    print('DIRECTED_AXES_AND_BACKING',json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
