"""Directed true end constraints and two-ended flux screening before freezing a material target."""
import sys,json,math
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r940_fit_one_curvature_compatible_rotational_metric_and_two_certifiably_invertible_shears_on_the_real_elliptic_sphere import Ellipse,Developed,ShoulderEnd,Bank,RadialTarget,physical,fit_initial,monotone,evaluate

class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.l,self.h=a.l,a.h
        else:self.l,self.h=Q(a),Q(a if b is None else b)
    def __add__(a,b):
        b=I(b);return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-I(b)
    def __rsub__(a,b):return I(b)+-a
    def __mul__(a,b):
        b=I(b);m=[a.l*b.l,a.h*b.l,a.l*b.h,a.h*b.h];return I(min(m),max(m))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I(b)
        if b.l<=0<=b.h:raise ArithmeticError('zero divisor')
        return a*I(1/b.h,1/b.l)
    def bounds(self):return [math.nextafter(float(self.l),-math.inf),math.nextafter(float(self.h),math.inf)]
    def mid(self):return float((self.l+self.h)/2)
    def absmax(self):return max(abs(self.l),abs(self.h))

def square_root(a):
    a=I(a);n=1<<120
    return I(Q(math.isqrt(a.l.numerator*n*n//a.l.denominator),n),
             Q(math.isqrt(a.h.numerator*n*n//a.h.denominator)+1,n))

def dej(k,cc,x,i):
    n=len(k)-len(cc)-1;d=list(cc[i-n:i+1])
    for r in range(1,n+1):
        for j in range(n,r-1,-1):
            h=(x-k[i-n+j])/(k[i+1+j-r]-k[i-n+j]);d[j]=(1-h)*d[j-1]+h*d[j]
    return d[n]

def exact_inverse(a):
    n=len(a);v=[list(row)+[Q(int(i==j)) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        pivot=next(j for j in range(i,n) if v[j][i]);v[i],v[pivot]=v[pivot],v[i];f=v[i][i];v[i]=[q/f for q in v[i]]
        for j in range(n):
            if j!=i:
                c=v[j][i];v[j]=[a-c*b for a,b in zip(v[j],v[i])]
    return [row[n:] for row in v]

def true_target(d,cp,R):
    k=list(map(lambda x:Q(float(x)),d['curvature_knots']));kv=list(map(lambda x:Q(float(x)),d['velocity_knots']))
    vv=list(map(lambda x:Q(float(x)),d['velocity_coefficients']))
    L=sum(v*(kv[i+4]-kv[i])/4 for i,v in enumerate(vv))
    cp=[I(Q(float(q))) for q in cp];t=Q(2,25);lam=Q(3,25)
    z=I(t,(t*square_root(1+lam**2*Q(81,1000)**4/6)).h)
    J=square_root(1+lam**2*z*z*z*z/6)
    c0=R*J;d0=L*R*lam**2*z*z*z/3;d1=d0+L**2*R*lam**2*z*z*J*(k[6]-k[2])/4
    cp[0]=c0;cp[1]=c0+d0*(k[6]-k[1])/5;cp[2]=cp[1]+d1*(k[7]-k[2])/5
    cp[-1]=I(Q(3,10));cp[-2]=cp[-1]+L*(k[-2]-k[-7])/5;cp[-3]=cp[-2]+L*(k[-3]-k[-8])/5
    if "flat_final_span" in d and int(d["flat_final_span"]):
        for i in range(len(cp)-6,len(cp)):
            cp[i]=I(Q(3,10)+L*(1-sum(k[i+1:i+6])/5))
    return k,cp,L,z

def proof(d,controls,R):
    k,cs,L,z=true_target(d,controls,R);pi=I(Q('3.1415926535897927'),Q('3.1415926535897936'))
    diff=[5*(b-a)/(k[i+6]-k[i+1]) for i,(a,b) in enumerate(zip(cs[:-1],cs[1:]))]
    dd=[4*(b-a)/(k[i+6]-k[i+2])/L**2 for i,(a,b) in enumerate(zip(diff[:-1],diff[1:]))]
    t=[Q(i,5) for i in range(6)]
    inv=exact_inverse([[Q(comb(5,j))*u**j*(1-u)**(5-j) for j in range(6)] for u in t])
    def bern(y):return [sum(a*b for a,b in zip(row,y)) for row in inv]
    rank=Q(19,20);rp=Q(3,10);radius=Q(100);curv=Q(0);rect=[];cw=-Q(100);pola=-Q(100)
    for i in range(5,len(k)-6):
        for j in range(8):
            a=k[i]+(k[i+1]-k[i])*j/8;b=k[i]+(k[i+1]-k[i])*(j+1)/8
            xx=[a+(b-a)*q for q in t]
            yp=[dej(k,cs,q,i) for q in xx];ypp=[dej(k[2:-2],dd,q,i-2) for q in xx]
            cb=bern(yp);db=bern(ypp)
            for c,d2 in zip(cb,db):
                radius=min(radius,c.l)
                if c.l<=0:raise ArithmeticError('radius not certified positive')
                curv=max(curv,d2.absmax()/c.l)
                cw=max(cw,(-rank**2*d2+c-R-rank).h)
                pola=max(pola,(-rank**2*d2-c+rp).h)
            tv=sum((v-u).absmax() for u,v in zip(cb[:-1],cb[1:]))
            rect.append((xx[0],yp[0],ypp[0],tv))
    tv0=(cs[0]-R).absmax();full=sum(row[3] for row in rect);prefix=Q(0);worst=[Q(-100),Q(-100)];coords=[None,None]
    for xx,c,d2,tv in rect:
        vals=[(-rank**2*d2).l-rank-prefix-tv0,(-rank**2*d2).l-(full-prefix)]
        for i,v in enumerate(vals):
            if v>worst[i]:worst[i]=v;coords[i]=float(xx)
        prefix+=tv
    A=2*pi*L*sum(c*(k[i+6]-k[i])/6 for i,c in enumerate(cs))
    total=A+2*pi*R*(Q(2,5)+z)+pi*rp**2
    return dict(min_radius_lower=float(radius)-1e-12,whole_absK_upper=float(curv)+1e-12,
                conservative_waist_flux_upper=float(cw)+1e-12,conservative_polar_flux_upper=float(pola)+1e-12,
                conservative_waist_sufficient=bool(cw<=0),conservative_polar_sufficient=bool(pola<=0),
                actual_two_ended_violation_lower=[float(v)-1e-12 for v in worst],witness_xi=coords,
                longitudinal_length=float(L),full_north_target_area=total.bounds(),free_target_area=A.bounds(),
                angular_R=R.bounds(),endpoint_max_binary_adjustment=max(float((v-Q(float(w))).absmax()) for v,w in zip(cs,controls)))

def geometric_area(E,S,P,X,cc,mm,n):
    kk=np.unique(np.r_[np.arange(cc+5)/(cc+4),.04,.39,.63,.94])
    q,wt=np.polynomial.legendre.leggauss(n);s=np.concatenate([a+(b-a)*(q+1)/2 for a,b in zip(kk,kk[1:])])
    weights=np.concatenate([(b-a)*wt/2 for a,b in zip(kk,kk[1:])])
    u=2*np.pi*(np.arange(12*n)+.193)/(12*n)
    shape=Bank(E,S,P,s,u,cc,mm);w=shape.eval(X)
    ar=np.linalg.norm(np.cross(w[:,:,1],w[:,:,2]),axis=-1)
    return float(2*np.pi*weights@ar.mean(axis=1))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());w=np.load(sys.argv[2]);d=np.load(sys.argv[3]);sd=np.load(sys.argv[4]);R=I(*[Q(float(q)) for q in Path(sys.argv[5]).read_text().split()]);out=Path(sys.argv[6]);out.mkdir(exist_ok=True,parents=True)
    cp=d['radius_controls'];old=proof(d,cp,R)
    print('DIRECTED_ORIGINAL_TWO_ENDED_TARGET',json.dumps(old),flush=True);(out/'old-target.json').write_text(json.dumps(old,indent=2))
    E=Ellipse(sd['shape']);S=ShoulderEnd(E,Developed(sd['meridian_arclength'],sd['angle'],sd['position_radial_jet']))
    P=w['base_coefficients'];X=w['physical_coefficients'];cc=int(w['radial_count']);mm=int(w['modes'])
    areas=[geometric_area(E,S,P,X,cc,mm,n) for n in (8,15)]
    s=np.unique(np.r_[np.linspace(0,1,97),np.arange(1,cc+4)/(cc+4)]);u=np.linspace(0,np.pi/2,63)
    train=physical(E,S,P,X,cc,mm,s,u)
    fine=physical(E,S,P,X,cc,mm,np.unique(np.r_[s,(.33+np.arange(119))/119]),np.unique(np.r_[u,(.27+np.arange(69))*np.pi/138]))
    t=object.__new__(RadialTarget);t.k0=d['velocity_knots'];t.vs=d['velocity_coefficients'];t.vel=BSpline(t.k0,t.vs,3);t.ell=t.vel.antiderivative();t.L=float(t.ell(1)-t.ell(0))
    T=RadialTarget(E,P,s,np.sqrt(np.mean(train[2][:,0,0].reshape(len(s),len(u)),axis=1)),len(np.unique(d['curvature_knots']))-1)
    # Rebuild all endpoint and curvature equations with the restored, fixed original length.
    rat=T.L/t.L;T.eq[[1,4]]*=rat;T.eq[[2,5]]*=rat**2
    T.cbb*=rat**2;t.eq=T.eq;t.eqv=T.eqv;t.kt=T.kt;t.b=T.b;t.cb=T.cb;t.cbb=T.cbb
    # Second derivative / L**2 is the derivative in physical meridian length.
    tau=.95;k0=.985/tau**2;C=t.cb;H=t.cbb;nctrl=len(C);margin=2e-5
    t.ineq=np.vstack([H-k0*C,-H-k0*C,-C,-tau**2*H+C,-tau**2*H-C])
    t.cap=np.r_[np.full(2*nctrl,-2e-7),np.full(nctrl,-.285),
                np.full(nctrl,tau+E.R-margin),np.full(nctrl,-.30+margin)]
    # The exact polar endpoint has -r^2 C''-C=-.30. Endpoint control cannot have negative slack.
    t.cap[-nctrl:]=-.30-margin;t.cap[-1]=-.30+1e-12
    total=np.array([(t.kt[i+6]-t.kt[i])/6 for i in range(len(cp))])*2*np.pi*t.L
    limits=[]
    for side in (1,-1):
        ext=linprog(side*total,A_ub=t.ineq,b_ub=t.cap,A_eq=t.eq,b_eq=t.eqv,bounds=(.275,7.),method='highs')
        if not ext.success:raise ValueError('intrinsic area interval '+ext.message)
        limits.append(float(total@ext.x))
    target_area=float(np.clip(areas[-1],limits[0]+2e-5,limits[1]-2e-5))
    t.eq=np.vstack([t.eq,total]);t.eqv=np.r_[t.eqv,target_area]
    km=d['material_knots'];p=d['shear_controls']
    try:new,ep=fit_initial(t,*train,km,p)
    except ValueError:
        c=np.r_[np.zeros(len(cp)),1.];Eye=np.eye(len(cp));A0=np.vstack([np.c_[t.ineq,np.zeros(len(t.ineq))],
                 np.c_[Eye,-np.ones(len(cp))],np.c_[-Eye,-np.ones(len(cp))]])
        ext=linprog(c,A_ub=A0,b_ub=np.r_[t.cap,cp,-cp],A_eq=np.c_[t.eq,np.zeros(len(t.eq))],b_eq=t.eqv,
                    bounds=[(.275,7.)]*len(cp)+[(0,None)],method='highs')
        if not ext.success:raise ValueError(ext.message)
        new=ext.x[:-1];ep=None
    newproof=proof(d,new,R)
    vals=[]
    for bank in (train,fine):vals.append([float(v.max()) for v in evaluate(t,*bank,km,p,new)])
    answer=dict(previous=old,conditional_new_target=newproof,actual_Free_area_quadratures=areas,
         admissible_area_interval=limits,selected_physical_area=target_area,physical_area_quadrature_change=areas[-1]-areas[0],new_three_gram=vals,bisection_epigraph=ep,
         chart_bounds=monotone(km,p,t.vs),scope='physical area estimates are quadratures; target area and target curvature/flux bounds are directed')
    print('DIRECTED_NEW_AREA_AND_TWO_ENDED_TARGET',json.dumps(answer),flush=True)
    np.savez_compressed(out/'complete-frozen-elliptic-target-selected-with-both-end-fluxes.npz',**{**dict(d), 'radius_controls':new})
    (out/'summary.json').write_text(json.dumps(answer,indent=2))
if __name__=='__main__':main()
