"""Exact finite e initial worlds with D4 material metric on a zero-K waist.
All numbers printed for diameter, support, curvature or degree here are
sampled diagnostics. The finite identity of first forms follows algebraically.
"""
from pathlib import Path
import importlib.util as _formula_loader
_formula_spec = _formula_loader.spec_from_file_location("_profile_formulas", Path(__file__).with_name("profile_formulas.py"))
_shared = _formula_loader.module_from_spec(_formula_spec)
_formula_spec.loader.exec_module(_shared)
import os,json
import numpy as np
from scipy.integrate import solve_ivp


def scalar(x,k,B):
	return _shared.scalar(np, x, k, B)


class Profile:
	def __init__(self,k,B):
		return _shared.init(scalar, solve_ivp, self, k, B)
	def fields(self,x,L):
		return _shared.fields(scalar, self, x, L)


def geometry(y,q,e):
	return _shared.geometry(np, y, q, e)



from scipy.special import comb
from numpy.polynomial import Polynomial
from functools import lru_cache
from scipy.stats import qmc


@lru_cache(2500)
def coeff(par):
	return _shared.coeff(Polynomial, comb, par)




from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from numpy.polynomial.chebyshev import chebvander,chebval,chebder


class Frozen:
	def __init__(self):
		return _shared.exact_latitudes_init(CubicSpline, Profile, coeff, cumulative_trapezoid, np, self)
	def curve(self,q,t):
		return _shared.curve(CubicSpline, np, self, q, t)
	def speed(self,q):
		return np.sqrt(1+2.25*self.e**2*np.sin(2*q)**2)
	def sector(self,th,q,t):
		return _shared.sector(np, self, th, q, t)
	def data(self,th):
		return _shared.data(np, self, th)



def primitive(W):
	n=W.shape[-1];u=np.fft.fftfreq(n)*n
	a=np.zeros(n,complex);a[1:]=1/(1j*u[1:])
	return np.fft.ifft(np.fft.fft(W,axis=-1)*a,axis=-1)


class Slice:
	def __init__(self,f,nt,nq,t,n,m,hold=False):
		self.t=t
		th=np.r_[0.,(np.arange(nt)+(.329 if hold else .5))*np.pi/(2*nt)]
		q=(np.arange(nq)+(.172 if hold else 0))*2*np.pi/nq
		self.q=q
		y,xp=f.data(th);xp=xp[:,None]
		r,rp,_,a,ap,_,b,bp,_,z,zp,_=[v[:,None] for v in y]
		rt,at,bt,zt=[v*xp for v in (rp,ap,bp,zp)]
		self.zt=zt;self.z=z;self.r=r
		S,C=np.sin(2*q),np.cos(2*q);e=f.e
		L=np.sqrt(r*r+e*e*(2.25*a*a+4*b*b)*S*S)
		Lt=(r*rt+e*e*(2.25*a*at+4*b*bt)*S*S)/L
		self.L,self.Lt=L,Lt
		hor=np.hypot(r,1.5*e*a*S)
		hort=(r*rt+2.25*e*e*a*at*S*S)/hor
		W=np.arctan(1.5*e*a*S/r)
		Wt=1.5*e*S*(at*r-a*rt)/hor**2
		axial=-2*e*b*S;axialt=-2*e*bt*S
		eta=np.arcsinh(axial/hor)
		etat=(axialt-axial*hort/hor)/L
		st,c=np.sin(th),np.cos(th)
		chi=(1-st**4)**3;cp=-12*st**3*c*(1-st**4)**2
		ar=f.arcl(q%(2*np.pi))[None,:]
		self.W0=(1-t)*W+t*chi[:,None]*ar
		self.Wt0=(1-t)*Wt+t*cp[:,None]*ar
		self.et0=(1-t)*eta;self.ett0=(1-t)*etat
		P=rt+e*at*(C-.5j*S);Z=zt+e*bt*C;J=1j*r-1.5*e*a*S
		self.ref=(abs(P)**2+Z**2,np.real(np.conj(P)*J)+Z*axial,L**2)
		x=2*st*st-1
		poly=chebvander(x,n-1)
		dp=np.column_stack([chebval(x,chebder(v)) for v in np.eye(n)])*(4*st*c)[:,None]
		self.lab=[];V=[];Vp=[]
		w=t*np.pi/4
		for parity in (0,1):
			for kind in ("W","E","Z"):
				modes=[0] if kind=="Z" and parity==0 else ([] if kind=="Z" else
						 list(range(2,2*m+1,4)) if kind=="E" else list(range(0 if parity else 2,2*m+1,2)))
				for j in modes:
					if kind=="Z":
						b0=st**3;bp0=3*st**2*c;ang=np.ones(nq)
					else:
						power=j if kind=="W" else j-1
						order=0 if kind=="W" else 3
						b0=st**order*c**power
						bp0=(order*st**(order-1)*c**(power+1) if order else np.zeros(nt+1))
						if power:bp0-=power*st**(order+1)*c**(power-1)
						ang=np.cos(j*(q+w)) if parity else np.sin(j*(q+w))
					for i in range(n):
						self.lab.append((parity,kind,j,i))
						V.append((b0*poly[:,i])[:,None]*ang)
						Vp.append((bp0*poly[:,i]+b0*dp[:,i])[:,None]*ang)
		self.V=np.array(V);self.Vp=np.array(Vp)
		self.ix={kind:np.array([i for i,l in enumerate(self.lab) if l[1]==kind]) for kind in ("W","E","Z")}
		self.ev=np.array([i for i,l in enumerate(self.lab) if l[0]==0]);self.od=np.array([i for i,l in enumerate(self.lab) if l[0]==1])
	def state(self,b):
		def add(kind,V):return np.einsum("k,kij->ij",b[self.ix[kind]],V[self.ix[kind]])
		W=self.W0+add("W",self.V);Wt=self.Wt0+add("W",self.Vp)
		eta=self.et0+add("E",self.V);et=self.ett0+add("E",self.Vp)
		v=np.tanh(eta);cs=1/np.cosh(eta);cs2=cs*cs
		hz=1j*np.exp(1j*(self.q+W))*self.L*cs;vz=self.L*v
		mult=self.Lt/self.L+1j*Wt-v*et
		hr=primitive(hz*mult)
		vzr=self.Lt*v+self.L*cs2*et
		zr=self.zt+add("Z",self.Vp)+primitive(vzr).real
		return hz,vz,hr,zr,v,cs2,et,mult
	def normalized(self,u,v,w):
		a,b,c=self.ref
		D=a*c-b*b
		f=u/a
		return np.stack((f,(v-b*f)/np.sqrt(D),(a*w-2*b*v+b*b*f)/D),axis=-1)
	def eval(self,b,jac=False):
		H,Z,R,S,v,c2,et,mult=self.state(b)
		a,g,c=self.ref
		if not jac:
			return self.normalized(abs(R)**2+S*S-a,np.real(np.conj(R)*H)+S*Z-g,abs(H)**2+Z*Z-c)
		out=np.zeros((*a.shape,3,len(b)))
		for kind,i0 in self.ix.items():
			for j in range(0,len(i0),12):
				ix=i0[j:j+12];v0,v1=self.V[ix],self.Vp[ix]
				if kind=="W":
					h=1j*H*v0;z=0;rr=primitive(h*mult+H*1j*v1);ss=0
				elif kind=="E":
					h=-H*v*v0;z=self.L*c2*v0
					rr=primitive(h*mult+H*(-c2*et*v0-v*v1))
					ss=primitive((self.Lt*c2-2*self.L*c2*v*et)*v0+self.L*c2*v1).real
				else:
					h=0;z=0;rr=0;ss=v1
				U=2*np.real(np.conj(R)*rr)+2*S*ss
				V=np.real(np.conj(rr)*H+np.conj(R)*h)+ss*Z+S*z
				CC=2*np.real(np.conj(H)*h)+2*Z*z
				J=self.normalized(U,V,CC)
				out[...,ix]=np.moveaxis(J,0,-1)
		return out


def material(s,v):
	e,o=s.ev,s.od;m=len(e);t=s.t;b=np.zeros(len(s.lab))
	b[e]=t*v[:m]+4*t*(1-t)*v[m:2*m]
	b[o]=4*t*(1-t)*v[2*m:]
	return b


def matrix(s,v,jac):
	out=s.eval(material(s,v),jac)
	if not jac:return out.ravel()
	t=s.t
	return np.concatenate((t*out[...,s.ev],4*t*(1-t)*out[...,s.ev],4*t*(1-t)*out[...,s.od]),axis=-1).reshape(-1,len(v))


def main():
	f=Frozen();past={};out=dict(frozen=[*f.bern,f.B,f.L,f.e],stages=[])
	for n,m,nt,nq,ns,budget in ((3,3,14,48,4,65),(5,4,19,64,5,65),(6,5,21,80,6,65)):
		ts=np.linspace(0,1,ns+1)[1:]
		ss=[Slice(f,nt,nq,t,n,m) for t in ts];sl=ss[-1]
		labs=[("endpoint",*sl.lab[i]) for i in sl.ev]+[("middle",*sl.lab[i]) for i in sl.ev]+[("free",*sl.lab[i]) for i in sl.od]
		v=np.array([past.get(l,0) for l in labs])
		fun=lambda x:np.concatenate([matrix(sl,x,False) for sl in ss])
		jac=lambda x:np.vstack([matrix(sl,x,True) for sl in ss])
		if not past:
			d=np.random.default_rng(5862).normal(size=len(v));d/=np.linalg.norm(d)
			h=1e-6;err=np.max(abs((fun(v+h*d)-fun(v-h*d))/(2*h)-jac(v)@d))
			zero=Slice(f,nt,4*nq,0,n,m)
			init=np.max(abs(matrix(zero,v,False)))
			print("DERIVATIVE_AND_INITIAL",err,init,flush=True)
			if err>3e-6 or init>1e-9:raise RuntimeError("tangent test")
		sol=least_squares(fun,v,jac=jac,x_scale="jac",bounds=(-3.,3.),max_nfev=budget,ftol=5e-11,xtol=5e-11,gtol=1e-10)
		past=dict(zip(labs,sol.x));del ss
		rows=[]
		for t in np.linspace(0,1,17):
			sl=Slice(f,2*nt+1,2*nq,t,n,m,True);b=material(sl,sol.x)
			delta=sl.eval(b);H,Z,R,S,*_=sl.state(b)
			Xh=primitive(H);iz=sl.ix["Z"]
			Yz=sl.z+np.einsum("k,kij->ij",b[iz],sl.V[iz])+primitive(Z).real
			closed=max(abs(H.mean(axis=1)).max(),abs(Z.mean(axis=1)).max())
			rows.append([float(t),*np.max(abs(delta),axis=(0,1)).tolist(),float(2*np.hypot(abs(Xh),Yz).max()),float(closed)])
		print("EXACT_TRANSVERSE_HALF_CELL",n,m,sol.nfev,np.max(rows,axis=0)[1:].tolist(),flush=True)
		out["stages"].append(dict(n=n,m=m,labels=labs,coef=sol.x.tolist(),nfev=sol.nfev,audit=rows))
		Path("tangent_cell.json").write_text(json.dumps(out,allow_nan=False)+"\n")
if __name__=="__main__":main()
