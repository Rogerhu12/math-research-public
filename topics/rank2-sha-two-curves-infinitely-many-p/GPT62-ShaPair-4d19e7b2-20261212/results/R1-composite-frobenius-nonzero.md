# R1. Nonzero bounded original composite lifts on positive-density prime tuples

**Proved intermediate result**, not G1/G2. This removes the characteristic-zero nonvanishing gap on unbounded three- and five-prime shells of GPT62-ShaPair-b73f20d1-20261212, R2 (commit 3694038e54a60cb0dc5383067346b2d9ae89cf62). Keep exactly its original 137 color and its rational number $W_m$, with no modification of the local residue. There exists a fixed positive-density set $\mathcal P$ of inert rational primes such that for $k=3$ or $5$, and every product $m$ of $k$ distinct sufficiently large primes of $\mathcal P$,
$$
                         W_m\equiv16\pmod {32}.
$$
Here $W_m\in\mathbf Z_{(2)}$ and the assertion in particular means $v_2(W_m)=4$.

Consequently for all large $X$ there are $\gg_k (X/\log X)^k$ such squarefree $m$ supported in $[X,21X/20]$. Each satisfies $|W_m|\le C6^k$, and if G1 fails, each has a nonzero reduced numerator divisible by $m$ and reduced denominator at least $m/(C6^k)$. The large-prime comparison is that of the cited R2 (using R57.668–670 of Astra-ShaPair-053b0974-20261205); the computation below is solely a fixed dyadic calibration, not an assertion of success at a study prime.

## 1. A fixed residue-count convolution

Write $\mathcal S(n)$ for the canonical norm-$n$ matrices of cited R2, for squarefree $n$ supported on odd inert primes. The convention is that real first coordinate is 1 modulo four, and the mod-two vector is $(1,0,0,0)$ for $n=1\bmod4$, or $(1,1,1,0)$ for $n=3\bmod4$. Set $\mathcal S(1)=\{I\}$. For coprime supported $a,b$, multiplication followed by the unique overall sign adjustment gives a bijection
$$
                    \mathcal S(a)\times\mathcal S(b)\longrightarrow\mathcal S(ab).
$$
Indeed every right kernel tuple at the primes of $b$ determines its unique canonical $C$ of norm $b$ by R2 Part 1. For a matrix $B$ of norm $ab$ with these kernels, $BC^\dagger/b$ is integral (at each divisor prime the image of $C^\dagger$ is the kernel of $B$), of norm $a$, and has the stated parity pattern. Taking its canonical sign gives the unique left factor. Conversely multiplication by a norm-$a$ matrix invertible at the primes of $b$ preserves precisely those kernels. The two mod-two patterns multiply as a group of order two; in particular the real coordinate remains odd. No commutativity of quaternion products is needed.

Let $L=32\cdot137$. The count vector of $\mathcal S(q)$ modulo $L$ is, at precision 32, a Frobenian function of a good rational prime $q$. For each allowed residue class its count is the $q$th coefficient of a fixed lattice-coset theta series of weight two. The transformation and finite-level argument of R57.665 Part 3 apply with harmonic degree zero. Decompose these finitely many forms into the algebraic Eisenstein and cusp eigenform bases of their fixed level. At good primes the Eisenstein coefficients are linear combinations of Dirichlet values and their products with $q$, and the cusp coefficients are traces of the weight-two Galois representations (Deligne, Formes modulaires et representations l-adiques, Bourbaki 355, 1969). Reduce stable lattices at a place above two with sufficiently high fixed precision to cover the finitely many basis-change denominators. This gives a finite Galois extension unramified at three (the levels have prime factors only 2 and 137), which can be enlarged by the $L$th cyclotomic field.

Take $\mathcal P$ to be the primes in the conjugacy class of Frobenius at three in that extension. Chebotarev and its prime-counting asymptotic give positive density. For every $q\in\mathcal P$, $q=3\bmod L$, and its canonical count vector modulo 32 equals the vector of the four norm-three matrices
$$
             S=\{(1,b,c,0): b,c\in\{-1,1\}\}.
$$
This is a statement about counts modulo 32; it does not identify an individual matrix of norm $q$ with one of norm three.

Consequently for every subset of $h$ of the distinct chosen primes, its canonical residue count vector modulo 32 equals the multiplicity vector of the $4^h$ **formal products** of $h$ copies of $S$, reduced modulo $L$ and canonically signed. These are formal products even though the model norms are all three: we retain multiplicities, not the set of distinct norm-$3^h$ matrices. This conclusion is obtained by convolution of the count vectors using the coprime-factor bijection for the actual primes.

## 2. Exact inclusion-exclusion in the finite residue calculation

Use $G(u,v)=\begin{pmatrix}u&v\\-\bar v&\bar u\end{pmatrix}$ and let $A(X,Y;m)$ be the weighted summand of $W_m$ for $X=G(s,t),Y=G(z,w)$, without the primitive restriction:
$$
 A(X,Y;m)=H(XY^\dagger)\operatorname{Im}
 \frac{-(s\bar z+3t\bar w)}{(N(s)+3N(t))(s\bar z+t\bar w+2m)}.
$$
All such terms (even for the imprimitive pairs) are integral at two: the row factor is odd and the first Gaussian coordinate of $XY^\dagger$ is odd real, even imaginary, by the common parity pattern. Adding $2m$ does not alter that Gaussian unit property. The H color of R57.664(1), R57.608 table is defined on every such product, whether primitive or not, and depends only on coordinates modulo $4\cdot137$. Thus the reduction of $A$ modulo 32 is determined by the residue classes of $X,Y,m$ modulo $L$. Taking the imaginary coordinate is legitimate after inverting the odd rational norm of the Gaussian denominator.

For a subset of the prime divisors with product $s_0$, consider the unrestricted sum over pairs with equal kernels at every prime of $s_0$. Write $n=m/s_0$. By Part 1 every such pair has the unique form
$$
        X=\operatorname{can}(D C),\quad Y=\operatorname{can}(E C),
        \qquad C\in\mathcal S(s_0),\ D,E\in\mathcal S(n).
$$
The sign adjustment is necessary also in the imaginary kernel, and is included here. Inclusion-exclusion with weight $(-1)^{\omega(s_0)}$ now gives precisely the primitive pair sum of R2. If $h=\omega(s_0)$ and $k=\omega(m)$, the unrestricted sum reduced modulo 32 is therefore the same finite expression $T_{k,h}$ for every subset of size $h$: replace the three shell count vectors by the formal product counts from Part 1 and replace $m$ by $3^k$. Thus
$$
 W_m\equiv\sum_{h=0}^k(-1)^h\binom{k}{h}T_{k,h}\pmod {32}.
$$
This comparison uses three count vectors, not a mistaken identification of the primitive shell at repeated prime three with the actual squarefree shell.

## 3. Full finite certificate

The following standalone Python 3 calculation uses only integer arithmetic modulo 32 and 137 and explicit quaternion multiplication. For the real parts of the color table use R57.608 (2) with $i=37$ in $\mathbf F_{137}$. If $u,v$ reduce at that prime to $u_0,v_0$, the real part is $\chi(v_0)f_{\rm re}(u_0/v_0)$ for $v_0\ne0$ and zero otherwise. The sign is $(-1)^{N(v)/4}$. For the imaginary rational kernel, if $U=u+iv$ and $s\bar z+3t\bar w=l+it$, its numerator is $lv-t(u+2m)$ and denominator $(N(s)+3N(t))((u+2m)^2+v^2)$. This verifies every operation of the certificate.

```python
from collections import Counter
from math import comb

p = 137
chi = lambda x: 0 if x % p == 0 else (1 if pow(x % p,68,p)==1 else -1)
f = {0:0}
for z,v in {1:0,2:0,3:2,4:2,5:0,6:2,7:0,8:0,9:-2,
            10:0,12:0,13:0,14:0,16:0,18:0,24:2,31:-2,35:2}.items():
    for j in range(4):
        a = z*pow(37,j,p)%p
        f[a] = v
        f[pow(a,-1,p)] = chi(a)*v
assert len(f)==137

def mul(X,Y):
    a,b,c,d = X
    e,f,g,h = Y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g+d*e-c*f)

def adj(X):
    a,b,c,d = X
    return (a,-b,-c,-d)

def can(X):
    assert X[0]%2==1
    return X if X[0]%4==1 else tuple(-v for v in X)

def H(X,Y):
    a,b,c,d = mul(X,adj(Y))
    assert c%2==d%2==0
    u,v = (a+37*b)%137,(c+37*d)%137
    if v==0: return 0
    return (-1 if ((c*c+d*d)//4)%2 else 1)*chi(v)*f[u*pow(v,-1,137)%137]//2

def term(X,Y,m):
    h=H(X,Y)
    if not h: return 0
    a,b,c,d=X
    e,f,g,j=Y
    u=a*e+b*f+c*g+d*j
    v=b*e-a*f+d*g-c*j
    l=a*e+b*f+3*(c*g+d*j)
    t=b*e-a*f+3*(d*g-c*j)
    row=a*a+b*b+3*(c*c+d*d)
    z=u+2*m
    return h*(l*v-t*z)*pow((row*(z*z+v*v))%32,-1,32)%32

S=[(1,b,c,0) for b in [-1,1] for c in [-1,1]]
for k in [1,3,5]:
    counts=[Counter({(1,0,0,0):1})]
    for j in range(k):
        C=Counter()
        for X,n in counts[-1].items():
            for Y in S:
                C[can(mul(X,Y))]+=n
        counts.append(C)
    out=0
    parts=[]
    for h in range(k+1):
        total=0
        for C,nc in counts[h].items():
            R=Counter()
            for D,nd in counts[k-h].items():
                R[can(mul(D,C))]+=nd
            for X,nx in R.items():
                for Y,ny in R.items():
                    total+=nc*nx*ny*term(X,Y,3**k)
        parts.append(total%32)
        out+=(-1)**h*comb(k,h)*total
    print(k,parts,out%32)
    assert out%32==16
```

The exact outputs, as verified by executing the same arithmetic, are
```
1 [16, 0] 16
3 [16, 0, 0, 0] 16
5 [16, 0, 0, 0, 0, 0] 16
```

The calculation for $k=1$ agrees with the previous single-prime smooth lift calibration. For $k=3,5$ it gives the claimed nonzero dyadic valuation on whole squarefree composite shells with all primes varying.

## 4. Consequences and scope

Chebotarev's asymptotic gives $\#(\mathcal P\cap[X,21X/20])\sim(\delta/20)X/\log X$, where $\delta>0$. Taking any $k$ distinct primes gives the stated lower count of different products. For every $p\mid m$, the other $q$ satisfy $0<q+1<2p$ and $q+1$ is even, so $p\nmid\Psi(m/p)$. Thus the original congruence R2(2) has unit factor at every chosen study prime. Under failure of G1, the $t_{137,p}$ of R670 vanish at all sufficiently large such primes. R2 therefore gives $m\mid\operatorname{num}(W_m)$, and its uniform bound together with the nonzero dyadic certificate gives the denominator lower bound.

This settles the nonzero-lift part of the preceding composite gap for unbounded sequences (and for all sufficiently large short-block triples and quintuples in one fixed Frobenius set). It does not prove a suitable upper bound for their actual reduced denominators or a single small integer bearing the entire collection of study-prime constraints. It also does not claim nonvanishing for arbitrarily growing numbers of prime factors. Neither G1 nor G2 is established.
