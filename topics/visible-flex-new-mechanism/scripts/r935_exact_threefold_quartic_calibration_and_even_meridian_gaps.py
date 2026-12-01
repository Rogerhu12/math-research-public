"""Isolate the actual threefold root and test every even meridian channel of an elliptic horizontal seed."""
from fractions import Fraction as Q
import mpmath as mp
from r935_isolate_the_unique_twofold_ground_zero_with_regular_pole_polynomials import trim,scale,plus,product,derivative,positive_certificate


def residual(b,A,m):
    S=[1,-1];U=[b,1-b];v=[0,1];u2=product(U,U);p=m*m-1
    h=plus(scale(u2,-m*(m+1)),scale(S,p*b*(1-b)),scale(product(v,U),-2*p*(1-b)))
    T=plus(scale(product(product(v,S),product(u2,derivative(derivative(A)))),4),
           product(product(plus(scale(S,2),scale(v,-4*(m+1))),u2),derivative(A)),product(h,A))
    if sum(T)!=0:raise ArithmeticError('unmatched exact slope at a pole')
    out=[];v0=Q(0)
    for x in T[:-1]:v0+=x;out.append(v0)
    return trim(out)


def propose(b,m,n,precision,bits):
    with mp.workdps(precision):
        beta=mp.mpf(b.numerator)/b.denominator;C=mp.matrix(n+2);rhs=mp.matrix(n+2,1);p=m*m-1
        for i in range(n):
            v=(1-mp.cos(mp.pi*(2*i+1)/(2*n)))/2;S=1-v;U=beta+(1-beta)*v
            c0=-m*(m+1)*U**2+p*S*beta*(1-beta)-2*p*v*U*(1-beta)
            c1=(2*S-4*(m+1)*v)*U**2;c2=4*v*S*U**2
            for j in range(n+1):
                C[i,j]=c0*v**j
                if j:C[i,j]+=c1*j*v**(j-1)
                if j>=2:C[i,j]+=c2*j*(j-1)*v**(j-2)
            C[i,n+1]=S*U**2
        C[n,0]=1;rhs[n]=1
        for j in range(n+1):C[n+1,j]=4*j+m+2*(m-1)*(1-beta)
        out=mp.lu_solve(C,rhs);den=1<<bits
        A=[Q(int(mp.nint(out[j]*den)),den) for j in range(n+1)]
    A[0]=Q(1);r=4*sum(derivative(A))+(m+2*(m-1)*(1-b))*sum(A)
    A[-1]+=r/4;A.append(-r/4);return trim(A)


def isolate(model,cfg):
    m=model['m'];center=Q.from_float(model['b']);left=right=None;proof=[]
    for bits in cfg['offset_bits']:
        for sign in (-1,1):
            b=center+sign*Q(1,2**bits)
            if left is not None and b<=left or right is not None and b>=right:continue
            for n in cfg['orders']:
                A=propose(b,m,n,cfg['digits'],cfg['bits']);R=residual(b,A,m)
                s=(R[0]>0)-(R[0]<0);ok=positive_certificate(A,cfg['cells'])
                signed=positive_certificate(scale(R,s),cfg['cells']) if s else dict(positive=False)
                if ok['positive'] and signed['positive']:
                    proof.append(dict(b=str(b),ground_sign=-s,A=[str(v) for v in A],calibration=ok,quotient=signed))
                    if s>0:left=b
                    else:right=b
                    break
    result=dict(complete=left is not None and right is not None,signed_tests=proof)
    if not result['complete']:return result
    if left>=right:raise ArithmeticError('inconsistent strict ground signs')
    result['bracket']=[str(left),str(right)]
    c0=(1-right)/right;c1=(1-left)/left;N=cfg['gap_cells'];tests=[]
    mass=[Q(0)];moment=[Q(0)]
    for i in range(N):
        z=Q(i,N);u=z+Q(1,N);v=z*z
        upper=max(0,-1/(1-v)**2+c1/(1+c0*v)**2-2*c0*v/((1-v)*(1+c1*v)))
        mass.append(mass[-1]+upper/N);moment.append(moment[-1]+upper*(z+u)/(2*N))
    for j in range(1,N):
        t=Q(j,N)
        if not Q(1,40)<=t<=Q(2,5):continue
        U=[t*mass[j]-moment[j],moment[-1]-moment[j]-t*(mass[-1]-mass[j])]
        tests.append((max(U),t,U))
    M,t,U=min(tests,key=lambda x:x[0])
    result.update(pinned_height=str(t),strict_positive_codimension_one={str(k):bool((k*k-1)*M<1) for k in (4,6,8)},
                  one_sided_integral_upper=[str(v) for v in U])
    return result
