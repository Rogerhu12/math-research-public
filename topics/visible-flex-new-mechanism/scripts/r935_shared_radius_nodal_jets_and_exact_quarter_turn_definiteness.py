"""Exact pointwise second-jet tests at shared Hermite nodes and the four true quarter-turn labels."""
from fractions import Fraction as Q
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,CV,V0,LENGTH,WAIST


def dy(x):return Q.from_float(float(x))


def clock_data(y,F,finite_coefficients):
    a=dy(A);v=dy(V0);e=dy(CV)
    L=dy(LENGTH) if finite_coefficients else Q(6,5)
    b=dy(LENGTH/A-(V0+CV)/2) if finite_coefficients else L/a-(v+e)/2
    dv=dy(CV-V0) if finite_coefficients else e-v
    delta=dy(F.r1-WAIST) if finite_coefficients else dy(F.r1)-dy(WAIST)
    x=y/a
    def s5(t):return t**3*(10+t*(-15+6*t))
    def ds(t):return 30*t**2*(1-t)**2
    s=a*(v*x+dv*x**4*(Q(5,2)-3*x+x*x)+b*x**4*(35+x*(-84+x*(70-20*x))))
    m=v+dv*s5(x)+140*b*x**3*(1-x)**3
    my=(dv*ds(x)+420*b*x*x*(1-x)**2*(1-2*x))/a
    w=s/L;D=dy(WAIST)+delta*s5(w)
    if not (0<=x<=1 and D>0 and m>0):raise ValueError('expected one positive central material cell')
    Ds=delta*ds(w)/L
    K=-delta*60*w*(1-w)*(1-2*w)/(L*L*D)
    return m,my,D,Ds*m,K


def six_at(c,quarter):
    out=[]
    for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        level=Q(0)
        for k,z in enumerate(c[i]):
            # Real numerator of z*exp(i*k*p)*(i*k)**j at p=quarter*pi/2.
            re,im=dy(z.real),dy(z.imag)
            v=(re,-im,-re,im)[(quarter*k+j)%4]
            level+=v*k**j*(1 if k==0 else 2)
        out.append(level)
    return out


def test(s,we):
    r,ry,rp,ryy,ryp,rpp=s;m,my,D,Dy,K=we
    k11=m*m-ry*ry;k12=-ry*rp;k22=D*D-rp*rp
    det=k11*k22-k12*k12
    if r<=0 or k11<=0 or det<=0:return 'not positive reduced metric',None
    a=ryy-my/m*ry;b=ryp-Dy/D*rp;c=rpp+D*Dy/(m*m)*ry
    t=r*(K-(a*c-b*b)/det)
    J=(a+t*k11,b+t*k12,c+t*k22);dd=J[0]*J[2]-J[1]**2
    if dd<=0:return 'has a real isotropic direction',None
    name='positive definite' if J[0]>0 else 'negative definite'
    return name,dict(leading=J[0],mixed=J[1],trailing=J[2],determinant=dd,
                     score=dd/max(abs(x) for x in J)**2)


def certificates(tab,F):
    counts={};n=0;witness=None;score=Q(-1)
    for i,y in enumerate(tab.y):
        a=dy(y);models=[clock_data(a,F,v) for v in (False,True)]
        for j in range(4):
            s=six_at(tab.c[i],j);v=[test(s,m) for m in models];tags=[x[0] for x in v]
            name=' / '.join(tags);counts[name]=counts.get(name,0)+1;n+=1
            if tags[0]!=tags[1] or any(x[1] is None for x in v):continue
            h=min(x[1]['score'] for x in v)
            if h>score:
                score=h;witness=dict(knot=i,y=str(a),quarter_turn=j,definiteness=tags[0],
                         forms=[{k:str(b) for k,b in z[1].items() if k!='score'} for z in v])
    return dict(point_count=n,classification_counts=counts,exact_definite_witness=witness,
                ideal_coefficient_order=['stated length 6/5 and stored endpoints','explicit binary polynomial constants'],
                excludes_prescribed_radius_at_exact_metric=witness is not None,
                quantitative_gram_floor=None,scope='shared dyadic radius nodal jets, exact quarter-turn Fourier values, two explicit smooth coefficient interpretations; binary evaluation errors separate')
