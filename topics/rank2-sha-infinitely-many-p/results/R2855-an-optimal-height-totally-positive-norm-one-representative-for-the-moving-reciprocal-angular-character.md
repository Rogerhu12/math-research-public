# R2855 — An optimal-height totally positive norm-one representative for the moving reciprocal angular character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-optimal-height-totally-positive-norm-one-representative-for-the-moving-reciprocal-angular-character.md)。以下保留全部证明正文。

# An optimal-height totally positive norm-one representative for the moving reciprocal angular character

Fix a prime $t>5$ and put
$$
     K=\mathbf Q(\sqrt{-3}),\qquad L=K(\mu_t),\qquad
     F=L^+=\mathbf Q(\zeta_{3t})^+,\qquad d=[F:\mathbf Q]=t-1.
$$
Fix $\zeta\in\mu_t$ primitive. Let $q=\pi\bar\pi$ run over strong primes $q\equiv1\bmod t$. Choose an additive surjection $\ell_q:\mathbf F_q^\times\to\mathbf F_t$ using the embedding at $\pi$. The original products $Q_n,G_n$ are norm-one units at both primes over $q$. For each split exterior $l\ne q$ write $\gamma_l=\beta/\bar\beta$ for a generator of one prime over $l$, as in [the physical forward and reverse directions](../notes/2026-12-12-forward-angles-on-genuine-native-rows-separated-by-the-reverse-power-residue-of-the-same-prime-direction.md).

**Theorem.** The actual character $\ell_q(\gamma_l)$ has a single reciprocal Kummer representative $\alpha_q\in F^\times$ with the following properties. It is totally positive of norm one. At all real embeddings its values lie in one compact interval in $\mathbf R_{>0}$ depending only on $t$. Outside the primes over $q$ its divisor belongs to a fixed finite set, independently of $q$ and its chosen nonzero marking. For all sufficiently large $q$, its valuations at the $d$ primes of $F$ over $q$ are precisely
$$
                    -\tfrac{t-1}{2},\ldots,-1,\;1,\ldots,\tfrac{t-1}{2}
$$
in an order determined by the orientation and marking. Its absolute logarithmic Weil height satisfies
$$
    \frac{t+1}{8}\log q
         \ \le\ h(\alpha_q)\ \le\ \frac{t+1}{8}\log q+O_t(1).               \tag{1}
$$
The lower bound holds for every representative of the same Kummer class in $L^\times$, even if its signs, norm, real sizes and exterior divisor are unrestricted.

Let $\mathfrak L$ be any prime of $L$ over $(\beta)$ and put $f=f(\mathfrak L/\beta)$. For $l\ne t$ this is the order of $l$ in $\mathbf F_t^\times$, and for $l=t$ it is one. Write $\kappa_{\mathfrak L}(\alpha_q)\in\mathbf F_t$ for the arithmetic Frobenius exponent on $\alpha_q^{1/t}$ in the unramified local Kummer extension, in the marking $\zeta$. Then
$$
 \ell_q(\gamma_l)=f^{-1}\kappa_{\mathfrak L}(\alpha_q),\qquad
 \ell_q(G_n)=\sum_{l\ne q\ {\rm split}}v_\beta(G_n)\,
                         f^{-1}\kappa_{\mathfrak L}(\alpha_q).              \tag{2}
$$
Both identities are in $\mathbf F_t$, including when $l\not\equiv1\bmod t$. For $l\ne t$, after removing a local $t$th power to take a unit representative, the exponent is the index to $\zeta$ of its $(N\mathfrak L-1)/t$ power in the residue field. That residue field is already the residue field of $\mathfrak L\cap F$: since $l$ splits in $K$, complex conjugation cannot belong to the decomposition group of $\mathfrak L$, and $\mathfrak L\cap F$ splits in $L/F$. At $l=t$ the unramified Frobenius definition applies directly.

## The marked Kummer class

The assignment on ideals of $K$ prime to $q$,
$$
                       \vartheta_q((\beta))=\ell_q(\beta/\bar\beta),
$$
is well defined since $K$ has class number one and $\mu_6$ maps to zero. It factors through the ray group of modulus $q\mathcal O_K$ and is surjective: prescribe the two split unit residues independently. It is anticyclotomic. Let $C_q/K$ be its marked cyclic degree-$t$ class field in the arithmetic Frobenius normalization, and set $P_q=C_q L$. Then $C_q\cap L=K$ by coprimality of degrees, and $\operatorname{Gal}(P_q/L)$ has the same marking. Kummer theory gives a unique class $u_q\in L^\times/L^{\times t}$ such that its Kummer character on the absolute Galois group of $L$, indexed by $\zeta$, is this restriction of $\vartheta_q$.

Write $\Delta=\operatorname{Gal}(L/K)$, $\omega$ for the cyclotomic character on $\Delta$, and $s$ for the automorphism conjugating $K$ and fixing $\mu_t$. The action of $\Delta$ on the marked cyclic extension group is trivial, while $s$ acts by inversion. Equivariance of the Kummer pairing therefore gives
$$
                  \delta u_q=u_q^{\omega(\delta)},\qquad su_q=u_q^{-1}.
$$
In particular full complex conjugation $c=s\delta_{-1}$ fixes $u_q$. For any representative $u\in L^\times$, the element $(u\,cu)^{(t+1)/2}$ represents $u_q$ and is totally positive in $F$.

At a split exterior prime, arithmetic Frobenius in the base change restricts to the $f$th power of the Frobenius of $(\beta)$ on $C_q/K$. This proves the first formula in (2) and its independence of the prime of $L$ above $(\beta)$. A norm-one $q$-unit in $K$ is the product of the $\gamma_l$ to its signed valuations up to $\mu_6$. This gives the second formula and the same identity for each $Q_n$. The local definition applies at every exterior prime because $C_q/K$ is unramified outside $q$, and unramified extensions remain so after base change.

## Centering the divisor without a height loss at infinity

The character is nontrivial on local inertia at $\pi$: the unit residue in the first split factor maps surjectively. Since $q\ne t$ splits completely in $L$, the valuation of $u_q$ at a prime above $\pi$ is nonzero modulo $t$. Indeed a unit at a prime of residue characteristic different from $t$ gives an unramified Kummer extension. Under $\operatorname{Gal}(F/\mathbf Q)\simeq\Delta$ the character of the Kummer class is faithful and runs over the whole of $\mathbf F_t^\times$. Thus its valuations at the primes over $q$ in $F$, modulo $t$, run through every nonzero residue exactly once. At all other primes of $F$ the valuations are zero modulo $t$. This follows from unramifiedness in $L$ (also at residue characteristic $t$, by the valuation of a root in an unramified extension) and $[L:F]=2$ prime to $t$.

Start with the totally positive representative above and write
$$
             (u)=J^t\prod_{\mathfrak q\mid q}\mathfrak q^{e_{\mathfrak q}},
$$
using the unique centered representatives for the exponents. Their sum is zero. Choose fixed fractional ideals $J_i$ representing the narrow class group of $F$ and write $J=J_i(\eta)$ with $\eta$ totally positive. Divide $u$ by $\eta^t$. The new element has absolute norm $a_i^t$ with $a_i=NJ_i>0$. For every $i$ that occurs, $a_i$ is a norm of a totally positive element. In fact, given a positive element $v$ of norm $a_i^t$, take integers $r,s'$ with $tr+ds'=1$. Then $v^r a_i^{s'}$ has norm $a_i$. Fix one such element per occurring $i$, and divide by its $t$th power. The result has norm one and the exterior part of its fractional ideal takes only finitely many values. Exclude the finitely many $q$ in those fixed supports when specifying the exact centered valuations.

The vector of real logarithms is now in the hyperplane of coordinate sum zero. The logarithms of $t$th powers of totally positive units form a full lattice in that hyperplane by the unit theorem. A last multiplication by such a power places the vector in a fixed bounded fundamental region. This proves the uniform archimedean assertion as well as the exterior bound. For the finitely many small $q$, the same procedure still gives the compactness and finite exterior assertions after enlarging the fixed choices.

Finally, in the symmetric formula for absolute height, the sum of absolute centered valuations over $q$ in $F$ is
$$
                2\sum_{j=1}^{(t-1)/2}j=\frac{t^2-1}{4}.
$$
Their height contribution is this sum times $\log q/(2d)$, giving (1). For an arbitrary representative in $L$, each residue appears twice at the primes over $q$, and replacing a centered residue by another representative of the same class cannot reduce its absolute value. The height formula with degree $2d$ gives the same lower bound. The fixed curve's native reading is thus a product of residue symbols of a totally real number with sharp height linear in $\log q$ and bounded real conjugates. Its vanishing still concerns the particular weighted collection of primes in (2).
