# R1951 — A common integral marked moment for a power-sized product of study primes at the same split conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-common-integral-marked-moment-for-a-power-sized-product-of-study-primes-at-the-same-split-conductor.md)。以下保留全部证明正文。

# A common integral marked moment for a power-sized product of study primes at the same split conductor

Let \(E:y^2=x^3+225\), \(K=\mathbf Q(\omega)\), \(\mathcal O=\mathbf Z[\omega]\). Throughout this note \(\ell\) is the rational norm of an oriented split auxiliary prime \((\pi)\); \(p\) denotes a study prime. Fixed primes of bad reduction, ramification and normalization are omitted. We keep both complex multiplication orientations available, and all of the primitive conductor-90 marks.

## Incidence on the same conductor

Fix \(0<a<b<1/2\). Let \(\mathcal P\) consist of all sufficiently large primes or the primes in a fixed union of reduced classes modulo a fixed integer \(m\). Write \(\delta\) for their prime density. For \(X<\ell\le 2X\) split in \(K\), count \(X^a<p\le X^b\) in \(\mathcal P\) with \(p\parallel\ell-1\), \(p\nmid\#E(\mathbf F_\ell)\), and with unit mass for the one fixed reference below at **both** auxiliary orientations and **every** place over \(p\). Let \(W_\ell\) be the sum of \(\log p\) for these incidences. Then
\[
 {1\over \#\{\ell\in(X,2X]:\ell\text{ split}\}}\sum_{\ell\ {\rm split}} W_\ell
                  =(\delta(b-a)+o(1))\log X.
\]
In particular a positive proportion of the split conductors have a simultaneous product of such study primes exceeding \(X^\tau\) for each fixed \(\tau<\delta(b-a)\). The density factor is \(1\) when there is no study congruence restriction, \(1/2\) when only the ordinary or only the supersingular class modulo \(3\) is kept, and \(1/24\) for the specific supersingular progression \(-1\bmod90\).

Indeed, before the exclusions, the two conditions on \(\ell\) are simply \(\ell\equiv1\bmod3p\). The prime-counting form of the Bombieri–Vinogradov theorem for the moduli \(3p\), using \(3X^b<X^{1/2}/(\log X)^B\) for each fixed \(B\) eventually, gives the sum
\[
 {\operatorname{Li}(2X)-\operatorname{Li}(X)\over 2}
       \sum_{\substack{X^a<p\le X^b\\ p\in\mathcal P}}{\log p\over p-1}
           +O_A(X(\log X)^{-A}).
\]
The factor \(\log p\) in the error is absorbed by applying the theorem with a larger parameter. The prime number theorem in the fixed study progressions and partial summation give \((\delta(b-a)+o(1))\log X\) for the inner sum. There are asymptotically \((\operatorname{Li}(2X)-\operatorname{Li}(X))/2\) split auxiliaries. The total weight of pairs with \(p^2\mid\ell-1\) is at most \(\sum_p (X/p^2+1)\log p\). [Kedlaya, *Notes on analytic number theory*, statement of the Bombieri–Vinogradov theorem](https://kskedlaya.org/ant/chap-bombieri.html)

For the remaining exclusions, choose the fixed \(K\)-rational function \(V\) of [the complete subgroup trace](../notes/2026-12-11-a-power-saving-for-complete-small-subgroup-traces-and-large-minors-after-the-primary-projection.md). It is obtained by a fixed coefficient trace from the order-11 reference, with \(V(O)=1\) and nonzero marked cusp period. The exact distribution of the reduced zeta function gives
\[
       6\mu_\pi(V)=\pi c_{\pi\bmod 11}-1 .
\]
In fact \(c_{\pi\bmod11}\) is the same fixed coefficient trace of the sum of the weights times \(Z(\pi A)\) over the original order-11 orbit. It takes values in a finite subset of \(K\): it depends only on the indicated residue, and the whole kernel sum and \(\pi\) lie in \(K\). If a value is zero it causes no exclusion. Discard the fixed primes dividing denominators or nonzero numerators of these constants. Likewise \(\psi_{225}((\pi))=\pi\) times a sixth root of unity from the genuine old marking.

The excluded elements \(\pi\) of norm in \((X,2X]\) consequently lie in \(O(1)\) classes of \(\mathcal O/p\mathcal O\) for each \(p\). For an inert \(p\) this follows immediately from nonunit mass or \(\psi_{225}((\pi))\equiv1\); the other eigenvalue gives the conjugate class. For a split \(p\) it is important here that \(\ell\equiv1\bmod p\). Writing the pair of residues of \(\pi\) as \((r,s)\), one has \(rs=1\). Either a vanishing Euler factor or a nonunit mass fixes one of \(r,s\); hence it fixes the pair. This also treats the other auxiliary orientation and either place of \(K\). Multiplying the generator by any of the six units only enlarges the fixed bound on the number of classes. The number of points in one class meeting the disk \(|\pi|\le\sqrt{2X}\) is \(O(X/p^2+\sqrt X/p+1)\), by a fundamental parallelogram of side \(O(p)\). The total weighted cost of all exclusions is therefore
\[
 \ll \sum_{X^a<p\le X^b}(X/p^2+\sqrt X/p+1)\log p
       \ll X^{1-a}\log X+\sqrt X(\log X)^2+X^b\log X
       =o(X/\log X).
\]
All these bounds apply without any Chebotarev error for a varying field. Finally \(0\le W_\ell\le\log(2X)\), because the product divides \(\ell-1\). This proves the positive-proportion assertion.

## What the product divides in the original marked column

Let \(D=(\mathcal O/\pi)^\times/\mu_6\), \(N=(\ell-1)/6\). Choose one generator \(g\) of this entire group for each \(\ell,\pi\); the choice is fixed before selecting any of the study primes. Let \(G\) be the full original marked function. Define
\[
 A_i={6D_0\over\pi}C_\pi(g^i),\qquad
 C_\pi(u)={1\over6}\sum_{P\in E[\pi]}V(P)G([u]P),\qquad 0\le i<N .
\]
The fixed positive integer \(D_0\) of the complete marked cocycle makes all \(A_i\) elements of \(\mathcal O\). To recall the two independent points behind this assertion, the Galois action over \(K\) permutes the whole kernel and commutes with its \(\mathcal O\)-action. The expression is therefore in \(K\) for both orientations, with all 648 primitive marks retained. On the other hand the translated cocycle expresses \(6C_\pi(u)/\pi\) as an integral linear combination of a fixed finite list of its generator values at the old states. The intersection of this finitely generated abelian group with \(K\) has a fixed integer denominator. The reference coefficient trace is fixed once over \(K\), and no subsum from the variable division field is descended separately. [The integral convolution and translated Bianchi cocycle](../notes/2026-12-11-an-integral-convolution-unit-and-the-translated-bianchi-cocycle-for-the-entire-marked-central-column.md)

For \(0\le t\le3\) form the same Eisenstein integers \(B_t=\sum_{i=0}^{N-1}\binom it A_i\) for all \(p\) dividing \(N\). Under the hypothesis that the usual primary component of \(\Sha(E/\mathbf Q)\) is infinite for all sufficiently large study primes in \(\mathcal P\), the simultaneous divisor is
\[
             \prod_{p\ {\rm counted\ in}\ W_\ell} p
                         \quad\bigm|\quad B_t\quad\text{in }\mathcal O,\qquad 0\le t\le3 .
\]
Indeed the full first-division equivalence at the admissible conductor \(\ell\) gives the vanishing of all the first four coefficients of the original single-axis marked column modulo \(p\); the opposite Euler factor is a unit. Multiplication by the actual inverted reference column is the exact kernel convolution displayed above and its augmentation is a unit at every retained place. The factor \(6D_0/\pi\) is a unit after the fixed exceptions. Under the quotient logarithm sending \(g\) to \(1\), \(\binom it\bmod p\) is unchanged on every congruence class \(i\bmod p\) since \(p>3\). Thus these are precisely the coefficients of the full pushforward, including all the complementary subgroup elements, at both study places if \(p\) splits. Distinct rational primes give relatively prime ideals. [The equivalence on the entire first division scheme](../notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)

The normalization of the multiplicative index incurs a real cost. The exact integer exponents range to \(N-1\), and \(\binom it\ll_t N^t\). The proved Euclidean word estimate on the same full marked column is \(\sum_i |A_i|\ll \ell\log(2\ell)\). Hence \(|B_t|\ll_t \ell^{t+1}\log(2\ell)\) in either embedding. In particular the power-sized simultaneous divisor is a statement about the same actual algebraic integer; this estimate alone does not imply that a nonzero quadratic moment has smaller absolute value than that divisor.

## Frobenius-generating and split quotient cases

There is also a simultaneous qualitative statement with the stricter requirement that arithmetic Frobenius generate the study quotient. Restrict now to auxiliary ideals with generator \(\pi\equiv1\bmod990\mathcal O\) and study primes \(p\equiv-1\bmod90\). For any fixed list of distinct such \(p\) and integers \(j_p\ge1\), the following three requirements, imposed at every listed \(p\), have joint relative density
\[
                 \prod_p {p-1\over (p+1)p^{j_p}}
\]
inside the fixed auxiliary ray: \(p^{j_p}\parallel\ell-1\), nonanomaly, and \(-p\) is not a \(p\)-th power in \(\mathbf F_\ell^\times\). The third requirement makes the action on the cyclic \(p^{j_p}\) quotient transitive. The entire \(p'\) trace is still used. Here prime ideals of degree two have density zero among the prime ideals of \(K\); counting oriented split primes on this conjugation-stable ray gives the same relative density.

To verify the formula, the fixed old generator removes the six-unit ambiguity, so the reductions modulo the coprime \(p^{j_p+1}\) are independent uniform units by the ray class theorem and the Chinese remainder theorem. At an inert unramified study prime the norm surjects onto \((\mathbf Z/p^{j_p+1})^\times\), so the probability that its value is \(1\bmod p^{j_p}\) but not \(1\bmod p^{j_p+1}\) is \(p^{-j_p}\). In that fiber the residual norm-one group has \(p+1\) elements. Nonanomaly excludes precisely the identity, and the fixed reference has mass \((\pi-1)/6\). Finally \(K(\mu_p,\sqrt[p]{-p})/K\) has maximal abelian subfield \(K(\mu_p)\). The radical has degree \(p\) there because \(-p\) has valuation \(p-1\), and the cyclotomic group acts nontrivially on its cyclic radical subgroup. Its commutator is exactly the radical subgroup. Over the joint abelian ray field, containing all the relevant \(\mu_p\), these radical extensions still have their full distinct prime degrees and are jointly independent. For \(\ell\equiv1\bmod p\) the identity Frobenius in that final radical is precisely the excluded \(p\)-th power test. Chebotarev therefore contributes the factor \((p-1)/p\) for each \(p\).

Taking \(j_p=1\), the sum of these single-prime probabilities diverges on the indicated study progression. Independence for every finite list implies that for every fixed \(k\), the relative density in the old auxiliary ray of conductors having at least \(k\) such study divisors is one: the variance of the count from any finite list is at most its mean, which tends to infinity with the list. This qualitative statement does not impose a size bound on these \(k\) divisors as a function of \(\ell\). Conversely, the power-sized product in the first part allows both possible Frobenius actions in the mod-\(p\) quotient.

For a single prime \(p>X^{1/2+\epsilon}\) dividing \(\ell-1\), failure of the Frobenius requirement has a useful elementary exceptional-set bound. Put \(m=(\ell-1)/p\). Since \(-p=m^{-1}\) in \(\mathbf F_\ell^\times\), failure implies \(\ell\mid m^m-1\). Here \(m>1\) at odd primes \(\ell,p\), and \(m\le2X^{1/2-\epsilon}\). For each fixed \(m\) the number of possible prime divisors in \((X,2X]\) is at most \(m\log m/\log X\). Summation yields \(O_\epsilon(X^{1-2\epsilon})\) such conductors. Thus a large study factor, when present, does generate the true quotient outside this exceptional set. This last assertion does not require or imply a lower bound for the incidence of such large factors in a specified pair of progressions.

## A transitive quotient beyond the square root on a positive proportion of split conductors

Without restricting the study congruence class, a positive lower proportion of split \(\ell\in(X,2X]\) have an admissible \(p>X^{3/5}\) with the same fixed reference a unit everywhere and with the degree-\(p\) primary quotient a field at at least one actual study place. More generally one may replace \(3/5\) by any fixed \(\theta>1/2\) satisfying \(2\log(1/(2(1-\theta)))<1/2\).

Indeed count \(\log(\ell-1)\) over split \(\ell\), with total \((1+o(1))X/2\). All higher prime powers \(p^e\mid\ell-1,\ e\ge2\), contribute \(o(X)\) with weight \(\log p\) per power. For \(p^e\le X^{1/4}\), the interval Brun–Titchmarsh bound gives \(O(X/\log X)\) for their total, since \(\sum_{p,e\ge2}\log p/\phi(p^e)\) converges. For \(X^{1/4}<p^e\le2X\) use \(X/p^e+1\); here the tail of the convergent sum tends to zero and the number of powers is \(O(\sqrt X\log X)\). First powers up to \(Y=\sqrt X/(\log X)^B\) contribute \((1/2+o(1))X/2\), by the previous Bombieri–Vinogradov argument, now starting at \(p=5\) and choosing \(B\) sufficiently large for moduli \(3p\). Fixed smaller primes cost \(o(X)\). On \(Y<p\le X^\theta\) use
\[
 \#\{\ell\in(X,2X]:\ell\equiv1\bmod 3p\}
 \le {2X\over2(p-1)\log(X/(3p))}.
\]
On division by \(X/2\) the resulting upper bound tends to \(2\int_{1/2}^{\theta}dt/(1-t)\), by the prime number theorem and partial summation. At \(\theta=3/5\) there remains the strictly positive lower fraction \(1/2-2\log(5/4)\) of the total logarithmic mass contributed by \(p>X^\theta\). Each \(\ell\) contributes at most \(\log(2X)\), so these \(\ell\) form a positive proportion. There is at most one such prime factor and \(p\parallel\ell-1\). [Montgomery and Vaughan, *The large sieve*, Theorem 2](https://doi.org/10.1112/S0025579300004708)

At a possible anomalous \(\ell\), norm one in \(\mathcal O/p\) forces both coordinates of the physical eigenvalue to be one in the split case, and forces that eigenvalue to be one in the inert case as well. Therefore \(p^2\mid\#E(\mathbf F_\ell)\); the Hasse bound makes this impossible in the stated range for large \(X\). A failed reference at either study place implies
\[
       \operatorname{Tr}_{K/\mathbf Q}(\pi c)=N_{K/\mathbf Q}(c)+1\bmod p
\]
with \(c\ne0\) in the preceding fixed finite set: take the norm of \(\pi c-1\) and use \(\ell\equiv1\bmod p\). After fixed denominators are cleared, the absolute value of this difference is \(O(\sqrt X)\). Hence vanishing modulo \(p>X^\theta\) forces exact equality. Its solutions are on a fixed affine line in the two-dimensional Eisenstein lattice, giving only \(O(\sqrt X)\) exceptional conductors in both orientations altogether. The preceding \(m^m-1\) bound deletes another \(O(X^{2-2\theta})\) conductors.

For an inert study prime the geometric marking has arithmetic \(p^2\)-power Frobenius \([-p]\) over its residue field. Its action generates the primary quotient of order \(p\) by the non-power conclusion. For a split study prime the two local Frobenius eigenvalues on the prime-to-\(p\) torsion over \(K\) are \(\psi_{225}(\mathfrak p)\) and its conjugate, of product \(p\). As \(p\) is odd, the non-power test holds for \(p\) whenever it holds for \(-p\) in the auxiliary residue field. Consequently at least one of these two *actual* actions is a generator of the primary quotient. A sixth-root change of marking does not affect the test. In each case, over the indicated study residue field the degree-\(p\) quotient is one Artin–Schreier field. The coefficient in it is the sum over the full complementary subgroup; the four old-pole trace identities apply to that sum. A rank bound proved only above the two-thirds threshold does not follow on this three-fifths range.

For precision, let \(k\) denote \(\mathbf F_p\) or \(\mathbf F_{p^2}\) at the selected study place, let \(A=k[X]/\prod_{a\in D}(X-S([a]P))\), and let \(\lambda:D\to\mathbf F_p\) be the quotient logarithm. Its kernel is \(H'\). The unramified field containing the original \(S\)-coordinates may have degree divisible by a nontrivial prime-to-\(p\) factor. On the \(p\) geometric cosets, arithmetic \(k\)-Frobenius acts by translation by the nonzero \(c=\lambda(\psi_{225}(\mathfrak p))\) at a split place, or by \(c=\lambda(-p)\) at an inert place. If \(\sigma\) is the \(\#k\)-power Frobenius, take \(z\in k_p\), the degree-\(p\) extension of \(k\), with \(\sigma z-z=c\). The function \(Y(S([a]P))=z+\lambda(a)\) on geometric nodes descends to \(A^{H'}\), because its values have the correct Frobenius permutation. They distinguish the cosets, so \(A^{H'}=k[Y]\cong k_p\). With \(G'=\operatorname{Tr}_{A/A^{H'}}G\), equal to the sum over every geometric fiber, the true moments are exactly
\[
 \sum_{a\in D}\binom{\lambda(a)}i G(S([a]P))
    = \sum_{s=0}^i \binom{-z}{i-s}\operatorname{Tr}_{k_p/k}
                            \left(\binom Ys G'\right),\qquad 0\le i\le3 .
\]
Only the quotient labels and the full fiber traces belong to \(k_p\). The formula allows all original division-point nodes to be evaluated in their own, possibly larger, étale splitting field.