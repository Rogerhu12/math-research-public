# R3297 — Two parallel progressions of split primes give arbitrary scalar multiples of the full integral idempotent and the true winding ideal

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-parallel-progressions-of-split-primes-give-arbitrary-scalar-multiples-of-the-full-integral-idempotent-and-the-true-winding-ideal.md)。以下保留全部证明正文。

# Two parallel progressions of split primes give arbitrary scalar multiples of the full integral idempotent and the true winding ideal

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$. Let $\mathcal P$ be any finite set of sufficiently large split primes. Choose $b_p\ge1$ and take any finite list of levels $ND$ with $D$ squarefree prime to $N\prod_{p\in\mathcal P}p$. Fix any length $l\ge1$, modulus $A\ge1$, and **arbitrary** array
$$
              x_{pj}\in\mathbf Z/p^{b_p},\qquad
            p\in\mathcal P,\quad 0\le j<l.
$$
There are two arithmetic progressions of good split primes
$$
             n_{i,k}=a_i+kd,\qquad i=0,1,\quad 0\le k<324l,
$$
with $A\mid d$, all primes distinct and $1\bmod\prod p^{b_p}$, giving
$$
  \sum_{i=0}^1\sum_{k=0}^{323}(-1)^k T_{n_{i,324j+k}}
              =x_{pj} e_{E,p}\pmod {p^{b_p}}                         \tag{1}
$$
simultaneously in the integral good Hecke algebras at the listed levels, including old and Eisenstein systems. Here $e_{E,p}$ projects to the whole residual system of $E$. The common difference can be arbitrarily large. For fixed data, there are $\gg X^3/(\log X)^{648l}$ such triples $(a_0,a_1,d)$ with all primes in $[X,2X]$, for all sufficiently large $X$.

On a [common double level](../notes/2026-12-13-many-study-primes-share-one-double-steinberg-level-with-a-product-density-and-one-integral-winding-quotient.md) put $b_p=2a_p$ for the chosen depths $a_p\ge2$, and keep the paths $W,Y^\circ$ of the [integral intersection calculation](../notes/2026-12-13-a-uniform-integral-intersection-of-eight-and-a-real-lower-bound-for-the-simultaneous-resolvents-on-growing-levels.md). Define just one integer sequence
$$
                      f_M(n)=\langle T_n W,Y^\circ\rangle .
$$
As the scalar array varies, the resulting $l$ alternating block sums of $f_M$ on the above progressions run through precisely
$$
       \left(\prod_{p\in\mathcal P}p^{\min(s_p,2a_p)}
                          (\mathbf Z/p^{2a_p})\right)^l,\qquad
                    s_p=\ell\Sha(E/\mathbf Q)[p^{a_p}].               \tag{2}
$$
This assertion concerns the progressions realizing (1), with the scalar allowed to vary, not every pair of progressions. In particular the local alphabet size is exactly $p^{(2a_p-s_p)_+}$. Any nonconstant word at that prime proves finiteness of its entire usual primary group. Formula (1) also applies to the sixteen four-inert norm series with the *same* scalar in each sign.

## Two abelian restrictions suffice

Use the notation and the residual classification of the [fifty-four pair theorem](../notes/2026-12-13-fifty-four-pairs-of-split-primes-present-the-entire-old-residual-idempotent-to-every-precision-on-all-the-moving-levels.md). The ring class group $H$ has order $54$ and is inverted by complex conjugation $c$, so $H/H^2$ has order two. We can take the elements $\gamma_h$ there to be trivial on every $E[p]$ at once, since inertia at the study primes supplies the independent two factors and fixes all other marked division fields at the residual level. First take a representative for each of the two cosets. Multiplying it by $[\gamma_{h'},c]$ changes its class in $H$ by $h'^2$, preserves triviality on the marked modules and preserves its image in **every** abelian quotient of $G_{\mathbf Q}$. Thus within either coset all the $\gamma_h$ have a common abelian restriction.

Construct the commutator $\sigma$ there simultaneously as well. Use the product of the study inertias to obtain primitive cubic ratios at every $p$; kill the other inducing quadratic fields in turn and use the perfect projective image argument across the whole finite list. Include every solvable system, all $E[p]$ and the ring class field on the solvable side.

## The trace expansion

Write $\alpha_h=\gamma_h^m$, $\beta_h=(\sigma\gamma_h)^m$. Choose $m$ divisible by an arbitrarily large power of every study prime, with $m\equiv1\bmod54$. The limits in the proof of the fifty-four pair theorem still hold for all trace differences simultaneously. On a non-$K$ system the two residual eigenvalue multisets agree, so their lifted powers cancel regardless of the action of $m$ on the roots of unity. In the $K$ family all the residual eigenvalues have orders dividing $54$, so these roots are fixed. At each study prime determinants are one to arbitrary precision. Hence
$$
     \sum_h(\operatorname{tr}\rho(\alpha_h)-\operatorname{tr}\rho(\beta_h))
            \equiv 162\,1_{\rho\ {\rm in\ the\ original\ block}}        \tag{3}
$$
at every characteristic-zero system to the desired scalar precision.

For any commutator $g$ and any matrix $B$ in a two-dimensional representation with $\det\rho(g)=1$, Cayley-Hamilton gives the exact identity
$$
           \operatorname{tr}\rho(Bg)+\operatorname{tr}\rho(Bg^{-1})
                           =\operatorname{tr}\rho(B)\operatorname{tr}\rho(g).
                                                                  \tag{4}
$$
Thus we take $B=\alpha_h$ or $\beta_h$ and invert **only $g$**. The original two abelian restrictions suffice with no order condition, no special representative and no determinant correction. All the classes in each row remain identical after passing to any abelian quotient.

## A common interchange of the ordinary inertia lines

We construct commutators with any required sum of three traces on the entire original block at once. Every primitive cuspidal system in that block is good ordinary at $p$. Indeed nonordinary reduction would give the two niveau-two characters at inertia, incompatible with $E[p]$. In characteristic zero its inertia representation has diagonal characters $\chi_p,1$ in an ordinary triangular basis (Deligne's ordinary local theorem, as in B. Edixhoven, [The weight in Serre's conjectures on modular forms](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html), 1992, §2, and A. Wiles, *On ordinary $\lambda$-adic representations associated to modular forms*, Invent. Math. 94 (1988), Theorem 2). There is no Eisenstein system in this block.

At each $p$ choose one inertia element whose cyclotomic value generates $\mathbf Z_p^\times$ topologically. The closure of its powers supplies an element for every $z_p\in\mathbf Z_p^\times$. On all these systems the matrix of the chosen generator has distinct residual eigenvalues. Therefore it can be diagonalized integrally, and the powers with cyclotomic value $z_p$ have diagonal entries $z_p,1$ in that same basis. Other study inertias act trivially in these representations. Write $I(z)$ for the product across $p$ and put $T=I((-1)_p)$.

In each original system at its study place, $T$ is an involution with distinct diagonal entries and $c$ exchanges its lines residually, by the CM representation. Hence $U=cT$ has determinant one and $U^2\equiv-1$ residually. Also $TUT=U^{-1}$ in these representations. Let $m'$ be a multiple of sufficiently large powers of all study primes with $m'\equiv1\bmod4$. Then $V=U^{m'}$ has $V^2=-1$ to arbitrarily high prescribed precision: the principal part of $-U^2$ is contracted. It follows that $TVT=-V$ to that precision, so $V$ interchanges the two lines to that same precision. Consequently
$$
          \operatorname{tr}\rho([I(z),V])\equiv z_p+z_p^{-1}
$$
on *every* original constituent at $p$, for all $z$ simultaneously. Throughout, group elements denote their images when matrix identities are asserted.

The set of $z+z^{-1}$ in $\mathbf F_p$ for $z\ne0,\pm1$ has size $(p-3)/2$. Three copies sum to the full field by Cauchy-Davenport for $p\ge13$. The derivative $1-z^{-2}$ is a unit at these choices, so Hensel lifting gives any target in $\mathbf Z_p$ as a sum of three such traces. For each $j$ take three commutators $g_{jr}$, $1\le r\le3$, giving the targets $x_{pj}/162$ at all $p$, lifting the scalars arbitrarily. Combining (3) and (4), the $324$ positive and $324$ negative terms for each block are traces at
$$
           \alpha_h g_{jr}^{\pm1},\qquad \beta_h g_{jr}^{\pm1},
$$
respectively. At each $p$ increase all scalar precisions by the exponent of the finite lattice index used in the fifty-four pair theorem. Thus the calculation gives an identity in the integral algebra modulo $p^{b_p}$ once these conjugacy classes have been realized by primes.

## Two progressions

Assign the two cosets of $H^2$ to the two rows. In a given row and block the $27\cdot3\cdot2=162$ positive terms go at the even positions and the same number of negative terms at the odd positions. Use the finite Galois extension recording the representations to all required precisions, $K$, and the cyclotomic field for $A\prod p^{b_p}$. Every prescribed conjugacy class in a row has the same restriction to the maximal abelian subextension, and is trivial on $K$ and on the study cyclotomic factors.

Apply C. Frei and M. Tinková, [Linear constellations in primes with arithmetic restrictions](https://arxiv.org/pdf/2408.17441), Theorem 1.4 (the unconditional Artin-symbol theorem, published [here](https://doi.org/10.1112/mtk.70142)). The forms $a_i+kd$ in three variables have pairwise nonproportional linear parts. For the joint abelian conductor take $d=0$ modulo that conductor and $a_i$ any invertible lift of the common abelian restriction of its row, using Kronecker-Weber. This also imposes $A\mid d$ by including the cyclotomic factor or by enlarging the conductor modulus to a multiple of $A$ in this local condition. At any remaining prime take $d=0,a_0=a_1=1$ locally. The singular product is positive. One may explicitly parameterize $d=A d'$ in the theorem, with the same local witnesses and pairwise nonproportional parts. Take a fixed positive-volume box scaled by $X$ with positive difference, two disjoint ranges in $[X,2X]$ and all entries in their assigned ranges. The resulting weighted asymptotic is $\gg X^3$. Proper prime powers in any one position give $O_l(X^{5/2}(\log X)^{648l+1})$ at most, negligible for the fixed data. Removing the weights proves the assertion and (1).

Finally $e_{E,p}W$ lies on the single saturated positive line with content $p^{s_p}$, and $Y^\circ$ pairs with a primitive generator by a unit. Multiplication by any scalar in (1) therefore gives exactly the local ideal in (2), independently in each block and at each prime. This proves (2). The construction does not ensure that the local alphabet has size greater than one at infinitely many distinct primes.
