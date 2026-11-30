"""A new moving spatial spine on the same complete initial metric and with the same support displacement."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,importlib.util,inspect,json,math
p=Path(__file__).with_name('3f95_r262_closed_nonplanar_capsule.py')
if hashlib.sha256(p.read_bytes()).hexdigest()!='752a51edb6ad23e3147ef6ba8ced49a73e7d926b134c2c2e657a086c5d9e0150':raise ValueError('Different old full family')
spec=importlib.util.spec_from_file_location('spatial',p)
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
PI0,PI1=Q(333,106),Q(355,113)
A,B,C,E=Q(49,200),Q(161,200),Q(259,200),Q(1,40)

def trig(q,cos=False):
    # Alternating tail after the 20th Taylor term is bounded by its next term.
    j=0 if cos else 1
    value=sum((-1)**n*q**(2*n+j)/math.factorial(2*n+j) for n in range(21))
    error=q**(42+j)/math.factorial(42+j)
    return value-error,value

def pulse():
    ca,cb,cc=(trig(x,True) for x in (A,B,C));sa,sb,sc=(trig(x) for x in (A,B,C))
    ratio0=(ca[0]-cb[1])/cc[1];ratio1=(ca[1]-cb[0])/cc[0]
    k0=1-E**2/2
    dlo=k0*(sb[0]-sa[1])-ratio1*(1-k0*sc[0])
    dhi=sb[1]-sa[0]-ratio0*(1-sc[1])
    assert 0<dlo<dhi and A>E and B-A>2*E and C-B>2*E and C+E<PI0/2
    po0,po1=1/dhi,1/dlo
    ne0,ne1=po0*ratio0,po1*ratio1
    m=max(po1,ne1);slope=m*15/(16*E)
    peak0=po0*(B-A);peak1=po1*(B-A)
    end0=peak0-ne1*(PI1/2-C);end1=peak1-ne0*(PI0/2-C)
    assert 0<end0<end1<peak0
    # On the second quarter (and the opposite half), the primitive has
    # values 2*end - b(s), where b(s) ranges in [0,peak].
    return dict(positive_lo=po0,positive_hi=po1,negative_lo=ne0,negative_hi=ne1,
                m=m,slope=slope,Bsup=max(peak1,2*end1,peak1-2*end0),
                quarter_end_lo=end0,quarter_end_hi=end1)

def model(pulse_data=None):
    # Keep every rational operation of the old complete normal tube. Replace only
    # the planar-spine radius/derivative lower-level data and quotient witness.
    src=inspect.getsource(M.prove)
    a=src.index('    p1=0');b=src.index('    # Qcut=',a)
    src=src[:a]+'''    if pulse_data is None:
        p1=Q(20)
    else:
        m=pulse_data['m'];p1=pulse_data['slope'];rr=1-Q(3,20)*m
'''+src[b:]
    a=src.index("    quotient=Q(prev['euclidean_quotient_ratio_lower']")
    b=src.index('    # x_theta',a)
    src=src[:a]+'''    quotient=Q(prev['euclidean_quotient_ratio_lower'])*Q(293,100)-2*e[0]
    if pulse_data is not None:
        # In the new planar bump, f(pi/6)<=m(1−cos(pi/6))<.14m.
        # The one-sided trace support remains exactly .15 at direction ex.
        quotient=(d*(Q(1,2)-Q(14,100)*m)/Q(3,2))-2*e[0]
'''+src[b:]
    a=src.index('    # Keep g fixed')
    src=src[:a]+'''    return dict(kbarlo=1-K[0],kbarhi=1+K[0],J=J[0],h=h[0],I=Q(88,7)*K[0],w=width,z=z,
       c=xi,lip=lip,D=Dupper,r=tube,held=held,H=H,quotient=quotient,jac=jac)
'''
    code=compile(src,str(p),'exec')
    ns={**vars(M),'pulse_data':pulse_data};exec(code,ns)
    return ns['prove']()

def bound(o,background,lower):
    # Central affine-meridian arc contains cos(beta)=−Kbar(1−e)/pi.
    # Both short terminal ramps have sin(beta)<.033, f>=1-b*Kbar.
    kk0=o['kbarlo'];kk1=o['kbarhi'];K=o['I'];J=o['J'];width=o['w']
    rmin=1-width*kk1;mu0=kk0*(1-M.S.E)/PI1;mu1=kk1*(1-M.S.E)/PI0
    assert 0<mu0<mu1<1 and PI1*M.S.E/(2*(1-M.S.E))<Q(33,1000)
    assert Q(33,1000)/rmin<1
    # Prove a small rational bracket for max_s |r'|/(1−r Kbar).
    lo,hi=Q(1052,1000),Q(1054,1000)
    assert lo**2*(1-mu0**2)<1<hi**2*(1-mu1**2)
    baseline=K+kk1*((o['z']+width*J)*o['h']+width*K)/rmin
    denom=1+J if lower else 1-J
    if lower: w=(kk0*Q(3,20)*(background-Q(44,7)*o['c'])*lo-2*baseline)/denom
    else:w=(kk1*Q(3,20)*(background+Q(44,7)*o['c'])*hi+2*baseline)/denom
    # |k_t/k_0|^2−1 in absolute value is covered by this symmetric endpoint.
    delta=((1+J)/(1-J))**2-1
    return w,delta

def prove():
    gauge=M.source('3f95_r262_thick_tube_arclength_gauge','f99b6212826ee606edb89ec2e308f484eb0098360862e480befc7fc2930e7e03')
    assert Q(gauge.certify(8192)['B_lower'])>Q(1355,1000)
    s=pulse();parent=model();child=model(s)
    oldw,olderr=bound(parent,Q(1355,1000),True)
    neww,newerr=bound(child,s['Bsup'],False)
    # z(w)^2=w²(1+z(w)).  The spatial extra squared perpendicular speed
    # is a scalar perturbation in the lower diagonal, bounded by delta.
    parent_floor=Q(235,1000);child_upper=Q(226,1000)
    assert oldw>0 and oldw**2*(1+parent_floor+olderr)>(parent_floor+olderr)**2
    assert neww**2*(1+child_upper-newerr)<(child_upper-newerr)**2 and child_upper>newerr
    assert child['lip']<1 and min(child['r']/child['D']-Q(1,10),child['held']/child['D']-Q(1,20),child['H']/child['D']-Q(1,5),child['quotient'])>0
    return dict(Bsup=s['Bsup'],pulse_positive_upper=s['positive_hi'],pulse_negative_upper=s['negative_hi'],
         full_normal_tube_Lip=child['lip'],spatial_inverse_lower=child['jac'],reach_ratio_lower=child['r']/child['D'],
         held_ratio_lower=child['held']/child['D'],fixed_H_ratio_lower=child['H']/child['D'],
         quotient_ratio_lower=child['quotient']/child['D'],parent_shear_lower=oldw,child_shear_upper=neww,
         old_same_g_strict_lower=parent_floor,new_same_g_strict_upper=child_upper)
if __name__=='__main__':print(json.dumps({k:float(v) for k,v in prove().items()},sort_keys=True))
