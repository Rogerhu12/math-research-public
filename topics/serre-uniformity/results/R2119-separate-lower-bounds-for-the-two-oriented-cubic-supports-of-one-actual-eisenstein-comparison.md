# Separate lower bounds for the two oriented cubic supports of one actual Eisenstein comparison

Let $E/\mathbf Q$ be non-CM, with discriminant squareclass $-3$. Suppose $P>1$ is a product of powers of distinct original nonsplit-normalizer primes $p>37$ with rotation field $M=\mathbf Q(\sqrt{-3})$, at attained levels. Require one actual comparison at the whole modulus with a rational $j=0$ curve. No matching at two is required. Write
$$
            J=1728-3u^2,\quad u=m/N,\quad(m,N)=1,\quad N>0,
            \qquad U=(u-24)/(u+24).
$$
Use simultaneous quadratic twist and rational coordinates to take
$$
 E:y^2=x^3+(J/16)x-uJ/96,\qquad A:y^2=x^3+C,\qquad E[P]\simeq A[P].
$$
Indeed the first model has invariant $J$, and $J\ne0,1728$. Put $T=\operatorname{sf}(N)$, the positive squarefree kernel. There is a unique $\sigma=\pm1$ with
$$
               [C/J]_2=[\sigma N(-3)^b]_2\qquad (b=0\text{ or }1),       \tag{1}
$$
where brackets mean rational squareclass. For $r=\pm1$ define
$$
 \Omega_r=C U^r,\qquad
 R_r=\prod_{q\ge5,\ 3\nmid v_q\Omega_r}q,\qquad
 R_*=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q .
$$

**Theorem.** The products satisfy $R_+R_-=R_*$, $(R_+,R_-)=1$ and $(R_*,N)=1$.

* If $N$ is a square and $\Omega_\sigma$ is not a rational cube, then
$$
                           R_\sigma\gg P^{4+c}                          \tag{2}
$$
for an absolute effective $c>0$. This includes integral $J$. The other support is absent from the estimate.
* If $N$ is not a square, for **each** $r$ with $\Omega_r$ not a rational cube one has effectively
$$
                          R_r T\gg_\epsilon P^{4-\epsilon}.              \tag{3}
$$
In particular when the two-division modules differ, both bounds hold and
$$
                          R_* T^2\gg_\epsilon P^{8-\epsilon}.            \tag{4}
$$

When $\Omega_r$ is a cube the two-division modules agree, but agreement alone does not make (2) or (3) vacuous for the other label. The results allow arbitrary $v_3(p+1)$. They concern the given simultaneous companion, without multiplying levels belonging to different comparisons.

## 1. The squareclass and the partition

We give the parity argument since (1) is needed even without a two-marking. The pole criterion gives $(6P,N)=1$, as in [the denominator calculation](R2119-the-denominator-determines-the-oriented-square-class-on-a-wild-eisenstein-comparison.md). The discriminant ratio on these models is $(J/(4C))^2$. At $q\ge5$ away from the coefficient primes and poles, finite geometric inertia has the same order for the two potentially good curves, since reduction modulo an attained $p$ is faithful on those inertia groups. By the formula $12/\gcd(12,v_q\Delta)$, the valuations of their discriminants, both even, agree modulo four. At a coefficient prime the same conclusion follows by comparing the orders of the two finite corrections in the own-inertia argument of [the strict support theorem](R2119-a-strict-fourth-power-positive-support-bound-or-the-same-eisenstein-companion-at-twice-the-original-level.md), §1: these are $12/\gcd(12,v_p\Delta_E)$ and $6/\gcd(6,v_p C)$, and the good orientations are distinguished on the common kernel.

At a pole $q$, the valuation of the minimal discriminant on the Tate model is $2v_qN$, increased by six for a ramified quadratic twist. The inertia on the attained module is scalar of order one or two according to that twist: the unipotent is killed since its order is a power of the coefficient prime and the residual normalizer has order prime to it, and the full comparison has finite inertia of order dividing six. On the companion the valuation is therefore zero or six modulo twelve respectively. The half-difference is $v_qN$ modulo two. At two, twisting both by $C$ makes the companion coefficient $C^4$, with good reduction over a tame cubic extension of the strict unramified base. The same is true for $E$ by the attained comparison and faithful finite inertia, so the discriminant valuations after twisting are both multiples of four. The difference did not change modulo twelve. This proves (1) since the parity at three can be absorbed by $(-3)^b$.

For the two-division characters use the roots
$$
 t^3=U,\quad D=-(u+24)t/4,\quad F=-(u-24)/(4t),\qquad
 e_i=D\omega^i+F\omega^{-i},\qquad f_i=-\sqrt[3]C\,\omega^i,
$$
where $\omega$ is a primitive cubic root of unity. Directly $DF=-J/48$, $D^3+F^3=uJ/96$ and $D^3-F^3=J/4$. Thus the two cubic characters over $M$ are given by $U,C$. Their ramified rational supports away from six coincide by the same inertia order comparison, including the coefficient primes, and are exactly $R_*$. At a pole both valuations vanish modulo three. Exactly one of the sum and difference of two nonzero valuations modulo three is nonzero. This proves the claimed partition. The character description also proves the assertion about agreeing modules, including the case of trivial characters on $G_M$.

## 2. A local test using four-torsion

We claim that for either sign $r$ and every prime $q$ satisfying
$$
  q\equiv1\bmod3,\quad q\nmid6R_r T,\qquad
   \left(\frac{-r\sigma T}{q}\right)=-1,\qquad 16q<P^2,                 \tag{5}
$$
one has $\Omega_r\in\mathbf Q_q^{\times3}$. Such a prime is not a coefficient prime. Nor can it be a pole: the scalar CM Frobenius argument in §3 of the strict support theorem at a split pole gives $4q\ge3P^2$ (the second integral coordinate of the degree-one CM Frobenius is nonzero and a multiple of $P$). Consequently both curves are potentially good. The traces on any common degree-one Frobenius lift coincide, since they are rational integers congruent modulo $P$ and bounded in absolute value by $2\sqrt q$. These assertions apply to a common totally ramified good field or by good-fiber descent as in that theorem.

Suppose first $v_qJ=0$. The displayed model of $E$ is good and $v_q C$ is divisible by six by inertia, so rescale the companion by a sixth power to make $C$ a unit. Write $a,b'$ for the shifts of the root indices under Frobenius, obtained from $t,\sqrt[3]C$. The trace parity implies either $a=b'=0$ or both are nonzero. In the first case the claim follows. Otherwise put $h=b'/a=\pm1$ and match $e_i$ with $f_{hi}$. Over $\mathbf F_{q^3}$ the three ratios
$$
                         \frac{e_i-e_{i+1}}{f_{hi}-f_{h(i+1)}}
$$
are conjugate. Their product is $-hJ/(4C)$ by the Vandermonde formula, since the numerator Vandermonde has the factor $D^3-F^3$ and the index permutation in the denominator has sign $h$.

This product must be a square in $\mathbf F_q$. Indeed if nonsquare, each ratio is nonsquare over the cubic field by the norm test. Quadratically twist the second reduced curve by a nonsquare in $\mathbf F_q$, multiplying all its roots by that nonsquare. Now corresponding root differences have identical squareclasses in the cubic field. Under the indicated matching of two-torsion, the cubes of the two Frobenius matrices therefore agree modulo four in compatible bases.

For detail, over the cubic field all two-torsion is rational. To halve $(x_i,0)$ with other roots $x_j,x_k$, choose square roots of $x_i-x_j,x_i-x_k$. The four sign choices give the four halves, by the usual halving formula with abscissa $x_i+\sqrt{x_i-x_j}\sqrt{x_i-x_k}$. Reversing both signs negates the half and changing one sign adds a two-point with the label determined solely by that sign. This follows by adding $(x_j,0)$, which sends $x$ to $x_j+(x_j-x_i)(x_j-x_k)/(x-x_j)$, with ordinate given by the chord. Thus matching squareclasses identifies the differences between the halves and their cubic-field Frobenius images in the marked two-torsion. Choose halves of two distinct marked points as the bases.

Write the two degree-one matrices as $(1+2X)F_0,F_0$ modulo four, $V=F_0\bmod2$. Equality of cubes gives $\sum_{i=0}^2V^iX V^{-i}=0$ modulo two. Multiplying by $V$ and taking traces gives $\operatorname{tr}(XV)=0$. Hence the degree-one traces agree modulo four, impossible since the twist negated an odd trace that was equal to the first one. This proves the square assertion. By (1) the square test is $(-h\sigma T/q)=1$ since $-3$ is square at $q$. Condition (5) excludes $h=r$, hence $b'=-ra$. This gives the claimed cube.

## 3. The cancelled contacts

Suppose now $l=v_qJ>0$, and write $l'=v_q C$, $J_0=J/q^l,\ C_0=C/q^{l'}$. Let $\epsilon_q=u/24\bmod q=\pm1$. Choose one sixth root of $q$ and a Frobenius lift fixing it. Rescaling the models by $q^{l/6},q^{l'/6}$ respectively gives good reductions
$$
              y^2=x^3-\epsilon_q J_0/4,\qquad y^2=x^3+C_0.
$$
The traces for these very models agree by (5). Two $j=0$ models of equal trace over this split prime have coefficients differing by a sixth power. Indeed a twist multiplies one ordinary CM eigenvalue by a sixth root of unity and the other by its inverse. Equal trace and determinant force equality of the unordered pairs, and exchanging the two is impossible since they generate different prime ideals. Thus the twist is trivial.

The square test on $-\epsilon_q J_0/(4C_0)$ gives $(-\epsilon_q\sigma T/q)=1$ by (1), hence $\epsilon_q=-r$. Moreover
$$
                U^{\epsilon_q}=-J/(3(u+24\epsilon_q)^2).
$$
Its unit part has residue $-J_0/6912$ with the same cube class as $C_0$, since $6912=4\cdot12^3$. Thus $\Omega_r$ has cube unit part. Its valuation is already divisible by three by $q\nmid R_r$. This proves the claim including all cancelled contacts, without deleting the other conductor.

## 4. Applying the two probes

If $T=1$ take $r=\sigma$. The quadratic test in (5) on primes split in $M$ says exactly $q\equiv7\bmod12$. For a noncube $\Omega_\sigma$ the [strict half-power probe](R2119-a-strict-half-power-probe-at-seven-modulo-twelve-for-any-rational-cubic-radical.md) therefore supplies $P^2\le16q\ll(20+R_\sigma)^{1/2-c'}$ with $c'>0$, proving (2).

If $T>1$, take the Kummer character of $\Omega_r$ over $M$ and the quadratic character of $-r\sigma T$ restricted to $M$. The latter is nontrivial since $T>1$ is prime to six. Their rational conductors away from six are $R_r$ and $T$, coprime, with full conductor at both split components and with nontrivial residue character over any inert divisor. The estimates of [the two moving supports comparison](R2119-a-fourth-power-bound-for-two-moving-supports-at-the-same-eisenstein-companion.md), §§2–3, now give a prime of simultaneous nontriviality outside $6R_r T$ of norm $\ll_e(20+R_r T)^{1/2+e}$ for arbitrary small $e>0$. It has degree one since the cubic character is trivial on inert rational ideals. This prime would violate the local claim if $16q<P^2$. Taking $e$ sufficiently small proves (3), and multiplying with half the desired loss for each sign proves (4).
