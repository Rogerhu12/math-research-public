# The sign-reversed CM test on four of the five aligned Pell rows

Use [the aligned three and four markings](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md), with $p>6833$, $K=D=K_3$, and
$$
  x+w\sqrt3=(1+\sqrt3)\epsilon^n,\quad
  \epsilon=2+\sqrt3,\quad
  s=x-1,\quad J=[4s(4-s^3)]^3,\quad
  n\equiv n_0\bmod L,\quad L=26165522663340060 .
$$
For the following four rows write $J_0,J_1$ for the invariants at $n_0,-1-n_0$ respectively. Their CM fields are the two displayed quadratic fields.

| $n_0$ | $-1-n_0$ | field of $J_0$ | field of $J_1$ |
|---:|---:|---|---|
| 0 | $-1$ | $\mathbf Q(\sqrt{-3})$ | $\mathbf Q(\sqrt{-19})$ |
| $-1$ | 0 | $\mathbf Q(\sqrt{-19})$ | $\mathbf Q(\sqrt{-3})$ |
| 1 | $-2$ | $\mathbf Q(\sqrt{-43})$ | $\mathbf Q(\sqrt{-67})$ |
| $-2$ | 1 | $\mathbf Q(\sqrt{-67})$ | $\mathbf Q(\sqrt{-43})$ |

**Theorem.** The prime $p$ is inert in the first field. If it splits in the second, set $m=n-n_0\ne0$ and $a=v_2(m)$. Then
$$
             p\equiv1,7\bmod24,\qquad
             8\mid\operatorname{ord}_p(\epsilon)\mid2^a,\qquad
             J\equiv J_0\bmod p .                                   \tag{1}
$$
In fact for $n_0=0,-1$ the prime $p$ must be inert in **both** fields. The number of distinct $p\le X$ splitting in the second field in any of these four rows is $O(\sqrt X/\log X)$. The conclusion makes no assertion for $n_0=-3$.

## 1. The needed periods

The CM fields follow by substitution and [the CM table, Table 5](https://mathstats.uncg.edu/sites/yasaki/publications/neg23paper.pdf#page=18), with all orders maximal. The first inertness is already proved in the aligned Pell result. Write $k=\mathbf Q(\sqrt{-d})$ for the second field.

We need $3\cdot5\cdot7\cdot d\mid m$ when $d\ne3$ and $3\cdot5\mid m$ for $d=3$. This follows from $L\mid m$ except for the prime $67$ in the row $n_0=1$. In that row use $n=1+Lj$ and test $j\bmod67$ at seven more primes. Here is the verification with the function `fails` of §2 of the aligned Pell result.
```python
L=26165522663340060
S=list(range(67))
for q in [401,3083,4021,4421,4691,6163,6833]:
    assert all(q%a for a in range(2,isqrt(q)+1))
    N=q-(1 if q%12 in (1,11) else -1)
    assert L*67%N==0
    x,y=1,1
    R=[]
    for _ in range(N):
        R.append(x-1)
        x,y=(2*x+3*y)%q,(x+2*y)%q
    S=[j for j in S if not fails(q,R[(1+L*j)%N])]
    print(len(S),end=' ')
assert S==[0]
```
The counts are $47,17,11,9,4,2,1$. The period used is $q-(3/q)$ since $\epsilon$ has norm one, and the same inert ordinary exclusion applies.

## 2. Split contacts

Suppose $p$ splits in $k$. Put
$$
    t=2^{a-1},\quad z=\epsilon^t,\qquad
   r=\begin{cases}12d&d\ne3,\\12&d=3.\end{cases}
$$
In $F=\mathbf Q(\zeta_r)$ take $\alpha_u=\mathrm N_{F/k}(z^u-\zeta_r)$ for $u=1,5,7$ if $d\ne3$, and $u=1,5$ otherwise. Every prime $q$ of the norm splits completely in $F$. Indeed two and three are absent by the reductions of $\epsilon$ of order at most two there and the respective residual orders of $\zeta_r$. At $d\ne3$ the order of $\epsilon$ divides $d+1\equiv8\bmod12$, whereas $\zeta_r$ retains order twelve. Thus $r\mid q-(3/q)$, which forces $q\equiv1\bmod r$ since both $1,-1\bmod12$ have $(3/q)=1$.

The exponent $m/(tu)$ is $r/2$ times an odd integer, so $\epsilon^m\equiv-1$ at the prime in question. This negates the first Pell coordinate relative to row $n_0$, giving **exactly** $J\equiv J_1\bmod q$ because
$$
               (1+\sqrt3)\epsilon^{-1-n_0}
                         =-(1-\sqrt3)\epsilon^{-n_0}.
$$
By the table $[J_1-1728]=[-d]$, and $q\ge r+1$ exceeds every prime divisor of $J_1-1728$ and of $J_1$ when nonzero. Thus $q$ splits in $K=D$, and $q\ne p$.

A degree-one Frobenius lift acts through the nonsplit Cartan at $p$. On the other hand the special fiber has invariant $J_1$ and is ordinary of endomorphism algebra $k$ by splitting at $q$. On the special prime-to-$q$ torsion this lift is induced by an endomorphism $\pi$ of degree $q$ in $k$, allowing an automorphism composed with Frobenius for the descent from a geometric good model as in [the oriented cyclotomic factor, §3](R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking.md). The action belongs to a split Cartan since $p$ splits in $k$ and the maximal order acts. It is therefore scalar. Factoring through $[p]$ after subtracting a scalar shows $\pi\in\mathbf Z+p\mathcal O_k$. Each prime over $q$ consequently has a generator in that order, by conjugation. Factoring $(\alpha_u)$ yields
$$
                  \alpha_u\in\mathcal O_k^\times
                                      (\mathbf Z+p\mathcal O_k).   \tag{2}
$$

## 3. Extracting the order

For $d=19,43,67$ the only units are signs. Put
$$
    P(X)=\prod_{\chi_{12}(b)\chi_{-d}(b)=1}(X-\zeta_r^b)
          = A(X)+\sqrt{-3d}\,B(X)
$$
over units $b\bmod r$, with $\chi_\Delta$ the character of discriminant $\Delta$. Thus $A,B$ have integer coefficients. The norm identity is
$$
                   \alpha_u=(z^u)^{-(d-1)}P(z^u).
$$
Indeed in the norm use the automorphisms with $\chi_{-d}(b)=1$. Those with $\chi_{12}(b)=-1$ take $z^u$ to its inverse. For these take out $(z^u)^{-1}(-\zeta_r^b)$ and replace the root by $\zeta_r^{-b}$. There are $d-1$ such terms, and the exponent sum is zero modulo twelve by pairing $5,7$, and zero modulo $d$ by summing all nonzero squares twice. This proves the identity. Subtracting its complex conjugate using (2) gives $B(z)=B(z^5)=B(z^7)=0\bmod p$.

We give the exact calculation with $G=X(X-1)(X+1)$ and $H=B/G$. It uses the power sums of the selected roots, obtained by halving the sum of the Ramanujan sum and the primitive quadratic Gauss sum. The latter at exponent $n$ is $\chi_{-r}(n)\sqrt{-r}$ up to a common sign. Equivalently the product check verifies the two conjugate monic factors since the cyclotomic polynomial has just these two factors over the indicated quadratic field.
```python
import sympy as s
x=s.Symbol('x')
for d in [19,43,67]:
 r=12*d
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

 Z=s.gcd(s.resultant(H,Q.subs(x,x**7),x),s.resultant(H,Q.subs(x,x**5),x))
 print(d,s.factorint(Z,limit=100000))
```
The gcd of the two resultants has prime supports
$$
        \{2,3,5,13\},\quad\{2,3,5,7,53,59\},\quad
        \{2,3,5,13,17,31,293\}
$$
in the three cases. Thus in each residue field over $p$ the unit $z$ must satisfy $z^2=1$.

For $d=3$ write $z^u=A_u+B_u\sqrt3$. Directly with $\zeta_{12}=\exp(2\pi i/12)$,
$$
     \alpha_u=(z^u-\zeta_{12})(z^{-u}+\zeta_{12})
                      =-i\zeta_{12}(1+2B_u\sqrt{-3}).
$$
The six units in (2) therefore give $2B_u=0,\pm1\bmod p$. But if $2B_1=\pm1$ then $A_1^2=7/4\bmod p$ and
$$
              B_5=B_1(16A_1^4-12A_1^2+1)=29B_1\bmod p,
$$
which is impossible. This again gives $z^2=1$.

In fact $d=3$ is impossible under splitting. In this case the same degree-one endomorphism $\pi$ at each contact acts on geometric $3$-torsion by a Frobenius lift whose projective order divides eight. This uses $q\ne3$, the rational pairing resolvent of the integral cube and the dihedral partition stabilizer in [the ternary calculation, §1](R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md). But $\pi$ belongs to $\mathcal O_k$ acting on that torsion and $(\mathcal O_k/3)^\times/\mathbf F_3^\times$ has order three since three ramifies. Thus it acts by a scalar there. The same divisibility argument gives $\pi\in\mathbf Z+3\mathcal O_k$ and so $\pi\in\mathbf Z+3p\mathcal O_k$. Factoring as in §2 now shows
$$
                   1+2B_1\sqrt{-3}\in\mu_6(\mathbf Z+3p\mathcal O_k).
$$
Since $B_1\equiv0\bmod p$, the displayed element is one modulo $p$. The unit must be a sign, as no other sixth root of unity reduces to a scalar at $p>3$. This would force $3\mid B_1$. On the other hand the coefficient of $\sqrt3$ in $(2+\sqrt3)^t$ is $t(-1)^{t-1}\bmod3$, nonzero since $t$ is a power of two. This contradiction excludes $d=3$.

For the other cases $\epsilon^{2^a}=1\bmod p$, implying the invariant congruence in (1). The order exceeds four since $|\mathrm N(\epsilon^4-1)|=192$. Thus $8\mid p-(3/p)$, which gives $p\equiv1,7\bmod24$. For $n_0=0$ this contradicts the required inertness in $\mathbf Q(\sqrt{-3})$.

Finally for orders $2^j\le\sqrt X$ the sum of logarithmic sizes of the norms of $\epsilon^{2^j}-1$ is $O(\sqrt X)$, giving $O(\sqrt X/\log X)$ possible $p>\sqrt X$, and smaller primes obey the same bound by the prime number theorem. Larger orders require $p\equiv\pm1$ modulo $2^{\lfloor(\log_2 X)/2\rfloor}$ and the Brun–Titchmarsh inequality completes the count.

