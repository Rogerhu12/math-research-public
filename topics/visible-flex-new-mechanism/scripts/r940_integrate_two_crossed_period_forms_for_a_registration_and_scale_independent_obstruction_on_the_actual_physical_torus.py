"""Certified Dirichlet energy of one globally single-valued bilinear test potential
plus its rational period form. Every cell lies in one polynomial piece. Both
ambient layers are exact. The trial PDE is irrelevant to the validity of the bound."""
import os,json
from pathlib import Path
from fractions import Fraction
import numpy as np
import r940_certify_the_physical_area_change_of_the_five_step_torus_before_any_material_registration as a
fc,ar,A,mark,pr=a.fc,a.ar,a.A,a.mark,a.pr
I,J=a.I,a.J
UNIT=10**12

def jet_sum(V,U,z):return [v+z*u for v,u in zip(V,U)]
def spatial_tr(V,oc,initial_sign):
    # q is the increasing first-octant angle. Odd pieces traverse q backwards
    # as the globally oriented angle alpha increases.
    sg=(-1)**(oc%2);vals=[]
    for k in range(len(V[0].v)):
        z=mark.transform([u.v[k] for u in V],oc%2,oc//2,False)
        vals.append([v*(initial_sign*(sg**k)) for v in z])
    return [J(list(q)) for q in zip(*vals)]

def frame_table(src,nx,oc,mid):
    stride=src.nb//nx;out=[]
    for i in range(nx):
        l=i*stride+(stride//2 if mid else 0);h=l+(1 if mid else stride)
        uv=[src.b.north.frame(l,h,ang,oc) for ang in (A(0),mark.pi/2)]
        out.append([[pr.endpoints(z,a.Q) for z in v] for v in uv])
    return np.asarray(out,dtype=np.int64)

def bishop_jet(vals,T,Ta,axis,n):
    v=vals
    if axis!='arc':return [J.lift(z,n) for z in v]
    t=[u.v[0] for u in T];q=[u.v[0] for u in Ta];r=[u.v[1] for u in Ta]
    k=ar.dot(q,v);z=ar.dot(r,v)
    # v'=-T(T'.v); T'.T=0 exactly.
    return [J([v[i],-t[i]*k,(-q[i]*k-t[i]*z)/2]) for i in range(3)]

def field(X,T,E,cf,centers,widths,need_x):
    n=len(X[0].v)-1
    L=[[J.lift(cf[3*j+i]/4,n) for j in range(3)] for i in range(3)]
    def affine(v):return [v[i]+a.dot(row,v) for i,row in enumerate(L)]
    v,w=affine(T),affine(E);y=affine(X) if need_x else None
    for i,(p,width) in enumerate(zip(centers,widths)):
        disp=[X[k]-p[k] for k in range(3)]
        sq=a.dot(disp,disp);sq.v[0]=ar.ss([d.v[0] for d in disp])
        g=(sq/(2*width*width)).gauss();h=-g/(width*width)
        dt=h*a.dot(disp,T);de=h*a.dot(disp,E);c=cf[9+3*i:12+3*i]
        v=jet_sum(v,c,dt);w=jet_sum(w,c,de)
        if need_x:y=jet_sum(y,c,g)
    return y,v,w

def test_form(i,j,nx,nu,trial,coeff,den,unit,axis,oc):
    n,m=trial.shape
    ix=oc*nx+(nx-1-i if oc%2 else i)
    A0=8*nx//n;B0=nu//m
    if A0*n!=8*nx or B0*m!=nu:raise ValueError('quadrature crosses a trial piece')
    k=ix//A0;l=j//B0;order=0 if axis=='point' else 2
    # The relative positions in a trial cell are exact dyadics.
    def frac(s,d):
        if axis=='point':return I(((s%d)+.5)/d)
        return I((s%d)/d,((s%d)+1)/d)
    root=ar.ai(1/(2*mark.pi))
    tx=J.lift(frac(ix,A0),order);ty=J.lift(frac(j,B0),order)
    if axis=='arc':tx.v[1]=n*root
    if axis=='angle':ty.v[1]=m*root
    p=trial[k,l];dx=trial[(k+1)%n,l]-p;dy=trial[k,(l+1)%m]-p
    xy=trial[(k+1)%n,(l+1)%m]-p-dx-dy
    # All stored integers fit exactly into binary64; the remaining arithmetic
    # uses the directed interval operations.
    assert max(np.max(abs(xy)),np.max(abs(dx)),np.max(abs(dy)))<2**52
    au=(J.lift(I(dx.astype(float)),order)+ty*I(xy.astype(float)))*(n*root/unit)+ar.ai(A(int(coeff[0]))/den)*root
    bu=(J.lift(I(dy.astype(float)),order)+tx*I(xy.astype(float)))*(m*root/unit)+ar.ai(A(int(coeff[1]))/den)*root
    return au,bu

def integrand(src,layer,data,ft,angles,i,j,oc,axis,trial,coeff,den,unit):
    n=0 if axis=='point' else 2;sg=(-1)**(oc%2)
    X,T,Ta,v=data
    X,T,Ta=[[a.take(q,i,axis=='arc',n) for q in Z] for Z in (X,T,Ta)]
    speed=a.take(v,i,axis=='arc',n)
    speed=J([u*(sg**k) for k,u in enumerate(speed.v)])
    X=spatial_tr(X,oc,1);T=spatial_tr(T,oc,sg);Ta=spatial_tr(Ta,oc,1)
    def unitvec(d):
        return [ar.quant(ft[i,d,k,0],ft[i,d,k,1],a.Q) for k in range(3)]
    U=bishop_jet(unitvec(0),T,Ta,axis,n);V=bishop_jet(unitvec(1),T,Ta,axis,n)
    C=ar.quant(angles[j,0,0],angles[j,0,1],a.Q);S=ar.quant(angles[j,1,0],angles[j,1,1],a.Q)
    co=J([C,-S,-C/2]) if axis=='angle' else J.lift(C,n)
    si=J([S,C,-S/2]) if axis=='angle' else J.lift(S,n)
    N=a.add(a.scaled(U,co),a.scaled(V,si));E=a.add(a.scaled(V,co),a.scaled(U,-si))
    ell=speed-a.dot(Ta,N);X=a.add(X,N)
    y,rt,re=field(X,T,E,src.c,src.centers,[ar.ai(A(21)/10)]*10,True)
    y=a.scaled(y,src.scale)
    _,rt,re=field(y,rt,re,layer[0],layer[1],layer[2],False)
    jac=a.norm(a.cross(rt,re))
    f,g=test_form(i,j,len(v.v[0].l),len(angles),trial,coeff,den,unit,axis,oc)
    b=jet_sum(a.scaled(re,f),rt,-ell*g);num=a.dot(b,b)
    num.v[0]=ar.ss([u.v[0] for u in b])
    return (num/(ell*jac)).v[-1]

def solve(book,data,phase,n,nx,nu,model):
    j=int(data['phase_ticks'][phase]);d=int(data['den_time'])
    src=fc.Enclosure(j,j,d,n,book['parent'],mark.r(book['blend']),
        [mark.r(z) for z in book['scale']],model,boundary_type=a.NorthBoundary)
    lay=a.five.Layer(book,src.x);old=fc.geom.polynomial(model,book['parent'],src.x)
    factor=1-mark.r(book['blend'])*(1-src.x)**2
    old=[v*factor if i<39 else v for i,v in enumerate(old)]
    scale=sum(x*y for x,y in zip(fc.rep.Hphi(src.x),[mark.r(z) for z in book['scale']]))
    centers=[[ar.ai(scale*z) for z in src.b.marked(Fraction(float(t)),2*mark.pi*mark.r(u),old)] for t,u,_ in book['sites']]
    layer=([ar.ai(v) for row in lay.C for v in row],centers,[ar.ai(v) for v in lay.scales])
    cf,cm=a.curve(src,nx,False),a.curve(src,nx,True);af,am=a.angle(nu,False),a.angle(nu,True)
    da=ar.ai(mark.pi/(4*nx));du=ar.ai(2*mark.pi/nu);total=[0,0]
    trial=data['potential'][phase];coeff=data['coeff'][phase];den=int(data['coeff_den']);unit=int(data['unit'])
    rows=np.indices((nx,nu)).reshape(2,-1)
    for oc in range(8):
        tab=frame_table(src,nx,oc,False);tm=frame_table(src,nx,oc,True)
        for l in range(0,rows.shape[1],4096):
            i,k=rows[:,l:l+4096];extras=(trial,coeff,den,unit)
            z=integrand(src,layer,cm,tm,am,i,k,oc,'point',*extras)
            sa=integrand(src,layer,cf,tab,af,i,k,oc,'arc',*extras)
            su=integrand(src,layer,cf,tab,af,i,k,oc,'angle',*extras)
            val=(z+sa*da.sq()/12+su*du.sq()/12)*da*du
            ll=np.floor(ar.down(val.l*UNIT)).astype(np.int64);uu=np.ceil(ar.up(val.u*UNIT)).astype(np.int64)
            if max(abs(ll).max(),abs(uu).max())>1e12:raise ArithmeticError('energy resolution')
            total[0]+=int(ll.sum());total[1]+=int(uu.sum())
    return total

def main():
    book=np.load(next(Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    data=np.load(next(Path('.').rglob('two-signed-rational-period-forms-in-the-raw-bishop-chart.npz')))
    P=fc.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([fc.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    phase=int(os.environ['FORM_PHASE']);out=[];faults=[]
    for n,nx,nu in ((16384,128,128),(32768,256,256)):
        try:lo,hi=solve(book,data,phase,n,nx,nu,model)
        except ArithmeticError as e:
            faults.append([n,nx,nu,str(e)]);continue
        out.append([n,nx,nu,lo,hi]);print('DIRICHLET',phase,out[-1],flush=True)
        if (hi-lo)<max(10**7,.001*hi):break
    d=dict(phase=phase,coeff=data['coeff'][phase].tolist(),den=int(data['coeff_den']),
           enclosing_unit=UNIT,integrals=out,faults=faults)
    with open('entire-closed-period-form-'+str(phase)+'.json','w') as f:json.dump(d,f)
    print('RESULT '+json.dumps(d,separators=(',',':')))
if __name__=='__main__':main()
