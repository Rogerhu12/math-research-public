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


from scipy.optimize import minimize
from scipy.stats import qmc


def admissible(c,d):
	T=np.linspace(0,1,101)
	u=1-T*T
	return np.min(3*(1+c*u+d*u*u)-2*T*T*(c+2*d*u))>.03


class Scan:
	def __init__(self):
		self.cache={};self.rows=[]
	def run(self,par,fine=False):
		c,d,B,scale,e=map(float,par)
		if not(-.95<c<1.49 and -.75<d<1.4 and .35<B<3.6 and .16<scale<1.75 and .18<e<.3331 and admissible(c,d)):
			return dict(score=-1.)
		key=c,d,B
		if key not in self.cache:
			if len(self.cache)>24:self.cache.clear()
			self.cache[key]=Profile((c,d),B)
		x=np.unique(np.r_[np.linspace(0,5,321 if fine else 65),
				np.linspace(5,16/B if B<3 else 8,181 if fine else 35)])
		L=B*scale
		y=self.cache[key].fields(x,L)
		D,p,C,m,beta=geometry(y,np.linspace(0,np.pi/2,121 if fine else 25),e)
		score=min(m/D-.2,p/D-.1,1/(D*C)-.1)
		row=dict(c=c,d=d,B=B,L=L,scale=scale,e=e,D=float(D),weighted_p=p,C=C,
				 reflected_mark=m,beta=beta,mat_ratio=m/D,
				 curvature_ratio=1/(D*C),support_ratio=p/D,score=score)
		if not fine:self.rows.append(row)
		return row


def main():
	tag=int(os.environ["SCIENCE_INPUT"])
	sc=Scan()
	words=qmc.LatinHypercube(3,seed=683221+tag).random(64)
	for a,b,h in words:
		c=-.8+2.13*a
		d=-.5+1.5*b
		B=(.45+1.10*h) if tag==1 else (1.1+2.1*h)
		for scale in (.18,.23,.30,.37,.45,.55,.7,.9):
			for e in (.24,.285,.31,.324,.332):
				sc.run((c,d,B,scale,e))
	seeds=sorted(sc.rows,key=lambda v:-v["score"])
	selected=[]
	for row in seeds:
		if all(abs(row["B"]-v["B"])+abs(row["c"]-v["c"])>.2 for v in selected):
			selected.append(row)
		if len(selected)==5:break
	for row in selected:
		v=[row[i] for i in ("c","d","B","scale","e")]
		def fun(p):return -sc.run(p)["score"]
		minimize(fun,v,method="Nelder-Mead",options=dict(maxfev=270,xatol=.002,fatol=6e-5))
	best=sorted(sc.rows,key=lambda v:-v["score"])[:14]
	audited=[sc.run([row[i] for i in ("c","d","B","scale","e")],True) for row in best]
	final=max(audited,key=lambda v:v["score"])
	out=dict(tag=tag,samples=len(sc.rows),initial=selected,final=final,audit=audited,rows=sc.rows)
	print("COMPATIBLE_FOUR_MARK_D4",tag,len(sc.rows),final,flush=True)
	Path("compatible.json").write_text(json.dumps(out,allow_nan=False)+"\n")


if __name__=="__main__":main()
