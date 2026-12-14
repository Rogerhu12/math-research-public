# R4015 — The untranslated rational source alone and the principal first division divisor approximate the ordinary central moment by Coleman integrals

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-untranslated-rational-source-alone-and-the-principal-first-division-divisor-approximate-the-ordinary-central-moment-by-coleman-integrals.md)。以下保留全部证明正文。

# The untranslated rational source alone and the principal first division divisor approximate the ordinary central moment by Coleman integrals

Let $p$ be a sufficiently large ordinary split prime for $E:y^2=x^3+225$, $\Phi=[\pi]$ its connected CM endomorphism, and $G$ the actual fixed untranslated rational function. Use the notation $M_2$ of the [rigid first-layer endpoint formula](../notes/2026-12-14-one-rigid-double-integral-at-any-first-connected-division-point-reads-the-original-ordinary-quadratic-moment.md). Let $z=\log_E$ for $\omega=dx/(2y)$, so $dz=\omega$, and $t=-x/y$, with $t=z+\cdots$ at $O$. Fix a branch of the local logarithm, for example $\log p=0$. Define the rational functions
$$
      R_l(P)=\pi^{-l}t(\Phi^lP)\qquad(l\ge1)
$$
and the degree-zero principal divisor $D_\pi=\sum_{T\in E[\pi]}(T)-p(O)$, the divisor of the connected division function. For a differential whose primitive has a finite regularized value on the support, write $\int_{D_\pi}$ for evaluation of that primitive on $D_\pi$. The result is
$$
 \boxed{\displaystyle
 M_2=-\frac1p\int_{D_\pi}(\log R_l)^2\,dG+O_p(p^{-6l}) .}              \tag{1}
$$
Here and below an error $O_p(p^{-a})$ denotes a quantity with $p$-adic absolute value at most $C_p p^{-a}$. Each finite approximation uses only algebraic inputs on the original curve, namely $G$, $R_l$ and the first division divisor. In particular it uses neither local Teichmüller endomorphisms in the integrand nor the pullback term of the unit deletion. At fixed $p$ the approximations converge to the actual unshifted central moment. The integration in (1) still has length up to three.

## The analytic limiting integral

Work in the multiplicative formal coordinate $P(T)$, $z(P(T))=\Omega\log(1+T)$, on the first disc of the endpoint formula. All $p$ zeros of $z$ are simple. To specify the integrations, scale $T$ by one nonzero $\zeta_p-1$. The marked points then have distinct reductions on the affine line, and all analytic coefficients here extend to a disc of radius strictly greater than one in that scaled coordinate. One can use Coleman primitives on the resulting genus-zero basic wide open and the adjoining marked discs, with common logarithm branch. Equivalently, on a slightly smaller first disc factor $z$ as the product of its simple linear factors times an analytic unit. The latter has an analytic logarithm up to a scalar. This gives just the logarithms at the indicated distinct marked points, with overconvergent analytic coefficients. We use integration of these functions, linearity, pullback, and agreement with an already rigid primitive. These are the usual properties of iterated Coleman integration. [Besser, Coleman integration using the Tannakian formalism](https://arxiv.org/abs/math/0011269).

Here the endpoint value of a primitive of $(\log z)^j\,dg$, for $g$ holomorphic at a marked point and $0\le j\le2$, is independent of any endpoint tangent. Locally in the simple parameter $s=z$ its primitive has the form a constant plus $s$ times a polynomial in $\log s$ with analytic coefficients on a smaller disc. This follows by termwise integration. We always use this constant at the mark. It is invariant under substitution with nonzero derivative.

First use the complete tame projection $\widetilde g$ of the actual unit-deleted $g=G^\times$, as in the endpoint formula. Its twice integrated functions $H_1,H_2$ there satisfy $dH_1=\widetilde g\,dz/z$, $dH_2=H_1\,dz/z$. Direct differentiation gives a primitive of $(\log z)^2 d\widetilde g$:
$$
       \widetilde g(\log z)^2-2H_1\log z+2H_2 .
$$
At all the first marks, $\widetilde g=H_1=0$, so its finite endpoint value is $2H_2$. The endpoint theorem gives $\int_{D_\pi}(\log z)^2 d\widetilde g=-pM_2$. For every $\delta\in\mu_{p-1}$ the map $[\delta]$ is an analytic automorphism of the disc preserving $D_\pi$, and $\log z([\delta]P)=\log z(P)$ since $\log\delta=0$. Hence the same identity holds with $g$ in the integrand.

The unit deletion subtracts from $G$ a fixed local scalar times $G\circ\Phi$. The contribution of this pullback is exactly zero, both with $\log z$ and with $\log R_l$. In the first case the logarithmic weight is the pullback of $(\log z-\log\pi)^2$; in the second it is the pullback of $(\log R_{l-1}-\log\pi)^2$, with $R_0=t$. The image of the first disc can be taken in a small neighborhood of $O$ having just the central mark: in multiplicative coordinates $\Phi$ acts by exponent $\pi$, a $p$-multiple of a unit, so a disc of radius slightly greater than $p^{-1/(p-1)}$ maps to a disc of radius smaller than $p^{-1/(p-1)}$. On this image the target primitive has a regularized value at $O$. Pulling back gives that same value at every mark in $D_\pi$, and its degree is zero. This proves the exact limit identity
$$
                 \int_{D_\pi}(\log z)^2\,dG=-pM_2.                    \tag{2}
$$

## Uniform comparison on the one disc

Choose two strictly nested closed first discs, with all marks in their interiors. As $l$ increases, $\Phi^l$ maps the larger disc into the logarithm isomorphism region, uniformly. There
$$
 R_l=z\,U_l,\qquad U_l=\frac{t(\exp_E(\pi^lz))}{\pi^lz},\qquad
 L_l=\log U_l=O_p(p^{-6l}).
$$
Indeed the fixed series $t(\exp_E(w))/w$ is invariant under the sixth roots of unity ($t$ and $z$ transform by the same character), has constant term one, and is analytic near zero. Its first possible nonconstant degree is six. The same bound holds on a smaller disc after differentiation. In particular $L_l$ is analytic and vanishes at every first mark. The difference between the integrals in (1) and (2) is the integral over $D_\pi$ of $(2L_l\log z+L_l^2)dG$.

For clarity the endpoint operation on this difference is bounded after a fixed loss of radius. The term with $L_l^2$ has an analytic primitive of norm $O_p(p^{-12l})$ on a smaller disc. For the first term take $A_l=\int_O^P L_l\,dG$, analytic of norm $O_p(p^{-6l})$ there. Integration by parts writes its primitive as $A_l\log z-\int A_l\,dz/z$. For the last integral subtract at each mark the simple-pole form $A_l(T_i)dT/(T-T_i)$. The remaining analytic differential and its primitive on another smaller disc have norm $O_p(p^{-6l})$; division by the fixed simple-zero polynomial and integration cost constants independent of $l$. The subtracted logarithms have coefficients of this same size. At each mark their divergent term cancels that of $A_l\log z$, and their constant terms use only the fixed branch and the fixed mark separations. This proves the asserted estimate and (1). For each fixed $p$, a sequence of approximations in (1) with valuation less than $6l-C_p'$ by an unbounded margin would prove $M_2\ne0$. No such independent bound follows here.
