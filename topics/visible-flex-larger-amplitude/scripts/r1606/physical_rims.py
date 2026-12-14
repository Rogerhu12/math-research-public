"""Directed geometric certification on one frozen dihedral sphere.
The two audit modes cover compact latitudes and the entire polar ray.
No numerical outputs are read as initial values or as derivative bounds.
"""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_r1606_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
from fractions import Fraction as F
from math import comb,factorial
import json,os
from pathlib import Path
from flint import arb,ctx

ctx.prec=128
A=arb
def ar(x):
    x=F(x);return A(x.numerator)/x.denominator
Bf=F("0.5704");B=ar(Bf);L=ar(".2415");e=ar(".332");beta=ar(".12")
R=ar(".329"); C=ar("3.025"); diam=ar("3.28")
pfs=[F(i) for i in ("1.4375",".546",".502",".565","1")]
def finite(x):
    if isinstance(x,int):x=A(x)
    if not x.is_finite():raise ValueError("nonfinite enclosure")
    return x
def hi(x):return finite(x).upper()
def lo(x):return finite(x).lower()
def hull(a,b):return finite(a.union(b))
def absolute(x):return hi(abs(x))
def square(x):
    a=lo(abs(x));a=a if a>0 else A(0)
    return hull(a*a,absolute(x)**2)
def add(x,y):
    return [(x[i] if i<len(x) else 0)+(y[i] if i<len(y) else 0) for i in range(max(len(x),len(y)))]
def scale(x,a):return [v*a for v in x]
def mul(x,y):
    o=[F(0)]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):o[i+j]+=a*b
    return o
def deriv(x):return [i*v for i,v in enumerate(x) if i] or [F(0)]
def spatial(x):return mul(deriv(x),[1,0,-1])
bern=[F(0)]*5
for i,p in enumerate(pfs):
    for j in range(5-i):bern[i+j]+=p*comb(4,i)*comb(4-i,j)*(-1)**j
phi=[F(0)]*12
for i,a in enumerate(bern):phi[3+2*i]=a
V=add(scale(mul(phi,phi),Bf**2),scale(spatial(phi),-Bf/2))
def table(x):
    y=[sum(v*comb(j,i)*(-1)**i for j,v in enumerate(x) if j>=i) for i in range(len(x))]
    return list(map(ar,x)),list(map(ar,y))
def val(c,t):
    coeff,x=(c[1],1-t) if t>ar(".5") else (c[0],t)
    v=A(0)
    for a in reversed(coeff):v=v*x+a
    return v
polys=[phi,spatial(phi),spatial(spatial(phi))]
P=[table(v) for v in polys]
PD=[]
for v in polys:
    row=[]
    for j in range(4):
        row.append(table(scale(v,F(1,factorial(j)))))
        v=deriv(v)
    PD.append(row)
def phi_val(j,t):
    mid=t.mid();dx=t-mid;row=PD[j]
    return val(row[0],mid)+dx*(val(row[1],mid)+dx*(val(row[2],mid)+dx*val(row[3],t)))
tabV=table(V)
a,b=[F(1)],[F(0)];jet=[]
for i in range(7):
    jet.append((table(a),table(b)))
    a,b=add(spatial(a),mul(b,V)),add(a,spatial(b))
def jd(i,t,g,gp):
    a,b=jet[i];return val(a,t)*g+val(b,t)*gp

def h_at(x,t):
    # f is even, f(0)=0, f'=t^3 times the Bernstein polynomial.
    v=x.cosh().log()
    f=A(0)
    for i,c in enumerate(bern):
        v-=t**(2*i+2)/(2*i+2)
        f+=ar(c)*v
    return (-2*B*f).exp()

def march(g,gp,I,x,dx):
    return _material_formulas_v2.march(A, absolute, factorial, finite, hull, jd, square, tabV, val, g, gp, I, x, dx)

def dot(v,w):return sum(a*b for a,b in zip(v,w))
def cross(v,w):
    return tuple(v[i-2]*w[i-1]-v[i-1]*w[i-2] for i in range(3))
def norm2(v):return sum(map(square,v))
def check_geom(X,U,V,UU,UV,VV,sign):
    return _material_formulas_v2.check_geom(C, R, beta, cross, dot, norm2, square, X, U, V, UU, UV, VV, sign)

def cap_fields(cell):
    return _material_formulas_v2.cap_fields(B, L, h_at, phi_val, square, cell)
def check_diameter(r,a,b,z):
    return all(4*(square(r+j*e*a)+square(z+j*e*b))<square(diam) for j in (-1,1))
def label_ok(lbl,co,si):
    return _material_formulas_v2.label_ok(ar, e, hi, lo, square, lbl, co, si)
def evaluate_x(data,co,si):
    return _material_formulas_v2.evaluate_x(ar, check_geom, e, data, co, si)

def polar_data(r,k,z,t,u):
    return _material_formulas_v2.polar_data(B, L, phi_val, square, r, k, z, t, u)

def interval_data(data,co,si):
    r,k,z,u,w,a,a2,j,j2,up=data;h=square(r)*k;ev=e*r*k
    U=(1+e*h*a*co,-e*h*a*si/2,r*(-L/u+e*k*j*co))
    V=(-ar("1.5")*e*h*si,A(1),-2*ev*w*si/L)
    UU=(ev*a2*co,-ev*a2*si/2,-L/u-L*up/u**3+e*k*j2*co)
    UV=(-ar("1.5")*ev*(a-1)*si,A(0),-2*e*k*(j-w/L)*si)
    VV=(ev*(a-3)*co,-ev*(a+3)*si/2,-L/u+e*k*(j-4*w/L)*co)
    N=cross(U,V);det=norm2(N);aa=norm2(U);bb=dot(U,V);cc=norm2(V)
    if not det>0:return None
    su,sv,sw=[dot(N,v) for v in (UU,UV,VV)]
    if not (N[2]>0 and su<0 and su*sw>square(sv)):return None
    K=(su*sw-square(sv))/square(det)
    def gj(X):
        x,y=dot(X,U),dot(X,V)
        return (cc*x-bb*y)/det,(aa*y-bb*x)/det
    G0,G1,G2=[gj(v) for v in (UU,UV,VV)]
    def adjust(H,d):return tuple(a-b[0]*d[0]-b[1]*d[1] for a,b in zip(H,(G0,G1,G2)))
    def trace(H):return (cc*H[0]-2*bb*H[1]+aa*H[2])/det
    def norm(d):return (cc*square(d[0])-2*bb*d[0]*d[1]+aa*square(d[1]))/det
    db=(r*k*j*co,-2*r*k*w*si/L)
    Hb=adjust((k*j2*co,-2*k*(j-w/L)*si,k*(j-4*w/L)*co),db)
    S=Hb[0]*Hb[2]-square(Hb[1])+K*det*norm(db)
    dh=(L*r/u,A(0));Hh=adjust((L/u+L*up/u**3,A(0),L/u),dh)
    Qh=Hh[0]*Hh[2]-square(Hh[1])+K*det*norm(dh)
    if not Qh>0:return None
    ratio=S/Qh
    return ratio,(aa,bb,cc,det,dh,db,G2,r,k,w)

def inner_interval(x,limit):
    low=max(lo(x),lo(limit));up=min(hi(x),hi(limit))
    if low>up:raise ValueError("inconsistent analytic bounds")
    return hull(low,up)


def rim_data(edge,q):
    phi=2*q;co,si=phi.cos(),phi.sin()
    ratio,aux=interval_data(edge,co,si)
    aa,bb,cc,det,dh,db,G2,r,k,w=aux
    speed=r*cc.sqrt()
    kg=(1/r-G2[0])*det.sqrt()/(cc*cc.sqrt())
    h=square(r)*k
    ccq=4*e**2*(ar("2.25")*square(h)+4*square(r*k*w/L))*si*co
    # D=-b*cos(2q), using inward conormal and positive boundary arclength.
    Ds=-db[1]/cc.sqrt()
    Dss=4*k*w*co/(L*cc)+ccq*db[1]/(2*r*square(cc))
    return speed,kg,Ds,Dss,cc,bb,det,dh[0],db[0],db[1]


def angle_rate(parts,lower,upper,gap,alpha):
    speed,kg,Ds,Dss,c,b,det,Hr,br,bt=parts
    diff=inner_interval(square(e)-square(alpha),hull(A(0),hi(square(e))))
    slopes=[]
    for ratio in (lower,upper):
        scale=(1+ratio*diff).sqrt()
        n=-(c*(scale*Hr-alpha*br)+b*alpha*bt)/(c*det).sqrt()
        slopes.append(n)
    N=hull(*slopes);ws=alpha*Ds;wss=alpha*Dss
    horizontal=1-square(ws)
    nz2=inner_interval(horizontal-square(N),hull(gap,A(1)))
    f=(kg-N*wss/horizontal)/nz2.sqrt()
    if not hi(f)>0:raise ValueError("turning")
    f=hull(max(A(0),lo(f)),hi(f))
    return f*speed,horizontal.sqrt()*speed,N,f


def main():
    tag=int(os.environ["SCIENCE_INPUT"]);X=F(tag,8);step=ar(1)/512
    lower,upper,gap={
        24:("-.439",".542",".000047"),26:("-.439",".341",".086803"),
        28:("-.439",".201",".247686"),32:("-.439","-.008",".561914")
    }[tag]
    lower,upper,gap=map(ar,(lower,upper,gap))
    g,d,I=A(1),A(0),A(0)
    for i in range(int(512*X)):
        (g,d,I),_=march(g,d,I,i*step,step)
    r=1/g;t=ar(X).tanh();edge=polar_data(r,h_at(ar(X),t)*square(g),L*I,t,d/g)
    count=1024;dq=A.pi()/(2*count);nalpha=128
    nodes=[i*dq for i in range(count+1)]
    parts=[rim_data(edge,hull(nodes[i],nodes[i+1])) for i in range(count)]
    Rc=sum(p[0]*dq for p in parts)*2/A.pi()
    scalars={};overall=[A(0)]*3
    for tagalpha in list(range(nalpha))+["terminal","initial"]:
        if tagalpha=="terminal":alpha=A(0)
        elif tagalpha=="initial":alpha=e
        else:alpha=hull(e*tagalpha/nalpha,e*(tagalpha+1)/nalpha)
        values=[angle_rate(p,lower,upper,gap,alpha) for p in parts]
        forward=[A.pi()/2];back=[A.pi()]*(count+1)
        for rate,v,n,f in values:forward.append(forward[-1]+dq*rate)
        for j in range(count-1,-1,-1):back[j]=back[j+1]-dq*values[j][0]
        theta=[inner_interval(a,b) for a,b in zip(forward,back)]
        dx=[];dy=[];width=A(0);angle_domain=hull(A.pi()/2,A.pi())
        for i,(_,v,n,f) in enumerate(values):
            turn=inner_interval(hull(theta[i],theta[i+1]),angle_domain)
            dx.append(-dq*v*turn.cos());dy.append(dq*v*turn.sin())
            width=max(width,hi(hi(theta[i])-lo(theta[i])))
        xx=[A(0)]*(count+1);yy=[A(0)]
        for j in range(count-1,-1,-1):xx[j]=xx[j+1]+dx[j]
        for val in dy:yy.append(yy[-1]+val)
        errx=max(hi(hi(v)-lo(v)) for v in xx);erry=max(hi(hi(v)-lo(v)) for v in yy)
        overall=[max(a,b) for a,b in zip(overall,(width,errx,erry))]
        if tagalpha in ("terminal","initial",0,64,127):
            vals=[]
            for j in (0,256,512,768,1024):
                _,_,n,f=angle_rate(rim_data(edge,nodes[j]),lower,upper,gap,alpha)
                # theta'_s equals plane curvature only at constant height.
                vals.append(dict(j=j,x=str(xx[j]),y=str(yy[j]),angle=str(theta[j]),
                                 inward_normal=str(n),turn_per_arclength=str(f)))
            scalars[str(tagalpha)]=vals
        if tagalpha=="terminal":
            for row in vals:
                j=row["j"]
                _,_,_,f=angle_rate(rim_data(edge,nodes[j]),lower,upper,gap,alpha)
                row["circle_curvature_difference"]=str(f-1/Rc)
    result=dict(tag=tag,radius=str(r),circle_from_length=str(Rc),all_parameter_widths=list(map(str,overall)),
                full_angle_boxes=count,continuous_parameter_boxes=nalpha,special_traces=scalars)
    print("R1604_ALL_CAP_RIMS",tag,*overall,scalars["terminal"][0]["circle_curvature_difference"],
          scalars["terminal"][2]["circle_curvature_difference"],flush=True)
    Path("physical_rims.json").write_text(json.dumps(result,allow_nan=False)+"\n")


if __name__=="__main__":main()
