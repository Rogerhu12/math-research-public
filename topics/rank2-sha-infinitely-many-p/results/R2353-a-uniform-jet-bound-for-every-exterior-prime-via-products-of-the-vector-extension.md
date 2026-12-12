# R2353 — A uniform jet bound for every exterior prime via products of the vector extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-uniform-jet-bound-for-every-exterior-prime-via-products-of-the-vector-extension.md)。以下保留全部证明正文。

# A uniform jet bound for every exterior prime via products of the vector extension

Let $C(z)=\sigma(z)^{90}R(P(z))$ be the true section of the [split jet estimate](../notes/2026-12-12-a-characteristic-ell-jet-bound-for-saturated-split-primes-of-the-original-numerator-gcd.md), where $P(z)$ is the additive parametrization of $E:y^2=x^3+1$, $dz=dx/(2y)$, and $R$ is the fixed rational function there. Put $b=\operatorname{ord}_0 C>0$, $u_j=C^{(j)}(0)$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. The section is invariant under $\mu_6$. Its Hurwitz coefficients are integral off a fixed set.

**Theorem.** For $m\ge2$ and a retained prime $\ell$ suppose
$$
                 u_j=0\bmod\ell\qquad(0<j<\ell,\ 6m\mid j).
$$
Then
$$
                \log\ell\ll_C \varphi(6m)\log(2m).                     \tag{1}
$$
There is no congruence condition on $\ell$. In particular (1) holds for **every** prime dividing the [original numerator gcd](../notes/2026-12-12-a-power-saving-for-the-proper-tame-overlap-of-the-original-numerator-gcd-and-a-logarithmic-gap-before-its-saturated-exterior-primes.md) $G(m)$ for large $m$. Indeed, in degrees at least $6m$ divisible by six the reference derivatives are then nonzero and integral at the retained primes. On the highly divisible rows constructed at the end of the split estimate this gives, for infinitely many $p$ of each study type,
$$
    m=(p-\chi_{-3}(p))/6,\qquad
       \max_{\ell\mid G(m)}\log\ell\ll_C p\log p/\log\log p.
$$
Use zero for an empty maximum. In particular inert exterior primes are covered too. This controls individual primes and leaves their total contribution open.

## A fixed algebraic group and its degrees

Use the extension $U$ of $E$ by the additive group in which the Weierstrass zeta function supplies the second coordinate of the additive arc. Here are details of the model and the uniformity needed below. Over $E-\{O\}$ take a fiber coordinate $Y$ and near $O$ take $Y-\rho$, where $\rho=-y/x$ has principal part $1/z$. This torsor has nonzero class in $H^1(E,\mathcal O_E)$, since a rational function with just one simple pole cannot exist. On the rational chart the group law adds the two $Y$ coordinates and adds
$$
                \frac{y(P_1)-y(P_2)}{x(P_1)-x(P_2)} .
$$
Indeed, in characteristic zero write $Y=\zeta_W(z)+h$ with $\zeta_W=\sigma'/\sigma$. The zeta addition formula and its constant period differences identify this law with addition in $(z,h)$ modulo the periods with their negative quasi-periods. The chart at $O$ is regular there since $\zeta_W-\rho$ is regular. This verifies regularity everywhere over the complex numbers (a rational map into these affine bundle charts with holomorphic coordinates is regular). The law and identities descend and spread out on inverting a fixed integer. See the [Weierstrass addition formulas](https://dlmf.nist.gov/23.10). Units $a\in\mu_6$ act by $[a]$ on the curve and $\bar a$ on $Y$. The invariant vector $\partial$ of the arc $h=0$ acts by $\partial Y=-x$ and the invariant derivation on the curve.

Work over $k=\overline{\mathbf F}_\ell$ outside this fixed exceptional set. Compactify to the ruled surface $\bar U$ by adding the section $D$ at infinity, and put $B=\pi^*[O]$. We have
$$
              D^2=B^2=0,\qquad D B=1.
$$
The normal bundle at infinity is trivial by the translations in the gluing. Both divisors are nef, and $D+B$ is ample by the surface criterion, since every horizontal curve meets $B$ positively and every fiber meets $D$. Fix a sufficiently large constant multiple very ample over the fixed model, shrinking the base once more. On the $r$-fold product use the Segre embedding of these models and the class
$$
           L=\sum_{i=1}^r(D_i+B_i),\quad N=2r,\qquad L^N=N!.
$$
For any irreducible component $W$ of codimension $c$ of a common zero scheme on an open chart defined by polynomials of degree at most $d$ in this embedding, with generic length $a_W$, we have
$$
          a_W\,\frac{L^{N-c}\cdot\overline W}{(N-c)!}
                        \le (C_1 N d)^c.                               \tag{2}
$$
Indeed homogenize to the same degree on the chart, then cut by $c$ general linear combinations at its generic point. They form a parameter ideal there, of length at least $a_W$, and the ambient local ring is regular. In the successive global intersections discard components contained in the base locus before the next cut. None discarded contains the generic point before codimension $c$. Bézout gives the upper bound $(C_1 d)^c L^N$ before normalization. This argument only needs finitely many equations by Noetherianity. Normalization here is important when $c$ is small.

## A jet lemma

For an invariant vector $V$ on $U^r$ write $\gamma$ for the length-$\ell$ jet given on functions regular at zero by
$$
           f(\gamma(t))=\sum_{i=0}^{\ell-1}(V^i f)(0)t^i/i!.
$$
This is a ring map by Leibniz. The analogous formula at any point is translation of this jet. Let $r,d\le (2m)^a$ for fixed $a$, with $1\le r\le 3m$, $d\ge1$. Suppose a nonzero polynomial on the product chart at zero, of degree at most $d$, vanishes on this jet through length $\lfloor\ell/2\rfloor$. We claim that if $\ell>(2m)^{A r}$ for a sufficiently large constant $A$ depending on $a$ and the fixed model, there are $c_i\in\mathcal O$, not all zero, with
$$
          \sum_{i=1}^r c_i\,d\pi_i(V)=0,\qquad
                         |c_i|\le (2m)^{A_0},                          \tag{3}
$$
where the tangent coordinates are taken via $dz$ and $A_0$ is independent of $A,r,m$. The coefficients in the tangent equation are reduced using the chosen embedding of the CM action.

Let $F$ be the polynomial. Choose $T$ strictly above $(C_2 N d)^{N+1}$, say the next integer, with $C_2$ a sufficiently large fixed constant, so $NT+1<\ell/2$. Form the germs $V_i$ cut out by
$$
                     V^h F=0,\qquad 0\le h\le iT
                            \quad(0\le i\le N)
$$
at zero. All contain zero and the initial one is proper. Two successive dimensions agree, so some irreducible component $Z$ through zero of $V_i$ is contained in $V_{i+1}$, using closures in $U^r$ when needed.

All these equations, even after translation by $z$ in a dense open of $Z$ near zero, can be used with degrees at most $C_3 d$ independently of $i,T$. To see this, take the coefficients in $t$ of $F(x+z+\gamma(t))$, clearing denominators invertible at $x=z=0,t=0$. This yields the same local ideal by a triangular change, since all factorials used are invertible. In each factor addition is given near the identity by fixed degree rational expressions regular there with a common unit denominator. Twice composing them costs a fixed degree per factor. A degree-$d$ Segre polynomial has degree at most $d$ in each factor. Equalizing the degrees in all factors by chart units gives the stated Segre degree, also for every coefficient after clearing. These representations hold on dense opens containing the required generic points.

Intersect the schemes $V_i-z$ for these $z$ near zero, meaning the equations just given on the chart at zero. The reduced germ is the germ of the stabilizer of $Z$. In fact a translation surviving the equations carries a dense open of $Z$ into $V_i$. To check this on a component of the reduced germ one may work on its product with $Z$, since the cleared equations vanish for each $z$ in the indicated dense open. The closure of the image in $U^r$ is irreducible, contains $Z$ and lies in the closure of $V_i$ on its chart, so equals $Z$. Conversely translations stabilizing $Z$ satisfy all the equations at the germ. Thus the component through zero is the reduced connected stabilizer $H$, a smooth group over $k$. It is proper since $Z$ is proper.

At the generic point of $H$ the common equations still contain the translate of the length-$T$ jet. Indeed $h+z$ belongs to $Z$ for $h\in H$, and the derivatives through $(i+1)T$ vanish generically on $Z$. If $V$ were transverse to $H$, a local equation of the smooth subgroup with nonzero derivative along $V$ would map in $k(H)[t]/t^T$ to $t$ times a unit. Thus the maximal ideal of the Artin local ring of the intersection there has nonzero $(T-1)$-st power and its length is at least $T$. This contradicts (2), using $L^{\dim H}\cdot\bar H\ge1$ and $N!\le N^N$ (more precisely $(N-c)!\le N^{N-c}$). Hence $V\in\operatorname{Lie}H$.

## Eliminating inseparable and vertical exceptions

Write $A'=\pi H\subset E^r$, $s=\dim A'$, $v=\dim H-s$, $c=N-s-v$, and $\Theta=\sum_i\operatorname{pr}_i^*[O]$ on $E^r$. This image is an abelian subvariety. Write $\kappa$ for the degree of the geometric generic fiber of $\bar H\to A'$ measured with $(\sum D_i)^v/v!$, including multiplicities. It is a positive integer by expansion in the individual fiber hyperplanes on $(\mathbf P^1)^r$. The generic fiber is the closure of a translate of the scheme kernel on the affine part. By the projection formula, nefness and (2),
$$
          \kappa\,\frac{\Theta^s\cdot A'}{s!}
               \le \frac{L^{s+v}\cdot\bar H}{(s+v)!}
               \le (C_4 N d)^c.                                        \tag{4}
$$
In particular the ordinary affine degree of the scheme kernel is at most $v!\kappa<\ell$. Indeed cut by $v$ generic affine linear forms, which homogenize to multidegree $(1,\ldots,1)$ on the fiber, counting the isolated affine intersections. The kernel is smooth: in the nonsmooth case the generic multiplicity on its reduced components is a nontrivial power of $\ell$ (equivalently the inseparable degree in the homomorphism onto its image). To see the divisibility directly, the reduced subgroup is smooth over the perfect field; quotienting the kernel by that subgroup gives a finite connected group scheme of length a power of the characteristic, and the quotient map is a torsor under the reduced subgroup. The group of components is trivial too, since it is killed by $\ell$ and the number of components is at most the degree. The kernel is then a linear subspace $W$ of $\mathbf G_a^r$: the line through any nonzero point of the kernel and zero contains the $\ell$ distinct multiples of the point. If the line were not contained, the number of intersection points would be at most the affine degree by the linear section bound. Smoothness upgrades the assertion on points to one on schemes.

Consequently the pushout of $U^r|_{A'}$ by $\mathbf G_a^r\to\mathbf G_a^r/W$ splits, since $H/W\to A'$ is an isomorphism. The $r$ torsor classes giving $U^r$ form a basis of $H^1(E^r,\mathcal O_{E^r})$ by the product formula. Their restrictions span $H^1(A',\mathcal O_{A'})$: this is the tangent map of the dual restriction, whose kernel is the dual of $E^r/A'$ by duality of abelian varieties. Thus the annihilator of $W$ has dimension at most $r-s$. In particular
$$
                    v\ge s,\qquad j=r-s\ge1,\qquad c\le2j.             \tag{5}
$$
The inequality $j\ge1$ follows from properness. We use here the usual dual exact sequence for an abelian subvariety and the tangent description of the Picard variety, as in Mumford, *Abelian Varieties*, and the [abelian varieties notes of Milne](https://www.jmilne.org/math/xnotes/AVs.html).

## Obtaining a short relation

If $s=0$ the projection of $V$ is zero, so (3) holds. Otherwise choose a coordinate projection $f:A'\to E^s$ of maximal isogeny degree $D_0$, putting the selected coordinates first. Such a projection exists by the positive expansion of $\Theta^s\cdot A'$. By (4) and (5)
$$
               D_0\le \Theta^s\cdot A'/s!\le(C_4 N d)^{2j}<\ell .
$$
The finite kernel is therefore étale, and it has at most $D_0^2$ homomorphisms to $E$ by decomposing it into cyclic factors. Write $g_h$ for the other $j$ coordinate maps. Pigeonholing the restrictions of $\sum u_h g_h$ with Eisenstein coefficients in a box gives a nonzero row $u$ with $|u_h|\ll D_0^{1/j}$ whose combination kills the kernel. Thus
$$
                      \sum_h u_h g_h=\sum_{i=1}^s e_i f_i
$$
for endomorphisms $e_i$ of $E$. Each entry of $g_h f^{-1}$ in the isogeny category has degree at most one. Indeed replacing the $i$-th selected coordinate by $g_h$ gives degree equal to $D_0$ times the degree of this entry, interpreting a non-isogeny as degree zero. This follows by triangular elimination after composing with $f^{-1}$, or by clearing a common multiplication denominator. The square root of degree is a norm on the rational endomorphism algebra, hence
$$
                      \sqrt{\deg e_i}\le\sum_h |u_h|.
$$
In particular $4\deg e_i<\ell$ for our choice of $A$. The commutator of $e_i$ with a primitive cube root of unity has zero differential and degree at most $4\deg e_i$. It must vanish, since every nonzero inseparable isogeny has degree at least $\ell$. The centralizer of this root in the endomorphism ring is exactly $\mathcal O$: after tensoring with an auxiliary rational prime field $\mathbf Q_q$, $q\ne\ell,3$, it injects on the rational Tate module into the two-dimensional centralizer of the root (its characteristic polynomial is $X^2+X+1$). The order already contains the maximal order $\mathcal O$. This argument works also on supersingular reductions. Taking differentials now gives (3) with a fixed $A_0$ by the bound for $D_0^{1/j}$. This proves the jet lemma.

## The rotation determinant

Put $\xi=\exp(2\pi i/(6m))$, $r=[\mathbf Q(\xi):K]=\varphi(6m)/2$. Choose a basis $\beta_1,\ldots,\beta_r$ over $K$ consisting of roots of unity such that
$$
             \xi^i=\sum_h a_{ih}\beta_h,\qquad
                          a_{ih}\in\{0\}\cup\mu_6.                    \tag{6}
$$
For a prime power $q^n\Vert 6m$ with $q\ge5$ take the first $\varphi(q^n)$ powers of a primitive $q^n$-th root. Express the last block via the negative sum of the previous blocks using the $q$-th roots. For $q=2,3$ take the first $q^{n-1}$ powers and absorb $q$-th roots into $K$. The products span and have the right cardinality, proving (6).

Fix a reduction into $k$ and let $v_h,w_i$ be the reductions of $\beta_h,\xi^i$. Assume for a contradiction $\ell>(2m)^{A r}$, enlarging $A$ as needed. Apply the jet construction with $V=(v_h\partial)_h$. There cannot be a relation (3): the nonzero algebraic integer $\sum c_h\beta_h$ then has norm divisible by $\ell$ and of absolute value at most $(r(2m)^{A_0})^{2r}<\ell$.

On $U$ define rational functions
$$
       g=90Y+\partial R/R,\qquad P_0=1,\qquad
                      P_{h+1}=(\partial+g)P_h .
$$
They are polynomials in $Y$ with top term $90^hY^h$ for $P_h$. On the arc $(P(z),\zeta_W(z))$ they give $C^{(h)}(z)/C(z)$. On the chart at the identity, $g$ has at most a simple pole along the base parameter $t_0=-x/y=0$; thus $t_0^h P_h$ is regular at the identity. Let $\lambda_i:U^r\to U$ be addition with coefficients $a_{ih}$ from (6). Consider
$$
                 Q=\det\big(w_i^h P_h\circ\lambda_i\big)_
                                      {0\le h,i<m}.
$$
Its highest total fiber degree part is a nonzero constant times the Vandermonde in the forms
$$
                     w_i\sum_l\bar a_{il}Y_l .
$$
Indeed every addition correction lies in the base field of rational functions on $E^r$. Distinct rows of (6) for $0\le i<m$ cannot be proportional even after reduction: their supports would agree and a nonzero entry ratio would be a sixth root, forcing exact proportionality before reduction by injectivity on $\mu_6$, hence $\xi^{i-i'}\in\mu_6$. This proves $Q\ne0$.

Clear the determinant on the chart at zero. The result is a nonzero polynomial of degree at most $(2m)^a$ for a fixed $a$. For details, on a fixed affine chart take a common denominator $J$ for $g$ and the invariant derivatives of the finitely many affine coordinates. It can be taken to be a unit at zero times $t_0$ locally, since these derivatives are regular and $g t_0$ is regular there. Then $J^{2h}P_h$ is represented by a polynomial of degree $O(h+1)$ by induction, differentiating a polynomial numerator and $J$ with the fixed coordinate formulas. Compose with each $\lambda_i$ by a balanced binary tree of additions using morphism charts regular at zero. The number of levels is $O(\log(2r))$, with a fixed multiplicative degree cost at each level after clearing coordinate denominators. The resulting degrees are polynomial in $m$, as are the degrees after multiplying by all entry denominators and expanding the determinant. Homogenizing separately in the factors gives the asserted Segre bound.

The translated jet $\lambda_i\gamma$ at the identity has vector $w_i\partial$, by functoriality of invariant derivatives. In characteristic zero it is the additive arc with argument $\xi^i t$. All regular chart functions on it reduce through degree $\ell-1$ by the invariant derivative formula. In particular $t_0$ has first coefficient $w_i\ne0$. Take the truncations $f_i(t)$ of $C(\xi^i t)$ in the residue field through that degree. They have order $b$, and
$$
                      \sum_{i=0}^{m-1} f_i=0
$$
by sixth-root invariance, the rotation sum, the zero constant and the hypothesis. For any lifts of the regular jet coordinates to formal series, the evaluated entries satisfy
$$
       w_i^h P_h(\lambda_i\gamma)=
                 f_i^{(h)}(t)/f_i(t)+O(t^{\ell-h-2b-1}).
$$
Here rational evaluations can equivalently be made on separate formal lifts of the individual $\lambda_i\gamma$ on $U$. To verify the error, multiply the characteristic-zero identity by $t_0^h C(\xi^i t)$, use the regularity of $t_0^h P_h$ and reduce through degree $\ell-1$. Multiplying by $t_0^h$ compensates for every derivative of a truncated term. Finally divide by a series of order $h+b$. This even gives the stronger error $O(t^{\ell-h-b})$. Formal lifts exist by smoothness. Taking lifts on the product and composing with the additions gives the same bound.

The determinant of the main terms is zero by summing the columns before dividing by the $f_i$. Every evaluated entry has order at least $-h$ and the clearing factors have nonnegative order. Thus the cleared polynomial has order at least $\ell-O_C(m^2)$ along the jet. The jet lemma applies and contradicts the norm bound following (6). All choices require only a fixed enlargement of $A$ after $a$ has been fixed. This proves (1).
