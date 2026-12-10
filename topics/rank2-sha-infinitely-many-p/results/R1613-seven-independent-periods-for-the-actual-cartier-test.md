# R1613 — Seven independent periods for the actual Cartier test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-seven-independent-quaternionic-periods-in-the-original-hyperelliptic-cartier-test.md)。以下保留全部证明正文。

# Independent quaternionic monodromy of the seven inverse branches in the two Heegner residue tests

Use the marked morphism $F=\Phi_C-\Phi_C(x_0)$ on the original neat quaternionic curve $X$, the algebraic coordinate $T$ on a fixed finite cover, and the constants $a,c$ in [the full Cartier calculation](../notes/2026-12-10-the-full-cartier-test-on-one-fixed-hyperelliptic-curve-for-the-two-original-heegner-reductions.md). Thus $w(F)=aT^7$, $Y^2=1+cT^{42}$, and $Z$ is the projective horizontal coordinate with $Z/T=1$ at zero. Write $G=\log_C(F)$ and form the untruncated characteristic-zero kernels
$$
       P_+(T)=Y G\, Z'/Z,\qquad P_-(T)=\frac{7a}{2}\,T^6/Z^2.       \tag{1}
$$
For an integer $s$ with $1\le s<42$ and $(s,42)=1$, choose $+$ for $s=1\bmod3$ and $-$ otherwise. Define
$$
 \begin{split}
 U_s(i)&=[T^{42i+s-1}]P_\pm(T),\\
 w_s(i)&=(-1/c)^i\frac{(s/42)_i}{((s+21)/42)_i},\\
 B_s(k)&=\sum_{i=0}^k w_s(i)U_s(i).
 \end{split}                                                        \tag{2}
$$
For $p=42k+s$ sufficiently large the actual horizontal coefficient is
$$
 H_{p+j}\equiv
       \binom{(p-1)/2}{k}c^k B_s(k)\pmod p,                        \tag{3}
$$
with $j=0$ or $2$ as in the full Cartier calculation. In fact (1) has precisely the coefficients of its truncated polynomial used there through degree $p-1$, and the terms above that degree in the rational de Rham reduction have a numerator factor $p$ and unit denominator. The scalar in (3) is a unit.

For every fixed $d\ge1$ and $0\le b<d$, the sequence $B_s(dn+b)$ fails to satisfy any nontrivial linear recurrence with polynomial coefficients in $n$, even over $\mathbf C$. In particular its characteristic-zero values are nonzero infinitely often in every such progression. We prove this by determining the joint monodromy of the inverse branches used by the angular projections. For $d=1$ it is the full product of seven projective groups, and the seven points being continued lie in a single actual elliptic fiber. Their characteristic-zero independence is distinct from nonvanishing of the specific reductions (3).

## The algebraic curve of branches

Write $\xi$ for a primitive $(42d)$-th root of unity. The inverse branch $T\mapsto x(T)$ is algebraic as a map to $X$: take the cover from $w(F)=aT^7$ with the lifted branch at $x_0$. Normalize a common irreducible covering curve $W$ of the $T$-line for the germs
$$
             f_j(T)=x(\xi^j T), \qquad 0\le j<42d .
$$
For example take the compositum of the fields of these algebraic germs inside the field of local algebraic Laurent series, and then its smooth projective model. All these maps $W\to X$ extend to the compact curves. On a common unramified branch at $T=0$ their derivative ratios at $x_0$ are $\xi^{j-i}$. The full old order-six action, which includes the uniformizer at $3$, identifies the germs differing by a sixth-root rotation via genuine automorphisms of the old cover. We retain one representative modulo this rotation in each case; there are $7d$ representatives.

Let $Z_j=Z(\xi^jT)$ be the developing coordinate of the pulled-back quaternionic Hodge projective system. Its monodromy on $W$ is the uniformizing lattice of the Shimura curve composed with $(f_j)_*$. The image has finite index: lifting $f_j$ to the cover corresponding to its fundamental group image gives a nonconstant holomorphic map from a compact curve, whose image is both open and closed, so this cover is compact. Thus each projective monodromy is Zariski dense in $\mathrm{PSL}_{2,\mathbf C}$. The same conclusion holds on any connected finite cover of $W$.

We first show that two different representatives cannot have projective monodromies conjugate on a finite cover. Suppose otherwise, with conjugating element $h$ in $\mathrm{PGL}_2(\mathbf C)$. The limit sets of the two finite-index Fuchsian groups are their whole boundary circles, so $h$ preserves the real circle in a common upper-half-plane model. It commensurates the original arithmetic lattice. After using the target covers corresponding to the two images, $h$ identifies their uniformizations holomorphically or antiholomorphically. The two induced maps from the source to that common target are homotopic, since their maps on fundamental groups are conjugate and the target is aspherical. The antiholomorphic alternative has opposite topological degree and is impossible. Two homotopic nonconstant holomorphic maps to this compact hyperbolic curve coincide. Indeed, if they are distinct the pullback of the diagonal is effective, whereas its degree by homotopy is $\deg(f_i)(2-2g)$ for the target genus $g>1$.

Consequently the two developing maps agree up to $h$ and choices of lattice representatives. Adjusting the latter, $h$ fixes the marked lift of $x_0$ and its tangent multiplier is $\xi^{j-i}$ (or its inverse). The commensurator here consists of projective rational elements of the quaternion algebra $B$ of discriminant ten. For the inclusion needed in this argument, intersect the lattices with the rational norm-one arithmetic group and their conjugates by $h$. On a finite-index subgroup, conjugation preserves rational quaternion matrices up to a sign, which also belongs to the rational algebra. Such a subgroup spans $B$ over $\mathbf Q$: it is Zariski dense in the real norm-one group and its real span is the full matrix algebra. Conjugation therefore induces an automorphism of $B$, which is inner over $\mathbf Q$ by Skolem–Noether. The real matrices centralizing all of $B$ are scalars. This gives the asserted inclusion. A rational element fixing the CM disk center belongs projectively to its torus $K^\times$, since its real rotation commutes with the embedded $K$, whose centralizer in $B$ is $K$. Its tangent multiplier is the ratio of its conjugate embeddings, in $K=\mathbf Q(\sqrt{-3})$. Every root of unity in this field belongs to $\mu_6$. This contradicts the choice of distinct representatives.

It follows that the connected joint Zariski closure is
$$
                         \mathrm{PSL}_{2,\mathbf C}^{\,7d}.           \tag{4}
$$
Indeed a connected subdirect subgroup of a product of adjoint simple groups consists of diagonal blocks up to automorphisms. This follows by induction from the two-factor kernel argument, or from the simple ideals of its Lie algebra. A nontrivial block would give a conjugation of a pair on the finite-index subgroup landing in the identity component; automorphisms of the complex projective group of degree two are inner. This is exactly the possibility excluded above. Passing to the commutator subgroup still gives Zariski-dense image in (4), since the connected product is perfect. All elliptic additive primitives $G(\xi^j T)$ return to themselves on that subgroup: their monodromy adds periods of the fixed elliptic curve and hence is abelian.

For $d=1$ take the seven representatives as the seventh-root rotations. All have the same $w(F)$ and the same $Y$, hence over the chosen germ the same value of $F$. Their pair images in $X^2$ are nevertheless not Hecke curves. In particular only finitely many points of any such pair image are simultaneous CM points. Indeed the product of these quaternionic PEL curves is of Hodge type, so André–Oort applies, for example via [Tsimerman's theorem for Siegel moduli](https://annals.math.princeton.edu/2018/187-2/p02) and fixed finite level and polarization. A special curve mapping nontrivially to both factors would have diagonal adjoint monodromy: a one-dimensional Shimura subdatum projecting onto both simple disk factors is diagonal up to an automorphism. This contradicts (4). For CM points in one fixed Hecke orbit the [curve theorem of Edixhoven and Yafaev](https://arxiv.org/abs/math/0105241) already suffices. Thus varying the conductor in that orbit cannot provide unboundedly many simultaneous CM points on one of these two-branch curves.

## A finite-level consequence of the independent factors

For each fixed $d$, the joint geometric projective marking group at every sufficiently large auxiliary rational prime $\ell$ contains $\mathrm{PSL}_2(\mathbf Z_\ell)^{7d}$. Here the level varies at $\ell$ while the original curve and maps above are held fixed. To see this, pass to a finite cover so that the images are in the projectivizations of a fixed norm-one quaternion order. Each single projection is of finite index therein. Strong approximation for the norm-one group, or the [Matthews–Vaserstein–Weisfeiler theorem](https://doi.org/10.1112/plms/s3-48.3.514) on the inverse image in the simply connected rational group, gives every single projective group at all sufficiently large good $\ell$. For each pair, (4) supplies an element with unequal squared traces of the two norm-one components; the squared traces are independent of the signs of the lifts. Excluding finitely many more primes preserves all these inequalities in the residue fields. A subdirect subgroup of $\mathrm{PSL}_2(\mathbf F_\ell)^{7d}$ must then be the full product for $\ell\ge5$. A proper subdirect subgroup of a product of these simple groups would identify two projections by an automorphism, and over a prime field the automorphisms act by projective linear conjugation and preserve squared trace.

This is also sufficient to lift in every factor at once. Take a joint element reducing to a nontrivial unipotent in precisely one factor and the identity in the others. Its $\ell$-th power is trivial modulo $\ell^2$ in the other factors and nontrivial in the first congruence quotient in the selected factor. In a norm-one lift, conjugate the reduction to $1+E_{12}$ and expand the $\ell$-th power modulo $\ell^2$: the correction from an arbitrary $\ell$-multiple is a sum of expressions of degree at most two in the summation index and is zero after reduction for $\ell\ge5$, while $(1+E_{12})^\ell=1+\ell E_{12}$. Conjugating gives the full traceless three-dimensional first quotient. Further $\ell$-th powers give the successive quotients and closedness gives the claim. This concerns the geometric marking cover over $W$; it does not assert that the conductor-one CM point moves through it with independent Frobenius in the different factors.

## All the fixed arithmetic subsequences

A series is called D-finite if it satisfies a nonzero homogeneous linear differential equation over $\mathbf C(t)$. A sequence satisfies a polynomial-coefficient linear recurrence eventually exactly when its generating series is D-finite. Put $U(X)=\sum_{i\ge0}U_s(i)X^i$, and let $\epsilon$ be a primitive $d$-th root of unity. There is no nontrivial relation
$$
                 \sum_{i=0}^{d-1} L_i\, U(\epsilon^i X)=0            \tag{5}
$$
with $L_i$ scalar linear differential operators over $\mathbf C(X)$, allowing some $L_i$ to be zero. For the verification, put $X=T^{42}$ and use the finite Fourier filter for the individual residue class $s-1\bmod42$. Each $U(\epsilon^iT^{42})$ is a sum with nonzero algebraic coefficients in $T$ of the corresponding germs $P_\pm(\xi^jT)$. Within its group of $42$ the six identical angular copies coalesce with nonzero factor six, because $P_+$ has weight zero modulo six and $P_-$ has weight four. The groups for distinct $i$ use disjoint representatives of the remaining $7d$ factors.

For the negative kernel the moving part of each summand is $1/Z_j^2$; for the positive kernel it is $Z_j'/Z_j$ times the common-coordinate algebraic factors and the nonzero elliptic primitive for that branch. Under analytic continuation (5) would hold for the whole commutator monodromy group of (4). For any generic fixed $T$ where all equations are regular, its continued expressions are rational functions of the entries of those projective matrices. The identity therefore holds on the product (4). In one representative belonging to a nonzero $L_i$ we may replace $Z_j$ by $Z_j-b_0$, leaving every other representative fixed. At $b_0=Z_j(T)$, the term coming from the highest derivative of $L_i$ has a pole of order $\operatorname{ord}(L_i)+2$ in the negative case or $\operatorname{ord}(L_i)+1$ in the positive case. Its leading coefficient is nonzero: the relevant derivative of the developing coordinate, the leading coefficient of the differential operator and the algebraic factors are all nonzero at a generic point. In the positive case take the point away from the zeros of the elliptic primitive as well. All lower derivatives have lower pole order and all other components are constant in $b_0$. This contradicts (5), including when the operator has order zero.

Finally write $D_s(X)=\sum_i w_s(i)U_s(i)X^i$. The generating function of (2) is $D_s(X)/(1-X)$. Suppose its subsequence of indices $b\bmod d$ were D-finite. Its root-of-unity filter would then also be D-finite, by algebraic substitution and multiplication by a monomial. An equation for that filter, after clearing the $d$ rational denominators $1-\epsilon^iX$ and differentiating their products, gives a relation among the $D_s(\epsilon^iX)$ with polynomial-coefficient differential operators, at least one nonzero. Write the operators as finite sums $X^h P_{i,h}(X\,d/dX)$ after clearing a monomial if needed. In coefficient degree $n$ divide through by $w_s(n)$. For fixed $h$ the ratio $w_s(n-h)/w_s(n)$ is a nonzero rational function of $n$. Clearing a common polynomial denominator therefore gives a relation among the $U(\epsilon^i X)$ with polynomial-coefficient differential operators, valid up to a polynomial from the finitely many initial coefficients. Each nonzero shifted polynomial term remains nonzero since the multiplier for that shift is nonzero. A further differentiation kills the polynomial and leaves at least one operator nonzero. This contradicts (5), proving the claim for every progression.

The source of the independence is the characteristic-zero quaternionic period system along the actual inverse branches of the elliptic parametrization. The congruence (3) uses its reduction at the synchronized prime $42k+s$. Infinitely many nonzero terms over the number field, and the full geometric auxiliary level group, do not yet determine these particular residues.


## 补证：Independent Igusa towers in the study characteristic

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-independent-igusa-towers-at-the-study-characteristic-of-the-original-seven-heegner-branches.md)。以下保留全部证明正文。

# Independent Igusa towers at the study characteristic in the seven inverse branches of the original Heegner map

Let $W$ and $f_i:W\to X$ be the common compact curve and the seven maps in [the quaternionic monodromy calculation](../notes/2026-12-10-the-seven-independent-quaternionic-periods-in-the-original-hyperelliptic-cartier-test.md). These are the seven local inverse branches $T\mapsto x(\zeta_7^iT)$ in the very same fiber of the fixed elliptic map on the quaternionic Shimura curve of discriminant ten. The result below also applies to the $t=7d$ distinct projective systems there for any fixed stride $d$. Fix a sufficiently large number field of definition. All statements on a special fiber are geometric, and the density is that of **rational** study primes. Good reduction and all fixed exceptional primes are understood.

Write $A_i$ for the pulled-back quaternionic abelian surfaces. For relative density one in each fixed reduced residue class modulo $42$, the ordinary Igusa towers of the $t$ Morita height-two factors on $W_{\overline{\mathbf F}_p}$ have joint geometric monodromy
$$
                            (\mathbf Z_p^\times)^t.                  \tag{1}
$$
This holds simultaneously at all finite levels for each prime in the indicated set. Moreover, for each fixed $M$, outside a set of density zero there are at least $M$ distinct geometric points for each $i$ where $A_i$ alone is supersingular and $f_i$ is unramified. In particular the assertion can avoid any prescribed fixed divisors. We prove a resulting independence statement even for rational coefficients of bounded degree.

## Rational primes below the non-CM fibers

We need the following fact about a fixed finite list of non-CM quaternionic abelian surfaces over a number field $L$. Outside a set of rational primes of density zero, every surface on the list is ordinary at **all** the primes over $p$. We give the argument since simply retaining the primes of residue degree one in the usual density statement over $L$ would not suffice when another chosen CM field must be inert.

Enlarge $L$ to a Galois field containing the endomorphisms and the fields of definition of all conjugates. Fix an auxiliary $\ell$ split in the quaternion algebra. Project the $\ell$-adic representation of an individual surface to one Morita factor and then projectivize. Its connected algebraic monodromy group over $\overline{\mathbf Q}_\ell$ is $\mathrm{PGL}_2$. Indeed a non-CM point on this curve has geometric rational endomorphism algebra the quaternion algebra. The Tate endomorphism and semisimplicity theorems over every finite extension give a scalar commutant and absolute semisimplicity on the two-dimensional Morita factor, including on the connected group. A connected reductive group on a two-dimensional space with this property has full projective image. See [Faltings, Finiteness theorems](https://doi.org/10.1007/978-1-4613-8655-1_2).

Take the projective inductions from $G_L$ to $G_{\mathbf Q}$, for all the surfaces in the list. Explicitly each action permutes the conjugate two-dimensional factors and applies projective linear matrices in them. Let $\mathcal H$ be the Zariski closure in the resulting products of wreath products. Its identity component is a subdirect subgroup of the projective factors with each projection onto $\mathrm{PGL}_2$. It is a product of adjoint simple groups, allowing diagonal identifications among isogenous or otherwise related conjugates. We do not assume all conjugates independent. This description follows from the simple Lie ideals, as in the geometric calculation. Take $e$ divisible by the order of the finite component and permutation groups, so a power $g^e$ lies in the connected group and returns every conjugate factor to itself.

At a good place a supersingular surface has all Frobenius eigenvalues equal to a common square root of the residue cardinality times roots of unity. Equivalently it is geometrically isogenous to a square of a supersingular elliptic curve, and over a finite extension Frobenius is scalar. The ratios of any two Frobenius eigenvalues lie in fields of uniformly bounded degree (already the splitting field of a quartic suffices). Thus their orders as roots of unity divide one fixed positive integer $M_0$. Frobenius on a good abelian variety over a finite field acts semisimply. If some place of $L$ above $p$ is supersingular, for a Frobenius element $g$ over the rational prime the projection of $g^{e M_0}$ to one of the conjugate factors is the identity. Here one takes a conjugate corresponding to that place: $g^e$ there is a positive power of its local Frobenius.

For every component and every specified factor this power condition is a proper algebraic condition. Over $\overline{\mathbf Q}_\ell$ multiply a representative of the component by an element of $\mathcal H^0$ so that its conjugation on the simple factors is purely a permutation. This is possible since projective degree two has only inner algebraic automorphisms. For the new representative $h$, $h^e$ belongs to $\mathcal H^0$ and centralizes it, hence equals one. The fixed subgroup of the permutation contains the diagonal projective group across each cycle. Choose in the cycle in question a semisimple element $u$ of infinite order and put the identity on the other cycles. Then $(hu)^{e M_0}=u^{e M_0}$ is nontrivial in the specified projection. This also treats components permuting conjugate varieties nontrivially. The finite union of the bad algebraic conditions, taken over all projections, is conjugation invariant. It contains no component, so the compact Galois image assigns it Haar measure zero and the corresponding rational Frobenius primes have density zero by [Serre's Chebotarev criterion](https://pmihes.centre-mersenne.org/articles/10.1007/BF02698692/). The Morita height-two factor has only the ordinary and supersingular alternatives. This proves the fact.

## Separate supersingular fibers

Let $K'$ be any imaginary quadratic field embedding in the fixed quaternion algebra, so neither $2$ nor $5$ splits. For each $i$ choose $M$ points of $W(\overline{\mathbf Q})$ with $f_i$ a CM point of field $K'$. There are infinitely many choices on $X$ as the order conductor varies and $f_i$ is surjective. We impose three additional conditions. The points are pairwise distinct, $f_i$ is unramified there, and no $f_j$, $j\ne i$, is CM there. Only finitely many points are excluded for each pair by the two-branch André–Oort argument in the monodromy calculation. The critical and any other specified fixed loci are finite as well. The points and all associated surfaces are defined over a finite extension for this fixed list.

If $p$ is inert in $K'$, outside finitely many fixed exceptions the marked CM factor at each selected point is supersingular. This is the ordinary CM reduction criterion applied to the CM elliptic square in the false elliptic curve. All the other factors at that point are ordinary outside a set of rational primes of density zero by the preceding all-places assertion. Distinctness, unramifiedness of $f_i$, and avoidance of fixed trivialization poles persist outside finitely many primes.

Now choose any number $b$ of such fields linearly disjoint as quadratic extensions over the compositum with $\mathbf Q(\zeta_{42})$. For example use $K'=\mathbf Q(\sqrt{-r})$ with distinct primes $r$ in a residue class giving nonsplitting at $2,5$ and $r\nmid42$; the independent prime discriminant factors give the required disjointness. Carry out the preceding finite construction separately for all $b$ fields. Apart from a density-zero exceptional set it suffices that $p$ be inert in at least one. The relative density of primes split in them all is $2^{-b}$ in each of the stated residue classes. The assertion about $M$ points is intrinsic to the geometric special fiber, independently of this auxiliary choice. Letting $b$ increase proves its failure has upper density zero. This proves the stated result for every fixed $M$. No linear-in-$p$ rate for the number of these points is needed or asserted.

## Local inertia at all Igusa levels

At one of the specified points the completed base is $k[[u]]$, with $k=\overline{\mathbf F}_p$. Since $f_i$ is unramified, the height-two supersingular factor is the universal one-dimensional deformation. Its Hasse invariant has a simple zero there; this is the simple Hasse divisor of the false elliptic Shimura curve, as in [Brasca, Quaternionic modular forms of any weight](https://pure.mpg.de/pubman/item/item_3120913_1/component/file_3120915/Brasca_Quaternionic%2Bmodular_oa_2014.pdf#page=6), and [Kassaei's local description](https://nms.kcl.ac.uk/payman.kassaei/research/files/pmodshim.pdf#page=12). Choose an integral coordinate for Verschiebung $V$. Its linear coefficient has $u$-order one; all remaining coefficients of degrees below $p$ vanish modulo $u$, and its coefficient at degree $p$ is a unit. The last assertion follows from supersingular height two and the factorization $[p]=V\circ\mathrm{Fr}$.

For a primitive point $t_1$ of $\ker V$ in the generic ordinary fiber these valuations give $v_u(t_1)=1/(p-1)$, by the first Newton segment. Higher primitive generators satisfy $V^{(p^{n-1})}(t_n)=t_{n-1}$, with the superscript indicating Frobenius twist. Their specializations at the supersingular point are zero since these finite flat kernels specialize to connected groups. The coefficients below degree $p$ in the twisted series have valuation at least $p^{n-1}$, except for its zero constant term, and the coefficient at degree $p$ stays a unit. For $n\ge2$ the equation yields $v_u(t_n)=v_u(t_{n-1})/p$: a value with $p v_u(t_n)>v_u(t_{n-1})$ cannot produce that right-hand valuation, and if smaller the degree-$p$ term alone has least valuation. Consequently
$$
                    v_u(t_n)=\frac{1}{(p-1)p^{n-1}}.
$$
The field of one primitive generator has degree at most $\varphi(p^n)$, since there are that many generators. Its ramification index is at least the denominator of the displayed valuation. Thus this single local extension already realizes the whole Igusa group $(\mathbf Z/p^n)^\times$. At the same point all other factors are ordinary, so their generator covers extend étale over the strict local ring and have trivial inertia. Performing this at each $i$ gives the individual coordinate groups in the global geometric image. This holds for every $n$ at the same prime and points, giving (1) by compactness. This uses ramification at the study characteristic itself.

## Relations with rational coefficients of bounded degree

Choose fixed rational nonzero Hodge frames $e_i$ and a nonconstant rational function $z$ on $W$. Put $h_i=\mathrm{Ha}_i/e_i^{p-1}$, and on the geometric special fiber use the rational functions
$$
                        L_i=\frac{d\log h_i}{dz},\qquad
                        \partial=\frac{d}{dz}.
$$
For each fixed pair of nonnegative bounds $D,J$, the following holds outside a set of rational primes of density zero. If rational functions $r_{i,j}$ on the fiber, each of pole degree at most $D$, satisfy
$$
                   \sum_{i=1}^{t}\sum_{j=0}^J
                               r_{i,j}\,\partial^j L_i=0,             \tag{2}
$$
then all $r_{i,j}$ vanish. Constants here can be taken in the algebraic closure. Indeed take more than $t(J+1)D+D$ of the specified points for each $i$, avoiding the divisors of all $e_i$, and zeros and poles of $dz$ and poles of $z$. The total number lost to poles of the moving coefficients in (2) is at most $t(J+1)D$. At each remaining point belonging to $i$, $L_i$ has a simple pole with principal part $1/(z-z_0)$; every other $L_h$ is regular. For $p>J$ the highest derivative at index $J$ has nonzero leading coefficient $(-1)^J J!$. Its multiplier must vanish at each of these points. More than $D$ zeros force $r_{i,J}=0$. Descending through $j$ gives the assertion. The same argument permits an extra regular right side with a bounded-degree pole divisor after enlarging $M$.

This separates the actual Hasse and Igusa factors of the inverse branches on the common curve. In the split canonical coordinate the logarithmic kernel $d\log Z_i$ is unchanged by scaling a Serre–Tate logarithm by a constant. Thus the independence of the markings does not alone make the original one-point Cartier scalar in (3) of the monodromy calculation nonzero. To use (2) for that purpose one still needs a relation of bounded degree following from vanishing of that specific scalar.


## 补证：The original quadratic Cartier values and private double poles

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-quadratic-cartier-differential-with-the-native-inert-heegner-value-and-separate-supersingular-poles.md)。以下保留全部证明正文。

# A quadratic Cartier differential with the native inert Heegner value and separate supersingular poles

Use the seven maps $f_i:W\to X$ in [the inverse-branch monodromy calculation](../notes/2026-12-10-the-seven-independent-quaternionic-periods-in-the-original-hyperelliptic-cartier-test.md). Use the representatives $T\mapsto\zeta_7^iT$; their images under the fixed projected elliptic map $F=\Phi_C-\Phi_C(x_0)$ agree. In particular
$$
   \alpha=dG=7a T^6\,dT/Y,\qquad Y^2=1+225a^6T^{42}
$$
is the same pullback of the original invariant differential in all seven terms. Write $x$ for the common marked point above $T=0$, $Z_i(T)=Z(\zeta_7^iT)$ for the developing coordinates, and $H_m=[Z^m]G$ on the original disk. We treat the sufficiently large inert primes, where the reduction of $\alpha$ has Cartier zero because the coefficient-$225$ elliptic curve is supersingular. Residue fields can be taken algebraically closed.

We construct actual quadratic differentials $\Delta_i$ on $W$ in the study characteristic with
$$
        \left(\frac{\Delta_i}{(dT)^2}(x)\right)^p
                   =-12\,\zeta_7^{\,2ip}\,\bar H_{p+2}^{\,2}.        \tag{1}
$$
A nonzero value is the [native sufficient condition](../notes/2026-12-10-one-primitive-hermite-ratio-at-the-first-weight-above-either-study-prime-and-the-complete-ordinary-horizontal-row.md) for the vanishing of the entire usual $p$-primary group. At relative density one among the inert primes, for any prescribed fixed $M$, the seven differentials can simultaneously be chosen so that each has $M$ double poles where the other six are regular. The double-pole coefficient comes from the characteristic-zero Schwarzian of the corresponding quaternionic uniformization in the actual elliptic differential. The value in (1) is independent of these choices. In particular independence away from $x$ here concerns forms which also realize the original coefficient at $x$.

## A rational lift of the reciprocal projective parameter

Choose a rational frame $e_i$ of the pulled-back Morita Hodge line, regular and nonzero at $x$. Write $h_i=\mathrm{Ha}_i/e_i^{p-1}$ for the Hasse invariant in that frame. The algebraic Kodaira–Spencer differential $\kappa_i$ of $e_i^2$ can equivalently be taken as the Wronskian of its two components in a horizontal frame with marked constant alternating pairing. The sign convention for the Wronskian is absorbed in a scalar below. At an unramified supersingular point where the frame is regular, $h_i$ has a simple zero and $\kappa_i$ is a unit differential.

We recall why the period-quotient differential there is given, to the requisite order, by $\kappa_i/h_i^2$. Choose a complementary de Rham vector $v$ with $\langle e_i,v\rangle=1$. Relative Frobenius on de Rham cohomology kills the Frobenius pullback of the Hodge line and sends $v^{(p)}$ to a horizontal vector $v_F$; the pullback connection on this Frobenius vector has zero derivative. By duality of Frobenius and Verschiebung, $\langle e_i,v_F\rangle=h_i$ in compatible polarizations. These are the rank-two Hodge and conjugate filtrations; equivalently the scalar is the linear coefficient of Verschiebung in the Hodge frame. At a supersingular point $v_F$ is nonzero and its pairing with $e_i$ vanishes simply. Thus $h_i$ is the period of the horizontal vector in the unique annihilating direction. At $x$ the true characteristic-zero period $Y_{1,i}$ vanishing there, in $Z_i=Y_{1,i}/Y_{0,i}$, reduces through degree $p-1$ to a nonzero constant times $h_i$. Indeed the regular horizontal recursion through degree $p-1$ is integral and unique for the given initial vector. The Wronskian of the two periods is a constant times $\kappa_i$. Consequently a nonzero scalar $b_i$ in the residue field, fixed by matching the coefficient of $T^{-2}dT$, gives the comparison with
$$
                          D_i=b_i\,\kappa_i/h_i^2.                   \tag{2}
$$
For the coefficients of $d(Z_i^{-1})$ through degree $p-4$ this means taking its Wronskian expression first, before division: $Y_{1,i}^{-2}$ is needed only through that degree and its denominator has a simple zero before squaring. All relevant period coefficients are in degrees less than $p$. At other unramified supersingular points the same argument to any fixed small degree works with the local vanishing period and an arbitrary independent complementary period. In particular $D_i$ has a double pole of nonzero leading coefficient and zero residue there: the derivative of a meromorphic reciprocal parameter has no residue. This last statement also follows immediately from the second-order Picard–Fuchs equation and its Wronskian.

Choose a separating function $u_i$ with a simple zero at $x$; an additional choice for its other zeros is specified below. Set $\gamma_i=\mathcal C(D_i)$, and choose a rational $K_i$ satisfying
$$
                 dK_i=D_i-
                   \left(\frac{\gamma_i}{du_i}\right)^p
                              u_i^{p-1}du_i .                        \tag{3}
$$
The two terms have the same Cartier image by the local rule $\mathcal C(u^{p-1}du)=du$. Their difference has a primitive in the function field of the curve, since the kernel of Cartier consists of exact rational differentials. This follows directly by expanding in the $p$-basis $1,u_i,\ldots,u_i^{p-1}$ over the $p$-th powers. Every choice differs by the $p$-th power of a rational function. At $x$ the double pole and zero residue of $D_i$ make $\gamma_i$ regular. The correction term in (3) has order at least $p-1$ there. Locally subtract a $p$-th power to discard any additional polar principal part and choose the constant term to match that of $1/Z_i$. Such a normalization can also be achieved by rational approximation at this one place. The resulting Laurent expansion agrees with $1/Z_i$ in degrees $-1$ through $p-5$: (2) and (3) give the derivative in this range and all the positive indices to be divided by are strictly below $p$. This comparison only uses integral coefficients of $1/Z_i$ in that range.

## The first three Cartier moments and the value at the CM point

Write
$$
        m_{i,j}=\mathcal C(K_i^j\alpha),\qquad
        \Delta_i=4m_{i,1}m_{i,3}-3m_{i,2}^{\,2}.                   \tag{4}
$$
Here products of differentials are in the square of the canonical bundle. Since $m_{i,0}=0$, replacing $K_i$ by $K_i+b^p$ leaves $m_{i,1}$ unchanged, adds $2b m_{i,1}$ to $m_{i,2}$ and adds $3b m_{i,2}+3b^2m_{i,1}$ to $m_{i,3}$. Thus (4) is unchanged as a global rational quadratic differential. These identities also hold for local $p$-th powers, so poles coming only from such a choice may be removed in local calculations.

Use the normalized primitive at $x$. All three forms in (4) are regular there since $\operatorname{ord}_x\alpha=6$ and $K_i$ has a simple pole. The first value $m_{i,1}(x)$ is zero. Indeed its coefficient to the $p$-th power is $[T^{p-1}](\alpha/dT)K_i$, which can be computed with $1/Z_i$ by the degree-six zero of $\alpha$. The latter differential $\alpha/Z_i$ is invariant under the original sixth-root rotations. A term $T^{p-1}dT$ has nontrivial character because $p\equiv-1\bmod6$. This uses the old uniformizer at $3$ as well as the cubic character.

For the second value, the residue change and integration by parts at the original CM point give
$$
     2\bar H_{p+2}=\zeta_7^{-ip}
                    [T^{p-1}](\alpha/dT)K_i^2
                  =\zeta_7^{-ip}
                     \left(\frac{m_{i,2}}{dT}(x)\right)^p .         \tag{5}
$$
Indeed $(p+2)H_{p+2}=\operatorname{Res}_0\alpha/Z_i^{p+2}$ in this parameter because $G(\zeta_7^iT)=G(T)$. Pulling out $T^{-p}$ leaves $(T/Z_i)^p$ with constant term $\zeta_7^{-ip}$; through the remaining degrees its positive terms vanish modulo $p$. For $K_i^2$ the degree bound needed from $K_i$ is at most $p-6$. Now (1) follows from (4) and (5). This computation also proves that modifications of the separating functions away from $x$ preserving the simple zero there have no effect on (1).

## The Schwarzian at the separate supersingular points

The fixed rational function
$$
                    S_i=\{Z_i,t\},\qquad dt=\alpha                 \tag{6}
$$
is defined wherever $\alpha$ and $df_i$ do not vanish or have poles. The derivative in (6) is the rational derivation dual to $\alpha$; only an analytic additive primitive $t$ is needed in characteristic zero. The Schwarzian is rational since the Schwarzian of a ratio of two solutions of the rank-two Picard–Fuchs equation is expressed in its algebraic coefficients. It is independent of a change of basis by a constant fractional linear map. It is not identically zero: otherwise $Z_i$ would locally be such a transform of $t$, and its projective monodromy would be contained in a conjugate of the translation group of the elliptic periods. The non-elementary quaternionic uniformizing monodromy rules this out.

Use [the separate supersingular fibers at the study characteristic](../notes/2026-12-10-the-independent-igusa-towers-at-the-study-characteristic-of-the-original-seven-heegner-branches.md) with arbitrarily many prescribed points per factor. In choosing the characteristic-zero auxiliary points for each finite collection of CM fields, exclude zeros and poles of $\alpha$, $S_i$, the frames and the critical points of the $f_i$, and fix a separating function $z$ with $dz$ a unit at the points selected. The same excluded divisors can be avoided in making each of the subsequent finite choices. Thus for relative density one among inert primes, the required reductions exist with $\bar S_i(y)\ne0$ on the supersingular factor. All assertions about finitely many chosen points below are over the geometric fiber. One may for example take
$$
                         u_i=h_i(z-a_i)
$$
with $a_i$ a residue-field constant. At $x$ and at all the selected zeros of $h_i$, require $z-a_i$ to be a unit; take $z$ regular there. At each selected point where $h_i$ is a unit require $du_i=(z-a_i)dh_i+h_i dz$ to be a unit. Each requirement excludes at most one value; if $dh_i=0$ at a point in the latter set, none is excluded. This gives a single choice working simultaneously. It makes (3) regular in each of the other six factors at every specified point for $i$. On those other factors a regular local primitive can be used after subtracting a local $p$-th power. Their quadratic differentials (4) are therefore regular there.

At a specified point $y$ for $i$, one may use a local parameter $t$ with $t(y)=0$ and $dt=\alpha$ in the special fiber as well. Indeed $\mathcal C(\alpha)=0$ and $\alpha(y)$ is a unit; normalize a rational primitive locally by removing a $p$-th power principal part. Its jet in degrees $<p$ agrees with the good reduction of the ordinary Taylor integral at the characteristic-zero auxiliary point. By (2), (3) and the simple zero of $u_i$,
$$
             K_i=A/t+B+Ct+O(t^2),\qquad A\ne0,\qquad
                           -6C/A=\bar S_i(y),                        \tag{7}
$$
up to addition of a local $p$-th power. To see the last equality, take the horizontal solution vanishing at $y$ with period proportional to $h_i$ and any independent local solution. Their quotient in reciprocal order has derivative proportional to $\kappa_i/h_i^2$ through the needed degree. Through the linear term it is an affine transform of the representative in (7), because the correction in (3) has order at least $p-1$. The quotient has Schwarzian $S_i$, as does its reciprocal. Expanding the reciprocal of $A/t+B+Ct+\cdots$ gives Schwarzian $-6C/A$ at zero, independently of $B$. Only the first few terms of the integral differential equation are used.

The residues of $K_i\,dt,K_i^2\,dt,K_i^3\,dt$ at $y$ are respectively $A$, $2AB$ and $3A^2 C+3AB^2$. Cartier takes their $p$-th roots as residues; these Cartier forms have at most simple poles since $p>3$. The coefficient of $(dt/t)^2$ in $\Delta_i$, raised to the $p$-th power, is therefore
$$
       4 A(3A^2 C+3AB^2)-3(2AB)^2
                    =12 A^3 C=-2A^4\bar S_i(y)\ne0.                \tag{8}
$$
This proves the double-pole assertion and shows precisely where the global nonvanishing comes from. In particular, for any fixed degree bound, taking sufficiently many such points shows independence of the seven $\Delta_i$ over rational coefficients of that bounded pole degree: at the separate double poles, away from the coefficient poles, the coefficient of the selected factor must vanish. More zeros than its pole degree make it zero. The number of required points depends on the degree bound.

There is also a canonical primitive for each chosen equation (3). Since $m_{i,1}$ has nonzero residues at the selected points, put
$$
        K_i^\natural=K_i-
                 \left(\frac{m_{i,2}}{2m_{i,1}}\right)^p .
$$
It is unchanged by the ambiguity in the primitive and satisfies $\mathcal C((K_i^\natural)^2\alpha)=0$. At the old point $x$ let $l_i=\operatorname{ord}_x m_{i,1}\ge1$. Then $\bar H_{p+2}\ne0$ precisely when $K_i^\natural$ has a pole of order $p l_i$ at $x$. This follows from (5): a nonzero second value gives the quotient a pole of order $l_i$; a zero second value gives pole order at most $l_i-1$. The original normalized $K_i$ has pole order one. This describes the original marked reading of the global forms. Their nonzero poles away from $x$ do not yet establish a nonzero value (1) at infinitely many primes.
