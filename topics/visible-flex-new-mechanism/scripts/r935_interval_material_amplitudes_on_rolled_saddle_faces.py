"""Interval endpoint registration for all eight material points and the signed early image test."""
from fractions import Fraction as Q
from mpmath import iv
from r935_exact_eight_witness_amplitudes_for_an_affine_cartesian_field import determinant,davenport,dot
from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import HEIGHT,KAPPA,EXACT
from r935_material_stadium_between_two_displaced_parallel_planar_ports import MARKS
from r935_global_saddle_face_spins_and_spatial_fields import RADIUS


def exact(W,q,canonical,continuous_primitive,extra=None,diameter_upper=None):
    iv.dps=50
    def F(v):return Q.from_float(float(v))
    def I(v):
        v=Q(v);return iv.mpf(v.numerator)/v.denominator
    h=Q(EXACT['face_height']) if canonical else F(HEIGHT)
    kap=Q(EXACT['shear']) if canonical else F(KAPPA)
    r=Q(EXACT['material_circle']) if canonical else F(RADIUS)
    co=[[[F(c) for c in row] for row in group] for group in q.reshape(3,W.rank,3)]
    def features(x,y,z):
        a=x/2;b=y/2;c=z/h if canonical else z*F(1./HEIGHT)
        row=[a,b,a*b,a*c,b*c,a*a,b*b,c*c]
        for f in ((1+c)/2,(1-c)/2):row.extend((f*a,f*b,f*(a*a-b*b),f*a*b))
        for xx,yy,zz,rad in W.centers:
            inv=1/F(rad)**2 if canonical else F(1./rad**2)
            ds=(x-F(xx))**2+(y-F(yy))**2+(z-F(zz))**2
            row.append(max(Q(0),1-ds*inv)**4)
        fac=Q(3,10) if canonical else F(.3)
        return row+[1,c,fac*x**3,fac*y**3]
    def point(x,y,sign):
        if W.kind=='spin':return [I(-sign*y),I(sign*x),I(sign*h)]
        bp,bm,swap,phase=W.par;b=F(bp if sign==1 else bm);sw=int(swap) and sign==-1
        if sw:x,y=y,x
        # At these four planar labels either y=0 or x=0. D(0)=e_y exactly.
        X=[I(x),I(y),I(sign*h)];k=I(b/kap);L=iv.sqrt(1+k*k)
        if x!=0 and b!=0:
            if continuous_primitive:
                n=256
                steps=[(Q(2*i+1,2*n),Q(1,n)) for i in range(n)]
            else:steps=[(F(s),F(w)) for s,w in zip(*W.rule)]
            for s,w in steps:
                v=I(kap*x*s);angle=iv.atan2(v,iv.mpf(1))*L
                om=1-iv.cos(angle);sn=iv.sin(angle)
                dn=(-om*k*k/(L*L),om*k/(L*L),-sn*k/L)
                X=[a+I(w*x)*d for a,d in zip(X,dn)]
            if continuous_primitive:
                rem=I(abs(b)*x*x/(4*n))*iv.mpf([-1,1])
                X=[a+rem for a in X]
        if sw:X[0],X[1]=X[1],X[0]
        phi=I(sign*F(phase))*iv.pi/2;c=iv.cos(phi);s=iv.sin(phi)
        return [c*X[0]-s*X[1],s*X[0]+c*X[1],X[2]]
    xx=[];yy=[]
    for sign in (1,-1):
        for a,b in ((r,0),(0,r),(-r,0),(0,-r)):
            a,b=Q(a),Q(b);xx.append([I(a),I(b),I(sign*h)])
            f=features(a,b,sign*h);Y=point(a,b,sign)
            add=extra('endpoint',a,b,sign,canonical) if extra is not None else (0,0,0)
            yy.append([v+I(sum(w*p[j] for w,p in zip(f,co[0])))+add[j] for j,v in enumerate(Y)])
    mu=[sum(v[j] for v in yy)/8 for j in range(3)]
    yy=[[v[j]-mu[j] for j in range(3)] for v in yy]
    C=[[sum(v[i]*x[j] for v,x in zip(yy,xx))/8 for j in range(3)] for i in range(3)]
    K=davenport(C);threshold=I(Q(3,10)*Q(EXACT['diameter_upper'] if diameter_upper is None else diameter_upper))
    B=(sum(dot(x,x) for x in xx)/8+sum(dot(y,y) for y in yy)/8-threshold**2)/2
    signs=[]
    for sg in (-1,1):
        A=[[B*(i==j)+sg*K[i][j] for j in range(4)] for i in range(4)]
        ds=[determinant([row[:n] for row in A[:n]]) for n in range(1,5)]
        signs.append([1 if d.a>0 else (-1 if d.b<0 else 0) for d in ds])
    coords=[(Q(-59,50),Q(-13,100)),(Q(-41,50),Q(-13,100))] if canonical else [(F(a),F(b)) for a,b,*_ in MARKS[:2]]
    (x0,y),(x1,_)=coords;dx=x1-x0
    f0,f1=[features(a,b,-h) for a,b in coords]
    dv=[sum((z-w)*(p[j]+4*s[j]) for w,z,p,s in zip(f0,f1,co[0],co[1])) for j in range(3)]
    ds=I(kap*y*dx)+iv.mpf([-1,0])*I(Q(14,1000))
    if W.kind=='spin':
        dz=-iv.pi/2*I(kap*(x1*x1-x0*x0))
        vx=I(dv[0])
    else:
        dz=iv.mpf(0);vx=I(dv[0]+dx/Q(2**20))
    if extra is not None:
        a,b=(extra('initial_velocity',x,y,-1,canonical) for x in (x0,x1))
        vx+=b[0]-a[0];dz+=b[2]-a[2]
    deriv=2*(I(dx)*vx+ds*(dz+I(dv[2])))
    return dict(terminal_two_chiralities=all(z==1 for row in signs for z in row),all_leading_signs=signs,
                marker_squared_distance_derivative=str(deriv),noncongruence=bool(deriv.a>0 or deriv.b<0),
                radius=r.__str__(),continuous_primitive=continuous_primitive)
