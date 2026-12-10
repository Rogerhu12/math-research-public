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


## 补证：All large primes in the two progressions and both original local lines

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md)。以下保留全部证明正文。

# The two signs and local lines of the conjugate-residual weight-two companion

Let $K=\mathbf Q(\sqrt{-3})$, let $E$ be $E_{225}$ or $E_{5625}$ and let $\psi$ be its primitive weight-one algebraic CM character. At a sufficiently large study prime $p\equiv\pm1\bmod360$, fix an embedding into $\overline{\mathbf Q}_p$ and a compatible complex realization of the roots of unity. On $G_K$ put
$$
  r=p-\chi_K(p),\qquad
  \theta=\left[\overline{\psi^c/\psi}\right],\qquad
  \eta=\psi\theta,\qquad A=A_{\theta(\eta)}.                         \tag{1}
$$
The bar inside the Teichmüller brackets denotes residue. The notation $A_{\theta(\eta)}$ denotes the modular abelian variety of the theta **series** of $\eta$. All statements below use its specified coefficient place over $p$. Write $B$ for the Bloch--Kato group of the associated two-dimensional rational representation modulo a stable $\mathbf Z_p$-lattice. At a split prime omit $a_p(E)=1$; one can also omit $a_p(E)=-1$. Then
$$
\begin{array}{c|c|c}
 &{\rm ord}_{s=1}L(\eta,s)&\text{Selmer groups at the specified place}\\ \hline
 p\equiv-1\bmod360 &0&B\text{ is finite},\quad B[p]={\rm Sel}_p(E/\mathbf Q)\\
 p\equiv1\bmod360  &1&B_{\rm div}\simeq\mathbf Q_p/\mathbf Z_p,\quad B/B_{\rm div}\text{ is finite}.
\end{array}                                                         \tag{2}
$$
The equality in the inert row is in common residual cohomology. At a split prime the propagated local lines are the two different isotropic lines of $H^1(\mathbf Q_p,E[p])$. Let $s_E=\dim_{\mathbf F_p}\mathrm{Sha}(E/\mathbf Q)[p]$, $s_A=\dim_{\mathbf F_p}(B/B_{\rm div})[p]$. For the rank-two curve $E_{225}$ this gives
$$
                  s_E\in\{s_A,\ s_A-2\}.                           \tag{3}
$$
In particular $s_A=0$ forces $s_E=0$. At inert primes the first row applies to every sufficiently large prime in the progression. It removes the divisor-count condition in [the integral inert comparison](../notes/2026-12-10-the-conjugate-residual-weight-two-companion-at-an-inert-study-prime-and-its-whole-finite-selmer-group.md).

## Signs, conductors and the original Galois orbit

The values $\psi((z))=\epsilon(z)z$ use $\epsilon(z)\in\mu_6$. On every ideal coprime to the old support and $p$, put
$$
                    t'((z))=[\,\overline{\psi((z))}/\psi((z))\bmod\mathfrak p\,],
$$
where the numerator bar now means complex conjugation. This is the ideal version of (1) with arithmetic Frobenius. It has order $r$ on the $p$ units and equals one on positive rational ideals. Its old part is $\epsilon^{-2}$. For $j\in(\mathbf Z/r)^\times$, $j\equiv1\bmod12$, the old part of $\psi\theta^j$ is exactly $\epsilon^{1-2j}=\epsilon^{-1}$. Thus the conductor is precisely the original ideal times $(p)$, including both primes over a split $p$. The level is $N_Ep^2$. The central character is trivial. All these forms belong to the Galois orbit of the form for $j=1$: use an automorphism fixing $K\subset\mathbf Q(\mu_r)$ and acting as $j$ on $\mu_r$. Its coefficients lie in $\mathbf Q(\mu_r)^+$, which splits completely at $p$. Reduction of the induced representation gives $\operatorname{Ind}_K^{\mathbf Q}\overline{\psi^c}\simeq E[p]$ over $\mathbf F_p$. Absolute irreducibility follows from the two different characters at the two conjugate inertias in the split case, and the two different fundamental characters of level two in the inert case.

Compare epsilon factors to $\psi^c$. At the nonsplit old places the local quotient for $j=1$ is unramified anticyclotomic; its value on Frobenius is a sign and is a principal $p$-unit, hence one. For general $j$ its additional unramified factor $\theta^{j-1}$ is trivial there (at the ramified place take $\delta=\sqrt{-3}$ and use $\bar\delta=-\delta$). At split old places unramified inverse changes cancel, since the conductor exponents of the paired characters and additive characters agree. The archimedean epsilon factors for weights $1,-1$ agree. At an inert $p$, the normalized residue Gauss sum of the nontrivial scalar-trivial character is its value on the trace-zero line, equal to $-1$. The conductor-one unramified factor is also $-1$, since $\psi((p))=-p$. Thus the inert sign is $+1$. At a split $p$ the two local unitary characters are inverses. Their additive characters are the same under the two identifications with $\mathbf Q_p$, so the product of the two local epsilon factors is the first local multiplicative character on $-1$. It is $-1$: modulo $p$ the first local unit $(-1,1)$ has ratio $-1$ and $j$ is odd. The product for the original unramified pair was one. Hence the split sign is $-1$.

## A nonzero average for every sufficiently large study prime

Use the proof of (3)--(8) of [the shifted-prime primitive orbit estimate](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md), with $q=p$, depth $e=1$, orbit modulus $D=r$, congruence $c=12$ and kernel parameter $g=1$. Its theorem was stated for purely ring class characters with $6\mid g$. The following verifies the extension for the character (1), including the two opposite signs.

For $P=\log p$, $X=p^{1/100}$ and $y=P^{100}$ use the same mollifier with each summand $\mu_K(\mathfrak d)\psi\theta^j(\mathfrak d)/N\mathfrak d$, for squarefree ideals of norm at most $X$ supported on norms at most $y$ outside $2,3,5,p$. Möbius inversion on $j$ gives exactly the weights $\lambda_d=(\varphi(c)/c)(D/\varphi(D))\mu(d)/d$ for $d\mid D$, $(d,c)=1$. The phases are one on every rational scalar. A coset restricted by the $d$-term now uses at most $6cd$ projective lines modulo $p$: $t'((z))$ differs from $[\bar z/z]$ by the factor $\epsilon(z)^{-2}\in\mu_6$. At a split prime both axes are excluded by the primitive Euler factor. Distinct primitive generators on one line have determinant a nonzero multiple of $p$, except for equality of their rational directions; in a unit sector with primitive content each rational direction contributes at most a bounded number. The bound (3) there is consequently $O(\min(T,6cd(1+T/p)))$, uniformly on every translated coset. Multiplicativity of $t'$ gives the same coset for the products of $l$ members of any one translate. All the sign-orientation, primitive product and divisor estimates (4),(5) apply, since the extra factor 6 is absolute, also after taking $l$th roots. One may choose the fixed exponent bound $\beta=1/100$ for $g=1$. The scalar factor remains precisely $\chi_K(k)/k$ for an ideal written as $(k)\mathfrak b$ with primitive $\mathfrak b$. Thus the truncations, rough-ideal and harmonic estimates in (6) give
$$
 \operatorname{Avg}_{j} M_j
   \sum_{\mathfrak a}\frac{\psi\theta^j(\mathfrak a)}{N\mathfrak a}
      e^{-u c_\psi N\mathfrak a/p}
       = C_{y,p}+o(1/\log y),\qquad C_{y,p}\gg1/\log y ,
$$
uniformly for $1\le u\le2X$. Here $c_\psi=2\pi/\sqrt{|D_K|N\mathfrak f_\psi}$, and the ideals and $C_{y,p}$ have the same removed primes as in that proof. Crucially, the old conductor proved above remains primitive for every summand.

At inert primes twice this estimate at $u=1$ is the mollified central value by the folded functional equation with positive sign. At split primes the folded half derivative instead has weight $E_1(t)=\int_1^\infty e^{-ut}du/u$. Average also over split prime ideals $\mathfrak l$ of norm $B_{\mathfrak l}\in[X,2X]$ and multiply the derivative by $M_j(1-B_{\mathfrak l}/\psi\theta^j(\mathfrak l))$. Ideals divisible by $\mathfrak l$ in the shifted term cancel the tail of the unshifted integral, leaving the same positive kernel integrated for $1\le u\le B_{\mathfrak l}$. The remaining translated direction is that of $\bar{\mathfrak l}\mathfrak b$ since $t'(\bar{\mathfrak l})=t'(\mathfrak l)^{-1}$. This ideal is primitive because $\mathfrak l\nmid\mathfrak b$; the mollifier primes are smaller than $X$. Its norm is between $X$ and $p^{1+3/100}$ after the exponentially small truncation. Estimate (4) of the cited proof and divisor counting therefore give $O(p^{-c_1})$ for this remainder after the prime average, with $c_1>0$. The main half derivative is $(\log X)C_{y,p}(1+o(1))$. This proves the required complex nonvanishing for at least one conjugate, for both signs.

All the conjugates have the same modular abelian quotient up to isogeny. Shouwu Zhang's Theorem A applies over $\mathbf Q$ because the base degree is odd, the newform has weight two, level $K_0(N_Ep^2)$ and trivial central character. Applying it to the conjugate just obtained gives finite *whole* $\mathrm{Sha}(A/\mathbf Q)$ and Mordell--Weil rank over the Hecke field zero or one respectively. For the split case the analytic derivative also survives in the specified embedding, by Gross--Zagier, Corollary V.1.3 (or use its rational Heegner point on the common quotient and the positive definite height on each real Hecke component). In the inert case use equivariance of the critical value divided by its period. These arguments do not assume algebraicity of complex derivatives. [Zhang, Theorem A, pp. 28--29](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9126-Heegner01.pdf#page=2). [Gross--Zagier Galois implication and the modular abelian rank-one argument](https://doi.org/10.1007/s00208-020-02112-3).

## The common residual plane and the other line

The Bloch--Kato group for a marked abelian-variety representation has the Kummer divisible subgroup of its Mordell--Weil group and finite quotient at a place where the usual Tate--Shafarevich group is finite. This follows from the local Bloch--Kato/Kummer comparison for abelian varieties, after taking the Hecke component up to isogeny. Any two stable lattices in the marked representation are homothetic because the residual representation is absolutely irreducible. One may first pass to an isogenous abelian variety with an action of the full ring of integers of the Hecke field (take the $\mathcal O$-span of the Tate lattices), and then take the integral idempotent at the split coefficient prime. This retains the finite quotient and the divisible corank in (2). The determinant is cyclotomic, so exterior product makes the chosen lattice symplectically self-dual after a choice of generator. Flach's pairing implies the finite quotient has even $p$-rank for odd $p$.

Global residual invariants vanish. At the old bad primes $H^1(\mathbf Q_\ell,E[p])=0$ outside finitely many $p$ by potential good reduction, the Weil bounds and local duality. Elsewhere away from $p$ both local conditions are unramified. At the study prime local invariants and their dual vanish, including in the split case by nonanomalous reduction. Thus each $p$-finite condition propagates to a self-annihilating line in a two-dimensional symmetric plane. The common strict group $S^0$ imposes zero at $p$. Poitou--Tate gives a self-annihilating line $R$ as the local image of the common relaxed group. For any finite line $L$ the corresponding residual group $S(L)$ has $S(L)/S^0=R\cap L$. The split symmetric plane has exactly two isotropic lines over $\mathbf F_p$.

The original usual residual dimension is even for both original sign-positive curves. This uses Theorem 1.4 of Dokchitser--Dokchitser for the divisible rank, and the Cassels--Tate alternating pairing on the quotient by the maximal divisible subgroup. The original rank-zero curve has no residual Selmer classes at all sufficiently large $p$, by the rank-zero theorem. The companion residual dimension is even at inert primes and odd at split primes by (2) and Flach's pairing. If the two local lines had differed in the first case, $R$ would meet exactly one and the dimensions would have different parities. If they coincided in the second case, the dimensions would agree. This proves the inert equality and the split switch. In the latter case the residual dimension changes by exactly one with common kernel $S^0$. Subtracting the respective algebraic ranks two and one gives (3). As a further consequence the split companion for $E_{5625}$ has $s_A=0$: its odd residual dimension differs by one from zero. [Dokchitser--Dokchitser, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=2). [Flach, Theorems 1--2](https://doi.org/10.1515/crll.1990.412.113).

The two fields, forms and finite quotients in (2) depend on the study prime. Formula (3) compares the full residual subspaces and retains the possibility of extra divisible classes for the original rank-two curve.


## 补证：Exact order of the finite companion at the first nontorsion argument

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-order-of-the-finite-companion-group-at-the-first-nontorsion-point-of-the-original-signed-ideal.md)。以下保留全部证明正文。

# The order of the finite companion group at the first nontorsion point of the original signed ideal

Let $C=E_{225}$ and $R=E_{5625}$, and let $p\equiv-1\bmod360$ be sufficiently large. All local valuations send $p$ to one. Write $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_{K_p}$. Use the notation $\eta_W=\psi_W\theta_W$ of [the conjugate-residual companion theorem](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md), for $W=C,R$. Let $B_W$ be its marked finite Bloch--Kato group over $\mathbf Q$, with coefficient ring $\mathbf Z_p$. Define on $G_K$
$$
 \rho=\frac{\psi_W^c/\psi_W}{\theta_W}
       =\left\langle\frac{\psi_W^c}{\psi_W}\right\rangle .
$$
This is independent of $W$: the two original characters differ by a fixed finite cubic twist, and Teichmüller lifting removes the twist from this formula. The character is anticyclotomic, unramified outside $p$ and trivial on torsion. Under class field theory it factors through $\Gamma=\operatorname{Gal}(K_\infty/K)$, the principal anticyclotomic $\mathbf Z_p$-extension. On principal local units it is the quotient of the two conjugate tautological Lubin--Tate characters. The local group on principal units is $1+p\mathcal O$, modulo rational principal units. Its conjugate quotient maps onto the principal norm-one units since $p$ is odd, and the global units are finite. Therefore
$$
                   v_p(\rho(\gamma)-1)=1
$$
for any topological generator $\gamma$ of $\Gamma$.

Let $\mathscr L_C$ be Rubin's series in the cohomological convention of Burungale--Kobayashi--Ota (BKO), Definition 3.13. Put $y_*=\rho(\gamma)-1$. If the Artin convention of the chosen Hamilton coordinate is reversed, evaluate that coordinate at $(1+y_*)^{-1}-1$ throughout. With the same choice of orientation on both sides one has
$$
  v_p(\#B_C)=v_p(\mathscr L_C(\rho))
        =2v_p(F_0(y_*))
        =2+2v_p(\Delta(y_*)),\qquad B_R=0.                          \tag{1}
$$
Here $F_0$ is the *original* untwisted angular quotient, whose principal ideal is $(Y\Delta(Y))$, and $\mathscr L_C(\rho)$ means evaluation of the signed power series. The terms in (1) are finite. In particular this is a value on the original series at an explicitly specified nontorsion point of valuation one. It gives the full order of a finite group, extending the residual equality in the companion theorem.

## Integral determinant at the exchanged character

Let $T_W=\mathcal O(\psi_W)$ and use the BKO cohomology line with coefficients $T_W^\vee(1)=\mathcal O(\psi_W^c)$. The usual group-ring action on the inverse system with corestriction identifies its universal coefficients with the inverse regular action. Thus its base change $\gamma\mapsto\rho(\gamma)$ has Galois coefficient
$$
          T'_W=T_W^\vee(1)\otimes\rho^{-1}=\mathcal O(\eta_W).
                                                                    \tag{2}
$$
For finite characters this convention is the one for which the sum with coefficients $\chi(\sigma)$ projects to the $\chi^{-1}$-eigenspace. Complex conjugation in BKO (3.1) instead exchanges the Tate lines and inverts the group-ring variable. Formula (2) specifies the convention even without naming the generator by a residue coordinate.

Consider the two-variable CM ray elliptic unit with its actual old conductor and the smoothing ideal $(11)$. The inverse system has coefficients $\mathcal O(1)$ before the Tate twist. The finite projector and twist to (2) have character $\eta_W/\chi_{\rm cyc}=\theta_W/\psi_W^c$, whose residue is $1/\overline{\psi_W}$, exactly the residual projector of the original $T_W^\vee(1)$. Thus the arithmetic evaluation takes place in the *same* two-variable character component as the original Rubin series. It twists the same norm-compatible Robert units. This follows directly by multiplying the character on each term of restriction and corestriction and passing to the inverse limit; it is the twisting of elliptic units in Johnson-Leung--Kings (JLK), Lemma 6.1. The finite part of the full ray group has prime-to-$p$ order: its old factor is fixed and its extra local factor divides $p^2-1$. No division by a wild group order occurs. The character on old inertia has the conductor of $\psi_W$ also after specialization. At $(11)$ the anticyclotomic character is trivial, $\psi_W((11))=-11$, and the smoothing factor of the normalized elliptic unit is $121-(-11)=132$, a unit. With inverse group-ring conventions the same test is its inverse-Frobenius version and remains a unit. Fixed changes of the old Betti generator, differential or choice of compatible division generator are units for all the primes retained. In particular the elliptic unit here generates the JLK smoothing ideal locally at the maximal ideal of this character component. Choosing a primitive Betti label in BKO Proposition 3.1 gives this same normalized Robert element: Kato Proposition 15.9 constructs it from the primitive $\mathfrak f_Wp^m$-division labels by twisting the Robert units and removing the smoothing factor. The fixed old degree and the index of a fixed choice of Betti lattice exclude at most finitely many $p$. [Kato, §15.4--15.9](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=137). [BKO, equations (3.1)--(3.5), Definition 3.13](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/7330258/7330258.pdf#page=15).

Denote the resulting actual class in $H^1(G_{K,S},T'_W)$ by $z'_W$, with $S$ the old bad places, $p$, and infinity. The following is an **integral** descent of JLK Theorem 5.2(3) and its determinant statement. At the original maximal ideal the smoothing ideal is generated by a unit. In its regular local Iwasawa ring the determinant map induced by the class has divisor zero at every height-one prime, including the prime over $p$. Therefore its determinant is a unit, and derived base change to the evaluation (2) identifies the two integral determinant lattices. Work with the perfect cone of the map from the rank-one free module placed in degree one. This step does not specialize a quotient of cohomology groups as though flat. The finite-part characteristic of the coefficient in that theorem can equivalently be separated first and then its two principal variables twisted by the original CM character. At the old ramified places nontrivial residual inertia has invertible difference from one, so their local terms are acyclic. These are precisely the characterwise hypotheses; no equivariant $\mu$-invariant assertion at an inert prime is used. [JLK, Theorem 5.2 and Corollary 5.3, pp. 24--25](https://arxiv.org/pdf/0804.2828#page=24).

The two characters $\eta_W,\eta_W^c$ have finite Bloch--Kato groups, by (2) of the companion theorem, Shapiro and conjugation. Their compact finite Selmer groups vanish. The global invariants and the local residual invariants at all finite places of $S$ for the two Tate-dual lines vanish (at $p$ this is the nontrivial fundamental tame character). Consequently global $H^1(T'_W)$ is torsion-free; Poitou--Tate and the Euler characteristic give rank one and finite $H^2(T'_W)$. Over $K_p$ the finite local submodule $H_f^1(T'_W)$ is saturated of rank one, and
$$
 Q_W=H^1(K_p,T'_W)/H_f^1(K_p,T'_W)
$$
is free of rank one over $\mathcal O$. These local ranks also follow by killing the finite tame twist, projecting the elliptic Kummer space and using its two labeled Hodge weights. The rational global $H^1$ maps injectively to $Q_W[1/p]$ since its finite kernel is zero. The class $z'_W$ is nonzero: equivalently one can use the finite-character explicit reciprocity law for the conjugate CM Tate line at $\theta_W$ and $L(\eta_W,1)\ne0$. For the first argument the two constructions yield identical coefficients (2) on every Galois element; the finite twisting on the conjugate line and the algebraic twisting on the original line are the same specialization of the two-variable Robert unit. Complex conjugation of the curve, differential and division labels identifies their systems, with the rational smoothing $(11)$ fixed. Only a fixed change of an old label or a group-like element from a changed division generator can occur.

The specialized cone is thus rationally acyclic. Its canonical determinant trivialization has valuation zero by the integral descent above. In explicit lengths this says
$$
   \operatorname{length}_{\mathcal O} H^1(G_{K,S},T'_W)/\mathcal O z'_W
         =\operatorname{length}_{\mathcal O} H^2(G_{K,S},T'_W).
                                                                    \tag{3}
$$
Poitou--Tate now supplies the exact sequence
$$
 0\longrightarrow H^1(G_{K,S},T'_W)
   \longrightarrow Q_W
   \longrightarrow \mathrm{Sel}_{f}(K,(T'_W)^*(1)\otimes
                      \mathbf Q_p/\mathbf Z_p)^\vee
   \longrightarrow H^2(G_{K,S},T'_W)\longrightarrow0 .
$$
At a finite place away from $p$ in $S$ the residual local groups vanish, and at $p$ the Tate-dual invariants vanish, giving the last zero. Local finite subspaces are exact annihilators. The dual Selmer group in this display has length $v_p(\#B_W)$: induction of the integral CM line gives the marked rank-two lattice over $\mathbf Q$ after tensoring with $\mathcal O$, because the residual induced representation is absolutely irreducible; both lattices are homothetic. The dual line is the conjugate CM line. Conjugation preserves the unique $p$-place and the finite conditions. The unramified flat coefficient change $\mathbf Z_p\to\mathcal O$ preserves length when one uses the respective uniformizers $p$. Combining the exact sequence and (3) gives
$$
             v_p(\#B_W)
              =\operatorname{length}_{\mathcal O}
                       \bigl(Q_W/\mathcal O\,\overline{\operatorname{loc}_p z'_W}\bigr).
                                                                    \tag{4}
$$
Thus the denominator in this index is a generator of the actual determinant line; no primitivity of an arbitrary local exponential or of an unspecified class has been assumed.

## A common local lattice and its absolute index

The twist from $C$ to $R$ is a sixth power locally at an inert $p$ since their coefficients differ by $25=5^2$ and the cube map is bijective on $\mathbf Z_p^\times$. The local isomorphism has unit differential. It identifies the two original integral CM Tate lines, their signed local Iwasawa modules, and the two *exchanged* local representations after (2). It also identifies the finite local subspaces by functoriality of Bloch--Kato. In this common module choose a generator $v_+$ of the positive-sign summand. Both original curves have sign plus. With unit changes if the integral generators were chosen independently, BKO (3.14) reads
$$
           \operatorname{loc}_p z_W=\mathscr L_W\,v_+.
$$
The construction already uses a single primitive generator in each integral rank-one lattice. Base change to $\rho$ is integral: the local residual invariants and dual invariants vanish, so the local cohomology complex in its degree-one realization is a free module and its specialization gives $H^1(K_p,T'_W)$. The projected image $\overline{v_{+,*}}$ of $v_+$ in $Q_W$ is consequently the same for the two curves up to an $\mathcal O$-unit.

For $R$, the original curve has analytic rank zero and finite whole Tate--Shafarevich group, so $\mathrm{Sel}_p(R/\mathbf Q)=0$ for all sufficiently large $p$. Its companion has $B_R[p]=0$ by the inert local-line comparison, and $B_R=0$ since this is a finite $p$-group. Equation (4) therefore proves that $\mathscr L_R(\rho)\overline{v_{+,*}}$ generates the common quotient integrally. Both factors are integral, so $\overline{v_{+,*}}$ itself is primitive. This calibrates the local regulator at the infinite-order character; finite-character interpolation was not applied at that character.

For $C$, formula (4) now gives exactly the first equality in (1). The [full integral comparison with the actual arithmetic reference](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) reads $(\mathscr L_C)=(F_0^2)=(Y^2\Delta^2)$ in the matched coordinate. Units stay units after $\rho$. This proves (1), including the vertical valuation. The absolute-value convention for the cardinality of $B_C$ uses its rank-two marked $\mathbf Z_p$ realization, without multiplying by the residue degree of $K_p$.

In particular
$$
          v_p(\#B_C)=2
       \quad\Longleftrightarrow\quad \Delta(0)\in\mathcal O^\times ,
$$
since $y_*\in p\mathcal O$. In that case $\mathrm{Sel}_p(C/\mathbf Q)=B_C[p]$ has dimension two; indeed the two independent original Mordell--Weil points already give dimension two, and a group of order $p^2$ cannot contain more. Thus the original usual primary group is zero then. In general the finite companion order can have larger valuation. Equation (1) proves nonvanishing of the original signed function at this noncentral argument for every sufficiently large $p$ in the specified ray; it leaves open whether the original first angular coefficient at zero is nonzero for infinitely many study primes.
