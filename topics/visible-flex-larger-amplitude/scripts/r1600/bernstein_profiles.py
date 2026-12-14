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



from scipy.optimize import minimize
from scipy.special import comb
from numpy.polynomial import Polynomial
from functools import lru_cache
from scipy.stats import qmc


@lru_cache(2500)
def coeff(par):
	return _shared.coeff(Polynomial, comb, par)


def from_old(c,d):
	return [1+c*(1-i/4)+d*(4-i)*(3-i)/12 for i in range(4)]


class Scan:
	def __init__(self,tag):
		self.tag=tag;self.cache={};self.rows=[]
	def calc(self,x,verify=False):
		b=tuple(map(float,x[:4]));B,scale,e=map(float,x[4:])
		if min(b)<.025 or max(b)>4.8 or not(.4<B<3.0 and .21<scale<.7 and .28<e<.33332):
			return dict(score=-1.)
		K=coeff(b)
		tt=np.linspace(0,1,80)
		der=sum(v*(3+2*j)*tt**(2*j) for j,v in enumerate(K))
		if der.min()<(-.35 if self.tag==2 else .007):
			return dict(score=-1.)
		key=(b,B)
		xs=np.unique(np.r_[np.linspace(0,4.5,401 if verify else 100),
						 np.linspace(4.5,15/B,171 if verify else 44)])
		try:
			if key not in self.cache:
				if len(self.cache)>20:self.cache.clear()
				self.cache[key]=Profile(K,B)
			L=B*scale;y=self.cache[key].fields(xs,L)
			D,p,C,m,beta,wrong=geometry(y,np.linspace(0,np.pi/2,121 if verify else 29),e)
		except (ValueError,FloatingPointError):
			return dict(score=-1.)
		score=min(m/D-.2,p/D-.1,1/(D*C)-.1)-.04*min(1,wrong*D*D)
		row=dict(bern=b,B=B,scale=scale,L=L,e=e,D=float(D),p=p,C=C,mark=m,beta=beta,
				 mat=float(m/D),curv=float(1/(C*D)),sup=float(p/D),wrong=wrong,score=float(score))
		if not verify:self.rows.append(row)
		return row


def main():
	tag=int(os.environ["SCIENCE_INPUT"]);sc=Scan(tag)
	seeds=[np.array([*from_old(-.70024,.53268),.985107,.369149,.33304]),
		   np.array([*from_old(1.08855,.5391),1.702828,.3541,.33304])]
	simplex=qmc.LatinHypercube(7,seed=7431+tag).random(56)
	centers=seeds[:]
	for i,s in enumerate(simplex):
		v=centers[i%2].copy()
		v[:4]*=np.exp((s[:4]-.5)*1.2)
		v[4]*=np.exp((s[4]-.5)*.5)
		v[5]*=np.exp((s[5]-.5)*.3);v[6]=.327+.006*s[6]
		sc.calc(v)
	for v in seeds:sc.calc(v)
	for row in sorted(sc.rows,key=lambda d:-d["score"]):
		v=np.array([*row["bern"],row["B"],row["scale"],row["e"]])
		if all(np.linalg.norm(w[:4]-v[:4])>.22 for w in seeds):seeds.append(v)
		if len(seeds)>=5:break
	for v in seeds:
		# The boundary value of e is a physically different zero-K onset.
		# Keep every trial below it and vary the six independent shape data.
		x=v[:-1];e=v[-1]
		delta=np.array([.12,.13,.11,.14,.055,.022])
		simplex=np.vstack((x,np.tile(x,(6,1))+np.diag(delta)))
		def objective(s):
			return -sc.calc(np.r_[s,e])["score"]
		minimize(objective,x,method="Nelder-Mead",options=dict(maxfev=520,
				 xatol=.0004,fatol=1.e-5,initial_simplex=simplex))
	best=sorted(sc.rows,key=lambda d:-d["score"])[:18]
	exact=[]
	for v in best:
		inp=[*v["bern"],v["B"],v["scale"],v["e"]]
		exact.append(sc.calc(inp,True))
	win=max(exact,key=lambda d:d["score"])
	print("SHAPED_COMPATIBLE_D4",tag,len(sc.rows),win,flush=True)
	Path("shaped.json").write_text(json.dumps(dict(all=sc.rows,held=exact),allow_nan=False)+"\n")


if __name__=="__main__":main()
