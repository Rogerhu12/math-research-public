# R3121 — Exactly p plus twelve embeddable prime-degree fields or at least a cubic number at every large ordinary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exactly-p-plus-twelve-embeddable-prime-degree-fields-or-at-least-a-cubic-number-at-every-large-ordinary-prime.md)。以下保留全部证明正文。

# Exactly p plus twelve embeddable prime-degree fields or at least a cubic number at every large ordinary prime

Take $K=\mathbf Q(\sqrt{-3})$, $H=K(\sqrt[4]{-3},\sqrt[3]2,\sqrt[3]3,\sqrt[3]5)$ and any sufficiently large split prime $p$. Choose $\mathfrak p\mid p$ and let $k=K_{\mathfrak p}^{\rm nr}$ as in the [one-radical count](../notes/2026-12-13-counting-metabelian-fields-with-one-local-radical-recovers-the-usual-primary-without-a-prescribed-global-character.md). No condition is imposed on the rational localization index. Define a list of fields of degree $p^b$ over $K$, up to $K$-isomorphism, by the following embedding test.

For arbitrarily large positive integers $h$, the field embeds over $K$ into **some** field $J/K$ of degree $p^n$ such that

* its normal closure $M/K$ is metabelian and tame over 2, with $MH/H$ unramified outside the primes above $\mathfrak p$;
* $J\otimes_K k$ is isomorphic to $k[X]/(X^{p^n}-a)$ for some $a\in k^\times$, and **every** irreducible factor over $k$ has degree at least $p^h$.

The overfields need not be nested. The polynomial may be reducible. In particular the field being counted can have a linear factor over $k$, even if every witnessing overfield has none.

Write $B_b$ for the number on this list. For $A:y^2=x^3+225$ and
$s=2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$ we have
$$
             B_b=11+p^{(s-1)(b-1)}\,\frac{p^s-1}{p-1}.                 \tag{1}
$$
In particular the entire usual primary is finite exactly when $B_1=p+12$. Otherwise $B_1\ge p^3+p^2+p+12$. Unlike the count requiring one totally ramified local radical, these conclusions hold even if all rational points are locally divisible by $p$.

## Recognizing the translation subgroup from the local factorization

Write $G=\operatorname{Gal}(M/K)$ in its faithful transitive action of degree $p^n$ and $I$ for the inertia image at $\mathfrak p$. On the roots of the displayed polynomial, $I$ acts by affine maps of $\mathbf Z/p^n$ with cyclotomic multiplier, surjective onto the units. Write $T$ for the translations in this image. It equals $I'$ because commutators with a lift of $-1$ generate $T$ and the quotient is abelian. After translating the origin, $I$ is the semidirect product of $T$ by the units: on the quotient by $T$ the cocycle is a coboundary by $-1$. Hence the smallest orbit has size $|T|$, and $|T|\ge p^h$. Also $I$ has an element $\sigma$ with a fixed point and a cycle of length $(p-1)p^{n-1}$, by taking a generator of the units.

The global commutator $D=G'$ is abelian. The group on its orbits is transitive abelian, hence an element fixing one orbit fixes all orbits. This applies to $\sigma$, so its long cycle lies in a single $D$-orbit. That orbit has size greater than half the whole set. Normality and transitivity give just one orbit. Thus $D$ is regular abelian of order $p^n$, and $\sigma$ acts as an automorphism of $D$ when its fixed point is used as origin.

We show that $D$ must be cyclic for $n\ge3$. Suppose the exponent is $p^e$ and the rank is $r$. An automorphism has $p$-part of its order at most
$$
                         p^{e-1+\lceil\log_p r\rceil}.
$$
Indeed a $p$-element modulo $pD$ is unipotent, and an automorphism congruent to one modulo $pD$ gains one filtration step on each $p$th power by binomial expansion. The cycle of $\sigma$ gives $n-1\le e-1+\lceil\log_p r\rceil$. Since $n\ge e+r-1$, this is impossible for $r\ge3$ and $p\ge5$. At $r=2$ the sole possibility is type $(p^{n-1},p)$.

In this last case put $e=n-1\ge2$. Every $p$-element is $1+U$ with
$$
                U=\begin{pmatrix}p a&p^{e-1} b\\ c&0\end{pmatrix}.
$$
The diagonal reductions must be one for the automorphism since the two diagonal residues are multiplicative characters on the automorphism group. The matrix $U^2$ has only its upper left entry possibly nonzero, divisible by $p$. For $j\ge2$ this entry of $U^j$ is divisible by $p^{j-1}$ and the other entries are zero in their respective groups. Thus $(1+U)^p$ is diagonal with upper left entry one modulo $p^2$ and lower right entry one. Its order divides $p^{e-2}$, contradicting the required $p$-part $p^{n-1}$. This proves cyclicity. The possible degree-$p^2$ exception never intervenes since $n\ge h$ is unbounded.

## Why local information through h digits suffices

In the global coordinates $D$ is the translation group. Its subgroup $I'=T$ has order at least $p^h$. On this subgroup conjugation by inertia is cyclotomic by the local radical description. Consequently the global conjugation character on $D$ is cyclotomic on inertia **modulo $p^h$**. No linear identification of the two affine coordinate systems at full depth is needed.

Pass to the unique subfield of $J$ of degree $p^h$ using the cosets of the corresponding subgroup of $D$. Indeed for each divisor any block containing zero is a subgroup of $D$ and there is just one such subgroup of the required size; it is preserved by every point stabilizer. On this quotient the global image is the full affine group, since it has all translations from $D$ and all units from inertia. In the one-radical count the determination of the 27 scalar characters used only the old ramification constraints and cyclotomic restriction on inertia at $\mathfrak p$. The proof applies here through depth $h$, giving one of the 27 curves
$$
           A_m:y^2=x^3+m^2,\qquad m=2^i3^j5^l,\quad 0\le i,j,l\le2.
$$
The cocycle gives a usual class in $\operatorname{Sel}_{p^h}(A_m/\mathbf Q)$ by the same local calculation. In this step no primitivity at $\mathfrak p$ is required because the entire local group on the connected line is the usual one. The class is globally primitive, meaning nonzero on reduction modulo $p$: the global translation action remains full on reduction. The degree-$p^b$ subfield being tested, for $h\ge b$, is given by the reduction of this class up to unit scaling.

At unbounded $h$ we can use one fixed $m$ by finiteness. The finite sets of classes at each level mapping to the specified field at level $b$ have an infinite compatible path by finite branching. Thus the counted fields at depth $b$ are among the projective primitive reductions of compact usual Selmer classes on these curves. Two distinct $m$ cannot give the same field, since their characters modulo $p$ on the intrinsic commutator are distinct. For one $m$ the only identification is unit scaling on cohomology, by affine equivalence.

## Why every primitive compact direction occurs

For a fixed $m$, the compact usual Selmer module is free of rank $s_m$, the usual corank, and its reduction at level $b$ is the quotient by $p^b$ as in the one-radical count. Every globally primitive reduction has full translation image. Indeed if its reduction modulo $p$ vanished on the kernel of the scalar character at any higher depth, it would inflate from an abelian group with a scalar acting by $-1$, impossible for a nonzero class. This gives a full translation modulo $p$ on that kernel, hence a full cyclic translation group at the higher depth.

If $s_m>0$ then $A_m$ has a nontorsion rational point: this follows from the low-rank calculation in the one-radical count for the other 26 curves and from the two points for $A$. Its compact localization at $\mathfrak p$ is nonzero since the formal logarithm has only torsion kernel. Therefore every primitive compact class at depth $b$ can be lifted to a compact class whose localization is **nonzero**. If necessary add $p^b$ times this rational point. The lift is still globally primitive. Let $v$ be the finite valuation of its localization in the rank-one connected module.

The lift at depth $n>v$ gives a field $J$ with the first required property by the usual local conditions. Over $k$ its affine algebra is a radical algebra by Kummer theory, since the multiplier is cyclotomic. Its local translations have order exactly $p^{n-v}$. To see this, divide the compact localization by $p^v$ in the local free module. The resulting primitive local class has full translation image even on the kernel in inertia of the multiplier modulo $p^n$, by the residual injection used in the one-radical count. Multiplying back gives the stated order. Thus the smallest local factor degree tends to infinity. Taking the unique degree-$p^b$ subfield recovers the prescribed reduction, proving sufficiency.

## The count

For $s_m>0$ the primitive vectors in $(\mathbf Z/p^b)^{s_m}$ number $p^{bs_m}-p^{(b-1)s_m}$ and the unit action is free. The quotient count is the summand in (1) with $s$ replaced by $s_m$. There are no fields for $s_m=0$. In the [positive seed of the fixed rank certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md), the eleven rank-one coefficients $m^2$ are
$$
  625,\ 9,\ 2025,\ 50625,\ 100,\ 36,\ 8100,\ 202500,\ 3600,\ 90000,\ 1296.
$$
Each contributes exactly one, and $225$ contributes the term with $s_m=s$. This proves (1). By even parity, $s>2$ implies $s\ge4$, giving the asserted gap. It remains to bound the number of embeddable fields by less than the larger threshold for infinitely many distinct split primes.
