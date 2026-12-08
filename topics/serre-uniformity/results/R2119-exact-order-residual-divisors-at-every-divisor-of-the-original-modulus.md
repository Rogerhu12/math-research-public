# R2119. Disjoint exact-order divisors in the residual multiplicative support at every divisor of the original modulus

Use the genuine unmarked CM comparison with $k=\mathbf Q(\sqrt{-2})$, in the notation of [the seven-field theorem](R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md) or [its finite local criterion](R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md). Thus $E/\mathbf Q$ is non-CM, $J=A/B$ is in lowest terms, $B>0$, $N$ is the odd gcd of its pole orders, and $E_0[N]\simeq A_0[N]$ for the normalized rational quadratic twist and the fixed maximal-order CM reference of invariant $8000$. Every rational prime dividing $N$ is inert in $k$, every original pole is away from $2N$ and at least $2p_0-1$ for an actual exceptional input prime $p_0>37$. The normalized original $E_0$ has good reduction away from two and the true poles. A rational prime $q=x^2+2v^2$, $0<v\mid N,\ q\nmid 2N,\ 4\sqrt q<N$, is an actual good ordinary place with $J\equiv8000\bmod q$. This follows by dividing $\pi-a$ on the full prime-power torsion as in [the maximal ordinary reduction theorem](R2119-maximal-ordinary-reduction-from-all-prime-power-factors-of-the-original-level.md): the order conductor divides $v/\gcd(v,N)=1$. The three fixed primes $3,11,83$ always qualify. In characteristic three one may use the explicit check of the ordinary fibre in [§5 of the two-isogeny auxiliary theorem](R2119-two-isogeny-auxiliaries-with-divisible-contacts-on-the-odd-level-cm-branches.md).

Choose any nontrivial $M=\prod_{p\in\mathcal P}p^{h_p}$ made up of distinct original exceptional rational primes $p>37$ with $p^{h_p}\mid N$, and put $T=\operatorname{rad}(M)$. Define

$$
 H=A-8000B,\quad
 H_\parallel=2^{v_2(H)}\prod_{p\mid M}p^{v_p(H)},\quad
 X=H/H_\parallel,\quad Y_s=X+sTB\quad(s=1,2).
$$

Here $H\ne0$ by non-CM, $X$ is signed and odd, $B,T$ are odd, $(X,2TB)=1,\ (B,T)=1$. In particular the nonzero integers $X,Y_s$ are coprime and are units at all $p\mid M$. Neither ratio $Y_s/X$ is $0,1$ or $-1$: in the first and third cases reduce at any $p\mid M$, using $Y_s\equiv X\ne0\bmod p$. Define the two rational curves and their odd multiplicity supports by

$$
 U_s=2(Y_s^{2M}+X^{2M}),\quad V_s=(Y_s X)^M,\quad
 W_s=Y_s^{4M}+X^{4M},\qquad
 \mathcal B_s:y^2=x^3+U_sx^2+2V_s^2x,
$$


$$
 D_{e,s}=\prod_{\ell\ {\rm odd},\ e\nmid v_\ell(W_s)}\ell
       \qquad(e>1,\ e\mid M).
$$

These are the true odd residual ramification primes of $\mathcal B_s[e]$ away from the coefficient primes: the only other odd multiplicative valuations are multiples of $4M$, and $\mathcal B_s$ has good reduction at every $p\mid M$.

For each $p\mid M$ there is one row $s(p)\in\{1,2\}$ that works at **every** positive divisor $n>1$ of $M$ whose largest prime divisor is $p$. Writing $j=v_p(n)$, there is an actual prime $\ell_n$ of this row with

$$
 \begin{gathered}
 \operatorname{ord}_{\mathbf F_{\ell_n}^{\times}}(Y_{s(p)}/X)=8n,\qquad
 \ell_n\equiv1\bmod 8n,\qquad v_p(\ell_n-1)=j,\\
 e_n=v_{\ell_n}(W_{s(p)})>0,\qquad p\nmid e_n .                     \tag{1}
 \end{gathered}
$$

In particular $\ell_n\mid D_{p,s(p)}$ even if $h_p>j$. These primes are distinct for different $n$ in the same row since a single element of a finite field has one multiplicative order. No cross-row distinctness is assumed. With $\omega$ the number of distinct prime factors and $\tau$ the divisor function this gives the unconditional bounds on the original record's two computed radicals

$$
 \begin{split}
 \omega(D_{M,1})+\omega(D_{M,2})&\ge\tau(M)-1,\\
 \log(D_{M,1}D_{M,2})&\ge\sum_{1<n\mid M}\log(8n+1)
 >\tfrac12\tau(M)\log M+(\tau(M)-1)\log8.                           \tag{2}
 \end{split}
$$

For any fixed $p\mid M$, even prior to using composite $n$, the one selected row satisfies $D_{p,s(p)}\ge\prod_{j=1}^{h_p}(8p^j+1)$. This controls true non-$p$-divisible multiplicities and the exact coefficient-prime valuation of $\ell_n-1$, neither of which follows merely from an abstract primitive-divisor existence assertion.

Each prime in (1) is an actual good place of $E_0,A_0$, split in $k$ with the full original $N$-torsion comparison there. It gives a further exact contact on the **original invariant**, not just on the auxiliary discriminant. In $\mathbf Q(\zeta_{8n})$ define

$$
           x_{s,n}=8000+\frac{sT H_\parallel}{\zeta_{8n}-1}.
$$

There is a degree-one place above $\ell_n$, determined by $\zeta_{8n}\equiv Y_s/X\bmod\ell_n$, at which

$$
                     v(J-x_{s,n})=e_n.                                \tag{3}
$$

Thus on a genuine cyclotomic degree-one branch the original contact is not $p$-divisible. At every such place the good original residue Frobenius is congruent modulo the full $N$ to the Frobenius of $A_0$, whose rational prime norm $\ell_n$ now has the exact order condition (1). If $F_{s,n}$ denotes an elliptic curve of invariant $x_{s,n}$ over this cyclotomic field, then after a totally ramified good-reduction extension followed by unramified degree 12 its residue Frobenius is identified on $N$-torsion with $\operatorname{Frob}_{\ell_n}^{12}$ of $A_0$. No original pole at $\ell_n$ is asserted. There is no size bound on the inputs or any of the residual radicals in these statements.

## 1. A rational pencil whose remaining multiplicative primes all split in the true field

Writing $r_s=Y_s/X,\ t_s=2r_s^M$, the rational parameter of the standard rational two-isogeny equation is

$$
              u_s=U_s/V_s=t_s+4/t_s,\qquad u_s^2-8=(t_s^4+16)/t_s^2 .
$$

At $t_s=2$ this specializes to $u_s=4$, the model $y^2=x^3+4x^2+2x$ of invariant $8000$. In particular

$$
 \Delta_s=64 V_s^4(U_s^2-8V_s^2)=256 V_s^4W_s,\qquad
 c_{4,s}=16(U_s^2-6V_s^2).
$$

At an odd divisor of $V_s$ the constant $U_s$ is a unit by coprimality of $X,Y_s$. The reduction is minimal multiplicative with valuation $4M\,v_\ell(XY_s)$. At every odd divisor of $W_s$, $V_s$ is a unit and $c_{4,s}\equiv32V_s^2\bmod\ell$, so the curve has minimal multiplicative discriminant valuation exactly $v_\ell(W_s)$. All remaining odd primes are good. Since $Y_s\equiv X\bmod p$, all coefficient primes are good. Each mandatory $q=3,11,83$ divides $X$, and $Y_s$ remains a unit there. These places therefore are multiplicative with valuation divisible by $4M$ on each curve, which proves the non-CM property as well. The point $(0,0)$ is a rational two-torsion point, so [Lemos's rational-isogeny theorem, Theorem 1.3](https://link.springer.com/article/10.1007/s00209-018-2189-8) gives full mod-$p$ image of these auxiliary curves for every $p>37$. The coefficient-flat Hecke integer tests of the preceding two-isogeny theorem therefore remain available on these same true supports (take the fixed compulsory $q=11$).

At an original pole $r$, $X$ and $sT$ are units and $v_r(B)=n_r$. Hence $r_s=1+sTB/X$ is a unit at exact distance $n_r$ from 1, and $t_s-2$ has valuation $n_r$ as $r\nmid M$. Because $u_s-4=(t_s-2)^2/t_s$, the parameter distance from 4 is exactly $2n_r$. The invariant
$j(u)=256(u^2-6)^3/(4(u^2-8))$ has nonzero unit derivative $11200$ at $4$ at every such pole ($r\ge2p_0-1$). Therefore $v_r(j(\mathcal B_s)-8000)=2n_r$ exactly. As $V_s$ is a unit at $r$, the special fibre is the twist by a residue-field unit of the CM model at 4; one unramified twist accounts for the rational normalization of $A_0$ as well. Consequently the actual split-pole Frobenius acts by a single sign on $\mathcal B_s[N]$, and the inert-pole Frobenius has actual trace zero and square the identity on that same torsion. These assertions are the good-reduction comparison at the whole original odd level, not just congruence of envelopes bounding traces.

For an odd divisor $\ell$ of $W_s$, the unit $r_s^{M}$ has fourth power $-1$ in its residue field. Thus $\ell\equiv1\bmod8$, and in particular $\ell$ splits in the *imaginary* CM field $\mathbf Q(\sqrt{-2})$ as well as in $\mathbf Q(\sqrt2)$. Equivalently

$$
 W_s=\operatorname N_{k/\mathbf Q}
       (Y_s^{2M}-X^{2M}+\sqrt{-2}\,Y_s^M X^M).
$$

The positive-contact roots of the earlier pencil only forced splitting in the real field. Also $\ell\nmid B$: at any odd divisor of $B$ the two units $Y_s,X$ agree and $W_s\equiv2X^{4M}\not\equiv0$. Thus the actual original $E_0$ is good at all these odd primes. None divides $N$, since all prime factors of $N$ are inert in $k$.

## 2. An exact first congruence at every cyclotomic divisor

For $n>1$ dividing the odd integer $M$, denote the positive homogeneous cyclotomic value $\Phi_{8n}(Y_s,X)$ by $Q_{n,s}$. The polynomial is positive on the real primitive nonzero arguments here, as all its roots occur in distinct nonreal conjugate pairs. These are genuine factors:

$$
                  W_s=\prod_{n\mid M}\Phi_{8n}(Y_s,X),
$$

by the roots of $Z^{4M}+1$ and monicity. Every odd $\ell\mid Q_{n,s}$ satisfies $\ell\nmid 8M X Y_s$. The coefficient primes do not divide $W_s$ and neither does a prime divisor of $XY_s$. Over residue characteristic prime to $8M$, the polynomial $Z^{8M}-1$ is separable, so its distinct cyclotomic factors have disjoint root sets, of their indicated exact orders. Hence every such $\ell$ has $\operatorname{ord}_\ell(r_s)=8n$, and $v_\ell(Q_{n,s})=v_\ell(W_s)$. Also $Q_{n,s}$ is odd for all $n>1$: if $Y_s$ is even use $X$ odd and the unit constant coefficient; if both are odd use $\Phi_{8n}(1)=1$ because $8n$ has at least two different prime factors. The last identity follows by induction from the factorization of $Z^m-1$ at $Z=1$, giving $\Phi_m(1)=\ell$ for a prime power $m=\ell^a$ and 1 for other $m>1$.

Fix $p\mid M$. In the notation $n=p^j u$, we first only require $j\ge1,\ (p,u)=1,\ p\nmid\varphi(u)$, and $n\mid M$. Set $F=\Phi_{8u}$ as a homogeneous polynomial in two variables of degree $d=4\varphi(u)$, an integer prime to $p$. The cyclotomic identity

$$
 Q_{n,s}=\frac{F(Y_s^{p^j},X^{p^j})}{F(Y_s^{p^{j-1}},X^{p^{j-1}})}
                                                                    \tag{4}
$$

follows since for $p\nmid8u$, roots at level $8u$ after a $p^j$-th power consist of roots of orders $8u,8up,\ldots,8up^j$. Both sides of the quotient are $p$-units: $Y_s\equiv X\ne0\bmod p$, and $F(1,1)$ is 2 for $u=1$ and 1 for $u>1$. The homogeneous polynomial $F$ is symmetric, since $\Phi_{8u}$ is reciprocal of even degree; differentiating homogeneity at $(1,1)$ gives

$$
          F_1(1,1)=F_2(1,1)=\tfrac d2 F(1,1).
$$


Use the Teichmüller representative $\omega\in\mathbf Z_p^\times$ of the shared nonzero residue of $X,Y_1,Y_2$. Define $\alpha_s,\beta\in\mathbf F_p$ by

$$
    Y_s/\omega\equiv1+p\alpha_s,\qquad X/\omega\equiv1+p\beta
                                                   \pmod {p^2}.
$$

In particular $\alpha_2-\alpha_1\equiv(T/p)B/\omega\ne0\bmod p$. Hence at least one row $s(p)$ has $\alpha_s+\beta\ne0\bmod p$. This choice is independent simultaneously of $u,j,n$. One can compute $\omega\bmod p^2$ by a single $p$-th power of any integral representative with that residue. No compatible lift beyond the two digits need be specified. For any $j\ge1$, the binomial formula gives

$$
 Y_s^{p^{j-1}}=\omega(1+p^j\alpha_s)\bmod p^{j+1},\qquad
 X^{p^{j-1}}=\omega(1+p^j\beta)\bmod p^{j+1};
$$

their $p$-th powers for the numerator are just $\omega\bmod p^{j+1}$. Inserting in (4), and using $2j\ge j+1$ for all quadratic remainders, proves

$$
              Q_{n,s}\equiv1-\tfrac d2 p^j(\alpha_s+\beta)
                                                      \pmod {p^{j+1}}. \tag{5}
$$

In particular $v_p(Q_{n,s(p)}-1)=j$. For every odd prime factor of this integer $Q_{n,s(p)}$ one already knows $\ell\equiv1\bmod8n$. Expanding its complete prime factorization modulo $p^{j+1}$ gives

$$
       \sum_{\ell\mid Q_{n,s(p)}} v_\ell(Q_{n,s(p)})
                       \frac{\ell-1}{p^j}\not\equiv0\bmod p .          \tag{6}
$$

There is no missing dyadic factor. Therefore at least one term in the sum is nonzero, forcing (1) in that same actual factor. For every $n>1$ in the theorem, take its largest prime divisor $p$: factors of $u$ and all their predecessors are smaller than $p$, hence $p\nmid\varphi(u)$. This makes (5) and (6) valid for the full divisor set, even when $M$ contains many primes. Finally $\sum_{n\mid M}\log n=\tfrac12\tau(M)\log M$ by pairing $n,M/n$. Distinct orders within each row and counting the two products separately now give (2).

## 3. What each true residual prime reads on $E_0$

Fix the prime $\ell=\ell_n$ furnished in (1) and its row $s$. Since $\ell\equiv1\bmod8n$, it splits completely in the cyclotomic field of $8n$-th roots, and since $\ell\nmid8n$ those roots reduce without collision. Exactly one place sends the chosen primitive root to the unit $r_s\bmod\ell$. At that place the factor of the homogeneous polynomial $\Phi_{8n}(Y_s,X)$ corresponding to $\zeta_{8n}$ has full valuation $e_n$, whereas every other factor is a unit. Both $Y_s,X$ are units. Thus $v_\ell(r_s-\zeta_{8n})=e_n$. The identity

$$
       J=8000+\frac{sT H_\parallel}{r_s-1}
$$

is exact over $\mathbf Q$. Neither $\zeta_{8n}-1$ nor $r_s-1$ vanishes modulo $\ell$; moreover $\ell\nmid 2T H_\parallel$. Subtraction proves (3). The conjugate $x_{s,n}$ is nonreal over $\mathbf C$ since $\zeta_{8n}$ is nonreal and $sT H_\parallel\ne0$; in particular it is globally different from $0,1728$ and a Weierstrass model for that invariant exists. Its integrality at the indicated place follows from (3). Good reduction for the original $E_0$ was shown in §1. If the model for $F_{s,n}$ is not already good at the place, choose an integral short local equation and kill the minimal discriminant valuation $v$ by a totally ramified twelfth-root extension of a uniformizer, dividing the coordinates by powers $2v,3v$ of that twelfth root. Integrality follows from $3v(c_4)\ge v,\ 2v(c_6)\ge v$, since $x_{s,n}$ and $x_{s,n}-1728$ are integral and $\ell>3$. Both good reductions then have the same invariant. In nonspecial residue characteristic their twist becomes trivial over unramified degree 12: the generic twist needs a square root, and the cases $0,1728$ need a sixth or fourth root. For any finite residue field $\mathbf F_Q$ of characteristic $>3$, each unit becomes simultaneously such a power over $\mathbf F_{Q^{12}}$ by the geometric sum $(Q^{12}-1)/(Q-1)$ divisible by 4 and 6. This gives the stated identification at its actual Frobenius on prime-to-$\ell$ torsion, hence on the full original $N$. The large radical here is that of the particular auxiliary (and all its primes are paid with the actual valuations), not a lower bound on the number of poles of the original $J$.


## 4. Multiplicity accounting and validation

The root and both independent mathematical reviewers read the complete 14,741-character frozen proof (blob `4290b1e54e154572bf380d5f24716649d6ea9ec3`). The full-divisor argument is essential: for each $n>1$, its largest prime $p$ does not divide $\varphi(n/p^{v_p(n)})$, so the derivative $d/2=2\varphi(u)$ in (5) is a unit. The row is chosen using only $p$ and the two actual digits of $X,Y_1,Y_2$, and therefore works simultaneously at every such $n$, including all exponents at this coefficient prime. A nonzero term in the complete factorization congruence (6) supplies both the exact valuation of $\ell_n-1$ and the non-$p$-divisible multiplicity at that same rational prime.

The radical in (2) is the actual auxiliary residual multiplicative radical. Coprimality of $X,Y_s$, inertness of every prime dividing $N$, the fact that all odd divisors of $W_s$ are $1\bmod8$, and the explicit minimal invariants in §1 pay all possible coefficient-prime and bad-prime exceptions. In particular no divisor of $M$ or $N$ is silently discarded from the factorization congruence. For $n>1$ the cyclotomic values are odd, so there is no missing factor of two when they are expanded modulo $p^{j+1}$.

Different $n$ in the same row require different primes because their exact multiplicative orders differ. A prime can occur in both rows and is then counted separately in $D_{M,1}D_{M,2}$; no cross-row coprimality is used. The actual contact in (3) has the full multiplicity $e_n$, and residue degree one is established by the exact root of unity at that prime. The further good-reduction and degree-$12$ comparison is performed before using a Frobenius on $F_{s,n}[N]$, including special residual invariants.

At a genuine pole of the original curve the exact auxiliary invariant distance is $2n_r$, as proved by the quadratic critical point of $t+4/t$ at $t=2$ and the unit derivative $11200$ of $j(u)$ at four. It is not replaced by an unsupported extra factor of $M$. The original full $N$-torsion comparison is retained separately by the actual CM reduction at that pole.

These conclusions apply to the same unrestricted original input and its two computed auxiliary curves. The number and size of the original poles are not bounded by (2); the large quantity being forced is the auxiliary residual support. The remaining arbitrary-support cases are recorded in [open.md](../open.md) and [GAPS.md](../GAPS.md).
