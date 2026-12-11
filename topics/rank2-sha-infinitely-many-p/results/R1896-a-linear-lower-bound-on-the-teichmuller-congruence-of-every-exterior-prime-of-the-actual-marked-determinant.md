# R1896 — A linear lower bound on the Teichmüller congruence of every exterior prime of the actual marked determinant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-linear-lower-bound-on-the-teichmuller-congruence-of-every-exterior-prime-of-the-actual-marked-determinant.md)。以下保留全部证明正文。

# A linear lower bound on the Teichmüller congruence of every exterior prime of the actual marked determinant

Fix a sufficiently large sifted split study prime $q=N\lambda$ and a tame order $t\mid (q-1)/6$. Let $A_{n,t}$ be the nonzero signed rational integer of [the order-by-order determinant](../notes/2026-12-11-a-signed-rational-determinant-on-each-tame-order-and-the-exact-transfer-on-the-original-trivial-order.md). It has its fixed vertical factors and study power removed. Write
$$
 r=\varphi(q-1)/2,\qquad C(r)=r+1 .
$$
There is a constant $c(q)$ such that every rational prime $\ell\mid A_{n,t}$, at all sufficiently high levels, satisfies
$$
           n\le C(r)v_q(\ell^{q-1}-1)+c(q).                         \tag{1}
$$
The constant may be taken uniformly over the finitely many tame orders at this fixed $q$. Each exterior prime belongs to one of the $q-1$ Teichmüller classes modulo $q^{\lceil(n-c(q))/C(r)\rceil}$ and has size at least $(1+q^{\lceil(n-c(q))/C(r)\rceil})^{1/(q-1)}$. This restricts the individual primes of the original integer, including $t=1$.

## A bounded-degree divisor containing a translate of the entire axis

All possible prime factors at high levels are good exterior primes $\ell\ne q$ by the fixed-place exclusion. At such a prime reduction preserves the simple old poles of $G$ on $E$. If $\ell\mid A_{n,t}$, some primitive character sum vanishes at an extension of a place above $\ell$, since each factor is integral there. Keep its tame character. Set $s=v_q(\ell^{q-1}-1)\ge1$. If $n\le2s+1$, (1) holds immediately. Otherwise use the finite Fourier calculation in [the primitive determinant](../notes/2026-12-11-the-primitive-character-determinant-of-the-marked-inverse-at-both-study-places-and-every-fixed-external-place.md). Here its congruence depth may be taken to be exactly $s$. Choose a Frobenius power fixing the residue field of $K$ and the reduced tame character. A residue extension of degree dividing $2\varphi((q-1)/6)$ suffices, and this degree is prime to $q$. Raising this Frobenius to a further power $q-1$ generates $1+q^s\mathbf Z_q$ topologically on the wild character exponents. The full set of zero wild characters therefore includes a coset with one specified restriction to an order-$q^s$ subgroup. Inverting on the complementary wild quotient uses only denominators that are powers of $q$.

The result is a zero of the tame and translation sum on every primitive $P$ with $[\lambda^{n-s}]P=P_s$, for a chosen primitive $P_s$. The additive character $\xi$ of the translations in $E[\lambda^s]$ can depend on the prime and the level. Its order is prime to $\ell$, and its values are nonzero. All estimates below are uniform in this character.

To control these sums over the varying residue fields, fix the embedding of $K$ in $\mathbf Q_q$ at $\lambda$ and a primitive Teichmüller root $\zeta$ of order $q-1$. The field $K$ is contained in $\mathbf Q(\zeta)$, and $\beta_i=\zeta^{i-1}$ for $1\le i\le r$ is a $K$-basis. Every tame representative $\alpha$ is an $\mathcal O_K$-linear combination of this basis, since $\zeta$ satisfies its monic minimal polynomial over $K$ with integral coefficients. Write $L_\alpha:E^r\to E$ for the resulting homomorphism. For a point on the étale $\lambda$ axis set
$$
    j(P)=([\beta_1]P,\ldots,[\beta_r]P),\qquad
    \Gamma_N=j(E[\lambda^N]).
$$
The group $\Gamma_N$ is cyclic of order $q^N$, since its first coordinate is $P$. The brackets denote actual $q$-adic scalars on the étale axis; the maps $L_\alpha$ on the ambient abelian variety have fixed CM coefficients.

In the product polarization on $E^r$ from $3O$ on every factor, the rational function
$$
 \mathcal F(Z)=\sum_\alpha \bar\theta(\alpha)
       \sum_{T\in E[\lambda^s]}\xi(T)G\bigl(L_\alpha(Z)+[\alpha]T\bigr)
$$
has nonempty polar divisor and its zero divisor has degree $D\le D_q q^s$, with $D_q$ independent of $\ell,n,s$. Within each inner sum the translates of the old polar divisor are disjoint. For distinct representatives modulo $\mu_6$, the two linear forms have rank two over $K$ and the pair maps surjectively onto $E^2$, also after good reduction. Thus a component of one polar fibre dominates the other individual coordinates and its pole survives. The polar divisor of the sum is bounded above by the sum of all the pullbacks of the marked old polar divisor. Their degrees are fixed intersection numbers determined by the matrices of $L_\alpha$; translation does not change them. The zero divisor and polar divisor have equal degree. These assertions include the one-coordinate case. By the Fourier conclusion the zero divisor contains an entire translate of $\Gamma_{n-s}$, since adding any point of $E[\lambda^{n-s}]$ preserves the constraint on $P$. All these sampled points avoid the poles, since their axis components have $q$-power order.

## Balanced CM isogenies on the actual axis

Write $L=\mathbf Q(\zeta)$ and let $\mathfrak q$ be the place of $L$ picked by its given embedding in $\mathbf Q_q$. It has absolute norm $q$. Put $h$ equal to the order of its ideal class. For every $N\ge0$ take $N'=h\lfloor N/h\rfloor$. There is an integral generator $d$ of $\mathfrak q^{N'}$ satisfying
$$
                  |\sigma d|\le C_q q^{N'/(2r)}
                           \quad\text{for every complex }\sigma .
$$
Indeed the sum of the logarithms, counting the $2r$ embeddings, is $N'\log q$. The logarithms in conjugate complex embeddings agree. Subtracting their common mean puts the vector in the real sum-zero hyperplane. The logarithms of $\mathcal O_L^\times$ form a full lattice there by Dirichlet's unit theorem. Choose a representative in a fixed fundamental parallelepiped. This changes the generator by a unit and preserves its ideal exactly, without extracting any roots.

In the integral basis $\beta_i$ over $\mathcal O_K$ let $M_d$ have $i$th row the coefficients of $d\beta_i$. The basis is integral since $\mathcal O_L=\mathbf Z[\zeta]=\mathcal O_K[\zeta]$. By the fixed complex basis change all entries of $M_d$ have absolute value at most $C'_q q^{N'/(2r)}$. The matrix defines a CM isogeny $f_d:E^r\to E^r$ of degree
$$
          \mathrm N_{K/\mathbf Q}(\det M_d)=\mathrm N_{L/\mathbf Q}d
                                                   =q^{N'}.
$$
For instance use Smith form over the fixed principal ideal ring $\mathcal O_K$. Each of its scalar factors has the degree given by the field norm also after good reduction. On the actual axis one has $f_d(j(P))=j([d]P)$ using the prescribed $q$-adic embedding. The kernel therefore contains $\Gamma_{N'}$, and equality follows from its degree and $\ell\ne q$. This simultaneously identifies the full kernel, including its marking, and bounds the sizes of its isogeny coefficients.

Let $\mathcal L$ be the indicated product polarization on $E^r$. With a fixed $C''_q$ there is a nef inequality
$$
                f_d^*\mathcal L\ \le_{\rm nef}\
                         \lceil C''_q q^{N'/r}\rceil\,\mathcal L .
$$
On the CM matrices the pullback polarization has Hermitian matrix $M_d^* M_d$ relative to the product one. Its largest eigenvalue satisfies the stated bound by the coefficient estimate. Increasing the bound gives a positive definite difference. This test remains valid in every residue characteristic under consideration: a positive definite $K$-Hermitian matrix is congruent over $K$ to a positive rational diagonal matrix. On clearing the fixed matrix denominators for that congruence, the resulting class is the pullback of an ample product class by an isogeny. Consequently the required numerical inequality holds on the reduced product, including in the supersingular case.

Any effective divisor $Z$ of degree $D$ which contains a translate of $\Gamma_N$ thus satisfies
$$
                            q^{N/r}\le C'''_q D .                    \tag{2}
$$
To prove this, take the subcoset of $\Gamma_{N'}$. Since $f_d$ is étale, the multiplicity of the effective pushforward cycle $f_{d,*}Z$ at the image of this coset is at least $q^{N'}$: after an étale local splitting all these points contribute at least one. The degree of an effective projective cycle is at least its multiplicity at a point. By the projection formula its degree here is
$$
 Z\cdot (f_d^*\mathcal L)^{r-1}
     \ \le\ D\,\lceil C''_q q^{N'/r}\rceil^{r-1}.
$$
The inequality follows successively by intersecting nef factors on $Z$. Dividing and using $0\le N-N'<h$ proves (2). Applying (2) with $N=n-s$ to the nonzero theta projection of degree $\le D_q q^s$ proves (1).

For $t=1$ there is also an independent restriction on each entire prime-power factor. The inverse-character product divided by $b_\lambda^n$ belongs to $\mathbf Q(\zeta_{q^{n-1}})^+$, and its norm is $r_{n,1}$. Away from the fixed primes and $q$, the ideal of $A_{n,1}$ is this norm. Hence the valuation $v_\ell(A_{n,1})$ is divisible by the residue degree of $\ell$ in that real cyclotomic field. It follows that
$$
   \ell^{\,v_\ell(A_{n,1})}\equiv\pm1\pmod{q^{n-1}}
           \quad\text{when }\ell\mid A_{n,1}.
$$
Thus each such prime-power factor is at least $q^{n-1}-1$, while (1) also grows the prime itself. These results restrict the support whenever it is present. They leave open whether it is present at infinitely many levels, or whether the original first derivative is nonzero for infinitely many study primes.
