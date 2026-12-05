# R43 supplement. The two fixed polynomial sources and their complete common zero divisor

Keep the normalized real one-variable theta sources of [R43](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md), $P_{137},P_{219}$ with original rank-one calibrations $b_{137}=32640,\ b_{219}=23040$ and $P_d^{(m)}(0)=J_d[m,4]/b_d$. Write $\Sigma$ for the ordinary Weierstrass sigma of the marked lemniscatic lattice ($\Sigma'(0)=1$), and $U$ for the normalized even theta of the preceding results. Set
$$
 s=\Sigma/U,\quad t=s',\quad s^2=1/\wp,\quad t^2=1-s^4,\quad X=s^4.
$$
Indeed $(U/\Sigma)^2$ is elliptic, with a double pole of principal part $z^{-2}$ at the origin and a double zero at $T=(1+i)\Omega/2$. It equals $\wp$, by the common divisor and leading term. Differentiation and $(\wp')^2=4\wp^3-4\wp$ give the formula for $t$, with $t(0)=1$. Notice $s(iz)=i s(z)$, $t(iz)=t(z)$.

There exist fixed integral polynomials $A_{137},A_{219}$ of degrees 34 and 54 such that
$$
 P_{137}(z)=U(z)^{137} A_{137}(X(z)),\qquad
 P_{219}(z)=U(z)^{219} t(z) A_{219}(X(z)).                              \tag{1}
$$
Their contents are 16 and 64. The **exact** monic common divisor in $\mathbf Q[X]$ is $X(X^2-2X+5)$. Accordingly the two actual sources have the common entire factor
$$
 D(z)=\Sigma(z)^2\Sigma((2+i)z)\Sigma((2-i)z)
                  =U(z)^{12}X(z)\bigl(X(z)^2-2X(z)+5\bigr).                \tag{2}
$$
The **complete** common zero divisor of the two original sections is
$$
 4[O]+[T]+\sum_{Q\in E[2+i]\setminus\{O\}}[Q]+\sum_{Q\in E[2-i]\setminus\{O\}}[Q],
$$
and a common entire section with exactly that divisor is $U(z)D(z)$, of degree 13. The factor $D$ in (2) includes the eight nonzero points of $E[2+i]\cup E[2-i]$, in addition to vanishing to order four at 0. The residual coprimality concerns the fixed rational functions. The functional extracting a Taylor coefficient is linear and does not preserve multiplication.

## Divisors and degree bounds

The normalized $U(\Omega w)$ has multiplier
$(-1)^{uv}\exp(\pi\bar h w+\pi|h|^2/2)$ at $h=u+iv\in\mathbf Z[i]$. The integer matrices defining $J_d$ have $g^*g=d I$, so restriction to one variable of the product section gives the usual exponential factor of degree $d$, independent of the other coordinate. For 137 the mod-2 matrices are the identity. The multiplier of $P_{137}$ on this variable is consequently that of $U^{137}$. For 219 all matrices have parity $(1,1,1,0)$ in quaternion coordinates. On translation by 1 the first image column has Gaussian parities $1+i,1$; on translation by $i$ those entries are multiplied by $i$. In either case the product of the two old signs is $-1$; the second column gives the same sign. The extra multiplier on the full Gaussian lattice is $(-1)^{u+v}$. It is also the character of $s$ and $t$, since the odd sigma has semicharacter $(-1)^{u+v+uv}$. Thus $P_{219}/(U^{219}t)$ is elliptic. Both quotients in (1) are $i$-invariant; the invariant function field is $\mathbf C(\wp^2)=\mathbf C(X)$, since $X$ is invariant of degree four.

For 137 the sole possible pole on the curve after division by $U^{137}$ is at $T$, above $X=\infty$; its order is at most 137, while $X$ has pole order four. For 219, $t$ has poles of order two at $T$. At finite $X\ne1$ no poles of the rational quotient are possible. At $X=1$, $t^2=1-X$: a denominator of order $j\ge1$ for $A_{219}$ would leave order $1-2j<0$ in $t A_{219}$, measured with the local parameter $t$. This is impossible since $P_{219}/U^{219}$ has no such pole. Hence the degree bounds are $\lfloor137/4\rfloor=34$ and $\lfloor(219-2)/4\rfloor=54$. Both $P_d$ have exact order four at 0, so both $A_d$ have a simple zero there. The leading $X$-coefficients at zero are $1360$ and $-960$, from $P_d^{(4)}(0)/4!$.

## Complete coefficients and verification

Coefficients below are in ascending order, with the zero constant included.
~~~python
A137=[0,1360,674016,-13021952,-376694528,3056311680,-23350714880,138904600320,-262751276800,-1148127940416,-30276456064,43372087139584,-194297374089984,393982140237440,-457947003580416,441169120601856,-621715730332416,912404036069344,-925951475580352,604144588148480,-204163820877056,-56701520568704,123547636444672,-80747411880704,29315435836160,-5132401747776,-281575001216,288750765824,-24068899072,-7759604352,558281728,4855040,-1157376,-20144,-32]
A219=[0,-960,1140864,604509056,-12989094400,296391310656,-5959353943680,205120871218688,-1119292555100160,3401822133907840,-32773369586911488,-537963888116713728,10341982616265774080,-86642154560557068928,507055708652341489920,-2197559748988599482880,6962874556284444856320,-15767681804110757729088,21929764196711718780288,3075483578829945386112,-115971319966712852712960,359464776755365136175552,-679568574185786299188096,916475206027677993827328,-928889107412518723043328,707727865768490548144384,-338716527657265566008832,-86074813597859855891968,470771597677162053335040,-708413904914202252875520,751336158713655500908032,-657652272555446290646016,521330242354943521480704,-383552240396424419147328,245600549802830277221248,-123979034163225702075264,44595589662315163052544,-9568501941347406922560,261290763281727740544,530656838268762408448,-158567847899081228288,19306348843863027072,-1243368409084829952,54318753910339328,50910496206320640,-19859430177304192,2157039614449920,-30518135112192,-33583724474368,1720093461824,9075093120,93148032,-19251712,-37824,-128]
~~~

The following self-contained ordinary Python verifier reconstructs the full lists from the old norm shells and the integral recurrence for $U$. It uses exact Gaussian integer arithmetic. The four quaternion coordinates for $r\bar\gamma$ reproduce $W_d$ at 2; only the last two are needed. At odd places the signs come from the original image columns. The real fourth coordinate derivative is an exact integer before any reduction.
~~~python
from math import comb, factorial, isqrt, gcd
from itertools import product
from functools import reduce

def old(d):
    r=(1,0,0,0) if d==137 else (1,1,1,0)
    qr=[137] if d==137 else [3,73]
    I={q:next(i for i in range(q) if i*i%q==q-1) for q in qr if q!=3}
    def leg(x,q):
        return 0 if not x%q else (1 if pow(x,(q-1)//2,q)==1 else -1)
    R=range(-isqrt(d),isqrt(d)+1)
    for x,y,z,w in product(R,repeat=4):
        if x%4!=1 or any((a-b)%2 for a,b in zip((x,y,z,w),r)):
            continue
        if x*x+y*y+z*z+w*w!=d: continue
        v=1
        for q in qr:
            if q==3:
                aa,bb,cc,dd=x+z-w,-y+z+w,y+z+w,x-z+w
            else:
                i=I[q]
                aa,bb,cc,dd=x+y*i,z+w*i,-z+w*i,x-y*i
            n,h=(aa,cc) if aa%q or cc%q else (bb,dd)
            if h%q:
                u=n*pow(h,-1,q)%q
                v*=leg(1+u*u,3) if q==3 else leg(u,q)
            else: v*=int(q==3)
        if not v: continue
        a,b,c,e=r
        z0=-a*z+b*w+c*x-e*y
        w0=-a*w-b*z+c*y+e*x
        yield x,y,z,w,v*(1 if (z0+w0)%4==0 else -1)

def cmul(a,b):
    x,y=a
    z,w=b
    return x*z-y*w,x*w+y*z

def powers(a,N):
    p=[(1,0)]
    for _ in range(N): p.append(cmul(p[-1],a))
    return p

def jets(N):
    R=[0]*(N+1)
    V=R.copy()
    U=R.copy()
    U[0]=1
    for n in range(N):
        if n+2<=N:
            R[n+2]=(2 if n==0 else 0)-6*sum(comb(n,j)*R[j]*R[n-j] for j in range(n+1))
        V[n+1]=R[n]
        U[n+1]=sum(comb(n,j)*V[j]*U[n-j] for j in range(n+1))
    return R,U

def build(d,N):
    R,U=jets(N+4)
    M=[0]*(N+1)
    b=32640 if d==137 else 23040
    count=0
    for x,y,z,w,h in old(d):
        count+=1
        A,B,C,D=(powers(v,n) for v,n in [((x,y),N),((z,w),N),((-z,w),4),((x,-y),4)])
        for m in range(0,N+1,4):
            for j in range(5):
                cd=cmul(C[j],D[4-j])
                for k in range((-j)%4,m+1,4):
                    term=cmul(cmul(A[k],B[m-k]),cd)[0]
                    M[m]+=h*comb(m,k)*comb(4,j)*term*U[k+j]*U[m+4-k-j]
    assert count==(136 if d==137 else 288)
    assert all(v%b==0 for v in M)
    M=[v//b for v in M]
    def mul(F,G):
        out=[0]*(N+1)
        for i,a in enumerate(F[:N+1]):
            if a:
                for j,b0 in enumerate(G[:N+1-i]):
                    if b0: out[i+j]+=comb(i+j,i)*a*b0
        return out
    one=[1]+[0]*N
    X=mul(R,R)
    t=one.copy()
    for n in range(1,N+1):
        num=-X[n]-sum(comb(n,j)*t[j]*t[n-j] for j in range(1,n))
        assert num%2==0
        t[n]=num//2
    H=one if d==137 else t
    v=U[:N+1]
    h=d
    while h:
        if h%2: H=mul(H,v)
        v=mul(v,v)
        h//=2
    A=[]
    for n in range(0,N+1,4):
        assert H[n]==factorial(n) and M[n]%H[n]==0
        c=M[n]//H[n]
        A.append(c)
        M=[a-c*w for a,w in zip(M,H)]
        H=mul(H,X)
    assert not any(M)
    return A

assert build(137,136)==A137
assert build(219,216)==A219
assert reduce(gcd,A137)==16 and reduce(gcd,A219)==64
assert sum(A137)==-2**36 and sum(A219)==2**58
def quot(A,c):
    a=[v//c for v in A[1:]]
    assert A[0]==0 and all(v%c==0 for v in A)
    b=[0]*(len(a)-2)
    while len(a)>=3:
        k=len(a)-3
        b[k]=a.pop()
        a[k]-=5*b[k]
        a[k+1]+=2*b[k]
    assert not any(a)
    return b
def gcd_degree_mod(a,b,p):
    def trim(a):
        while a and a[-1]==0: a.pop()
        return a
    a=trim([v%p for v in a])
    b=trim([v%p for v in b])
    while b:
        q=pow(b[-1],-1,p)
        while len(a)>=len(b):
            k=len(a)-len(b)
            c=a[-1]*q%p
            for j,x in enumerate(b): a[j+k]=(a[j+k]-c*x)%p
            trim(a)
        a,b=b,a
    return len(a)-1
B137,B219=quot(A137,16),quot(A219,64)
assert B137[-1]==-2 and B219[-1]==-2
assert gcd_degree_mod(B137,B219,1009)==0
~~~
The congruence certificate is valid over $\mathbf Q$ because both cofactors have leading coefficient $-2$, a unit at 1009, and their integral product divisions were exact. The norm-shell construction, rather than any numerical interpolation at selected study primes, fixed their coefficients.

## The entire common factor

In $E_1$ the condition $x(2P)=-x(P)$ on a nonzero non-2-torsion point is
$$
 (x^2+1)^2=-4x^2(x^2-1),\qquad 5x^4-2x^2+1=0 .
$$
The two possibilities are $2P=\pm iP$; consequently $X(P)^2-2X(P)+5=0$ gives exactly the eight nonzero points of the two Gaussian kernels. They are simple roots on the curve because these finite nonzero $X$ values differ from the branch values $0,1,\infty$ of $X$. The two sides of (2) are sections with the same period multiplier: the total norm degree on the left is $2+5+5=12$, and the product semicharacter is trivial (the actions of $2+i$ and $2-i$ on the mod-2 lattice are equal). On the right the pole orders at $T$ from the degree-three polynomial are cancelled by $U^{12}$. The zeros agree with multiplicities. Their leading coefficients at the origin are both $5 z^4$. This proves the exact common factor identity.

For completeness, at $T$ the leading coefficients $-32,-128$ and the exact degrees in (1) give vanishing orders $137-4\cdot34=1$ and $219-2-4\cdot54=1$. At $X=1$, $A_{137}(1)=-2^{36}\ne0$, so the extra zeros of $t$ in the second source are not common. At all other finite $X$, exact division by $X(X^2-2X+5)$ and the modulo-1009 coprimality certificate exclude any further common zero. The normalized cofactors also have nonzero constant terms $17,-3$, so the common order at $O$ is exactly four. This proves the asserted complete divisor and the degree-13 common section $UD$.

In the range of R42 and the signed-square theorem, the remaining arithmetic question is whether at least one actual $P_d^{(p-1)}(0)/p$ is nonzero modulo $p$ for infinitely many split $p$. In (1) both the polynomial and its numerator scale have been fixed as $p$ varies.
