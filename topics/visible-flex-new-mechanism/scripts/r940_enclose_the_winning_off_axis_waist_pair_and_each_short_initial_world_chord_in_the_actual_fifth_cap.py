"""Certify a single saved path on the literal 114 initial sphere and its two terminal marks."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math
import sys
import numpy as np
from flint import arb, ctx
from r940_bound_the_true_arclength_inverse_of_the_fixed_macro_waist_on_its_entire_quadrant_and_all_material_seams import I, circle_lookup, trig, ell, cumulative, pi, q
from r940_measure_the_actual_two_second_forms_and_move_a_whole_cartesian_material_disk_on_the_selected_cap_pair import FinalPair
from r940_solve_the_complete_two_cap_linearized_three_Gram_problem_with_nonplanar_material_waist_loads_on_the_actual_fifth_sphere import Q0
from r940_bound_the_actual_initial_diameter_for_the_repaired_macro_cap_from_signed_radius_squares_and_its_recorded_world_displacements import integrated_chebyshev

def ar(x):
    if isinstance(x,arb):return x
    if isinstance(x,(int,np.integer)):return arb(int(x))
    if isinstance(x,Fraction):return arb(x.numerator)/x.denominator
    n,d=float(x).as_integer_ratio()
    return arb(n)/d

def hull(a,b):
    return (a+b)/2+arb(0,abs(a-b)/2)

def out(x):
    l=np.nextafter(float(x.lower()),-np.inf);h=np.nextafter(float(x.upper()),np.inf)
    if not (ar(l)<x.lower() and ar(h)>x.upper()):raise ArithmeticError('float display enclosure')
    return [float(l),float(h)]

def positive(x):
    if x<0:return arb(0)
    if x>0:return x
    return hull(arb(0),abs(x).upper())

def cardinal(x):
    return (positive(2-abs(x))**3-4*positive(1-abs(x))**3)/6

def cheb_primitive(row,x):
    return sum(ar(v)*w for v,w in zip(row,integrated_chebyshev(x,len(row))))

def spline(kn,y):
    # Every original knot and y is an exact dyadic. The last radial endpoint is unused.
    knots=[Fraction.from_float(float(v)) for v in kn]
    u=Fraction.from_float(y)
    b=[arb(int(t<=u<T)) for t,T in zip(knots,knots[1:])]
    for k in range(1,6):
        vals=[]
        for i in range(len(b)-1):
            v=arb(0)
            if knots[i+k]>knots[i]:v+=ar((u-knots[i])/(knots[i+k]-knots[i]))*b[i]
            if knots[i+k+1]>knots[i+1]:v+=ar((knots[i+k+1]-u)/(knots[i+k+1]-knots[i+1]))*b[i+1]
            vals.append(v)
        b=vals
    return b[3:-3]

class InitialPosition:
    def __init__(self,root,arc):
        field,=root.rglob('actual-distributed-global-two-cap-fields.npz')
        self.obj=FinalPair(root,field);D=self.obj.d;w=D.p.w;self.w=w
        self.P=len(w.mcoef);self.mint=[arb(0)]
        for c in w.mcoef:self.mint.append(self.mint[-1]+cheb_primitive(c,arb(1))/self.P)
        # Enclose the literal period scale and the ideal true integral normalization simultaneously.
        P=hull(ar(arc['P'][0]),ar(arc['P'][1]))
        self.scale=hull(2*arb.pi()/P,ar(D.p.scale[0]))
        if D.p.scale[0]!=D.p.scale[1]:raise ValueError('unequal physical waist normalization')

    def point(self,y,u):
        obj=self.obj;D=obj.d;w=self.w;Y=ar(y);n=self.P
        j=min(n-1,int(Fraction.from_float(y)*n));v=n*Y-j
        h=[]
        for row,p in zip(Q0,(0,0,1,1,2,2)):
            a=arb(0)
            for t in row[::-1]:a=a*v+ar(t)
            h.append(a/(n**p))
        def coeff(A,k):
            sr=arb(0);si=arb(0)
            for jj,dd,hj in zip((j,j+1,j,j+1,j,j+1),(0,0,1,1,2,2),h):
                c=A[jj,dd,k];sr+=hj*ar(np.real(c));si+=hj*ar(np.imag(c))
            return sr,si
        ru=(1-Y**4).sqrt();co=u.cos();si=u.sin();x=co;v0=si
        for k,f in enumerate(w.k):
            a,b=coeff(w.H,k);cc=(u*int(f)).cos();ss=(u*int(f)).sin()
            x+=a*cc-b*ss;v0+=a*ss+b*cc
        basez=self.mint[j]+cheb_primitive(w.mcoef[j],2*v-1)/n
        z=coeff(w.Z,0)[0]+(1-Y**4)*sum(coeff(w.Z,k)[0]*(2*k*u).cos() for k in range(1,w.Z.shape[-1]))
        X=[self.scale*ru*x,self.scale*ru*v0,hull(arb(1)/40,ar(.025))+basez+Y**7*z]
        rows=spline(D.b.kn,y);waves=[(int(k)*u).sin() if sn else (int(k)*u).cos() for k,sn in zip(D.b.mod,D.b.sine)]
        def add(rows,values):
            if len(rows)!=len(values):raise ValueError('basis size differs from literal initial coefficients')
            for wgt,row in zip(rows,values):
                for k in range(3):X[k]+=wgt*ar(row[k])
        add([v*z for v in rows for z in waves],D.co[0])
        local=[]
        for center,rr in zip(obj.loc,obj.width):
            ax=(ru*co-ar(center[0]))/ar(rr);ay=(ru*si-ar(center[1]))/ar(rr)
            b=positive(1-ax*ax-ay*ay)**4
            local.extend((b,b*ax,b*ay))
        add(local,obj.dc[0])
        disk=(1-Y).sqrt()
        t=min(Fraction(1),Fraction.from_float(y)/Fraction.from_float(.24));t=ar(t)
        gate=t**3*(10-15*t+6*t**2)
        add([gate*cardinal(obj.m*disk*co-int(i))*cardinal(obj.m*disk*si-int(j)) for i,j in obj.centers],obj.c[0])
        return X

def terminal(arc,scale,R,m,i):
    n=int(arc['n']);h=pi/(2*n);tab=circle_lookup(n);ix=np.arange(n+1)
    c,s=trig(2*ix,n,tab);cm,sm=trig(2*ix[:-1]+1,n,tab);rad=(h/2).mag()
    a=I(*arc['a']);b=q(110,1000);delta=q(2,100);rad0=q(225,1000)
    rho=rad0+ell(c,s,delta,a)[1]+ell(s,c,delta,b)[1]
    cm=cm+I(-rad,rad);sm=sm+I(-rad,rad)
    # Both terms have their second derivative in the common normal angle.
    second=ell(cm,sm,delta,a)[3]+ell(sm,cm,delta,b)[3]
    cum=cumulative(rho,second,h)
    lo=(4*n*i)//m;hi=(4*n*i+m-1)//m
    target=I(arc['S0lo'][lo],arc['S0hi'][hi])
    A=max(0,int(np.searchsorted(cum.h,target.l,'right'))-1)
    B=min(n,int(np.searchsorted(cum.l,target.h,'left')))
    if B<A or B-A>100:raise ArithmeticError(('terminal inverse bracket',A,B))
    theta=hull(ar(A)*arb.pi()/(2*n),ar(B)*arb.pi()/(2*n))
    co=theta.cos();sn=theta.sin();delta=arb(1)/50;bb=arb(11)/100
    aa=hull(ar(arc['a'][0]),ar(arc['a'][1]))
    x=(arb(9)/40)*co+aa*co/(co**2+delta**2*sn**2).sqrt()+bb*delta**2*co/(sn**2+delta**2*co**2).sqrt()
    d=2*scale*x;alpha=arb.pi()/2-theta
    if not (d>2*R*alpha and theta>0 and theta<arb.pi()/2):raise ArithmeticError('unseparated terminal tangent windows')
    return d+2*R*(alpha-co),out(theta),out(d)

def main(root,aux,outdir):
    ctx.prec=170
    f,=aux.rglob('all-waist-terminal-tangent-cones-and-actual-initial-short-chord-graph.json')
    data=json.loads(f.read_text());best=data[-1]['best_eligible'][0];m=data[-1]['m']
    i,j=best['mark_indices']
    if not(m==192 and (i,j)==(4,92) and i+j==m//2):raise ValueError('different attained winning endpoints')
    af,=root.rglob('true-015-material-waist-angular-brackets.npz')
    if hashlib.sha256(af.read_bytes()).hexdigest()!='2ab9b038108b63ffb259eea1aa3f46ecbedb2b04f8fbb6333d1bbc35c05dcf29':raise ValueError('arclength table digest')
    arc=np.load(af);F=InitialPosition(root,arc);R=arb(205084)/1000000
    rows=best['path_yu'];points=[]
    for l,(y,u) in enumerate(rows):
        ang=2*arb.pi()*j/m if l==0 else (2*arb.pi()*i/m if l==len(rows)-1 else ar(u))
        points.append(F.point(float(y),ang))
    # A separate original evaluator must agree at every node. This is a diagnostic only.
    yy,uu=np.array(rows).T
    a=F.obj.jets(yy,uu,positions=True)[0][0]
    errs=[max(abs(float(v.mid())-x) for v,x in zip(p,q0)) for p,q0 in zip(points,a)]
    if max(errs)>2e-6:raise ArithmeticError(('unmatched physical initial sphere',max(errs)))
    chords=[];upper=arb(0)
    for a,b in zip(points,points[1:]):
        d=sum((x-y)**2 for x,y in zip(a,b)).sqrt()
        if not (d>0 and d<2*R):raise ArithmeticError('BLW applicability')
        upper+=2*R*(d/(2*R)).asin()
        chords.append(out(d))
    L,theta,D=terminal(arc,F.scale,R,m,i);ratio=L/upper
    ret=dict(mark_indices=[i,j],full_marks=m,edges=len(chords),max_chord=max(x[1] for x in chords),
             intrinsic_upper=out(upper),terminal_normal_angle=theta,terminal_horizontal_chord=D,
             necessary_length_lower=out(L),one_frozen_induced_relative_epsilon=out(ratio**2-1),
             any_common_reference_relative_epsilon=out((ratio**2-1)/(ratio**2+1)),minimum_working_radius=out(R),
             initial_world_node_agreement=max(errs),positive_separation=bool(L>upper))
    outdir.mkdir(exist_ok=True);(outdir/'directed-off-axis-terminal-turn-and-initial-chord-path.json').write_text(json.dumps(ret))
    print('DIRECTED SAME-MARK INITIAL PATH AND TERMINAL END TANGENCIES',json.dumps(ret),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
