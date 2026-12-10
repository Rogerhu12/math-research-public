# R1642 — Simultaneous exterior Smith factors of one stride array

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-simultaneous-exterior-smith-factors-of-one-fixed-rectangular-array-of-original-stride-moments.md)。以下保留全部证明正文。

# Simultaneous exterior Smith factors of one fixed rectangular array of original stride moments

Put \(h_i=D^i C(0)\) for the actual degree-ninety numerator \(C=\sigma^{90}P_{225}(x^3)\) on \(E_1:y^2=x^3+1\). Fix integers \(6\mid L,\ L>0,\ m\ge1,\ B\ge2m\). Consider the *one* rational integer matrix
\[
        A_{i,j}=h_{L(B+i+j)},\qquad 0\le i<m,\quad 0\le j<2m.       \tag{1}
\]
Fixed places of the original normalization can be omitted. For a large split prime \(q\), write \(q=\pi\bar\pi\) with connected \(\pi\), and define
\[
 d=(q-1)/6,\quad k=\lceil m/d\rceil,\quad
 d_q=\operatorname{ord}_{(\mathcal O_K/\bar\pi)^\times}(\pi).
\]
Assume \(q\nmid L,\ (q-1,L)=6,\ d\le m,\ 90k<d_q\). The full list of \(q\)-adic Smith exponents of (1), including all the positive ones, is
\[
                2\lfloor i/d\rfloor,\qquad 0\le i<m.                \tag{2}
\]
In particular different primes use the same matrix and the same integral determinantal ideals. The columns yielding a minimal minor locally may depend on the prime. The entries here are the original numerator derivatives. Any entrywise division by reference derivatives, curvature factors or weight-dependent factors must be separately checked before using (2) for such a quotient.

## Unit classes and the row and column factors

Use the full Igusa measure \(\mu\) normalized by \(\int x^n d\mu=\Omega^n h_n\), with \(\Omega\) a unit. Row and column scalings remove the factors \(\Omega\) from the local Smith calculation. Set \(y=x^L\). On units the image modulo \(q\) is the subgroup \(U=(\mathbf F_q^\times)^L\) of size \(d\). Each fibre has six residue classes permuted transitively by \(\mu_6\). The original measure is invariant under that permutation. More generally, at every finite level a nonzero represented residue of valuation \(Le\) modulo \(q^s\) has inverse image consisting of precisely six original cylinders of depth \(s-(L-1)e\). This follows by writing \(x=q^e v\) and using that the power map on principal units has invertible derivative. Their masses are equal and are units by the [exact original cylinder formula](../notes/2026-12-10-the-ordinary-artin-schreier-spectral-curve-and-the-exact-factorial-content-of-the-original-theta-hankel-determinants.md). The zero residue has inverse image \(q^{\lceil s/L\rceil}\mathbf Z_q\) of mass zero.

Independently on each axis of (1) change the monomials in \(y\) to the monic polynomials \(y^a(y^d-1)^l\) of degree \(a+ld,\ 0\le a<d\). These are integral unit-triangular changes on both finite segments. Extract \(q^l\) from the corresponding row or column. On the unit domain the resulting test is \(y^a z^l\) with \(z=(y^d-1)/q\) integral. On the complementary domain the factor \(y^B\) has valuation at least \(LB\). In the full rectangle the sum of any two extracted exponents is at most
\[
        \lfloor(m-1)/d\rfloor+\lfloor(2m-1)/d\rfloor <3m .
\]
Thus the retained products on the complementary domain are integral and vanish modulo \(q\); here \(L\ge6,\ B\ge2m\). Consequently every \(u\)-row minor of (1) has valuation at least
\[
                         2\sum_{i=0}^{u-1}\lfloor i/d\rfloor ,
                          \qquad 1\le u\le m .                         \tag{3}
\]
This assertion applies to all minors, as the changes are unimodular and the extracted exponents on each axis are nondecreasing.

On a unit class write \(x=x_0+qv\) and \(b_0=x_0^L\bmod q\). Modulo \(q\) the parameter \(z\) is the affine function
\[
          (x_0^{Ld}-1)/q +Ld x_0^{Ld-1}v
\]
with unit slope. The weight \(y^B\) is the constant \(b_0^B\bmod q\). Multiplying each \(x_0+q\mathbf Z_q\) by a sixth root of unity identifies its restricted measure with the other five while preserving \(y,z\) exactly. Thus, on the \(b_0\)-label, every local Gram form in \(1,z,\ldots,z^{l-1}\) is a common unit multiple of an invertible affine change of the original conditional form in \(1,v,\ldots,v^{l-1}\).

## Attaining every determinantal ideal

For \(1\le l\le k<q\) all these local \(l\)-row forms are nonsingular. In fact their determinants are units exactly when the original \(\bar\tau_l\) does not vanish at the corresponding nonzero opposite \(q\)-torsion point, by the [complete conditional transform](../notes/2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md). The [ordinary rank-inflation proof](../notes/2026-12-10-a-single-prime-progression-avoiding-all-native-poles-of-the-seventh-toda-quotient-and-the-rank-at-inflated-hankel-sizes.md) shows that \(\bar\tau_l\) is a nonzero section with a rational zero divisor of degree \(90l\). Every nonzero \(q\)-torsion point has Frobenius orbit at least \(d_q>90l\). This applies even when the small determinant at the origin vanishes.

Use the first \(u=td+r\) scaled rows, \(0\le r<d\). The first \(td\) rows and columns give full evaluations \(b_0^a\) on \(U\) in each layer \(l<t\). Their Vandermonde matrix is invertible, so these complete layers separate the labels and give nonsingular local forms. If \(r=0\), this already attains (3). If \(r>0\), retain all \(d\) columns of the next layer, which fits in \(2m\) since \(d\le m\). After eliminating the earlier layers, the residual \(r\times d\) matrix is the first \(r\) Vandermonde rows, a diagonal matrix of \(d\) nonzero local weights, and the full Vandermonde transpose, multiplied in that order (with the evaluation matrices oriented accordingly). Each local weight is the ratio of the \((t+1)\)-row and \(t\)-row local determinants. The rank is \(r\). Choose \(r\) independent columns there before reversing the triangular changes. Each chosen column carries exactly the same extracted exponent \(t\). The resulting minor of the integrally changed unscaled matrix attains (3). A unit-triangular change preserves the full ideal of minors. Taking successive differences in (3) gives (2).

## The simultaneous band contribution

For fixed \(L\), among rational primes the split conditions \(q\nmid L,\ (q-1,L)=6\) have natural density
\[
 \delta_L=\tfrac12
       (1/2)^{\mathbf1_{4\mid L}}(2/3)^{\mathbf1_{9\mid L}}
          \prod_{\substack{l\mid L\\l>3,\ l\ {\rm prime}}}
                       \frac{l-2}{l-1}.                                 \tag{4}
\]
This follows from the prime number theorem in the fixed progressions and the Chinese remainder theorem. For \(q\in[m,2m]\) one has bounded \(k\). All but \(O(\sqrt m)\) split primes in this interval meet the order condition, by Hasse's bound and the [small-orbit count](../notes/2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md). If \(I_m\) is the ideal of maximal minors of the same (1), summing over the primes in this band satisfying (2)'s hypotheses gives
\[
                  \sum_q v_q(I_m)\log q
                        = (16\delta_L/5+o_L(1))m^2.                      \tag{5}
\]
Indeed after dividing by \(m\) the local exponent converges for \(q/m\to v\) to \(2\int_0^1\lfloor6x/v\rfloor\,dx\). The endpoint error is uniform on \(1\le v\le2\), by summing the bounded number of floor jumps. Integrating in \(v\) gives \(2\sum_{j\le 6}\int_1^2(1-jv/6)_+\,dv=16/5\).

More generally fix \(4/5<\theta<1\) and sum over \(m^\theta\le q\le m\) satisfying the same hypotheses. Then
\[
            \sum_q v_q(I_m)\log q
                 =(6\delta_L(1-\theta)+o_{L,\theta}(1))m^2\log m.       \tag{6}
\]
The summand before \(\log q\) is \(6m^2/(q-1)+O(m)\); summing this error costs \(O(m^2)\). In a dyadic interval \([X,2X]\) the order cutoff is \(O(m/X)\). The number failing this cutoff is \(O(\sqrt X(1+m/X)^2)\): for each of the \(O(\sqrt X)\) possible integral Frobenius traces \(a_q\ne0,\pm1\) an exceptional prime divides \(\prod_{i\le C(1+m/X)}(a_q^i-1)\); the logarithm gives \(O((1+m/X)^2)\) primes per trace. The exceptional traces \(0,\pm1\) contribute at most \(O(\sqrt X)\) by the CM norm equation (in fact they do not arise here). Their *potential baseline contribution* to the sum is \(O(m^4\log m/X^{5/2})\) per interval when \(X\le m\). Summing these bounds from \(m^\theta\) costs \(o(m^2)\). The prime number theorem in the progressions (4) gives (6). Neither estimate assigns the baseline valuation to an excluded prime.

The actual exterior cost in (5)–(6) is present for the physical numerator even in the absence of a choice of special values for the native tangent. The exact computation uses only a bounded number of additional columns relative to the row size and keeps the same global matrix throughout the prime sum.