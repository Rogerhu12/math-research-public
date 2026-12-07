# A single pole which excludes every exceptional prime of a primitive short equation

Let $I=\mathbf Q(i)$, $M=\mathbf Q(\sqrt{-3})$, and $F=IM$. For $K=I,M$ let $w_K=|\mathcal O_K^\times|$, respectively four and six. For each rational prime $q\equiv1\bmod12$, choose any generator $\pi_{q,K}$ of either prime of $K$ over $q$. Define $\mathcal G$ by the following finite test: for both $K$, and for every inert prime $p>37$ dividing $q-1$, require
$$
                     \pi_{q,K}^{w_K}\not\equiv1\bmod p\mathcal O_K.                \tag{1}
$$
Conjugation and multiplication by a unit leave the test unchanged. It can be made with the integer $\gcd(q-1,N(\pi_{q,K}^{w_K}-1))$ and inertness in $K$.

* If $q\in\mathcal G$ is a pole of $j(E)$ for a non-CM nonsingular $y^2=x^3+Ax+B$, $A,B\in\mathbf Z$, $\gcd(A,B)=1$, then the mod-$p$ representation of $E$ is surjective at every $p>37$.
* The natural density of $\mathcal G$ relative to the primes $q\equiv1\bmod12$ is
$$
             \prod_{p>37}(1-d_p)>.94,\quad
d_p=\begin{cases}
0 &p\equiv1\bmod12,\\
6/(p^2-1)&p\equiv5\bmod12,\\
4/(p^2-1)&p\equiv7\bmod12,\\
10/(p^2-1)-24/((p^2-1)(p+1))&p\equiv11\bmod12 .
\end{cases}                                                                    \tag{2}
$$
* For any fixed integer $m\ge1$ with all prime divisors $>37$, the density relative to $q\equiv1\bmod12m$ is
$$
             \prod_{p\mid m}(1-(p-1)d_p)\prod_{p>37,\ p\nmid m}(1-d_p)>0.       \tag{3}
$$
In particular the one pole can meet every scalar Tate congruence for a prescribed finite set of candidate primes before (1) excludes them. No bound on the other poles or on the exponent of this pole enters the exclusion.

## The Frobenius of the given curve

The [single rational CM comparison](2026-12-07-one-rational-cm-curve-at-every-exceptional-depth-of-a-primitive-short-equation.md) supplies, for the given primitive equation, one rational CM curve $C_E$ with CM by $K=I$ or $M$ and an isomorphism $E[P]\simeq C_E[P]$, for the full exceptional depth product $P$. The listed curves have good reduction outside $2,3$. If $q$ is as above and $p^b\mid P$, then $q\ne p$ since the original curve is potentially supersingular at $p$. At $q$ the given primitive equation has multiplicative reduction. The unramified splitting character of the Tate curve gives a primitive vector in $E[p^b]$ of Frobenius eigenvalue $s=\pm1$, or a free rank-one quotient of that eigenvalue. More explicitly the canonical submodule has eigenvalue $sq$ and the quotient eigenvalue $s$. Transfer the quotient to $C_E[p^b]$. Over $K$ this module is free of rank one over the unramified quadratic ring $\mathcal O_K/p^b$, since $p$ is inert and the reference CM orders are maximal at $p$. A primitive functional on its underlying free rank-two module is a generator of its trace dual over that ring (the unramified trace pairing is perfect). Thus the CM Frobenius equals $s\bmod p^b$ in either choice of CM embedding. Its norm gives $q\equiv1\bmod p^b$. On the good CM curve its Frobenius generates one of the two primes above $q$ in the maximal order, since its field norm is $q$. Up to conjugation and a global CM unit this is exactly $\pi_{q,K}$. For $b=1$, the reductions of the $w_K$ global units are all distinct and exhaust the solutions of $X^{w_K}=1$ in $\mathbf F_{p^2}^\times$. This proves the first assertion. The unramified choice of $s$ is the same for all factors of $P$ at this $q$; the density argument needs only reduction at one factor at a time.

The full comparison is essential for the test at $p\equiv11\bmod12$. The twelfth power in [R21](../results/R21-twelfth-power-signature-and-cm-twists.md) alone leaves possible roots outside $\mathcal O_K^\times$.

## The joint ray condition

Let $K(p)$ denote the ray class field modulo $p\mathcal O_K$ for $p$ inert in $K$. Its group over $K$ is $\mathbf F_{p^2}^\times/\mathcal O_K^\times$, of order $(p^2-1)/w_K$, by ordinary class number one. It is totally ramified at the prime above $p$ and unramified elsewhere. Thus $K(p)\cap F=K$. Among primes split in $F$, failure for one field has relative density $w_K/(p^2-1)$.

For $p\equiv11\bmod12$, both quadratic fields are inert. In $F$ there are two degree-two primes above $p$. Write their residue unit groups as $H\times H$, $H=\mathbf F_{p^2}^\times$. Identify the two residue fields by keeping their embeddings of $I$ the same and reversing their embeddings of $M$. The norm maps to the residue fields in $I,M$ then take the form
$$
                            (x,y)\longmapsto(xy,xy^p).                         \tag{4}
$$
The image consists of every pair $(a,b)$ with $N_{\mathbf F_{p^2}/\mathbf F_p}a=N_{\mathbf F_{p^2}/\mathbf F_p}b$: the possible quotients $b/a=y^{p-1}$ form the whole norm-one group. It has size $(p^2-1)(p+1)$. It contains $\mu_4\times\mu_6$ since both unit groups have norm one. Norms of global units of $F$ land in these two unit groups. The discriminant of $F$ is $144$; Minkowski's bound $(4/\pi)^2(4!/4^4)\sqrt{144}<2$ gives $h_F=1$. The ray exact sequence for $F$ and norm compatibility of Artin reciprocity identify the joint ray image over $F$ with the image of (4) modulo $\mu_4\times\mu_6$. Consequently simultaneous failure has density $24/((p^2-1)(p+1))$ relative to complete splitting in $F$. Subtraction gives the last line of (2).

For each $p$ let $L_p/F$ be the composite of the applicable ray fields with $F$ (equal to $F$ if there are none). Each is abelian over $F$ and ramifies only above $p$. Its intersection with the composite of the other blocks of any fixed finite list is an everywhere unramified abelian extension of $F$, hence trivial. Chebotarev gives the finite products in (2), first for primes of $F$; prime ideals of residue degree greater than one make a negligible contribution, and each split rational prime gives four ideals. The tests are invariant under all conjugations.

Each nontrivial single-field ray extension over $F$ contains $F(\zeta_p)$ by the residue norm modulo $p$, which is onto and is trivial on global roots of unity. Conditional on $q\equiv1\bmod p$, the relative densities of the single and simultaneous failure events all multiply by $p-1$. The degrees of all the local ray blocks over $F$ are prime to $p$. They have no further intersection with $F(\zeta_{p^a})/F(\zeta_p)$ for $a\ge1$. Add these fixed cyclotomic conditions to the appropriate prime blocks; independence across different primes has the same unramified-intersection proof. This gives the finite version of (3). All its factors are strictly positive, since $(p-1)d_p\le10/(p+1)$.

## Removing the infinite tail

Write $q\le X$. For failure at an inert $p$ we can choose $u\in\mathcal O_K^\times$ with $\pi_{q,K}\equiv u\bmod p$. Since the Gaussian and Eisenstein norms are positive definite and $\pi_{q,K}\ne u$,
$$
                          p^2\le N(\pi_{q,K}-u)\le(\sqrt X+1)^2.               \tag{5}
$$
For $Y<p\le X^{1/4}$ the number of failing $q\le X$ for each $K,p$ is
$$
                             \ll_K \frac{X}{p^2\log X}.                      \tag{6}
$$
This is the fixed-imaginary-quadratic ray Brun--Titchmarsh estimate at modulus norm $p^2\le\sqrt X$; a short elementary upper-sieve proof is given below. For $X^{1/4}<p\le\sqrt X+1$, the disk $|\pi|\le\sqrt X$ in the finite union of cosets $u+p\mathcal O_K$ contains $O_K(X/p^2+\sqrt X/p+1)$ lattice points. Summing even over integers gives $O_K(X^{3/4}+\sqrt X\log X)$. Therefore the relative upper density of the tail is $O(\sum_{n>Y}n^{-2})$, tending to zero also inside any one fixed progression of (3). This proves the natural density assertions.

For the numerical lower bound, the first possible terms in the complete progressions $p\equiv5\bmod6$ and $p\equiv3\bmod4$, $p>37$, are $41$ and $43$. Including composites and discarding the nonnegative intersection correction bounds $\sum d_p$ from above by
$$
 6\left(\frac1{40^2}+\frac1{6\cdot40}\right)
 +4\left(\frac1{42^2}+\frac1{4\cdot42}\right)<.055 .
$$
Here $\sum_{j\ge0}((a+bj)^2-1)^{-1}\le(a-1)^{-2}+1/(b(a-1))$ by comparison with an integral. Hence $\prod(1-d_p)\ge1-\sum d_p>.94$.

### An elementary proof of the uniform upper bound

Fix an integral basis $1,\omega$ of $K$ and a unit $u$. In $\pi=u+p(a+b\omega)$ the allowed $a,b$ lie in a square of side $O_K(L)$, where $L=\sqrt X/p\ge X^{1/4}$. Enlarge to an integer square of comparable side and sieve $N(u+p(a+b\omega))$ by the split rational primes $\ell\le z=L^{1/16}$ of $K$. All of them differ from the inert $p$. Modulo each such $\ell$, the forbidden set is a union of two distinct affine lines of size $2\ell-1$. For squarefree $d$ supported on these primes put $g(d)=\prod_{\ell\mid d}(2\ell-1)/\ell^2$. The count of forbidden residue classes for $d$ is $d^2g(d)\le2^{\omega(d)}d$. Counting a square in each class gives the expected count $g(d)$ times its area in lattice points, with error
$$
                              O_K(2^{\omega(d)}(L+d)).
$$
The Selberg upper weights at range $z$ therefore give
$$
       O_K\left(\frac{L^2}{G(z)}+
                \sum_{d\le z^2}6^{\omega(d)}(L+d)\right),\qquad
 G(z)=\sum_{d\le z}\mu^2(d)\prod_{\ell\mid d}\frac{g(\ell)}{1-g(\ell)},       \tag{7}
$$
where the latter sum is on the split-prime support. Indeed one majorizes the sift by the square of $\sum_{d\mid N(\pi),\,d\le z}\lambda_d$, with $\lambda_1=1$. Diagonalizing its main quadratic form by $1/g(\gcd(d,e))$ gives minimum $1/G(z)$ and weights $\lambda_d=\mu(d)\prod_{\ell\mid d}(1-g(\ell))^{-1}G_d(z/d)/G(z)$, with $G_d$ restricted to indices prime to $d$. Summing the subvectors $e\mid d$ in $G(z)$ shows $|\lambda_d|\le1$. There are at most $3^{\omega(d)}$ ordered squarefree pairs with least common multiple $d$. The error in (7) is $O_K(Lz^4+z^6)$ since $6^{\omega(d)}\ll d$.

For each split $\ell$, $g(\ell)/(1-g(\ell))\ge2/\ell$. The Dirichlet series $\prod_{\ell\ {\rm split}}(1+2\ell^{-s})$ equals $\zeta_K(s)$ times a factor absolutely convergent in $\Re(s)>1/2$ and positive at one. Counting ideals of norm at most $t$ in either class-number-one field by its norm disk gives $c_Kt+O_K(\sqrt t+1)$ with $c_K>0$. Dirichlet convolution and dominated convergence thus give a positive linear asymptotic for the summatory coefficients of that product, and partial summation gives $G(z)\gg_K\log z$. Prime values at most $z$ contribute $O_K(z)$ elements separately. Thus (7) is $O_K(L^2/\log L)$, which is (6) after the bounded sum over $u$. A published ray version is Hinz–Lodemann, *On Siegel zeros of Hecke-Landau zeta-functions*, Theorem 4, as specialized in Wong, *Cyclicity and exponent of elliptic curves modulo $p$ in arithmetic progressions*, p. 769. [Hinz–Lodemann](https://doi.org/10.1007/BF01301691) · [CM specialization](https://www-math.nsysu.edu.tw/~pjwong/stuff/CyclicityAP.pdf#page=13)

## Realizing the pole at arbitrary depth

Fix $m$ as in (3) and choose any $q$ counted there. Choose $A\equiv-3\bmod q^{m+1}$, $A\ne0$, and then choose $B\equiv2+q^m\bmod q^{m+1}$ and $B\equiv1$ modulo every prime dividing $A$. The conditions are compatible because $q\nmid A$, and they ensure primitivity. Since $q>3$,
$$
                 4A^3+27B^2\equiv108q^m\pmod {q^{m+1}}.
$$
The reduced $j$ has valuation exactly $-m$ at $q$. Varying $B$ in its progression gives infinitely many distinct rational $j$ (for fixed $A$); all have a pole and hence are non-CM. Their coefficient sizes and the other denominator primes are unrestricted. The Tate exponent and residue conditions at this chosen prime both allow every $p\mid m$ before the ray test applies.