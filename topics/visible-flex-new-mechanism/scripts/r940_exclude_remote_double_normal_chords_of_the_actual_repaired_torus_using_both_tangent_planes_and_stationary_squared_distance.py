"""Directed pair cover for nonlocal double normals of the repaired torus.
The local-geodesic and stationary-error tests use the two full endpoint
focal proofs. For a time-slab search these tests are conditional on its focal cover."""
import os,time,json,pathlib
from functools import lru_cache
import numpy as np
import r940_enclose_the_complete_focal_matrices_of_the_repaired_torus_in_the_original_spine_and_normal_angle as fc
from r940_cover_the_entire_repaired_torus_focal_inequalities_in_time_and_two_material_variables_without_revisiting_closed_boxes import angular
pa=fc.pa;mark=fc.mark;geom=fc.geom;rep=fc.rep;ar=fc.ar;A=fc.A;I=ar.I;Q=10**6
def pack(out):
    # Every stored coordinate fits well within exactly represented scaled integers.
    lo=np.stack(np.broadcast_arrays(*[x.l for x in out]),axis=-1)
    hi=np.stack(np.broadcast_arrays(*[x.u for x in out]),axis=-1)
    assert np.max(abs(lo))<1000 and np.max(abs(hi))<1000
    return np.floor(ar.down(lo*Q)).astype(np.int64),np.ceil(ar.up(hi*Q)).astype(np.int64)
@lru_cache(None)
def angles(n,center):
    if not center:return angular(n)
    args=[mark.pi*(2*j+1)/n for j in range(n)]
    return tuple(np.asarray([mark.proof.endpoints((a.cos() if i==0 else a.sin()),fc.Q) for a in args],dtype=np.int64) for i in range(2))
def field(src,octant,rows,nx,nu,center):
    si=rows[:,0];ui=rows[:,1]
    width=src.nb//nx
    if center:
        si=np.minimum(src.nb-1,si*width+width//2);nx=src.nb;width=1
    p,t,_=([ar.quant(l[si,k],h[si,k],q) for k in range(3)] for l,h,q in src.ranges(nx))
    co,ss=angles(nu,center)
    c=ar.quant(co[ui,0],co[ui,1],fc.Q);s=ar.quant(ss[ui,0],ss[ui,1],fc.Q)
    ex=I(1)
    cross=ar.cross(t,[ex,I(0),I(0)]);sigma=ar.ss(cross).sqrt()
    e=ar.mul(cross,sigma.inv());f=ar.cross(t,e)
    tr=lambda p:mark.transform(p,octant%2,octant//2,False)
    n=tr(ar.add(ar.mul(e,c),ar.mul(f,s)))
    T=tr(t);E=tr(ar.sub(ar.mul(f,c),ar.mul(e,s)));X=ar.add(tr(p),n)
    cf=src.c;C=[[cf[3*j+i]/4 for j in range(3)] for i in range(3)];disp=ar.mv(C,X)
    for i,z in enumerate([cf[9+3*j:12+3*j] for j in range(10)]):
        d=ar.sub(X,src.centers[i]);g=ar.gauss(ar.ss(d)/(2*fc.w2))
        disp=ar.add(disp,ar.mul(z,g));dg=ar.mul(d,-g/fc.w2)
        C=[[C[j][k]+z[j]*dg[k] for k in range(3)] for j in range(3)]
    Y=ar.mul(ar.add(X,disp),src.scale)
    tang=ar.add(T,ar.mv(C,T));et=ar.add(E,ar.mv(C,E))
    # The midpoint cell below includes the exact midpoint even when it is an original grid vertex.
    arc=src.b.arc;right=ar.quant(arc[(si+1)*width,0],arc[(si+1)*width,1],mark.proof.DX)
    left=ar.quant(arc[si*width,0],arc[si*width,1],mark.proof.DX)
    su=I(left.l,right.u);unit=ar.quant(arc[-1:,0],arc[-1:,1],mark.proof.DX)
    su=(octant+1)*unit-su if octant%2 else octant*unit+su
    return pack(Y),pack(tang),pack(et),pack(n),pack([su]),sigma
def cloud(src,ids,nx,nu):
    oc=ids//(nx*nu);r=ids%(nx*nu);R=np.column_stack((r//nu,r%nu))
    out=[[] for _ in range(13)]
    for j in range(8):
        rows=R[oc==j]
        if not len(rows):continue
        Y,T,E,N,S,sigma=field(src,j,rows,nx,nu,False)
        yc,_,__,___,sc,____=field(src,j,rows,nx,nu,True)
        ds=np.maximum(abs(S[1][:,0]-sc[0][:,0]),abs(sc[1][:,0]-S[0][:,0]))
        # Material center's angle is exactly the midpoint; Bishop connection relative
        # to the chosen tangent-cross-ex normal frame costs at most kappa/sigma.
        eps=I(1.5)*((I(1.5)+I(.5)/sigma)*ar.quant(ds,ds,Q)+ar.ai(mark.pi)/nu)
        eps=np.ceil(ar.up(eps.u*Q)).astype(np.int64)
        items=[*Y,*T,*E,*N,S[0][:,0],S[1][:,0],*yc,eps]
        for a,b in zip(out,items):a.append(b)
    return [np.concatenate(b) for b in out]
def orth(dl,dh,al,ah):
    a,b,c,d=dl*al,dl*ah,dh*al,dh*ah
    mn=np.minimum(np.minimum(a,b),np.minimum(c,d)).sum(1)
    mx=np.maximum(np.maximum(a,b),np.maximum(c,d)).sum(1)
    return (mn<=0)&(mx>=0)
def tests(a,b,ia,ib,Lu):
    yl,yu,tl,tu,el,eu,nl,nu,sl,su,cl,cu,ep=ia
    Yl,Yu,Tl,Tu,El,Eu,Nl,Nu,Sl,Su,Cl,Cu,Ep=ib
    # World coordinates under 20 and tangents bounded by 2 ensure safe 64-bit products.
    dl=yl[a]-Yu[b];du=yu[a]-Yl[b]
    distance=np.maximum(0,np.maximum(dl,-du));keep=np.sum(distance*distance,1)<=(1896*Q//1000)**2
    # A double-normal chord requires both scalar products at both feet to contain zero.
    for x,y in ((tl[a],tu[a]),(el[a],eu[a]),(Tl[b],Tu[b]),(El[b],Eu[b])):
        keep&=orth(dl,du,x,y)
    nd=np.maximum(abs(nl[a]-Nu[b]),abs(nu[a]-Nl[b]))
    dt0=sl[a]-Su[b];dt1=su[a]-Sl[b]
    def maxdiff(l,u):return np.maximum(abs(l),abs(u))
    ds=np.minimum(maxdiff(dt0,dt1),np.minimum(maxdiff(dt0-Lu[1],dt1-Lu[0]),maxdiff(dt0+Lu[0],dt1+Lu[1])))
    # Finite total curvature of a shortest surface geodesic plus the return
    # chord is >=2pi. Orthogonality gives two corner angles pi/2; hence its
    # intrinsic length is >=pi*.948>2.97 from the full local curvature test.
    # A Bishop path on the original tube has length <=2*ds+angle(n1,n2);
    # after the repaired map multiply by 3/2. angle <= (pi/2)|n1-n2|.
    # Convert strictly positive integer margin before squaring to avoid sqrt.
    # With Q=1e6, 1.5(2 ds+1.572 sqrt(nd2)) < 2.97Q is sufficient.
    rhs=99*Q//50-2*ds
    nd2=np.sum(nd*nd,1)
    geod_near=(rhs>0)&(np.maximum(0,rhs)**2>ar.up((1.5720001**2)*nd2))
    keep&=~geod_near
    # At either critical point the first tangential term vanishes. Moving each
    # foot to its sampled center introduces only quadratic distance error before
    # squaring, controlled by |II|<1/.948 from the separately tested focal matrices.
    cdl=cl[a]-Cu[b];cdu=cu[a]-Cl[b];gap=np.maximum(0,np.maximum(cdl,-cdu))
    dd=np.sum(gap*gap,axis=1)
    ef=ep[a];eg=Ep[b];assert np.max(ef)<30*Q and np.max(eg)<30*Q
    # At a critical chord of length at most 2r and |II|<=1/r, the coefficient is at most two.
    second=ef**2+eg**2
    limit=(1896*Q//1000)**2+2*second+(ef+eg)**2
    keep&=dd<=limit
    return keep
def split(ids,nx,nu):
    oc=ids//(nx*nu);rem=ids%(nx*nu);x=rem//nu;y=rem%nu
    base=(oc*2*nx+2*x)*(2*nu)+2*y
    return np.stack([base,base+1,base+2*nu,base+2*nu+1],axis=1)
def main():
    data=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    v=data['parent'];blend=mark.r(data['blend']);sc=[mark.r(x) for x in data['scale']]
    P=pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    face=int(os.environ['TIME_FACE']);src=fc.Enclosure(face,face,1,8192,v,blend,sc,model)
    cf=geom.polynomial(model,v,A(face));factor=1-blend*(1-face)**2;ab=geom.ambient([s*factor for s in cf[:39]])
    assert mark.r(src.scale.u)*(A(ab[1][1])/mark.Q)<A(3)/2
    Lu=mark.proof.endpoints(src.b.L,Q)
    nx=4;nu=8;ids=np.arange(8*nx*nu);a,b=np.triu_indices(len(ids));history=[];t0=time.monotonic()
    for level in range(9):
        uid=np.unique(np.r_[a,b]);ia=cloud(src,uid,nx,nu);sa=np.searchsorted(uid,a);sb=np.searchsorted(uid,b)
        mask=np.empty(len(a),dtype=bool)
        for k in range(0,len(a),65536):
            h=k+65536;mask[k:h]=tests(sa[k:h],sb[k:h],ia,ia,Lu)
        a=a[mask];b=b[mask];history.append([nx,nu,len(mask),int(mask.sum()),len(uid)])
        print('REMOTE',face,history[-1],time.monotonic()-t0,flush=True)
        if not len(a):break
        if len(a)*16>6500000 or level==8:break
        aa=split(a,nx,nu);bb=split(b,nx,nu)
        na=np.repeat(aa,4,axis=1).ravel();nb=np.tile(bb,(1,4)).ravel()
        # Distinct unordered parent pairs cannot produce duplicate unordered
        # child pairs. For a common parent discard the reversed child order.
        take=np.repeat(a!=b,16)|(na<=nb);a=np.minimum(na[take],nb[take]);b=np.maximum(na[take],nb[take])
        nx*=2;nu*=2
    np.savez_compressed('repaired-torus-remote-chords-at-face-%d.npz'%face,a=a,b=b,nx=nx,nu=nu,history=history)
    out=dict(face=face,r='237/250',history=history,remaining=len(a),elapsed=time.monotonic()-t0)
    with open('repaired-torus-remote-chords-at-face-%d.json'%face,'w') as f:json.dump(out,f)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
