# R1987 — Uniform overconvergence and the unprojected supersingular class of the entire original angular differential

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md)。以下保留全部证明正文。

# Uniform overconvergence and the unprojected supersingular class of the entire original angular differential

Use \(\mathbf D,\mathbf b,\mathbf P,\sigma,U,V,\theta\) of [the full angular primitive](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md). In particular \(D_c\) is the actual quaternion sum with the logarithm itself, without division by \(2\log_p(g_p)\). For **every sufficiently large inert prime** we prove the following.

* \(\mathbf D\) is overconvergent, and (9) of the linked proof holds without the real-quadratic splitting conditions on \(p\).
* \(\mathbf b,\mathbf P\) are integral on the closed ordinary locus in their respective weights. The reduction of \(U\mathbf P\) extends with at most simple poles at the supersingular points.
* For the [original weight-\(p+3\) pairing](../notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md), the entire unprojected functional on **all** holomorphic differentials is determined by its second Cartier image. In particular an infinite usual primary forces that entire functional to vanish, including its tests outside the Cartier kernel.

Throughout use a sufficiently fine fixed tame curve \(X\) with the chosen Tate cusp and connected geometric component. We may extend coefficients and use the conjugate curves and cusps when taking coefficient Frobenius. Let \(A\) be the Hasse invariant, \(\widetilde A=E_{p-1}\) its lift, and \(v(E)\) the valuation of \(\widetilde A\) in an integral Hodge frame truncated at one, with \(v_p(p)=1\). Write \(X(r)\) for \(v(E)\le r\), including the cusps. The norms on integral weights are in integral Hodge frames.

## Polynomial approximation with a common Hasse denominator

Set \(m=p^2-1,\ k_0=2(p+1)\). For \(s\ge1\) take the polynomial
\[
 B_s(X)=X^s\sum_{j=0}^{s-1}
       [Y^j]\big((1+Y)^{-s}\log(1+Y)\big)(X-1)^j .
\]
Thus \(B_1=0\), \(\deg B_s\le2s-1\), and \(B_s\) vanishes to order at least \(s\) at zero and agrees with \(\log X\) through degree \(s-1\) at one. The coefficients have valuations at least \(-\lfloor\log_p s\rfloor\). For \(B_{s+1}-B_s\) the same bound holds, since the largest denominator index used is \(s\), and the difference is divisible by \(X^s(X-1)^s\). Monic division preserves the bound.

For a polynomial \(B=\sum_{j\ge1}b_j X^j\) use the weight-two expression
\[
 \mathcal F_c(B)=\frac1m\sum_{j\ge1}
    \frac{b_j}{\widetilde A^{k_0j}}
     \sum_{Q=Q(\alpha,\beta)}
      w_c(Q)\big((\alpha\beta)^{mj}-(\bar\alpha\bar\beta)^{mj}\big)q^{NQ}.
                                                                    \tag{1}
\]
The inner sum is a tame holomorphic form of weight \(2+2mj\). The polynomial on the four-variable lattice is harmonic, since it is holomorphic in both coordinates minus an antiholomorphic polynomial. The transformation follows by the fixed coset Poisson formula, as in [the holomorphic theta calculation](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md). It vanishes at every cusp by positive harmonic degree. The full array and all original orientations remain in (1).

At the Tate cusp, for each term let \(x=\alpha\beta\) and
\[
              X_x=x^m\widetilde A(q)^{-k_0}.
\]
For a unit \(x\), \(X_x\in 1+p\mathcal O_{K,p}[[q]]\), by the residue field of degree two and the expansion of the Hasse lift. For a nonunit \(X_x\in p^m\mathcal O_{K,p}[[q]]\). Thus the difference of successive expressions in (1) has expansion of valuation at least \(s-\lfloor\log_p s\rfloor\). In the limit, for the units the two logarithms of the common Hasse factor cancel, leaving exactly \(\log_p(x/\bar x)\) after division by \(m\). For nonunits both contributions tend to zero. All estimates are uniform in the Fourier index. In particular no varying wild-level depletion has to be extended across the supersingular annuli.

Multiply the difference by \(\widetilde A^{k_0(2s+1)}\). It becomes a holomorphic form of one weight on the fixed tame curve. Its expansion gives the same integral divisibility globally by the expansion principle on the smooth connected model. At \(v(E)\le 1/(10(p+1))\) the successive difference before multiplication therefore has valuation at least
\[
                s-\lfloor\log_p s\rfloor-(2s+1)/5.                  \tag{2}
\]
For large \(p\) this is positive and tends to infinity with \(s\). The uniformly convergent telescoping series extends \(D_c\) to this entire affinoid with norm at most one. This proof uses no splitting behavior in any additional quadratic field. Applying the extension argument of the full angular primitive proves
\[
             [\mathbf D\,dq/q]=[\mathbf b\,dq/q]
\]
in proper cohomology for every indicated \(p\).

## One trace and the integral primitive

On \(X(1/12)\) quotienting by any noncanonical subgroup of order \(p\) changes \(v(E)\) to \(v(E)/p\) by [the Katz–Lubin theorem in Buzzard, Theorem 3.3(v)](https://www.ma.ic.ac.uk/~buzzard/maths/research/papers/wild6.pdf). This is within the range of (2). The normalized sum defining \(U\) has factor \(1/p\) and pulls the two Hodge factors back by an integral isogeny in each summand. At the Tate curve this is the average at \(\zeta_p^i q^{1/p}\), with the ordinary tame level convention. In particular the coefficients in integral frames of \(U\mathbf D\) have valuation at least \(-1\) throughout \(X(1/12)\). The same bound holds for \(U\) of any globally integral tame classical weight-two form.

Put \(\mathbf Z=U\mathbf P\), so that
\[
 \theta\mathbf Z=U(\mathbf D-\mathbf b)/p
                   =U\mathbf D/p+ V\sigma^{-1}\mathbf b .           \tag{3}
\]
The second equality uses the CM identity \(U\mathbf b=-pV\sigma^{-1}\mathbf b\). In particular the right hand side is overconvergent by the first expression. We recall that \(\mathbf P\) has zero constant term at the chosen cusp.

Here is the pole estimate used twice below. Suppose an ordinary analytic function \(Z\) with zero constant term has integral \(\theta Z\) on \(X(0)\), and its differential extends with valuation at least \(-2\) in integral differential frames at the supersingular ends of \(X(1/12)\). Then \(Z\) itself is integral on \(X(0)\), and its reduction has pole orders strictly less than \(p\) at the deleted points.

In fact take a local parameter \(t\) given by the expression of \(\widetilde A\) in an integral local frame, using its simple special-fiber zero. The local Kodaira–Spencer differential is a unit times \(dt\). For the coefficient \(a_{-j}\) of \(t^{-j}\) in the punctured expansion of \(Z\), the annular bound at \(v_p(t)=1/12\) gives
\[
                 v_p(a_{-j})\ge j/12-2-v_p(j),\qquad j\ge1 .          \tag{4}
\]
This follows by taking the coefficient of \(t^{-j-1}dt\), which is \(-j a_{-j}\). Use the same punctured expansion and outer Gauss completion as in the extension argument of the linked primitive. In particular all \(j\ge p\) give positive valuation for sufficiently large \(p\). If \(Z\) were nonintegral, scale it by a constant of positive valuation so its reduction is nonzero and integral. Such scaling is available over a finite coefficient field by the smooth ordinary model. The derivative of this reduction vanishes. It is a rational \(p\)-th power on the smooth special curve over a perfect field, so every pole order is a multiple of \(p\). By (4) it has no poles, and the zero constant at the cusp forces it to be zero. This contradiction proves the assertion, including the pole bound for the unscaled integral function.

For (3), first scale the whole vector by a scalar \(a\) of positive valuation if \(\mathbf b\) is nonintegral, making \(a\mathbf b\) integral with a nonzero reduction. Its classical integrality on the whole curve follows from its expansion. Then \(\theta(a\mathbf Z)\) is integral on \(X(0)\) since \(\mathbf D\) has expansion divisible by \(p\), and its differential has the bound \(-2\) by the first expression in (3). The pole estimate gives integral \(a\mathbf Z\). On reduction its derivative has expansion \(V\sigma^{-1}\overline{a\mathbf b}\) by the second expression in (3), which is nonzero and supported at multiples of \(p\). This is impossible for a derivative of an integral function on reduction. Consequently \(\mathbf b\) is integral. The same pole estimate now applies to \(\mathbf Z\) without scaling. Also \(\mathbf P\) is integral, since the coefficients with indices divisible by \(p\) are read by \(U\mathbf P\), and the others are integral by \(\theta\mathbf P=\mathbf D-\mathbf b\). This proof needs no prior assertion about the determinant of a CM lattice or a chosen \(p\)-adic regulator.

## Every holomorphic test

Use the notation \(\omega_c,\eta_c=\mathcal C\omega_c,\tau_c=\mathcal C\eta_c\) from the weight-\(p+3\) pairing, with \(\mathcal C\) Cartier, and regard \(\tau_c\) also as a weight-two cusp form. Recall that \(\eta_c\) has at most double poles at supersingular points and no other poles, and \(\tau_c\) is holomorphic. In the following formulas a bar on a vector of forms means reduction. On cusp expansions use the superscript \([i]\) to apply the \(p^i\)-power automorphism to coefficients, leaving exponents unchanged. When a curve with its cusp is conjugated, use the corresponding base change as well. In particular if the Tate marking of \(X\) is over a larger field, form \(\mathbf Z,\mathbf b\) initially at the Frobenius-conjugate marking when transporting by \([-1]\) to \(X\). All the prescribed expansions for \(\mathbf D,\mathbf b,\mathbf P\) have coefficients in \(K_p\) and are independent of this choice of realization, by their definitions and the normalized primitive. These changes of marking are available by the full tame level action.

At every positive index divisible by \(p\), the expansion of \(\omega_c\) equals that of \(D_c/p\) modulo \(p\), in differential convention. Indeed on units the harmonic term divided by its norm is \(\log_p(\alpha/\bar\alpha)/p\bmod p\), and likewise in the second slot. The operator \(\theta^{p-2}\) in the pairing supplies the inverse norm. When both coordinates are divisible by \(p\), including possible zero variables, both sides give zero. Inertness rules out exactly one nonunit. It follows that
\[
  \eta_c=(U\mathbf D/p)_c^{[-1]}\,dq/q\bmod p,\qquad
  \tau_c=(U^2\mathbf D/p)_c^{[-2]}\,dq/q\bmod p
\]
as expansions. Applying \(U\) to (3) gives \(U^2\mathbf D/p+\sigma^{-1}\mathbf b=p\theta U\mathbf Z\), zero on reduction. In particular the weight-two expansion of \(\tau_c\) is \(-(\sigma^{-1}\overline{\mathbf b})_c^{[-2]}\). Taking coefficient roots in (3) therefore gives the global rational differential identity
\[
             d(\overline Z_c^{[-1]})
                   =\eta_c-\frac{\tau_c^p}{A^2}.                   \tag{5}
\]
Here \(\tau_c^p/A^2\) uses weight \(2p-2(p-1)=2\), and has expansion \(V(\tau_c^{[1]})\) since \(A(q)=1\). A common cusp of width prime to \(p\) gives the same formulas with the Tate differential \(dq/q\). Equality of expansions proves (5) on the entire special curve.

The right side of (5) has poles of order at most two. By (4) the primitive on the left has poles of order less than \(p\), so all its poles are at most simple. This last restriction is needed. A rational primitive known only from the Cartier kernel can have additional poles of orders divisible by \(p\).

At a supersingular point use \(s=A\) in a local Hodge frame as parameter and let \(ds=A'\) times the Kodaira–Spencer frame at the point. If \(b_x\) is the double-pole coefficient of \(\eta_c\) in \(s^{-2}ds\), the earlier pairing computation gives
\(b_x^p=-(A'(x))^{p-3}M_c(x)\).
By (5) the simple-pole coefficient of \(\overline Z_c^{[-1]}\) is
\(-b_x+\tau_c(x)^p/A'(x)\).
Taking the residue sum of its product with **any** holomorphic differential \(\phi\) and then taking \(p\)-th powers proves
\[
 \boxed{\displaystyle
 \mathcal B_{p,c}(\phi)
      =\sum_{A(x)=0}\frac{M_c(x)\phi(x)^p}{A'(x)^3}
      =-\left(\sum_{A(x)=0}
                \frac{\tau_c(x)^p\phi(x)}{A'(x)^2}\right)^p .}       \tag{6}
\]
The first sum is \(-(\sum b_x\phi(x)/A'(x))^p\), fixing the sign. All original old weights and the actual divided harmonic numerator are retained.

For an infinite usual primary, (1) is zero as a full vector by the all-depth bounds of [the multiplicative primitive](../notes/2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md). Then (5) has \(\tau_c=0\), and (6) vanishes on the entire holomorphic space. Thus the unprojected class of simple principal parts in the original supersingular pairing is zero in \(H^1(X,\mathcal O_X)\) itself. Conversely vanishing on the whole space implies vanishing on the Cartier kernel and hence \(\tau_c=0\) by the original equivalence. This upgrade does not turn a zero first digit into vanishing at every precision. Infinitely many primes with a nonzero original coefficient remain to be proved.
