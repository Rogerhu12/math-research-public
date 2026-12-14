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
	return _shared.frozen_shift_scalar(np, x, k, B)


class Profile:
	def __init__(self,k,B):
		return _shared.init(scalar, solve_ivp, self, k, B)
	def fields(self,x,L):
		return _shared.fields(scalar, self, x, L)


def geometry(y,q,e):
	return _shared.frozen_shift_geometry(np, y, q, e)



from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from numpy.polynomial.chebyshev import chebvander,chebval,chebder


class Frozen:
	def __init__(self):
		self.c,self.d,self.B,self.L,self.e=-.51,.48,1.25,.507,.412
		self.profile=Profile((self.c,self.d),self.B)
		self.period=2*np.pi
		q=np.linspace(0,2*np.pi,16385)
		a=cumulative_trapezoid(self.speed(q),q,initial=0)
		self.mean=a[-1]/(2*np.pi)
		a/=self.mean
		self.arcl=CubicSpline(q,a-q,bc_type="periodic")
		self.inv=CubicSpline(a,q-a,bc_type="periodic")
	def speed(self,q):
		return np.sqrt(1+2.25*self.e**2*np.sin(2*q)**2)
	def sector(self,th,q,t):
		return _shared.sector(np, self, th, q, t)
	def data(self,th):
		return _shared.data(np, self, th)


def triple(h,z):
	return np.stack(np.broadcast_arrays(h.real,h.imag,z),axis=-1)


class TimeSlice:
	def __init__(self,f,th,q,time,n,m):
		data,xp=f.data(th)
		r,rp,_,a,ap,_,b,bp,_,z,zp,_=data
		r0=r[:,None]
		ds=(xp*np.hypot(rp,zp))[:,None]
		e=f.e
		C,S=np.cos(2*q),np.sin(2*q)
		Q,Qt,Qq=f.sector(th,q,time)
		def first(angle):
			co,si=np.cos(2*angle),np.sin(2*angle)
			h=co-.5j*si
			Fth=triple(xp[:,None]*(rp[:,None]+e*ap[:,None]*h),
					   xp[:,None]*(zp[:,None]+e*bp[:,None]*co))
			Fq=triple(1j*r[:,None]-1.5*e*a[:,None]*si,-2*e*b[:,None]*si)
			return Fth,Fq
		S0,T0=first(q[None,:])
		self.target=self.gram(S0/ds[...,None],T0/r0[...,None])
		P,J=first(Q)
		self.U=(P+J*Qt[...,None])/ds[...,None]
		self.V=(J*Qq[...,None])/r0[...,None]
		self.weights=[];u=[];v=[]
		s,c=np.sin(th),np.cos(th);var=2*s*s-1
		pol=chebvander(var,n-1)
		dpol=np.column_stack([chebval(var,chebder(w)) for w in np.eye(n)])*(4*s*c)[:,None]
		for parity in (0,1):
			for k in range(0,2*m+1,2):
				terms=[("h",1+k)]+([("h",1-k)] if k else [])+([("z",k)] if (k or parity==0) else [])
				for tag,j in terms:
					order=4 if tag=="h" else 3
					p=abs(j)
					wt=s**order*c**p
					dwt=order*s**(order-1)*c**(p+1)
					if p:dwt-=p*s**(order+1)*c**(p-1)
					if tag=="h":
						Y=np.exp(1j*(j-1)*Q)*(1j if parity else 1.)
						phi=triple(Y,0);phiq=triple(1j*j*Y,0)
					else:
						Y=np.sin(j*Q) if parity else np.cos(j*Q)
						Yq=j*np.cos(j*Q) if parity else -j*np.sin(j*Q)
						phi=triple(0j*Y,Y);phiq=triple(0j*Y,Yq)
					for i in range(n):
						F=(wt*pol[:,i])[:,None,None]
						Fp=(dwt*pol[:,i]+wt*dpol[:,i])[:,None,None]
						u.append((Fp*phi+F*phiq*Qt[...,None])/ds[...,None])
						v.append(F*phiq*Qq[...,None]/r0[...,None])
						self.weights.append((parity,tag,j,i))
		self.BU=np.moveaxis(np.array(u),0,-1)
		self.BV=np.moveaxis(np.array(v),0,-1)
		self.even=np.array([i for i,l in enumerate(self.weights) if l[0]==0])
		self.odd=np.array([i for i,l in enumerate(self.weights) if l[0]==1])
	@staticmethod
	def gram(S,T):
		return np.stack((np.sum(S*S,axis=-1),np.sum(S*T,axis=-1),np.sum(T*T,axis=-1)))
	def whiten(self,delta):
		return _shared.whiten(np, self, delta)
	def eval(self,coef,jac=False):
		return _shared.eval(np, self, coef, jac)


def weights(t):
	return t,4*t*(1-t),4*t*(1-t)


def unpack(sl,vec,t):
	u,v,w=weights(t);ev,od=sl.even,sl.odd;m=len(ev)
	out=np.zeros(len(sl.weights));out[ev]=u*vec[:m]+v*vec[m:2*m];out[od]=w*vec[2*m:]
	return out


def full(sl,vec,t,jac=False):
	coef=unpack(sl,vec,t)
	x=sl.eval(coef,jac)
	if not jac:return x.ravel()
	u,v,w=weights(t)
	return np.concatenate((u*x[...,sl.even],v*x[...,sl.even],w*x[...,sl.odd]),axis=-1).reshape(-1,len(vec))


def grid(nt,nq,offset=0):
	th=np.r_[0,(np.arange(nt)+(.389 if offset else .5))*np.pi/(2*nt)]
	q=(np.arange(nq)+(.231 if offset else 0))*np.pi/nq
	return th,q


def main():
	f=Frozen();out=dict(frozen=[f.c,f.d,f.B,f.L,f.e],stages=[])
	x=np.unique(np.r_[np.linspace(0,5,321),np.linspace(5,16/f.B,181)])
	D,p,C,M,beta=geometry(f.profile.fields(x,f.L),np.linspace(0,np.pi/2,121),f.e)
	out["initial_sample"]=[D,p,C,M,beta]
	old={}
	for n,m,nt,nq,ns,budget in ((3,3,14,22,4,48),(4,4,19,30,5,50),(5,5,23,42,6,50)):
		th,q=grid(nt,nq);times=np.linspace(0,1,ns+1)[1:]
		slices=[TimeSlice(f,th,q,t,n,m) for t in times]
		sl=slices[-1];ev,od=sl.even,sl.odd
		labels=[("even",*sl.weights[i]) for i in ev]+[("middle",*sl.weights[i]) for i in ev]+[("odd",*sl.weights[i]) for i in od]
		v=np.array([old.get(l,0.) for l in labels])
		fun=lambda v:np.concatenate([full(s,v,t) for s,t in zip(slices,times)])
		jac=lambda v:np.vstack([full(s,v,t,True) for s,t in zip(slices,times)])
		if not old:
			w=np.random.default_rng(41123).normal(size=len(v));w/=np.linalg.norm(w)
			h=1e-6
			test=np.max(abs((fun(v+h*w)-fun(v-h*w))/(2*h)-jac(v)@w))
			if test>1e-6:raise RuntimeError(("analytic derivative",test))
			zero=TimeSlice(f,th,q,0,n,m)
			if np.max(abs(zero.eval(np.zeros(len(zero.weights)))))>1.e-11:raise RuntimeError("initial isometry")
		sol=least_squares(fun,v,jac=jac,x_scale="jac",max_nfev=budget,
						  ftol=2e-10,xtol=2e-10,gtol=1e-10,bounds=(-3.,3.))
		old=dict(zip(labels,sol.x));del slices
		th,q=grid(2*nt+1,2*nq,1);rows=[]
		for t in np.linspace(0,1,17):
			sl=TimeSlice(f,th,q,t,n,m)
			res=sl.eval(unpack(sl,sol.x,t))
			rows.append([float(t),*np.max(abs(res),axis=(1,2)).tolist()])
		out["stages"].append(dict(n=n,m=m,nfev=sol.nfev,coeff=sol.x.tolist(),labels=labels,rows=rows))
		print("EXACT_INITIAL_D4_CELL",n,m,sol.nfev,np.max(rows,axis=0)[1:].tolist(),out["initial_sample"],flush=True)
		Path("fixed_cell.json").write_text(json.dumps(out,allow_nan=False)+"\n")


if __name__=="__main__":main()
