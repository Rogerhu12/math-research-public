# R2969 — A single integral opposite-ray congruence for every digit of the ordinary derivative using only the fixed cusp form

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-integral-opposite-ray-congruence-for-every-digit-of-the-ordinary-derivative-using-only-the-fixed-cusp-form.md)。以下保留全部证明正文。

# A single integral opposite-ray congruence for every digit of the ordinary derivative using only the fixed cusp form

Use $A=E_{225}$, the split strong ray $p=\pi\bar\pi$ with $\pi$ connected, and the actual sums $B_a(x)$ of [the fixed cusp form on strictly descending isogenies](../notes/2026-12-13-a-single-tame-sum-of-integral-values-of-one-fixed-cusp-form-on-strictly-descending-cm-isogenies-suffices-at-conductor-p-cubed.md), with the same algebraic differential and fixed denominator clearing. Use the fixed number field $J$ and the global wild slope action of [the descent calculation](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md). Enlarge $J$ once to be normal and to carry all the old data. Take $\gamma=1+p$, $n_a=p^{a-1}$ and $\sigma:x\mapsto\gamma x$. All $p$ below are sufficiently large. We give a finite test using **only the cusp row**, with no division by another form value or its resolvents.

At $a\ge2$ put
$$
 \begin{split}
 P_a(x)&=B_a(x)-p^{-1}\operatorname{Tr}_{J_a/J_{a-1}} B_a(x),\\
 V_a(x)&=\frac1{n_a}\sum_{i=0}^{n_a-1}i\,\sigma^i P_a(x),\\
 S_a(y)&=\sum_{t\in\mu_{p-1}}\zeta_{p^a}^{t y},\\
 D_a&=\sum_{i=0}^{n_a-1}\sigma^i V_a(x)\ S_a(\gamma^i y_a).
 \end{split}                                                             \tag{1}
$$
The trace is included back into $J_a$. Use $J_1=J$ and compatible primitive roots as in the Tate calculation of [the primitive component](../notes/2026-12-13-one-projective-number-from-two-fixed-algebraic-weight-one-forms-has-the-exact-original-primary-degree-as-its-ramification-order.md). Take for $y_a$ the slope of that primitive component in the chosen expansion convention: explicitly it is the unit in the additive phase $\zeta_{p^a}^{nt y_a}$ at old-width Fourier index $n$ and translate $t x$. Thus with the width multiplier and the original translation labels it is $x$. The tame part is immaterial. This choice needs no division by a Fourier or CM value. Use the same ordinary frame throughout.

Both $P_a,V_a$ are algebraic integers. The element $D_a$ belongs to the single **opposite** wild ray of degree $n_a$ over $J$, namely the field cut out by the principal-unit part of the $\bar\pi$-component of the CM Tate action modulo $p^a$. For every $b\ge2$ the following element of that opposite field is an algebraic integer:
$$
                  Z_b=-\frac{1}{p\,\bar\pi^{\lfloor b/2\rfloor-1}}
                                  \sum_{a=2}^b \bar\pi^{\,b-a}D_a .       \tag{2}
$$
There are constants independent of $p,b$ with
$$
                 \max_\iota |\iota Z_b|
                         \ll p^{2b-1-(\lfloor b/2\rfloor-1)/2}.           \tag{3}
$$
At the marked study place one has, with truncation at $b-1$,
$$
             \nu_{b-1}(Z_b)=\nu_{b-1}\big(Q_0'(0)\big),                    \tag{4}
$$
where $Q_0$ is the true ordinary ratio of [the orbit-lattice theorem](../notes/2026-12-13-the-whole-original-ordinary-derivative-in-the-integral-orbit-lattice-of-a-second-fixed-classical-weight-one-form.md). Consequently the entire usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite if and only if at some depth $b$ this one integer is not divisible by $p^{b-1}$ at the marked place. Formula (4) reads all digits in the sense of testing divisibility at every depth; the proof gives the actual scalar congruence up to an explicit unit. Each $D_a$ uses just the top primitive component of the corresponding cusp row. Despite its denominators, (1) does not introduce external primes in (2).

## Integral first primitives

The primitive projection in (1) is precisely the top shell. It may also be formed integrally: the imprimitive multiplier on descending sums at gap $k$ is $(k+1)$ times the common slope translation $u_1^k$ relative to that shell at its native level, since the differential powers cancel. Thus $P_a(x)=B_a(x)-2 B_{a-1}(xu_1)+B_{a-2}(xu_1^2)$ with absent terms zero. This uses the vanishing trivial average and the imprimitive formula in the fixed cusp calculation.

At the marked place, over a completed unramified base, write $M(T)=\mathcal M_{F_B}(T)$ for the integral cusp measure in the common Igusa frame. Its augmentation is zero since the depletion of the old form at the fixed source is zero. Put $f(T)=M(T)/T$. By the primitive calculation
$$
       P_a(x)=\kappa\bar\pi^a M(\sigma-1) S_a(y_a),\qquad
       V_a(x)=\kappa\bar\pi^a f(\sigma-1) S_a(y_a),                        \tag{5}
$$
where $\kappa$ is the common unit converting the frame and including the fixed denominator. In fact $\sigma-1$ times the second line of (1) is $P_a$, since the norm kills the primitive component. On that component $\sigma-1$ is invertible over the fraction field. This proves (5), including integrality.

For clarity the same integrality holds at **all** places above $p$. Repeat the primitive Fourier calculation at each embedding, using its connected CM component, the corresponding ordinary frame and possibly the inverse slope action. The conjugate old form has zero empty value on the conjugate source. The spherical polynomial at $p$ is still $(X-1)^2$, and the two generators of norm $p$ on the strong ray fix the old markings. Thus all the canonical $V$-pullbacks of the empty value are zero. The conjugate integral measure on units again has zero augmentation (apply $1-VU$ to the old form). The argument of (5) gives an integral primitive for $\sigma-1$ also when the local slope convention is inverted, since $\sigma^{-1}-1=-\sigma^{-1}(\sigma-1)$. More explicitly, locally $V_a$ is an integral linear combination over the unramified integers of the $S_a(w)$, with $\sigma$ translating $w$ by $\gamma$ at places over $\pi$ and by $\gamma^{-1}$ at places over $\bar\pi$ on the slope side relative to the cyclotomic action. This orientation follows also from the ratio of the two Tate characters on inertia. Away from $p$ the denominators in (1) are units.

## Descent and the two denominators over the study prime

Write $s_1,s_2$ for the Tate actions on the component connected at the marked embedding and the other component, respectively. The two principal-unit translations on the factors in $D_a$ are $s_1/s_2$ and $s_1s_2$, the latter by the Weil pairing. This convention for the first is fixed by (5) with the chosen additive phase. Simultaneous translation cancels in the sum. The remaining translation is therefore by the square of the principal-unit part of $s_2$, proving the claimed descent. The degree of the ambient ray is $p^{a-1}$ by inertia above $\bar\pi$. In particular it is unramified at the marked place.

At every place over $\pi$, the local expressions just obtained reduce the divisibility of $D_a$ to that of
$$
 \sum_{i\bmod n_a} S_a(\gamma^i w) S_a(\gamma^i y)
           = \sum_{t\in\mu_{p-1}}\sum_{v\bmod p^a}^{*}
                                      \zeta_{p^a}^{v(w+t y)} .
$$
Each inner Ramanujan sum is divisible by $p^{a-1}$. At places over $\bar\pi$ the two translations are opposite. The building blocks there are instead
$$
 \sum_{i\bmod n_a} S_a(\gamma^{-i} w)S_a(\gamma^i y)
       =\sum_{t\in\mu_{p-1}}\sum_{v\bmod p^a}^{*}
                              \zeta_{p^a}^{v y+t w/v}.
$$
They are divisible by $p^{\lfloor a/2\rfloor}$. Indeed group the units by their reduction modulo $p^{\lceil a/2\rceil}$. On each fiber the phase is affine in the remaining digit block modulo $p^a$, since twice the indicated exponent is at least $a$. The sum vanishes or has the claimed factor. In (2) every term thus has at least $b-a+\lfloor a/2\rfloor\ge\lfloor b/2\rfloor$ factors of $\bar\pi$ and at least one of $\pi$. This proves global integrality.

## The scalar congruence

At the chosen embedding the preceding Ramanujan sum for $w=\gamma^j y$ is exactly
$$
 p^a{\bf1}_{n_a\mid j}-p^{a-1}{\bf1}_{n_{a-1}\mid j}
                    =p\sum_{\xi\ {\rm primitive\ of\ order}\ n_a}\xi^j .
$$
Only the tame sign $-1$ can contribute since $a\ge2$. By (5), first for polynomials and then by continuity,
$$
         D_a=p\kappa\bar\pi^a \sum_{\xi\ {\rm primitive\ of\ order}\ n_a}
                                                         f(\xi-1).
$$
The sum over all roots of order dividing $n_b$, **including one**, lies in $n_b O$ over the completed unramified base: it is $n_b$ times the identity coefficient of the integral group-ring specialization of $f$. The disjoint primitive sums thus telescope in (2) to
$$
             Z_b\equiv \kappa \bar\pi^{b-\lfloor b/2\rfloor+1}
                                 M'(0)\pmod {p^{b-1}} .                    \tag{6}
$$
Now $M'(0)=\mathcal M_{F_C}(0)Q_0'(0)$ with a unit multiplier by the orbit-lattice theorem. This proves (4) and the stated finiteness criterion.

## Complex size

At any archimedean embedding the vector of $P_a$ on the orbit has maximum norm $O(p^{1+a/2})$ by the cusp estimate, since the primitive projection subtracts an average. Use unnormalized Fourier transforms on the orbit of order $n_a$. The transform of $S_a$ at primitive characters has absolute value $p^{a/2}$ by the primitive Gauss sum, and it vanishes at all other characters. On the primitive spectrum the transform of $V_a$ is that of $P_a$ divided by the difference of the corresponding root of unity from one. Since
$$
            \sum_{\xi^{n_a}=1,\ \xi\ne1}|\xi-1|^{-2}\ll n_a^2,
$$
Parseval and Cauchy–Schwarz give
$$
      |\iota D_a|\ll n_a^{-1}p^{a/2}
                        (n_a p^{1+a/2})n_a=p^{2a}.
$$
Conjugating the roots or changing the initial orbit mark does not alter the estimates. Summing the geometric majorant after the shifts by $\bar\pi^{b-a}$ gives (3). In particular at depth two the integer has all conjugates $O(p^3)$. The bound does not yet force (6) to survive at some depth for infinitely many different study primes.
