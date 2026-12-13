"""Small common-target solve on certified whole-sphere integral rows."""
from flint import arb as A, arb_mat as Matrix, ctx
from pathlib import Path
from scipy.optimize import linprog
import numpy as np
import sys,json,hashlib
ctx.prec=256

def log(k,**d):
    print(k,json.dumps(d),flush=True)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True)
    data=Path('sections.json').read_bytes()
    assert hashlib.sha256(data).hexdigest()==cfg['data']
    blocks=json.loads(data)
    assert sorted(r['section'] for r in blocks)==list(range(4))
    assert sum(r['stats']['panels'] for r in blocks)==240
    k=len(blocks[0]['values'])
    total=[[[sum(A(r['values'][j][i][a]) for r in blocks) for a in range(7)]
            for i in range(5)] for j in range(k)]
    assert k==9
    B=5+6*k
    eq=[];rhs=[];ub=[];parts=[]
    ad=A(cfg['square'])
    z=10**6
    for j,t in enumerate(total):
        jac=[];h=[]
        for i,row in enumerate(t):
            r=row[0]
            assert r>0
            J=[v/r for v in row[1:]]
            f=total[-1][i][0]/r
            a=np.zeros(B)
            a[6*j:6*j+6]=[float(y.mid()) for y in J]
            a[6*k+[0,1,1,2,3][i]]=-float(f.mid())
            eq.append(a);rhs.append(float(((f-1)*z).mid()))
            jac.append(J);h.append(f)
        w=Matrix(jac)
        T=w.transpose()
        P=T*(w*T).inv()
        parts.append((jac,h,P))
        for axis in range(3):
            for r in [0.,float(ad)]:
                for q in [-1.,1.]:
                    a=np.zeros(B);a[6*j+axis]=q;a[6*j+axis+3]=q*r;a[-1]=-1.
                    ub.append(a)
    cases=[]
    for free in [0,1,4]:
        cost=np.zeros(B);cost[-1]=1.
        bounds=[(None,None)]*(k*6)+[(0.,0.)]*(4-free)+[(-.3,.3)]*free+[(0.,None)]
        sol=linprog(cost,A_ub=ub,b_ub=np.zeros(len(ub)),A_eq=eq,b_eq=rhs,
             bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
        assert sol.success,sol
        y=[format(x,'.13f') for x in sol.x]
        c=[A(x) for x in y[6*k:-1]]
        C=[c[0],c[1],c[1],c[2],c[3]]
        rows=[]
        for j,(jac,h,P) in enumerate(parts):
            x=[A(x) for x in y[6*j:6*j+6]]
            errors=[(f-1)*z+f*C[i]-sum(a*b for a,b in zip(jac[i],x)) for i,f in enumerate(h)]
            delta=(P*Matrix([[v] for v in errors])).tolist()
            corrected=[m+v[0] for m,v in zip(x,delta)]
            P0=P.tolist()
            def sup(w):return max(float(abs(v).upper()) for v in w)+1.e-10
            slope=sup([corrected[i]+l*corrected[i+3] for l in (0,ad) for i in range(3)])
            gain=sup([sum(abs(u+l*v) for u,v in zip(P0[i],P0[i+3])) for i in range(3) for l in (0,ad)])
            coeff=sup(corrected[3:])
            amp=sup([sum(abs(v) for v in r) for r in P0[3:]])
            label=cfg['ids'][j]
            log('SLOPE',free=free,label=label,slope=slope,gain=gain,coeff=coeff,amp=amp,norm=sup(errors))
            rows.append(dict(label=label,input=y[6*j:6*j+6],corrected=list(map(str,corrected))))
        cases.append(dict(free=free,center=y[6*k:-1],rows=rows))
        log('TARGET',free=free,cost=float(sol.fun),center=y[6*k:-1])
    out=dst/'centers.json';out.write_text(json.dumps(cases,sort_keys=True))
    log('CENTERS',sha=hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
