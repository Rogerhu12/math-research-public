# R2083 — Small CM derivatives and near-uniform nonvanishing of the original shifted Abel quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-small-cm-derivatives-and-near-uniform-nonvanishing-of-the-original-shifted-abel-quotient.md)。以下保留全部证明正文。

# Small CM derivatives and near-uniform nonvanishing of the original shifted Abel quotient

Use the fixed fine curve $X$, its CM mark $P_0$, the weight-two form $g_C$ and its differential $\omega_C$ of [the Abel logarithm comparison](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md). Retain the original maps $f_i:X\to E_1$, $E_1:y^2=x^3+1$, $f_i(P_0)=0$, and the fixed row $\omega_C=\sum_i c_i f_i^*\omega_E$ of [the fixed elliptic power](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md). Enlarge the fixed Galois field $F/\mathbf Q$ of those data to contain $K=\mathbf Q(\sqrt{-3})$ and the fixed algebraic frames used below.

For all sufficiently large $x$, apart from at most $O(\log\log x)$ split rational primes in $[x,2x]$, the following holds for **all finite wild characters simultaneously**. In the ordinary Serre–Tate coordinate $t$ at $P_0$, write $\mu$ for the measure with Amice transform $g_C(P_t,\omega_{\rm Ig})$, and set
$$
 \mathcal L_r(T)=
   \int_{\mathbf Z_p^\times}(1+T)^{\ell(z)}
                       \frac{\omega(z)^r}{z}\,d\mu(z),\qquad
 \ell(z)=\log(z^{p-1})/\log(1+p),
$$
with $\omega$ the Teichmüller character. Then
$$
                 \mathcal L_1(\chi(1)-1)\ne0                          \tag{1}
$$
for every finite-order character $\chi$ of $\mathbf Z_p$, including the trivial one. On the strongly split ray this is the original $L^J_C$ and hence gives nonvanishing of the physical quotient at $(1+p)^{-1/(p-1)}\chi(1)-1$. Outside that ray the assertion concerns the same geometric Abel readings, without an assertion about the old-label factors in the identification with the physical measure.

There is a quantitative statement about the **other** tame characters in this argument. For split primes outside a set of relative density zero, at least
$$
                    \gg \frac{p}{\log p\,(\log\log p)^3}             \tag{2}
$$
distinct faithful exponents $1<r<p-1$ occur for which $\mathcal L_r$ is a unit in the bounded Iwasawa algebra. They give distinct linearly independent classes after scalar extension in the reduction modulo the connected prime $\pi\mid p$ of the $\mathcal O_K$-module spanned by $f_i(P_{\zeta_p^j})$ **in** $E_1(F^{\rm ab})/[\pi] E_1(F^{\rm ab})$. In particular the dimension over $\mathbf F_p$ of this image is at least (2).

## 1. A single sequence of small derivatives independent of the study prime

Write $a_n$ for the value at $P_0$ of the $n$th iterated weight-raising differential of $g_C$ with the CM splitting, in one fixed algebraic differential frame. Normalize the operator as $\theta_q$, so the fixed rescaling $e=270$ of [the norm computation](../notes/2026-12-11-the-ordinary-tangent-as-the-norm-logarithm-of-one-fixed-weight-two-form-at-its-marked-cm-point.md) would multiply it by $e^n$. The $a_n$ belong to one number field and
$$
             h(a_n)\ll(n+1)\log(n+2).                               \tag{3}
$$
Here and below finitely many bad primes of the old data can be excluded.

We give details of this height bound to include the dependence on the number of differentiations. Over an affine neighborhood of the fine point in characteristic zero take the variety of de Rham frames $(\omega_0,\eta_0)$ with $\omega_0$ generating the Hodge line and pairing one. Use the vector field specified by $\nabla\omega_0=\eta_0$, $\nabla\eta_0=0$ along it. Its base component is determined by the Kodaira–Spencer isomorphism, and its vertical components are then uniquely determined by the two equations, compatible with the fixed pairing. These are regular algebraic formulas near the chosen frame, after an affine shrinking. Evaluating its iterates on the weight-two function in the varying first frame gives the indicated differentials. Indeed along the integral curve the second line is horizontal, and derivative of the scalar in the first frame with connection projected along the second has no diagonal connection term, since $\nabla\omega_0=\eta_0$. The Kodaira–Spencer tangent pairs to one with $\omega_0^2$ in this normalization. The same argument applies after every weight increase by two. At a split ordinary CM point the chosen second line is the opposite CM eigenspace, the unit-root line. Thus this calculation agrees there with iterated ordinary differentiation. These are the same Gauss–Manin and CM normalizations used in (11) of the norm computation. A constant sign convention for the connection has no effect on (3) or the unit tests.

Take finitely many generators of this affine coordinate ring, including any required inverses. The vector field sends each to a fixed polynomial in the generators. Starting with a fixed polynomial for the weight-two function, each derivative increases the degree by at most a fixed constant. At every archimedean embedding its coefficient sum of absolute values grows at each step by at most a constant times the previous degree plus one, as seen by differentiating monomials. The coefficients and the coordinates of the fixed initial frame have a common fixed integer denominator. After $n$ steps the required denominator is at most a fixed integer to the power $O(n+1)$, since differentiation introduces one polynomial for one generator at a time, followed finally by evaluation in degree $O(n+1)$. This gives (3).

At every ordinary split prime in question the Igusa moment $\int z^n\,d\mu(z)$ is $a_n$ times a local unit, from the change of frame in weight $2+2n$. In fact the ordinary horizontal line together with the Igusa differential gives the multiplicative parameter calculation $\theta_q=t\,d/dt$ of [the two bounded measures](../notes/2026-12-11-the-entire-ordinary-quotient-on-the-serre-tate-disk-of-two-fixed-weight-two-forms-and-its-primitive-horizontal-cm-sums.md). This local identity uses ordinarity and the canonical lift. It requires no ray condition on the action of the prime on old labels. We may work over the completed maximal unramified ring. In particular for $r>1$,
$$
 \mathcal L_r(0)\equiv\int_{\mathbf Z_p} z^{r-1}\,d\mu(z)
                   \pmod p .                                        \tag{4}
$$
On units use $\omega(z)\equiv z\bmod p$, and on nonunits the power is zero modulo $p$.

There is a fixed positive integer $M$, divisible by the conductor of $F\cap\mathbf Q^{\rm ab}$ and by six, such that
$$
           a_n\ne0\quad\text{for all sufficiently large }n
                              \text{ divisible by }M.                \tag{5}
$$
For this step only, fix **one** auxiliary ordinary prime $p_0$ of [the sifted nonvanishing theorem](../notes/2026-12-11-simultaneous-nonvanishing-of-the-original-teichmuller-component-at-every-finite-wild-character-on-a-sifted-set-of-ordinary-primes.md) and take $M$ also divisible by $p_0-1$. The bounded transform $H_C$ at this one prime is nonzero by the shifted value at the trivial wild character. Hence it has only finitely many zeros in the open unit disk, by preparation over the complete unramified discrete valuation ring. Its values at the distinct arguments $(1+p_0)^d-1$ for positive integers $d$ are the depleted moments of orders $n=d(p_0-1)$. By the two-factor computation (11)–(12) of the norm calculation these values are scalar multiples of the *undepleted* derivatives $a_n$. Thus (5) follows. This use of one prime does not require the new bound on exceptions.

## 2. Finding a unit on the coefficient orbit

Suppose $1<r<p-1$, $r\equiv1\bmod M$, and $(r,p-1)=1$. If $a_{r-1}$ is a unit at all places over $p$, (4) proves that $\mathcal L_r$ is an integral unit as a power series. We claim this forces (1). The Abel–Gauss formula (4) of the shifted Abel comparison holds with $\eta=\omega^r(\chi\circ\ell)$ for $\mathcal L_r$, by the identical finite Fourier expansion of the primitive. The conductor is $N=p^{b+1}$ when $\chi$ has order $p^b$, including $b=0$. The quasi-canonical points are the actual $P_{\zeta_N^j}$. For every split $p$ outside the fixed exclusions they are algebraic CM points with fixed prime-to-$p$ marking, by the local order condition on the two components modulo $N$. Changing the Frobenius action on the old level does not affect the Fourier identity in their ordinary residue disk.

If (1) fails at some $\chi$, its zero Abel reading gives the algebraic tensor equality
$$
        \sum_{j\in(\mathbf Z/N)^\times}\sum_i
            f_i(P_{\zeta_N^j})\otimes
          c_i\,\omega(j)^{-1}\chi(\ell(j))^{-1}=0                    \tag{6}
$$
in the elliptic point space modulo torsion tensored over $K$ with $\overline{\mathbf Q}$. This is precisely the $p$-adic analytic subgroup theorem argument in (4) of the sifted theorem: choose an independent $K$-basis for the finite point span. Its elliptic logarithms are linearly independent over the algebraic numbers, since a proper algebraic subgroup containing a multiple of the tuple in an elliptic power would give a CM relation. The removed factor at $-1$ is common and nonzero.

On $\mu_{(p-1)p^b}$ choose the automorphism with exponent $r$ modulo $p-1$ and one modulo $p^b$. It fixes the intersection with $F$. Indeed that intersection is contained in $F\cap\mathbf Q^{\rm ab}\subset\mathbf Q(\mu_M)$, and the selected exponent is one modulo $\gcd(M,(p-1)p^b)$ for $p\nmid M$. Thus the automorphism extends fixing $F$. Apply it only to the second tensor factor of (6). The resulting equality gives $\mathcal L_r(\chi(1)-1)=0$, by applying the elliptic logarithm and the Abel–Gauss formula in the original embedding. This contradicts the unit constant term. This proves the claim for every $b$ with the **same** $r$.

Take $Y=C_M\log x$ with $C_M$ a sufficiently large fixed constant. In $[Y/2,Y]$ there are $\gg_M Y/\log Y$ primes $r\equiv1\bmod M$ by the prime number theorem in a fixed progression, and all satisfy (5) for $n=r-1$. At most $\log(2x)/\log(Y/2)$ of these can divide $p-1$ for any $p$ in our interval. By the choice of $C_M$, at least $c_M Y/\log Y$ candidates remain for each $p$. For each fixed $r$ the number of primes $p$ in the interval at which $a_{r-1}$ fails to be a unit somewhere above $p$ is
$$
                     O_F\left(\frac{Y\log Y}{\log x}\right).
$$
Indeed the sum of the logs of the norms of prime divisors of the numerator and denominator ideals, counted with their multiplicities, is bounded by $2[F:\mathbf Q]h(a_{r-1})$, by the product formula. The total number of bad pairs is $O_M(Y^2/\log x)$. A prime failing (1) accounts for $\gg_M Y/\log Y$ such pairs. Division gives the asserted $O(\log\log x)$ bound.

## 3. Many different unit components and their Kummer classes

Take instead $Y=x/(\log x\,(\log\log x)^2)$ and use **all** integers $r\equiv1\bmod M$ in $[Y/2,Y]$. At each $p$ the number prime to $p-1$ is at least
$$
      \frac{Y}{2M}\frac{\varphi(p-1)}{p-1}-O(2^{\omega_{\rm ar}(p-1)})
                        \gg_M Y/\log\log x ,
$$
by inclusion-exclusion at the primes not dividing $M$. Here $\omega_{\rm ar}$ counts distinct prime divisors. We used the elementary totient lower bound and $2^{\omega_{\rm ar}(p-1)}=x^{o(1)}$. By (3) and (5) the number of pairs failing the arithmetic unit condition is now $O(Y^2\log Y/\log x)=O(Y^2)$. Primes losing at least half of their surviving candidates number $O_M(Y\log\log x)=o(x/\log x)$. This proves (2) for the unit components, including the relative density assertion by dyadic summation.

We check the divisibility field for (2). At conductor $p$ let $L=F(P_{\zeta_p^j}:1\le j\le p-1)\subset F^{\rm ab}$, by CM reciprocity with prime-to-$p$ level. The extension $L/F$ at an ordinary place over $p$ has absolute ramification index $p-1$: over the completed maximal unramified extension the points lie in the field of $\zeta_p$ by their Serre–Tate parameters, and inertia acts by the full group on the distinct parameters.

For the connected prime $\pi$, division of a point of $E_1(L)$ by $[\pi]$ inside $E_1(F^{\rm ab})$ already implies such division over $L$. In fact $E_1[\pi]\subset E_1(F^{\rm ab})$ by CM. The group $\operatorname{Gal}(F^{\rm ab}/L)$ contains an element acting by a nonidentity scalar on $E_1[\pi]$. Use CM reciprocity with the idele equal to a common rational $p$-adic unit on the two components above $p$ and one elsewhere. It fixes the conductor-$p$ marked points because the common scalar is a unit of the local order and the level is prime to $p$. It fixes the maximal abelian-over-$K$ part of $F$ by unramifiedness at $p$, and thus extends fixing $F$ on the compositum with $K^{\rm ab}$. The action on the CM torsion is the scalar or its inverse according to reciprocity convention, and we may take the unit $-1$. The restriction to the compositum with $F$ lifts to $F^{\rm ab}$. Since the relative group is abelian, the resulting scalar kills its first cohomology with coefficients in $E_1[\pi]$ in the sense that scalar minus one annihilates cohomology. This difference is invertible. Descent now follows by applying this vanishing to the cocycle of a division point.

Every $f_i(P_{\zeta_p^j})$ reduces to zero at the chosen place. If an integral combination of these points is $[\pi]$-divisible over $L$, its division point also reduces to zero since the connected kernel has no nonzero geometric points on reduction. Its formal logarithm has valuation at least $1/(p-1)$, by integration of an integral differential and $n/(p-1)-v_p(n)\ge1/(p-1)$. Hence the logarithm of the original combination has valuation at least $1+1/(p-1)$. We conclude that logarithms modulo this last valuation define a linear test on the span of the indicated classes modulo $[\pi]$, also after extending the residue field to contain the reductions of the fixed coefficients. Lifts of scalar coefficients in the unramified ring are immaterial at this precision.

Take a surviving $r$ and the vector in this scalar extension obtained by reducing the following point tensor:
$$
             \sum_{j=1}^{p-1}\sum_i
                     f_i(P_{\zeta_p^j})\otimes c_i\omega(-j)^{-r}.
$$
The logarithm of this combination has exact valuation $r/(p-1)$, by the unit $\mathcal L_r(0)$ and the factor $\tau(\omega^r)/p$ in the Abel–Gauss identity. Indeed the expansion of the Gauss sum in $\zeta_p-1$ has first unit coefficient in degree $p-1-r$, since the reduction of $\sum_j j^r\binom jh$ vanishes for $h<p-1-r$ and is nonzero at equality. This proves that the reduced vector is nonzero. Under inertia acting on the point coordinate, extended linearly on the scalar coordinate, it has character $j\mapsto j^r$. Distinct surviving exponents in our interval give distinct eigencharacters, proving independence. The same lower bound holds for the dimension of the Kummer image over $F^{\rm ab}$, since it contains the torsion and the Kummer characters of independent classes are independent by the connecting homomorphism.

Finally the original exponent $r=1$ was reached through **characteristic-zero** coefficient conjugation. This conjugation does not preserve the chosen $p$-adic valuation. In particular the test $v_p\langle\log_J Z_{\omega,p},\omega_C\rangle=1+1/(p-1)$ on the strongly split ray is still a separate condition. No nonzero first derivative of the unshifted quotient follows solely from (1).
