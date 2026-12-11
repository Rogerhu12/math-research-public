# R1922 — Ordinary sign rigidity and the single missing digit at an anomalous reference prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-ordinary-sign-rigidity-and-the-single-missing-digit-at-an-anomalous-reference-prime.md)。以下保留全部证明正文。

# Ordinary sign rigidity and the single missing digit at an anomalous reference prime

Take the same three centered tables $\Theta_E,\Theta_R,\Theta_{ER}$, $G$, $h$ and mixed coordinates $M_E,M_R,M_{ER}$ as in [the common sign theorem](../notes/2026-12-11-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md), now at a sufficiently large study prime $p$ **split** in $K=\mathbf Q(\sqrt{-3})$. Keep $q,r$ inert and $p\mid\gcd(q+1,r+1)$. Use the [original quartic transfer](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md) for the crossed table. We prove
$$
                \Theta_{ER}\Theta_{ER}^{\iota}
                         =c\,\Theta_E\Theta_R                       \tag{1}
$$
over the entire auxiliary product, with $c$ a unit. This includes the case $p\mid\#R(\mathbf F_p)$. In particular $M_E M_R=uM_{ER}^2\bmod p^h$ for a unit $u$.

Write $b=\min(t,h)$, with $t$ the exponent valuation of the entire usual primary of $E$ as before. Put $\epsilon=1$ at an anomalous reference prime and zero otherwise. We have
$$
 v_p(M_E M_R)\ \ge\
     \min\{h,2\lceil\max(0,b-\epsilon)/2\rceil\}.                   \tag{2}
$$
Valuations of residue classes here are truncated at $h$. If $b<h$, we also have $v_p(M_E M_R)\ge b$. Hence when $M_R$ is a unit we get the full diagonal divisibility by $p^b$ except possibly for $p$ anomalous for $R$ and $b=h$ odd. In this last case we get at least $h-1$ digits, and at $h=1$ the original diagonal square bound gives the full digit. At a nonanomalous study prime the integral factorization and all character tests of [the common integral factor](../notes/2026-12-11-a-common-integral-factor-of-the-robert-and-brandt-arrays-and-one-complete-cyclotomic-trace.md) apply unchanged under the same reference unit hypothesis.

## 1. Ordinary stabilization over the two auxiliary variables

Choose an ordering of the two split primes above $p$ and put $\eta=\Omega(\mathfrak p)$ for the unramified value of the old quartic character. It satisfies $\eta^2=\chi_{-8}(p)=:\chi$. The three arithmetic unit roots are
$$
              \alpha,\qquad \chi\alpha,\qquad \eta^{\pm1}\alpha .
$$
This follows directly from the two CM characters and $\operatorname{AI}_K(\theta_E\Omega^{-1})$. The choice of the unit embedding determines the exponent in the last expression. In particular $\alpha_{ER}^2=\alpha_E\alpha_R$. The three central characters are trivial and each $p$-adjacency has eigenvalue $a_A=\alpha_A+p/\alpha_A$.

At the base vertex on the split apartment take all paths leaving the apartment immediately, with no backtracking. The radius-$j$ endpoints form a torsor for $(\mathbf Z/p^j)^\times=\Delta\times\Gamma_{j-1}$, where $|\Delta|=p-1$. This follows by using primitive lines modulo $p^j$ with both coordinates units. Sum all tame translates, retaining the wild quotient and the two auxiliary quotients, calling the resulting table $A_j$ and the base table $A_0$. Center as before, since the normalizer fixes the base and permutes the departing rays by inversion up to translation.

Let $s\in G$ be the translation of the two auxiliary labels from one horizontal edge. Its inverse comes from the other. In fact the horizontal move has a principal generator in $K$ by class number one. Removing it on the left changes the first labels by the two residue classes, and acts by the original old torus character. Thus the two horizontal multipliers are $L_A,L_A^{-1}$, with
$$
                  L_E=L_R=s,\qquad L_{ER}=\eta^{\pm1}s .
$$
The phase can be read with either Artin convention, using the corresponding $s$. At the first two steps one gets
$$
       A_1=(a_A-L_A-L_A^{-1}) A_0,\qquad
       \operatorname{pr} A_2=a_A A_1-(p-1) A_0.
$$
Thereafter $\operatorname{pr}A_j=a_A A_{j-1}-\operatorname{ver} A_{j-2}$, where transfer repeats the values on the $p$ lifts. The integral ordinary series $F_A$ is the compatible system
$$
      \alpha_A^{-j}\big(A_j-\alpha_A^{-1}\operatorname{ver} A_{j-1}\big),
                                        \qquad j\ge2.
$$
The first two formulas give
$$
        F_A(0)= e_A A_0,\qquad
       e_A=(1-\alpha_A^{-1}L_A)(1-\alpha_A^{-1}L_A^{-1}).           \tag{3}
$$
Here zero means the trivial wild character, leaving both auxiliary coordinates untouched. Indeed the projection at $j=2$ is $\alpha_A^{-1}A_1-(p-1)\alpha_A^{-2}A_0$.

## 2. Residual nonvanishing of the two stabilized mixed series

Use $H$ of Section 2 of the common sign theorem on each rational diagonal. The proof of nonconstancy there needed only inertness of $q,r$, the fixed alphabet and $p\mid q+1,r+1$. It applies on the positive norm component here too. Consider on the directed $p$-edges the function
$$
                       H(y)-\bar\alpha_A^{-1} H(x),                 \tag{4}
$$
where the bar denotes residue and $x$ is the parent of $y$. It is nonconstant on the positive component. Otherwise $H$ would agree at all endpoints of every length-two walk by comparing edges with a common parent. The adjacency at the split prime preserves this component, and the only eigenvectors for the square with eigenvalue $(p+1)^2$ there are constants. Indeed the only norm characters are $1,\chi_K\circ\operatorname{nrd}$, both constant there, and the other eigenvalues before squaring have absolute value at most $2\sqrt p$ by Jacquet–Langlands and Deligne. This proves connectedness for the two-step graph in characteristic zero, hence a statement about equality of values over any field.

Apply [Cornut–Vatsal, Corollary 2.10](https://personal.math.ubc.ca/~vatsal/research/Part2.pdf) as in the common sign proof, taking Iwahori level at $p$ to remember the directed edge. Unit determinant norms remain surjective there. The CM points run along one departing ray with conductors growing to infinity. The rational subgroup among the tame translations again has size six, since a rational representative in $K$ has its ratio to its conjugate in $\mu_6$ when that local ratio is torsion. Those six give equal values by old torus invariance. The other tame cosets have independent choices in the positive component by the theorem, restricting the Galois action at $p$ to principal units and at all other places to units fixing the data. Varying one representative in (4) proves a nonzero full tame sum at some wild label at every sufficiently high level. This is exactly the mixed coefficient of the stabilized array modulo $p$, up to the unit normalization. Both diagonal mixed power series are therefore nonzero after reduction.

## 3. Cancellation of the split-place factors

At a primitive wild character of conductor $p^j$, $j\ge2$, stabilization retains the raw value times $\alpha_A^{-j}$. The local normalized toric factor for the split place is common to the three rows after matching the primitive rank factors. Here is a direct check. Give the unit quotient volume one in the split torus modulo center. At a nonzero valuation $m$ the distance between the test vertex and its translate is $2j+|m|$, independently of the translating unit, since their feet on the apartment differ. Such terms integrate to zero against the primitive character. At valuation zero the unit integral is
$$
                    \frac{1-\phi_A(2)}{(p-1)p^{j-1}},\qquad
             1-\phi_A(2)=\frac{(p+1)^2-a_A^2}{p(p+1)}.
$$
Indeed the only surviving terms are equality and distinct siblings, and the second formula is the spherical adjacency recurrence. The only row-dependent factor in the adjoint normalization is the inverse of
$$
                      (1+p^{-1})^2-a_A^2/p^2 ,
$$
while the primitive ramified local base-change factor is one. This cancels the dependence exactly. Old places are unchanged as in the inert proof, and the two stabilizing scalars in the doubled comparison agree by $\alpha_{ER}^2=\alpha_E\alpha_R$.

Consequently $(F_{ER}F_{ER}^\iota)^2=c_0(F_E F_R^\iota)^2$ for a fixed unit $c_0$. This follows first at doubly ramified auxiliary characters and primitive wild characters, then as a power series by Weierstrass preparation. The zero axes are preserved by stabilization. Divide the series by the auxiliary augmentation variables in the norm quotient as in Section 3 of the common sign theorem. Section 2 supplies the two required nonzero residual series, so reduction forces a single sign across all doubly nontrivial auxiliary characters.

At the trivial wild character the factors in (3) satisfy
$$
                          e_{ER}e_{ER}^\iota=e_E e_R^\iota.        \tag{5}
$$
For either choice of the quartic phases the pair of coefficients of $s$ in the two linear factors across the product is $\{\alpha^{-1},\chi\alpha^{-1}\}$, and the same holds for $s^{-1}$. Each linear factor is nonzero at every finite character since a root of unity cannot be a Frobenius eigenvalue of complex modulus $\sqrt p$. Thus we may cancel (5) over the characteristic-zero group algebra even when the factors are nonunits integrally. Applying the diagonal normalizer sign proves (1). All rows in this resulting identity are integral and the scalar was already a unit. Extraction through bidegree $(2,2)$ gives the mixed identity.

## 4. The anomalous reference and its integral correction

Here we use [the two study-prime types, Sections 1 and 2](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md). The study prime for $E$ is nonanomalous by rational three-torsion. For $R$ the integral functional $p\exp^*$ remains available even at an anomalous split prime. In fact over every unramified completion of the auxiliary field the CM idempotents on the $p$-divisible group split it into its height-one connected and étale parts. The idempotents are defined integrally since the CM action extends over good reduction and $p$ splits. The two factors have dimension one and zero in some order, as seen on the tangent space, and the ordinary special fiber gives the indicated types. Every residue point of $p$-power order lifts to a torsion point by the étale summand, using the equivalence for finite étale schemes over a complete unramified integer ring and its residue field. The prime-to-$p$ part lifts as well. Thus the logarithm image is exactly the logarithm of the kernel of reduction, namely $p$ times the integer ring. Unramified trace duality gives integrality of the same functional with no loss.

Retain the study Euler elements in [Kato's imprimitive identity, Proposition 15.9](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143). Their augmentations in this normalization are $\#A(\mathbf F_p)$ for $A=E,R$. Denote them by $J_E,J_R$, allowing the inverse Artin convention. The anomalous reference augmentation has valuation exactly one by Hasse for large $p$. Use the integral arrays $Z_E,Z_R$ formed with $p\exp^*$, and remove the trivial component of $Z_R$ as in Section 1 of the common integral factor proof. This is still integral because the two deleted auxiliary factors still contribute at least $k_q+k_r$ digits, and retaining the reference study factor introduces no denominator. The resulting $Z_R^*$ has the same mixed coefficient $z_R$ modulo $p^h$. The two zero axes now hold exactly for $Z_E,Z_R^*$.

In the crossed comparison multiply through by $J_E J_R^\iota$ before taking mixed coefficients. The imprimitive factors at $p$ are thereby included on both sides, so no inverse of a nonunit is used. The same operation on the reference diagonal with $J_R J_R^\iota$ gives, up to units,
$$
         p^\epsilon M_{ER}^2=u_1 z_E z_R,\qquad
         p^{2\epsilon} M_R^2=u_2 z_R^2 \pmod{p^h}.                \tag{6}
$$
Indeed these comparisons hold at doubly nontrivial characters by the period identities, and at the other characters both sides vanish after the trivial correction. In either product the zero axes allow the additional group ring multipliers to be evaluated at augmentation. These are the two mixed coordinates of the actual Robert arrays, using coefficientwise inversion of group variables on the second factor without any new field conjugation.

The full derivative vanishing gives $z_E=0\bmod p^b$. Thus $2v_p(M_{ER})\ge b-\epsilon$, proving (2) from (1). If $\epsilon=1$ and $h\ge2$, the second identity in (6) gives $p\mid z_R$. Inserting it in the first recovers the full bound when $b<h$. For $\epsilon=0$ both study Euler elements are units in the integral group ring and the entire common factor argument applies, with (1) in place of the inert comparison. This finishes the proof. It does not require a density assumption about anomalous primes or prove that the original diagonal coordinate is nonzero for infinitely many study primes.
