# R2119. Exact anti-invariant digits on each cyclotomic divisor couple auxiliary inertia to original Frobenius

Suppose a genuine unmarked CM comparison has been attained in $k=\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$, with the reductions and full pole-gcd comparison of [the seven-field theorem](R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md), or [its local criterion](R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md). Write $E_0/\mathbf Q$ for the normalized non-CM curve, $A_0$ for its rational maximal-order reference, $J=A/B$ with $(A,B)=1,\ B>0$, and $N$ for the odd gcd of the positive pole orders of $J$. There is a true pole, $E_0[N]\simeq A_0[N]$, all primes of $N$ are inert in $k$, and $E_0$ is good away from its true poles and the rational prime dividing the field discriminant. Fix $M=\prod p^{h_p}>1$ with distinct original exceptional primes $p>37,\ p^{h_p}\mid N$; write $T=\operatorname{rad}(M)$. In this theorem an auxiliary and a true Frobenius of the original elliptic curve are measured at the **same rational prime** in every conclusion. There is no smallness assumption on any conductor or any set of supports.

Put $m=7,8$ in the respective rows, with $\chi$ the primitive quadratic character of discriminant $-m$, and put $\eta=\sqrt{-7},\sqrt{-2}$, respectively. Define

$$
 \begin{array}{c|c|c}
 m&g(Z)&b\\ \hline
 7&(Z+3375)(Z-16581375)&-7\\
 8&Z-8000&2 .
 \end{array}
$$

Set $C=B^{\deg g},\ H=Cg(J)\ne0,\ H_\parallel=2^{v_2(H)}\prod_{p\mid M}p^{v_p(H)},\
 X=H/H_\parallel,\ Y_s=X+sTC$ for $s=1,2$. As before $X$ is odd, $(X,2TC)=1$, the $X,Y_s$ are coprime and nonzero, and $t_s=Y_s/X$ is not $1$ or $-1$. At each selected $p$, $t_s\equiv1\bmod p,\ v_p(t_s-1)=1$ for **both** rows.

For $m=8$ use the actual auxiliary curve $\mathcal B_s:y^2=x^3+U_sx^2+bV_s^2x$ of [the exact-order divisor theorem](R2119-exact-order-residual-divisors-at-every-divisor-of-the-original-modulus.md), with $U_s=2(Y_s^{2M}+X^{2M})$, $V_s=(Y_sX)^M$. For $m=7$ use the same Weierstrass shape with the explicit cubics evaluated at $(D,E)=(Y_s^M,X^M)$:

$$
 U_s=2D^3+22D^2E+20DE^2-2E^3,\qquad
 V_s=3D^3+D^2E-2DE^2-3E^3 .
$$

Define $W_s=\Phi_m(Y_s^M,X^M)$ with $\Phi_m$ the homogeneous cyclotomic polynomial. For $p\mid M$ and $e=p^a,\ 1\le a\le h_p$ put

$$
        D^W_{e,s}=\prod_{\ell\nmid2m,\ e\nmid v_\ell(W_s)}\ell ,
$$

and use the same definition for $e=M$. The superscript specifies which multiplicative support is counted; in the seven row other divisors of $V_s$ can also be ramified. Every prime counted here is a true multiplicative prime for $\mathcal B_s$, with the indicated valuation.

Fix **either row** $s\in\{1,2\}$. For each divisor $n>1$ of $M$, let $p$ denote the largest prime of $n$, $j=v_p(n)$, $h=h_p$, $P=p^h$. There exists a prime $\ell_{s,n}$, distinct for the different $n$ on this row, with

$$
 \begin{gathered}
     \operatorname{ord}_{\mathbf F_\ell^\times}(t_s)=mn,\qquad
     \ell\equiv1\bmod mn,\qquad
     e_\ell=v_\ell(W_s)>0,\\
     v_p(e_\ell)+v_p(u_{\mathfrak l}^{p+1}-1)\le j,\qquad
       u_{\mathfrak l}=\pi_{\mathfrak l}/\bar\pi_{\mathfrak l}.
                                                                    \tag{1}
 \end{gathered}
$$

Here $\mathfrak l$ is a specified place above $\ell$ in the actual $k$, and $\pi_{\mathfrak l}$ generates this prime ideal. The valuation in the inert coefficient ring has $v_p(p)=1$. At $\ell$, $E_0,A_0$ are good and $\ell\nmid N$. The Frobenius of $E_0[P]$ has the projective order of $u_{\mathfrak l}\bmod P$. In particular

$$
 \left|\rho_{\mathcal B_s,P}(I_\ell)\right|\,
      \left|\operatorname{Frob}_{\ell}(E_0[P])^{\rm proj}\right|_p
                       \ \ge\ p^{\,2h-j},                              \tag{2}
$$

where the second quantity is the $p$-part of the order of the actual projective matrix. The two individual orders in (2) are precisely $p^{h-v_p(e_\ell)}$ and $p^{h-v_p(u_{\mathfrak l}^{p+1}-1)}$. In particular $\ell\mid D^W_{p^j,s}$. For $j=1$, *both* $p\nmid e_\ell$ and $u_{\mathfrak l}^{p+1}\not\equiv1\bmod p^2$; when $h=1$ the second assertion concerns the fixed CM generator, without asserting a level $p^2$ on $E_0$. For every $h\ge2$ there are therefore actual primes on the given row at which auxiliary inertia and original projective Frobenius have orders $p^h$ and a multiple of $p^{h-1}$, respectively.

Each separate row, without multiplying two different radicals, now satisfies

$$
 \omega(D^W_{M,s})\ge\tau(M)-1,\qquad
 \log D^W_{M,s}\ge\sum_{1<n\mid M}\log(mn+1)
   >\tfrac12\tau(M)\log M+(\tau(M)-1)\log m .                         \tag{3}
$$

This includes arbitrarily many distinct original primes and arbitrarily high powers of a fixed prime. At all these same primes the original $J$ has an exact residue contact described in §3. The rational first-digit assertion $v_p(\ell-1)=j$ of [the exact-order divisor theorem](R2119-exact-order-residual-divisors-at-every-divisor-of-the-original-modulus.md) in the eight row remains a separate conclusion there on a possibly different prime; (1) concerns anti-invariant digits and makes its own witness selection.

## 1. The seven-row cubic pencil

For $m=7$ take $\zeta=\zeta_7$ chosen so $\zeta+\zeta^2+\zeta^4=(-1+\eta)/2=\omega$; the other sign simply conjugates all formulas. Set $f(Z)=\prod_{a=1,2,4}(Z-\zeta^a)=Z^3-\omega Z^2+\bar\omega Z-1$. Homogenize $f$ to degree three and put $\alpha=1+3\eta$, of norm 64. The two cubic integers defining $U_s,V_s$ are

$$
       U=\alpha f+\bar\alpha\bar f,\qquad
       V=(\alpha f-\bar\alpha\bar f)/(2\eta).
$$

The formulas give exactly the displayed integral coefficients, and

$$
 U^2+28V^2=4\,\mathrm N\alpha\, f\bar f
           =256\,\Phi_7(D,E).                                        \tag{4}
$$

At a rational prime $\ell\nmid14$ dividing this cyclotomic value in the construction, $Y_s,X$ are units modulo $\ell$; if one vanished, the leading or constant coefficient of $\Phi_7$ is 1. The two factors $f,\bar f$ have distinct roots in residue characteristic prime to 7: all primitive seventh roots stay distinct. Since $\alpha$ is a unit at $\ell$, $U,V$ are both nonzero modulo $\ell$ at these points. Thus $16b^2 V^4(U^2-4bV^2)$ is the discriminant of a model with unit $c_4=16(U^2-3bV^2)$, and its minimal valuation equals $v_\ell(W_s)$. At the primes dividing $V$ separately there is no claim of $M$-divisible multiplicities.

For $T_0=D/E$ near 1, $U/V$ is regular, has value $-42$, and derivative $-448$ at 1. For instance $U(1)=42,V(1)=-1,U'(1)=70,V'(1)=9$. At every original pole $r\ge2p_0-1$ the valuation of $T_0-1=t_s^M-1$ is $(\deg g)n_r=2n_r$, since $X,s,T,M$ are units and $v_r(B)=n_r$. The derivative of $j(u)=256(u^2-3b)^3/(b^2(u^2-4b))$ at $-42$ is an $r$-unit, as all its prime factors in numerator or denominator are at most 19. This proves good reduction with $v_r(j(\mathcal B_s)-16581375)=2n_r$. The model at $-42,-7$ is the rational 2-isogeny target of the reference $j=-3375$. Up to an unramified twist it identifies the odd torsion of the good reduction at $r$, just as in [the two-isogeny auxiliary theorem](R2119-two-isogeny-auxiliaries-with-divisible-contacts-on-the-odd-level-cm-branches.md). At a split genuine pole this gives actual scalar frobenius on all $N$; at an inert pole it gives trace zero and Frobenius square one at level $N$. The eight row uses exactly the good-reduction calculation at $u=4$ in the cited source, with true contact $2n_r$. The proof below also yields an actual prime of multiplicative reduction for each of these curves, ensuring non-CM.

## 2. A half of the cyclotomic polynomial and its first nonzero anti-invariant digit

For every divisor $u$ of $M$ write

$$
  f_{u,+}(Z)=\prod_{\substack{a\bmod mu,\ (a,mu)=1\\ \chi(a)=1}}
                (Z-\zeta_{mu}^a),\quad
  f_{u,-}=\bar f_{u,+},\quad C_u(Z)=f_{u,+}(Z)/f_{u,-}(Z).
$$

In this formula $mu=m\cdot u$, and $\zeta_{mu}=\exp(2\pi i/(mu))$ with compatible choices; conjugating all choices changes no valuation. Both monic factors belong to $\mathcal O_k[Z]$, as the fixed group of $\ker\chi$ in this cyclotomic extension cuts out exactly $k$. They have equal degree. For $u=1$ in the seven row they are $f,\bar f$ above, up to simultaneous interchange. In the eight row they are $Z^2+\eta Z-1,\ Z^2-\eta Z-1$, again up to interchange, from the primitive eighth roots. In each case

$$
     C_1(1)=-1,\qquad d_0=(C'_1/C_1)(1)
      =\begin{cases}\pm\eta&m=7,\\ \pm2\eta&m=8.\end{cases}
$$

These derivative values follow directly from the displayed cubics/quadratics. The denominators at 1 are units at every selected $p$.

There is an identity of rational functions for every $n\mid M$:

$$
 C_1(Z^n)=\prod_{u\mid n}C_u(Z)^{\chi(n/u)},\qquad
 C_n(Z)=\prod_{e\mid n}C_1(Z^{n/e})^{\mu(e)\chi(e)} .                 \tag{5}
$$

Indeed an $m u$-th primitive root $\zeta_{mu}^a$, $u\mid n$, maps to $\zeta_m^{a n/u}$ under the $n$-th power. These are all roots mapping to primitive $m$-th roots because $(m,n)=1$; the sign is $\chi(a)\chi(n/u)$. Each multiplicity is one and all factors are monic. This proves the first formula; the Dirichlet convolution inverse of $\chi$ on these integers is $\mu\chi$, giving the second.

Let $p,j$ be chosen from $n>1$ as in the theorem. In the unramified quadratic ring at $p$, put $\delta=t_s-1,\ v_p(\delta)=1$. For a squarefree $e\mid n$ with $\mu(e)\ne0$, $b_e=n/e$ has $v_p(b_e)\ge j-1$. Binomial expansion for $p$ odd gives $t_s^{b_e}=1+b_e\delta\bmod p^{j+1}$. For example, raise $1+\delta$ first to the prime-to-$p$ part of $b_e$, and then to its $p$-part, at each stage the quadratic remainder having valuation at least one higher than the linear term. Taylor expansion of the fixed rational function $C_1(Z)/C_1(1)$ at 1 therefore gives $1+d_0 b_e\delta\bmod p^{j+1}$. Multiplying (5), including reciprocal terms, is valid to this precision since all these corrections have valuation at least $j$ and $2j\ge j+1$. The product of the constant factors is $1$ because its exponent is $\sum_{e\mid n}\mu(e)\chi(e)=2^{\omega(n)}$; here every prime in $n$ is inert in $k$. We obtain

$$
 C_n(t_s)\equiv1+d_0\delta
       \prod_{q^v\parallel n}q^{v-1}(q+1)\pmod {p^{j+1}}.            \tag{6}
$$

Indeed the coefficient sum in (5) is $n\prod_{q\mid n}(1-\chi(q)/q)$. The factor on the right of (6) has $p$-valuation exactly $j-1$ before $\delta$: every other prime $q<p$ is odd so $q+1<p$, and $p+1$ is a unit. This proves

$$
                 v_p(C_n(t_s)-1)=v_p(C_n(t_s)^{p+1}-1)=j.             \tag{7}
$$

In particular the normalized anti-invariant integer values cannot disappear as rational numbers. Positivity or randomness of individual Frobenius angles is not used.

## 3. Paying the valuations by actual primes

Homogenize $f_{n,+}$ to its degree and put $w=f_{n,+}(Y_s,X)\in\mathcal O_k$. Its norm is $Q=\Phi_{mn}(Y_s,X)$, where $mn=m\cdot n$, and $w/\bar w=C_n(t_s)$. The integer $Q>0$ is a factor of $W_s=\prod_{n'\mid M}\Phi_{mn'}(Y_s,X)$. If a prime dividing $M$ divided $Q$, it would divide $\Phi_{mn}(1)$ since $Y_s\equiv X\ne0$ there. But $\Phi_{mn}(1)=1$ for $n>1$, as $mn$ has at least two distinct prime factors. A prime dividing $X Y_s$ cannot divide $Q$ by the leading and constant coefficients. At $m=8$, 2 cannot divide $Q$: if both arguments are odd use again $\Phi_{mn}(1)=1$, otherwise use the unit endpoint coefficient. At $m=7$, reducing $\Phi_{7n}$ modulo 7 gives $\Phi_n^6$ because $7\nmid n$. If both arguments are units modulo 7 its vanishing would require a primitive root of order $n>1$ in $\mathbf F_7^\times$, impossible since every prime dividing $n$ exceeds 37. The prime 2 likewise has no primitive root of order $7n$, and if an argument is even the other argument is odd. This removes all rational primes of characteristic dividing $2mM$.

At any remaining divisor $\ell$ of $Q$, the root $Y_s/X\bmod\ell$ has exact order $mn$ by separability of $Z^{mM}-1$. Hence $\ell$ splits completely in $\mathbf Q(\zeta_{mn})$, so in $k$; it divides exactly one of the rational factors in $W_s$, and $v_\ell(Q)=v_\ell(W_s)=e_\ell$. The two factors $f_{n,+},f_{n,-}$ have disjoint reduction roots at $\ell$ by the same separability, so just one place $\mathfrak l$ above $\ell$ divides $w$, to exact power $e_\ell$. Also $\ell\nmid B$, since otherwise $Y_s/X\equiv1\bmod\ell$. The actual $A_0,E_0$ have good reduction and $\ell\nmid N$, since $\ell$ splits in $k$. In the eight row the minimal valuation $v_\ell(\Delta_{\mathcal B_s,\min})=e_\ell$ was checked in the exact-order theorem; in the seven row use (4).

The fixed field $k$ has class number one and units $\{\pm1\}$, so each $\mathfrak l$ has a generator $\pi_{\mathfrak l}$ with norm $\ell$; signs cancel on division by conjugates. Unique ideal factorization gives exactly

$$
        C_n(t_s)=\prod_{\ell\mid Q}
                    u_{\mathfrak l}^{\,e_\ell}.
$$

For every selected $p$, each $u_{\mathfrak l}\bmod p$ has norm one and thus $u_{\mathfrak l}^{p+1}=1\bmod p$. If all factors satisfied
$v_p(e_\ell)+v_p(u_{\mathfrak l}^{p+1}-1)>j$, then all $u_{\mathfrak l}^{(p+1)e_\ell}$ would equal one modulo $p^{j+1}$ by the binomial theorem; this contradicts (7). The hypothetical equality $u_{\mathfrak l}^{p+1}=1$ in $k$ can equivalently be assigned infinite valuation (in fact the distinct ideals above $\ell$ preclude it). This proves (1). In the good split CM reduction the Frobenius of the fixed $A_0$ generates one of the two primes above $\ell$, up to unit and conjugacy; its projective order on $P$-torsion is the order of $u_{\mathfrak l}$ up to inversion. The actual original $E_0[P]\simeq A_0[P]$ gives the identical projective order. If $d_p=v_p(u_{\mathfrak l}^{p+1}-1)\le j\le h$, its $p$-part is $p^{h-d_p}$: $p+1$ kills the residue unit group of norm one and is prime to $p$, and successive $p$-th powers each raise a positive valuation by one. For the multiplicative auxiliary $\ell\ne p$, the whole inertia at level $p^h$ is a Tate unipotent of order $p^{h-v_p(e_\ell)}$, since the nonsplit sign is unramified and $v_p(e_\ell)<j\le h$. This proves (2). Distinct $n$'s produce distinct primes within **this same row**, and the sum of $\log n$ over all divisors of $M$ is $\tfrac12\tau(M)\log M$. This proves (3).

For precision, each prime of the last argument transfers its entire weight to contact of the **original** $J$, not only to the auxiliary parameter. At the unique degree-one place of $\mathbf Q(\zeta_{mn})$ sending the chosen primitive $\zeta_{mn}$ to $t_s\bmod\ell$, one has $v_\ell(t_s-\zeta_{mn})=e_\ell$, as exactly that linear factor of the homogeneous cyclotomic polynomial vanishes. Since $g(J)=sT H_\parallel/(t_s-1)$, this gives

$$
 v_\ell\left(g(J)-\frac{sT H_\parallel}{\zeta_{mn}-1}\right)=e_\ell .
$$

All denominators just used are units at that place. Consider the degree-one or degree-two étale algebra over this local field with equation $g(Z)=sT H_\parallel/(\zeta_{mn}-1)$. It is étale in characteristic zero even for the quadratic: a global double root would make its nonreal right side equal to the rational critical value of $g$. Each root $x$ is locally integral. The product of $J-x$ over the roots is the displayed difference; in its local number fields this gives exactly $e_\ell=\sum_w f_w v_w(J-x)$ with $f_w=1,2$. At a given simple residue root $J$ only one positive term occurs, of residue degree one; the sum also covers repeated reduction roots and possible quadratic residue extension. At a positive contact the elliptic curve of invariant $x$ has potentially good reduction; after a totally ramified degree-12 extension it has a good model (divide the integral short model by suitable powers of the twelfth root of a uniformizer). Over residue degree 12 the reduction is isomorphic to the original good reduction, including invariants $0,1728$; equivalently every unit of a finite field of characteristic $>3$ becomes a fourth and a sixth power in its twelfth extension. Thus even at these original special contacts the angular constraint is supported on a genuine recorded residue prime with the complete multiplicity, with no mandated pole support or conjectural distribution. None of the radical bounds is an upper bound for the unrestricted original modulus.


## 4. Exact validation of the pencil, the first digit, and the same-prime orders

The root and both independent mathematical reviewers read the complete 16,519-character frozen proof (blob `17b6ebbd0352b0e5a9a24e773e6c8618071be0f2`). The root separately expanded the seven-row cubic pencil using exact integer coefficients. In increasing powers of $D/E$, the coefficient vectors are
$$
 U=(-2,20,22,2),\qquad V=(-3,-2,1,3).
$$
Every coefficient of $U^2+28V^2$ is $256$, giving (4) coefficient by coefficient. At one, $U=42$, $V=-1$, and the quotient derivative is $-448$. The derivative of the invariant at $u=-42$ is
$$
       j'(-42)=-\frac{3^6\,5^2\,17^2\,19}{2^6},
$$
so it is indeed a unit at every genuine original pole in the stated range. This verifies the actual good reduction and the precise distance at those poles.

In the anti-invariant expansion, the signs $\chi(n/u)$ belong to the same chosen embedding of the quadratic field in the cyclotomic field. The Dirichlet inverse is $\mu\chi$, and the constant term is $(-1)^{2^{\omega(n)}}=1$ for every $n>1$. At the largest prime $p\mid n$, all other odd $q\mid n$ satisfy $q+1<p$; this pays the exact valuation $j$ in (7) and makes the argument valid for either fixed row and the complete divisor set. No choice of a different row for each divisor is used here.

The principal factorization retains both the unique oriented prime above each rational $\ell$ and its full multiplicity $e_\ell$. Since $v_p(u_{\mathfrak l}^{p+1}-1)\ge1$, (1) implies $v_p(e_\ell)<j\le h$ and $v_p(u_{\mathfrak l}^{p+1}-1)\le h$. Therefore neither of the two exponents used in (2) is replaced by a negative number or by an unstated truncation. The first order is the actual Tate inertia order on the auxiliary curve; the second is the actual $p$-primary projective Frobenius order on the original curve, transferred by its already proved full $P$-torsion comparison. They are measured at the very same rational prime supplied by the full principal product.

In the seven-row pencil, primes dividing $V_s$ can provide additional ramification not counted in $D^W_{e,s}$; the superscript is retained throughout. The result supplies lower bounds for this specified genuine part of the residual support, and does not claim a fixed lowered conductor outside $W_s$. The determinant-digit witness in the eight-row theorem may be a different rational prime from the present angular witness. The exact original-$J$ contact and its local norm formula include residue degree two and repeated reduction roots before a good-reduction Frobenius is used.

These coupled local orders and the separate-row radical bounds hold without a support or density assumption. They give no uniform upper bound for the original modulus; the unrestricted cases remain in [open.md](../open.md) and [GAPS.md](../GAPS.md).
