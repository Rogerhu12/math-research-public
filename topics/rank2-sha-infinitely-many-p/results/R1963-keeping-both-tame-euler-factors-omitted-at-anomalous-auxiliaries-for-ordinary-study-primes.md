# R1963 — Keeping both tame Euler factors omitted at anomalous auxiliaries for ordinary study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-keeping-both-tame-euler-factors-omitted-at-anomalous-auxiliaries-for-ordinary-study-primes.md)。以下保留全部证明正文。

# Keeping both tame Euler factors omitted at anomalous auxiliaries for ordinary study primes

Let \(E:y^2=x^3+225\), \(K=\mathbf Q(\sqrt{-3})\), and fix a sufficiently large prime \(p\) split in \(K\). Let \(\mathfrak f\) be a tame modulus prime to \(30p\), supported above rational primes split in \(K\). The exponents and the number of factors are arbitrary. At each such prime we can keep either axis or both in the ray extension. In the Euler product put **every prescribed conductor prime** in the set of omitted places, including the opposite place if it is to remain omitted after projection to a one-sided quotient. Keep the original old character, marking and smoothing in the full elliptic-unit calculation of [the quadratic marked orbit](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md).

Let \(G\) be a finite \(p\)-group quotient of this ray group, \(R=O'[G]\) with \(O'\) finite unramified integers large enough for the marked tuple, and \(I=\ker(R\to O')\). Write \(H_{\mathfrak f,G}\) for the actual tuple, with the indicated Euler factors removed, at any selected place over \(p\). Put
\[
 r=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty],
 \qquad p^t=\#\bigl(\Sha(E/\mathbf Q)[p^\infty]/\mathrm{div}\bigr).
\]
Then
\[
                H_{\mathfrak f,G}\in I^r,\qquad
                H_{\mathfrak f,G}\in p^t I^r+I^{r+1}.                 \tag{1}
\]
Both statements concern the integral group ring. No restriction on \(p\mid\#E(\mathbf F_\ell)\) at the auxiliary primes is needed. No converse to (1) at an arbitrary conductor is asserted. For a cyclic quotient of order \(p^j\) the original fixed moments have exactly the lower bounds
\[
 \begin{aligned}
 \sum_l {l\choose i} b_l&=0\bmod p^{j-\lfloor\log_p i\rfloor}
                &&(1\le i<r),\\
 \sum_l {l\choose r} b_l&=0\bmod p^{\min(t,j-\lfloor\log_p r\rfloor)} .
 \end{aligned}                                                        \tag{2}
\]
Here the exponent is positive and the index is less than \(p^j\). In a product of cyclic groups (1) applies to every mixed term of total degree less than or equal to \(r\) with the same precision after truncating all variables using the minimum exponent of the factors occurring in that coefficient. Factors whose index in the coefficient is zero may first be projected to the augmentation.

## The complex giving the imprimitive element

We use [Kataoka, *Fitting ideals in two-variable equivariant Iwasawa theory and an application*](https://arxiv.org/abs/2008.02967), Theorems 2.13 and 5.4, Definition 2.14, Remark 2.15(1), the triangle (5.2), and the elliptic-unit comparison in §5.3. Take the two-variable extension of \(K\) together with the finite tame group and the fixed prime-to-\(p\) part needed to specialize the original CM character. Enlarge the ramification set \(\Sigma\) to contain all the places whose Euler factors were removed. In Kataoka's notation take \(S=\{\mathfrak p\}\), where the choice of the ordinary CM type fixes \(\mathfrak p\). The inverse determinant of \(C_{\Sigma,S}\) is the ideal of the Katz element with all the stated factors omitted. Indeed the correction product over \(S\setminus\{\mathfrak p\}\) in Definition 2.14 is empty. At full conductor this is precisely the elliptic-unit element \(\mu_{\mathfrak f}\) of Theorem 2.13 and Remark 2.15(1), including the fixed old modulus in the latter notation. For extra places unramified in a quotient, equation (5.5) retains the corresponding Euler factor in the group ring. Take the projection of the imprimitive element throughout. In particular there is no division by an opposite, possibly nonunit Euler factor on a one-sided ray.

The triangle defining this determinant in the required orientation is
\[
 C_{\Sigma,\{\mathfrak p\}}\longrightarrow R\Gamma(K_\Sigma/K,T)
              \longrightarrow R\Gamma(K_{\mathfrak p},T)
              \longrightarrow C_{\Sigma,\{\mathfrak p\}}[1].         \tag{3}
\]
Here \(T\) in the big ring is the free cyclotomic module with its inverse tautological action. Use the original CM twist and, if the conjugate convention is chosen, interchange the two study places. Thus at augmentation the CM summand on the right is the unramified one at this place, whose finite rational local condition is zero. At the other ordinary place the rational finite condition is full. These are the two components of the usual Kummer condition. The auxiliary places enter only through the allowed ramification in \(K_\Sigma\). Formula (3) is the reason one can allow residual fixed vectors there.

In the localized old character component, derived reduction at the maximal ideal of the big ring in (3) has amplitude in degrees one and two. The global residual invariants vanish by the nontrivial residual character (already the fixed old inertia suffices), and global \(p\)-cohomological dimension is two. At the selected study place \(H^0\) and \(H^2\) vanish on the residual CM summand. Indeed its unramified unit root is different from one modulo \(p\), and the dual condition follows from the other summand and the Weil pairing. The curve has rational \(3\)-torsion; the Hasse bound and \(p>3\) sufficiently large give \(p\nmid\#E(\mathbf F_p)\). These assertions are solely about the study place. The global and local complexes are perfect and commute with derived coefficient change, as in Kataoka §4 and the proof of Lemma 5.8. Over the local big group ring a minimal free representative of (3) is consequently two-term. Its two ranks agree because the complex is torsion by Proposition 5.2. Theorem 5.4 therefore identifies its square determinant with the indicated imprimitive element up to an integral unit after the faithfully flat unramified extension used to define the analytic element. Represent the determinant by this same matrix *before* specializing to the finite quotient and the CM character. Ordinary scalar extension of this free matrix computes the derived specialization. Equality up to a unit persists even if its specialized determinant becomes a zero divisor. One never specializes a reciprocal of the determinant, nor needs the shifted Fitting ideal for a differently imposed auxiliary local condition.

To identify the physical row, §5.3 compares the Katz element to the localized norm-compatible **same elliptic units**. Equivalently one can apply ordinary explicit reciprocity to the entire finite ray and then project. Each character evaluation is the appropriate old marked Eisenstein–Kronecker sum with all places of \(\Sigma\) omitted, so the equality is in the rational group ring by finite Fourier inversion. The integral lattices entering this comparison are those of the marked-orbit calculation cited above. At a completion of the finite tame \(p\)-extension above the study prime, good reduction is unramified of \(p\)-power degree, the formal logarithm of the dual is \(p\mathcal O_{F_w}\), and the trace-dual of the integers has no different. The group-ring coordinate of \(p\exp^*\) changes to the tuple of split embeddings by an integral unit, using an integral normal basis whose trace is a unit. Corestriction is compatible with this row and the augmentation. The study Euler normalization
\[
       (p-\alpha\tau_{\mathfrak p})(1-\alpha^{-1}\tau_{\bar{\mathfrak p}})
\]
is a unit by the same nonanomalous *study* reduction. Inversion of the Artin labels and conjugation of the CM component give the equivalent conventions. The old smoothing is integral with its fixed augmentation factor a unit outside its fixed exceptional set. These comparisons use the full conductor elliptic unit itself. Passing to a quotient groups coefficients integrally and retains its omitted Euler factors. Thus the physical element is an integral multiple of the determinant of (3) on the finite group. This implication suffices here. It descends to \(O'\) by faithful flatness. No character-dependent auxiliary local correction is canceled.

## The integral leading bound at augmentation

After tensoring the augmented complex with \(\mathbf Q_p\), all finite local cohomology at newly allowed good auxiliary places vanishes. The Frobenius eigenvalues there have complex absolute value \(\sqrt{\ell}\), so neither \(1\) nor \(\ell\) occurs on either CM summand. The original usual local conditions at the study places were identified in (3). Therefore the free kernel of the augmented square matrix has rank \(r\). Equivalently one may use the CM summand over \(K\): induction to \(\mathbf Q\) is \(T_pE\), and Shapiro, with the two conjugate local Kummer conditions, gives precisely the usual Selmer rank over \(\mathbf Q\).

For each \(n\ge1\), the kernel at augmentation modulo \(p^n\) contains the ordinary finite Selmer group on the same CM component. At the selected study place its unramified finite subgroup is zero modulo \(p^n\), by the unit-root condition; at the other study place no condition is imposed. The residual invariants of the selected study place are zero, so the kernel of the global-to-local map embeds canonically as \(H^1\) of (3) (indeed they agree). At every added auxiliary place a usual finite class is allowed in the global \(\Sigma\)-ramified cohomology. The embedding uses no surjectivity on a ramified local row. Under Shapiro the length contributed by the usual group, normalized over \(O'\), is
\[
            rn+\log_p\#\bigl((\Sha[p^\infty]/\mathrm{div})[p^n]\bigr).
\]
Here \(E(\mathbf Q)[p]=0\) for the chosen \(p\). If the nonzero Smith entries at augmentation have valuations \(b_1,\ldots,b_s\), the actual finite kernel length is \(rn+\sum_i\min(b_i,n)\). Taking \(n\) large gives \(\sum_i b_i\ge t\). An anomalous auxiliary can enlarge a finite local group; no equality of these lengths is required.

Over \(O'\) choose an actual Smith form at the augmentation and lift its basis changes as constant invertible matrices to \(O'[G]\). The entries in the \(r\) zero rows are in \(I\). Every term of the determinant is in \(I^r\). Modulo \(I^{r+1}\) it is the product of the nonzero Smith entries times the \(r\)-row determinant on the free kernel and cokernel, with its entries in \(I\). This proves (1) and remains valid after multiplying by any integral group-ring element. For the cyclic reading set \(X=1+Z\); through degree \(i<p^j\) the relation \(X^{p^j}=1\) holds modulo \(p^{j-\lfloor\log_p i\rfloor}\), by the binomial theorem. The same argument groups full ray indices into quotient cosets without further division. This proves (2) and its mixed version. Translation by the Artin label of another prime above \(p\) is a unit, so the bounds hold at every such prime.

In particular the ordinary factors in the simultaneous divisor of the original second and third rational moments may all be taken with their full powers \(p^j\) when the usual primary is infinite. This applies to individual anomalous conductors as well as simultaneous products and preserves the marked numerator. To exclude infinite usual primary one still needs a moment failing the corresponding divisibility.