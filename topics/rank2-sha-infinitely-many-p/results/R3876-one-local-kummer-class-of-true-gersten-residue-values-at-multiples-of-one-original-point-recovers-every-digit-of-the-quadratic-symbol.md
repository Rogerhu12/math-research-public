# R3876 — One local Kummer class of true Gersten residue values at multiples of one original point recovers every digit of the quadratic symbol

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-local-kummer-class-of-true-gersten-residue-values-at-multiples-of-one-original-point-recovers-every-digit-of-the-quadratic-symbol.md)。以下保留全部证明正文。

# One local Kummer class of true Gersten residue values at multiples of one original point recovers every digit of the quadratic symbol

For $E:y^2=x^3+225$ take the actual norm-angle Gersten tensor $\mathcal U_{q,b}$ of the [genuine codimension-one residue formula](../notes/2026-12-14-genuine-gersten-residues-for-every-norm-angle-and-full-kummer-specializations-with-both-original-point-classes-fixed.md). At the identity both of its integral coordinates have value one and
$$
 f^{-1}\partial\log\mathcal U_{q,b}(0)
        =\sum_{x\in(\mathcal O/q)^\times} b(Nx)G_{225}(X_x),\quad f=90.
$$
Use the [norm-table calibrations](../notes/2026-12-14-one-transverse-cm-unit-graph-of-the-two-rank-zero-functions-gives-the-entire-original-prime-conductor-modular-symbol.md). We give an exact finite-precision reading of this differential by local Kummer classes of multiplicative values at true rational points. It works on all integral angle rows.

Take a sufficiently large split ordinary $p$, a good $q$ with $p^a\mid q-1$, and a fixed embedding at $\pi$. A completion $F$ containing the old and $q$ marks can be taken unramified over $\mathbf Q_p$, since the curve has good reduction and the marks have order prime to $p$. The chosen image of $\omega$ in $\mathbf Z_p$ defines the coefficient slot. Write $\mathcal U_{q,b}$ in the basis $(1,\omega)$ as $(u_0,u_1)$. Both are rational functions over the marking field with unit integral formal expansions at zero. Indeed each marked divisor is étale, has support away from zero, and the normalized old Miller functions are regular units at every translated argument in these expansions. Products with integer exponents preserve this property. Fix any non-torsion rational point $P$ on the original curve and set $D=[\#E(\mathbf F_p)]P$. Then $k=v_p(\lambda)\ge1$ is finite, where $\lambda=\log_E D$ with the fixed invariant differential. The points $[i]D$ are honest rational points for all $i$. Choose $J=2(a+k+1)$, set $L_J=\operatorname{lcm}(1,\dots,J)$, and $d=v_p(L_J)=\lfloor\log_p J\rfloor$. For $l=0,1$ form the actual algebraic numbers
$$
 W_l=\prod_{i=1}^J u_l([i]D)^{
          (-1)^{i-1}(L_J/i)\binom Ji}.
$$
All factors are defined, because $[i]D$ is non-torsion and the horizontal supports are torsion. Then
$$
            \partial\log u_l(0)
                \equiv \frac{\log_p W_l}{L_J\lambda}\pmod{p^a}.       \tag{1}
$$
In particular the single local Kummer class of $W_0W_1^w$ at exponent $p^{a+k+d-1}$ gives the designated reading, for any integer $w\equiv\omega\bmod p^{a+k+d}$. One divides the resulting logarithm by $f L_J\lambda$ and takes the indicated old and angular normalizations. The study-place expenditure beyond $a$ is $k-1+\lfloor\log_p J\rfloor$. The point, scalar weights and number of positions are common to all $q$ and all the rows at that precision.

Here are details of the estimates. For either coordinate $u(z)$ let $\tau$ translate the analytic formal argument by $D$. Define $A_j=(\tau-1)^j\log_p u(0)$ using additive finite differences. On the full formal disc the quotient $\tau u/u$ is $1+p^k$ times an integral series in the sense that its difference from one lies in $p^k\mathcal O_F[[t]]$. Indeed the formal group law differs from $t$ by a multiple of the parameter of $D$, which has valuation $k$. Its logarithm is in $p^k\mathcal O_F[[t]]$. Applying $\tau-1$ to any integral formal function again introduces a factor $p^k$. It follows that $v_p(A_j)\ge jk$, uniformly in the conductor and the angular coefficients.

The one-variable function $s\mapsto\log_p u([s]D)$ on $\mathbf Z_p$ is analytic locally and has derivative $\lambda\,\partial\log u(0)$ at $s=0$. Its Newton series is $\sum_{j\ge0}A_j\binom{s}{j}$, since this agrees at nonnegative integers by finite inversion and extends continuously. The derivatives may be taken termwise at zero: expand the integral integer-coefficient numerator of $\binom{s}{j}$ and divide by $j!$; its formal derivative on the unit disc has norm at most $|j!|_p^{-1}$. The bound $jk-v_p(j!)$ tends to infinity. Therefore
$$
             \lambda\,\partial\log u(0)
                     =\sum_{j\ge1}(-1)^{j-1} A_j/j.                   \tag{2}
$$
For $j>J$ one has $jk-v_p(j)\ge a+k$, for example from $v_p(j)\le j/2$ and $k\ge1$. In the partial sum the coefficient of $\log_p u([i]D)$ for $i\ge1$ is $(-1)^{i-1}\binom Ji/i$, since $\sum_{j=i}^J\binom ji/j=\binom Ji/i$. The constant $u(0)=1$ contributes zero. This proves (1), even if a particular derivative vanishes. Over the unramified $F$, $\log_p$ sends $1+p\mathcal O_F$ isomorphically to $p\mathcal O_F$ and vanishes on residue roots of unity. The effect on logs of ambiguity by a $p^{a+k+d-1}$th power of a unit is thus in $p^{a+k+d}\mathcal O_F$. All $W_l$ are local units of principal reduction. This proves the Kummer reading claim without adjoining any ramified $p$-power roots of unity. Universal angular translations and calibrations can first be made row by row; on the true $I^2/I^3$ they act by their unit augmentations. For the native row one may read the ordinary integral binomial coefficient before these unit calibrations.

On a unit-wedge identity-Frobenius branch the [fixed semiabelian determinant theorem](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md) identifies the valuations up to depth $a$ with the original usual-primary length. In particular a nonzero reading of (1) at some $a$ gives finiteness at that study prime. The geometric Hilbert specialization theorem for the global Kummer classes of the same residue functions allows independence over arbitrary prescribed finite fields. It does not force the local logarithm in (1) to be nonzero. The local test is carried by the same multiples of the fixed rational point throughout, without changing the study-place ordinary height pairing.
