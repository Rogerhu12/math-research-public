# R1984 — The full angular primitive from the three exact backtracking multiplicities at every inert prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md)。以下保留全部证明正文。

# The full angular primitive from the three exact backtracking multiplicities at every inert prime

Take \(K=\mathbf Q(\delta),\ \delta^2=-3\), the original coefficient-\(225\) curve, its degree-90 section \(C\), unit frame \(B\), and the integer array \(w_c\) of [the fixed split divisor calculation](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md). Work at all sufficiently large inert primes \(p\) outside the fixed exceptions there and in [the full CM descent and its first supplement](R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md). Write
\[
 Q=Q(\alpha,\beta)=\begin{pmatrix}\alpha&-\bar\beta\\\beta&\bar\alpha\end{pmatrix},
 \quad NQ=\det Q,\quad
 l(Q)=\log_p\frac{\alpha\beta}{\overline{\alpha\beta}},\qquad
 D_c=\sum_{p\nmid\alpha\beta} w_c(Q) l(Q)q^{NQ}.
\]
Thus \(\mathbf D=2\log_p(g_p)\mathbf S\) with the notation of that descent. Bold letters have entries indexed by \(c\in(\mathbf Z/180)^\times\). Let \(U=U_p,\ V=V_p,\ (\sigma\mathbf f)_c=f_{pc},\ \mathcal T=\sigma U^2,\ \theta=q\,d/dq\). The tame CM vector
\[
      \mathbf b=\lim_{h\to\infty}(-p)^{-h}\mathcal T^h\mathbf D,
      \qquad \mathcal T\mathbf b=-p\mathbf b                       \tag{1}
\]
exists in coefficient supremum norm by that supplement, equations (5)–(10). Each entry is a holomorphic weight-two cusp form on a fixed tame curve. Its marked coefficient is
\[
 [q]b_1=-\frac{48D_{\rm old}(p+1)\log_p(g_p)}{p\delta} F'(0),
\]
where \(D_{\rm old}\) is the clearing integer of the table.

We prove that **the entire** \((\mathbf D-\mathbf b)dq/q\) is the derivative of an analytic function on the closed ordinary locus of a fixed tame modular curve. We give that function explicitly. There is no Hecke projection in this assertion. On the primes for which the [overconvergent angular differential](../notes/2026-12-10-the-overconvergent-angular-differential-and-its-exact-cm-cohomology-component.md) is available, the primitive extends to a strict neighborhood. In particular the possible complementary unit-root class of this full differential vanishes.

## A continuous function of degree minus two

Let \(\mathcal R\) consist of all integral primitive quaternions \(R=Q(a,b)\) of norm \(p^2\), retaining all twelve representatives of each graph. For \(Q\) in the local integral quaternion order define
\[
 H_R(Q)=
 \frac{1}{NQ}(1-\mathrm{conj})
 \log_p\left(1+\frac{b NQ}{\beta\,\overline{\alpha'}}\right),
 \qquad RQ=Q(\alpha',\beta'),                                      \tag{2}
\]
on the clopen set where \(Q\) is primitive and \(NQ\in p^3\mathbf Z_p\), with the continuous value at \(NQ=0\). Put it equal to zero elsewhere. Here \(\mathrm{conj}\) is conjugation in \(K_p/\mathbf Q_p\), and primitivity means that the two coordinates are not both divisible by \(p\).

Inertness makes \(\alpha,\beta\) both units on this set. The common content valuation \(j\) of \(RQ\) is at most two by \(R^\dagger R=p^2\). After dividing by \(p^j\) the norm valuation is at least one, hence both \(\alpha',\beta'\) have valuation \(j\). The logarithm has argument in \(1+p\mathcal O_{K,p}\). The power series after division by \(NQ\) converges uniformly with valuation at least \(-2\) and first term \((1-\mathrm{conj})b/(\beta\overline{\alpha'})\). Thus \(H_R\) is continuous and \(H_R(tQ)=t^{-2}H_R(Q)\) for \(t\in\mathbf Z_p^\times\). For the indicated integral points of positive norm it satisfies
\[
                    NQ\,H_R(Q)=l(RQ)-l(Q).
\]
Indeed \(\beta'=b\alpha+\bar a\beta,\ \overline{\alpha'}=\bar a\bar\alpha-b\bar\beta\), and
\(\beta'\bar\alpha/(\beta\overline{\alpha'})=1+b NQ/(\beta\overline{\alpha'})\).
Removing rational content does not change \(l\).

Use the actual old markings on the **product** in
\[
 G_c=\frac1{12}\sum_Q\sum_{R\in\mathcal R}
                       w_{pc}(RQ)H_R(Q)q^{NQ}.                      \tag{3}
\]
The terms at \(Q=0\) are zero.

## Ordinary theta calculation

For a fixed periodic old weight in \(Q\bmod180\), multiply it by any continuous local weight \(H\) homogeneous of degree \(-2\) under \(\mathbf Z_p^\times\). Summing against \(q^{NQ}\) gives an analytic function of weight zero on the ordinary locus. A continuous homogeneous weight of degree zero gives a section of weight two there. Here “ordinary” specifies the domain and imposes no slope condition. One fixed sufficiently fine tame level works for all such \(H\) and all these primes.

To see this, approximate \(H\) uniformly by functions on residue classes modulo \(p^r\). The partial series are weight-two coset theta series for the step \(180p^r\) lattice in \(\mathcal O_K^2\), with Gram matrix a scalar multiple of \(A_2\oplus A_2\). They are invariant under translation, with tame level dividing \(3\cdot180^2\) and wild level dividing \(p^{2r}\) in the \(\Gamma_1\) convention. For the wild diamond \(\langle d\rangle\), choose a representative trivial at the tame discriminant and diagonal \((d^{-1},d)\) on the wild discriminant. Its slash on a theta component at \(t\) replaces that component by the one at \(d^{-1}t\) on the wild factor. Indeed the finite Weil action sends the basis vector at \(t\) to that at \(dt\), so the component is read in the inverse position. The wild Gauss multiplier is one. The \(p\)-part of the discriminant module has a maximal isotropic subgroup equal to its own orthogonal, from the original unimodular local lattice between the step lattice and its dual. Summing over cosets of that subgroup gives the same Gauss sum for every unit multiplier. See [Bruinier–Stein, (2.7), (2.9) and Lemma 2.1](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/weil5.pdf). Thus the transformed **coefficient function** is \(H(dQ)\) for a locally constant input.

On the ordinary Igusa tower evaluate the weight-two form at the generator \(\varphi(\zeta_{p^{2r}})\) from a trivialization \(\varphi:\widehat{\mathbf G}_m\to\widehat E\), with differential pulling back to the multiplicative differential. Replacing \(\varphi\) by \(\varphi\circ[d]\) contributes \(d^2\) as well as the wild diamond. The evaluation at the standard Tate cusp has precisely the given expansion. The tower's integral expansion principle makes these evaluations uniformly Cauchy.

For clarity, on a connected fine tame geometric component the Igusa levels over the ordinary special fiber are geometrically irreducible. This follows also locally at a supersingular point. The first Verschiebung in a parameter at zero has linear coefficient of base valuation one by simplicity of the Hasse divisor, all intermediate coefficients through degree \(p-1\) of valuation at least one and a unit coefficient at degree \(p\), since the special Verschiebung is purely inseparable of degree \(p\). A nonzero kernel point therefore has valuation \(1/(p-1)\). Successive lifts by the Frobenius twists of Verschiebung divide this valuation by \(p\) by the same Newton polygon. This gives full ramification of degree \((p-1)p^{r-1}\) on generators at level \(p^r\), dual to the connected trivializations. On each finite level a first nonzero reduction is consequently detected at the Tate cusp. Scaling gives the norm assertion, also after extending coefficients for the generators. One may reason in the completed tower by passing to finite levels at each precision. Evaluations of classical forms have bounded denominators there by pulling to the connected level on the ordinary formal scheme, after clearing any vertical denominator. The limiting transformation law uses \(d^2H(dQ)\). In degree \(-2\) it descends to a function, and in degree zero to a weight-two section, by trivialization descent at each precision. For the tower description and expansion principle see [Howe, §3.4](https://www.cambridge.org/core/journals/compositio-mathematica/article/spectral-padic-jacquetlanglands-correspondence-and-a-question-of-serre/7398F4C0CFA138C6C5CAA4C16ABD2415). The functions are regular at the cusps by the same construction on Tate curves. Enlarge the fixed tame curve once to include the forms in (1).

In particular \(\mathbf G\) consists of functions with norm at most \(p^2\) for \(|p|=p^{-1}\). The angular weight on the two unit coordinates, extended by zero elsewhere, gives \(\mathbf D\) in weight two. We use \(U,V\) on functions on this locus. They are the normalized trace over the \(p\) noncanonical quotients and the canonical quotient with the tame level normalized for the substitution \(q\mapsto q^p\). On the Tate curve the former averages the substitutions \(\zeta_p^i q^{1/p}\). In particular both are bounded by one in coefficient norm, which is the ordinary supremum norm on the connected component by the expansion principle.

## Exact counting at three possible contents

For every \(L\ge3\) the full Fourier series satisfy
\[
 U^L\theta\mathbf G=
 \sigma U^{L+2}\mathbf D+2p U^L\mathbf D+p^2\sigma^{-1} U^{L-2}\mathbf D. \tag{4}
\]
In the coefficient at \(n\ge1\) sum first over primitive \(Q\) of norm \(p^L n\). The contribution with \(-l(Q)\) gives \(+(p+1)[q^{p^L n}]D_c\) by the inert spherical identity of the first supplement in R1570,
\[
             \frac1{12}\sum_{R\in\mathcal R}w_{pc}(RQ)=-(p+1)w_c(Q).
\]
This applies to the full old evaluation functional by the pullback law, including the zero extension off support, since \(R/p\) belongs to the old unitary group.

For the other logarithm write \(RQ=p^j Z\), with \(Z\) primitive of norm \(p^{L+2-2j}n\). For this fixed \(Z\) the multiplicities after division by twelve are
\[
                    \begin{array}{c|ccc}
                        j&0&1&2\\ \hline
                        \text{multiplicity}&1&p-1&p^2
                    \end{array} .                                  \tag{5}
\]
Here is a verification with no restriction on \(v_p(n)\). Locally the integral quaternion order is the split matrix ring over \(\mathbf Z_p\). Indeed the unramified quadratic order acts by multiplication on itself and the extra quaternion generator can act by conjugation times a unit of norm \(-1\). Reduction gives the full endomorphism ring, hence the integral identification. Images of the primitive \(R\)'s modulo \(p^2\) run through all free lines, twelve times each. This is the kernel count of R1570 applied to \(R^\dagger\). Equivalently in the displayed two-coordinate matrices the lines are the isotropic graphs of norm-minus-one slope. The split description follows by scalar extension to the unramified quadratic ring, or by the bijection of primitive left image lattices with the \(p(p+1)\) lines and the twelve unit choices in the graph count.

The only possible \(Q\) is \(p^{j-2}R^\dagger Z\). For \(j=0\) the image of \(Z\bmod p^2\) determines one line, and divisibility of \(Q\) by \(p\) is impossible. For \(j=1\) there are \(p\) lifts of the required line modulo \(p\). One is the image of \(Z\bmod p^2\) and gives a nonprimitive \(Q\). For \(j=2\) all lines are allowed except the \(p\) lifts of the image of \(Z\bmod p\). These images are free lines at the precisions used since \(L\ge3\) and \(Z\) is primitive. Integrality away from \(p\) is automatic. This proves (5). The weights are \(w_{pc}(Z),w_c(Z),w_{c/p}(Z)\) respectively, and \(l(RQ)=l(Z)\). Adding the first contribution gives (4), including at the middle index the sum \(p+1+p-1=2p\).

## The explicit primitive

Put \(\mathbf b_h=(-p)^{-h}\mathcal T^h\mathbf D\) for \(h\ge1\). Taking \(L=2h\) in (4), multiplying by \(\sigma^h\) and dividing by \((-p)^{h+1}\), gives for \(h\ge2\)
\[
 \mathbf b_{h+1}-2\mathbf b_h+\mathbf b_{h-1}
    =\theta\mathbf R_h,\qquad
 \mathbf R_h=(-1)^{h+1}p^{h-1}\mathcal T^h\mathbf G .               \tag{6}
\]
We used \(U^L\theta=p^L\theta U^L\). Thus
\[
 \mathbf J=\sum_{h\ge2}(h-1)\mathbf R_h,\qquad
                       \mathbf b_1^{\rm seq}-\mathbf b=\theta\mathbf J, \tag{7}
\]
where \(\mathbf b_1^{\rm seq}=(-p)^{-1}\mathcal T\mathbf D\) denotes the entire first vector, distinguished from the component \(b_1\) of the limiting vector. Indeed \(\mathbf R_h\) has valuation at least \(h-3\) on the ordinary affinoid. The finite sum of second differences weighted by \(h-1\) through \(H\) equals
\(\mathbf b_1^{\rm seq}-\mathbf b_H+(H-1)(\mathbf b_{H+1}-\mathbf b_H)\).
Now use (1). Crucially the primitives themselves converge in (7).

For a weight-two cusp expansion \(f\) write
\[
 L_0(f)=\sum_{p^2\nmid n}\frac{[q^n]f}{n}q^n .
\]
For \(\mathbf D\) this is obtained by the ordinary theta calculation with weight \(l(Q)/NQ\) on the unit coordinates with \(v_p(NQ)<2\), extended by zero. For \(\mathbf b\) it too gives a weight-zero function. Indeed for a weight-two ordinary-locus section \(f\) the unit-index primitive \(L_*(f)\) is given in Katz forms by
\[
 L_*(f)=\lim_{j\to\infty}\theta^{(p-1)p^j-1} f,\qquad
 L_0(f)=L_*(f)+p^{-1}V L_*(Uf).
\]
The first formula converges uniformly in expansions by the unit power congruence and the growing exponent at nonunits. The weights \({2(p-1)p^j}\) tend to the trivial character of \(\mathbf Z_p^\times\), so the limit descends to a function by the same expansion principle. Here the ordinary Katz theta operator raises weight by two and acts on expansions by \(q\,d/dq\), as follows from Gauss–Manin with the unit-root splitting, or [Howe, the unipotent circle action, Theorems A and 7.1.1](https://par.nsf.gov/servlets/purl/10300245). For \(\mathbf b\) one also has \(U\mathbf b=-pV\sigma^{-1}\mathbf b\) by the tame CM formula.

Combining (1) and (7) gives the explicit equality
\[
 \boxed{\qquad
  \mathbf D-\mathbf b=\theta\mathbf P,\qquad
  \mathbf P=L_0(\mathbf D-\mathbf b)-p^{-1}V^2\sigma^{-1}\mathbf J .
       \qquad}                                                      \tag{8}
\]
In fact \(U^2(\mathbf D-\mathbf b)=-p\sigma^{-1}\theta\mathbf J\), and \(\theta V^2=p^2 V^2\theta\). This proves (8) at every Fourier index, and hence as differentials by the expansion principle. The function \(\mathbf P\) is normalized to have constant term zero. The argument only needs a fixed bounded loss in norm and makes no division by a conjecturally nonzero coefficient.

## Extension and the full cohomology statement

We include the analytic detail needed in using (8). On a smooth proper curve with good reduction let \(Y\) be the affinoid obtained by removing finitely many open residue disks. If a function \(P\) is analytic on \(Y\) and \(dP\) extends to a strict neighborhood, then \(P\) extends to a possibly smaller strict neighborhood.

Indeed after finite base extension lift the deleted points to disjoint sections \(T_i\), with parameters \(z_i\). Use the formal punctured expansion ring at each section, obtained by completing the localization of the formal power series ring at \(z_i\) in the uniformizer topology, then inverting the uniformizer. An integral function on the formal complement has such expansions by reduction to each finite precision, with negative coefficients tending to zero. For an analytic function on \(Y\) one first scales to make it integral. For a differential extending to an annulus \(\rho<|z_i|<1\) the negative coefficients of its punctured expansion decay exponentially by the annular Laurent bound at any fixed radius between \(\rho\) and one. The expansions agree here by restriction to the punctured formal ring, equivalently by completing Laurent expansions at the outer Gauss valuation. If \(P\) has coefficient \(a_{i,-m}\) for \(z_i^{-m}\), its derivative has coefficient \(-m a_{i,-m}\) for \(z_i^{-m-1}dz_i\). Division by \(m\) preserves exponential decay after increasing the radius slightly.

To make the extension global, fix \(d>2g\), with \(g\) the genus. For every \(m>d\) choose a rational function with its only pole at \(T_i\), prescribed principal part \(z_i^{-m}\) modulo poles of order \(\le d\), integral off that section over the valuation ring. This follows from the vanishing of \(H^1(\mathcal O(dT_i))\) on the special fiber and base change. These functions have norm at most one on \(Y\), and at most \(r^{-m}\) on the added annuli \(|z_i|\ge r\), by their integral expansions. Their sum weighted by \(a_{i,-m}\) converges on a strict neighborhood for \(r<1\) close enough to one. Subtract it from \(P\). The remainder has poles of order at most \(d\) in the formal expansions. At each precision it therefore extends as a section of \(\mathcal O(d\sum T_i)\), after one common scaling. The sections are compatible by uniqueness on the complement, so proper formal functions gives a rational section of this line bundle. This proves the extension assertion.

Apply this to the ordinary locus, removing the supersingular disks, whenever the angular differential is overconvergent as in the linked proof. This includes all sufficiently large \(p\equiv-1\bmod120\). In proper parabolic cohomology we obtain
\[
                         [\mathbf D\,dq/q]=[\mathbf b\,dq/q] .        \tag{9}
\]
Indeed the difference is already exact on a strict neighborhood by (8) and the extension just proved. The right hand side comes from the proper curve, whose cohomology injects into that of the wide open by the residue sequence. Thus the assertion includes every complementary tame summand and the possible Frobenius unit-root space.

For every sufficiently large inert \(p\), even without the strict-neighborhood input, the original finiteness criterion now has a geometric form. If \(F'(0)=0\), the complete finite-depth bounds in [the multiplicative primitive](../notes/2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md) give \(\mathbf b=0\), so (8) makes the entire \(\mathbf D\,dq/q\) exact on the closed ordinary locus. Conversely an analytic primitive there has bounded expansion, forcing \(F'(0)=0\) by (1)–(2) of that proof. In fact the component \(c=1\) suffices in this converse. Indeed along an infinite sequence of \(h\) with \(p^h=1\bmod180\), the normalized coefficient \((-p)^{-h}[q^{p^{2h}}]D_1\) tends to \([q]b_1\) by (1), while a bounded primitive forces the limit to be zero. Thus for the original curve
\[
 \#\Sha(E/\mathbf Q)[p^\infty]<\infty
 \quad\Longleftrightarrow\quad
 D_1\,dq/q\ \text{has no analytic primitive on the closed ordinary locus}.
\]
The fixed tame level and the actual angular input are essential. Showing this failure of exactness for infinitely many primes still requires nonvanishing of the original scalar.
