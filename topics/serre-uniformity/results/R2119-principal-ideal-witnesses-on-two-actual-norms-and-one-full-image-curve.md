# R2119. A principal ideal forces a non-scalar Frobenius in each of two actual norm values, and full image over explicit Kummer extensions

Use the genuinely unmarked $k=\mathbf Q(\sqrt{-7})$ branch of [the exact CM theorem](R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md). Thus $E/\mathbf Q$ is non-CM with an original Cartan prime $p_0>37,\ p_0\equiv1\bmod12$ and this actual quadratic quotient. Its invariant is $J=A/B$, $(A,B)=1,\ B>0$, its true poles have positive orders of odd gcd $N$, and at least one pole exists. The normalization $E_0$ has $E_0[N]\simeq A_0[N]$ with $A_0$ the fixed rational maximal-order CM model, good away from 7; $E_0$ is good outside 7 and the true poles. Every prime dividing $N$ is inert in $k$, no pole divides $14N$, and $N\mid r+1$ at every true inert pole. Write

$$
 M=\prod_{p\in\mathcal P}p^{h_p},\quad T=\operatorname{rad}(M),
 \qquad \emptyset\ne\mathcal P\subset\{p>37:p\mid N\},
 \qquad 1\le h_p\le v_p(N).
$$

Everything below applies to this actual whole record, without a restriction on the size of a residual discriminant or its prime support. The two polynomials in $J$ are those used in [the two-isogeny theorem](R2119-two-isogeny-auxiliaries-with-divisible-contacts-on-the-odd-level-cm-branches.md). We give the precise rescaling needed to prescribe the principal ideal at 2, 7 and the coefficient primes. It produces specified auxiliary norm values belonging to the original $J$; their prime factors need not themselves be original poles.

Set

$$
 \eta=\sqrt{-7},\quad a=-42,\quad c=a-2\eta,\quad
 g(X)=(X+3375)(X-16581375),\quad H=B^2g(J)\in\mathbf Z,\quad C=B^2 .
$$

Then $H\ne0,\ (H,C)=1$. Put

$$
 H_\parallel=\prod_{p\mid M}p^{v_p(H)},\qquad
 H_\perp=H/H_\parallel,\qquad V=(14H_\perp)^M.
$$

For now use the two rows $s=1,2$, and define

$$
 U_s=aV+sTC^M,\qquad
 w_s=cV+sTC^M,\qquad
 W_s=w_s\bar w_s=U_s^2+28V^2 .
                                                                    \tag{1}
$$

Here the overbar is the nonidentity automorphism of $k$. Each odd $\ell\mid W_s$ is split in $k$, is prime to $7MB$, and is a genuine prime of good reduction of $E_0,A_0$. Take the unique prime ideal $\mathfrak l\mid\ell$ dividing $w_s$, and any generator $\pi_{\mathfrak l}$ of it. Its norm is $\ell$. Put $u_{\mathfrak l}=\pi_{\mathfrak l}/\bar\pi_{\mathfrak l}$, independent of the generator's sign. This is the projective CM Frobenius ratio for that rational prime up to inversion. Its order modulo any $p^h$ in the unramified quadratic coefficient ring is the true projective order on $E_0[p^h]$ when $p^h\mid N$.

The following conclusions hold.

1. For each $s$ and $p\in\mathcal P$, at least one *actual odd prime divisor* of $W_s$ has $u_{\mathfrak l}\ne1\bmod p$. If $p\ne47$ one can insist on $u_{\mathfrak l}^{24}\ne1\bmod p$. In particular this applies to the input $p_0$ whenever selected. For fixed $M$ and $p$ these are deterministic necessary conditions on the complete factorization of each computed norm (1).
2. For every $p\in\mathcal P$, **at least one** of the two rows has an actual odd divisor $\ell$ with

$$
          p\nmid v_\ell(W_s),\qquad
          u_{\mathfrak l}^{p+1}\not\equiv1\bmod p^2 .                 \tag{2}
$$

It lies in the true mod-$p$ residual multiplicative support of the associated two-isogeny auxiliary $\mathcal B_s:y^2=x^3+U_s x^2-7V^2x$, at which its minimal discriminant valuation is precisely $v_\ell(W_s)$. If $h_p\ge2$, the actual projective Frobenius on $E_0[p^{h_p}]$ at this $\ell$ has order divisible by $p^{h_p-1}$. The two rows have disjoint odd prime supports. The selected row, prime and direction may depend on $p$; (2) and the prime of part 1 may differ. For $h_p=1$ the mod-$p^2$ assertion is about the fixed CM generator, without an extra level assertion on $E_0$.
3. There is an explicit number field $L_s/k$ of degree $2M$ and an elliptic curve $F_s/L_s$, for each row, with the following properties. At **every** actual odd $\ell\mid W_s$ there is a place above the chosen $\mathfrak l$ where, after residue extension of degree dividing $24$ over $\mathbf F_\ell$ and a possible totally ramified extension for good reduction, the reduction of $F_s$ is isomorphic to that of $E_0$. Consequently at these places there is a genuine simultaneous comparison with $A_0[M]$ on that residue Frobenius. The global image on $F_s[M']$ is

$$
       \operatorname{GL}_2(\mathbf Z/M'),\qquad
       M'=\prod_{\substack{p\in\mathcal P\\p\ne47}}p^{h_p}.          \tag{3}
$$

For $M'=1$ this assertion is vacuous. One can include a selected $47$ as well in a *single* variant of one of the displayed curves, as described in §4. Each $\ell$ giving irreducibility at a particular $p\ne47$ can be different. The use of one curve $F_s$ for all of them in (3) is justified by an irreducibility computation of its defining equation at 7, not by choosing unrelated algebraic roots and declaring them equal.

## 1. The factorization of a principal ideal and its two coefficient digits

The normalized original denominator is prime to $14M$; at 7 the normalized original curve is potentially good. Thus $C,T$ are odd, prime to 7, coprime to $H_\perp$, and $C$ is prime to all $p\mid M$ (the factors $T,C$ are also coprime). At the two places over 2 of $k$, $V$ has valuation at least $M$. The integer $sTC^M$ has valuation $j=0$ or $1$ according to $s=1,2$. Hence $w_s$ has valuation exactly $j$ at **both** places: its dyadic ideal contribution is the rational factor $(2^j)$. At 7 the first term has positive valuation and the second is a unit. At $p\mid M$, $V$ and $c$ are units, and $w_s\equiv cV\bmod p$. No such place divides the norm. At a true pole $r\mid B$, $V$ is a unit and the norm of $c$ is $a^2+28=1792=2^8\cdot7$, so $r\nmid W_s$.

At any other odd divisor $\ell$ of $W_s$ we have $\ell\nmid V$; otherwise the other term of $w_s$ is a unit. Then $U_s^2\equiv-28V^2\bmod\ell$ gives splitting in $k$. In particular 3 cannot occur, since $-7$ is a nonsquare modulo 3. If both prime ideals above $\ell$ divided $w_s$, one of them would also divide $w_s-\bar w_s=-4\eta V$, which is a unit there. Thus exactly one occurs and its valuation is $e_\ell=v_\ell(W_s)$. At such an odd $\ell$ the auxiliary model has
$\Delta=16\cdot49\,V^4W_s$ and $c_4=16(U_s^2+21V^2)$ a unit there, proving the minimal multiplicative assertion. The two odd supports are disjoint: at a common $\ell$ both $V$ and $TC^M$ are units. Setting $z=TC^M/V$ gives $(a+z)^2=(a+2z)^2=-28$, hence $3z=-2a$ and $\ell\mid a^2+252=2016=2^5\,3^2\,7$, all excluded.

The class number of $k$ is one and its only units are $\pm1$. Unique ideal factorization and the preceding dyadic calculation give an exact identity in $k^\times$,

$$
 R_s:=\frac{w_s}{\bar w_s}=
             \prod_{\ell\mid W_s,\ \ell\ {\rm odd}}u_{\mathfrak l}^{e_\ell}.
                                                                         \tag{4}
$$

At split good $\ell$ the two CM Frobenius roots of $A_0$ generate the two ideals above $\ell$ and differ from the two conjugate chosen generators by a common sign. Thus the projective eigenvalue ratio is $u_{\mathfrak l}^{\pm1}$, and the actual $E_0[M]\simeq A_0[M]$ transfers its orders to $E_0$. This checks the CM normalization for every individual prime in (4).

At $p\mid M$, $R_s\bmod p=c/\bar c\ne1$ since $c-\bar c=-4\eta$ is a unit. If $(c/\bar c)^{24}\not\equiv1\bmod p$, at least one prime in (4) has $u_{\mathfrak l}^{24}\not\equiv1\bmod p$. The only possible odd inert prime $p>37$ failing this last condition is 47. Here is an integer certificate. Multiplying $c$ by $-1/2$ gives $21+\eta$, which has the same anti ratio; complex conjugation only reverses a sign in the coefficient. The absolute value of the coefficient of $\eta$ in $(21+\eta)^{24}$ is

$$
3293848819011479851904815595520
 =2^{23}3^2 5\,7^{12}\,31\,47\,193\,449\,4993 .
$$

The factorization can be checked by the following integer-only program, which also certifies the primalities up to trial division and checks splitting, without testing any original elliptic records.
~~~python
from math import isqrt
a, b = 1, 0
for _ in range(24):
    a, b = 21*a-7*b, a+21*b
factors = {2:23, 3:2, 5:1, 7:12, 31:1, 47:1, 193:1, 449:1, 4993:1}
product = 1
for ell, multiplicity in factors.items():
    assert all(ell % j for j in range(2, isqrt(ell)+1))
    product *= ell**multiplicity
assert abs(b) == product == 3293848819011479851904815595520
assert all(ell % 7 in (1,2,4) for ell in (193,449,4993))
assert 47 % 7 in (3,5,6)
~~~
Indeed for $\ell\ne2,7$ the symbol $(-7/\ell)$ equals $(\ell/7)$, so the other three primes above 37 are split. Since $47\not\equiv1\bmod12$ it is never the initial $p_0$ of this branch.

Now set $t=TC^M/V$. In the unramified quadratic coefficient field over any selected $p$, $v_p(t)=1$ even when several different primes divide $M$, because $T$ is squarefree and $C,V$ are units. Direct division in its integers gives

$$
    \frac{R_2}{R_1}
      =\frac{(1+2t/c)(1+t/\bar c)}
             {(1+2t/\bar c)(1+t/c)}
      \equiv 1+t(1/c-1/\bar c)\not\equiv1\bmod p^2 .
$$

Its $(p+1)$-st power is likewise nontrivial modulo $p^2$. Thus at least one $R_s^{p+1}\not\equiv1\bmod p^2$. Each $u_{\mathfrak l}$ has norm one, so $u_{\mathfrak l}^{p+1}=1\bmod p$. If (2) failed for every prime in that selected product, (4) raised to $p+1$ would be 1 modulo $p^2$, a contradiction. An element $1+pu$ of an unramified quadratic ring, $u$ a unit and $p$ odd, has order $p^{h-1}\bmod p^h$, by the binomial theorem at each successive power. This proves all assertions in part 2, also when the first-digit witness belongs to another prime.

## 2. One field per row, including complete multiplicities at the original contacts

Choose any root $z$ and then any root $x$ of

$$
             z^M=-sT/c,\qquad g(x)=\lambda z,\qquad
             \lambda=H_\parallel/14,\qquad L_s=k(z,x).                \tag{5}
$$

Let $K=k(z)$. At the unique place above 7 of $k$, use the valuation of $\eta$ equal to one. One has $v(c)=1$ since $c=-2(21+\eta)$; $s,T,H_\parallel$ are units there. The first equation yields $v(z)=-1/M$, hence $[K:k]=M$, with a unique totally ramified place over 7. In its normalized valuation $v_K(\lambda z)=-2M-1$ is odd. The constants $j_1=-3375,j_2=16581375$ of $g=(X-j_1)(X-j_2)$ are integral. Since $\lambda z$ is nonintegral there, $v_K(x)<0$ in an extension of this valuation and $2v_K(x)=-(2M+1)$. Therefore the second equation is irreducible of degree two, and at this place again totally ramified. In $L_s$ there is a unique place $w_7$ over 7 of $k$, with

$$
                  [L_s:k]=2M,\qquad v_{w_7}(x)=-(2M+1).
$$

This proves one conjugacy orbit for (5), including the second quadratic root. In particular $x\ne0,1728$ globally. For definiteness let $F_s/L_s$ have the short equation $y^2=X^3-3uX-2u$ with $u=x/(x-1728)$, so $j(F_s)=x$. The negative valuation at $w_7$ also proves it is non-CM.

At an actual odd prime divisor $\ell$ of $W_s$, use the chosen place $\mathfrak l$ of $k$. It has local field $\mathbf Q_\ell$. The numbers $B,H_\parallel,14,T,c$ are units there. The value $z_0=g(J)/\lambda=14H_\perp/C$ is a unit as well since a divisor of $W_s$ cannot divide $V$. Equation (1) gives

$$
          v_{\mathfrak l}(z_0^M+sT/c)=v_\ell(W_s)=e_\ell .
$$

Indeed its numerator after multiplying by $cC^M$ is $c(14H_\perp)^M+sTC^M=w_s$. Since $\ell\nmid M$, Hensel supplies a simple local root of the first equation of (5), with $v_\ell(z-z_0)=e_\ell$. The latter equality also follows by factoring the difference of $M$-th powers, since the other factor reduces to $Mz_0^{M-1}$, a unit. Irreducibility gives a corresponding degree-one prime of $K$ over $\mathfrak l$. At this prime the second equation has the residue root $J\bmod\ell$. In the local quadratic algebra for $L_s/K$, both algebraic roots $x$ are integral because $g$ is monic with integral coefficients and $\lambda z$ is integral there. Their product difference from $J$ is $g(J)-\lambda z$, of valuation exactly $e_\ell$. The norm formula for local ideals therefore gives the exact identity

$$
     e_\ell=\sum_{w} f_w\,v_w(J-x),                                    \tag{6}
$$

where $w$ runs over the places of $L_s$ above the specified prime of $K$, $f_w$ is the local residue degree, and valuations are normalized by uniformizers. The summands are nonnegative, and $f_w=1$ or $2$. For a simple residue root $g'(J)\ne0\bmod\ell$, the quadratic algebra splits at that prime, with exactly one positive summand, of degree one and valuation $e_\ell$. When $g'(J)=0\bmod\ell$, a quadratic residue-degree-two extension is possible even though a nonmaximal polynomial order has a rational residue root; (6) includes it. In particular even in this case there is an actual place of positive contact. If $p\nmid e_\ell$, at least one such $w$ has $p\nmid v_w(J-x)$. Thus **all** the odd multiplicities in (4) occur as contact valuations on one specified global conjugacy orbit per row. In particular (2) forces a true non-$p$-divisible contact on a place over a rational prime having the stated maximal principal-unit Frobenius order.

Here is the precise Galois consequence of positive residue contact at such a $w$. Its residue field is $\mathbf F_{\ell^{f_w}}$, $\ell\ge5,\ \ell\nmid M$. The original $E_0$ is good there. The invariant $x$ of $F_s$ is integral and reduces to $J$, also when that common reduction is 0 or 1728. To arrange good reduction of $F_s$ without enlarging the residue field, take an integral short model at $w$, a local uniformizer $\varpi$, and a totally ramified extension adjoining a twelfth root $t$ of $\varpi$. If the model discriminant valuation was $v$, the integral invariants satisfy $3v_w(c_4)\ge v$ and $2v_w(c_6)\ge v$ by integrality of $x$ and $x-1728$ (including zero valuations of the invariants with the usual infinity convention). Dividing the short model's coordinates by $t^{2v}$ and $t^{3v}$ gives a model with integral short coefficients and discriminant unit. This uses that $2,3$ are units at $w$. The two resulting good elliptic curves over the same residue field have the same invariant. They become isomorphic over its extension of degree 12. For a nonspecial invariant this follows by quadratic twisting; for $0$ and $1728$ use the short models with a single nonzero coefficient, requiring a sixth or fourth root of a residue-field unit. For a finite field of size $Q$ prime to 6, $Q^{12}-1$ is divisible by $6(Q-1)$ and by $4(Q-1)$: use $1+Q+\cdots+Q^{11}$, in blocks of six or four when $Q\equiv1$, or in pairs when $Q\equiv-1$, separately modulo 6 and 4. Thus every required root is present.

After this totally ramified extension and unramified degree 12 the reduction of $F_s$ really is isomorphic to that of $E_0$. A Frobenius element of the resulting local Galois group has on prime-to-$\ell$ torsion the same matrix up to conjugation for these good reductions. The field degree on residue fields over the rational prime is $12 f_w\mid24$; at that element $A_0[M]$ has eigenvalues $\pi_{\mathfrak l}^{12f_w},\bar\pi_{\mathfrak l}^{12f_w}$ up to their common sign (which is killed by the even exponent). The original $E_0[M]\simeq A_0[M]$ justifies this for every selected prime power at once. This uses an actual finite place $w$ of positive valuation in (6) and a genuine Frobenius after good reduction; at a place where $F_s$ has additive reduction no unramified Frobenius on its original full Tate module was assumed.

## 3. The simultaneous full image

For each $p\mid M,\ p\ne47$ and each row separately, take the actual $\ell$ from part 1 with $u_{\mathfrak l}^{24}\ne1\bmod p$, and a positive-contact $w$ from (6). Since $p$ is inert in $k$, the two roots of the actual CM Frobenius at this good residue extension are conjugate under the nonidentity automorphism of $\mathbf F_{p^2}/\mathbf F_p$. As $12 f_w\mid24$, they are different modulo $p$ and thus neither belongs to $\mathbf F_p$. It follows that the actual global $F_s[p]$ has an image element with irreducible characteristic polynomial over $\mathbf F_p$. In particular its image preserves no $\mathbf F_p$-line. This proof may and does choose a different $\ell,w$ for different $p$, but all are places of the same global field (5). There is no claim that the traces at unrelated places are a single witness.

For every $p\mid M$, the pole of $x$ at $w_7$ has order $2M+1$ prime to $p$. The local Tate model after a quadratic twist therefore has **all** the upper unipotents at level $p^{h_p}$: the Tate parameter has valuation $2M+1$; on tame inertia its off-diagonal Kummer entry is this integer times the tame character in $\mathbf Z_p(1)$. The unit part of a local parameter over residue characteristic seven can acquire its prime-to-seven roots over the maximal unramified extension, by Hensel. On all odd primary factors together, tame inertia maps onto their product: the tame quotient contains $\prod_{p\mid M}\mathbf Z_p(1)$ in these coordinates, and a possibly ramified quadratic splitting sign vanishes on its odd-primary part (equivalently square a tame element, an automorphism on these groups). The cyclotomic character at these primes is unramified at $w_7$. In particular for each $P=p^{h_p}\parallel M'$ the full joint image contains the entire one-parameter unipotent group on $F_s[P]$ with **identity** coordinates at all the other primes. The invariant line of this root group is a free direct summand reducing to a nonzero line mod $p$.

By irreducibility over $\mathbf F_p$, a global image element takes that line to a distinct residual line. Its two integral lifts are complementary modulo $P$ by the determinant criterion. Conjugating the group of pure unipotents gives the other root group in a basis of the two lifted lines. Each has the full parameter ring, as the primitive entries are multiplied only by units in this basis change. The elementary upper and lower root groups generate $\mathrm{SL}_2(\mathbf Z/P)$ by row reduction over this local principal ideal ring. They are still trivial on all other primary factors. Taking their products gives the whole special linear subgroup at level $M'$, without a presumption of abstract independence between arbitrary division fields.

The determinant is the cyclotomic character. The extension $k(\mu_M)/k$ is unramified at 7, whereas $L_s/k$ is totally ramified at its single prime over 7. Any subextension of $L_s/k$ remains totally ramified there, with its global degree equal to its ramification degree (use multiplicativity or a tower of completions). Thus $L_s\cap k(\mu_M)=k$. The quadratic $k$ itself is disjoint from $\mathbf Q(\mu_M)$, since $7\nmid M$ and $k/\mathbf Q$ is ramified there. The determinant consequently surjects onto $(\mathbf Z/M')^\times$. This proves (3).

## 4. Including 47 on an explicitly selected row

The following optional construction concerns a selected $47\mid M$; it does not change any conclusion for the two original rows (1). Replace $T$ by $T'=T/47$ and use $s=2^j$ with $0\le j\le22$. In (1) and (5) make this same substitution. The dyadic valuation of the rational summand is $j<M$, while $cV$ has larger valuation at both dyadic primes, so the contribution is the rational ideal $(2^j)$ as before. At 7 the summand is a unit. At any $p\mid M,\ p\ne47$, the previous first-digit computation still holds. At 47 one has $cV+sT'C^M\ne0\bmod47$: $c$ is nonrational modulo this inert prime whereas $sT'C^M/V$ is rational. Consequently neither 47 nor any other selected coefficient prime enters the norm. At all other odd divisors the factorization and original Frobenius comparisons hold unchanged. The irreducibility calculations at 7 remain valid as all these $s,T'$ are units there.

In $\mathbf F_{47^2}$, write $r(t)=(c+t)/(\bar c+t)$ for $t\in\mathbf F_{47}$, and $r(\infty)=1$. This is a bijection $\mathbf P^1(\mathbf F_{47})\to\ker(\mathrm N:\mathbf F_{47^2}^{\times}\to\mathbf F_{47}^{\times})$: finite arguments are distinct by $c\ne\bar c$, take norm one and omit 1. The target is cyclic of order 48. Its subgroup of order 24 thus occupies 24 arguments, one being infinity and another being zero since $(c/\bar c)^{24}=1$. There are at most 22 bad nonzero arguments. But $2$ has order 23 modulo 47 ($2^{23}\equiv1,\ 2\ne1$, and 23 is prime). The 23 arguments $2^j T'C^M/V$ are distinct nonzero residues. Take the least $j$ yielding $r(2^j T'C^M/V)^{24}\ne1$. Formula (4) now forces an actual norm divisor having $u_{\mathfrak l}^{24}\ne1\bmod47$ on that row as well. The same irreducibility and determinant proof gives $F_s[M]$ of full image on this one chosen curve, with the previous factors $p\ne47$ still present. This finite calculation selects a coefficient using an established exceptional prime divisor of one integer; it does not scan original elliptic curves or exceptional primes. The unbounded support of the norms and denominator and the unrestricted size of $M$ are permitted throughout. The conditions do not themselves exclude every sufficiently large $M$.


## 5. Exact original input, extension of scope, and validation

The proof uses the actual normalized comparison $E_0[N]\simeq A_0[N]$, odd $N$, inertness of its prime divisors, good reduction outside seven and the true poles, and the actual rational invariant $J$. The opening residue class $p_0=1\bmod12$ is one already proved way to obtain that input. Every conclusion therefore also applies when the same complete $-7$ input is obtained by [the finite local criterion and complementary original primes](R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md) or [the original rotation on the small division fields](R2119-the-original-rotation-on-the-two-point-and-three-line-fields.md), with no residue restriction on its first original prime. If that first prime is $47$, the basic non-scalar witness and the two-row principal-digit conclusion still hold exactly as stated, and §4 supplies one full-image curve including its entire selected primary factor. The assertion that the original $p_0$ is not $47$ belongs only to the opening $p_0=1\bmod12$ example.

For the original two rows, the prime in (2) lies in the actual residual multiplicative support because its minimal discriminant valuation is $e_\ell$, prime to $p$. No estimate for that support or its size is an input. At a positive contact of the number-field curve, formula (6) uses residue degrees and uniformizer-normalized valuations, so it remains valid for a nonmaximal polynomial order, a repeated residue root, and residue degree two. If the rational contact invariant reduces to zero or $1728$, the displayed totally ramified good-reduction extension and the subsequent residue extension of degree $12$ are performed before the true Frobenius comparison. No unramified Frobenius is assigned to an additive full Tate module.

The single number field in each row is justified before any prime is selected: the ramified place at seven proves the full global degrees $M$ and $2$. Thus witnesses selected for different original primes are all finite places of the same $F_s/L_s$. The full joint special linear subgroup comes from genuinely independent primary coordinates of the one tame inertia group, followed by conjugation inside this same global image; the determinant is computed separately by the actual intersection with the cyclotomic field. The optional $47$ row is used for this full-image conclusion; it does not assert an unchanged finite-flat condition at $47$ for the separate rational two-isogeny auxiliary.

The root read the complete frozen 21,603-character proof (blob `9ac6d8975d1e7dc6954c9628f27d90308d5294d8`). Both independent mathematical reviewers read it in full, including the small-prime, repeated-root, local-extension and simultaneous-image checks. The root and one reviewer independently recomputed the coefficient of $\sqrt{-7}$ in $(21+\sqrt{-7})^{24}$ by exact integer arithmetic and verified the displayed factor product. The coefficient is $3293848819011479851904815595520$ and its listed factors leave exactly $47$ among inert rational primes above $37$.

These are deterministic constraints on both actual norm values and every original primary factor, with complete multiplicities retained. They do not give an upper bound for the moving norm support, the denominator, or $M$. The corresponding unrestricted branches remain in [open.md](../open.md) and [GAPS.md](../GAPS.md).
