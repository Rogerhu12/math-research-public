# R2825 — Primitive unit values above arbitrary split angular markings even when the exterior prime divides the marking order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-primitive-unit-values-above-arbitrary-split-angular-markings-even-when-the-exterior-prime-divides-the-marking-order.md)。以下保留全部证明正文。

# Primitive unit values above arbitrary split angular markings even when the exterior prime divides the marking order

Use the actual fixed old cubic test $f,\Omega$ and the unaveraged downward table of [R2684](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). Let $p$ be a sufficiently large exterior prime of either CM type and fix any place over $p$. Take any finite list of other good split primes $q\ne p$ away from the fixed old data, and at each one any primitive ratio character of conductor $q^{d_q}$, $d_q\ge1$, of order prime to six. Denote their product by $\chi$. The list may be empty. **No regularity at $p$ is needed.** The character order may be divisible by $p$ and the list is not required to be chosen before $p$.

At a further good split $l\ne p$ outside this list, let $\nu$ range over pure wild angular characters of exact conductor $l^m$ and order $l^{m-1}$. Write $T_m(\chi,\nu)$ for the full, unaveraged sum with these markings. For every sufficiently large $m$ there is a $\nu$ with
$$
                         v_p T_m(\chi,\nu)=0 .                          \tag{1}
$$
The threshold on $m$ can depend on all the data. The fixed lower bound on $p$ is independent of the other primes, character orders and depths. Translation to the half-labeled table preserves the assertion. The proof uses only the mod-$p$ test function and CM point equidistribution. It concerns units on the **new** primitive part, without any assumption on the period before adding $l$.

## The fixed test with old units already summed

Use the definite quaternion algebra and old level of R2684; we write $N$ for reduced norm. The maximal order of $K=\mathbf Q(\sqrt{-3})$ has class number one. Thus in the ring class sum of conductor $c\prod q^{d_q}l^m$, with $c$ fixed, one may sum independently over the corresponding local unit quotients by scalar units and principal congruences, dividing by the global unit index. This index is three once $c$ is sufficiently divisible. The angular characters kill global units and the denominator is harmless. Use the same Artin convention throughout, replacing all local characters by their inverses if required.

On the finite adelic definite set average right translates of $f$ over the old torus unit quotient with weights $\Omega$. Also sum this vector with its right translate by $J_3$, the idele equal to $\sqrt{-3}$ at $3$ and one elsewhere. Write $F$ for the resulting integral function. The local character on $J_3$ is one because its square is rational locally and $\Omega$ is cubic and trivial on rational ideles. This extra sum will account for a ratio of $-1$ at $l$. The central character of the definite representation is trivial. All unit sums here can be taken on fixed sufficiently fine quotients, introducing at most fixed factors at the old places.

Keep only the part $F^+$ supported on $\chi_K(N(x))=+1$ for the quadratic character of $K$; shrink the level so this is defined. This part is nonzero in characteristic zero. Indeed the original local torus tests are nonzero, and one can also see this directly from any nonzero odd-order full-support period of R2684. Its torus arguments have positive norm sign since the extra conductor primes split. Inserting $J_3$ doubles the sum: move the global $\sqrt{-3}$ to the left, leaving unit factors elsewhere, with trivial total character (all new ratios are $-1$). Hence this period uses $F^+$. Excluding the divisors of one nonzero fixed coordinate ensures $F^+\ne0$ in the residue field. It is non-Eisenstein there, meaning it does not factor through reduced norm. In fact a norm-one old torus unit acts by a nontrivial cube root on it. For this multiply an old unit where $\Omega$ is nontrivial by the inverse of its conjugate. Its character is squared and remains nontrivial modulo $p$. Such an old unit exists by ramification of the cubic character. The same old eigenproperty persists under all subsequent operations at other places.

## A split local sum cannot annihilate this vector

Suppose $h$ is a nonzero function over the residue field with this old eigenproperty, spherical at $q$ and supported on the positive part. Use coordinates in which the split torus is diagonal and the downward ray of depth $d$ has representatives
$$
             g_d(a)=\begin{pmatrix}q^d&a\\0&1\end{pmatrix},
                          \qquad a\in(\mathbf Z/q^d)^\times.
$$
These are the unit directions, with the chosen ray at $a=1$. They arise by left multiplication by $\operatorname{diag}(a,1)$ up to a right compact factor. Changing the reference unit just gives a character factor. Write $\rho$ for the reduction of the primitive ratio character. We claim
$$
                          \sum_a\rho(a)h(xg_d(a))                       \tag{2}
$$
is not identically zero. Extend the function $w(a)=\rho(a)$ by zero off the units of the additive ring $\mathbf Z/q^d$.

If (2) vanished, all additive translates and unit dilations of $w$ would give the same relation, by changing $x$ by upper unipotents and diagonal units. Over an algebraic closure of the residue field the additive Fourier decomposition is semisimple because $p\ne q$. At least one primitive additive coefficient of $w$ is nonzero. For $d=1$ this follows from nonconstancy, even when $\rho$ is trivial. For $d>1$ the primitive character is nontrivial on the order-$q$ last kernel, which stays nontrivial in reduction, so $w$ does not factor through $\mathbf Z/q^{d-1}$. By the additive projections and unit dilations every primitive additive character then gives a relation. Their span contains every difference of delta functions at entries coinciding modulo $q^{d-1}$, by additive Fourier inversion.

Consequently $h(xg_d(0))=h(xg_d(q^{d-1}))$ for every $x$. This gives right invariance under $n(1/q)$, the upper unipotent of parameter $1/q$. Together with the maximal compact it implies invariance under $\mathrm{SL}_2(\mathbf Q_q)$: the opposite unipotents are also available and the elementary Weyl products give diagonal scaling by $q,q^{-1}$, hence all unipotent parameters. By strong approximation for the norm-one group, split at $q$, this implies factorization through norm, a contradiction. More explicitly, rational norm-one elements are dense away from $q$ and infinity, so at any finite adelic argument one can approximate its conjugate of a norm-one translate away from $q$, using the entire norm-one stabilizer at $q$ and openness elsewhere. This proves (2). Its support still has positive sign since $q$ splits.

Apply this argument successively to get a nonzero $h$ with all the prescribed sums included. It is spherical at $l$. The function
$$
                          h_1(x)=h(x n(1/l))-h(x)                       \tag{3}
$$
is again nonzero by the same strong approximation argument. It is supported on the positive part and is non-Eisenstein by the old norm-one character.

## Forcing a difference on the last wild fiber

Take $g_m=g_m(1)$ at $l$ with $q$ replaced by $l$. In the split torus the tame representatives have ratios in $\mu_{l-1}$. Modulo the **six** global torsion ratios use a set $\mathcal S$ of representatives in $\mu_{l-1}$, embedded as $\operatorname{diag}(t,1)$ at $l$ and one elsewhere. The six arise as follows. The three global unit ratios give identical terms, by the old unit projection and by the other markings of orders prime to six. Changing a ratio by $-1$ corresponds by the global $\sqrt{-3}$ to insertion of $J_3$ above, again with trivial characters elsewhere. This proves that for any principal-unit ratio $v$, the coefficient on the wild group after summing the tame part is, up to a fixed unit, the sum
$$
                  \sum_{\tau\in\mathcal S} h(t_v\tau g_m),
                \qquad t_v=\operatorname{diag}(v,1)\text{ at }l .
$$
If $v$ is multiplied by $1+l^{m-1}$, $m\ge2$, the difference is this same sum with $h_1$ in place of $h$. Indeed $g_m^{-1}t_{1+l^{m-1}}g_m$ equals $n(1/l)$ times a diagonal unit. The old unit quotient and the other split sums have already been taken before this difference.

Apply [Burungale–He–Tian–Ye, Theorem 4.1 and the proof of Proposition 4.5(b)](https://arxiv.org/pdf/2508.19706) to the functions in (3). We detail the independence used here. The elements of $\mathcal S$ are distinct modulo the ideles away from $l$, global $K^\times$ and scalar $\mathbf Q_l^\times$: if the ratio of two arose from $a/\bar a$ for $a\in K^\times$, this algebraic number would be a root of unity in $K$ and thus in $\mu_6$. Take a sufficiently small fixed open compact level fixing $h_1$ with norm in the kernel of $\chi_K$. The points $g_m$ lie in one local quaternion orbit and escape finite sets in the CM quotient since their local torus conductor tends to infinity. The theorem gives the full product of fibers of the reduced norm for the simultaneous translates, as the left torus units vary, for all large $m$.

In this application the accessible norm signs are positive. To see the needed norm condition directly, norms of local torus units give all scalar units away from $3$ and the index-two norm units at $3$. Every finite idele norm class modulo positive rational numbers has a unit representative. Thus the orbit of these units gives the full positive part on reduced norms, since $l$ splits. Choose two arguments on this part with equal norm and unequal $h_1$ values, possible by the old norm-one unit. In the product of norm fibers, vary only the first entry between these arguments, keeping the other entries fixed as in Proposition 4.5. The simultaneous sum of $h_1$ is nonzero for at least one translate by an adelic torus unit. The factors away from $l$ merely multiply the sum by a common nonzero scalar: at marked primes this is the character eigenproperty of (2), at old places that of $F$, and elsewhere sphericity. At $l$ a tame factor permutes the representatives up to the six identifications just proved, also valid for $h_1$ since the last-fiber difference commutes with tame multiplication on the left. Hence some $v$ gives a nonzero difference of the actual coefficients.

The wild group has order prime to $p$. Fourier inversion shows that a function on it not constant on the last fibers has a nonzero evaluation on a character nontrivial on the last kernel, hence of exact conductor $l^m$. This proves (1). No claim of nonvanishing on the original trivial angle follows from the new wild coefficients.
