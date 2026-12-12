# A biquadratic norm probe for genuine traces at Eisenstein-inert primes

Let $E/\mathbf Q$ be non-CM. Select attained nonsplit-normalizer levels $p^{h_p}$ at distinct odd primes $p>37$, in the sense of the original [dihedral witness](R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md). Put $P=\prod p^{h_p}$ and let $G$ be the Galois group of the compositum of their rotation fields with $M=\mathbf Q(\sqrt{-3})$. For $g\in G$ put $W(g)=\prod_{\varepsilon_p(g)=-1}p^{h_p}$. Select one coefficient prime $r$, put $K=K_r$, $D=|\operatorname{disc}K|$, and assume $K\ne M$. Let
$$
 U=\min_{g|_M\ne1,\ g|_K=1}W(g).
$$
The two conditions are compatible since $M,K$ are distinct quadratic fields. **Theorem (proved).** For every $\epsilon>0$ one has uniformly
$$
                     U^4\ll_\epsilon(rD)^{1+\epsilon}.                 \tag{1}
$$
No assumption is needed on the denominator, the number of fields, their dependence, or the heights $h_p$. The selected coefficient $r$ enters only to the first power in the data on the right. In the noncube transition $H=10+VT=P^{2+o(1)}$, this gives, for a fixed absolute $a>0$,
$$
                     rD\ge T^{12/7+a}.                               \tag{2}
$$
The proof detects a nonzero genuine integer trace. Its reduction modulo three can vanish.

## The detecting field

Let $\lambda_r(n)=(n/r)$, the primitive character of $r^*=(-1)^{(r-1)/2}r$. Let $B$ correspond to $\lambda_r$ if $r\equiv1\pmod4$, and to $\lambda_r\chi_M$ if $r\equiv3\pmod4$. Thus $B=\mathbf Q(\sqrt r)$ or $\mathbf Q(\sqrt{3r})$, respectively. Set $F=KB$. The large-prime local theorem [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) gives that $K$ is unramified at $r$. Since $B$ ramifies at $r$ and $K\ne M$, $F$ is biquadratic and $M\not\subset F$ (the two subfields involving $B$ ramify at $r$). On a prime $q\nmid 6rD$ splitting completely in $F$ and inert in $M$ we have
$$
                \varepsilon_r(q)=+1,\qquad (q/r)=(-1/r).
$$
A degree-one Frobenius lift at $q$ is in the nonsplit Cartan at $r$. Its determinant is $q$ modulo $r$. If its trace vanished modulo $r$, its characteristic polynomial would be $X^2+q$ with two distinct rational roots modulo $r$. The only elements of the nonsplit Cartan with a rational eigenvalue are the scalars. We have therefore forced nonzero trace modulo $r$ for every lift. At a potentially good prime the degree-one good-model argument of [the octahedral theorem, §3](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md) now furnishes a common nonzero integer trace $a$, with $|a|\le2\sqrt q$, on the prime-to-$q$ torsion for a compatible lift. This local argument uses only potential good reduction, and is independent of the ternary image. Restriction of the lift to $G$ is allowed even if another selected field ramifies at $q$. The outer trace at each of its negative levels is zero modulo that full level. A selected coefficient prime $q$ cannot serve as such a witness: at its own large nonsplit level reduction is potentially supersingular, and each degree-one good-model trace at $q>3$ is zero. The primitive Tate criterion excludes a true pole at the residue characteristic of a selected large coefficient. Hence for a detecting prime away from true poles
$$
                         U\le W(g)\le |a|\le2\sqrt q .                \tag{3}
$$

## Detecting the prime by rational Burgess sums

Write $Z=10rD$. At $q\nmid6rD$ the coefficients $c(n)$ of $\zeta_F$ are positive ideal counts, $0\le c(n)\le d_4(n)$. If $v_q(n)$ is odd for a positive coefficient, $q$ is completely split, since every nonsplit unramified Frobenius in the biquadratic group has residue degree two. Delete the primes of $6rD$. For either $\xi=1$ or $\xi=\chi_M$, the series of $c(n)\xi(n)$ away from the deletion is the product of the four rational Dirichlet functions for $\xi\widehat{\operatorname{Gal}(F/\mathbf Q)}$. At each $q>3$ dividing $rD$, exactly two of the four characters ramify, with conductor exponent one. Only bounded powers occur at two and three. The product of the four primitive conductors is $\ll (rD)^2$ in both products. The untwisted product has one principal member, and the twisted product has none.

Fix $\eta>0$ small and $X=Z^{1/2+\eta}$. For a fixed nonnegative smooth $w$ of integral one supported in $(1/2,1)$, rational Burgess plus the smooth hyperbola decomposition gives
$$
 \sum_{(n,6rD)=1}c(n)\xi(n)w(n/X)
       ={\bf1}_{\xi=1}\mathcal R X+O_\eta(XZ^{-c_\eta}),
$$
where $\mathcal R$ is the residue after deletion, and $c_\eta>0$. Specifically, truncate each nonprincipal character of primitive conductor $f$ at a smooth short cutoff $f^{1/4}Z^{\eta/10}$. Burgess for squarefree odd part, resolving the bounded two-part in progressions, saves a power relative to length on each smooth dyadic block above this scale. The deletion is allowed by the divisor expansion as in [the dihedral hyperbola, §2](R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md); long deletion divisors are bounded trivially after extracting a small power of $Z$. The combined short box has length at most $O(Z^{1/2+2\eta/5})$. Summing a long nonprincipal variable last gives the stated power saving with the other variables summed harmonically. For the principal factor, summation of the integers prime to the deletion gives its density times the length with endpoint error $O_w(2^{\omega(6rD)})$, again summable over the short box. Extending each short harmonic nonprincipal sum to its full value at one has power-saving error by partial summation (periodicity beyond any sufficiently large fixed power of $Z$). This is the four-rational-factor case of the cited argument. Siegel's bound for the three quadratic factors at one and the deleted local factors give $\mathcal R\gg_\delta Z^{-\delta}$ for every fixed $\delta>0$; the constant may be ineffective. Thus positive coefficients with $\chi_M(n)=-1$ carry weight $\gg_\delta X Z^{-\delta}$ for all sufficiently small fixed $\delta$.

To remove true poles uniformly, assume $U>Z^{1/4}$ since otherwise (1) holds. Every true pole $q$ satisfies $P\mid q^2-1$ by the primitive Tate criterion, so $q\ge\sqrt P$ and at most $2^{\omega(P)}$ classes modulo $P$ contribute. If $P>X^2+1$ there is no such $q\le X$. Otherwise $Z^{1/4}<P\le X^2+1$, and the reciprocal sum of the candidates through $X$ is $\ll 2^{\omega(P)}(P^{-1/2}+P^{-1}\log(2X))\ll Z^{-1/8+o(1)}$. Deleting their multiples from the smooth sum costs at most $XZ^{-1/8+o(1)}$ by the divisor majorant. Some qualifying $n\le X$ remains. It has a prime factor $q$ with odd valuation and $\chi_M(q)=-1$, so $q$ is a detecting prime. Equation (3) gives $U^2\le4X$. Taking $\eta$ sufficiently small proves (1). For bounded $Z$ there are only finitely many detecting fields, and for each we can fix one such prime by Dirichlet in progressions. Either it is a pole, bounding $P$ by $q^2-1$, or (3) applies. The same convention handles bounded data in the variants below.

In the transition the [forced sign theorem](R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md) gives $U\ge T^{3/7+a_0}$, since $M$ lies in the span after discarding any levels with field $M$. Also $T\ge P^{a_0}$ after decreasing $a_0$. Substitution and a sufficiently small fixed $\epsilon$ give (2).

## A prescribed additional sign

One can force one more condition $\lambda(g)=\delta$ with $\delta=\pm1$ and $\lambda$ a quadratic character of the selected sign group, provided it is compatible with the two auxiliary splitting conditions and $\chi_M=-1$ on the compositum. Adjoin to $F$ the field of $\lambda$ if $\delta=1$, or of $\lambda\chi_M$ if $\delta=-1$, and denote the result by $F'$. Compatibility is exactly $M\not\subset F'$. Now use the minimum $U_{\lambda,\delta}$ restricted to the three conditions on $G$. If $d=[F':\mathbf Q]$ and $S'$ is the product of the primes greater than three ramified in $F'$, the same argument gives
$$
                  U_{\lambda,\delta}^2
                     \ll_\epsilon (2S')^{d/8+\epsilon},\qquad
                  S'\mid r\,\operatorname{rad}(D D_\lambda),
                  \qquad d\in\{4,8\}.                              \tag{4}
$$
Indeed each such prime ramifies in $d/2$ of the characters, and the bounded conductor at two or three costs an absolute constant for $d\le8$. In the pole deletion step one may assume $U_{\lambda,\delta}>(2S')^{d/16}$, which again makes $P$ large enough compared with the analytic data. If the new condition is already implied by splitting and the negative sign, one keeps the original field and degree four. The compatibility qualification matters when another rotation field ramifies at the selected coefficient $r$.

There is also a variant replacing the negative sign of $M$ by a single nonprincipal quadratic character $\xi$ of the selected sign group. Keep $K$ fixed and take $B$ to be the field of $\lambda_r$ for $r\equiv1\pmod4$ or of $\lambda_r\xi$ for $r\equiv3\pmod4$ (allow the trivial field). Assume $\xi$ is nontrivial on $G_{KB}$. A prime split in $KB$ with $\xi(q)=-1$ again has $(q/r)=(-1/r)$ and nonzero trace. Put
$$
         Q=\max_{\nu\in\{1,\xi\}}\prod_{\chi\in\widehat{\operatorname{Gal}(KB/\mathbf Q)}}D_{\nu\chi}.
$$
The same proof, deleting $6rD D_\xi$, yields $(\min_{\xi(g)=-1,\ g|_K=1}W(g))^4\ll_\epsilon (2Q)^{1/2+\epsilon}$. Indeed the short cutoff is $Q^{1/4}$ up to an arbitrarily small power. The deletion has polynomial size in $Q$: the character group and its twist jointly contain the information of $K$, $\xi$, and $\lambda_r$. In particular when $r\equiv3\pmod4$ and $r\nmid D_\xi$, the fourth power is $\ll_\epsilon(2r\operatorname{rad}(D D_\xi))^{1+\epsilon}$. Every odd ramified prime appears in half the characters of the biquadratic group, before and after twisting, since the conductor of $\xi$ outside six lies in the ramified support of $KB$. When $r\mid D_\xi$, the ramification in $\lambda_r\xi$ at $r$ can instead cancel, requiring the exact conductor product above. The fixed $M$ in (1) always satisfies $r\nmid D_M$.
