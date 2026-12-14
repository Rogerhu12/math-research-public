"""Directed geometric certification on one frozen dihedral sphere.
The two audit modes cover compact latitudes and the entire polar ray.
No numerical outputs are read as initial values or as derivative bounds.
"""
from fractions import Fraction as F
from math import comb,factorial
import json,os
from pathlib import Path
import importlib.util as _formula_loader
_formula_spec = _formula_loader.spec_from_file_location("_profile_formulas", Path(__file__).with_name("profile_formulas.py"))
_shared = _formula_loader.module_from_spec(_formula_spec)
_formula_spec.loader.exec_module(_shared)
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
	return _shared.march(A, absolute, factorial, finite, hull, jd, square, tabV, val, g, gp, I, x, dx)

def dot(v,w):return sum(a*b for a,b in zip(v,w))
def cross(v,w):
	return tuple(v[i-2]*w[i-1]-v[i-1]*w[i-2] for i in range(3))
def norm2(v):return sum(map(square,v))
def check_geom(X,U,V,UU,UV,VV,sign):
	return _shared.check_geom(C, R, beta, cross, dot, norm2, square, X, U, V, UU, UV, VV, sign)

def cap_fields(cell):
	return _shared.cap_fields(B, L, h_at, phi_val, square, cell)
def check_diameter(r,a,b,z):
	return all(4*(square(r+j*e*a)+square(z+j*e*b))<square(diam) for j in (-1,1))
def label_ok(lbl,co,si):
	return _shared.label_ok(ar, e, hi, lo, square, lbl, co, si)
def evaluate_x(data,co,si):
	return _shared.evaluate_x(ar, check_geom, e, data, co, si)

def polar_data(r,k,z,t,u):
	return _shared.polar_data(B, L, phi_val, square, r, k, z, t, u)
def evaluate_r(data,co,si):
	return _shared.evaluate_r(L, ar, check_geom, e, square, data, co, si)


def full():
	global e,R,C
	tag=os.environ["SCIENCE_INPUT"];step=ar(1)/512;T=16
	E=ar(".332");targetR=ar(".329");targetC=ar("3.035")
	g,gp,I=A(1),A(0),A(0);count=0;largest=0
	# Lower bound for length_E/(2*pi) from the chord of sqrt on the
	# full interval of its sine-squared argument.
	lmin=1+ar("1.125")*E**2/(1+(1+ar("2.25")*E**2).sqrt())
	def angles(data,fn,left,right,depth):
		nonlocal count,largest
		a=hull(left,right)
		if fn(data,a.cos(),a.sin()):
			count+=1;largest=max(largest,depth);return
		if depth>=12:raise ValueError(("support or shape",str(left),str(right)))
		mid=(left+right)/2
		angles(data,fn,left,mid,depth+1);angles(data,fn,mid,right,depth+1)
	def param(data,fn,il,ih,n,depth=0):
		global e,R,C
		e=hull(il,ih)
		# Upper sqrt(1+y)<=1+y/2 and ratio>=1 by pointwise monotonicity.
		scale_min=lo(lmin/(1+ar(".5625")*square(ih)))
		if not scale_min>1:scale_min=A(1)
		R=targetR/scale_min;C=targetC*scale_min
		try:angles(data,fn,A(0),A.pi(),0)
		except ValueError:
			if depth>=3:raise
			mid=(il+ih)/2
			param(data,fn,il,mid,n,depth+1);param(data,fn,mid,ih,n,depth+1)
	def piece(cell,i):
		d,label=cap_fields(cell)
		if i<2048:F=d;fn=evaluate_x
		else:
			g0,d0,z0,t0,x0=cell
			F=polar_data(1/g0,h_at(x0,t0)*square(g0),L*z0,t0,d0/g0);fn=evaluate_r
		for k in range(12):param(F,fn,E*k/12,E*(k+1)/12,i)
	def adapt(state,x,dx,i,depth):
		nxt,cell=march(*state,x,dx)
		try:piece(cell,i)
		except ValueError:
			if depth>=4:
				print("SMOOTH_FAMILY_UNRESOLVED",i,str(x),str(e),flush=True)
				raise
			mid=adapt(state,x,dx/2,i,depth+1)
			return adapt(mid,x+dx/2,dx/2,i,depth+1)
		return nxt
	for i in range(T*512):
		x=i*step
		active=(tag=="waist" and i<2048) or (tag=="shoulder" and i>=2048)
		if active:
			if i%512==0:print("SMOOTH_FAMILY_PANEL",tag,i,flush=True)
			nxt=adapt((g,gp,I),x,step,i,0)
		else:nxt,cell=march(g,gp,I,x,step)
		g,gp,I=nxt
	if tag=="tail":
		t=A(T).tanh();whole=hull(t,A(1));u=hull(ar(".9999")*B,ar("1.0001")*B)
		v=val(tabV,whole)
		if not (gp/g>lo(u) and gp/g<hi(u) and v>square(lo(u)) and v<square(hi(u))):raise ValueError("ray")
		dp=val(table(deriv(phi)),whole)
		if not (dp>0 and dp<10 and phi_val(0,whole)>0):raise ValueError("f prime ray")
		K=hi(h_at(A(T),t)*hull(g,gp/B).upper()**2*(20*B*(-2*A(T)).exp()).exp())
		r=hull(A(0),hi(1/g));z=hull(lo(L*I),hi(L*(I+1/(2*lo(u)*square(g)))))
		for i in range(128):
			pol=polar_data(r,hull(K*i/128,K*(i+1)/128),z,whole,u)
			for j in range(12):param(pol,evaluate_r,E*j/12,E*(j+1)/12,i)
	print("ENTIRE_FREE_D4_FAMILY",tag,count,largest,"reach .329 with curvature <3.035",flush=True)
	Path("arc_family.json").write_text(json.dumps(dict(part=tag,boxes=count,depth=largest))+"\n")
if __name__=="__main__":full()
