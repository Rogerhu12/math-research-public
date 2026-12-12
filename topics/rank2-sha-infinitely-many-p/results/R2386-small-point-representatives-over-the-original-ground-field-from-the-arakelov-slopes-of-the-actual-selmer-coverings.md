# R2386 — Small point representatives over the original ground field from the Arakelov slopes of the actual Selmer coverings

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-small-point-representatives-over-the-original-ground-field-from-the-arakelov-slopes-of-the-actual-selmer-coverings.md)。以下保留全部证明正文。

# Small point representatives over the original ground field from the Arakelov slopes of the actual Selmer coverings

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. For the original usual $y\in\operatorname{Sel}_n(E/\mathbf Q)$ write $z$ for its Weil–Châtelet image of order $e$. All prime divisors of $n$ are sufficiently large good split study primes. The implied constants below depend only on the fixed elliptic curve and the indicated ground field. Heights are absolute and the canonical height is for $[O]$.

1. For the **whole multiplication covering** there is a nontorsion point $Q$ such that, writing $D=\mathbf Q(Q)$,
$$
 \kappa_n(Q)=y|_D,\qquad e\mid[D:\mathbf Q],\qquad
 [D:\mathbf Q]\le n^2,\qquad \widehat h(Q)\ll_E\log(2n).               \tag{1}
$$
If $e=n$ there is also a nontorsion point realizing the entire same lift with the different bounds
$$
                      [D:\mathbf Q]=n,\qquad
                       \widehat h(Q)\ll_E n\log(2n).                    \tag{2}
$$
2. Over $K$ choose the one-sided CM factor $(\alpha)$ of norm $n$, set $\beta=\bar\alpha$, and use the projected isogeny lift $y_\beta=[\alpha]\operatorname{pr}_\beta(y)|_K$. There is a nontorsion $Q$ with
$$
 \kappa_\beta(Q)=y_\beta|_{K(Q)},\qquad
 e\mid[K(Q):K],\qquad [K(Q):K]\le n,\qquad
                         \widehat h(Q)\ll_E\log(2n).                   \tag{3}
$$
In particular a class of exact order $n$ is realized in its minimum possible degree $n$ over the **fixed field $K$** with logarithmic point height. The original rational class retains order under projection: restriction at odd primes identifies the rational classes with conjugation invariants over $K$, and conjugation exchanges the two CM slots.
3. In the scalar field $L=K(T)$ of a generator $T$ of $E[\alpha]$, every everywhere virtual radical, whether or not it is Selmer, has an integral representative with
$$
                 h(a)\le {n\over2}\log\operatorname{rd}(L)+O(n)
                       \le {n\over4}\log n+O_E(n).                    \tag{4}
$$
This improves the bound in [R2366](../notes/2026-12-12-small-arithmetic-representatives-for-every-virtual-radical-and-a-quadratic-height-cost-for-replacing-them-by-points.md) by applying Minkowski to the divided ideal with its archimedean weights in a single step. Thus its normalized Weil fibers have $\widehat h(Q)\le\frac14\log n+O_E(1)$, and [the independent permutation fibers](../notes/2026-12-12-small-weil-fibers-for-every-usual-class-and-the-minimum-degree-needed-to-put-several-of-their-points-in-a-solvable-extension.md) satisfy the same bound under their height-zero translations. Allow the extra $\log b$ when applying a nonunit $n$th power $b^n$ to prescribe local conditions.

[R2267](../notes/2026-12-12-every-usual-class-has-a-cyclic-splitting-field-of-its-period-and-an-exact-weil-chatelet-kernel.md) supplies cyclic splittings over a Heegner ground field. [R2211](../notes/2026-12-12-a-common-northcott-field-for-the-integral-detection-of-all-elliptic-weil-chatelet-classes.md) gives towers on which representatives have arbitrarily large height gaps. For (1)–(3) both the degree and the height of the actual Kummer point are bounded over the original ground field, independent of the lift and of its scalar field of definition. No Galois condition is imposed on $D$.

## A single weighted Minkowski lattice for arbitrary virtual roots

Over any number field $L$ let $(a_0)=I^n$ for a fractional ideal $I$, and choose $\rho_0^n=a_0$. In the usual Minkowski embedding of $I^{-1}$ multiply each real coordinate, or complex plane, by $|\sigma(a_0)|^{1/n}$. The covolume is $2^{-r_2}\sqrt{|D_L|}$, because the archimedean determinant $|N_{L/\mathbf Q}a_0|^{1/n}$ cancels $N(I)^{-1}$. The body with all absolute coordinates at most $B$ has volume $2^{r_1}\pi^{r_2}B^{[L:\mathbf Q]}$. Minkowski therefore supplies $0\ne x\in I^{-1}$ with $|\sigma(x)||\sigma(a_0)|^{1/n}\le C\operatorname{rd}(L)^{1/2}$ in every embedding, with an absolute $C$. Now $a=a_0x^n$ is integral and has the claimed height. For the one-sided CM field all conductors over $K$ divide $\mathfrak f(\alpha)$ for fixed $\mathfrak f$. The conductor-discriminant formula and $[K:\mathbf Q]=2$ give $\log\operatorname{rd}(L)\le\frac12\log n+O_E(1)$. The point-height conclusion uses the exact uniform comparison of R2366.

## Integral coverings and their hermitian spaces of sections

Write $k=\mathbf Q$, $\phi=[n]$ for (1),(2), or $k=K$, $\phi=[\beta]$ for (3). The isogeny lift $v=y$ or $y_\beta$ defines its genus-one covering $\pi:C\to E$ over $k$: over an algebraic closure it is $\phi:E\to E$, twisted by translations in $E[\phi]$. Normalize the choice of torsor sign so that a point $P\in C(D)$ above $Q$ is equivalent to $\kappa_\phi(Q)=v|_D$. The class of $C$ has period $e$ in both cases.

Choose once a finite Galois extension $k'/k$ on which $E$ has everywhere good reduction. For this CM curve a fixed good full torsion level $r\ge5$, with the CM field included, suffices by potential good reduction, torsion-freeness of the principal $r$-adic congruence subgroup and Néron–Ogg–Shafarevich. On the abelian scheme $\mathcal E/\mathcal O_{k'}$ the kernel of $\phi$ is finite flat. The restricted class $v$ extends to a finite flat kernel torsor over $\mathcal O_{k'}$. In fact its local point Kummers extend by properness and the flat isogeny Kummer sequence, and the local-to-global criterion gives the integral class. Twisting the integral isogeny produces a smooth proper torsor $\mathcal C$ and a finite flat map $\pi:\mathcal C\to\mathcal E$. [Česnavičius, *Selmer groups as flat cohomology groups*, Corollary 4.2.](https://arxiv.org/abs/1301.4724)

Let $\overline{\mathcal P}$ be the canonically metrized rigidified symmetric line bundle for $[O]$ on $\mathcal E$. Concretely tensor $\mathcal O([O])$ by the inverse of its line at the origin pulled back from the base and take its cubist metric. Put first $\overline{\mathcal L}=\pi^*\overline{\mathcal P}$, of degree $d=\deg\phi$. Its point height at $P$ is $\widehat h(\pi P)$. After an integral extension trivializing the kernel torsor the pair becomes the abelian scheme with $\phi^*\overline{\mathcal P}$. Indeed a point of the finite flat torsor trivializes it over the integers of its field by properness. The integral space of sections commutes with this base change by fiberwise vanishing of $H^1$ for a line bundle of positive degree on genus one. Use the $L^2$ metric for normalized Haar measure at infinity, translated to the torsor. The normalized determinant slope of this space of rank $d$ is
$$
              \mu_d=-\tfrac12 h_F(E)+\tfrac14\log(d/(2\pi)),
                                                                         \tag{5}
$$
in the corresponding Faltings convention, and the section bundle is semistable. This is the cubist direct-image theorem on the trivializing extension; normalized degrees commute with extension, and any subbundle of larger slope downstairs would contradict semistability upstairs. The hypothesis on the polarization kernel in a Moret–Bailly model holds on the abelian scheme by finite flatness. [Pazuki, *Theta height and Faltings height*, Theorem 3.4(iv),(v), recording the Moret–Bailly slope formula.](https://www.numdam.org/item/BSMF_2012__140_1_19_0/)

For (2) we use a second line bundle with $d=n$. On the geometric trivialization its class is $n[O]$. This class is invariant under the twisted descent datum because $E[n]$ preserves it. Its Brauer obstruction over $k$ is zero: local solubility gives a point on $C$ everywhere locally, hence injectivity of $\operatorname{Br}(k_v)\to\operatorname{Br}(C_{k_v})$ and vanishing of the local obstruction. The global Brauer injection gives a genuine line bundle $\mathcal L_k$ on $C$. Generically $\mathcal L_k^n\simeq\pi^*\mathcal P_k$, since geometrically $[n]^*[O]\sim n^2[O]$ and the map on line-bundle classes to the geometric Picard group is injective. Fix such an isomorphism over $k$.

Extend $\mathcal L_k$ to an invertible sheaf on the regular model over $\mathcal O_{k'}$ by closure of a divisor. All vertical fibers are geometrically integral, so two extensions with identified generic line differ by a vertical divisor pulled back from the base. Adjust by such a divisor so that the vertical coefficients comparing its $n$th power with $\pi^*\mathcal P$ belong to $\{0,\ldots,n-1\}$. This normalization is unique with the prescribed generic identification and invariant under $\operatorname{Gal}(k'/k)$. Write the resulting $n$th power as $\pi^*\mathcal P\otimes\pi_{\rm base}^*J$. Metrize the base line $J$ to have normalized degree zero, equivariantly, using a common archimedean scaling on its identified generic line. Take the $n$th-root metric on $\mathcal L$. Its normalized point height is exactly $\widehat h(\pi P)/n$. After trivialization this $\overline{\mathcal L}$ differs from the cubist bundle of $n[O]$ by a hermitian base line of normalized degree zero: the difference is generically trivial, vertical on the integral model, with constant ratio of the translation-invariant-curvature metrics at infinity, and has degree zero by evaluating at the origin. Consequently it has the same semistability and slope (5). In all three cases the normalized arithmetic self-intersection of the resulting hermitian line is zero. For the natural pullback use the projection formula and the zero self-intersection on the abelian scheme, which follows also by comparing $[2]^*\overline{\mathcal P}=\overline{\mathcal P}^{\,4}$ with $\deg[2]=4$. For the degree-$n$ root bundle use its $n$th power and $\widehat{\deg}J=0$.

## Returning short sections to the original field

Write $V'$ for the integral section lattice on the good model. It has a semilinear action of $H=\operatorname{Gal}(k'/k)$: the good abelian scheme is canonical, the finite normal cover is its normalization in the function field of the given generic covering, and the line bundles with their indicated metrics have the invariant integral normalizations above. Set $V=(V')^H$ inside the original generic section space over $k$. For a fixed nonzero integer $a$ depending only on $k'/k$,
$$
             aV'\ \subseteq\ V\otimes_{\mathcal O_k}\mathcal O_{k'}
                       \ \subseteq\ V'.                              \tag{6}
$$
To see this take a fixed $k$-basis of $k'$ of algebraic integers and its trace-dual basis. For $s\in V'$ its coefficients in this scalar basis are the semilinear traces of the trace-dual basis elements times $s$, by generic Galois descent. Clearing the fixed denominators puts all those traces in $V$. Thus the normalized determinant slope on the original lattice differs from (5) by $O_E(1)$. For any nonzero $s\in V$ its archimedean norm for the real Minkowski lattice is at least $c_E e^{-\mu_d}$, by semistability upstairs applied to the line generated by the integral section. Indeed its normalized degree is minus the average of the logarithms of the archimedean norms, and saturation can only increase degree.

Let $D_0=[k:\mathbf Q]d$ be the real lattice dimension. For the Euclidean norm obtained by summing the archimedean squared norms, the covolume is at most $\exp(-D_0\mu_d+O_E(D_0))$ by (6) and the fixed base discriminant. Minkowski's second theorem and the Euclidean ball volume give
$$
     \prod_{j=1}^{D_0}\lambda_j
                \ \le\ (C_E\sqrt{D_0}\,e^{-\mu_d})^{D_0}.
$$
The lower bound for $\lambda_1$ then gives $\lambda_{\lceil 7D_0/8\rceil}\le d^{C_E}$ for all sufficiently large $d$ (adjust finitely many small degrees). Independent real lattice vectors span over $k$ a space of dimension at least their number divided by $[k:\mathbf Q]$. We obtain a $k$-space $W$ of dimension greater than $3d/4$ with a $k$-basis of integral sections of norms at most $d^{C_E}$. This argument only uses a large subspace, and is uniform in the global class or its lift.

If $s\ne0$ is any of these integral linear combinations, let its geometric zero divisor in the generic fiber be $\sum m_P[P]$, counted over an algebraic closure. The arithmetic intersection formula for its section and the vanishing self-intersection proved above give
$$
       \sum_P m_P h_{\overline{\mathcal L}}(P)
            \ \le\ d\, [k':\mathbf Q]^{-1}
                      \sum_{\sigma:k'\hookrightarrow\mathbf C}
                               \log\|s\|_{2,\sigma}.                 \tag{7}
$$
An effective vertical zero component contributes nonnegatively and may be discarded. At infinity $c_1(\overline{\mathcal L})$ is $d$ times normalized Haar measure; Jensen bounds the integral of $\log\|s\|$ by $\log\|s\|_2$. This proves (7), with the usual normalized arithmetic degrees. All the heights on its left are nonnegative.

## A pencil whose moving points are defined over the fields of their images

We give details to avoid needing Hilbert irreducibility or an unbounded choice of hyperplane. Take a nonzero short $s_0\in W$. Choose $s_1\in W$ with coefficients in the short basis of polynomial size such that the common base divisor of $s_0,s_1$ is the full base divisor $B$ of $W$ and such that $u=s_1/s_0$ is invariant under no nonzero geometric translation by $\ker\phi$. The action on $C$ here is the ordinary geometric translation after trivializing the torsor. To obtain the first condition, for each zero of $s_0$ with excess multiplicity over $B$ exclude the subspace of sections also having that excess at least one. These are proper subspaces, at most $d$ in number. To obtain the second condition fix $0\ne\tau\in\ker\phi$. The sections with $s/s_0$ invariant under $\tau$ have dimension at most $\max(1,\lfloor d/\operatorname{ord}(\tau)\rfloor)$: invariant rational functions descend to the elliptic quotient by this translation, and their permitted pole divisor downstairs has degree at most $d/\operatorname{ord}(\tau)$ by pullback. These are again proper subspaces of $W_{\bar k}$. In (1),(3) the kernel has cardinality $d$, and in (2) it has cardinality $d^2$. It is enough to exclude one generator for each subgroup of prime order, or simply all $d^2$ nonidentity elements in (2). Using coefficients of size $O(d^2+1)$ therefore suffices in all cases. To justify the avoidance, for each proper subspace take a nonzero linear form vanishing on it. On an integer coefficient grid of side larger than the number of forms their product cannot vanish identically, by the elementary polynomial grid bound. The chosen section is integral and still has norm at most $d^{O_E(1)}$.

The moving degree $d'=d-\deg B$ is at least $\dim W>3d/4$ by Riemann–Roch on genus one applied after removal of $B$. The rational function $u$ has degree $d'$ and no common moving zero and pole. For each $0\ne\tau\in\ker\phi$, the equation $u(X)=u(X+\tau)$ has at most $2d'$ solutions, counting also common poles via the diagonal divisor on $\mathbf P^1\times\mathbf P^1$. Thus excluding polynomially many target values suffices to ensure that $\pi$ separates every pair of moving points in the same fiber of $u$. The finitely many branch values of $u$ (at most $2d'$) and the images of $B$ may also be excluded.

We may further exclude all torsion images of moving points of degree at most $d$ over $k$ at polynomial cost. For this fixed CM curve, torsion points of individual order $M$ have degree over $k$ at least $c_E\varphi(M)$: the CM adelic image over $K$ has finite index in the adelic Cartan and its scalar action contains a subgroup of fixed finite index in the rational homotheties. Passing from $\mathbf Q$ to $K$ can only lower the degree. Since $\varphi(M)\ge\sqrt{M/2}$, this bounds $M$ by $O_E(d^2)$. There are $O_E(d^6)$ geometric torsion points of these orders and at most $\deg\phi\le d^2$ inverse images on $C$ for each. All their $u$-values form a set of polynomial size. Therefore there is an integer $j$ of magnitude $d^{O_E(1)}$ outside all forbidden values. The section $s_1-js_0$ has norm at most $d^{O_E(1)}$ and its moving part consists of $d'$ distinct points, none with torsion image.

For a moving point $P$ put $Q=\pi P$. If an automorphism fixing $k(Q)$ moves $P$, it sends it to another moving point in the same rational fiber, differing by a nonzero element of $\ker\phi$. This is excluded. Hence $k(P)=k(Q)$, so the actual point Kummer identity holds over the field of $Q$ itself. Moreover $e\mid[k(Q):k]$ by corestriction. The total in (7) is $O_E(d\log(2d))$ and the nonnegative moving part has degree greater than $3d/4$. Some moving point therefore has $h_{\overline{\mathcal L}}(P)\ll_E\log(2d)$. For $d=\deg\phi$ this gives (1) and (3). For (2) every closed point degree is divisible by $e=n=d$, so the entire rational degree-$d$ divisor is already reduced and irreducible and its moving degree is $n$. Its point height for the degree-$n$ bundle is $\widehat h(Q)/n$, which gives (2).

These estimates give low-height point representatives over fields of uniformly controlled degree for every true finite usual lift. They give no bound for how many independent such classes can occur at indefinitely increasing thickness for a given prime.
