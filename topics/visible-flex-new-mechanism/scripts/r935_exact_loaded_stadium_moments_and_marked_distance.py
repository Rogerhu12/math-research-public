"""Use the true eight points at each finite load and the first marked-distance change."""
from fractions import Fraction as Q
from r935_exact_eight_witness_amplitudes_for_an_affine_cartesian_field import determinant,davenport,dot
from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import EXACT,HEIGHT,KAPPA
from r935_global_saddle_face_spins_and_spatial_fields import RADIUS
from r935_material_stadium_between_two_displaced_parallel_planar_ports import MARKS


def exact(W,q,first,canonical):
    def F(x):return Q.from_float(float(x))
    h=Q(EXACT['face_height']) if canonical else F(HEIGHT)
    k=Q(EXACT['shear']) if canonical else F(KAPPA)
    radius=Q(EXACT['material_circle']) if canonical else F(RADIUS)
    def pol(c,x,y):
        v=Q(0)
        for row in c[::-1]:
            a=Q(0)
            for z in row[::-1]:a=a*y+F(z)
            v=v*x+a
        return v
    def paint(x,y,sg,q):
        a=x/2;b=y/2;c=Q(sg) if canonical else sg*h*F(1./HEIGHT)
        s=[a,b,a*b,a*c,b*c,a*a,b*b,c*c]
        for f in ((1+c)/2,(1-c)/2):s.extend((f*a,f*b,f*(a*a-b*b),f*a*b))
        def bump(cx,cy,cz,r):
            inv=1/F(r)**2 if canonical else F(1./r**2)
            return max(0,1-inv*((x-F(cx))**2+(y-F(cy))**2+(sg*h-F(cz))**2))**4
        for xx,yy,zz,r in W.src.centers:s.append(bump(xx,yy,zz,r))
        fac=Q(3,10) if canonical else F(.3)
        s.extend((1,c,fac*x**3,fac*y**3))
        for center,r in W.centers:s.append(bump(*center,r))
        qs=q[:W.s0].reshape(W.scalars,3)
        v=[sum(w*F(z[j]) for w,z in zip(s,qs))+F(q[W.s0+j]) for j in range(3)]
        side=0 if sg==1 else 1
        co=q[W.s1+side*W.np:W.s1+(side+1)*W.np]
        for n,p in zip(co,W.polys):
            if n!=0:
                for j in range(3):v[j]+=F(n)*pol(p[j],x/3,y/3)
        return v
    xx=[];yy=[]
    for sg in (1,-1):
        for x,y in ((radius,0),(0,radius),(-radius,0),(0,-radius)):
            x=Q(x);y=Q(y);X=[x,y,sg*h];Z=paint(x,y,sg,q)
            ox,oy,oz=(F(v) for v in q[W.s0+3:W.s1]);shift=(oy*X[2]-oz*y,oz*x-ox*X[2],ox*y-oy*x)
            xx.append(X);yy.append([a+b+c for a,b,c in zip(X,Z,shift)])
    mu=[sum(v[i] for v in yy)/8 for i in range(3)];yy=[[v[i]-mu[i] for i in range(3)] for v in yy]
    C=[[sum(x[i]*y[j] for x,y in zip(yy,xx))/8 for j in range(3)] for i in range(3)]
    K=davenport(C);size=(sum(dot(x,x) for x in xx)+sum(dot(x,x) for x in yy))/8
    tested=[]
    for r in (Q(3,10),Q(299,1000),Q(29,100),Q(1,4),Q(1,5),Q(1,10),Q(1,20),Q(1,100)):
        threshold=r*Q(W.cfg['certified_initial_diameter_upper_rational'])
        upper=(size-threshold**2)/2;two=[]
        for sg in (1,-1):
            M=[[upper*(i==j)+sg*K[i][j] for j in range(4)] for i in range(4)]
            ds=[determinant([row[:z] for row in M[:z]]) for z in range(1,5)]
            two.append([int(v>0)-int(v<0) for v in ds])
        tested.append((str(r),two))
        if all(v>0 for s in two for v in s):break
    coords=[(Q(-59,50),Q(-13,100)),(Q(-41,50),Q(-13,100))] if canonical else [(F(x),F(y)) for x,y,*_ in MARKS[:2]]
    (x1,y),(x2,_)=coords;d=x2-x1
    v=paint(x1,y,-1,first);w=paint(x2,y,-1,first)
    # A true infinitesimal rigid rotation contributes zero to this squared-distance derivative.
    z0=k*y*d;dz=w[2]-v[2];h0=Q(14,1000)
    val=[2*(d*(w[0]-v[0])+(z0-j*h0)*dz) for j in (0,1)]
    return dict(two_chiralities=all(v>0 for s in tested[0][1] for v in s),tested_fractions=tested,
                noncongruence=bool(min(val)>0 or max(val)<0),
                marker_derivative_signs=[int(v>0)-int(v<0) for v in val],
                marker_interval_as_floats=[float(min(val)),float(max(val))])
