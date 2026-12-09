# Wild cubic inertia at three fixes the signs of the original odd-order poles

Let a non-CM elliptic curve over $\mathbf Q$ have invariant $J=m/n$ in lowest terms, $n>0$. At a genuine nonsplit-normalizer coefficient prime $p>37$ let $K$ be its actual quadratic field, and use only exponents $h$ at which the normalizer is attained. Write $P_K$ for the product of the indicated $p^h$ in one field, $N$ for their full product across all fields, and $M=\mathbf Q(\sqrt{-3})$. If there are no such primes put $N=1$. Define
$$
 B=\prod_{q\mid n,\;v_qn\ {\rm odd}}q,\qquad
 T=\prod_{q\ge5,\;v_qm>0,\;v_qm\equiv3\bmod6}q.
$$

**The wild-three formula.** Suppose wild inertia at three acts through a nontrivial order-three group projectively on a prime-to-three Tate module, and at two assume $b=v_2J=0$ or $b>0$, $3\nmid b$. In particular the three-adic hypothesis holds if $v_3J>0$ is not divisible by three. The denominator is prime to six. Then, for each true $K$ and at all its attained levels,
$$
            n\equiv B\equiv (n/3)(\chi_K\chi_M)(T)\pmod{P_K}.       \tag{1}
$$
Here $(n/3)$ is the Legendre symbol and all the primes in $T$ are unramified in both fields. If $T=1$, then $N\mid B-(n/3)$. For every divisor $d\mid B$ one actually has
$$
                           N\mid d-(n/3)\,B/d .                     \tag{2}
$$
A single odd-order pole $q$ must therefore obey $q\equiv(q/3)\bmod N$, even in the presence of arbitrarily many even-order poles. With two odd-order poles $q,r$, $N\mid q-(qr/3)r$. A divisibility of zero carries no upper bound. In particular the integral case of (1) with $T=1$ is tautological, and supplies no new integral-prime exclusion.

**An unconditional pair of poles.** Take any prime $q\ge5$, put $Q=(q^2-1)/2^{v_2(q^2-1)}3^{v_3(q^2-1)}$, and choose $\epsilon=\pm1$. If the two odd-order poles satisfy
$$
                  r\equiv-\epsilon q\bmod Q,\qquad
                  r\equiv \epsilon q\bmod3,                         \tag{3}
$$
then $N=1$ in the wild-three, $T=1$ case. Both signs occur in genuinely nonintegral families. The primes and their depths can be large while passing the separate unsigned Tate tests. A separate variation below tests the two old power-free height windows and can introduce extra poles with small even depths.

## The local calculation

Let $d_K$ be the negative fundamental discriminant and put $U=J/1728$. At an odd ramified $q$ one has $v_q(J-1728)>0$ odd, including the support inclusion at three; $p$ is unramified and inert in its own field. See [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) and [Zywina, Lemma 2.3](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf#page=6). At every ramified $q\ge5$ it follows that $U\in1+q\mathbf Z_q$ is a square. At every unramified $q\ge5$ the Hilbert symbol $(d_K,U)_q$ is $\chi_K(q)^{v_q(J)}$. At every genuine pole the Tate congruence is $q\equiv\chi_K(q)\bmod P_K$, since all factors in this product use the same field. In particular neither two nor three is a pole. With $A=\prod_{q\ge5,\,v_q(m)>0\ {\rm odd}}q$, quadratic reciprocity at all places gives the equality of signs and congruences
$$
 n\equiv B\equiv\chi_K(B)=\operatorname{sgn}(m)(d_K,U)_2(d_K,U)_3
                        \chi_M(A)(\chi_K\chi_M)(T)\pmod{P_K}.       \tag{4}
$$
Indeed a positive contact of order prime to three at $q\ge5$ has a noncentral order-three inertia subgroup for $p\ne q$. Frobenius acts on this subgroup as its $q$-power, so $\chi_K(q)=\chi_M(q)$. For $q=p$ positive, potential supersingularity at $j=0$ gives $p=2\bmod3$ and the same equality by inertness. This simultaneous local calculation is already in the [positive cubic contact note](../notes/2026-12-07-simultaneous-cartan-signs-at-a-positive-cubic-contact.md). The infinite symbol is $\operatorname{sgn}(m)$ because $K$ is imaginary.

At three let $k=\mathbf Q(\sqrt{J-1728})$ be the two-division sign algebra. The wild subgroup of order three forces $d_K$ and $J-1728$ to be the same local squareclass in $\mathbf Q_3$. For clarity, this is the wild-three clause of the same positive cubic contact note. After good reduction the special fibre is supersingular of characteristic three. Modulo the central signs its geometric automorphism group is $S_3$ with a normal $C_3$. Its action on the nonzero geometric two-torsion gives the same three-cycle subgroup. For example on $y^2=x^3-x$ the translations of $x$ by one permute its three two-torsion roots transitively, and the automorphism sending $x$ to $-x$ gives a transposition. Conjugation on that order-three subgroup by the whole local decomposition group is therefore the character $\chi_k$. On the projective $p$-representation, the very same inertia subgroup remains faithful; it is inside the rotation subgroup and its conjugation character is $\chi_K$. This proves the equality on the full local group, including ramified characters. If $v_3J>0$ and $3\nmid v_3J$, then $3\nmid v_3\Delta_{\min}$, and any good-reduction ramification degree $e$ satisfies $12\mid e v_3\Delta_{\min}$. Thus the inertia needed for good reduction has order divisible by three. Its wild three-part survives projectively on the coefficient representation, as above.

Since $J-1728=-1728(1-U)$ and $(1-U,U)_3=1$, the ternary factor becomes
$$
 (d_K,U)_3=(J-1728,U)_3=(-3,U)_3
              =\left(\frac{m_0}{3}\right)\left(\frac n3\right),
 \qquad m_0=m/3^{v_3m}.                                             \tag{5}
$$
Indeed $3$ is the norm of $\sqrt{-3}$, and at three the character of $M$ on a unit is its residue symbol; $1728=3^3\cdot64$ has unit factor $1\bmod3$. This step fixes the sign even when $K$ ramifies at three. By the actual dyadic table [R2102](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md), two splits for $b=0$ and is unramified inert for $3\nmid b$. Hence $(d_K,U)_2=(-1)^b$ on both rows, since $v_2 U=b-6$. More generally this last symbol equality itself suffices for (1) at the given field. Finally,
$$
  \operatorname{sgn}(m)\chi_M(A)=(-1)^b(m_0/3),
$$
as the removed positive factors outside six are squares. Substitution gives (1). Every pole squares to one modulo the full $N$ by the true Tate criterion, regardless of its individual signs at different fields, giving (2). With the congruences (3), $(n/3)=(qr/3)=\epsilon$, since $n/(qr)$ is a square. The field-independent $N$ is coprime to six and divides $q^2-1$, so $N\mid Q$. Now $q-\epsilon r\equiv2q\bmod Q$ is prime to $Q$, proving $N=1$.

If $T\ne1$ and the baseline in (1) fails in one field, at least one $q\mid T$ has $\chi_K(q)\ne\chi_M(q)$. For $q=1\bmod3$ the actual good-extension trace is nonzero and divisible by $P_K$, giving $q\ge P_K^2/4$. For $q=2\bmod3$ the prime splits in $K$ and the good trace is zero. Here the full-level principal-ideal identity [R2118 (2)](R2118-full-depth-inertia-and-principal-ideals.md) implies $P_K\mid\alpha^{12}-\bar\alpha^{12}$ for $(\alpha)=\mathfrak q^{h_q}$ with $h_q$ the ordinary order. Indeed a totally ramified good extension with residue field $\mathbf F_q$ is obtained by scaling a minimal short equation over $\mathbf Q_q(q^{1/12})$. Its degree-one good Frobenius has eigenvalue ratio $-1$ in the split-$K$ case, so the two unramified twelfth powers agree there. In neither mismatch case is $q$ an own prime, by ordinary reduction in the first case and split $K$ in the second. Arbitrarily many triple contacts with variable class orders are not bounded by this argument.

## The CRT construction and what it verifies

Fix any product $L$ of any prescribed powers of primes $>37$ and take $m=\pm3^e s^6$, $e=1$ or $2$, with $s$ prime to $6\cdot13$. We can in particular take $s=1$. Choose $q\equiv1\bmod L$, $q\equiv2\bmod13$ prime to $6s$ and larger than $13$. Dirichlet gives arbitrarily large choices. Then $L\mid Q$ and $13\nmid Q$. Independently impose (3) on $r$, choose it odd and prime to $qs$, and, if desired, impose
$$
                  1728(qr)^L\equiv m+13\pmod{169}.                \tag{7}
$$
This final unit congruence exists because $(L,156)=1$, so raising to $L$ is a bijection on $(\mathbf Z/169)^\times$. All the conditions in (3) and (7), including the independently assigned residue modulo three, are compatible. Dirichlet again gives infinitely many such $r$. Put $n_0=(qr)^L$. The rational invariant $m/n_0$ is genuinely nonintegral, hence non-CM; it has $v_2J=0$, $v_3J=e$, and $T=1$. It therefore satisfies the new exclusion at **all** primes $>37$. At its complete set of poles, namely $q,r$, the depth is $L$, and the residues are respectively $1,-\epsilon\bmod L$. Thus the separate unsigned Tate tests at all its poles allow every single factor selected in $L$. When $\epsilon=+1$ the two residues have opposite sign even though the product sign is forced positive; when $\epsilon=-1$ both residues are positive even though the product sign is forced negative.

These curves are outside the $3\nmid mn$ hypothesis of [R2053](R2053-a-signed-numerator-product-for-every-original-cartan-field.md). They have $v_{13}(m-1728n_0)=1$, so $(13/7)=-1$ rules out the hypothesis of the old negative-seven norm check, and $13\equiv1\bmod4$ rules out the displayed R2051 full-surjectivity family. No prior positive-contact-mass lower bound is assumed to fail on these examples. The old positive-contact argument can already give an unspecified absolute upper bound on a family lying in its height windows. The content here is the direct exclusion of every $p>37$ via the actual ternary character and the correlation between the two poles. No simultaneous global exceptional representation is asserted.

A separate variation distinguishes the *height hypotheses* without claiming that every earlier local necessary test is passed. Fix the preceding data, put $s_0=1728n_0-m>0$, and let $z_0=(qr)^{(L-1)/2}$. The equation
$$
                     1728qr z^2-s_0 w^2=m                         \tag{8}
$$
has the solution $(z_0,1)$ and infinitely many more with $z,w$ in any fixed congruence neighbourhood of this solution. Indeed, put $D=1728qr s_0$ and $x=1728qr z$; the norm of $x+w\sqrt D$ is $1728qr m$. The positive integer $D$ is nonsquare since $q$ divides it exactly once. Multiply the initial solution by successive positive powers of a Pell unit of norm one chosen congruent to one modulo a sufficiently large integer in $\mathbf Z[\sqrt D]$. A power with this congruence exists by finiteness of the invertible residue group. We can preserve $z\bmod 6|m|13q^{(L+1)/2}r^{(L+1)/2}$ and $w\equiv1\bmod13$ by further including $1728qr$ in the modulus for $x$. Then $n=qr z^2$ is prime to $6m$, its only odd-order poles are $q,r$, both of exact depth $L$, and $m-1728n=-s_0w^2$. As $n$ grows, the cube-free remainder of $m$ and squarefree remainder of $m-1728n$ both stay fixed. Thus both stated positive-proportion height tests (4) of the [power-free positive-contact theorem](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md) eventually fail for each fixed positive threshold. Additional primes in $z$ can have even depths that fail an unsigned Tate test. The initial two-pole examples verify the depth tests at every pole; this Pell variation verifies failure of the two height windows. We make no claim that the latter passes all earlier tests or yields previously unbounded exceptional primes.

## A variable-form certificate inside the ordinary sign method

A related construction takes a different shape. Let $v_2J=0$, put $S=m-1728n$, and let $H$ be any positive odd squarefree integer prime to $S$. Suppose
$$
         (-2H/r)=1\quad\text{for every odd }r\text{ with }v_r(S)
                   \text{ positive and odd}.                       \tag{9}
$$
It suffices, for example, that $|S|w^2=2u^2+Hv^2$, or that $|J-1728|w^2=2u^2+Hv^2$, with rational $u,v,w$, $w\ne0$. An odd valuation at such $r\nmid2H$ requires equal valuations of $u,v$ and cancellation after removing their common power of $r$, giving (9). For $|J-1728|$ this is used only at positive $1728$ contacts, where its valuation equals $v_r(S)$.

Every actual $K=\mathbf Q(\sqrt{-D})$ splits at two, so $D\equiv7\bmod8$ and $d_K=-D$. Its ramified primes have $(-2H/r)=1$. In the Hilbert product $(-2H,d_K)_v$ all these primes and the split place two contribute $+1$, the infinite place contributes $-1$, and the remaining possible factors are $\chi_K(\ell)$ at $\ell\mid H$. Thus
$$
                            \prod_{\ell\mid H}\chi_K(\ell)=-1.      \tag{10}
$$
If all $\ell\mid H$ are true poles or ordinary places after good reduction of residue degree one, set $c_\ell=\ell+1$ at a pole and $c_\ell=|a_\ell|$ for the trace of that good model in the ordinary case. Each $P_K$ divides at least one $c_\ell$ and $N\mid\operatorname{lcm}_{\ell\mid H}c_\ell$. An own coefficient is never one of the poles or potentially ordinary places. For $H=1$ the argument is exactly the old dyadic obstruction that $(-2/D)=-1$ when $D\equiv7\bmod8$.

In particular take any odd squarefree $H$ prime to six, either sign $\sigma$, and
$$
                         J=1728+\sigma(2u^2+Hv^2) .                \tag{11}
$$
Take $u,v$ integral at two with $v$ odd, and let $u$ be a unit and $v$ integral at $H$. Then $J$ is a dyadic unit and $\ell\nmid S$ at every $\ell\mid H$. At such a place the residual invariant is $1728+\sigma2u^2\ne1728$. One can choose unit residues of $u$ giving ordinary reduction simultaneously at all $\ell\mid H$. For $\ell\ge7$, the $(\ell-1)/2$ distinct values exceed the supersingular count $(\ell-1)/12+2$, by the Legendre Hasse polynomial and the six-element generic fibres. At five the sole supersingular invariant is zero, which can be avoided. At seven every unit works, since the Hasse coefficient of a short equation with $j\ne1728$ is $[x^6](x^3+ax+b)^3=3b\ne0$. A totally ramified extension with unchanged residue degree gives a good model as above. Hence $H=7$ excludes every $p>37$ on **both signs** of (11) for all the prescribed $u,v$, with no condition at three.

For an explicit comparison with the previous families, fix $s_0=39=2\cdot4^2+7$. Set $m=1728-s_0=1689$ and use the norm equation
$$
                         576z^2-13w^2=563 .
$$
Starting at $(z,w)=(1,1)$, powers of a positive norm-one unit in $\mathbf Z[\sqrt{13}]$ applied to $24+\sqrt{13}$ give infinitely many solutions, with $z,w\equiv1\bmod 6\cdot7\cdot13\cdot563$ as before. Then $J=m/z^2=1728-39(w/z)^2$ is a literal instance of (11) with $u=4w/z,\ v=w/z$. It is nonintegral for large $z$, $v_3J=1$, and $v_{13}(m-1728z^2)=1$. R2053's $3$-unit, the earlier seven-norm condition and the R2051 squareclass family all fail. The two positive-contact height windows also eventually fail because the two relevant power-free remainders are fixed. As for (8), the extra denominator primes in a Pell sequence need not pass the unsigned Tate test. The sign certificate gives an explicit instance of the existing ordinary-place binary sign method; it does not prove that such curves had unbounded exceptional primes before this criterion.

No fixed finite set of the positive $H$ in (9) automatically works for all rational $J$: choose $r\equiv-1\bmod 8\prod_{\ell\mid\prod H}\ell$ prime, then $(-2H/r)=-1$ for every listed $H$. Requiring $v_r(J-1728)=1$ is compatible with congruences at disjoint places and violates (9) for every member. The [earlier seven-place note](../notes/2026-12-07-the-negative-seven-norm-in-the-original-contact-numerator.md) already gives the limitation of fixed ordinary probe sets, including a candidate quadratic field and first-layer local tests. This does not construct exceptional curves. The old R2053 formula, its signed cube-free integral examples, its unit-at-three disagreement cost, and its direct full-level Tate consequences are cited as prior inputs and are not counted here. The new ternary calculation concerns actual wild cubic inertia at three, with an exact nonintegral pair-of-poles exclusion and the stated residual triple-contact alternative.


## Dyadic evaluation on the full original table

Keep the wild-three hypothesis and the notations $d_K,U,J=m/n,B,T$ of the preceding theorem. In particular $n$ is prime to six. Set $b=v_2J\ge0$. If $b=6$, define $u$ by $\sqrt[3]{J}=4u$ in $\mathbf Q_2$. An odd two-adic unit has a unique cube root. At every actual $K$ and all its attained levels the identity on the full dyadic table is
$$
 B\equiv n\equiv (n/3)\,\eta_K\,(\chi_K\chi_M)(T)\pmod {P_K},
 \qquad \eta_K=(-1)^b(d_K,U)_2.                            \tag{12}
$$
All rows of [R2102, complete proof, first table and (1)](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) have $\eta_K=1$, with exactly the following prescribed corrections.

* If $b=6$, $u\equiv5\bmod8$ and $K_2$ is ramified, then $\eta_K=-1$. On the unramified row with the same $J$, $\eta_K=1$.
* If $b\ge15$ is odd and divisible by three, $K_2$ is unramified and $\eta_K=-\chi_K(2)=(\chi_K\chi_M)(2)$. Thus one may include two in the product $T$ on this row.

Here $K_2$ denotes the local quadratic algebra and split is an allowed unramified outcome in general. Formula (12) follows from (4), (5) and the signed unit identity $\operatorname{sgn}(m)\chi_M(A)=(-1)^b(m_0/3)$, which requires no restriction on $b$. The calculations below use the actual $2$-adic squareclass $[d_K]_2$. In particular we always use $U=J/1728$, with its given sign; changing $U$ to $-U$ would affect some ramified rows.

Write $\epsilon(w)=(w-1)/2$ and $\omega(w)=(w^2-1)/8$ modulo two for odd units $w\in\mathbf Z_2^\times$. The dyadic Hilbert sign for $2^a w,2^h v$ has exponent
$$
       \epsilon(w)\epsilon(v)+a\omega(v)+h\omega(w) \pmod2.          \tag{13}
$$
At $b=0$ the quadratic algebra splits. At $3\nmid b$ it is inert. Thus on both rows $(d_K,U)_2=(-1)^b$, since $v_2U=b-6$. These include all the permitted positive rows prime to three; the excluded values of $b$ in R2102 acquire no existence assertion.

At $b=3$ or $9$ write $s=\sqrt[3]{J}=2u$ or $8u$, respectively. In both cases $U=(s/12)^3$ has squareclass $6u$ with $u$ odd. The quaternion-inertia formula of R2102 gives $[d_K]_2=[-3(s^2+12s+144)]_2$. After removal of a square, this is the class of the odd unit
$$
 -3(u^2+6u+36) \quad(b=3),\qquad
 -3(4u^2+6u+9) \quad(b=9).
$$
Both are $-3(5+6u)\bmod8$. If $u\equiv1\bmod4$ the result is $7\bmod8$. The second argument $6u$ has valuation one and unit part $3u\equiv3\bmod4$; (13) gives $(-1)^{1+0}=-1$. If $u\equiv3\bmod4$, the first unit is $3\bmod8$ and the second unit part $3u$ is $1\bmod4$; (13) now gives $(-1)^{0+1}=-1$. Both equal $(-1)^b$.

At $b=6$ write $s=4u$ as above, so $[U]_2=[3u]_2$. If $u\equiv1\bmod8$ the algebra splits. If $u\equiv3,7\bmod8$, the quaternion formula gives the odd representative $-3(u^2+3u+9)$ for $d_K$. Since $3u\equiv1\bmod4$, the symbol of these two units is $+1$. Finally if $u\equiv5\bmod8$, then $3u\equiv7\bmod8$. The unramified field has trivial symbol on the unit $U$. In the ramified alternatives R2102 gives $[d_K]_2=-2$ or $-10$. In either case its valuation is one, its unit part is $3\bmod4$, and $\epsilon(7)=1,\ \omega(7)=0$; hence the symbol is $-1$. This proves the first correction, independently of the choice between the two ramified local fields.

At $b=12$ the quadratic algebra splits. At $b\ge15$ divisible by three it is unramified, so $(d_K,U)_2=\chi_K(2)^{b-6}$. This equals $+1$ for even $b$ and $\chi_K(2)$ for odd $b$, giving the second correction. R2102 lists no other possible rows.

**An exact exclusion of two local classes.** Suppose in addition that $b=6$, $u\equiv5\bmod8$, $n$ is a square, and $T=1$. In (12), both $B$ and $(n/3)$ equal one. Since $P_K$ is odd and exceeds $2$, the equality of residues forces the integer sign $\eta_K=+1$. The ramified alternatives at two are impossible for every actual $K$, so the surviving local algebra is unramified inert, of squareclass $5$. In particular no $p\equiv5\bmod8$ survives by the same R2102 table. More generally the argument applies to any field for which $(\chi_K\chi_M)(T)=1$, without a condition on the number or size of primes in $T$.

For $J>1728$, the original dyadic table alone had left the local class $-[J-1728]_2$ outside its fourth-power estimate. The positive-contact supplement already incorporated in R2102 proves that estimate for all indicated attained levels when there is wild cubic inertia at three, for arbitrary denominators. It treats both ramified classes without showing them impossible. Under the extra hypotheses above, (12) gives the stronger exact conclusion that neither ramified class can occur; the entire surviving product belongs to the old inert local class. The simultaneous bound $N^2\ll_\delta|\operatorname{disc}k|^{1/2+\delta}$, when $k=\mathbf Q(\sqrt{J-1728})\ne\mathbf Q,\mathbf Q(i)$, is therefore already covered by the latest R2102 and supplies no additional range here. As rational parameters, $J=64\cdot21s^6/n$ with $(s,42)=1$, $n$ a square coprime to $42s$ and $J>1728$ exhibit the hypotheses of the exact exclusion; no existence of an exceptional representation is claimed.
