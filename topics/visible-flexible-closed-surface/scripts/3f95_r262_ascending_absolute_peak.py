"""Optimize the absolute material peak on the union of existing physical grids."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


def peaks(rows):
    values=np.array([v["gram"] for v in rows],dtype=float)
    if not len(values) or np.any(values<=0) or not np.isfinite(values).all():
        raise ValueError("Expected finite positive material Gram peaks")
    return values


def latitude_history(path,seen=None):
    path=Path(path)
    seen=set() if seen is None else set(seen)
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    if sha in seen:raise ValueError("Cyclic latitude control dependency")
    seen.add(sha)
    here=json.loads(path.read_bytes())
    if here["scheme"]=="ascending-latitude-displacement-controls-v1":return here
    if here["scheme"]!="ascending-latitude-extra-controls-v1":raise ValueError("Unknown latitude control scheme")
    name=here["parent_recipe"]
    if name!=Path(name).name or not name.startswith("2026-11-30-3f95-r262-") or not name.endswith(".json"):
        raise ValueError("Expected a local scalar position recipe")
    before=path.with_name(name)
    if hashlib.sha256(before.read_bytes()).hexdigest()!=here["parent_recipe_sha256"]:
        raise ValueError("The preceding literal control recipe changed")
    prior=latitude_history(before,seen)
    tail=prior["controls"][-1]
    if (not here["controls"] or prior["base"]!=here["base"] or prior["target"]!=here["target"]
        or (tail["field"],tail["coefficient"])!=(here["parent"],here["coefficient"])
        or here["controls"][0]["parent"]!=tail["field"] or here["controls"][0]["step"]!=tail["step"]+1):
        raise ValueError("The new scalar controls do not continue the true prior field")
    return dict(prior,controls=prior["controls"]+here["controls"])


def normalization(rows):
    largest=float(peaks(rows).max())
    return [dict(v,gram=largest) for v in rows]


def improvements(before,after,gain,mode):
    if mode not in ("nine","union"):raise ValueError("Unknown absolute-peak policy")
    old,new=peaks(before),peaks(after)
    if old.shape!=new.shape:raise ValueError("Different actual observation sets")
    return (not any(v["violation"] for v in after)
            and new.max()<old.max()*(1-gain)
            and (mode=="union" or bool(np.all(new<old*(1-gain)))))


class CappedOracle:
    """Minimize the commonly normalized peak, with extra upper limits on each actual grid."""
    def __init__(self,original,ratios,gain):
        self.original=original
        self.caps=np.asarray(ratios,dtype=float)*(1-max(2*gain,1e-7))
        self.tolerance=float(np.min(ratios))*1e-10

    def __getattr__(self,key):
        return getattr(self.original,key)

    def minimize(self,raw,linear,curv,slack,rounds=24,batch=4,quadratic=None,negative=None):
        if len(raw)!=len(self.caps):raise ValueError("Incomplete grid comparison")
        n=linear[0].shape[-1]
        active={};best=1.;winner=None;trace=[]
        def price(z,epigraph,first):
            top=0.;worst=-np.inf;added=0
            for i,(p,jac) in enumerate(zip(raw,linear,strict=True)):
                threshold=-np.inf if first else min(self.caps[i],epigraph)-2e-10
                qq=None if quadratic is None else [quadratic[i]]
                neg=None if negative is None else [negative[i]]
                value,cuts=self.original.oracle([p],[jac],z,batch,threshold,qq,neg)
                top=max(top,value);worst=max(worst,value-self.caps[i])
                for label,row,constant in cuts:
                    key=(i,*label[1:])
                    if key not in active:
                        active[key]=(i,row,constant);added+=1
            return top,worst,added
        price(None,1.,True)
        for k in range(rounds):
            idx=np.array([v[0] for v in active.values()],dtype=int)
            A=np.stack([v[1] for v in active.values()])
            c=np.array([v[2] for v in active.values()])
            # One signed supporting row has both its grid-specific bound and its epigraph bound.
            lhs=np.vstack((np.c_[A,-A,-np.ones(len(c))],np.c_[A,-A,np.zeros(len(c))],
                           np.c_[curv,-curv,np.zeros(len(curv))],np.r_[np.ones(2*n),0.]))
            rhs=np.r_[-c,self.caps[idx]-c,slack,1.5]
            lp=linprog(np.r_[np.zeros(2*n),1.],A_ub=lhs,b_ub=rhs,bounds=[(0.,1.)]*(2*n)+[(0.,1.+1e-8)],
                       method="highs",options={"time_limit":10.,"primal_feasibility_tolerance":1e-10})
            if not lp.success or lp.x is None:
                trace.append(dict(round=k+1,status=int(lp.status)));break
            z=lp.x[:n]-lp.x[n:2*n];level=float(lp.x[-1])
            full,excess,added=price(z,level,False)
            trace.append(dict(round=k+1,rows=len(c),union=full,restricted=level,worst_grid_excess=excess))
            if excess<=self.tolerance and full<best:best,winner=full,z.copy()
            if not added or (excess<=self.tolerance and full<=level+1e-7):break
        return winner,trace


def modules(original,old,mode,gain):
    if mode not in ("nine","union"):raise ValueError("Unknown absolute-peak policy")
    if mode=="union":return original
    x=peaks(old);return CappedOracle(original,x/x.max(),gain)


def fixture(original):
    # On the first grid a scalar offset decreases the top eigenvalue. It increases
    # one low grid and decreases another. These choices must be distinguished.
    rows=[{"gram":x,"violation":0} for x in (1.,.2,.3)]
    child=[{"gram":x,"violation":0} for x in (.81,.4,.28)]
    if not improvements(rows,child,2e-10,"union") or improvements(rows,child,2e-10,"nine"):
        raise ArithmeticError("The two physical acceptance rules were conflated")
    bad=[dict(v) for v in child];bad[1]["violation"]=1
    if improvements(rows,bad,2e-10,"union"):raise ArithmeticError("A physical constraint was lost")
    p=[np.array([[v["gram"],0.,v["gram"]]]) for v in rows]
    # Unknowns x,y: the low grid grows with x unless y compensates.
    j=[np.array([[[-.5,0.],[0.,0.],[-.5,0.]]]),
       np.array([[[.4,-.4],[0.,0.],[.4,-.4]]]),
       np.array([[[0.,-.1],[0.,0.],[0.,-.1]]])]
    c=np.empty((0,2));s=np.empty(0)
    a,_=original.minimize(p,j,c,s)
    b,_=modules(original,rows,"nine",2e-10).minimize(p,j,c,s)
    if a is None or b is None:raise ArithmeticError("The nonzero capped optimum was missed")
    def val(z):return [float(original.spectrum(v+m@z)[0].max()) for v,m in zip(p,j,strict=True)]
    va,vb=val(a),val(b)
    if max(va)>=max(vb) or not all(q<r["gram"] for q,r in zip(vb,rows,strict=True)):
        raise ArithmeticError(("Wrong absolute-peak optima",va,vb))
    return dict(actual_union_optimum=va,individual_caps_optimum=vb)
