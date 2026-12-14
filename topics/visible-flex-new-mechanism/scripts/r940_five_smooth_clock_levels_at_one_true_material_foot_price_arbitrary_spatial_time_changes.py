"""Five physical interior times price a continuously and spatially varying traversal."""
from r940_evaluate_two_true_interior_time_corners_at_one_fixed_material_point import *
from itertools import combinations
import numpy as np
from scipy.optimize import linprog


def derivatives(coefs,k,fraction,angle):
    B=[A(c.comb(5,i))*fraction**i*(one-fraction)**(5-i) for i in range(6)]
    jets=m.derivs(coefs,k,False)
    v=[sum(b*z(angle) for b,z in zip(B,jets[j:j+6])) for j in range(0,36,6)]
    return v[:3],v[3:]


def projected(link,t,k,pos,ang):
    n=len(link)-1
    coeff=[A(c.comb(n,j))*t**j*(one-t)**(n-j) for j in range(n+1)]
    dcoeff=[A(c.comb(n-1,j))*t**j*(one-t)**(n-1-j) for j in range(n)]
    state=[[sum(b*X[i][l] for b,X in zip(coeff,link)) for l in range(6)] for i in range(3)]
    U,V=derivatives(state,k,pos,ang)
    loc=[point(X,ang,pos) for X in link]
    speed=[sum(dcoeff[j]*(loc[j+1][i]-loc[j][i]) for j in range(n)) for i in range(3)]
    dot=lambda u,v:sum(a*b for a,b in zip(u,v))
    norm=dot(speed,speed)
    if not norm>0:return None
    a=dot(U,speed);b=dot(V,speed)
    e=dot(U,U)-a**2/norm;f=dot(U,V)-a*b/norm;g=dot(V,V)-b**2/norm
    return [e,2*f,g,-(e*g-f*f)]


def null_cert(rows,subset):
    R=[rows[i] for i in subset]
    w=[]
    for j in range(5):
        D=c.Matrix([a for i,a in enumerate(R) if i!=j]).det()
        w.append(D*(-1)**j)
    norm=sum(abs(z) for z in w)
    if not norm>0:return None
    value=1000000*abs(sum(w))/norm
    return float(value.lower()),str(value.lower()),str(value.upper()),[str(z) for z in w]


def trial(links,clocks,k,pos,ang):
    rows=[];labels=[]
    for i,t in clocks:
        r=projected(links[i],A(t)/4,k,pos,ang)
        if r is not None:rows.append(r);labels.append([i,t])
    D=np.array([[float(v.mid()) for v in row] for row in rows])
    # The four nuisance coefficients need no sign or size constraint.
    Q,values,_=np.linalg.svd(D,full_matrices=False)
    Q=Q[:,values>values[0]*1.e-13]
    dim=Q.shape[1]
    X=np.vstack((Q,-Q));rhs=np.r_[np.ones(len(D)),-np.ones(len(D))]
    op=linprog([0.]*dim+[1.],A_ub=np.column_stack((X,-np.ones(2*len(D)))),
               b_ub=rhs,bounds=[(None,None)]*dim+[(0,None)],method='highs',
               options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    assert op.success,op.message
    residual=abs(Q@op.x[:dim]-1)
    active=np.argsort(-residual)[:10].tolist()
    best=None
    for sub in combinations(active,5):
        test=null_cert(rows,sub)
        if test and (best is None or test[0]>best[0]):best=(*test,[labels[i] for i in sub])
    return dict(lower_float=best[0],lower=best[1],upper=best[2],weights=best[3],independent_link_and_quarters=best[4],
                floating_lp_ppm=1.e6*op.fun)


def main():
    d.initialize(sys.argv[4])
    tests=[]
    for j,k,ang,pos in ((166,66,-A(9)/13,one/2),(110,76,zero,one/2),(46,22,zero,one/2)):
        _,aff,cub,_=curves(panel(j),k,j)
        links=[[aff[i],aff[i+1]] for i in range(43)]+list(cub)
        # Leave the first and last fifth of the independent chain entirely free.
        clocks=[(i,t) for i in range(13,58) for t in ((1,3) if i>=43 else (2,))]
        q=trial(links,clocks,k,pos,ang)
        q.update(angle_panel=j,radial_cell=k,angle=str(ang),radial=str(pos))
        tests.append(q);print('FIVE_SMOOTH_PHYSICAL_CLOCK_ROWS',json.dumps(q),flush=True)
    assert max(q['lower_float'] for q in tests)>0
    Path('five-clock-forms.json').write_text(json.dumps(tests))
if __name__=='__main__':main()
