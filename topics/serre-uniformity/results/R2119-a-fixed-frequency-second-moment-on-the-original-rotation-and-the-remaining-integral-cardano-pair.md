# A fixed-frequency second moment on the original rotation and the remaining integral Cardano pair

**Proved.** Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM $E/\mathbf Q$, $J=j(E)$, $K$ its Cartan field, $D$ its projective division field, and $n=p+1$. Put $\epsilon=\pm1$ according as $p\equiv\pm1\bmod6$. Let $Y_U$ be the genuine eta-normalized $p$-neighbors on $B:y^2=x^3-1728\Delta^\epsilon$, one for each line $U\subset E[p]$. The cyclic group $C=\operatorname{Gal}(D/K)$ of order $n$ acts regularly on the lines. Write $H_\infty=\log^+|J|$.

There is an absolute effective $A$ with the following property. For each $\delta>0$, if $p$ is sufficiently large in terms of $\delta$ and $H_\infty>A p\log(2p)$, then **every order $v\mid n$ with $v>p^{1/2+\delta}$ occurs** in the rational span of the original $Y_U$ modulo torsion. If $K=M=\mathbf Q(\sqrt{-3})$, each individual coefficient orbit over $M$ of that order occurs in the $M$-span of these same points, with its specified complex multiplication action. In particular the rational orbit rank is at least $p-O_\delta(p^{1/2+\delta})$ after adjusting the implicit constant. For integral $J$ and $h_K=1$ all these conclusions hold for large $p$ without a height hypothesis.

Under the hypotheses of [the faithful cubic orientation theorem](R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md), let $U_r$ be its true conductor product for a passing cubic label $r$, so that $e_{3,r}$ is even or $Z_r=+1$. For $J\in\mathbf Z$, and for each $\eta>0$, one has
$$
                         p\ll_\eta(1+U_r)^{1+\eta}.                 \tag{1}
$$
For rational $J$ satisfying that theorem's pole assumptions the same bound holds whenever $H_\infty>A p\log(2p)$. There is no restriction on $\omega(p+1)$ or on the opposite conductor. In the two actual ring-class comparisons of [the primitive central-value theorem](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md), the identical conclusion holds with their true prime-to-$p$ conductor scale $C_{\rm an}$ in place of $U_r$ for a positive-sign family, under this same archimedean condition.

In particular let $J$ be integral and suppose its actual Cartan and two-division sign fields both equal $M$. Use the oriented physical cubic class $b$ of the original doubled comparison, $J=27UV,\ U+V=16$. For either order of $U,V$, at every sufficiently large actual $p$,
$$
 \operatorname{rank} A_{b/U}(\mathbf Q)=0
 \quad\Longleftrightarrow\quad ([V],[b/U])=([2],[9]),
 \qquad A_t:y^2=x^3+t^2 .                                         \tag{2}
$$
The classes are modulo rational cubes. The surviving necessary support and the $p^4/4$ split prime factor of its actual $s^2+s+1$ remain those of [the signed Frobenius theorem](R2119-signed-frobenius-on-the-three-cardano-pairs-and-an-unavoidable-large-split-contact.md). Equation (2) applies to actual points and makes no existence assertion.

## 1. The fixed-frequency sum of squares

Choose an origin for the $C$-torsor of lines in $\mathbf P^1(\mathbf F_p)$. Choose any affine projective coordinate $x$ and let $f_b(x)=e^{2\pi i b x/p}$ for finite $x$, $f_b(\infty)=0$, $b\ne0\bmod p$. For an order-$v$ character $h$ of $C$, view $h$ also as a function on this torsor and put
$$
                    S_{b,j}=\sum_{x\in\mathbf P^1(\mathbf F_p)}
                                     h(x)^j f_b(x).
$$
Let $\mathcal O$ be either all $j\in(\mathbf Z/v)^\times$, or, if $3\mid v$, those $j$ in one specified nonzero residue class modulo three. These are precisely the needed rational and CM coefficient orbits. Uniformly in $v,b,\mathcal O$,
$$
 \left|\sum_{j\in\mathcal O}|S_{b,j}|^2-p|\mathcal O|\right|
                        \le 2\sqrt p\, n\,2^{\omega(v)}.             \tag{3}
$$
Indeed write $R_b(t)=\sum_x f_b(tx)\overline{f_b(x)}$ for $t\in C$. Then $R_b(1)=p$. Each $t\ne1$ has no rational fixed point, in particular it moves infinity. Write its affine fractional transformation $g(x)=(a x+b_0)/(c x+d)$, $c\ne0,\ ad-b_0c\ne0$. The correlation runs over $p-1$ values $u=x+d/c\ne0$; up to a constant unit phase its summand is
$$
 e_p\!\left(-b u-\frac{b(ad-b_0c)}{c^2u}\right).
$$
Both coefficients are nonzero, so the classical Kloosterman bound gives $|R_b(t)|\le2\sqrt p$. See [A. Weil, *On some exponential sums*, Proc. Nat. Acad. Sci. USA 34 (1948), 204–207](https://doi.org/10.1073/pnas.34.5.204).

For a Möbius divisor $d_0\mid\operatorname{rad}(v)$, first sum over $d_0\mid j$. In the unrestricted case this is one subgroup of size $v/d_0$ in the exponent group. The coefficient $\sum_j h(t)^j$ vanishes off its annihilator of size $nd_0/v$ in $C$, and has absolute value $v/d_0$ on that annihilator. In the restricted case omit $3\mid d_0$, since no exponent of the requested residue is divisible by three. The simultaneous congruences are one coset of size $v/(3d_0)$, with annihilator of size $3nd_0/v$ and the same constant absolute value $v/(3d_0)$ there. Since $|S_{b,j}|^2=\sum_t h(t)^j R_b(t)$, the diagonal contributes exactly $p$ times the coset cardinality and the total error is at most $2n\sqrt p$ in either case. Sum with the Möbius coefficients to get (3). No independence or pointwise estimate for individual $S_{b,j}$ is used.

For every fixed $\delta>0$, all $v>p^{1/2+\delta}$ dividing $n$ satisfy $2n\sqrt p\,2^{\omega(v)}<p|\mathcal O|/2$ for sufficiently large $p$. For completeness $2^{\omega(v)}\ll_\alpha v^\alpha$ by bounding $2\le\ell^\alpha$ for every sufficiently large prime $\ell$; also $\varphi(v)\ge v/2^{\omega(v)}$ by its product formula and $|\mathcal O|\ge\varphi(v)/2$. Choose $\alpha<\delta/3$. Thus some $j$ in each specified orbit has $|S_{b,j}|\ge\sqrt{p/2}$ at **each** fixed nonzero frequency.

## 2. The true complex cusp

The original eta section, the uniform bound $T$ for the order of any individual torsion point of $B(D)$, and the absolute complex disk are given in [the full-rotation theorem, §§1–3](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md). We recall how the quantifiers on $b$ and $j$ enter. Take an order $v\mid n$ and one omitted coefficient orbit. For rational coefficients use the full Ramanujan sum over that orbit. If $K=M$ use $d(i)=\operatorname{Tr}_{M(\zeta_v)/M}(\zeta_v^{j_0i})$, where $j_0$ selects the omitted orbit in the chosen CM type. In both cases $|d(i)|\le\varphi(v)$; the group-law sums $\sum_U[d(i(U)-s)]Y_U$, over all translates $s$, are torsion by orthogonality, where $h(U)=\zeta_v^{i(U)}$ and the sign convention may invert all exponents. In the CM case $\mathcal O_M$ acts over $D$, so these are genuine points there.

Transfer to the fixed complex curve and choose $z^{6p}=q_\infty$, with $-\log|q_\infty|=H_\infty+O(1)$ in the cusp. The affine logarithms are $L(e_p(x/6)z)$ with a common sixth-root phase; the omitted line is of size $O(|z|^{p^2})$. On a fixed disk $L(t)=c_1t+O(|t|^7)$, $|c_1|=1$. For $H_\infty>A p\log(2p)$ the sums of these chosen small logs with coefficients $d$ have magnitude below the shortest nonzero period divided by $T$: their coefficient cost is at most $(p+1)\varphi(v)$, uniformly for all $v$. Multiplying by the relevant torsion order places each sum in the lattice and proves it zero. Fourier inversion in $s$ then gives zero log sum for every exponent in that single coefficient orbit. CM endomorphisms act on a selected tangent embedding by the corresponding complex coefficients. This is the partial-trace calculation in [the primitive central-value theorem, §4](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md).

Extracting the common linear term now gives
$$
              |S_{b,j}|\ll p |z|^6\ll p\exp(-H_\infty/p)
                        \qquad(j\in\mathcal O)
$$
for one and the same nonzero $b$. Indeed multiplication by a Cartan element transports the omitted line with one scalar character value, and the remaining affine change is $x\mapsto ux+w$, $u\ne0$. The resulting common nonzero frequency is independent of $j$; all constant phase factors have absolute value one. Enlarging $A$ makes this inequality incompatible with (3) in the claimed range. Each nontrivial rational orbit that occurs contributes its full dimension $\varphi(v)$. The omitted dimensions are at most $\tau(n)p^{1/2+\delta/2}=O_\delta(p^{1/2+\delta})$, by first applying the result with $\delta/2$ and the elementary divisor bound $\tau(n)\ll_\beta n^\beta$. For integral $J$ and class-number-one $K$, [R2061, Part A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) gives $p^2\ll1+h(J)=1+H_\infty$. This supplies the required physical cusp for all large $p$.

## 3. A positive label and the two excluded Cardano pairs

In each of the faithful or ring-class comparisons, [the primitive central-value theorem, opening theorem and §4](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) gives a missing specified CM coefficient orbit whenever its sign is positive and $p>c_\eta(1+C_{\rm an})^{1+\eta}$. In the faithful comparisons the orders are $n,n/2$; the ring-class trace and odd quadratic transport in §4 preserve the indicated characters, of order at least $n/12$: the trace quotients have degrees $n/3,n/6$, and multiplying a character by a quadratic character can lower its order by at most a factor of two. All exceed $p^{1/2+\delta}$ for fixed $0<\delta<1/2$ and large $p$. Section 2 contradicts the missing orbit. For a passing faithful label some parity has positive sign, and $C_{\rm an}\asymp U_r$, proving (1).

Use [the three-pair theorem](R2119-three-fixed-pairs-for-a-rank-zero-cardano-side-of-the-original-integral-invariant.md). If $A_c$ has rank zero with $c=b/U$, then $3\mid v_pJ$, $V=v y^3$, and $(v,c)$ is one of $(2,9),(4,2),(12,18)$. At each $q\ge5,\ q\ne p$ with $3\nmid v_qJ$ we have $v_qb=v_qJ\bmod3$. To apply (1) keep the same faithful cubic choice everywhere. On the true projective rotation fix the $3$-primary character $\rho=\Gamma\kappa_b$ of the three-pair theorem, where $\Gamma$ is obtained from $A_1$ and $\kappa_t$ is its rational Kummer character. Choose the faithful full rotation character whose $3$-primary part is $\rho$, and choose the **even** exponents prime to $n/2$ after division by two with $j=-1\bmod3$. Such exponents exist for all $6\mid n$. On each order-three inertia element the contribution is $\rho^{-1}$; any order-two contribution is killed. The marked target is $A_{b_0}$ with $b_0=24/s$, $\Delta=-3s^2$; the equality $b_0J=-8(c_4/s)^3$ gives $\phi_B=\psi_1\kappa_J$ for the fixed CM embedding. Hence at $q\ge5,\ q\ne p$ the character on units is unramified: $\psi_1,\Gamma$ are unramified there and $\kappa_{J/b}=\kappa_{V/c}$ has zero valuation. Thus the original product $U_r=1$.

At two the $3$-part of $\Gamma$ is $\kappa_4^{-1}$; at three it is trivial, as proved at the actual marks in the three-pair theorem. The resulting dyadic cubic parameter of $\phi_B\gamma^j$ is $x_2=c/(4v)$. Its 2-adic valuation is a multiple of three for all three rows; every rational 2-adic unit is a cube. Even parity kills the possible additional quadratic part. The local square coefficient thus has $W_2=-1$. At three the cubic parameter is $x_3=c/v$, and the residual unramified sign in the faithful orientation formula (5) is trivial for this even $j$. For $(4,2)$, $c/v=1/2$ has cubic class $4$, whose square is $16\equiv7\bmod9$; for $(12,18)$, $c/v=3/2$ has class $12$, whose square has valuation two and unit $1\bmod3$. In both cases $W_3=-1$ by [Várilly-Alvarado, Lemma 4.1, pp. 668–669](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11). Consequently the full sign (6) in the faithful orientation theorem is $W_2W_3=+1$. Bound (1) with $U_r=1$ excludes both pairs for all sufficiently large original $p$. In contrast for $(2,9)$, $c/v=9/2$ has class $36$; its square has valuation four and unit $1\bmod3$, so the sign of this even family is negative. Finally $A_9$ has rank zero by the three-isogeny and Selmer's theorem given in [the signed Frobenius theorem](R2119-signed-frobenius-on-the-three-cardano-pairs-and-an-unavoidable-large-split-contact.md). This proves (2).
