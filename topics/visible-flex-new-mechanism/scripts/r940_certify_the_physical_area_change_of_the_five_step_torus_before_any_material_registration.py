"""Outward integration of the physical area two-form through both complete
ambient layers. The baseline tube area is integrated analytically. Two pure
second derivatives control the tensor midpoint remainder on each rectangle."""
import json,os,pathlib
from fractions import Fraction
from functools import lru_cache
import numpy as np
import r940_enclose_the_complete_focal_matrices_of_the_repaired_torus_in_the_original_spine_and_normal_angle as fc
import r940_certify_the_initial_diameter_and_both_terminal_displacements_after_the_five_returned_local_world_updates as five
from r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart import NorthBoundary
ar=fc.ar;A=fc.A;I=ar.I;mark=fc.mark;pr=mark.proof
Q=10**11
def cint(i):return I(i)
def trigtable(n,mid):
    dt=mark.pi/(4*n)
    zs=[pr.trig((i+A(1)/2)*dt if mid else mark.bx(i,i+1,1)*dt) for i in range(n)]
    return np.array([[pr.endpoints(v,Q) for v in z] for z in zs],dtype=np.int64)
@lru_cache(12)
def table(n,mid):return trigtable(n,mid)
def select(tab,i,j):
    if np.array_equal(j,i+1):
        L=tab[i,:,0];U=tab[i,:,1]
    else:
        L=np.stack([tab[a:b,:,0].min(0) for a,b in zip(i,j)]);U=np.stack([tab[a:b,:,1].max(0) for a,b in zip(i,j)])
    return [ar.quant(L[:,k],U[:,k],Q) for k in range(L.shape[1])]
def wave(z,h):
    s,c,s2,c2,s3,c3,s6,c6=z
    a=3*(1-h)/10;b=-99*h/200;g=4*ar.ai((A(3)/10).sqrt())*(1-h)
    return [[-s-3*a*s3,c-3*a*c3,g*c2+b*c6],
            [-c-9*a*c3,-s+9*a*s3,-2*g*s2-6*b*s6],
            [s+27*a*s3,-c+27*a*c3,-4*g*c2-36*b*c6],
            [c+81*a*c3,s-81*a*s3,8*g*s2+216*b*s6]]
# Taylor coefficients in one selected variable, with interval-valued entries.
class J:
    def __init__(self,v):self.v=v
    @staticmethod
    def lift(v,n):
        if isinstance(v,J):return v
        return J([v if isinstance(v,I) else I(v)]+[I(0)]*n)
    def __add__(self,b):
        b=J.lift(b,len(self.v)-1)
        return J([v+w for v,w in zip(self.v,b.v)])
    __radd__=__add__
    def __neg__(self):return J([-v for v in self.v])
    def __sub__(self,b):return self+(-J.lift(b,len(self.v)-1))
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if not isinstance(b,J):
            q=b if isinstance(b,I) else I(b);return J([v*q for v in self.v])
        return J([sum((self.v[k]*b.v[j-k] for k in range(j+1)),I(0)) for j in range(len(self.v))])
    __rmul__=__mul__
    def inv(self):
        a=self.v;v=[a[0].inv()]
        for j in range(1,len(a)):v.append(-v[0]*sum((a[k]*v[j-k] for k in range(1,j+1)),I(0)))
        return J(v)
    def __truediv__(self,b):
        if isinstance(b,J):return self*b.inv()
        return self*(b if isinstance(b,I) else I(b)).inv()
    def sqrt(self):
        a=self.v;v=[a[0].sqrt()]
        for j in range(1,len(a)):
            v.append((a[j]-sum((v[k]*v[j-k] for k in range(1,j)),I(0)))/(2*v[0]))
        return J(v)
    def gauss(self):
        a=self.v;v=[ar.gauss(a[0])]
        for j in range(1,len(a)):v.append(-sum((k*a[k]*v[j-k] for k in range(1,j+1)),I(0))/j)
        return J(v)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,b):return [x+y for x,y in zip(a,b)]
def scaled(a,b):return [x*b for x in a]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def norm(a):
    z=dot(a,a)
    # The zeroth coefficient is a sum of squares. Dependency-safe squaring
    # keeps all normals, speeds and angular rates positive on a sufficiently fine cell.
    z.v[0]=ar.ss([v.v[0] for v in a])
    return z.sqrt()
def vectors(w,shift,n):
    fac=[1,1,2,6]
    return [J([w[k+shift][i]/fac[k] for k in range(n+1)]) for i in range(3)]
def rates(w):
    p=vectors(w,0,2);q=vectors(w,1,2);s=norm(p)
    return norm(cross(p,q))/(s*s),s
def curve(src,nx,mid):
    n=src.nb;i=np.arange(nx,dtype=np.int64);stride=n//nx;assert nx*stride==n and (not mid or stride%2==0)
    lo=(i*stride+stride//2 if mid else i*stride);hi=(lo+1 if mid else (i+1)*stride)
    ab=np.asarray([src.b.time_range(a,b) for a,b in zip(lo,hi)],dtype=np.int64)
    z=select(table(nx,mid),i,i+1);zh=select(table(n,False),ab[:,0],ab[:,1])
    wg=wave(z,I(0));wh=wave(zh,ar.ai(src.h))
    r0,speed=rates(wg);rh,_=rates(wh)
    gamma=ar.ai(mark.bx(*src.b.oturn[-1],1)/mark.bx(*src.b.iturn[-1],1))
    a=gamma*r0.v[0]/rh.v[0];b=(gamma*r0.v[1]-rh.v[1]*a.sq())/rh.v[0]
    c=(2*gamma*r0.v[2]-2*rh.v[2]*a*a.sq()-3*rh.v[1]*a*b)/rh.v[0]
    ws=vectors(wh,0,3);inv=norm(ws).inv();td=[v*inv for v in ws]
    T=[];Ta=[]
    for v in td:
        p,q,r,s=v.v;ta=q*a;taa=2*r*a.sq()+q*b
        taaa=6*s*a*a.sq()+6*r*a*b+q*c
        T.append(J([p,ta,taa/2]));Ta.append(J([ta,taa,taaa/2]))
    speed=speed*ar.ai(pr.S)
    X=[]
    for k in range(3):
        xl=np.array([src.b.xl[l:h,k].min() for l,h in zip(lo,hi)])
        xu=np.array([src.b.xu[l:h,k].max() for l,h in zip(lo,hi)])
        v=ar.quant(xl,xu,pr.POS)
        X.append(J([v,speed.v[0]*T[k].v[0],(speed.v[1]*T[k].v[0]+speed.v[0]*T[k].v[1])/2]))
    return X,T,Ta,speed
def angle(n,mid):
    z=[2*mark.pi*(A(i)+A(1)/2)/n if mid else 2*mark.pi*mark.bx(i,i+1,n) for i in range(n)]
    return np.asarray([[pr.endpoints(v.cos(),Q),pr.endpoints(v.sin(),Q)] for v in z],dtype=np.int64)
def take(x,i,active,order):
    def at(v):return I(v.l[i],v.u[i]) if np.ndim(v.l) else v
    return J([at(x.v[0])]+[at(v) if active else I(0) for v in x.v[1:order+1]])
def tr(x,o):
    # The original material octant map includes only signed coordinate permutations.
    return mark.transform(x,o%2,o//2,False)
def field(X,N,cf,centers,widths,need_image):
    n=len(X[0].v)-1
    L=[[J.lift(cf[3*j+i]/4,n) for j in range(3)] for i in range(3)]
    C=[row.copy() for row in L];Y=[X[i]+dot(L[i],X) for i in range(3)] if need_image else None
    for i,(p,w) in enumerate(zip(centers,widths)):
        zz=cf[9+3*i:12+3*i];d=[X[k]-p[k] for k in range(3)]
        rr=dot(d,d);rr.v[0]=ar.ss([v.v[0] for v in d]);g=(rr/(2*w*w)).gauss()
        v=[-t*g/(w*w) for t in d]
        for a in range(3):
            if need_image:Y[a]=Y[a]+g*zz[a]
            for b in range(3):C[a][b]=C[a][b]+v[b]*zz[a]
    trace=C[0][0]+C[1][1]+C[2][2];co=[cross(C[1],C[2]),cross(C[2],C[0]),cross(C[0],C[1])]
    dc=[[co[i][j]-C[j][i]+(trace if i==j else 0) for j in range(3)] for i in range(3)]
    delta=[dot(row,N) for row in dc]
    return Y,delta
def integrand(src,layer,curve_data,ang,i,j,o,axis):
    order=0 if axis=='point' else 2
    X,T,Ta,H=curve_data
    X,T,Ta=[[take(v,i,axis=='arc',order) for v in w] for w in (X,T,Ta)]
    speed=take(H,i,axis=='arc',order)
    zero=J.lift(0,order);one=J.lift(1,order)
    ex=cross(T,[one,zero,zero]);e=scaled(ex,norm(ex).inv());f=cross(T,e)
    ci=ar.quant(ang[j,0,0],ang[j,0,1],Q);si=ar.quant(ang[j,1,0],ang[j,1,1],Q)
    co=J([ci,-si,-ci/2]) if axis=='angle' else J.lift(ci,order)
    ss=J([si,ci,-si/2]) if axis=='angle' else J.lift(si,order)
    N=add(scaled(e,co),scaled(f,ss))
    jac=speed-dot(Ta,N);N=tr(N,o);X=add(tr(X,o),N)
    Y,d1=field(X,N,src.c,src.centers,[ar.ai(A(21)/10)]*10,True)
    Y=scaled(Y,src.scale)
    _,d2=field(Y,add(N,d1),layer[0],layer[1],layer[2],False)
    dn=add(d1,d2);v=2*dot(N,dn)+dot(dn,dn)
    return (jac*v/(1+(1+v).sqrt())).v[-1]
def solve(book,model,j,den,n,nx,nu):
    src=fc.Enclosure(j,j,den,n,book['parent'],mark.r(book['blend']),[mark.r(x) for x in book['scale']],model,boundary_type=NorthBoundary)
    lay=five.Layer(book,src.x);old=fc.geom.polynomial(model,book['parent'],src.x);factor=1-mark.r(book['blend'])*(1-src.x)**2
    old=[v*factor if i<39 else v for i,v in enumerate(old)]
    scale=sum(x*y for x,y in zip(fc.rep.Hphi(src.x),[mark.r(z) for z in book['scale']]))
    centers=[[ar.ai(scale*z) for z in src.b.marked(Fraction(float(t)),2*mark.pi*mark.r(u),old)] for t,u,_ in book['sites']]
    lay=([ar.ai(v) for row in lay.C for v in row],centers,[ar.ai(v) for v in lay.scales])
    cg=curve(src,nx,False);cm=curve(src,nx,True);ag=angle(nu,False);am=angle(nu,True)
    da=ar.ai(mark.pi/(4*nx));du=ar.ai(2*mark.pi/nu)
    total_l=total_h=0
    rows=np.indices((nx,nu)).reshape(2,-1)
    for oc in range(8):
        for a in range(0,rows.shape[1],4096):
            i,k=rows[:,a:a+4096]
            z=integrand(src,lay,cm,am,i,k,oc,'point')
            sa=integrand(src,lay,cg,ag,i,k,oc,'arc')
            su=integrand(src,lay,cg,ag,i,k,oc,'angle')
            # Both pure derivatives above are stored as second Taylor coefficients.
            val=(z+sa*da.sq()/12+su*du.sq()/12)*da*du
            ll=np.floor(ar.down(val.l*Q)).astype(np.int64);uu=np.ceil(ar.up(val.u*Q)).astype(np.int64)
            assert np.max(abs(ll))<10**12 and np.max(abs(uu))<10**12
            total_l+=int(ll.sum());total_h+=int(uu.sum())
    area=scale**2*(2*mark.pi*src.b.L+mark.bx(total_l,total_h,Q))
    return pr.endpoints(area,Q)
def main():
    book=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    P=fc.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([fc.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    j=int(os.environ['PHASE_TICK']);den=int(os.environ.get('PHASE_DENOMINATOR','2'));out=[]
    for n,nx,nu in ((8192,64,64),(16384,128,128)):
        try:a,b=solve(book,model,j,den,n,nx,nu)
        except ArithmeticError as exc:
            print('UNRESOLVED LAYOUT',n,nx,nu,str(exc),flush=True)
            continue
        out.append([n,nx,nu,int(a),int(b)]);print('AREA',j,out[-1],flush=True)
        if b-a<.02*Q:break
    rec=dict(tick=j,den=den,area_unit=Q,whole_area_enclosed=bool(out),enclosures=out)
    with open('area-through-both-world-fields-%d.json'%j,'w') as f:json.dump(rec,f)
    print('RESULT '+json.dumps(rec,separators=(',',':')))
if __name__=='__main__':main()
