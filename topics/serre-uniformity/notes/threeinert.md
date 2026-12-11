# A prime-power cost in the aligned Pell index even when both CM fields are inert

Use the aligned integral three and four marking with $K=D=K_3$ and the two rows $n_0=0,-1$ of [the five-residue calculation](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md). Assume $p>6833$ and $p$ inert in $\mathbf Q(\sqrt{-3})$. Write
$$
 \epsilon=2+\sqrt3,\quad m=|n-n_0|=2^a3^b V,\quad
 (V,6)=1,\quad H=\log|J|,\qquad
 A=\begin{cases}a& n_0=0,\\1&n_0=-1.\end{cases}
$$
Thus $a\ge2$, $b\ge1$ and $5\cdot7\cdot11\cdot17\mid V$ by the known modulus. Let $R$ be the odd part of the order of $\epsilon$ modulo $p$. For $\ell\mid V$ write $\beta_\ell=v_\ell(V)$ and $\sigma_\ell=(-4/\ell)$.

**Theorem.** We have the simultaneous restrictions
$$
 \begin{split}
 A\sum_{\substack{\ell\mid V\\(3/\ell)=-1}}
          \big(a\beta_\ell+\beta_\ell^2\log\ell\big)
                 &\ll (H+\log p)/p,\\
 A\sum_{\ell\mid V}\log\ell
   \sum_{\substack{1\le k\le\beta_\ell\\0\le j<b\\
           R\nmid3^j\ell^{k-1}(\ell-\sigma_\ell)}}^{\!*}1
                 &\ll (H+\log p)/p,\\
 A\sum_{\substack{1\le j<b\\R\nmid3^j}}(a+j)
                 &\ll (H+\log p)/p .
 \end{split}                                                       \tag{1}
$$
The star omits $j=0$ when $(3/\ell)=-1$, since the first line then already handles **all** powers without the order test. For example, if the part of $m$ on primes $\ell\equiv5,7\bmod12$ is at least $H^\delta$ with fixed $\delta>0$, then $H\gg\delta p\log p$ for large $p$. If this part is supported on a fixed finite set of primes, under the same size hypothesis $H\gg_\delta p(\log p)^2$ with a constant also depending on that set.

## 1. Common CM contacts with a prescribed scalar normalization

Take $t=2^i$, where $0\le i\le a-2$ for $n_0=0$, and $i=a-1$ for $n_0=-1$. Fix $X=\epsilon^t$. For positive $u\mid3^{b-1}V$ put
$$
 X^u=A_u+B_u\sqrt3,\quad w_u=2B_u,\quad
 C_u=1+w_u\sqrt{-3},\quad
 N_u=C_u\bar C_u=X^{2u}-1+X^{-2u}.
$$
The primes of $N_u$ are prime to six by $N_u=1+12B_u^2$. At any such $q$ the order of $X^u$ is twelve since $N_u=(X^u)^{-2}\Phi_{12}(X^u)$. Therefore $12\mid q-(3/q)$, giving $q\equiv1\bmod12$, and $q\ne p$. The same order holds in either split embedding. Also $X^{6u}=-1\bmod q^{v_q(N_u)}$ since $\Phi_{12}(T)\mid T^6+1$. Thus $\epsilon^{n-n_0}$ is one or minus one to this depth for $n_0=0$ or $-1$, respectively. In either case the first coordinate of $(1+\sqrt3)\epsilon^n$ is one to this depth, using $(1+\sqrt3)\epsilon^{-1}=-1+\sqrt3$. Hence $v_q(J)\ge 3v_q(N_u)$ by $J=[4s(4-s^3)]^3$ with that first coordinate equal to $s+1$. We have $[J-1728]=[-3]$ locally and $q$ splits in $K$.

Let $k=\mathbf Q(\sqrt{-3})$. Call $q$ good for this test if a prime over it has a generator in $\mathbf Z+3p\mathcal O_k$, and call it bad otherwise. Both conjugate primes have the same test. We claim
$$
 \sum_{\text{bad }q} v_q(J)\log q\ll (H+\log p)/p ,                 \tag{2}
$$
where only primes in the indicated contacts are included. Indeed the special invariant is zero at $q\equiv1\bmod12$. A Frobenius lift of degree one acts on the special prime-to-$q$ torsion through a degree-$q$ endomorphism $\pi\in\mathcal O_k$, allowing a geometric automorphism composed with Frobenius as in [the oriented factor argument, §3](R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking.md). On $3$-torsion it must act by a scalar, since the projective order divides eight by the rational pairing resolvent of the cube, and also divides three by $(\mathcal O_k/3)^\times/\mathbf F_3^\times$. The maximal order acts by the order-three automorphism of the zero-invariant curve. Thus $\pi\in\mathbf Z+3\mathcal O_k$, by factoring through the multiplication map after subtracting a scalar. If it were scalar also on $p$-torsion the same argument would make $q$ good. At a bad $q$ this nonscalar element of the marked Cartan has centralizer the Cartan algebra. The direction $\sqrt{-3}$ on the reduction therefore agrees up to sign on $p$-torsion with the fixed marked direction. It lifts to normalized depth $v_q(J)/3$ by removing the linear term in a short good equation, as in the oriented factor argument. Applying [the rectangular torsion determinant, equation (1)](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md) gives (2).

For each $i,j$ as in the theorem, take $u_{\max}=3^j V$. The prime supports of $N_{u_{\max}}$ for different $(i,j)$ are disjoint. Indeed if $q\mid N_{3^j v}$ with $v\mid V$ then the order of $\epsilon$ at $q$ has the form
$$
                        2^{i+2}3^{j+1}f,\qquad f\mid v .            \tag{3}
$$
Every $N_{3^j v}$ divides $N_{u_{\max}}$ by the cyclotomic formula and $(V,6)=1$. Thus (2) pays for the bad mass of all $N_{u_{\max}}$ with multiplicities, with no loss in the number of indices.

## 2. Quotients and phases

For $\ell\mid V$, $u$ such that $\ell u\mid 3^{b-1}V$, put $\sigma=\sigma_\ell$ and use $C_u^{[\sigma]}=1+\sigma w_u\sqrt{-3}$. The quotient
$$
                        C_{\ell u}/C_u^{[\sigma]}
$$
is an algebraic integer in $k$. Indeed $C_u=1+\mathrm i(X^u-X^{-u})$ with $\mathrm i=\sqrt{-1}$. The two roots of $1+\mathrm i(T-T^{-1})$ are the primitive twelfth roots with exponents $1,5$, and those of the conjugate Laurent polynomial have exponents $7,11$. Raising to the power $\ell$ gives the required divisibility in $\mathbf Z[\mathrm i][T,T^{-1}]$, and specialization at a unit proves integrality.

If the norm quotient $N_{\ell u}/N_u$ has no bad prime factor, the indicated algebraic integer lies in $\mu_6(\mathbf Z+3p\mathcal O_k)$ by factoring its ideal. Write
$$
 T_h(w)=\frac{w+h}{1-3hw},\qquad
 h\in\{0,1,-1\},\qquad h\equiv w_{\ell u}-\sigma w_u\bmod3 .
$$
Then
$$
                     w_{\ell u}=T_h(\sigma w_u)\bmod p .             \tag{4}
$$
In fact the three units modulo sign have projective coordinates $1+h\sqrt{-3}$. Reducing the identity first at three fixes $h$ since neither norm is divisible by three, and reduction at $p$ gives (4). The denominator cannot vanish since the real coordinate of $C_{\ell u}$ is one and both norms are prime to $p$. Also $w_u=2tu(-1)^{tu-1}\bmod3$ by the binomial theorem.

For $u=3^j\ell^{k-1}$ and either $j>0$ or $(3/\ell)=1$, we have $h=0$. In fact $w_{\ell u}=\ell w_u\bmod3$ and in the latter case $\ell\equiv\sigma\bmod3$. Equation (4) forces
$$
                    X^{\ell u}=X^{\sigma u}
             \quad\text{or}\quad X^{\ell u}=-X^{-\sigma u}\bmod p .
$$
Since $p\equiv2\bmod3$, $p-(3/p)$ has two-part two. The second relation is impossible by evenness of $\ell+\sigma$. Thus $R\mid u(\ell-\sigma)$.

When $j>0$ and $N_{3^j}$ has no bad prime at all, $C_{3^j}\in\mu_6(\mathbf Z+3p\mathcal O_k)$. Its scalar reduction at three forces the unit to be a sign, so $w_{3^j}=0\bmod p$, giving $R\mid3^j$.

## 3. The incompatible phases at inert factors

Let $(3/\ell)=-1$, take $u=\ell^{k-1}$, and suppose that
$$
            N_{\ell us}/N_{us}\quad(s=1,5,7,11)                     \tag{5}
$$
are all defined and have no bad factors. We derive a contradiction. For odd $s$ define $P_s$ by $P_s(w_v)=w_{sv}$ identically, so
$$
 P_{-1}=-Z,\quad P_1=Z,\qquad P_{s+2}=(2+3Z^2)P_s-P_{s-2}.
$$
This follows by multiplying $X^{sv}-X^{-sv}$ by $X^{2v}+X^{-2v}$.

Here $\ell\equiv-\sigma\bmod3$. Write $c\in\{1,-1\}$ for the residue of $w_u$ at three and $w=c w_u$. In (4) for the first test one has $h=\sigma c$. Thus $w_{\ell u}=\sigma c T_1(w)\bmod p$. For the test at $s$, $h=\sigma c(-3/s)$ because $w_{us}\equiv s w_u\bmod3$. Using oddness of the polynomials we get
$$
                 P_s(T_1(w))=T_{(-3/s)}(P_s(w))\bmod p
                                    \qquad (s=5,7,11).              \tag{6}
$$
Clear the denominators and remove the common factor $1+3w^2$, nonzero modulo $p$ by inertness. The gcd of the two resultants using $5,7$ and $5,11$ is $2^{68}3^{54}5^{12}$. An exact check is
```python
import sympy as S
z=S.Symbol('z')
P={-1:-z,1:z}
for s in range(1,11,2):
    P[s+2]=S.expand((2+3*z*z)*P[s]-P[s-2])
def F(s):
    c=1 if s%3==1 else -1
    d=(1-3*z)**s
    h=S.cancel(d*P[s].subs(z,(z+1)/(1-3*z)))
    f=S.cancel((h*(1-3*c*P[s])-d*(P[s]+c))/(1+3*z*z))
    assert f.is_polynomial(z)
    return f
print(S.factorint(S.gcd(S.resultant(F(5),F(7),z),S.resultant(F(5),F(11),z))))
```
This contradicts (6).

## 4. Charging the distinct factors

Fix $i,j$ first. The product of the norm quotients
$$
           N_{3^j\ell^k}/N_{3^j\ell^{k-1}}
                         \qquad(\ell\mid V,\ 1\le k\le\beta_\ell)
$$
divides $N_{3^jV}$. To see this, set $T=X^{3^j}$. Up to Laurent monomials the factorization of $\Phi_{12}(T^V)$ consists of the factors $\Phi_{12f}(T)$ for $f\mid V$, each once by orders of roots. The displayed quotients correspond precisely to $f=\ell^k$. These products divide in the algebraic integers and the ratios are rational, hence integral. For each index in the starred sum §2 supplies a bad prime of its quotient. If this prime is different from $\ell$, it has $f=\ell^k$ in (3) by the cyclotomic order test, hence $q\ge\ell^k$ since every such $q$ splits in $\mathbf Q(\sqrt3)$. Even if it is $\ell$ the cost is at least $\log\ell$. Together with (2) this gives the second line of (1), since the number of $i$ is comparable to $A$. For $j>0$ with $R\nmid3^j$ the base term $N_{3^j}$ itself has a bad prime of cost $\gg i+1+j$ by §2 and (3). Summing gives the third line.

Finally take $j=0$ and $(3/\ell)=-1$. For $1\le k\le\beta_\ell$ the tests (5) apply except possibly at $k=\beta_\ell$ for $\ell=5,7$. For every tested $k$ they supply a bad prime $q$ of $N_{V}$. It is different from $\ell$ since $q\equiv1\bmod12$. The order (3) has $f\mid \ell^k s$ and $f\nmid\ell^{k-1}s$ for one $s\in\{1,5,7,11\}$. Indeed a twelfth root stays simple under powering by $\ell\ne q$, so a prime already present in the denominator would cancel with its full multiplicity. Consequently $\ell^k\mid f$ and $f/\ell^k$ divides $s$. In particular the cost is $\gg i+1+k\log\ell$ and a single prime can occur for at most four pairs $(\ell,k)$, since $f$ has at most two prime factors and each candidate exponent differs from the corresponding valuation by at most one. Summing over $i$ and these pairs gives the first line. Omitting the top index at $5,7$ costs only a constant factor if $\beta_\ell\ge2$. When $\beta_\ell=1$ its cost is absorbed by the term for $17$, an inert divisor of $V$ always present. This finishes (1). The two stated consequences follow by summing $\beta_\ell\log\ell$ and, on fixed support, by Cauchy–Schwarz.

