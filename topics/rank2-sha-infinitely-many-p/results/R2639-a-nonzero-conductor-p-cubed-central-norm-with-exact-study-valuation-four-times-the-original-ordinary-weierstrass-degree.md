# R2639 — A nonzero conductor-p-cubed central norm with exact study valuation four times the original ordinary Weierstrass degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md)。以下保留全部证明正文。

# A nonzero conductor-p-cubed central norm with exact study valuation four times the original ordinary Weierstrass degree

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $A_0:y^2=x^3+5625$. Take a sufficiently large split study prime $p=\pi\bar\pi$ and the original physical trivial-tame ordinary series $U_p$, of residual Weierstrass degree $\lambda_p$. At conductor $(p^h)$ with $h\ge2$, put $d_h=\varphi(p^{h-1})$ and use all $d_h$ characters of exact order $p^{h-1}$ on the pure wild anticyclotomic quotient. For either curve let $c_{\eta,A}$, $c_{\eta,A_0}$ be the logarithmic Fourier coefficients of the [exterior-independent Robert derivative](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md), using $(p^h)$ in place of $(p^2)$ throughout formula (3) there. Take the same fixed smoothing $(11)$, and a fixed positive $J$ clearing the finite vertical denominators on both curves.

On every nonvanishing target primitive layer, at **each** of the two study places and in every embedding over it, one has
$$
 v_p(c_{\eta,A_0})=\frac h2,\qquad
 v_p(c_{\eta,A})=\frac h2+\frac{2\lambda_p}{d_h}.
                                                                    \tag{1}
$$
Here $v_p(p)=1$. All layers $h\ge3$ are nonvanishing for sufficiently large $p$. In particular the genuine algebraic integer norm
$$
 N_{p,h}=N_{K/\mathbf Q}\left(p^{-hd_h/2}
                        \prod_{\operatorname{ord}(\eta)=p^{h-1}}
                                  Jc_{\eta,A}\right)
$$
is nonzero at $h=3$ and satisfies
$$
                           v_p(N_{p,3})=4\lambda_p .                 \tag{2}
$$
The same equality holds on every nonzero primitive layer, with exactly the same right hand side. Thus the original first wild orbit vanishes exactly when $v_p(N_{p,3})\ge4(p-1)$. On the vanishing side the stronger inequality $v_p(N_{p,3})\ge4p$ holds. On the nonvanishing side $v_p(N_{p,3})\le(5/2+o(1))(p-1)$.

## The connected Gauss factor and its unit for the reference

At the place $\pi$, choose any generating CM endomorphisms $\pi,\bar\pi$ with product $p$. Over the completed maximal unramified extension the good ordinary connected formal group has a multiplicative marking. Choose the connected generator $Q$ corresponding to a primitive $\zeta_{p^h}$, and write the primitive full study point as the sum of this component and an étale generator $T$. All étale labels and all old marks are unramified. Put $G=(d\log\Theta_{(11)})/\omega$ for the curve under consideration. For a point $W=[a]S+[s]T$ with primitive old mark and unit étale label $s$, the function $G(W+Z)$ is integral on the formal neighborhood of zero. This follows from the fixed vertical denominator and horizontal pole argument for the exterior-independent derivative. In the multiplicative coordinate it is the Amice transform of a bounded integral measure $\mu_W$ on $\mathbf Z_p$.

The primitive angular weight splits on the two coordinates as characters $\chi,\chi^{-1}$ with $\chi$ pure wild of conductor $p^h$. Its full sum over the connected coordinate is
$$
 \sum_{r\in(\mathbf Z/p^h)^\times}\chi(r)G(W+[r]Q)
     =\tau(\chi)\int_{\mathbf Z_p^\times}\chi^{-1}(x)\,d\mu_W(x),
 \qquad
 \tau(\chi)=\sum_r\chi(r)\zeta_{p^h}^r .
$$
This is finite character orthogonality applied to the Amice integral; the inner Gauss sum is zero for nonunits by primitivity. The complex-conjugate Gauss sum has the same study valuation because all character values and the additive character are of $p$-power order, hence are in a cyclotomic field with a unique place above $p$. The usual absolute-square identity gives $v_p(\tau(\chi))=h/2$. This already proves integrality after this factor is removed locally.

In the residue field both $\chi^{-1}(x)$ on units and the outer angular weight on $s$ reduce to one. The total unit mass of $\mu_W$ is exactly
$$
       G(W)-p^{-1}\sum_{R\in A[\pi]}G(W+R)
                         =G(W)-\bar\pi^{-1}G([\pi]W).
$$
Indeed the average on the left takes the mass on $p\mathbf Z_p$; the equality on the right differentiates [Rubin's isogeny norm, Theorem 7.6](https://swc-math.github.io/notes/files/99RubinCM.pdf) using translation-invariant differentials. Use the curve being evaluated in this formula. Similarly the complete sum over the primitive étale labels acts on the function of $[a]S$ by
$$
        \bar\pi^h[\bar\pi^h]^*-\bar\pi^{h-1}[\bar\pi^{h-1}]^* ,
$$
where $[z]^*$ means precomposition by multiplication by $z$. Finally for $z$ prime to the old conductor the weighted old sum with weights $\epsilon_0(a)^{-1}$ transforms under $[z]^*$ by $\epsilon_0(z)$, by relabeling. Write $\alpha=\bar\pi\epsilon_0(\bar\pi)$ for the unit Frobenius root. Since $p$ is split, $\epsilon_0(\pi)\epsilon_0(\bar\pi)=1$. Consequently $c_\eta/\tau(\chi)$ reduces to
$$
        \alpha^{h-1}(\alpha-1)(1-\alpha^{-1})
                   \sum_a\epsilon_0(a)^{-1}G([a]S).                 \tag{3}
$$
Changing the compatible primitive labels can supply unit factors. The old primitive $S$ can vary only in its fixed old orbit.

For the rank-zero reference the last sum is a nonzero fixed algebraic number up to old marking units, by the old Kronecker–Eisenstein formula and its nonzero central value. For sufficiently large split $p$ it is a unit. Moreover $\alpha-1$ is a unit: anomalous reduction would give $\#A_0(\mathbf F_p)=p$ by Hasse for large $p$, whereas the rational $3$-torsion on $A_0$ survives at good $p$. The first equality of (1) follows, with the identical proof at the other study place.

## Comparing the target with the same primitive reference character

The characteristic-zero Fourier identity is $c_{\eta,E}=\kappa_E p^h L_K(\bar\psi_E\eta,1)$ for $E=A,A_0$ with the marked complex period in $\kappa_E$, by the CRT Kronecker–Eisenstein calculation. Both old conductors are $(90)$ and the ratio of the marked complex periods is a fixed nonzero algebraic number since these are sextic twists. We check why the ratio of the two primitive Fourier coefficients has the same valuation as the ratio of the Katz specializations $\mathfrak K_A(\eta)/\mathfrak K_{A_0}(\eta)$, allowing common inversion of the angular variable.

At weight $(1,0)$ the Katz formula is the period-normalized central value times a nonzero ramified local epsilon factor and the Euler factors; see the [Katz interpolation formula (16) and the reference there to Hida–Tilouine (0.10)](https://doi.org/10.1093/imrn/rnab322). Equivalently one may use de Shalit, *Iwasawa theory of elliptic curves with complex multiplication*, Theorem II.4.14. Here the same primitive angular test ramifies at both split study places; neither curve acquires a study Euler factor and their old primitive conductors coincide. The two local Hecke characters differ at a study place by an unramified finite-order character (the fixed sextic twist). In the Gauss expression for the local epsilon factor an unramified twist leaves every summand over units unchanged and changes the prefactor by the value of that twist on a uniformizer to an integral power. Its ratio is a root of unity. The differential $p$-adic periods differ by a unit, as do the ratios of the fixed old normalization constants, excluding only finitely many $p$. Thus the claimed equality of valuations uses the actual primitive Gauss factors, even when $\eta$ varies in its orbit.

The [full ordinary angular convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) now gives
$$
       v_p(c_{\eta,A}/c_{\eta,A_0})=2v_p(U_p(\eta)),
$$
because the reference unary measure is a unit on its trivial tame branch. For a nonzero primitive layer the [native Weierstrass bound](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md) gives $\lambda_p<d_h$ for all sufficiently large $p$. In the unramified coefficient ring the term of index $\lambda_p$ is therefore the unique least-valuation term at $T=\eta(1+p)-1$, of valuation $\lambda_p/d_h$. Higher indices have strictly larger valuation and the lower indices have valuation at least one. This proves the second equality of (1). Nonvanishing for $h=3$ is the [critical conductor-cubed theorem](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md); above it use the [strict squarefree-inverse theorem](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md).

## Integer norms, the first-layer gap, and exterior costs

The product over primitive characters before division is integral after the fixed $J$, lies in $K$ by wild translation and cyclotomic symmetry, and has valuation $hd_h/2+2\lambda_p$ at each study place when nonzero. Here $hd_h/2$ is integral. Division and the rational norm therefore give (2). If the first orbit vanishes, the nonzero $U_p(T)$ in the original unramified power-series ring is divisible by $\Phi_p(1+T)$ by distinguished division. Its mass is zero, so it is also divisible by $T$; the two distinct factors divide it jointly. Thus $\lambda_p\ge p$. Conversely if the first orbit is nonzero, the native bound gives $\lambda_p\le(5/8+o(1))(p-1)<p-1$, proving the asserted gap.

For example at $h=2$ on a nonzero first orbit one can combine (2) with the actual exterior class divisibility. If $b_{\ell,\lambda}$ counts the distinct geometric angular components bearing a class as in the exterior-independent derivative theorem, then
$$
 p^{\,4\lambda_p}\prod_{\substack{\ell\ {\rm good\ split}\\\ell\ne p}}
              \ell^{b_{\ell,\lambda}+b_{\ell,\bar\lambda}}\mid N_{p,2}
$$
away from its fixed exterior exclusions. In particular
$$
 \frac{\lambda_p}{p-1}
  +\frac12\sum_{\substack{\ell\ {\rm retained\ split}\\
                    \operatorname{ord}_p(\ell)=p-1,\ b_{\ell,\lambda}>0}}
                      \frac{\log\ell}{\log p}\ \le\ \frac58+o(1).
$$
The study cost in this inequality is the actual full residual degree. The nonzero norm at conductor $p^3$ makes it available even in the other first-layer alternative. Bounding its valuation below the gap at infinitely many study primes is still required to obtain first-layer nonvanishing there.
