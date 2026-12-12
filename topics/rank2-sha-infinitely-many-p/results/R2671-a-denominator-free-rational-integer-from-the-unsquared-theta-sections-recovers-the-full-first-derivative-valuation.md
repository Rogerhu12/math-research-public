# R2671 — A denominator-free rational integer from the unsquared theta sections recovers the full first-derivative valuation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-denominator-free-rational-integer-from-the-unsquared-theta-sections-recovers-the-full-first-derivative-valuation.md)。以下保留全部证明正文。

# A denominator-free rational integer from the unsquared theta sections recovers the full first-derivative valuation

Use $E_1:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, and the actual real degree-$90$ sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ on $E_1$, in the same reduced Néron frame. The target is the rank-two $A:y^2=x^3+225$. Take a sufficiently large ordinary $p=\pi\bar\pi$, marked at $(\pi)$. Write $U_C,U_V$ for the trivial-tame multiplicative measures of the two sections with one common Igusa marking. Their masses satisfy $U_C(0)=0$ and $U_V(0)\in\mathbf Z_p^{\mathrm{nr},\times}$ in the completed unramified coefficient ring. Write $t_p=v_p(U_C'(0))$, including infinity.

Let $n\ge1$, $h=n+1$, and $Q$ be any generator of the actual opposite line $E_1[\bar\pi^h]$. Let $S_{\bar\pi}(P)$ for $S=C,V$ denote its algebraic sigma value in the opposite connected frame as in [the exact cylinder formula, (2)–(5)](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Fix one positive rational integer $J_0$ making both sets of these values integral at all finite places, uniformly in the study prime, depth and point. Its existence is recalled below. For $a\in(\mathbf Z/p^h)^\times$ let $\ell_n(a)\in\mathbf Z/p^n$ be its pure wild exponent modulo the Teichmüller units in a compatible generator. In each exponent of a sum use the integer representative $0,\ldots,p^n-1$.

Form one integral group-ring element, using the same $Q$ in both physical rows,
$$
 B_{p,n}(T)=J_0^2
 \sum_{a,b\in(\mathbf Z/p^h)^\times}
  C_{\bar\pi}([a]Q)V_{\bar\pi}([b]Q)
      (1+T)^{\ell_n(a/b)}
       \quad\bmod (1+T)^{p^n}-1 .
                                                                    \tag{1}
$$
It belongs to $\mathcal O_K[G_n]$ for $G_n$ cyclic of order $p^n$, and is independent of $Q$. Its mass is exactly zero. The coefficient of $T$ in the chosen representative is the algebraic integer
$$
 m_{p,n}=J_0^2\sum_{a,b}\ell_n(a/b)\,
                  C_{\bar\pi}([a]Q)V_{\bar\pi}([b]Q)\in\mathcal O_K .
$$
Let $\gamma_p$ be the unit Frobenius root of the fixed curve $E_1$ at the marked place; then $\gamma_p\in\mathcal O_K$, $v_p(\gamma_p)=0$ and $v_p(\bar\gamma_p)=1$. The ordinary rational integer
$$
             L_{p,n}=\operatorname{Tr}_{K/\mathbf Q}
                          (\gamma_p^{\,n}m_{p,n})\in\mathbf Z
$$
satisfies the exact valuation identity
$$
                   \min\{n,v_p(L_{p,n})\}=\min\{n,t_p\}.            \tag{2}
$$
The signed integer detects the first derivative itself, with one unit of study precision per depth even when the derivative is a nonunit. In particular the usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite exactly when $p^n\nmid L_{p,n}$ for some $n$ by the [ordinary derivative comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md).

## The common opposite ray and descent

Both physical rows are defined over $\mathbf Q$ in the rational degree-$90$ basis. For the reference this is the descent in [the projective jet calculation, last section](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md); the target has the fixed rational six-sigma expression in this same basis. On the opposite line the value of the sigma frame at each nonzero $P$ belongs to $K(P)$. The division-function construction in the exact cylinder formula gives one expression equivariant over $K$ on that line. It follows that $S_{\bar\pi}(P)$ has the same equivariance for each row. Integrality with a fixed $J_0$ follows from the model-norm argument in that formula: the sections are holomorphic integral sections outside fixed primes, and after potential good reduction at the remaining fixed primes both their vertical denominators and the change of rigidification of the degree-$90$ line are bounded independently of the torsion order. Clearing these finitely many bounds gives the stated rational integer. Restrict throughout to primes not dividing $J_0$.

Every automorphism over $K$ acts on the free rank-one $\mathcal O_K/\bar\pi^h$ torsion line by one unit. As this residue ring is $\mathbf Z/p^h$, the action replaces $(a,b)$ in (1) by $(ua,ub)$. The exponent is unchanged, so each coefficient is fixed. This proves descent and integrality. Permuting the pairs by any unit also proves independence of the generator, without a transitivity assumption on the Galois image.

The exact cylinder formula provides compatible points $Q'_{h,j}=[j]Q'_{h,1}$, common to $C,V$, and a unit $e_S$ for each row with
$$
 \mu_S(j+p^h\mathbf Z_p)
         =e_S^h\bar\pi^{-h}\,S_{\bar\pi}([j]Q'_{h,1}).
$$
The marking is common because the two sections have the same degree and use the same multiplicative marking of $E_1$. Consequently with star denoting angular inversion, one has the entire finite group-ring equality
$$
        B_{p,n}=\lambda_{p,h}\,
                     (U_C U_V^*)\big|_{G_n},\qquad
        \lambda_{p,h}=J_0^2\bar\pi^{2h}(e_C e_V)^{-h}.              \tag{3}
$$
Only the fact that $\lambda_{p,h}$ is a unit at the marked place is needed. Indeed projection to $G_n$ sums the additive $p^h$-cylinders over all units in each pure wild exponent. Group multiplication then gives the double sum with $a/b$. This uses every character at the given depth, including the imprimitive ones, and proves the exact mass assertion.

## The linear coefficient and its rational trace

The linear Taylor coefficient of the power series $U_C U_V^*$ equals $U_C'(0)U_V(0)$. The reference unit follows also from the [target and reference convolution comparison](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md). Passing from the series to a representative modulo $(1+T)^{p^n}-1$ changes its linear coefficient by a multiple of $p^n$. Equation (3) therefore gives
$$
        m_{p,n}\equiv
             \lambda_{p,h}U_V(0) U_C'(0)\pmod {p^n}
$$
at the marked place, in the unramified coefficient ring. In the rational trace the summand $\bar\gamma_p^{\,n}\bar m_{p,n}$ is divisible by $p^n$ since $m_{p,n}$ is integral also at the other place. The first summand has the same marked valuation as $m_{p,n}$. This proves (2). Replacing representatives of the exponents changes the integral linear moment by $p^n\mathcal O_K$ and leaves (2) unchanged.

The exact cylinder bound also gives a uniform elementary size estimate. In all complex embeddings the quantities $J_0S_{\bar\pi}([a]Q)$ are bounded by a fixed constant: in the phase formula they differ from the Gaussian-normalized section on the compact complex torus by a root of unity. Thus $|m_{p,n}|\ll p^n\varphi(p^{n+1})^2$ and $|L_{p,n}|\ll p^{3n/2}\varphi(p^{n+1})^2$. The trace multiplier has the smallest possible complex order for separating the two places by integral scalar multiplication: an algebraic integer in $K$ that is a unit at the marked place and divisible by the opposite ideal to order $n$ has absolute norm at least $p^n$, hence complex absolute value at least $p^{n/2}$. The existence of a nondivisible signed integer for infinitely many different $p$ is still open.
