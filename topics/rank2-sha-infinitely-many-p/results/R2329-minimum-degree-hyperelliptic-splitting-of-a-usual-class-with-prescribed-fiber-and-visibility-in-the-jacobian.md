# R2329 — Minimum-degree hyperelliptic splitting of a usual class with prescribed fiber and visibility in the Jacobian

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-minimum-degree-hyperelliptic-splitting-of-a-usual-class-with-prescribed-fiber-and-visibility-in-the-jacobian.md)。以下保留全部证明正文。

# Minimum-degree hyperelliptic splitting of a usual class with prescribed fiber and visibility in the Jacobian

Let $k$ be a number field, $E/k$ an elliptic curve with origin $O$ and $X:E\to\mathbf P^1$ its Weierstrass double cover. Fix a usual class $\xi\in\Sha(E/k)$ of odd order $n>1$ and the associated normalized Brauer class $\beta$ on $E$. Write $E$ as $Y^2=F_3(X)$ with $F_3$ a separable cubic. We construct rational functions
$$
    r(Z)=-A(Z)/B(Z),\qquad
    A\text{ monic of degree }n,\quad 0\ne B,\quad
    \deg B\le n-2,\quad (A,B)=1.                                        \tag{1}
$$
The smooth projective curve $C$ of
$$
                          Y^2=F_3(r(Z))                                  \tag{2}
$$
is geometrically integral and the natural map $f:C\to E$ has degree $n$. It satisfies
$$
                f^*\beta=0,\qquad g(C)\le2n-2.                           \tag{3}
$$
This is the smallest possible degree of a finite cover splitting the Brauer class. There are two options for the construction.

- Given any $a\in k$ with $F_3(a)\ne0$, we may require $r(0)=a$. The full fiber of $X$ at $a$ lifts to $C$ with unchanged residue fields.
- We may instead require $\deg B=n-2$ and two distinct $k$-points of $C$ over $Z=\infty$, both mapping to $O$.

If $n=p^e$ and $E[p]$ is irreducible over $k$, then $2\le g(C)$, $f^*:E\to J_C$ is a closed immersion, and
$$
             \xi\in\ker[H^1(k,E)\longrightarrow H^1(k,J_C)].              \tag{4}
$$
Thus the ambient abelian variety for visibility can be taken to be a hyperelliptic Jacobian with this explicit equation and a prescribed fiber. For $389\mathrm a1$ this applies at all sufficiently large primes, in particular with the fiber containing the rational basis point $(0,0)$ in the original equation. For general visibility in abelian varieties see [Agashe and Stein, Section 2](https://wstein.org/papers/visibility_of_sha/jnt_version.pdf). The requirements of a double cover of the line, minimum degree over $E$, and a specified fiber are relevant here to the [single K3 residue](../notes/2026-12-12-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md). This splits the actual residue by extending its field, without multiplying a residue by a ramification index.

## A twisted bundle of rank $n$ and degree one

Let $T$ represent $\xi$. As in the [integral cycle construction](../notes/2026-12-12-the-integral-relative-zero-cycle-of-a-sha-torsor-its-norm-kernel-and-universal-incidence.md), local solubility gives an actual degree $n$ line bundle on $T$, and a normalized twisted Poincaré bundle on $T\times E$ with twist pulled back from $\pm\beta$ on $E$. Tensor with the degree $n$ bundle and push to $E$. This has geometric rank $n$ by Riemann–Roch and geometric degree $-1$. To check the degree, over $\bar k$ choose an origin of $T$ and use the usual normalized Poincaré bundle. It has divisor class diagonal minus the two coordinate fibers, with square $-2$ and intersection zero with either fiber. Riemann–Roch on the product gives Euler characteristic $-1$ after tensoring. The higher direct image is zero. We may use this normalization after geometric splitting throughout: changing the chosen origin tensors by a degree-zero line bundle on the parameter curve. Equivalently one can work on the Picard gerbe of degree zero and then take this geometric trivialization.

Dualize to get a twisted bundle $W$ of geometric rank $n$, degree one and twist $\alpha=\pm\beta$. Its endomorphisms form an honest Azumaya algebra $\mathcal D$ of degree $n$. The generic algebra $D$ is division because the generic period is $n$, by injectivity of restriction from the smooth curve. At every closed point $z$ the class $\beta(z)$ vanishes by local solubility over $k(z)$ and the number field Brauer injection. Thus at such points one can choose quotient spaces of any dimension in a trivialization of the twist.

We use two properties of these bundles.

1. Every rank $n$ bundle with this twist is geometrically semistable. Indeed the maximal destabilizing subbundle would be canonical and descend as a twisted subbundle. This argument also works when a change of geometric trivialization involves a line bundle, since the Harder–Narasimhan filtration is compatible with tensoring by a line bundle. Its positive rank less than $n$ is impossible at the generic point of index $n$. In degrees $1$ and $-1$ semistability is stability.
2. Two rank $n$ bundles with this twist, geometric degree $-1$ and the same determinant in a common geometric trivialization are isomorphic over $k$. Geometrically this is the coprime case of [Atiyah, Theorem 7 and Corollary](https://math.berkeley.edu/~nadler/atiyah.classification.pdf). Their Hom sheaf has no twist. Its global sections commute with extension of the base field and form a one-dimensional vector space. Any nonzero $k$-section is an isomorphism after geometric extension and hence over $k$.

## The prescribed fiber

Put $D_a=X^*[a]$, a reduced divisor of degree two disjoint from $O$. Make two elementary modifications of $W$. For $W_a$ take the kernel of a quotient of geometric length one at each geometric point of $D_a$, choosing the quotient over each closed point's own field. For $W_O$ use a two-dimensional quotient of the fiber at $O$ killed by the maximal ideal. Both kernels are twisted bundles of degree $-1$. Their determinants agree geometrically since $D_a\sim2[O]$. Choose an isomorphism $W_O\simeq W_a$ as above. Using their inclusions in $W$ gives a rational endomorphism $U$ of $W$ mapping the first lattice isomorphically onto the second.

It is regular outside $O$, with at most a simple pole there. Indeed the lattice at $O$ contains the uniformizer times $W$, and the quotient has dimension two. The leading polar matrix has rank two by the elementary divisors. The determinant divisor is $D_a-2[O]$. Thus
$$
                       \operatorname{Nrd}(U)=c(X-a),\qquad c\in k^\times. \tag{5}
$$
This controls the entire matrix of poles, beyond the abstract [reduced-norm formula](../notes/2026-12-12-the-full-reduced-norm-group-of-a-genus-one-brauer-class-and-the-exact-local-order-in-quadratic-fibers.md).

The coefficients of the reduced characteristic polynomial are regular away from $O$ and have pole order at most two there. In a determinant minor any term of higher pole order would use at least three polar columns, which are dependent. The coefficient of $Z^{n-1}$ has at most a simple pole and hence is constant. Since $H^0(E,\mathcal O(2[O]))$ is spanned by $1,X$, the polynomial has the form
$$
                   \operatorname{Nrd}(Z-U)=A(Z)+XB(Z).
$$
By (5), $B(0)\ne0$ and $-A(0)/B(0)=a$.

## Two rational points above the origin

For this option prescribe the principal part of $U$ at $O$. Use a rational uniformizer $t$ with $X=t^{-2}+\cdots$ and $Y=t^{-3}+\cdots$ in a monic Weierstrass model. In a splitting at $O$ choose principal part
$$
                     t^{-1}\operatorname{diag}(1,-1,0,\ldots,0).
$$
The only obstruction to prescribing a simple polar part in $H^0(E,\mathcal D([O]))$ is its trace. Indeed $\mathcal D$ is self-dual by the trace form, the canonical line is trivial and $H^0(E,\mathcal D)=k$ by geometric stability. By Serre duality the boundary pairs with the scalar identity by the residue of the trace times an invariant differential. Thus the indicated principal part is attained over $k$. Again the characteristic polynomial is $A+XB$ as above, now with leading term $-Z^{n-2}$ in $B$ from the second elementary symmetric function of the polar matrix. Consequently $r(Z)$ has leading term $Z^2$ at infinity. The equation (2) has two rational branches there, with $Y/Z^3$ tending to $1,-1$. A monic Weierstrass model is available over $k$ in characteristic zero.

## The field and the Jacobian

In either construction the characteristic polynomial is irreducible over $k(E)$. It is a power of the minimal polynomial, since the commutative algebra generated by $U$ in a division algebra is a separable field. Galois conjugates of $U$ as eigenvalues have equal multiplicity. Any repeated factor with a coefficient having a pole at $O$ would contribute to the polynomial Gauss pole order by that multiplicity. More precisely the Gauss pole order is two because $B\ne0$, and Gauss valuations are multiplicative. The multiplicity divides both two and the odd integer $n$, so it is one. This also proves coprimality of $A,B$. The function $r$ has degree $n$ and the field of (2) is the maximal subfield $k(E)[U]$, splitting $D$. Injectivity into the function field proves (3) for the Brauer class.

Over $\bar k$, the degree $n$ rational function extension over $\bar k(X)$ is linearly disjoint from the quadratic extension $\bar k(E)$ by oddness. This proves geometric integrality. The branch divisor of (2) consists of the odd multiplicities over the four branch values of $X$. There are at most $4n-2$ of them, because $r$ has a pole of order at least two at infinity. Riemann–Hurwitz gives the asserted genus bound. In the first option the double cover over $Z=0$ is étale and its fiber maps isomorphically to $D_a$. In particular both options give a zero-cycle over $k$ of degree prime to $n$. Minimality of the degree of $f$ follows from the index of $D$.

For the last assertion, the normalized Brauer correspondence is functorial under $f$ in $H^1$ of geometric Picard groups. Hence $f^*\xi$ maps to zero in $H^1(k,\operatorname{Pic}\bar C)$. The kernel from $H^1(k,J_C)$ is generated by the class of $\operatorname{Pic}^1 C$, killed by two because $C$ has a degree-two zero-cycle. This proves (4) before any claim about injectivity of $f^*$ on points. Its geometric kernel on $E$ is killed by $n$ since $f_* f^*=[n]$. If nonzero, it contains all of $E[p]$ by irreducibility. The map then factors as $v\circ[p]$ over $k$, with $v^\dagger v=[n/p^2]$ for the canonical polarizations, which already forces $p^2\mid n$. Applying $v^\dagger$ to (4) would give $(n/p)\xi=0$, a contradiction. Thus it is a closed immersion. Genus one is excluded since an immersion of one elliptic curve as an abelian subvariety of another is an isomorphism with polarization degree one.

In particular for a fixed curve with irreducible residual representation, to exclude a nonzero divisible primary part it would suffice to rule out at some $p^e$ the existence in this family of a visible usual class of order $p^e$. The construction gives the degree and genus constraints unconditionally. It has not supplied such an exclusion for infinitely many different primes.
