# Two genuine one-sided ray centers determine the two-sided center at a critical wild layer and the old linking pairing governs their exact common drop

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large $p\equiv1\bmod360$ and one ordinary CM determination. Write $D=\mathbf F_p[[S]]$, let $A=\bigoplus_i JS^{b_i}$ be the original residual anticyclotomic differential and put $M=\operatorname{coker}A$, $B=\sum b_i$. Pair $M$ by the alternating linking form with values in $\mathbf F_p((S))/D$. Set $H=4B+3$. Take $b\ge2$ with $p^{b-2}>H$. Let $q=v\bar v$ be good, completely split in $\mathbf Q(E[p^b])$. Its anticyclotomic Frobenius at $v$ has nonzero exponent of $p$-valuation $h\ge b-1$, and at $\bar v$ the exponent is its negative. Use the actual wild character of order $p^t$ with
$$
                      t=b+h,\qquad n=p^h.
 \tag{1}
$$
Thus the wild Frobenius at either place has order precisely $p^b$. All active tame characters below have order $p^b$ at their own place. At one-sided conductor the opposite place is unramified. All values and groups are primitive unless a partial array is explicitly specified.

There are two original evaluation vectors $x,y$ at this same rational prime in the two degree-one CM coordinates, in compatible relaxed graph bases. Their two classes in $M$ yield a well-defined nonnegative pole order
$$
             C=\operatorname{length}_D D\langle[x],[y]\rangle,\qquad 0\le C\le b_1.
 \tag{2}
$$
Changing compatible local coordinates rescales the pairing by a unit and preserves $C$.

**Theorem.** If $C>0$, every genuine one-sided angular twist at either place in the critical wild layer has finite usual primary of length $2B-C$. Every genuine two-sided twist in that layer has finite usual primary of length $2B-2C$. These lengths are over $O_t=\mathbf Z_p[\zeta_{p^t}]$, with uniformizer $\pi_t=\zeta_{p^t}-1$. At every one of these characters the usual point rank is zero. The absolute valuations of their native primitive Katz centers (retaining the interpolation factor at $p$) are, respectively,
$$
                        n+2B-C,\qquad 2n+2B-2C .
 \tag{3}
$$
There is no condition on the mutual ray Frobenius at the conjugate mark. Cancellation between that Frobenius and the wild Frobenius in the actual local slope is allowed, on either or both sides.

There is a more general comparison including $C=0$. Measure a finite group's length on the native uniformizer scale. For any specified true two-sided pair there are genuine one-sided probes at $v$ and $\bar v$ with lengths $L_v,L_{\bar v}$ and with the same respective **local slopes through $\pi^H$** as in the two-sided problem after identifying each residual wild parameter with $S$. For a nonzero residual slope use (1), allowing a change of primitive one-sided angular exponent. For a zero slope the probe is in the adjacent true wild order $p^{t-1}$. If $L_v,L_{\bar v}$ are both finite and
$$
                  L_v+L_{\bar v}<H,\qquad L_v,L_{\bar v}<H,
 \tag{4}
$$
the two-sided group is finite and its length satisfies
$$
                       L_{v\bar v}+2B=L_v+L_{\bar v}.
 \tag{5}
$$
The one-sided normalized Katz valuations equal these lengths after subtracting $p^{t'-b}$ at the actual order $p^{t'}$ of each probe. The two-sided valuation subtracts $2n$. When $C=0$, all but at most one residual slope on each side have $L_v=2B$ or $L_{\bar v}=2B$, respectively. In particular (5) gives $L_{v\bar v}=2B$ whenever both slopes avoid their exceptional values. The condition (4) is only a sufficient range for reading exact finite lengths.

The distribution of the pole order (2), before taking the characters, is explicit. Let $U$ be the length of a uniform cyclic submodule generator of $M$, in the sense that $U=\operatorname{length}D e$ for $e$ uniform in the additive group $M$. Then
$$
 \Pr(U\le u)=p^{-2\sum_i(b_i-u)_+},\qquad
 \Pr(C\le c)=\mathbf E[p^{-(U-c)_+}]\quad(c\ge0).
 \tag{6}
$$
These are relative densities on completely split $q$ as above, also on any one fixed attainable $h\ge b-1$. In particular, if $d$ pairs have length $b_1$, the simultaneous exact lengths $2B-b_1$ and $2B-2b_1$ in the one- and two-sided families occur for at least a fraction $(1-p^{-2d})(1-p^{-1})$. They are forced there on every pair of full-order tame angles and every primitive critical wild character.

The [fully split center theorem](2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md) tests minimal centers at the tame base, and the [integral functional equation](2026-12-13-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md) compares the two pure coefficient rows multiplied by opposite Euler factors. The [deep wild theorem](2026-12-14-the-whole-primary-of-every-split-prime-angular-twist-on-the-deep-wild-characters-and-the-exact-local-error-of-integral-iwasawa-specialization.md) identifies all full primary groups with $M$ when the wild Frobenius has strictly higher order than all tame angles by the stated precision. At the equality in (1) the lower-right graph is generally nontrivial. The off-diagonal pairing of the two *conjugate* places gives (5).

## Slopes of actual characters

All global tame characters disappear modulo $\pi_t^H$, and $S\mapsto\nu(\gamma)-1$ identifies $D/(S^H)$ with this common finite coefficient. At $v,\bar v$ the old wild rational Frobenius is trivial on the common truncated coefficient, since its exponent has $p$-adic order $h$ and $p^h>H$. The local first cohomology in the relaxed graph therefore has separate, free unramified and inertia coordinates. For a genuine tame character supported at one or both places, the active finite line in these coordinates is generated by $(1,d_w)$ in the order inertia, Frobenius, where
$$
       d_w=\frac{F_w-1}{\eta_w(\tau_w)-1}.
 \tag{7}
$$
Here $F_w$ includes the old, wild and possibly opposite-tame unramified multipliers, and its own tame Frobenius is fixed via a generator of the principal prime ideal. Formula (7) follows from the tame cocycle relation, or from the connecting image of the local discrete invariants. In our range the numerator has valuation at least $n$, and the denominator has valuation exactly $n$. The local component length is always $n$.

In fixed constant inertia and Frobenius bases, each $d_w\bmod\pi_t^H$ is an element of $\mathbf F_p$, possibly zero. Indeed all the root-of-unity multipliers at $w$ lie in $\mu_{p^b}$, the old multiplier differs from one by a multiple of $p$, and dividing their first difference by a primitive generator difference gives its first digit in the totally ramified coefficient ring of level $b$. Its positive valuation terms disappear on the common truncation since $n>H$. If the actual numerator has smaller character order after cancellation the ratio is zero there. In paired graph bases the scalar can acquire a fixed $D_H$-unit for that particular place. Use those same bases for all probes.

With only the mark $w$ active, the first digit of the numerator is nonzero because the wild character has exact order $p^b$ on Frobenius. Varying its own primitive tame exponent realizes all nonzero slopes on that side. To obtain zero, keep a primitive tame exponent and use the wild order $p^{t-1}$. The wild multiplier now has order at most $p^{b-1}$. In the new uniformizer the inertia denominator has valuation $n/p>H$, and the ratio in (7) vanishes through $H$. The ordinary condition at the other place is unramified. The wild coefficients at both orders, via their respective uniformizers $\nu(\gamma)-1$, describe the same finite module on $D_H=D/(S^H)$ with the same old Galois action. In particular the relaxed graph and its coordinate frames are identical for these comparisons despite the change of physical wild character. Where useful, the matching probes may depend on the chosen two-sided characters, since an opposite tame character can affect the numerator in (7).

## The graph at two conjugate degree-one places

Use the acyclic inert reference set and paired coordinates of the [integral finite wild graph](2026-12-13-two-inert-primes-determine-every-original-residual-anticyclotomic-elementary-divisor-from-the-exact-katz-degree-distribution.md). Work over $D_H$. Relax additionally at both $v,\bar v$. The finite coordinates at the reference set and the two singular coordinates at $v,\bar v$ give coordinates on the whole relaxed group. This follows by comparison with the acyclic reference structure having unramified lines at both new places, with exactness also at the dual end by Poitou–Tate. The remaining coordinates form a graph isotropic for the hyperbolic local boundary pairing. The CM line is paired with its conjugate Tate dual. Consequently the singular coordinate at $v$ is paired with the **finite coordinate at $\bar v$**, and vice versa. After scaling paired bases, put the two finite output coordinates in that opposite order. Reciprocity makes the graph alternating. Its old block is $A$ in compatible Smith bases, since setting both new source coordinates to zero recovers the original graph. We can therefore choose lifts to $D$ having shape
$$
       \begin{pmatrix}
                A&x&y\\
                -x^t&0&z\\
                -y^t&-z&0
       \end{pmatrix}.
 \tag{8}
$$
Only the precision $H$ of the lifts is used. The transported actual slopes will be denoted by $\delta_v,\delta_{\bar v}$; each is the corresponding scalar (7) times a unit fixed by the common graph bases. Imposing both of them replaces the last block by
$$
                    \begin{pmatrix}0&z-\delta_{\bar v}\\
                                  -z-\delta_v&0\end{pmatrix}.
$$
Imposing just $v$ retains the $x$ column and the bottom row, whose last entry is $-z-\delta_v$. Imposing just $\bar v$ retains the $y$ column and the penultimate row, with last entry $z-\delta_{\bar v}$.

Over $\mathbf F_p((S))$ put $Z=z+x^tA^{-1}y$. The Schur complement of $A$ for the two-sided graph has entries $0,Z-\delta_{\bar v},-Z-\delta_v,0$ in row order. Thus, up to signs,
$$
 \begin{split}
   d_v&=\det A\,(-Z-\delta_v),\\
   d_{\bar v}&=\det A\,(Z-\delta_{\bar v}),\\
   d_{v\bar v}\det A&=\pm d_vd_{\bar v}.
 \end{split}
 \tag{9}
$$
Here the $d$ are the actual graph determinants on the indicated faces, computed with consistent lifts. The two diagonal Schur entries vanish because $A^{-1}$ is alternating. The entries of (8) are only needed modulo $S^H$: each integral determinant of order strictly less than $H$ has that order for every lift. When a true finite-coefficient Selmer is the kernel of such a square graph, the cohomology length through $\pi^H$ is the determinant order. Every elementary exponent is shorter than $H$, and hence these are the entire group and its length. Conversely, an actual group of length less than $H$ gives the corresponding exact determinant order. This proves (5) in the specified range; (9) also gives the relation on graph determinants before exact finite reading. When (2) is positive, $Z$ has pole order $C$, independent of the integral coordinate $z$ and of the scalar slopes. Since $\operatorname{ord}_S\det A=2B$, (9) gives the claimed lengths. When $C=0$, at most one of the possible residual scalar slopes on each side cancels the constant term of the corresponding integral $Z$, yielding the remaining assertions.

## From the finite graph to the native Katz values

For a nonvanishing determinant the preceding calculation gives a finite usual group and rank zero. The [global elliptic-unit cofactor on the entire tame ray algebra and wild tower](2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md), followed by the [ordinary rank-one Coleman comparison](2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md), identifies the determinant with the marked places **relaxed** on the compact side and the primitive Katz value up to a unit when all marked places are active. To apply the Coleman comparison to split places, use the finite support of each branch itself. The localized study-place term is free of rank one by vanishing of residual local invariants and dual invariants. At tame augmentation the elliptic-unit norm and imprimitive Katz projection have the same Euler terms, which are nonzero series on the full original wild axis since $f_v\ne0$. Cancellation against the original nonzero Katz series identifies the Coleman multiplier at augmentation as a unit. Nakayama gives a unit upstairs. At a one-sided branch only its own place is marked; inserting the unramified condition at the opposite place retains the primitive one-sided value.

At a ramified active place the full compact local complex at the finite character has degree two cohomology of the same length $p^{t'-b}$ as its degree one cohomology, where $t'$ is the actual wild order used. Its quotient by the usual compact condition has this length in degree two, and no other cohomology. Thus the relaxed determinant adds this length per active place to the usual terminal torsion length. The finite graph computes the degree-one finite Selmer on its native determination; the compact terminal group is dual to that on the Tate-dual determination. At a finite usual rank-zero specialization these two lengths agree: the Cassels–Tate pairing on the reduced ordinary groups of the associated integral Serre twist and its dual is perfect, as a pairing of the two coefficient-dual components (with the principal coefficient codifferent if expressed as a trace pairing). Equivalently apply the same graph on the dual determination, where the paired differential is transposed and the corresponding face minors in (9) are exchanged with the transported slopes. Rational point rank zero holds on both determinations by duality/Euler characteristic. These observations give (3) and the primitive-value interpretation of (5).

## The pole law on genuine completely split primes

We recall the finite-coefficient argument to justify the joint law at conjugate primes of a *single rational prime*. On the rational induction of the old wild CM line over $D_H$ the residual split Cartan, the native angular $1+S$ action and conjugation generate $M_2(D_H)$. The central scalar $-I$ belongs to the image. The same is true of the scalar on the finite coefficient after adjoining the field that prescribes splitting through $E[p^b]$ and the precise depth $h$: for the latter use a finite CM division and anticyclotomic layer. Their Galois group over $K$ is abelian, and a simultaneous lift of old $-I$ with trivial pro-$p$ coordinates exists and is central over $\mathbf Q$. Restriction to the kernel of this enlarged image is injective on the relevant $H^1$ by the central-scalar identity. Independent classes from a basis of the reference relaxed group can therefore be evaluated independently: the joint translation module is stable under $M_2(D_H)$, hence is induced from a submodule of the free coordinate module; a proper submodule over this finite chain ring has a nonzero annihilating functional, which would give a forbidden cohomological dependence. This is the joint translation proof of the cited finite wild graph theorem.

On the chosen split Frobenius fiber the linear action on the truncated representation is the identity. The two components of each freely variable translation give the separate evaluations at $v,\bar v$, up to the fixed CM identifications. Thus $x,y$ are independent uniform columns at every needed precision, up to compatible coordinate changes and unit multiples. Formula (2) is invariant under these changes. The fiber at prescribed $h$ is nonempty by the [split Frobenius depth law](2026-12-14-the-whole-primary-of-every-split-prime-angular-twist-on-the-deep-wild-characters-and-the-exact-local-error-of-integral-iwasawa-specialization.md). The calculation applies at each such $h$, or directly on the fully split condition since $p^{b-1}>H$. Chebotarev gives the stated relative densities.

Finally, for fixed $[x]$ of length $U$, perfectness of the linking pairing gives a surjection $M\to S^{-U}D/D$ using $[x]$ in the first argument. Its value on $[y]$ is therefore uniform in that group. The subgroup of elements with pole order at most $c$ has proportion $p^{-(U-c)_+}$. Uniformity of the two coordinates in each $JS^{b_i}$ block gives the first formula of (6). Combining them proves (6) and the maximal-drop density. These conclusions describe genuine one-sided and two-sided high-order centers at the same completely split rational auxiliary conductor. They do not establish finiteness at infinitely many study primes on the original untwisted curve.