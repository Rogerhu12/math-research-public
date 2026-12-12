# R2398 — Sharp cubic inertia at five for small point fields on the actual Selmer coverings

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-sharp-cubic-inertia-at-five-for-small-point-fields-on-the-actual-selmer-coverings.md)。以下保留全部证明正文。

# Sharp cubic inertia at five for small point fields on the actual Selmer coverings

Let $E:y^2=x^3+225$, let $k$ be $\mathbf Q$ or $K=\mathbf Q(\sqrt{-3})$, and let $v$ be its unique place over $5$. The completion $k_v/\mathbf Q_5$ is unramified. Consider an actual locally soluble covering $\pi:C\to E$ for an endomorphism $\phi$ of $E$ defined over $k$. Put $a=\deg\phi$. Given a closed point $P$ of $C$, write $D=k(P)$, $d=[D:k]$, and $Q=\pi(P)$. For each integer $T\ge1$ put
$$
 m_T=\sum_{\substack{w\mid v\\e(w/v)\le T,\;3\nmid e(w/v)}}e(w/v)f(w/v),
 \qquad
 B=4\,\frac{\widehat h(Q)}a+
       \frac{\tfrac12\log d+16/5}{d}.
$$
There is an unconditional inequality
$$
             m_T^2-3m_T\ \le\ \frac{9T}{\log5}\,d^2B.                 \tag{1}
$$
It applies to any point field representing the actual lift by Kummer over that field, by taking $P$ above $Q$. In particular this applies directly with $k(P)=k(Q)$ whenever the point $Q$ generates the field over which its Kummer class equals the prescribed class.

If $\widehat h(Q)/a\ll\log(2d)/d$, (1) implies
$$
 m_T\ll1+\sqrt{Td\log(2d)},\qquad
 v(\mathfrak d_{D/k})\ \ge\ \frac23 d-O(\sqrt{d\log(2d)}).          \tag{2}
$$
Here $\mathfrak d_{D/k}$ is the relative discriminant ideal, with $v(5)=1$. The upper-height hypothesis holds for all three rows of [the full symmetric point field construction](../notes/2026-12-12-full-symmetric-point-fields-of-prescribed-degree-and-polynomial-root-discriminant-for-every-usual-selmer-lift.md). The constant $2/3$ is optimal in each row, over the original ground field and for every usual lift. One can simultaneously prescribe the exact tame inertia type at $5$
$$
                   (1)(3)^{(d-1)/3}                                  \tag{3}
$$
and retain the stated symmetric group, degree, small height and polynomial root discriminant. Its discriminant exponent at $v$ is $2(d-1)/3$. For a finite list the same condition can be imposed on each member of the jointly disjoint construction. The joint inertia then has order exactly three, independently of the list length.

## Discrepancy on a twisted orbit

Choose a geometric point $P_*$ above $O$ and identify $C_{\bar k}$ with $E_{\bar k}$ using $P_*$. In these coordinates $\pi$ is $\phi$ and the conjugates $P_1,\ldots,P_d$ correspond to $d$ distinct points $X_1,\ldots,X_d$. They have common canonical height $\widehat h(Q)/a$. For each $\sigma\in G_k$, the set of $\sigma X_i$ is the original set translated by one point of $\ker\phi$. Indeed the two choices of covering origin are $P_*$ and $\sigma P_*$. In particular **all the differences**, counted as an ordered multiset, are permuted under the original Galois group.

Baker and Petsche's Theorem 8 bounds the global discrepancy of $Z=\{X_i\}$ above by $B$, using $h(j_E)=0$. The local discrepancies are nonnegative. At a place over $5$, on the good model they equal
$$
                     \frac1{d^2}\sum_{i\ne j}\lambda_v(X_i-X_j).
$$
This expression has the same value at every place over $v$ in any sufficiently large finite Galois field containing the points and a good model. The difference multiset is stable even when $Z$ itself moves by translation. The total weight of these places is $[k_v:\mathbf Q_5]/[k:\mathbf Q]=1$. Consequently the displayed local quantity is at most $B$. This argument explains the minor change needed to apply the usual orbit inequality to a torsor. It uses neither the discriminant of a splitting field of the twist nor the dimension of the space of global sections.

[M. Baker and C. Petsche, *Global discrepancy and small points on elliptic curves*, §§3–4, Theorem 8 and the comparison following it.](https://arxiv.org/pdf/math/0507228)

## Three residue classes

Write $u^3=5$. Over the maximal unramified extension of $k_v$ adjoin $u$ and put $X=x/u^2$, $Y=y/5$. The resulting equation $Y^2=X^3+9$ has good reduction. The order-three quotient of inertia acts on its special fiber through $(X,Y)\mapsto(\zeta_3 X,Y)$ up to choice of generator. The three fixed points are $O$ and $(0,\pm3)$, all distinct in characteristic five. They lift to points of $E(k_v)$, namely $O$ and $(0,\pm15)$ in the original model.

Local solubility gives $P_0\in C(k_v)$. Translating by $P_0$ identifies the local torsor with $E$, preserving differences. Thus a local embedding counted by $m_T$ gives a point on $E$ over a field $L/k_v$ of ramification index $e\le T$ with $3\nmid e$. The image of its inertia subgroup in the cubic quotient is all of that quotient, since its index in the ground inertia group is $e$. Its geometric reduction lies at one of the three fixed points. If it differs from the chosen lift of that point, its difference from the lift is formal and the valuation of a formal parameter is at least $1/(3e)$, since $L(u)/k_v$ has ramification index at most $3e$. A point equal to the lift has infinite contact with that lift. For two distinct points in the same one of the three groups, the formal group law gives contact at least $1/(3T)$. Measuring contact against the rational lift avoids any loss from a compositum of two variable local fields.

Let $m_1',m_2',m_3'$ count the three groups. Using the good reduction local Néron formula and the normalization $|5|=1/5$ gives
$$
 d^2 B\ \ge\
 \frac{\log5}{3T}\sum_{i=1}^3 m_i'(m_i'-1)
 \ \ge\ \frac{\log5}{3T}\left(\frac{m_T^2}{3}-m_T\right).
$$
This proves (1). The exponent of the different of a local extension is at least $e-1$. Since $e=1,2$ are precisely the indices below three and there are $m_2$ embeddings of these types,
$$
 v(\mathfrak d_{D/k})\ge \sum_{w\mid v}f_w(e_w-1)
              \ge\frac23(d-m_2).
$$
This proves (2).

One consequence for the normal closure $M$ is that its local ramification index $b=e(M_v/k_v)$ must either be divisible by three or satisfy
$$
                b\ \ge\ \frac{\log5}{9B}(1-3/d)                     \tag{4}
$$
when $d>3$. In the second case take $T=b$ and $m_b=d$. Under the small-height hypothesis the latter alternative requires $b\gg d/\log(2d)$. In particular a quadratic extension, regardless of its discriminant elsewhere, cannot kill all the inertia of these small normal closures for sufficiently large $d$. This distinguishes the original base from the fixed good reduction extension in [the squarefree discriminant construction](../notes/2026-12-12-squarefree-relative-discriminants-for-small-symmetric-fields-splitting-the-actual-isogeny-class.md).

## Sections attaining the constant

Take the study levels of the symmetric point field construction, so $n$ is a product of powers of sufficiently large split primes. All three prescribed degrees are $1$ modulo $3$. We may discard a fixed finite set of primes dividing the order of $E(k_v)$ modulo its open pro-$5$ subgroup. Then $[n]$ acts surjectively on $E(k_v)$, as does either CM factor of $[n]$ when applicable. The local usual finite lift is zero, so one can now choose a local covering origin above $O$ over $k_v$. In this identification the line of sections of degree $d$ used in the symmetric point construction is $\mathcal O(d[O])$. For the natural line this follows by summing the odd order kernel of $\phi$. For the minimal degree-$n$ line the obstruction-theoretic construction starts with the translated class $n[O]$ and this trivialization uses the actual zero of the local coefficient cocycle. Changing the chosen origin by a kernel point for $[n]$ preserves that class.

Let $r=(d-1)/3$. Take a monic integral polynomial $F(Z)$ of degree $r$ with separable reduction over the residue field and no zeros at $\pm3$. An irreducible of the specified degree works for $r>1$; a linear factor avoiding the two values works for $r=1$. The rational function $F(y/5)$ is a $k_v$-section of $\mathcal O(d[O])$. Over the cubic good model its reduction as a section has divisor
$$
                       [O]+\sum_{F(b)=0}\operatorname{div}_0(Y-b).
$$
The pole order of $F(Y)$ at $O$ is $3r$. Every finite fiber in this formula has three distinct points because $b\ne\pm3$, and the fibers are disjoint. Its reduction is geometrically reduced. Inertia fixes the point at $O$ and rotates each of the $r$ triples transitively.

To impose this behavior in the original integral lattice, work at a place above $v$ of the fixed good reduction Galois field used in the short-section argument, enlarging it once to include the displayed cubic good field if needed. The good model, in local covering coordinates, is the smooth elliptic model. The integral line on it and the extension of $\mathcal O(d[O])$ differ, after choice of their identified generic line, by a vertical divisor. Indeed the smooth special fiber is geometrically integral. This changes all section valuations by a common scalar. Multiply the local section $F(y/5)$ by an integral power of $5$ (possibly negative), so that the minimum vertical valuation of the resulting section at the chosen place is in $[0,1)$ with $v(5)=1$. The same normalization holds at conjugate places because the generic section and descent data are defined over $k_v$. The section belongs to the local invariant lattice. Prescribing its residue modulo $25$ times that lattice preserves the reduced divisor above: every perturbation has vertical valuation at least $2$, strictly greater than the normalized minimum. This uses the lattice of invariant integral sections, whose localization is the local invariant lattice by flat base change. Equivalently a fixed finite trace-descent index can be absorbed into the modulus.

The symmetric point construction permits any fixed such congruence along with its three good-prime prescriptions. Its norm, height and root-discriminant estimates change only by a fixed constant in the logarithms. The residue divisor lifts étale on the good cubic model over the strict henselian base. More precisely, after passing to the strict henselization and adjoining the tame cubic root, the generic section has a model with minimum valuation zero and the prescribed simple zeros. Thus all roots are unramified over that cubic extension, and inertia permutes them exactly as it does on reduction. This gives (3) and tame discriminant exponent $d-(1+r)=2(d-1)/3$. For the point fields of the cited construction $k(P)=k(Q)$, so this is the discriminant of the stated point field. If a larger fixed auxiliary good field was used for the congruence, the same conclusion follows by viewing the perturbed rational section on $\mathcal O(d[O])$ over the displayed cubic field. Geometric reducedness and the normalized reduction survive the faithfully flat valuation ring extension; the only difference of the two lattices there is the vertical scalar.

For a finite list, the added prime is fixed and different from the moving private ramification primes guaranteeing joint disjointness. After maximal unramified base change all local normal fields at $5$ equal the unique tame cubic extension. Their compositum has that same inertia. In particular this simultaneous local marking has bounded order even when the product of the distinct study primes grows. Inequality (1) and the matching construction establish the local cost of small representatives; they do not give an upper bound on the number of independent usual Weil–Châtelet classes.