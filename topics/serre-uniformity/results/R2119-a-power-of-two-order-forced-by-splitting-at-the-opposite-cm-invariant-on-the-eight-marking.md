# A power-of-two order forced by splitting at the opposite CM invariant on the eight marking

Use [the two Pell sequences at eight](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md) for $K=D$ and $p>29339$. Consider the following three rows, with $L=156993135980040360$ and $n\equiv n_0\bmod L$. Call $J_0$ the value at $(e,n_0)$ and $J_1$ the value at $(1-e,n_0)$.

| $e$ | $n_0$ | $J_0$ | $J_1$ | $d$ |
|---|---|---|---|---|
| 1 | $-1$ | $-12288000$ | $-884736000$ | 43 |
| 0 | 0 | 0 | $-32768$ | 11 |
| 0 | 1 | 0 | $-884736$ | 19 |

The field $k=\mathbf Q(\sqrt{-d})$ is the CM field of $J_1$, and $p$ is already forced inert in the CM field $\mathbf Q(\sqrt{-3})$ of $J_0$. These CM values and orders can also be read from [Table 5](https://mathstats.uncg.edu/sites/yasaki/publications/neg23paper.pdf#page=18).

**Theorem.** If $p$ splits in $k$, put $m=n-n_0\ne0$, $a=v_2(m)$ and $\gamma=-(1+\sqrt2)^2$. Then
$$
       p\equiv 1\bmod8,\qquad
       \operatorname{ord}_p(\gamma)\mid 2^{a-1},\qquad
       J\equiv J_0\bmod p .                                        \tag{1}
$$
Here the order is taken in the units of the reduced quadratic algebra. Thus outside primes $1\bmod8$ both CM fields must be inert at $p$. In all three rows combined there are $O(\sqrt X/\log X)$ distinct primes $p\le X$ splitting in the opposite CM field. The count needs no height bound.

## 1. Three exact scalar tests

Let $t=2^{a-2}$, $r=8d$, $F=\mathbf Q(\zeta_r)$ and $x=\gamma^t$. The number $m$ is nonzero since $E$ is non-CM, and $L$ is divisible by $8\cdot3\cdot5\cdot d$. For each $u=1,3,5$ put
$$
                W_u=x^u-\zeta_r,\qquad
                \alpha_u=\mathrm N_{F/k}W_u .
$$
Every rational prime $q$ below a prime ideal dividing $W_u$ satisfies $q\equiv1\bmod r$. Indeed at two $\gamma$ reduces to one and $\zeta_r$ retains order $d$, and at $d$ the order of $\gamma$ divides $d+1\equiv4\bmod8$, whereas $\zeta_r$ retains order eight. At all other $q$ the reduction of $x^u$ has order $r$, hence $r\mid q-(2/q)$ by the norm-one property. Either sign of $1$ modulo eight gives $(2/q)=1$, proving the assertion.

Since $m/(tu)$ is $4d$ times an odd integer, at all these primes
$$
                              \gamma^m=-1 .
$$
In the Pell formula the ratio $(A+B\sqrt2)/(A-B\sqrt2)$ is $(-1)^e\gamma^n$. The formula for $J$ is Laurent polynomial in this ratio with coefficients integral away from two, by homogeneity after writing $a_{\rm par}=3+32B^3(A-B)/(A^2-2B^2)^2$ for the four-level parameter. Thus $J\equiv J_1\bmod q$. Each $q$ exceeds every prime factor of $J_1(J_1-1728)$ by the table and $q\ge8d+1$. Since $[J_1-1728]=[-d]$, the prime $q$ splits in $D=K$. In particular $q\ne p$ by inertness of the actual prime in $K$.

The good model at the nonelliptic invariant $J_1\bmod q$ has ordinary reduction of endomorphism algebra $k$, since $q$ splits in $k$. Its Frobenius is an algebraic integer $\pi\in k$ of norm $q$. Up to possible twisting by a sign, this is the Frobenius action on the original $p$-torsion, hence it belongs to the marked nonsplit Cartan by splitting in $K$. On the other hand $p$ splits in $k$, so the action lies in a split Cartan by CM. Indeed the full maximal order acts, and its reduction modulo $p$ is the split algebra acting faithfully on $p$-torsion by divisibility of endomorphisms killing that torsion. The Frobenius therefore acts by a scalar. It follows that $\pi\in\mathbf Z+p\mathcal O_k$. Either prime over $q$ has a generator in that order by conjugation. Since $\mathcal O_k^\times=\{\pm1\}$, factoring the ideals of $\alpha_u$ gives the exact conditions
$$
                         \alpha_u\in\mathbf Z+p\mathcal O_k
                              \qquad(u=1,3,5).                     \tag{2}
$$

## 2. The anti-invariant polynomials

Let $\chi_8,\chi_{-d}$ be the quadratic characters of the indicated discriminants on units modulo $r$. Define a monic polynomial
$$
   P(X)=\prod_{\chi_8(b)\chi_{-d}(b)=1}(X-\zeta_r^b)
          = A(X)+\sqrt{-2d}\,B(X),\qquad A,B\in\mathbf Z[X].
$$
The product uses $b$ modulo $r$. The coefficient statement holds since the character cuts out $\mathbf Q(\sqrt{-2d})$, whose integer ring has this basis. The relation with (2) is
$$
       \alpha_u=(x^u)^{-(d-1)} P(x^u).
$$
In fact the relative norm runs over $\chi_{-d}(b)=1$, with first term $x^u$ or $x^{-u}$ according to $\chi_8(b)$. In the second case move $x^{-u}$ outside, factor out $-\zeta_r^b$ and replace $b$ by $-b$ in the root. The product of the $d-1$ constants is one. Their exponents sum to zero modulo eight by pairing $3,5$ and modulo $d$ by summing the nonzero squares twice. Here $\chi_{-d}$ on these units is the Legendre symbol modulo $d$.

Complex conjugation fixes $x$, so subtracting the conjugate of this identity gives
$$
                       B(x)=B(x^3)=B(x^5)=0\bmod p                 \tag{3}
$$
in the reduced quadratic algebra. In particular the exactness of (2), with no discarded prime factors, matters here.

For each $d$, $G=X(X-1)(X+1)$ divides $B$. Put $H=B/G$. The gcd of the integer resultants of $H$ against $B(X^3)$ and $B(X^5)$ has the following prime factorization.
$$
\begin{array}{c|l}
 11 & 2^{20}3^{16}5^4 7^8\\
 19 & 2^{44}3^{38}5^4 17^4\\
 43 & 2^{104}3^{28}5^6 11^8 17^8 1741^4
\end{array}
$$
For reproducibility the following exact calculation uses Newton identities. The power sum of exponent $n$ of the selected roots is one half the sum of the Ramanujan sum of modulus $r$ and the Gauss sum for the primitive character $\chi_{-r}$ at $n$. The latter is $\chi_{-r}(n)\sqrt{-r}$ up to a common sign, harmless for $B$. Equivalently one may verify the polynomial by its product with its conjugate as in the code, since the two conjugate factors are irreducible over the quadratic field.
```python
import sympy as s
x=s.Symbol('x')
for d in [11,19,43]:
 r=8*d
 A=[1]
 B=[0]
 C=[0]
 D=[0]
 for n in range(1,2*(d-1)+1):
    u=r//s.gcd(r,n)
    C.append(int(s.mobius(u)*s.totient(r)//s.totient(u)))
    D.append(2*int(s.kronecker_symbol(-r,n)))
    a=-sum(A[n-i]*C[i]-(r//4)*B[n-i]*D[i] for i in range(1,n+1))
    b=-sum(B[n-i]*C[i]+A[n-i]*D[i] for i in range(1,n+1))
    assert a%(2*n)==b%(2*n)==0
    A.append(a//(2*n))
    B.append(b//(2*n))
 P=sum(t*x**(2*(d-1)-i) for i,t in enumerate(A))
 Q=sum(t*x**(2*(d-1)-i) for i,t in enumerate(B))
 assert s.expand(P**2+r//4*Q**2)==s.cyclotomic_poly(r,x)
 G=x*(x-1)*(x+1)
 H=s.cancel(Q/G)
 assert H.is_polynomial(x)
 assert s.gcd(H,Q.subs(x,x**3)) in [1,-1]
 Z=s.gcd(s.resultant(H,Q.subs(x,x**3),x),s.resultant(H,Q.subs(x,x**5),x))
 print(d,s.factorint(Z))
```

Thus $H$ cannot vanish together with both other polynomials in any residue field over $p$. By (3) the unit $x$ has $x^2=1$ modulo $p$. In particular $\gamma^{2^{a-1}}=1$ and $\gamma^m=1$ modulo $p$. The same ratio formula now gives $J\equiv J_0\bmod p$.

## 3. Congruence and count

The order of $\gamma$ divides $p-(2/p)$. Unless $p\equiv1\bmod8$, its two-part is at most four. The conclusion $x^2=1$ would then imply that $p$ divides the fixed absolute norm of $\gamma^4-1$, equal to $1152$, impossible. This proves (1).

For $2^j\le\sqrt X$ the candidate primes of order $2^j$ divide the nonzero norm of $\gamma^{2^j}-1$. The total logarithmic size of these integers is $O(\sqrt X)$ by geometric summation. Among $p>\sqrt X$ this allows $O(\sqrt X/\log X)$ primes, and the smaller primes satisfy the same count by the prime number theorem. For larger orders all $p$ satisfy $p\equiv1\bmod 2^{\lfloor(\log_2 X)/2\rfloor}$ since two splits. The Brun–Titchmarsh inequality gives the same count in that progression.
