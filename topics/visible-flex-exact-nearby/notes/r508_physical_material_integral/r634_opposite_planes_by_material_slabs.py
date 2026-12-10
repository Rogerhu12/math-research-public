"""Estimate the opposite plane pair by subtracting an actual piecewise constant potential."""
from pathlib import Path
import sys, hashlib, json
def step(integrate,closure):
    from inspect import getsource
    src=getsource(integrate)
    block='''        ell=(k*Box(m.lo,M.hi)/qb).cut(Box(".5","1.230"))
        table.append((avg,q*ell,width[0]))
'''
    src=src.replace('    sign =','    table=[]\n    sign =').replace('        if report:',block+'        if report:').replace('    return [str(x.hi) for x in assigned]', '    return table, [str(x.hi) for x in assigned]')
    exec(src,closure)
    return closure['integrate_side']

def price(p,rows,frequency):
    # The float minimizer only selects real constants; verify the original
    # absolute bounds and every jump with decimal intervals from the tape.
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import eye,hstack,vstack
    a=np.array([[float(x.lo),float(x.hi),float(q.lo),float(q.hi),float(w.hi)] for x,q,w in rows])
    n=len(a)
    z=eye(n)*0
    I=eye(n)
    from scipy.sparse import diags
    D=diags([np.ones(n),-np.ones(n-1)],[0,-1])
    c=np.r_[np.zeros(n),1.032*a[:,4],np.full(n,1.286/(6*frequency))]
    blocks=[hstack([D,z,-I]),hstack([-D,z,-I])]
    rhs=[np.zeros(n),np.zeros(n)]
    for i in [2,3]:
        blocks.extend([hstack([diags(a[:,i]),-I,z]),hstack([-diags(a[:,i]),-I,z])])
        rhs.extend([a[:,0],-a[:,1]])
    res=linprog(1e5*c,A_ub=vstack(blocks),b_ub=np.concatenate(rhs),
                bounds=[(None,None)]*n+[(0,None)]*(2*n),method="highs")
    assert res.success
    v=p.box(0)
    tv=err=p.box(0)
    for f,(x,q,w) in zip(res.x[:n],rows):
        u=p.box(round(float(f),6))
        tv+=(u-v).mag()
        err+=w*(x-q*u).mag()
        v=u
    tv+=v.mag()
    total=p.box("1.032")*err+p.box("1.286")*tv/(6*frequency)
    return [str(z.hi) for z in (err,tv,total)]

if __name__=="__main__":
    root,ref=map(Path,sys.argv[1:3])
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    import r634_correlated_full_material_mass as p
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='0f67a02e731d5c6d2349e36fd15a47498255f10ffe8315c89022b573adcbb616'
    sides=p.exact_inputs(root,ref)
    far=[]
    for rows in sides:
        y=p.box(0)
        for a,b,w,*_ in rows[1:-1]:
            if w[3]>0:y+=(p.box(b)-p.box(a))*p.box(w[3]).sqrt()
        far.append(p.box(y.lo)/p.box("1.370091"))
    compare=step(p.integrate_side,vars(p).copy())
    result=[price(p,compare(e,rows,far[1-e],False)[0],24576) for e,rows in enumerate(sides)]
    print(json.dumps(result,separators=(',',':')))
