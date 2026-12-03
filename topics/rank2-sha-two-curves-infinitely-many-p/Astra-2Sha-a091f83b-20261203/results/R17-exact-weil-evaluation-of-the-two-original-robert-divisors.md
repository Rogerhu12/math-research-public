# R17：两原 Robert 标记除子的精确 Weil 互评与全函数传播

**已证明（中间结论）。** 2026-12-03。真实混合配对在每个好惰素处非零；尚无从两原 Mellin 坏条件到此配对的消失推论。

Put $a=137,\ b=219,\ D=ab=30003,\ E:y^2=x^3-x$, with the two genuine rational Coleman units $R_a,R_b$ of [the fixed-unit construction](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). Their tame divisors are disjoint. With the positive real square root, put
$
                 \epsilon=514881482+2972521\sqrt D .
$
The exact algebraic evaluation and reciprocal evaluation are
$
 \boxed{\,U=R_a(\operatorname{div}R_b)
           =R_b(\operatorname{div}R_a)
           =\epsilon^{-15360}.\,}                                         \tag{1}
$
In particular the two original residue vectors give a nonzero rational Kummer class in the fixed norm-one torus, namely $-7680$ times the path class of $\epsilon^2$ in [R9](R9-a-fixed-geometric-path-realizing-the-real-quadratic-unit.md). This applies at every $p$ after rationalization.

## Finite Fourier transform of the two actual divisors

Set $\lambda=(1+i)^3,\ \mathcal C=\beta/\bar\lambda$, with $E(\mathbf C)=\mathbf C/\beta\mathbf Z[i]$ and its prescribed real period. Write $z=\beta(x+iy)$ in unit-square coordinates and pair $k=k_1+ik_2$ by $k_1x+k_2y$. For $d=a,b$, [the four original weight-one rows, (1)](../../Astra-TwoSha-421b40c0-20261203/results/R15-original-four-character-fay-identity-and-primitive-remainder.md) gives the actual divisor
$
     r_d=\operatorname{div}R_d
        =2\sum_{u\bmod d}\left(\frac{N(1+\bar\lambda u)}d\right)
                  ([P_{d,u}]-[-P_{d,u}]),\qquad
          P_{d,u}=\frac{\beta(1+\bar\lambda u)}{d\bar\lambda}.
$
Zero Jacobi terms contribute nothing. The sign here can also be checked at a zero of the factor $1+u_{d,u}Y$ in the genuine unit; the degree-two deck partner is counted in the complete orbit. All supporting points have odd part of annihilator exactly $d$, so poles and zeroes of one divisor never meet those of the other. The reciprocal equality in (1) is the ordinary Weil reciprocity law.

Let $\chi_d(n)=(n/d)$. In the primary decomposition, the dyadic component of $P_{d,u}$ is $\mathcal C$ for $a$ and $-\mathcal C$ for $b$, since $a=1,\ b=-1\bmod4$. The odd component runs over $\beta v/d$, with $v\equiv\bar\lambda^{-1}(1+\bar\lambda u)\bmod d$; its weight is $\epsilon_d\chi_d(Nv)$, where $\epsilon_a=(8/a)=1,\ \epsilon_b=(8/b)=-1$. Write $\mathcal C_d$ for the two signed dyadic components. The Fourier transforms with the negative exponential convention are
$
 \widehat r_d(k)=-4i\,\epsilon_d\sin(2\pi\langle k,\mathcal C_d\rangle)\,
                             d\,\chi_d(Nk).
$
Here $\langle k,\mathcal C_d\rangle$ uses the normalized unit-square coordinates. To check the Gauss sum, at an odd prime $\ell\mid d$ the additive pairing is $\operatorname{Re}(\bar k v)$. When $Nk$ is a unit, scale $v$ by $\bar k$ to extract $(Nk/\ell)$. The Gauss sum at $k=1$ is precisely $\ell$, because $\sum_{y\bmod\ell}((x^2+y^2)/\ell)=\ell-1$ at $x=0$ and equals $-1$ at every $x\ne0$. The latter identity follows by counting the solutions to $(z-y)(z+y)=x^2$. A nonunit $k$ gives zero: at an inert prime this is the trivial additive character summed against a nontrivial multiplicative character, and at a split prime one of the two quadratic-character Gauss sums has trivial additive character. The CRT scalars for composite $d$ are rational units on each factor and hence have quadratic norm character one. This proves the displayed formula at every $k$.

Since $\mathcal C/\beta=(-1+i)/4$, its sine squared is one when $Nk$ is odd and zero otherwise. The opposite dyadic components and the opposite signs $\epsilon_a,\epsilon_b$ therefore give the exact product
$
        \widehat r_a(k)\overline{\widehat r_b(k)}
                  =16D\,1_{Nk\ {\rm odd}}\,\chi_D(Nk).                   \tag{2}
$

## Global reciprocity and the explicit exponent

On the flat unit-area torus the distributional identity
$\Delta\log|R_a|=2\pi r_a$ gives its nonzero Fourier coefficients
$-\widehat r_a(k)/(2\pi Nk)$. Apply heat smoothing and then evaluate on $r_b$. The supports are disjoint, so smoothing converges to the values of $\log|R_a|$ at the required points. The constant term disappears by $\deg r_b=0$. The coefficients $1_{Nk\ {\rm odd}}\chi_D(Nk)$ are periodic of mean zero on the Gaussian lattice: CRT separates the dyadic condition from an odd quadratic norm character whose complete sum is zero. Hence partial sums over $Nk\le X$ are $O_D(\sqrt X+1)$ by partitioning into complete periodic cells and their boundary. Partial summation thus identifies the heat limit with the convergent series at one. By (2),
$
 \log|U|=-\frac{8D}{\pi}\sum_{\substack{0\ne k\in\mathbf Z[i]\\Nk\ {\rm odd}}}
                                     \frac{\chi_D(Nk)}{Nk}
        =-\frac{48D}{\pi}L(1,\chi_-)L(1,\chi_+) .
$
Here $\chi_-=(\,\cdot\,/D)$ has negative discriminant $-D$ and $\chi_+=\chi_-\chi_{-4}$ has positive discriminant $4D$. To verify the constant, in $\operatorname{Re}s>1$ all ideals of $\mathbf Z[i]$ are principal with four generators. The norm-pullback Euler product is $L(s,\chi_-)L(s,\chi_+)$ by the split, inert and ramified local factors. Removing the ideal above 2 multiplies by $1-\chi_-(2)/2=3/2$ at one. Dirichlet's class number formulas give
$
 \log|U|=-48\,h(-D)\,h(4D)\log\epsilon_0,
$
where $h$ denotes the ordinary ideal class number and $\epsilon_0>1$ generates the free real unit group.

For the sign and embedding, the fixed units $R_d=F_d(-\bar\lambda/v)$ have $F_d\in\mathbf Q(\sqrt d)(Y)$, $v=y/x$, and their coefficient conjugation over $\sqrt d$ inverts them. Complex conjugation $c$ on constants gives $R_d^c=[-i]^*R_d$, since $\lambda/\bar\lambda=-i$. Hence $U^c=U$; it is fixed over $I=\mathbf Q(i)$ under the kernel of $\chi_a\chi_b$, and inverted under its nontrivial coset. Indeed the same assertions follow by acting directly on the rational divisor evaluations. Thus $U\in\mathbf Q(\sqrt D)$ of norm one. The antiholomorphic involution $T\mapsto-i\bar T$ pairs values of $R_a$ by complex conjugation and preserves the multiplicity in $r_b$. Every fixed point contributes a positive real number since the multiplicities in $r_b$ are even. All paired terms are positive as well. This proves $U>0$ in the given embedding.

For reproducibility the needed class numbers can be certified with the following small integer loops. Continued fraction partial quotients through the first Pell solution are $173,4,1,2,9,173,9,2,1,4$; their convergent norms are $-74,201,-119,37,-2,37,-119,201,-74,1$. Negative norm is impossible modulo 3. As the ring of integers is $\mathbf Z[\sqrt D]$, the first Pell solution gives $\epsilon_0=\epsilon$.
For the negative discriminant, count primitive reduced positive-definite forms with the usual boundary sign convention. For the positive discriminant obtain a rigorous interval for $L(1,\chi_+)$ from a complete character period; the following code uses only integer arithmetic.

~~~python
from math import gcd, isqrt

D = 30003
h_minus = 0
for a in range(1, isqrt(D // 3) + 1):
    for b in range(-a, a + 1):
        if (b*b + D) % (4*a):
            continue
        c = (b*b + D) // (4*a)
        if c < a or gcd(a, gcd(b, c)) != 1:
            continue
        if (abs(b) == a or a == c) and b < 0:
            continue
        h_minus += 1

f = 4*D
scale = 10**10
characters = {}
for q in (3, 73, 137):
    characters[q] = [
        0 if x == 0 else (1 if pow(x, (q-1)//2, q) == 1 else -1)
        for x in range(q)
    ]
partial = peak = rounded = 0
for n in range(1, f+1):
    chi = (0, 1, 0, -1)[n % 4]
    for q, table in characters.items():
        chi *= table[n % q]
    partial += chi
    peak = max(peak, abs(partial))
    rounded += chi*(scale//n)
assert (h_minus, partial, peak, rounded) == (40, 0, 162, 9583463850)
~~~

The rounding loss for the finite harmonic sum is at most $f/10^{10}$; the remaining Dirichlet-series tail has absolute value at most $162/f$ by partial summation and the periodic prefix bound. Thus $0.9569<L(1,\chi_+)<0.9598$. The elementary bound $20<\log\epsilon<21$ and the real class number formula give $7<h(4D)<9$. Hence $h(4D)=8$, $h(-D)=40$, and $48\cdot8\cdot40=15360$, proving (1).

## The full translated rational function, including both dyadic characteristics

For $d=a,b,D$, let $V_d=\sum_{v\bmod d}\chi_d(Nv)[\beta v/d]$. These even divisors use the full Gaussian residue classes. Since $D=3\bmod8$, its dyadic point and its $(8/D)$ sign are the same as for $b$. With $\delta_P=[P]$, the CRT computation consequently gives, for *all three* of the actual minimal marked units,
$
            r_d=2(\delta_{\mathcal C}-\delta_{-\mathcal C})*V_d .
$
Here $*$ is convolution of divisors for addition on $E$. Also $V_a*V_b=V_D$ exactly: the numerator $bv_a+av_b\bmod D$ runs over all classes and the two rational scaling factors modify their quadratic norm characters by squares. Set
$
                 C_{a,b}(Z)=\prod_{T}R_a(Z+T)^{r_b(T)},\qquad
                 T_0=2\mathcal C=(0,0).
$
Its divisor is $r_a*([-1]_*r_b)=8(\delta_O-\delta_{T_0})*V_D$, which is exactly the divisor of $R_D(Z+\mathcal C)^4$. Their ratio is constant. Translation by $T_0$ inverts each $R_d$, since the degree-two coordinate $v$ has deck map $P\mapsto T_0-P$ and is odd. Thus it inverts both candidate functions, and the constant is $+1$ or $-1$. At $O$ the left side is the positive $U$; $\mathcal C$ is fixed by $T\mapsto-i\bar T$, so $R_D(\mathcal C)$ is real and its fourth power is positive. Hence there is an exact identity of fixed functions
$
        C_{a,b}(Z)=C_{b,a}(Z)=R_D(Z+\mathcal C)^4,\qquad
                       R_D(\mathcal C)^4=\epsilon^{-15360}.                \tag{3}
$

This identity gives a genuine weighted propagation for the fixed characteristic-zero Cartier polynomials $F_{s,d}$ on $G=E^\natural$. Use the same fixed annihilator for all marks and [the unique marked-function construction](R14-fixed-characteristic-zero-functions-for-all-marked-cartier-polynomials.md) also for $R_D$; it needs regularity of $d\log R_D/\omega$ at $O$, not vanishing there. For canonical additive-extension torsion lifts, one has
$
       \sum_{T}r_b(T)F_{s,a}(P+T^\natural-\mathcal C^\natural)
                                              =4F_{s,D}(P).               \tag{4}
$
For $s=0$ differentiate (3). More generally, at any base point $X$ the only potential poles in the sum come from marked points $X+T-\mathcal C$ for $a$; all such $X$ are tame torsion points. Translation sends $X^\natural$ to $(X+T-\mathcal C)^\natural$, so its inverse transports the full residual polynomial to $r_a(X+T-\mathcal C)(u-u_X)^s$. The divisor identity in (3) shows these coefficients sum to $4r_D(X)$, including cancellation at every extraneous point. There is no pole at $O$, by the disjoint odd annihilators. The fixed norm operator for an integer congruent to one modulo the complete marking preserves each of these torsion lifts, so commutes with all the translations in the sum. The asserted equality follows from the marked-function uniqueness. Translation invariance therefore gives (4) also for $G_{s,d}=\mathcal J^s\mathcal D^{p-1}F_{s,d}$ after reduction at each sufficiently large good inert $p$. The unweighted values of the two original rows at the chosen identity need not determine this weighted sum on other fibers; already $s=0$ has the two original central zeros and the known nonzero value $f_D(O)$.

## A nonzero primitive local reading of these same two divisors

For every sufficiently large good inert $p$, use the fixed rational function of (3). Then $C_{a,b}(O)=U$, and $\operatorname{Norm}_{[-p]} C_{a,b}=C_{a,b}$ exactly. In fact translating a factor and applying the norm translates $\operatorname{Norm}_{[-p]}R_a=R_a$ by $[-p]T$, and $[-p]$ permutes the complete residue divisor $r_b$. No marked pole of a translated factor reduces to $O$ at the primes under consideration. The function $\mathcal L(Z)=\log_p C_{a,b}(Z)$ is rigid analytic on the open formal disk: expand the logarithm after dividing by $C_{a,b}(O)$, using the integral unit series with constant one, and add the scalar $\log_p U$. Its analytic equality under the sum of all $p$-torsion translates is $\sum_{P\in E[p]}\mathcal L(Z+P)=\mathcal L([-p]Z)$, since the branch logarithm is additive on products. The additive Schneider–Teitelbaum distribution $\nu$ of $\mathcal L$ therefore satisfies
$
     \nu|_{p\mathcal O}=p^{-2}[-p]_*\nu,\qquad
     \nu(1_{\mathcal O^\times})=(1-p^{-2})\mathcal L(O)
                              =-15360(1-p^{-2})\log_p\epsilon\ne0 .
$
The first equality follows by finite character orthogonality on $E[p]$ and the second by evaluation on the constant function. The logarithm of the fixed algebraic unit $\epsilon$ is nonzero at every finite place, since a suitable power lies in the disk of injectivity and $\epsilon$ is not torsion. Equivalently, if $\mu_{\partial\mathcal L}$ denotes the distribution of its invariant derivative in the same frame, then $\mu_{\partial\mathcal L}(1_{\mathcal O^\times}x^{-1})=\Omega \nu(1_{\mathcal O^\times})$, with its primitive dual period $\Omega$.

This gives a genuine nonzero mixed evaluation at all these primes, attached to the two actual divisors. The distribution is the complete tame translation of one logarithm by the residue vector of the other, and the displayed derivative reading has the $x^{-1}$ tame character. An implication from vanishing of the two original quadratic/cubic Mellin readings at the identity to vanishing of this particular mixed reading has not been proved.

