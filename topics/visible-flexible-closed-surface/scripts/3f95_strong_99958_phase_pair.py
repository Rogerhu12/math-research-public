"""A genuine two-phase marked lower bound for every possible common metric of a fixed family."""
import numpy as np


def signed_length(metric,w,I):
    E,F,G=metric
    a,b=w
    return I.add(I.add(I.mult(I.pt(a*a),E),I.mult(I.pt(2*a*b),F)),I.mult(I.pt(b*b),G))


def witness(metric,I):
    n=len(metric[0][0])
    # Either window spans <=19*pi/60 < 1.035, the actual R327 material
    # angle excursion. The same marked tangent can therefore see both values.
    span=19*n//20+1
    slices=[(0,min(n,span)),(max(0,n-span),n)]
    best=None
    directions=[(1.,0.),(0.,1.),(1.,.25),(1.,-.25),(1.,.5),(1.,-.5),
              (1.,1.),(1.,-1.),(.5,1.),(-.5,1.),(.25,1.),(-.25,1.)]
    refined=set()
    for index,w in enumerate(directions):
        lower,upper=signed_length(metric,w,I)
        for l,r in slices:
            i=l+int(np.argmax(lower[l:r]))
            j=l+int(np.argmin(upper[l:r]))
            a=float(lower[i])
            b=float(upper[j])
            if a<=b or b<=0:
                continue
            if 20*abs(i-j)>19*n:
                raise ArithmeticError("Candidate angular pair cannot share a material trajectory")
            value=float(I.lo(I.lo(a-b)/I.hi(a+b)))
            if best is None or value>best["epsilon_lower"]:
                best=dict(epsilon_lower=value,large_angle_index=i,small_angle_index=j,
                          large_squared_length_lower=a,small_squared_length_upper=b,
                          half_sector_n=n,literal_tangent=list(w))
        if best is not None and index in (11,12):
            i,j=best["large_angle_index"],best["small_angle_index"]
            if (i,j) in refined:
                continue
            refined.add((i,j))
            def center(z):
                e,f,g=[(q[0][z]+q[1][z])*.5 for q in metric]
                return np.array([[e,f],[f,g]])
            ai,aj=center(i),center(j)
            # A floating eigensystem only proposes a direction. The witness
            # re-evaluates exact dyadic coefficients whose products fit binary64.
            try:
                lmat=np.linalg.cholesky(ai+aj)
                temp=np.linalg.solve(lmat,ai-aj)
                sym=np.linalg.solve(lmat,temp.T).T
                vals,vectors=np.linalg.eigh((sym+sym.T)/2)
                v=np.linalg.solve(lmat.T,vectors[:,np.argmax(vals)])
            except np.linalg.LinAlgError:
                continue
            v=np.rint((v/np.max(abs(v)))*2**20)/(2**20)
            directions.append(tuple(map(float,v)))
    return best
