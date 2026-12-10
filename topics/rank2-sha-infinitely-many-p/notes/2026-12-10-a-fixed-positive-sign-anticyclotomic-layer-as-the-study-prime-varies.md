# A fixed positive-sign anticyclotomic layer as the study prime varies

Let $K=\mathbf Q(\sqrt{-3})$ and let $\psi$ be the arithmetic Hecke character of $E:y^2=x^3+225$. Let $\Gamma_p$ be the anticyclotomic $\mathbf Z_p$-extension group of $K$. There is an absolute integer $n_0$ with the following property. Fix any $n\ge n_0$. For all sufficiently large good rational primes $p$, **every** character $\chi$ of $\Gamma_p$ of exact order $p^n$ for which the primitive functional equation has positive sign satisfies
$$
                         L(1,\psi\chi)\ne0.                              \tag{1}
$$
The threshold on $p$ may depend on the fixed $n$. At a split prime the sign is positive at every such layer. At an inert prime it is positive for odd $n$. In particular a single fixed odd $n$ works at both reductions. The proof also works simultaneously for a fixed finite list of CM twists of the same elliptic curve, using only the layers on which the character in question has positive sign.

In the actual ordinary and signed Hankel measures for this curve, an exact-order $p^n$ character value is consequently nonzero on that fixed layer for all sufficiently large admitted $p$. In particular, under the infinite usual-primary hypothesis the first depth at which the two moments on the residue disks are not all zero is bounded independently of $p$. At inert primes a fixed number of the original quaternionic levels suffices to recover the first nonzero integral digit of the two-jet quotient at the chosen depth $n$. Neither statement controls the first derivative at augmentation.

## The primitive average with its dual and finite factors

Write $P=\log p$, $Q=p^{n+1}$, and let $H_n$ denote the kernel of the ideal map to $\Gamma_p/p^n$. The pure characters of this quotient have trivial tame component. To see the conductor and size explicitly, class number one gives the ring class group from
$(\mathcal O_K/p^{n+1})^\times/(\mathbf Z/p^{n+1})^\times$ by dividing by the image of $\mu_6$. Before dividing, the tame order is $p-\chi_K(p)$ and the principal quotient is cyclic of order $p^n$, by the local logarithm. Here $\chi_K$ is the quadratic Dirichlet character of $K$. The prime-to-$p$ quotient by global units preserves that entire principal group. The conductor of every exact-order character is $(p^{n+1})$. An arbitrary fixed coset of $H_n$ therefore lies on at most $p+1$ projective directions modulo $Q$; an $H_{n-1}$ coset satisfies the same bound modulo $Q/p$. A direction is the orbit of a unit of $\mathcal O_K/Q'$ under multiplication by a rational unit modulo $Q'$. Including all unit representatives in this bound is harmless.

The fixed conductor of $\psi$ is $(90)$. On positive rational principal ideals prime to the conductor we have $\psi((k))=k\chi_K(k)$, by the central character of the weight-two CM form. On ideals coprime to the conductor the absolute value of $\psi$ is the square root of the norm. For a twist from one of the stated positive branches, conjugating ideals identifies the two Dirichlet series on the two sides of its functional equation. The gamma factor is the one of a weight-two holomorphic form, and the conductor of its induction to $\mathbf Q$ is $|D_K|N(\mathfrak f_\psi)Q^2$. Splitting the Mellin integral at the Fricke fixed point gives the exact central formula
$$
 L(1,\psi\chi)=2\sum_{(\mathfrak a,90p)=1}
    \frac{\psi(\mathfrak a)\chi(\mathfrak a)}{N\mathfrak a}
               \exp\left(-c_\psi N\mathfrak a/Q\right),\qquad
 c_\psi=\frac{2\pi}{\sqrt{|D_K|N(\mathfrak f_\psi)}}.                  \tag{2}
$$
Indeed the two half integrals at $s=1$ agree and integrating each exponential gives the displayed weight. The sign is constant on the primitive orbit. For the split local pair the inverse unit characters have opposite Gauss phases whose product is $\chi_{\mathfrak p}(-1)=1$ after normalization; their uniformizer factors cancel in the anticyclotomic pair, with the unramified CM character factors on the two sides having unitary product one. At old split pairs the conjugate unramified factors cancel, and the inert and ramified old uniformizers have trivial wild anticyclotomic value (at $3$ its square is rational). This keeps the sign of $E$, which is positive. For the inert twists the sign is $(-1)^{n+1}W(\psi)$ by the local sign calculation of [Agboola–Howard, Proposition 3.1 and Remark 3.2](https://arxiv.org/pdf/math/0401124); see also [Burungale–He–Kobayashi–Ota, §1.1.1](https://arxiv.org/pdf/2408.13932). For the functional equation and the Galois invariance of vanishing, see [Jia, §§2–3](https://arxiv.org/pdf/2412.05867). We use the fixed-old-field argument for this curve below. The varying-prime estimate in (1) will come from counting directions with both a small-prime sieve and a reciprocal weight.

Take $a=1/16$, $X=Q^a$, $y=P^3$. Let $\mathfrak D_y$ be the squarefree product of the prime ideals of norm at most $y$ away from $90p$. Multiply (2) by
$$
 M(\chi)=\sum_{\mathfrak d\mid\mathfrak D_y,\ N\mathfrak d\le X}
       \frac{\mu_K(\mathfrak d)\psi(\mathfrak d)\chi(\mathfrak d)}
            {N\mathfrak d}.
$$
Averaging over the characters of exact order $p^n$ uses precisely
$p\,1_{H_n}/(p-1)-1_{H_{n-1}}/(p-1)$. In each of the two kernels, denoted by $H$, the sum before this linear combination and the factor $2$ is
$$
 T(H)=\sum_{\substack{\mathfrak b\in H\\(\mathfrak b,90p)=1}}
 \frac{\psi(\mathfrak b)}{N\mathfrak b}
 \sum_{\substack{\mathfrak d\mid(\mathfrak D_y,\mathfrak b)\\N\mathfrak d\le X}}
 \mu_K(\mathfrak d)e^{-c_\psi N\mathfrak b/(QN\mathfrak d)}.           \tag{3}
$$
Thus the same mollifier multiplies the entire central value after folding its dual in (2).

## Counting primitive directions with large prime factors

Every ideal in (3) is uniquely $(k)\alpha$, where $k\ge1$ is an integer and $\alpha$ is a primitive integral ideal (no rational integer $>1$ divides it as an ideal). Since the prime at three is excluded, $\alpha$ is supported on split primes, using at most one side of each pair. Its class determines the anticyclotomic test; $(k)$ is trivial there. Take its primitive generator in a fixed half-open unit sector. Distinct primitive ideals have distinct rational directions for these representatives. Indeed proportional primitive lattice vectors differ only by sign.

Representatives on the same projective direction modulo $Q'=Q$ or $Q/p$ have planar determinant an integral multiple of $Q'$ in an integral lattice basis. Consequently in $T\le N\alpha<2T$ their arguments are separated by $\gg Q'/T$ if distinct. For each of the two kernels, or **any one coset** of it, their number in the shell is
$$
                           \ll p(1+T/Q').                                \tag{4}
$$
Further, if the ideal norms are all at most $(Q')^{1/2}$, each projective direction contains at most one such primitive ideal for all sufficiently large $p$.

We require a stronger estimate below norm $p^3$. Write $\tau_K$ for the ordinary ideal divisor function. For $z=P^2$ or $P^3$, call an ideal $z$-rough if all its prime ideal factors have norm greater than $z$. Uniformly in a coset of either kernel we claim that
$$
 \sum_{\substack{1<N\beta\le p^3\\\beta\ {\rm primitive},\,z\text{-rough}\\
                  \beta\ {\rm in\ the\ coset}}}
        \frac{\tau_K(\beta)}{\sqrt{N\beta}}
  \ \le\ e^{D_z}-1,\qquad
 D_z=C_n\frac{P}{\log z}\,z^{-1/2+C_0/n}.                              \tag{5}
$$
Here $C_0$ is absolute and $C_n$ may depend on fixed $n$. We give the multiplicative counting argument. On the slab $z^j\le N\beta<z^{j+1}$, $1\le j\le 3P/\log z$, each $\beta$ has at most $j$ prime factors counted with multiplicity. If the slab contains $B$ ideals, select one prime at random from each split conjugate pair involved. The expected number using only the chosen sides is at least $B/2^j$. Retain a selection attaining this. For
$$
                 k=\left\lfloor\frac{nP}{2(j+1)\log z}\right\rfloor
$$
the product of any $k$ retained ideals, including repetitions, is primitive, belongs to the same $k$th-power coset, and has norm at most $p^{n/2}\le(Q')^{1/2}$. Hence there are $O(p)$ different products. Each has at most $kj$ prime factors. Labeling each factor occurrence with one of the $k$ positions bounds the number of ordered factorizations by $k^{kj}$, also for repeated factors. It follows that $B\le(2k)^j(Cp)^{1/k}$. For all sufficiently large fixed $n$, $k\ge2$ throughout the range, $k\le nP/(2j\log z)$, and $1/k\le4(j+1)\log z/(nP)$. We may take $C_0=16$ after increasing $C_n$. Since $\tau_K(\beta)\le2^j$, the contribution of the slab is at most $(D_z/j)^j$; summing and using $j!\le j^j$ proves (5).

For $p^3<N\beta\le X$, the uniform bound (4) on dyadic intervals, and $\tau_K(\beta)\le (N\beta)^{o(1)}$, show that the corresponding sum in (5) is $O_n(p^{-1/2+o(1)})$. Here we discarded the roughness condition and used $X<Q/p$. The $o(1)$ is taken as $p\to\infty$ at fixed $n$. These estimates are valid after translating the coset by any ideal prime to $90p$.

## The low part of the average

For $N\mathfrak b\le X$ all its divisors in $\mathfrak D_y$ occur in (3). Replacing the exponentials by one costs
$$
 \ll (X/Q)\sum_{N\mathfrak b\le X}\tau_K(\mathfrak b)/\sqrt{N\mathfrak b}
 \ll X^{3/2+o(1)}/Q.
$$
Möbius inversion retains precisely the ideals prime to $\mathfrak D_y$. Let $S$ consist of the rational primes dividing $90p$ and the rational primes under $\mathfrak D_y$. The term from $\alpha=1$ is
$$
 \sum_{k\le\sqrt X,\ (k,S)=1}\frac{\chi_K(k)}k
    = c_{y,p}+O\big(X^{-1/(2\log y)}(\log y)^C\big),\quad
 c_{y,p}=L(1,\chi_K)\prod_{\ell\in S}(1-\chi_K(\ell)/\ell)
             \gg(\log y)^{-1}.                                          \tag{6}
$$
For the error, keep the fixed primes of $90$ and $p$ in a base character cutoff. The sums of $\chi_K(j)1_{(j,90p)=1}$ on any interval are $O(1)$ independently of $p$, by the fixed old period and subtraction of the multiples of $p$. Inclusion-exclude the remaining rational primes. For a squarefree divisor $k_0$ of their product, the tail after $\sqrt X$ is $O(\min(X^{-1/2},1/k_0))$. With $u=1/\log y$, sum the majorant $X^{-u/2}k_0^{-1+u}$. Its Euler product is $O((\log y)^C)$ since $\ell^u\le e$. This proves (6), including the old and $p$ Euler factors. The lower bound follows from $L(1,\chi_K)>0$ and the elementary Mertens product bound.

For the remaining primitive $\alpha$ its prime divisors must all have norm greater than $y$. The inner partial sum over the allowed integers $k$ is $O((\log y)^C)$, uniformly for all truncation endpoints: apply the same inclusion-exclusion with the bound $O(1/k_0)$ on partial harmonic sums. By (5) at $z=y=P^3$ the total nontrivial-direction error is $O((\log y)^C(D_y+p^{-1/2+o(1)}))$. For fixed $n$ sufficiently large compared with $C_0$, $D_y=O_n(P^{-1/4})$. Consequently the entire low part equals $c_{y,p}+o(c_{y,p})$, with the same leading term in both kernels.

## The high part and the second smoothness threshold

Put $T_0=Q^{a/2}$ and $M_0=QX(\log Q)^2$. In (3) we may first truncate at $N\mathfrak b\le M_0$ with error smaller than every fixed inverse power of $Q$: prior to regrouping, $N\mathfrak b>M_0$ and $N\mathfrak d\le X$ force $N\mathfrak a>Q(\log Q)^2$, and the complete positive exponential tail absorbs the polynomial number and weights of the divisors.

For $N\alpha>T_0$ bound the divisor sums absolutely by $\tau_K(\mathfrak b)$, sum $1/k$ up to $\sqrt{M_0}$, and use (4) in dyadic intervals. The contribution is
$$
             \ll Q^{o(1)}p\big(T_0^{-1/2}+\sqrt{M_0}/Q'\big).             \tag{7}
$$
Here and below $Q'\ge Q/p$. For all sufficiently large fixed $n$, (7) is $O_n(Q^{-c_1})$ for an absolute $c_1>0$.

Now let $N\alpha\le T_0$. The complementary restriction $N\mathfrak b>X$ puts $k>K_\alpha=(X/N\alpha)^{1/2}\ge Q^{a/4}$. For each squarefree $\mathfrak d$ in (3) set $\mathfrak d_1=(\mathfrak d,\alpha)$, $\mathfrak d_2=\mathfrak d/\mathfrak d_1$. The possibilities for $\mathfrak d_1$ number at most $\tau_K(\alpha)$. After $\mathfrak d_1,\mathfrak d_2$ have been fixed, the remaining divisibility requirement is exactly $\mathfrak d_2\mid(k)$, or equivalently $k_0\mid k$, with $k_0$ the squarefree product of rational primes below $\mathfrak d_2$. This remains correct when the two ideals have prime divisors on opposite sides of a split prime: a repeated rational prime occurs only once in $k_0$. There are at most $3^{\omega(k_0)}$ choices for $\mathfrak d_2$ for any $k_0$, all supported on primes $\ell\le y$ outside $90p$. Any further dependence on $\mathfrak d_1$ and the bound $N\mathfrak d\le X$ only removes terms from this estimate. For each such $\mathfrak d$, partial summation with the monotone exponential weight gives
$$
 \left|\sum_{\substack{K_\alpha<k,\ N\alpha k^2\le M_0\\
                        k_0\mid k,\ (k,90p)=1}}
 \frac{\chi_K(k)}k\exp(-c_\psi N\alpha k^2/(QN\mathfrak d))\right|
 \ll \min(K_\alpha^{-1},k_0^{-1})
 \le K_\alpha^{-u} k_0^{-1+u}.                                         \tag{8}
$$
Indeed one factors $k=k_0j$, and uses the uniformly bounded interval sums of the base character, also when $K_\alpha/k_0<1$. Summing $3^{\omega(k_0)} k_0^{-1+u}$ costs at most $(\log y)^C$. The part left is bounded by
$$
 Q^{-a/(4\log y)}(\log y)^C W_H,\qquad
 W_H=\sum_{\substack{N\alpha\le T_0\\\alpha\ {\rm primitive},\ \alpha\in H}}
                 \tau_K(\alpha)/\sqrt{N\alpha},                         \tag{9}
$$
with the old and $p$ primes still omitted.

To estimate $W_H$ take the *smaller* threshold $z=P^2$. Split $\alpha=\sigma\beta$, putting all primes of norm at most $z$ in $\sigma$. The divisor weight is multiplicative across this decomposition. For each $\sigma$, the primitive $z$-rough $\beta$ is in a single translated coset, so its total weighted sum up to $T_0$ is at most $e^{D_z}+O_n(p^{-1/2+o(1)})$, including the unit ideal if present. On the other hand
$$
 \sum_{\sigma\ z\text{-smooth}}\frac{\tau_K(\sigma)}{\sqrt{N\sigma}}
 \le\prod_{N\mathfrak l\le z}(1-1/\sqrt{N\mathfrak l})^{-2}
 \le\exp(C_K\sqrt z/\log z).
$$
The last bound follows by partial summation from the Chebyshev bound for rational primes, grouping the split and inert prime ideals. In particular $C_K$ does not depend on $n$. Formula (5) gives $D_z=O_n(P^{2C_0/n}/\log P)=o_n(P/\log P)$ for $n>2C_0$. Thus
$$
                  \log W_H\le C_K P/\log P+o_n(P/\log P).
$$
In (9) the negative logarithmic contribution is $-a(n+1)P/(12\log P)$. Choose $n_0$ large enough that $a(n+1)/12>C_K+1$ and all previous bounds hold whenever $n\ge n_0$. This choice precedes taking $p\to\infty$. Equations (7)–(9) make the entire high part $o(c_{y,p})$. With (6), both averages in (3) satisfy $T(H)=c_{y,p}(1+o(1))$. The exact primitive combination in (2) is consequently $2c_{y,p}(1+o(1))$. In particular some $\chi$ in the primitive orbit has nonzero central value.

For completeness, vanishing is constant on this orbit. Normalize the weight-two newform induced from $\psi\chi$. The action of $\operatorname{Gal}(\overline{\mathbf Q}/K)$ sends its coefficients to those for $\psi\chi^\sigma$, since the values of the arithmetic CM character belong to $K$. The Galois-equivariance of vanishing of the critical modular symbol at $1$ gives the assertion (equivalently, Shimura's algebraicity and equivariance of the central critical values after division by the plus period). The cyclotomic field of $p^n$th roots is disjoint from $K$ for $p>3$, so the action reaches every primitive character. For a fixed larger coefficient field the same is true outside its finite ramification set: any nontrivial subfield of the $p$-power cyclotomic field is ramified at $p$. This proves (1). For a finite list apply the same proof individually and take the maximum of the finite thresholds. In particular when the original toric formula contains two central factors, both factors are nonzero at the **same** character with its two prescribed orientations.

## Nonzero finite values of the actual Hankel ratios

Fix an odd $n\ge n_0$ from now on. At inert primes the actual coordinate of the original section $s_{225}$ is $D_C$ and the physical rank-zero coordinate is $D_R$, a unit. The [integral Rubin comparison](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) compares $D_C^2$ to the primitive signed Rubin function by an Iwasawa unit, with at most Artin inversion. At every character of exact order $p^{2H-1}$ the normalized signed Coates–Wiles factor is nonzero and this very branch interpolates the primitive central value. The comparison retains the full old lines and the [wild toric local factors](2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). Thus (1) makes $(D_C/D_R)(\zeta-1)\ne0$ for every primitive $p^n$th root of unity $\zeta$. The other degree-ninety denominator $D_B$ is also a unit, so it gives the same nonvanishing. Any fixed old smoothing factor used in taking the spherical or seven-cutoff frame in the cited comparison is a unit on this branch outside the same fixed finite exceptions.

At split primes one can also read the [original Hamilton square](2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md): its factors are $\psi_{225}\chi$ and $\psi_{400}\chi^{-1}$. The old primes remain fixed; the product of the two primitive Gauss factors and both unit-root factors is nonzero. Both CM characters have positive sign in the split tower. Applying (1) to the two primitive characters separately gives the two nonzero factors in this pairing. More generally, when applying the preceding proof to a fixed elliptic CM twist, use the rational support of its own primitive old conductor in place of that of $90$, throughout (2), (3), (6), (8). The prime ramified in $K$ belongs to that support because the restriction of the finite character to the rational local units at three is ramified. Its rational scalar character away from those primes is still $\chi_K$.

For the *Hankel* ratio itself the ordinary numerator is the units-only Amice transform of the section $U$ and its denominator is the corresponding physical rank-zero unit for $V$. We verify nonvanishing of the numerator at finite characters, which requires more than equality of orders at the origin. Write $Z_U(T)=\int_{\mathbf Z_p^\times}(1+T)^{\log\langle x\rangle/\log(1+p)}d\mu_U(x)$ for the marked numerator. At positive $m=(p-1)t$, and $T_m=(1+p)^m-1$, one has
$$
 Z_U(T_m)=\Omega_p^m h_m(U)+O(p^m),\qquad h_m(U)=m![z^m]U.
$$
This follows by separating the inner ball in the integral measure. The [primitive Hermite square and ordinary interpolation, (5)](2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md) give
$$
 A(v^t-1)=c_p B^m E_p(m)\big(\Omega_p^m h_m(U)\big)^2,
 \qquad E_p(m)=(1-\psi_m(\mathfrak p)/p)(1-\psi_m^{-1}(\bar{\mathfrak p})).
                                                                         \tag{10}
$$
Here $B=bN(\mathfrak f_\psi)$ in the scalar convention of (5) there, $c_p=a\Omega_p/6\ne0$, and $a,b$ are fixed nonzero algebraic scale factors. All primes where $B$ fails to be a unit are omitted. The retained Néron period is the same on the two sides. In the [ordinary ray computation, (4)](2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), $v\in1+p\mathbf Z_p$ generates the principal units. Hence $b_p=\log(v)/((p-1)\log(1+p))\in\mathbf Z_p^\times$. Put $[b_p]T=(1+T)^{b_p}-1$. In (10) both terms subtracted from one have valuation $m$.

Consider the meromorphic function on the open unit disk
$$
                M(T)=A([b_p]T)/(c_p Z_U(T)^2).
$$
The denominator is a nonzero analytic function, by the [native Hankel comparison](2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md). Its zeros at the origin are initially allowed. For every $s\in\mathbf Z_p$ take positive $t_j\to s$ $p$-adically with $t_j\to\infty$ in the real topology and divisible by the finite residue order of $B$. This is possible by CRT. Then the Teichmüller part of $B^{(p-1)t_j}$ disappears, $E_p((p-1)t_j)\to1$, and the inner-ball discrepancy tends to zero. Near $s=0$ the resulting identity of analytic functions of $T=(1+p)^{(p-1)s}-1$ reads, in meromorphic form,
$$
                 M(T)=\exp\!\left(\frac{\log_p B}{\log(1+p)}
                                      \log(1+T)\right).                 \tag{11}
$$
Indeed the limits give the identity after multiplying by $Z_U^2$, first on infinitely many parameters accumulating at zero and then in its analytic germ. In particular $M(0)=1$ after removal of the apparent singularity. We do not assume that the exponent on the right lies in $\mathbf Z_p$ or use that exponential at a torsion point. Instead $M([p]T)=M(T)^p$ is true in the germ by (11), and on the full disk by clearing both analytic denominators and the identity theorem for power series. For a $p$-power root $\zeta$, iteration sends $\zeta-1$ to zero. Since $M$ is regular of value one there, the meromorphic identity forces $M$ to be regular and nonzero at $\zeta-1$ itself. Thus the zero order of $A([b_p]T)$ at any such point is exactly twice that of $Z_U(T)$. The primitive split Katz interpolation uses $\psi\chi$ with the actual inverse local orientations; its ramified epsilon factors are nonzero. Since $[b_p]$ permutes the exact-order points, (1) and (10)–(11) prove nonvanishing of the physical $Z_U/Z_V$ at the entire chosen layer. Positive weights in (10) never replaced a finite-character interpolation by a formal omission of the inner ball.

A nonzero primitive value at depth $n$ implies that the true mass vector on $\mathbf Z/p^n$ is nonzero by finite Fourier evaluation. Hence under the infinite usual-primary hypothesis the first active depth $h(p)$ for either physical measure satisfies $1\le h(p)\le n$. For example, the [simultaneous-disk bound](2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md) gives
$$
 \limsup_{m\to\infty}v_{\mathfrak p}J_m(L)/m^2
 \ \le\big(p^{h(p)-1}\tau+v_p((p^{h(p)-1})!)\big)/s_p,\qquad
 \tau=1+v_pL,
$$
where $s_p$ is the number of actually active parents at the first such depth. No lower estimate for that number is needed for (1).

There is a further integral consequence at inert primes. Write $n=2H-1$. The [projective height of the original theta quotient, (1)](2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md) bounds the absolute height of the nonzero $F(\zeta-1)=(D_C/D_B)(\zeta-1)\in K(\zeta)$ by
$$
             \tfrac12(H-1)\log p+\tfrac34\log(p+1)
                     +\eta H\log p+O_{\eta,C,B}(1).
$$
There is only one place over $p$ in $K(\zeta)$, since $K_p$ is unramified quadratic and the cyclotomic factor is totally ramified of its full global degree. Thus $v_p(F(\zeta-1))\log p\le h_{\rm abs}(1/F(\zeta-1))=h_{\rm abs}(F(\zeta-1))$ for the integral value. In the true two-jet quotient $\mathcal B_n=\mathcal O[X]/(X^{p^n}-1)^2$ its first nonzero $p$-digit $\kappa_n$ is at most this valuation by integral evaluation. Changing from $D_B$ to $D_R$ preserves $\kappa_n$ by multiplication by an Iwasawa unit. It follows that $\kappa_n$ is bounded by a constant depending only on this fixed $n$. The [integrally corrected raw-layer formula](2026-12-10-the-active-children-of-the-physical-hankel-measure-from-one-integrally-corrected-theta-layer.md) consequently computes the first nonzero two-jet digit at depth $n$ from one raw quaternionic level of index bounded independently of $p$: one may take any index at least $\lfloor(n+1)/2\rfloor+\kappa_n+1$. This conclusion concerns the digit at the fixed depth $n$; the projection from there to a shorter quotient can increase the common divisibility. The nonzero finite values leave open which study primes have nonzero first derivative at the augmentation and hence a finite entire usual primary group.
