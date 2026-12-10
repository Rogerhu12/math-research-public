# The height and exact degree of an antipodal plane model count all original exceptional invariants

Let $H(u/v)=\max(|u|,v)$ for coprime integers $u,v$ with $v>0$. For a prime $p>37$, let $A_p(X)$ be the set of non-CM rational $J$ with $H(J)\le X$ for which some elliptic curve $E/\mathbf Q$ of invariant $J$ has nonsurjective mod-$p$ representation. Put

$$
             \delta_p=(p^2+1)(p-1)/2.

$$
There is an absolute implied constant, independent of the quadratic Cartan quotient field, such that for $X\ge2$

$$
                  |A_p(X)|\ll p^{12} X^{2(p+2)/\delta_p}.                  \tag{1}

$$
In particular, for every $\epsilon>0$,

$$
             \#\bigcup_{p>37} A_p(X) \ll_\epsilon X^\epsilon.              \tag{2}

$$
The count is of original $j$-invariants and includes every rational denominator, every actual quadratic field and the existential quantifier over $p$. The count of pairs $(J,p)$ satisfies the same bound. For integer $J$ both counts admit the rate, for all sufficiently large $X$,

$$
       \ll \exp\!\left(C\log X
                  \left(\frac{\log\log\log X}{\log\log X}\right)^2\right) . \tag{3}

$$
Here $C$ is absolute. A level-tail version of (1) gives

$$
     \sum_{p\ge Y,\ p>37}|A_p(X)|
       \ll (\log(2X))^{C_1}\exp(C_2\log X/Y^2) \quad (Y\ge 2),           \tag{4}

$$
with absolute constants. Thus levels $p\ge\sqrt{\log X/\log\log X}$ contribute at most polylogarithmically many pairs.

## A rational modular function on the original normalizer quotient

Let $V=\mathbf F_p^2$. In the nonsplit Cartan $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ in $\mathrm{PGL}(V)$ let $h$ be its unique element of order two. It permutes the $p+1$ one-dimensional subspaces of $V$ without a fixed line. It induces a partition $\mathcal M$ into $(p+1)/2$ unordered pairs. It determines the Cartan: a trace-zero lift $H$ generates the quadratic field algebra, whose invertible elements are the linear centralizer of $H$. A lift of any element centralizing $h$ projectively sends $H$ to $\pm H$ by conjugation, since $H^2$ is a nonzero scalar. Conversely all linear normalizers of the field algebra send $H$ to one of those two elements, by identity or conjugation on its trace-zero line. Thus the projective centralizer of $h$ is the full nonsplit Cartan normalizer. The stabilizer of the pairing equals this centralizer, since a permutation preserving the pairs commutes with their partner involution.

For a line $i$ in a marking of $E[p]$, write $j_i=j(E/i)$. On the open full-level modular curve these are regular functions, as they are pullbacks of $j$ under the quotient-isogeny maps to $Y(1)$. Define

$$
                       S_{\mathcal M}=\sum_{\{i,k\}\in\mathcal M} j_i j_k .

$$
Change of marking permutes the isogeny quotients and the matching. Hence $S=S_{\mathcal M}$ descends to a function defined over $\mathbf Q$ on $X_{\rm ns}^+(p)$: the pairing datum up to change of labelling has that normalizer as stabilizer and the construction $i\mapsto E/i$ commutes with base change. This is also the antipodal pairing of a necklace in the moduli description of Rebolledo and Wuthrich. For every original $E/\mathbf Q$ with mod-$p$ image contained in the normalizer, the Galois-stable pairing gives the rational value $S(E)$ by this formula, regardless of the quotient character or twist. We use the remaining-image result [R1](R1-exact-remaining-image.md) for containment at each exceptional $p>37$. [Rebolledo–Wuthrich, *Computing with necklaces on elliptic curves*, §1](https://arxiv.org/abs/2509.01816).

## Cusp expansions, generic separation and the precise degree

Over $\mathbf C$ the $j_i$ at the standard full-level cusp are $j(p\tau)$ and $j((\tau+k)/p)$ for $k\in\mathbf F_p$. In the variable $s=\exp(2\pi i\tau/p)$ their leading terms are $s^{-p^2}$ for the distinguished line and $\zeta_p^{-k}s^{-1}$ for each other line. These expansions follow from $j(q)=q^{-1}+744+\cdots$ and the index-$p$ quotient lattices. There is precisely one summand of $S_{\mathcal M}$ involving the distinguished line. Its leading term $\zeta_p^{-k}s^{-(p^2+1)}$ recovers its partner $k$, since the other summands have pole order at most two.

If two matchings in the geometric orbit give the same function, their partners of the distinguished line agree by this expansion. Transport both by a determinant-one change of marking. The two transported functions remain equal. Since $\mathrm{PSL}_2(\mathbf F_p)$ is transitive on lines, this recovers the partner of every line in the two original matchings. The matchings coincide. The field of the geometrically connected full-level component over $\mathbf C(j)$ has deck group $\mathrm{PSL}_2(\mathbf F_p)$, so the stabilizer calculation gives

$$
          \mathbf C(j,S)=\mathbf C(X_{\rm ns}^+(p)).

$$
The plane map $[1:j:S]$ is therefore birational onto its image, a geometrically integral projective curve defined over $\mathbf Q$.

The order of the arithmetic projective group is $p(p^2-1)$, while the projective normalizer has order $2(p+1)$. Since the Cartan norms give every determinant class, its geometric index is also $n=p(p-1)/2$. Each cusp on the quotient has width $p$: the full width is $p$ because a nonidentity power of a projective unipotent generator cannot lie in a conjugate of the normalizer of order $2(p+1)$. Thus there are $n/p=(p-1)/2$ geometric cusps, and $s$ at the full-level cusp remains a uniformizer on the quotient. The computation of the leading term works at every cusp after transport. There $S$ has pole order $p^2+1$ and $j$ has pole order $p$. There are no other poles. Consequently the complete pole divisor required for the three sections $1,j,S$ has degree $\delta_p$. These sections in that divisor have no common zero, since $1$ suffices away from cusps and the rescaled leading coefficient of $S$ is nonzero at every cusp. Their map is generically of degree one, so the degree of the projective plane image is exactly $\delta_p$.

## The height on this plane image

Write $J=u/v$ as above and $m=p+1$. The polynomial

$$
                      F(Y)=v^m\Phi_p(u/v,Y)\in\mathbf Z[Y]

$$
has leading coefficient $v^m$ and roots $j_i$, counted with multiplicity. Here $\Phi_p$ is monic in $Y$ and of degree $m$ in each variable. Bröker and Sutherland's classical modular polynomial bound gives

$$
           \log \|F\|_\infty \le m\log X+O(p\log p)

$$
with an absolute constant: each coefficient uses at most $m+1$ terms of size at most $X^m\|\Phi_p\|_\infty$. [Bröker–Sutherland, Theorem 1](https://arxiv.org/abs/0909.3442).

For clarity, the absolute logarithmic heights of the roots satisfy

$$
                    \sum_i h(j_i)\le \log\bigl(\sqrt{m+1}\,\|F\|_\infty\bigr).

$$
Indeed, work over any splitting number field with the usual normalized place weights. At a nonarchimedean place the sum of the logarithms of $\max(1,|j_i|)$, plus the logarithm of the absolute leading coefficient, equals the log Gauss norm of $F$, which is at most zero for integral coefficients. At an archimedean place the corresponding expression is the log Mahler measure of $F$, bounded by the log of its coefficient Euclidean norm by Jensen's formula and Cauchy's inequality. On summing, the leading coefficient cancels by the product formula. Every label occurs in exactly one product in $S$. At a nonarchimedean place $\max(1,|S|)\le\prod_i\max(1,|j_i|)$, and at an archimedean place the factor $m/2$ suffices on the right. It follows that the point in the plane with rational coordinates $[1:J:S]$ has

$$
          h([1:J:S])\le h(J)+h(S)\le(p+2)\log X+O(p\log p).

$$
This argument covers denominators and imposes no transitivity condition on the specialized division fields.

Castryck, Cluckers, Dittmann and Nguyen's Corollary 3.1.2 (the plane case of their Theorem 2) bounds the number of rational points of multiplicative height at most $B$ on any integral projective plane curve of degree $\delta$ by $c\delta^4 B^{2/\delta}$, with $c$ independent of the equation. Choose one rational point $[1:J:S]$ for each $J\in A_p(X)$. Distinct $J$ give distinct plane points even at specializations where the plane map might identify distinct necklaces. Substitution gives (1), since $\delta_p^4=O(p^{12})$ and $\exp(O(p\log p)/\delta_p)$ is bounded. [Castryck–Cluckers–Dittmann–Nguyen, Corollary 3.1.2](https://arxiv.org/abs/1904.13109).

## Summing all occurring prime levels

Masser and Wüstholz, Theorem (a), use the absolute logarithmic height $h(J)$. Over $\mathbf Q$ their result gives $p\ll(1+\log X)^\gamma$ for an absolute $\gamma$ and each nonsurjective prime of an original non-CM curve. The determinant over $\mathbf Q$ is surjective. Summing (1) over this range gives (4), as $2(p+2)/\delta_p\ll 1/p^2$. [Masser–Wüstholz, p. 247](https://archive.mpim-bonn.mpg.de/id/eprint/2936/1/preprint_1991_39.pdf).

Given $\epsilon$, choose a fixed $Y$ such that $C_2/Y^2<\epsilon/2$ in (4). The finitely many $37<p<Y$ each give only finitely many $J$ by Faltings. Indeed the complex gonality bound of Abramovich, $7n/800$, exceeds two at the displayed index $n=p(p-1)/2$ for $p\ge41$. Summing the finitely many fixed-level counts and absorbing the logarithmic factor of (4) proves (2), including its pair-count version. [Abramovich, Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012), [Faltings](https://doi.org/10.1007/BF01388432).

For (3), put $L=\log X,\ l=\log L,\ l_3=\log l$ and first count $|J|\le \exp(L/l^2)$ trivially. Even for pairs the preceding bound on the number of possible primes contributes just a power of $\log(2X)$, absorbed by (3). For the remaining integral $J$ one has $\log\log|J|\ge l-2l_3\ge l/2$ for large $X$. On the rational point of $X_{\rm ns}^+(p)$ above $J$, the integral height bound of Bajolet and Sha gives

$$
             \log|J| < 41993\,13^p p^{2p+7.5}(\log p)^2 .

$$
Hence $l\ll p\log p$, so $p\gg l/l_3$. Apply (4) at this lower endpoint, absorbing its polylogarithmic factor into (3). [Bajolet–Sha, Theorem 1.2](https://arxiv.org/abs/1203.1187).

## An explicit rate for unrestricted rational denominators

For all sufficiently large $X$, the count of all rational pairs $(J,p)$ in (2) satisfies

$$
          \sum_{p>37}|A_p(X)|
             \ll\exp\!\left(C_3\frac{\log X}{(\log\log X)^{1/6}}\right).    \tag{5}

$$
This bound uses an upper bound for the *number* of points at small levels and hence requires no height bound for individual points on those modular curves.

To bound the coefficients of the affine equation use an indeterminate $Z$ for $j$ and take the product $G(Z,T)=\prod_{\mathcal M'}(T-S_{\mathcal M'})$ over the $n=p(p-1)/2$ matchings in the geometric orbit. By the generic separation just proved, and because the normalizer has full determinant, this is the minimal polynomial of $S$ over $\mathbf Q(Z)$. All its roots are sums of products of roots of the monic $\Phi_p(Z,Y)$. Thus its coefficients are integral over $\mathbf Z[Z]$ and lie in $\mathbf Q(Z)$. The ring $\mathbf Z[Z]$ is integrally closed, giving $G\in\mathbf Z[Z,T]$. It is the irreducible affine equation of our plane model and has total degree $\delta_p$.

For $|z|=1$ in $\mathbf C$, the monic $\Phi_p(z,Y)$ has coefficient Euclidean norm at most $(p+2)^{3/2}\|\Phi_p\|_\infty$. Its Mahler measure bounds every $|S_{\mathcal M'}(z)|$ after multiplying by $(p+1)/2$, by the disjoint-pair argument above. This holds first at all $z$ off a finite branch set, which suffices by continuity for bounds on the product $G$. Consequently $|G(z,t)|\le\exp(C n p\log p)$ on the unit torus $|z|=|t|=1$. The two-variable Cauchy coefficient bound gives $\log\max(3,\|G\|_\infty)=O(p^3\log p)$.

The smooth normalization has genus greater than one, so the smooth rational points of the affine model form a finite set, and there are only finitely many geometric singularities. Apply Rémond's bound for the finite set of rational zeros of an integer polynomial of degree $D$ and coefficients of absolute value at most $M\ge3$. In the 2010 bound the cardinal is at most $\exp(5^{D^4}(\log M)(\log\log M))$, giving here at most $\exp(\exp(C_4p^{12}))$, uniformly in the original level. [Rémond, *Nombre de points rationnels des courbes*, Proc. Lond. Math. Soc. 101 (2010), 759–794](https://doi.org/10.1112/plms/pdq005).

Take $L=\log X$ and $Y=c(\log L)^{1/12}$ with $c>0$ absolute and small enough that $\exp(C_4Y^{12})\le\sqrt L$. The total contribution of all $p<Y$ is at most $Y\exp(\sqrt L)$. Substitute the same $Y$ in (4); its exponential becomes $\exp(O(L/(\log L)^{1/6}))$, which absorbs both the low-level contribution and the powers of $\log(2X)$. This proves (5).

The use of an auxiliary coordinate made out of isogeny neighbors and a degree-uniform determinant bound is related to Yu Fu's construction over a family of pairs of elliptic curves whose factors specialize to isogenous curves. Here the pairing is the antipodal involution in the one original curve's exceptional projective representation, with a level dictated by that representation. Its cusp-by-cusp recovery gives the plane degree and its disjoint pairs give the specialization height used in (1). The estimates allow an infinite sequence of exceptional rational invariants and do not bound the maximum exceptional prime independently of the invariant. [Fu, §§4–5](https://arxiv.org/abs/2308.11122).
