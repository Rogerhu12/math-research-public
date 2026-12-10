# R1595 — The rank-zero companion with the full original residual Selmer group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-conjugate-residual-weight-two-companion-at-an-inert-study-prime-and-its-whole-finite-selmer-group.md)。以下保留全部证明正文。

# The conjugate-residual weight-two companion at an inert study prime and its whole finite Selmer group

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, and let $\psi$ be the CM character of infinity type $(1,0)$ and conductor $\mathfrak f=(90)$. Let $p\equiv-1\bmod360$ be a sufficiently large rational prime, inert in $K$. Fix the marked embedding at $p$, let $\alpha:G_K\to\mathbf F_{p^2}^{\times}$ be the residue of $\psi$, and put $\varepsilon=[\alpha]$, its Teichmüller lift. Use the same marking to regard finite Hecke characters as complex characters. Define
$$
 r=p+1,\qquad \chi=\varepsilon^c/\varepsilon=\varepsilon^{p-1},
 \qquad f_p=\theta(\psi\chi),
$$
where $c$ is complex conjugation. This is an explicitly specified eigenform of weight two with trivial nebentypus. Its level is $N_Ep^2$. Its coefficient field lies in $\mathbf Q(\mu_r)^+$, in which $p$ splits completely. At the specified coefficient prime, its rational representation $V_p$ admits a stable $\mathbf Z_p$-lattice $T_p$. For every fixed $\log2<a<1$, all sufficiently large primes in this progression with $\tau(p+1)\le(\log p)^a$ satisfy
$$
 L(f_p,1)\ne0,\qquad
 B_p=\operatorname{Sel}_{\rm BK}(\mathbf Q,V_p/T_p)\ \text{is finite},
 \qquad
 \operatorname{Sel}_p(E/\mathbf Q)\simeq B_p[p].                    \tag{1}
$$
Here $\tau$ is the number-of-divisors function; these primes have relative density one in the displayed progression. The last assertion in (1) identifies the two groups inside the same residual cohomology after the choice of a residual isomorphism. In particular $p^2\#\mathrm{Sha}(E/\mathbf Q)[p]=\#B_p[p]$. Thus a bound $\#B_p[p]<p^4$ for infinitely many of these primes would prove finiteness of the original usual primary group there. The proof gives finiteness of each companion group; its order can vary with $p$.

## The residual representation, conductor and sign

The normalized CM character of $E$ has trivial automorphic central character over $\mathbf Q$ and value $\psi((n))=\chi_K(n)n$ on positive rational ideals prime to $\mathfrak f$. The finite character $\chi$ is anticyclotomic and trivial on the rational ideles, by its quotient definition. At $p$, the residual CM character on local units is the level-two fundamental character or its inverse, according to reciprocity convention. Consequently $\chi$ has exact order $r$ there, conductor exponent one, and $\chi_p(\delta)=-1$ in either orientation since $\bar\delta=-\delta$. At the old bad places its inertia character is the inverse square of the CM inertia character. These old factors are included. In particular the pure conductor-$p$ ring class quotient of order $(p+1)/3$ does not contain this full character.

For any $j\in(\mathbf Z/r)^\times$ with $j\equiv1\bmod12$, put $\eta_j=\psi\chi^j$. Away from $p$, its inertia equals that of $\psi^c$: the inertia of $\psi$ is in $\mu_6$, is unchanged by Teichmüller lifting, and $p-1\equiv-2\bmod6$. Thus the old conductor remains $\mathfrak f$. At $p$ the conductor has precisely the one additional factor $(p)$. Automorphic induction gives the stated level. Its Hecke coefficients are sums of a character and its conjugate, with $\psi$ taking values in $K\subset\mathbf Q(\mu_r)$, hence they are in the real subfield. The determinant is cyclotomic. In particular at the chosen place of the coefficient field one has
$$
 \overline{V_p}^{\,\rm ss}\simeq
       \operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\alpha^p
       \simeq\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\alpha
       \simeq E[p].
                                                                    \tag{2}
$$
Over $\mathbf F_p$ these absolutely irreducible representations are determined by their traces and determinant. The local residual representation at $p$ is also irreducible over $\mathbf F_p$ and has no invariants, as follows already from the full action of $\mathbf F_{p^2}^{\times}$ on inertia.

Every one of the forms $\theta(\eta_j)$ in this coset has sign $+1$. Compare its unitary Hecke character at the finite places with that for $\psi^c$, whose induced form is the original sign-positive newform. At a non-split old place the unramified ratio for $j=1$ is anticyclotomic, hence has value at most quadratic on Frobenius. Its $p$-adic avatar there belongs to $1+p\mathcal O_{K_p}$, so it is trivial. For general $j$ the additional factor $\chi^{j-1}$ is trivial there as well. It is unramified since $6\mid j-1$. At an inert old place take a rational uniformizer. At the ramified place take $\delta$; conjugation changes it by $-1$ and $\chi$ is trivial on rational ideles, so its value is a sign. At split old places the ratios are unramified inverses on the paired uniformizers. The conductor exponents, including those of the additive characters, agree on the pair, so the changes of local epsilon factors cancel. The infinite epsilon factors for angular weights $1,-1$ agree.

At $p$ the normalized unramified factor from $\psi$ takes $p$ to $-1$, since $\psi((p))=-p$. The finite unit-character Gauss sum for $\chi_p^j$ has normalized value $\chi_p^j(\delta)=-1$. In fact, for any nontrivial character of $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ sum its Gauss sum over the rational multiples of each projective line. The inner additive sum is $p-1$ for the unique trace-zero line and $-1$ for every other line; the sum of the multiplicative character on all the lines is zero. This gives $p\chi_p^j(\delta)$ before normalization, also for the inverse character. The conductor-one unramified twisting factor is $-1$, and the local ratio is therefore $+1$. All arguments compare over $K$, so the induction constant to $\mathbf Q$ is identical on both sides.

## A primitive-orbit average at the actual old character

Set $J=\{j\in(\mathbf Z/r)^\times:j\equiv1\bmod12\}$. For $v\in\mu_r$ of order $h$ one has
$$
 \left||J|^{-1}\sum_{j\in J}v^j\right|\le C_{12}/\varphi(h).
                                                                    \tag{3}
$$
On prime-power factors of $h$ prime to $12$, the average is the normalized Ramanujan sum. For a prime dividing $12$, the residue is fixed modulo the corresponding power dividing $12$; if the exponent of $h$ is larger, summation over the remaining lifts gives zero. Otherwise this part has absolute value at most one. This proves (3) by the Chinese remainder theorem. Since there are $\varphi(h)$ elements of exact order $h$, the sum of the absolute values of the averages over all $v\in\mu_r$ is at most $C_{12}\tau(r)$.

The weight-two Mellin integral and its Fricke transformation, split at the self-dual point, give the exact formula
$$
 L(\theta(\eta_j),1)=
  2\sum_{(\mathfrak a,p\mathfrak f)=1}
  \frac{\psi(\mathfrak a)\chi(\mathfrak a)^j}{N\mathfrak a}
                   \exp(-bN\mathfrak a/p),\qquad
 b=2\pi/\sqrt{N_E}.
$$
Write each ideal uniquely as $(n)(z)$ with $n$ a positive rational integer and $z\in\mathcal O_K$ primitive as a two-dimensional integer vector, up to units. The sum on $n$ has weight $\chi_K(n)/n$, restricted to $(n,pN\mathfrak f)=1$, and exponential $\exp(-bn^2Nz/p)$. Its absolute value is $\ll \exp(-bNz/p)$ uniformly. Indeed the fixed character with the fixed old primes removed has bounded partial sums. Removing multiples of $p$ subtracts a sum of the same type scaled by $1/p$. The contribution from $(z)=(1)$ tends to $2L^{(\mathfrak f)}(\chi_K,1)>0$, with the rational primes below $\mathfrak f$ removed. This follows by partial summation, including the $O(1/p)$ cost at the varying prime.

For a nonunit primitive $(z)$ prime to $\mathfrak f$, the ratio $\overline{\psi((z))}/\psi((z))$ is not a root of unity. Otherwise the ideal $(z)$ is fixed by conjugation. Each split-prime pair in a primitive ideal cannot have both exponents positive, and any inert prime factor is a rational divisor. The only ramified prime divides $\mathfrak f$. If $h$ is the order of $\chi((z))$, then $\overline{\psi((z))}^{\,h}-\psi((z))^h$ is nonzero and lies in $(p)$. Its complex absolute value is at most $2(Nz)^{h/2}$ and at least $p$. Fix $a<b_0<1$ and $Y=(\log p)^{2b_0}$. For $1<Nz\le Y$ this implies $h\gg \log p/\log\log p$. Bound (3), $\varphi(h)\gg h/\log\log(3h)$ and the lattice bound $\sum_{Nz\le Y}(Nz)^{-1/2}\ll\sqrt Y$ show that the whole nonunit small range has average $O((\log p)^{b_0-1}(\log\log p)^2)$.

For $Nz\le R$, each specific angular value $\chi((z))$ allows at most six projective directions modulo $p$, since $\psi((z))=u z$ with $u\in\mu_6$ and the norm-one quotient of $\mathbf F_{p^2}^\times$ has kernel $\mathbf F_p^\times$ in the map $x\mapsto x^{p-1}$. In one such direction, the determinant of two nonparallel primitive vectors in a fixed integral basis is a nonzero multiple of $p$. Within the disk of squared radius $R$ their angular separation is $\gg p/R$ whenever they are not parallel; parallel primitive vectors differ only by sign. This gives $O(1+R/p)$ primitive vectors in that direction. Consequently the sum of the absolute character averages over all such primitive $z$ with $Nz\le R$ is $\ll (1+R/p)\tau(r)$. Integrating this cumulative bound against the decreasing exponential gives $\ll\tau(r)$ with the weight $\exp(-bNz/p)$. For $Nz>Y$, the remaining factor $1/\sqrt{Nz}$ therefore bounds the entire tail by $O(\tau(r)/\sqrt Y)=o(1)$.

The average over $J$ thus tends to the nonzero rational-ideal contribution. Some member has a nonzero central value. These forms are Galois conjugates over $K$ of $f_p$; the congruence $j\equiv1\bmod12$ fixes $K$. The Galois equivariance of critical modular values after division by their nonzero Shimura periods gives $L(f_p,1)\ne0$ for the specified member. [Shimura, *The special values of the zeta functions associated with cusp forms*](https://doi.org/10.1002/cpa.3160290618).

For completeness the divisor condition omits a relative density-zero set in the fixed progression. The normal order of $\omega(p+1)$ on the primes is $\log\log p$ by the shifted-prime Erdős--Halberstam theorem. The excess $\Omega(p+1)-\omega(p+1)$ has bounded mean on primes $p\le X$. For powers $\ell^a\le\sqrt X$, $a\ge2$, use Brun--Titchmarsh and sum $\sum_{\ell,a\ge2}1/\varphi(\ell^a)<\infty$ (the sum is over primes $\ell$ and exponents $a\ge2$). For powers exceeding $\sqrt X$, drop the primality restriction. The squares contribute $O(X^{3/4})$ by summing $O(X/\ell^2)$ for $\ell>X^{1/4}$. For higher powers with $\ell>X^{1/8}$ the geometric tails contribute $O(X^{3/4})$; for $\ell\le X^{1/8}$ each remaining geometric tail per base is $O(\sqrt X)$, giving $O(X^{5/8})$. Markov's inequality and $\tau(n)\le2^{\Omega(n)}$ now suffice. Restriction to a fixed reduced progression preserves the density-zero exception. [Halberstam, *On the Distribution of Additive Number-Theoretic Functions (III)*, Theorem 3](https://doi.org/10.1112/jlms/s1-31.1.14).

## Equality of the two local lines

Use the covariant realization of the weight-two representation. Its determinant is $\chi_{\rm cyc}$, so the exterior product, with a choice of determinant-lattice generator, gives a perfect alternating $T_p\times T_p\to\mathbf Z_p(1)$. Absolute residual irreducibility makes (2) an identification for any stable lattice; the two residual pairings differ by a nonzero scalar. Kato's Theorem 14.2, now applied at the central twist with the established nonzero $L$-value, gives the finiteness of $B_p$, including at the coefficient prime dividing the level. Equivalently one can separate rational Selmer vanishing and cofiniteness of the propagated integral group. Flach's pairing for this self-dual lattice and the mutually annihilating Bloch--Kato conditions is perfect modulo the divisible group and antisymmetric. As $p$ is odd and the group is finite, $\dim_{\mathbf F_p}B_p[p]$ is even. [Kato, §14, Theorem 14.2](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120). [Flach, Theorems 1 and 2](https://doi.org/10.1515/crll.1990.412.113).

Use $M=E[p]$ for both residual modules. At all good primes outside the levels and $p$ the finite condition is unramified. At the fixed old bad primes $H^1(\mathbf Q_\ell,M)=0$ for all sufficiently large $p$: pass to fixed potential good reduction and use that the good Frobenius eigenvalues have absolute value strictly greater than one, exclude the finitely many divisors of their norms of the eigenvalues minus one, and apply local duality and Euler characteristic. The archimedean places have zero positive cohomology. Thus only the local condition at $p$ needs comparison. There $H^0(\mathbf Q_p,M)=H^0(\mathbf Q_p,M^\vee(1))=0$ and the local residual $H^1$ is two-dimensional. Its cup pairing is symmetric, since both the alternating coefficient pairing and exchange in degree one contribute a minus sign. Each of the two propagated local finite subspaces is a self-annihilating line. This follows from local Bloch--Kato duality on the self-dual lattices; explicitly the rational finite spaces have dimension one by the de Rham tangent dimension, their integral inverse images are saturated, and reduction has no invariant or dual-invariant term. The original curve also gives its usual local Kummer line this way.

Let $R$ be the image at $p$ of the global residual Selmer group with the common conditions elsewhere and the full condition at $p$. Poitou--Tate duality identifies $R^\perp=R$, so $R$ too is an isotropic line. A two-dimensional split symmetric space over $\mathbf F_p$ has exactly two such lines. If the original and companion local conditions differed, $R$ would equal exactly one of them. The dimensions of the global residual Selmer groups would then differ by one, as both contain the same strict kernel and their quotients by it are the intersections with $R$. The original usual residual dimension is even by the $p$-parity theorem for $E/\mathbf Q$ with sign $+1$ and the Cassels--Tate pairing on the finite quotient. The companion residual dimension is even by Flach's pairing above. Consequently the local lines coincide. The residual invariants vanish globally, so propagation identifies the latter global residual group with $B_p[p]$. This proves (1). [Dokchitser–Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=2).

The identification in (2) uses reduction modulo $p$. The finite Teichmüller character corrects the tame action on the two conjugate CM lines. It does not identify their integral pro-$p$ characters through all depths. Thus (1) retains the full residual group but does not bound the order of its finite partner uniformly in the study prime.
