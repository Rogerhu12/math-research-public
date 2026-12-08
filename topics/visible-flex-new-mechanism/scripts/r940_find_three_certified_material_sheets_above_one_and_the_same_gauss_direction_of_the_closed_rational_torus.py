"""Three different regular material sheets over one rigorously identical Gauss direction."""
import json,pathlib,time,math,itertools
import numpy as np
from scipy.optimize import root
from flint import arb,ctx
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as original
ctx.prec=200
derivs=[(1,0),(0,1),(2,0),(1,1),(0,2)]


def net(P,i,j):
    return np.diff(np.diff(P,n=i,axis=-3),n=j,axis=-2)*[1,5,20][i]*[1,5,20][j]


def bern(x,d):
    return [math.comb(d,i)*x**i*(1-x)**(d-i) for i in range(d+1)]


def ev(C,x,y):
    u=bern(x,len(C)-1);v=bern(y,len(C[0])-1)
    return sum(u[i]*sum(v[j]*C[i][j] for j in range(len(v))) for i in range(len(u)))


def numeric(surface,d):
    d=np.asarray(d)
    allnets=[net(surface,i,j).astype(float)/original.D for i,j in derivs]
    height=[A@d for A in allnets]
    ok=np.ones(surface.shape[:2],dtype=bool)
    for h in height[:2]:ok&=(h.min(axis=(2,3))<=0)&(h.max(axis=(2,3))>=0)
    info=[];v=np.cross(d,np.eye(3)[np.argmin(abs(d))]);w=np.cross(d,v);basis=np.stack([v,w])
    n=d/np.linalg.norm(d)
    for ij in np.argwhere(ok):
        i,j=ij
        hs=[z[i,j] for z in height]
        def fun(q):return [ev(a,*q) for a in hs[:2]]
        def jac(q):
            a,b,c=[ev(z,*q) for z in hs[2:]]
            return np.array([[a,b],[b,c]])
        for ini in [[.5,.5],[.25,.25],[.75,.75]]:
            sol=root(fun,ini,jac=jac,tol=3e-12)
            t=sol.x
            if np.max(abs(np.array(fun(t))))>1e-10 or min(*t,*(1-t))<2e-5:continue
            six=np.array([[ev(c,*t) for c in z[i,j].transpose(2,0,1)] for z in allnets])
            T=six[:2]
            if np.cross(T[0],T[1])@n<=0:continue
            du=np.linalg.solve(T@T.T,T)
            shape=du.T@(six[2:]@n)[[0,1,1,2]].reshape(2,2)@du
            R=basis@shape@basis.T
            row=np.array([R[0,0],2*R[0,1],R[1,1]])
            if np.linalg.norm(row)<1e-10:continue
            info.append(dict(i=int(i),j=int(j),t=t.tolist(),row=row.tolist()));break
    return info


def det3(a):
    return sum(a[0][i]*(a[1][(i+1)%3]*a[2][(i+2)%3]-a[1][(i+2)%3]*a[2][(i+1)%3]) for i in range(3))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]


def verify(surface,d,row):
    i,j=row['i'],row['j'];ds=list(map(int,d))
    P=surface[i,j]
    A=[net(P,a,b) for a,b in derivs]
    V=[[[[arb(int(t))/original.D for t in a[:,:,k][l]] for l in range(a.shape[0])]
        for k in range(3)] for a in A]
    q=[int(round(z*2**36)) for z in row['t']]
    x=[arb(z)/2**36 for z in q]
    def calc(y):return [[ev(c,*y) for c in a] for a in V]
    cent=calc(x);fc=[dot(ds,z) for z in cent[:2]]
    a,b,c=[dot(ds,z) for z in cent[2:]]
    inv=np.linalg.inv(np.array([[float(a),float(b)],[float(b),float(c)]]))
    den=2**40
    yy=[[int(round(z*den)) for z in line] for line in inv]
    Y=[[arb(z)/den for z in line] for line in yy]
    if yy[0][0]*yy[1][1]==yy[0][1]*yy[1][0]:raise AssertionError('inverse')
    for re in [23,26,29,31]:
        rad=arb(1)/2**re
        bounds=[z+rad*arb(0,1) for z in x]
        if not all(z>0 and z<1 for z in bounds):continue
        T=calc(bounds);a,b,c=[dot(ds,z) for z in T[2:]]
        Jac=[[a,b],[b,c]]
        B=[[int(u==v)-sum(Y[u][k]*Jac[k][v] for k in range(2)) for v in range(2)] for u in range(2)]
        rr=[abs(dot(Y[u],fc))/rad+sum(map(abs,B[u])) for u in range(2)]
        if not all(z<1 for z in rr):continue
        U,V=T[:2];N=cross(U,V);norm=arb(sum(z*z for z in ds)).sqrt()
        if not dot(N,ds)>0:continue
        e=[arb(z)/norm for z in ds];det=dot(N,N);g,h,k=dot(U,U),dot(U,V),dot(V,V)
        dual=[[(k*U[l]-h*V[l])/det for l in range(3)],[(g*V[l]-h*U[l])/det for l in range(3)]]
        ii=[[dot(e,T[2]),dot(e,T[3])],[dot(e,T[3]),dot(e,T[4])]]
        tangent=[int(j==int(np.argmin(abs(np.array(ds))))) for j in range(3)]
        v=cross(ds,tangent);w=cross(ds,v)
        comp=[[dot(a,b) for b in dual] for a in (v,w)]
        def S(u,v):
            return sum(comp[u][a]*ii[a][b]*comp[v][b] for a in range(2) for b in range(2))
        rowS=[S(0,0),2*S(0,1),S(1,1)]
        return rowS,dict(cell=[i,j],local_center_numerator=q,center_power=36,radius_power=re,
            inverse_numerator=yy,inverse_power=40,contraction_plus_residue=[str(z) for z in rr],
            outward_dot=str(dot(N,ds)),shape_row=list(map(str,rowS)))
    return None


def main():
    start=time.monotonic();path=next(pathlib.Path('.').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    J=np.load(path)['J'][0];surface=original.control(J);checked=[];win=None
    rng=np.random.default_rng(97251)
    directions=[[1,2,3],[2,1,3],[3,2,1],[-1,2,3],[2,-1,3],[2,3,-1],[1,1,2],[1,2,1],[2,1,1]]
    directions+=rng.integers(-7,8,(280,3)).tolist();seen=set()
    for d in directions:
        dd=math.gcd(*d)
        if dd==0:continue
        d=[int(v//dd) for v in d]
        if tuple(d) in seen:continue
        seen.add(tuple(d))
        group=numeric(surface,d)
        best=[]
        for triple in itertools.combinations(range(len(group)),3):
            arr=np.array([group[j]['row'] for j in triple])
            gamma=abs(np.linalg.det(arr))/np.prod(np.linalg.norm(arr,axis=1))
            if gamma>2e-7:best.append((gamma,triple))
        checked.append([d,len(group),max([a for a,b in best],default=0.)])
        for gamma,triple in sorted(best,reverse=True)[:4]:
            audit=[verify(surface,d,group[j]) for j in triple]
            if any(a is None for a in audit):continue
            determinant=det3([a[0] for a in audit])
            if not (determinant>0 or determinant<0):continue
            win=dict(direction=d,determinant=str(determinant),sheets=[a[1] for a in audit],
                normalized_numeric_determinant=gamma);break
        if win:break
    result=dict(certified=win is not None,witness=win,directions_examined=len(checked),
        maximum_same_normal_sheets=max(z[1] for z in checked),seconds=time.monotonic()-start)
    with open('three-certified-material-sheets-at-one-identical-gauss-direction-of-the-thick-torus.json','w') as f:
        json.dump(dict(summary=result,search=checked),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
