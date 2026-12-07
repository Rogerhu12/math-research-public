# Both auxiliary primes small on the same original packet: four separate mixed moments

Let $\mathcal Q(X)$ be the actual simultaneous large-factor packet of the R57 supplement for $d=137,219$, with $s\equiv-1\bmod1244$, $\eta X\le s\le X$, $p=p(s)> X^{.667}$ and $p\parallel s+1$. It already includes the six fixed-point activity conditions and the two single-star nonvanishing results. There is a constant $\epsilon>0$ and a subset still of size $\gg_{\rm old} X/\log X$ whose auxiliary primes occur in groups of at least $X^{\epsilon/2}$ distinct primes with the same $p$. Here $p\le X^{1-\epsilon}$, and no splitting type is prescribed. For every pair of distinct members $s,\ell$ of the same group, write $D=s\ell$ and sum over the characters $\xi$ of $C_s\times C_\ell$ nontrivial at both primes, with each $C_q$ the actual order-$p$ Gaussian ring-class quotient. Then, writing $A_d=L^{(2d)}(1,\chi_{-4})$ as in R57, for both $d$ one has
$$
 {1\over p^2}\sum_\xi L(\psi_d\xi,1)=2A_d+o(1),\qquad
 {1\over p^2}\sum_\xi L'(\psi_d^-\xi,1)=2(312/311)A_d\log D+O_d(1).
                                                                            \tag{1}
$$
The errors are uniform over these pairs. The physical zero-coordinate point on the R59 elliptic quotient, with both original projective fibres and all old labels, has
$$
             \widehat h(Y^-_{\ell s,d})
          \ll_d h_\ell^2h_s^2\log(2D)=o(p^2),\qquad h_q=(q+1)/p.       \tag{2}
$$
The two separate nonzero means in (1) do not assert a nonzero product on a common character orbit. The height estimate in (2) does not assert that this point is nontorsion.

**Keeping the original positive proportion.** Write $c_0X/\log X$ for any fixed lower bound furnished by R57 (1), decreasing $c_0>0$ once to permit deletion of $o(X/\log X)$ exceptions. If a member has $p>X^{1-\epsilon}$ then $s=hp-1$, $h\le 2X^\epsilon$. Uniformly for $\epsilon<1/10$ the two-form upper-bound sieve gives
$$
 \#\{n\le (X+1)/h:n,\,hn-1\text{ both prime},\ n>X^{1-\epsilon}\}
 \ll {X\over h\log^2 X}
        \prod_{t\mid h,\,t>2}\left(1+{1\over t-2}\right) .
$$
Only even $h$ occur. For uniformity, on the interval of length $x=(X+1)/h$ sieve the two forms at primes up to $x^{1/16}$. At odd $t$ the forbidden residues number $2$ unless $t\mid h$, when there is one; at $2$ there is one. The Selberg upper sieve with remainder level $x^{1/2}$ and the dimension-two fundamental upper bound gives the stated main bound, with uniform dimension constant since the local densities only decrease on the exceptional prime factors of $h$. The remainder is $O(x^{1/2}\log^{O(1)}x)$ by the exact Chinese-remainder count $O(2^{\omega(e)})$ per squarefree modulus. All counted prime values exceed the sifting cutoff. This is the classical dimension-two upper sieve; one may also use Selberg's quadratic weights with the same local densities. The elementary expansion of the displayed product gives
$$
 \sum_{h\le H}h^{-1}\prod_{t\mid h,\,t>2}(1+1/(t-2))
 \le (1+\log H)\prod_{t>2}(1+1/(t(t-2))).
$$
Consequently the number to delete is at most $(C\epsilon+o(1))X/\log X$ with an absolute $C$ for $\epsilon<1/10$. Choose $\epsilon<c_0/(4C)$. The bound is subtracted from the genuine admissible packet, not from a count omitting its old conditions. Finally there are at most $X^{1-\epsilon}$ choices of remaining $p$; the groups of size below $X^{\epsilon/2}$ therefore cost $o(X/\log X)$. The additional exceptional single primes for the lattice estimate below are deleted *before* this group-size cutoff.

**A uniform two-prime lattice estimate.** A Gaussian primitive vector means one with coprime rational coordinates. In R57 the non-root-of-unity short central lines of an admissible prime $s$ of shortest length at most $X^{1/3}$ have mean weighted contribution $O(X^{-1/1500}\log^{O(1)}X)$. This is the nonnegative absolute bound before the old signs are inserted, proved there by the norm of $z^{h_s}-\bar z^{h_s}$. The larger central lengths cost $O(h_s X^{-1/3}\log^{O(1)}X)$. For any fixed $B$ one can thus discard $o(X/\log X)$ primes and assume that for the $s$-kernel lines, the reciprocal lengths of their primitive shortest vectors with non-root-of-unity angle sum to $o((\log X)^{-B})$. A shortest vector has length $O(\sqrt{s})<s$ and hence is primitive for the ambient integer lattice. Any nonprimitive vector can be written as a positive rational integer times its primitive direction; the logarithm factors used below pay for those multiples.

Put $Y=X^{.6665}$. On any single-$s$ line write $v$ for a shortest vector, elongating to a lattice basis with determinant $s$. A noncentral row is at perpendicular distance $j s/|v|$ and has spacing $|v|$. Up to radius $Y$ its reciprocal lengths sum to $O(|v|/(js)+\log(2Y)/|v|)$; there are $O(Y|v|/s)$ such rows. When that number is positive $|v|\ll Y$. Summing gives $O(Y\log(2Y)/s)$ per line. On its central row the only primitive non-root directions are its own primitive shortest vector and its negative, and for a root-of-unity shortest direction these are both excluded. Thus over all $h_s$ lines every primitive non-root vector retained by the $s$ condition alone, of length at most $Y$, contributes total reciprocal length
$$
            o((\log X)^{-B})+O(h_sY\log X/s).
                                                                            \tag{3}
$$
In applying this to a pair of projective lines modulo $s,\ell$, restrict to primitive vectors invertible at both primes, as required in the Hecke series. Every such vector determines exactly one projective line at each prime, so the shortest-vector sum has bounded multiplicity even across all line pairs. If a shortest vector of a paired lattice is not primitive, its rational primitive direction fails one of the line conditions and its central row then has no admissible vector prime to $s\ell$. This disposes also of the rationally imprimitive exceptional directions.

The full mixed orthogonality condition is a union of at most $h_s h_\ell$ paired lattices of determinant $D=s\ell$. Cut the Gaussian approximate-functional-equation sum at radius $\sqrt D\log^2X$ with a negligible exponential tail. The noncentral rows contribute in total $O(h_s h_\ell D^{-1/2}\log^{O(1)}X)$ by the same row estimate. For the central rows with length $>Y$ the total is $O(h_sh_\ell\log^{O(1)}X/Y)$. For the remaining central rows use (3), with the logarithmic weight of the rational multiples and derivative. Both errors have power saving since $h_s,h_\ell\ll X^{.333}$, $.666<.6665$ and $.333+.6665<1$. Choose $B$ larger than the fixed logarithmic losses. This bounds the total non-root-of-unity contribution by $o(1)$ for each of the four separate sums.

**Orbit means and the other character rows.** Both new characters have conductor exponent one and the two local sign changes of R57 restore the original signs $+,-$. In the upper-half functional equation use $2\exp(-c_d |z|^2/D)$ and $2E_1(c^-_d |z|^2/D)$, with the corresponding original old weights, as in R57. Axes give the rational ideals once after division by the four Gaussian units; diagonal directions have even norm and are removed by the true old conductor. Removing the rational integers divisible by $s$ or $\ell$ changes these axes by $O(X^{-1}\log^{O(1)}X)$. The Mellin residues of $\Gamma(t)$ and $\Gamma(t)/t$ against the old incomplete $L(1+2t,\chi_{-4})$ are precisely the constants and logarithm in (1), with the factor $312/311$ for the fixed negative twist.

First take full $p^2$-character orthogonality in this fixed mixed-conductor sum. Subtract the two virtual coordinate subfamilies by inclusion–exclusion *in that same sum*, before interpreting it as an $L$-value for the remaining primitive characters. A single coordinate family divided by $p^2$ is $1/p$ times its single-kernel sum with the longer mixed cutoff. The noncentral rows there cost $O(h_q\sqrt D\,\log^{O(1)}X/q)$; its non-root central cost is $O(\log^{O(1)}X)$ by the original single-prime bound, and the rational axes cost $O(\log^{O(1)}X)$. These are $o(p)$. The twice-subtracted trivial row costs $O(\sqrt D\log^{O(1)}X/p^2)=o(1)$ by the unfiltered Gaussian sum. This establishes (1) with actual imprimitive characters excluded. Finally the unaveraged zero cell uses $O_d(h_sh_\ell)$ original neighbours of the fixed old parents; each individual image has height $O_d(\log(2D))$ by the fixed R59 PEL isogeny-height comparison, applied twice. The triangle inequality for the canonical-height norm gives (2). The lower bound sought for the same double-star point would require a common nonzero product or a separate measurement of its full Kummer reduction; (1) alone allows different mixed directions for its two factors.
## Independent verification and precise scope

The frozen proof has Git blob SHA `cc5219a6bf1736a0e9467c8f59f3eb9dfd2d6f37`. The coordinator and the independent global reviewer read it completely and independently reread the actual R57 simultaneous-packet proof, blob `dec8f468111827111bcc1ff55af2aa431a4b76b2`, in particular its positive-proportion supply and absolute short-central-line estimate. The sieve deletes a bound from that actual packet, after all six fixed-point tests; it does not replace the packet by unrestricted primes. Its standard quadratic upper-sieve setup and error bound can also be checked in Kedlaya's [Theorem 13.1](https://kskedlaya.org/ant/chap-selberg.html) and [§§14.2–14.3](https://kskedlaya.org/ant/chap-selberg2.html). The displayed local densities and the $h$-sum retain the dependence on the growing linear coefficient.

Both reviews checked the single-line row estimate, the primitive-vector multiplicity, the mixed cutoff used before subtracting the virtual coordinate families, and the complete old rational-axis factors. The exponent margins are strict: $h_sh_\ell/Y\ll X^{-0.0005}$, $h_sY/s\ll X^{-0.0005}$, and $h_s^2h_\ell^2/p^2\ll X^{-0.002}$, up to fixed logarithmic factors. These are bounds for the actual point and the four separate moments. A nonzero product on the same orbit, a nonzero first Kummer coefficient, and either original usual Sha conclusion have not been proved.


## Dense groups and close consecutive cofactors

In the R57 two-small-primes supplement there are constants $c_0,\eta,\epsilon>0$ such that, for all sufficiently large $X$, at least $c_0X/\log X$ of the original marked auxiliary primes $s\in[\eta X,X]$ remain after the old activity, individual angular estimates and the cutoff
$$
                 X^{.667}<p=p(s)\le X^{1-\epsilon}.
$$
Use the same primes and the same $\epsilon$. Put $H_p=(X+1)/p$ and let $\mathcal Q_p$ be their subset with large factor $p$. There is an absolute constant $C$ (depending only on the fixed exponent range) with
$$
 \sum_{X^{.667}<p\le X^{1-\epsilon}}\frac1p\le C
$$
for large $X$, by Mertens' theorem for primes. Consequently all groups with $|\mathcal Q_p|<cH_p/\log X$ account for at most $c(X+1)C/\log X$ of the marked primes. Choose $0<c<c_0/(4C)$. The remaining groups still contain at least $c_0X/(2\log X)$ marked primes in all. Each of these groups has $\gg_{\rm old}H_p/\log X$ members. Since $H_p\ge X^\epsilon$ and $\log H_p\asymp_\epsilon\log X$, the same lower bound can be written $\gg_{\rm old}H_p/\log H_p$.

The cofactors $h_s=(s+1)/p$ in such a group are distinct integers in $[\eta H_p,H_p]$. Writing the $N$ cofactors in increasing order, their $N-1$ consecutive gaps sum to at most $H_p$, so at least half of these gaps are at most $2H_p/(N-1)\ll_{\rm old}\log X$. Each such pair retains every original single-prime condition and the four separate two-prime means. No distribution of the study prime modulo four is required for the count.

The bounded reciprocal-prime sum can also be obtained directly from the Chebyshev upper bound $\pi(t)\ll t/\log t$ by partial summation over the fixed exponent interval; no prime distribution in a new progression is needed. Author canonical blob `76ec4ff1bdef0d566a63864f3a19460dcfaac786` was reconstructed byte-for-byte, including its missing terminal newline, and fully checked by root; global review independently supplied the same bounded-reciprocal-sum argument. A small difference between these rational cofactors is not a proved nonzero elliptic Kummer cross-localization.
