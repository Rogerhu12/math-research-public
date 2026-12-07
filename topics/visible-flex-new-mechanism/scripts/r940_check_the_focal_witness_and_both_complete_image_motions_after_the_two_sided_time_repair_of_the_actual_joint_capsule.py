"""Directional curvature and whole endpoint images of the new double-field capsule."""
from pathlib import Path
import json,time
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
from flint import arb,ctx
import witness as wi
from peak import Shape,sites
A=arb
Z=A(0);ONE=A(1)
def dot(x,y):return sum((a*b for a,b in zip(x,y)),Z)
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
def size(x):return sum((a**2 for a in x),Z).nonnegative_part().sqrt()
def plane(t,xi,u):
    a,L,K,k,ht,h=wi.read_params(t);r0=(h/2).cos()+A(0,h*h);S=(A.pi()+h)/2
    v=h+xi*(S-h);beta=v-h/2;sb,cb=beta.sin(),beta.cos()
    C=[(k*L/2).sin()/k+A(0,(2*k*h*h).abs_upper()),2*(k*L/4).sin()**2/k+A(0,(2*k*h*h).abs_upper()),Z]
    co,si=(K/2).cos(),(K/2).sin();T=[co,si,Z];n=[-si,co,Z];b=[Z,Z,ONE];cu,su=u.cos(),u.sin()
    au=[cu*x+su*y for x,y in zip(n,b)];e=[su*x-cu*y for x,y in zip(n,b)]
    rad=cb/r0;ax=(h*A(1,h*h)+sb-(h/2).sin())/r0
    pos=[c+a*(ax*x+rad*y) for c,x,y in zip(C,T,au)]
    tan=[cb*x-sb*y for x,y in zip(T,au)];N=[sb*x+cb*y for x,y in zip(T,au)]
    H=[-r0/a*v for v in N]
    return [pos,tan,e,H,[Z,Z,Z],H]
def lift(w,mapper):
    rr=mapper.radius**2;n=6
    total=[mapper.bg]+[Z]*5
    num=[[Z]*3 for i in range(n)]
    for ctr,coef in zip(mapper.centers,mapper.c[4:-1]):
        d=[a-b for a,b in zip(w[0],ctr)]
        q=sum((a**2 for a in d),Z)/rr
        if q.lower()>=1:continue
        if q.upper()<1:
            t=1/(1-q);f=(-t).exp();fp=-f*t*t;fpp=f*(t**4-2*t**3)
        else:
            z=1/(1-q.lower())
            if not z>4:raise ArithmeticError('wide cutoff interval')
            f=wi.endpoints(Z,(-z).exp());fp=wi.endpoints(-(-z).exp()*z**2,Z)
            fpp=wi.endpoints(-2*(-z).exp()*z**3,(-z).exp()*z**4)
        dq=[2*dot(d,x)/rr for x in w[1:3]]
        ff=[f,fp*dq[0],fp*dq[1]]
        for m,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            dd=2*(dot(w[i+1],w[j+1])+dot(d,w[m+3]))/rr
            ff.append(fp*dd+fpp*dq[i]*dq[j])
        for m in range(n):
            total[m]+=ff[m]
            for j in range(3):num[m][j]+=ff[m]*(coef[j]-mapper.c[-1][j])
    if not total[0]>0:raise ArithmeticError('partition sum')
    V=[[num[0][j]/total[0] for j in range(3)]]
    for i in (1,2):V.append([(num[i][j]-V[0][j]*total[i])/total[0] for j in range(3)])
    for m,(i,j) in enumerate(((1,1),(1,2),(2,2))):
        V.append([(num[3+m][l]-V[0][l]*total[3+m]-V[i][l]*total[j]-V[j][l]*total[i])/total[0] for l in range(3)])
    out=[]
    for m in range(n):
        c=[w[m][k]-(mapper.origin[k] if m==0 else Z) for k in range(3)]
        out.append([w[m][j]+(mapper.c[0][j]+mapper.c[-1][j] if m==0 else Z)+
            sum((c[k]*mapper.c[1+k][j]/4 for k in range(3)),Z)+V[m][j] for j in range(3)])
    return out
def kappa(w):
    c=cross(w[1],w[2]);n=[v/size(c) for v in c]
    ii=[-dot(n,w[j]) for j in (3,4,5)];g=[dot(w[1],w[1]),dot(w[1],w[2]),dot(w[2],w[2])]
    forms=lambda h:np.array([[float(h[0].mid()),float(h[1].mid())],[float(h[1].mid()),float(h[2].mid())]])
    _,U=eigh(forms(ii),forms(g));v=wi.vector(U[:,-1]);p=[v[0]**2,2*v[0]*v[1],v[1]**2]
    return dot(p,ii)/dot(p,g),wi.bounds(size(c))
class Both:
    def __init__(self,one,two):self.one=one;self.two=two
    def value(self,x):
        v=self.one.value(x)
        return None if v is None else self.two.value(v)
def suggest(shape,t,f):
    p=sites(25,81);v=shape.field(t,p,f)[:,0];x=v[ConvexHull(v).vertices]
    c=(x.max(0)+x.min(0))/2
    yy=np.r_[c,np.max(np.linalg.norm(x-c,axis=1))**2+1e-5]
    so=minimize(lambda z:z[3],yy,jac=lambda y:np.array([0,0,0,1.]),method='SLSQP',constraints=[dict(type='ineq',
      fun=lambda z:z[3]-np.sum((x-z[:3])**2,1),jac=lambda z:np.column_stack([2*(x-z[:3]),np.ones(len(x))]))],options=dict(maxiter=75,ftol=1e-10))
    c=np.round(so.x[:3],8);R=float(np.linalg.norm(x-c,axis=1).max())
    return c,A(int(np.ceil((R+.055)*1000)))/1000
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    path=next(Path('prior').rglob('complete-joint-variable-initial-physical-capsule-and-full-nonlinear-material-longitudes.npz'))
    a=np.load(path);shape=Shape(a);scales=(.55,1.);results=[]
    for f in scales:
        report=[];tips=[];Ds=[]
        for i,t in ((0,0.),(-1,1.)):
            m1=wi.Mapper(shape.c[0][i],shape.h[0],shape.o[0]);m2=wi.Mapper(f*shape.c[1][i],shape.h[1],shape.o[1])
            # The coefficient product is defined in real arithmetic from the exact stored float and the specified scale.
            # Replace the temporary rounded products by exact Arb products, including the affine/background coefficients.
            frac=A(11)/20 if f==.55 else ONE;m2.c=[[frac*x for x in wi.vector(row)] for row in shape.c[1][i]]
            m2.radius=wi.dy(2.85);m2.bg=wi.dy(.005);mm=Both(m1,m2);par=wi.read_params(t);center,rad=suggest(shape,t,f)
            rec=wi.verify(t,mm,par,wi.vector(center),rad)
            # Use an exact enclosing radius rounded up from the conservative per-leaf displayed upper plus 10^-8.
            rad2=A(int(np.ceil((rec['largest_bound']+1e-8)*1e6)))/1000000
            dlo=2*min(rad,rad2)
            xx=[mm.value(wi.tip(side,par)) for side in (-1,1)]
            tipdist=size([b-a for a,b in zip(xx[0],xx[1])]);tips.append(tipdist);Ds.append(dlo)
            report.append(dict(t=t,center=center.tolist(),threshold=wi.bounds(rad),image_diameter_upper=wi.bounds(dlo),cover=rec,pole_chord=wi.bounds(tipdist)))
            if t:
                W=plane(t,A(364167)/1000000,A(3238867)/1000000)
                kap,rank=kappa(lift(lift(W,m1),m2))
        Rlo=tips[0]/10
        results.append(dict(scale=f,phases=report,material_excess=wi.bounds((tips[0]-tips[1])/2-3*Ds[0]/10),
           image_motion_lower=wi.bounds((tips[0]-Ds[1])/2),required_radius_lower=wi.bounds(Rlo),
           positive_directional_curvature=wi.bounds(kap),focal_violation=wi.bounds(kap*Rlo-1),
           focal_fails_for_every_admissible_radius=bool(kap*Rlo>1),rank=rank))
    summ=dict(runtime=time.monotonic()-tic,data=results,
      scope='The terminal focal witness is sufficient to reject the uncorrected physical coefficients if its lower product exceeds one. A single repaired curvature direction does not prove global reach. Complete endpoint motion bounds concern the same family and time.')
    (out/'joint-capsule-entire-image-motions-and-focal-witness.json').write_text(json.dumps(summ,indent=2)+'\n')
    print('DIRECTED_DOUBLE_FIELD_CAPSULE_WHOLE_MOTIONS_AND_FOCAL',json.dumps(summ),flush=True)
if __name__=='__main__':main()
