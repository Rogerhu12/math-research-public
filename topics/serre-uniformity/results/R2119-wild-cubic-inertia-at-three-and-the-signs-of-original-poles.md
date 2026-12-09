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


## A single cubic residue test for every numerator contact that could change the pole sign

Use the wild-three hypotheses of the original pole-sign theorem. In particular every actual coefficient prime $p>37$ is $2\bmod3$, since the order-three inertia must lie in the cyclic projective rotation group of order $p+1$. The variable $a$ below is any attained exponent of $p$. No second exceptional prime, bound on the numerator, or specified Cartan field is needed.

Put $M=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and $h=(p+1)/3$. For a rational number $g$ with $3\mid v_qg$, its cubic residue at $q\equiv1\bmod3$ means the cubic residue of $gq^{-v_qg}$, as a unit. It does not depend on the representative of $[g]\in\mathbf Q^\times/\mathbf Q^{\times3}$. Define the common rational cubeclass
$$
                            C_{p,J}=[pJ^h].                         \tag{15}
$$
Let $T$ be as in (1). If $q\mid T$ is an actual disagreement at $p$, namely $\chi_K(q)\ne\chi_M(q)$ for the original Cartan field, then $q\ne p$ and
$$
 \left(\frac{-q}{p}\right)=-1,\qquad
 q\equiv1\bmod3\ \Longrightarrow\
             C_{p,J}\text{ is a cubic residue at }q.                \tag{16}
$$
In particular the latter is the test on $p$, $pJ^2$, or $pJ$ according as $p$ is $8$, $5$, or $2$ modulo nine. When there are arbitrarily many contacts, a single rational number still specifies the cubic character at all of them. This tests the original numerator contacts, as distinct from the residue labels at poles in the simultaneous fixed CM comparison.

There is also an exact trace before taking (15). At $q=1\bmod3$, choose a place $\mathfrak q$ of $M$ over $q$ and let $\pi$ generate $\mathfrak q$ with $\pi=1\bmod3\mathcal O_M$. Since $\mathcal O_M$ has class number one and its six units map bijectively to the units modulo $3\mathcal O_M$, this specifies $\pi$. Set $\eta=(J/\mathfrak q)_3\in\mu_3$ with the unit convention above. An actual disagreement at the attained level implies
$$
                     p^a\mid A_q(J),\qquad
      A_q(J)=\eta\pi+\bar\eta\bar\pi\in\mathbf Z\setminus\{0\}.      \tag{17}
$$
Conjugating the chosen prime conjugates both entries and leaves $A_q(J)$ fixed.

**Proof.** At $q=p$ positive reduction requires $p=2\bmod3$ and $p$ is inert in its own quotient, so its signs agree. At $q\ne p$ in $T$ there is a good quadratic twist over $\mathbf Q_q$. One can see this by writing a short equation $y^2=x^3+c x+b$. Since $v_qJ>0$, one has $3v_qc>2v_qb$ and $v_qJ=3v_qc-2v_qb$. Thus $3\mid v_qb$, and multiplication of $b$ by a cube and $c$ by the corresponding square gives $v_q b'=0$, $v_q c'>0$. This is a quadratic twist and scaling if necessary. Its reduction is $y^2=x^3+b'$. Quadratic twisting leaves the projective representations and the property of trace divisibility unchanged.

At $q=2\bmod3$ the reduction has integer trace zero because cubing permutes the residue field. A disagreement means split in $K$, so its degree-one Frobenius is inside the nonsplit Cartan. It squares to $-qI$ on $E[p]$ by Cayley–Hamilton. A trace-zero element of $\mathbf F_{p^2}^\times$ acting by multiplication has nonsquare square in $\mathbf F_p^\times$: it is not rational, whereas the two square roots of a rational square are rational. This gives the first part of (16) here.

At $q=1\bmod3$ use $A:y^2=x^3-432$ over $M$ with CM by $\mathcal O_M$, with the embedding of $\mathcal O_M$ given by its action on the tangent. The reduction is ordinary. Frobenius commutes with the CM action, hence is an Eisenstein integer $\alpha$ with norm $q$. Its tangent map is zero in characteristic $q$, so $\alpha$ lies in $\mathfrak q$ for this embedding. All of $A[3]$ is rational over $M$: its affine coordinates have $x=0$ or $x=12\omega^i$, and $y=\pm12\sqrt{-3}$ or $\pm36$, respectively. Their good reductions are distinct for $q\ge5$. It follows that $\alpha=1\bmod3\mathcal O_M$ and $\alpha=\pi$. This fixes the unit in the Frobenius element.

Write $w^6=b'/(-432)$ in $\overline{\mathbf F}_q^\times$ and let $\lambda=w^{q-1}\in\mu_6$. The map $(x,y)\mapsto(w^2x,w^3y)$ carries $A$ to our good reduction. Transporting arithmetic Frobenius through this map gives the Frobenius $\lambda^{-1}\pi$. Indeed the residual coordinate scaling by $(\lambda^2,\lambda^3)$ has tangent multiplier $\lambda^{-1}$; this fixes the direction of the CM twist. Its square character is
$$
              \lambda^2=(b'/(-432)\,/\,\mathfrak q)_3
                         =(c_6(E)/\mathfrak q)_3
                         =(J/\mathfrak q)_3=\eta .
$$
For the middle equality $b=-c_6(E)/864$ and $864\cdot432=72^3$. The good twist changes $b$ by a rational local cube. For the last equality use the rational model with $c_6=-J/(J-1728)$, as in R2053 (2). Every rational model with the same non-CM invariant changes $c_6$ only by a cube. At the positive contact $1-J/1728$ is a $q$-adic cube by Hensel, and $1728=12^3$. Thus the unit classes of $c_6$ and $J$ agree. Since $\lambda^{-1}=\pm\eta$, the trace is $\pm A_q(J)$, which is nonzero by ordinarity.

If the two characters disagree at $q=1\bmod3$, the actual Frobenius is outside the nonsplit Cartan. Its trace is zero modulo $p^a$; this proves (17). On the other hand $\lambda^{-1}\pi$ belongs to the coefficient algebra $\mathcal O_M/p=\mathbf F_{p^2}$ and its action has trace zero modulo $p$. It is a unit of norm $q$, hence its square is $-q$ and the same nonsquareness argument proves the first part of (16). Its trace condition can also be written
$$
                          \pi/\bar\pi=-\eta\bmod p .
$$
The exponent $h$ is even, and $\bar\pi=\pi^p\bmod p$. Raising to $h$ gives
$$
              (\pi/p)_3^{-1}
                 =(\pi/\bar\pi)^h=\eta^h .
$$
This is an equality in $\mu_3$, since reduction at $p\ne3$ is injective there. Cubic reciprocity for the coprime primary Eisenstein primes $\pi,-p$, and the fact that $-1$ is a cube, give $(\pi/p)_3=(p/\mathfrak q)_3$. This proves (15)–(16). The convention for primary elements and the full equality of cubic characters are recorded in [D. A. Cox, *Primes of the form $x^2+ny^2$*, Theorem 4.12, printed p. 79](https://www.math.utoronto.ca/~ila/Cox-Primes_of_the_form_x2%2Bny2.pdf#page=91).

**Use at all actual poles.** For a candidate $p^a$ retain from $T$ only the places $q\ne p$ with $(-q/p)=-1$ and, at the split primes of $M$, with $p^a\mid A_q(J)$. Alternatively use the weaker necessary cubic test in (16) in place of (17). If none remain, (12) holds there with the product over $T$ replaced by one. Thus whenever the true poles force $B$ to have the opposite sign to $(n/3)\eta_K\bmod p^a$, one retained place is compulsory. On the dyadic rows where $\eta_K=1$ this is a certificate involving only $J,p^a$; it requires no identification of $K$. At a single odd-order pole $r$ it suffices that $r\not\equiv(r/3)\bmod p^a$. On those same rows, for any number of poles one can test $d-(n/3)B/d\bmod p^a$ for any $d\mid B$. The exponent $a$ in these statements is either a candidate to be excluded or an already attained exponent, never inferred from the other endpoints.

**An unrestricted ordinary numerator and a single pole.** Fix $p>37$, $p=2\bmod3$. Let $m$ be any odd signed numerator with $v_3m>0$ prime to three and $p\nmid m$. At the primes $q\mid T$ with $q=2\bmod3$ assume $(-q/p)=+1$. The primes in $T$ that split in $M$ are wholly unrestricted, including their sizes, number, and prescribed values. Let $a\ge1$. There are infinitely many primes $r$ for which $J=m/r^{p^a}$ has all coefficient primes above $37$ surjective, while its complete set of poles satisfies the separate unsigned Tate divisibility and residue tests for $p^a$. Choose $r\equiv1\bmod p^a$, $r\equiv2\bmod3$ and $r\nmid 6m$. The baseline at its single pole demands a disagreement at the first layer, since $(r/3)=-1$. At each split prime $q\mid T$ the unit of $J$ has cubic character
$$
              \eta=(m/q^{v_qm}\,/\,\mathfrak q)_3
                         (r/\mathfrak q)_3^{-p^a}.
$$
As the unit residue of $r\bmod q$ varies, this takes all three values. For at most one of them can $\pi/\bar\pi=-\eta\bmod p$, since $q\ne p$ and $\mu_3$ injects. Choose any other value at each such $q$. These conditions have pairwise coprime moduli away from $3p$, so CRT and Dirichlet give the asserted $r$. Then every possible triple-contact disagreement is eliminated already modulo $p$. The pole depth $p^a$ excludes every possible coefficient prime different from $p$ by the genuine Tate valuation condition. All parameters are nonintegral and hence non-CM, without a claimed global exceptional example.

For a version using just the cubic readout, one may make the same choices using $(pJ^h/\mathfrak q)_3\ne1$ when $p=2,5\bmod9$; the variation exponent $-p^ah$ is then prime to three. When $p=8\bmod9$, the cubic-only criterion instead needs $p$ noncubic at each selected split contact. There are arbitrarily many such primes of arbitrary size, even after requiring $(-q/p)=-1$: $M(\sqrt[3]p)$ has group $S_3$, with unique quadratic subfield $M$, and is disjoint from $\mathbf Q(\sqrt{p^*})$, $p^*=(-1)^{(p-1)/2}p$. Specify a three-cycle on the first extension and the sign $-(-1/p)$ on the second. Chebotarev realizes both. For every fixed $m$ the finitely many $q=2\bmod3$ restrictions on $p$ in the single-pole construction can also be met by infinitely many $p$: the quadratic fields $\mathbf Q(\sqrt{-q})$ for distinct such $q\ge5$ and $M$ have independent squareclasses, so choose splitting in the former fields and inertness in $M$. The independent requirement $(-7/p)=-1$ from the dyadic unit test can be included since $7=1\bmod3$. These constructions verify the exact exclusion for the parameters given. They do not show that every wild-three original curve meets the residue criteria, or that earlier height windows fail on all these constructed curves.


## The same cubic test at split coefficient primes and a first-layer pole certificate

Let $p>37$ be any genuine nonsplit-normalizer prime, with any quadratic quotient $K$, for any non-CM $E/\mathbf Q$ of invariant $J=m/n$. There is no wild-three assumption in the following local test. Write $\chi=\chi_M(p)=(-3/p)$, $h=(p-\chi)/3$, and
$$
                             C_{p,J}=[pJ^{-\chi h}]
                   \in\mathbf Q^\times/\mathbf Q^{\times3}.         \tag{18}
$$
Let $q\ge5$ be a positive numerator contact with $3\mid v_qJ$. For $q=1\bmod3$ use the same primary $\pi$, symbol $\eta=(J/\mathfrak q)_3$, and integer $A_q(J)=\eta\pi+\bar\eta\bar\pi$ as in (17). If the true signs disagree, then $q\ne p$ and
$$
\begin{array}{c|c}
 q\bmod3 & \text{necessary conditions for }\chi_K(q)\ne\chi_M(q)\\ \hline
 1 & (-q/p)=\chi,\quad (C_{p,J}/\mathfrak q)_3=1,\quad
                   p^a\mid A_q(J)\text{ at each attained exponent }a\\
 2 & (-q/p)=-1 .
\end{array}                                                         \tag{19}
$$
Again $A_q(J)$ is a nonzero integer independent of $p,K$. According as $p\equiv\pm1,\pm2,\pm4\bmod9$, the single cubeclass tested at every ordinary contact is respectively $p$, $pJ$, $pJ^2$. When $q=p$ and $v_pJ>0$ the special fibre with invariant zero must be supersingular, so $p=2\bmod3$ and the true signs already agree.

The good quadratic twist, its $j=0$ reduction and its exact ordinary trace $\pm A_q(J)$ are independent of the splitting of $p$ in $M$. The $q=2\bmod3$ argument uses the *original* nonsplit Cartan and retains exactly the same necessary condition. For $q=1\bmod3$ in disagreement, exterior trace zero on $E[p^a]$ gives $p^a\mid A_q(J)$. Equivalently $\pi/\bar\pi=-\eta\bmod p\mathcal O_M$, since $\eta^3=1$. If $p$ is inert in $M$, the preceding proof gives (19). If $p$ splits in $M$, the two eigenvalues of the good Frobenius are nonzero elements $b,-b$ of $\mathbf F_p$ when its trace vanishes there; thus $-q=b^2$ and $(-q/p)=+1$.

In this second case choose $\mathfrak p\mid p$ in $M$. Its generator $\varpi=1\bmod3\mathcal O_M$ and the conjugate generator of the other place satisfy $\varpi\bar\varpi=p$, with no residual unit factor. Raising $\pi/\bar\pi=-\eta\bmod\mathfrak p$ to the even exponent $h=(p-1)/3$ and using the definition of cubic symbols gives
$$
  \eta^h=(\pi/\mathfrak p)_3 /(\bar\pi/\mathfrak p)_3
         =(\pi/\mathfrak p)_3(\pi/\bar{\mathfrak p})_3
         =(\varpi/\mathfrak q)_3(\bar\varpi/\mathfrak q)_3
         =(p/\mathfrak q)_3 .
$$
For the second equality, conjugation takes $(\pi/\bar{\mathfrak p})_3$ to $(\bar\pi/\mathfrak p)_3$ and acts by inversion on $\mu_3$. Both applications of cubic reciprocity use primary elements of different norms $q,p$; neither involves the supplementary law for a unit. This proves (18) and (19) at every ordinary contact.

**On the original signed-numerator branch.** Suppose $3\nmid mn$, and $b=v_2J$ equals zero or is positive and prime to three, as in [R2053](R2053-a-signed-numerator-product-for-every-original-cartan-field.md). Take $B,T$ from (1) and set $\epsilon=\chi_M(m)$. The previously proved sign identity, together with its full-level Tate input, says
$$
                    B\equiv \epsilon\,(\chi_K\chi_M)(T)\bmod P_K.
$$
If $d-(\epsilon B/d)\not\equiv0\bmod p^a$ for any divisor $d\mid B$, at least one $q\mid T$ must pass (19) for this same coefficient. This is a finite test on the actual $J,p^a$ for any number and sizes of numerator contacts. For $p=1\bmod3$ the signed original numerator is a cube. If $n=t^p$ is its actual denominator, (18) then becomes $[pt^h]$: $J=m/t^p$ and $p=1\bmod3$. Only the original pole-depth divisibility is used to take this integer $p$th root. No cube condition on the denominator is needed.

An integer retaining all ordinary trace tests at once is useful when the coefficient is not specified in advance. Put
$$
 g=\gcd_{d\mid B}|d-\epsilon B/d|,\qquad
 V=\operatorname{lcm}\!\left(g,\ \{\,|A_q(J)|:q\mid T,\ q=1\bmod3\,\}\right).
$$
When $g=0$ use $\operatorname{lcm}(0,x)=0$. Take the product of the indicated actual $p^a$ at primes $p$ for which $(-q/p)=+1$ at every $q\mid T$ with $q=2\bmod3,\ q\ne p$. This product divides $V$. Indeed if a given level fails the baseline, a genuine disagreement is required; it cannot be at $p$ or at a supersingular contact and its ordinary $A_q(J)$ is divisible by the full $p^a$. If the baseline is correct all its divisor congruences hold, so $p^a\mid g$. Distinct primes may have different actual quotient fields or different witnesses. If all members of $T$ are split in $M$, the product tested here comprises all attained levels, without a size restriction on $T$.

**One nonintegral pole with arbitrary ordinary numerator contacts.** Fix any $p>37$ with $p=1\bmod3$, any $a\ge1$, and any signed integer cube $m=c^3$ prime to $6p$. Suppose $(-q/p)=+1$ for each $q=2\bmod3$ of triple-odd valuation in $m$. All $q=1\bmod3$ in $m$ are unrestricted. There are infinitely many primes $r$ such that every non-CM curve of invariant
$$
                              J=m/r^{\,p^a}
$$
is surjective at every coefficient prime $>37$. Its complete set of true poles satisfies the individual unsigned depth and residue tests even for the level $p^a$.

In fact first choose $r\equiv-\epsilon\bmod p^a$, with $\epsilon=\chi_M(m)$. At each $q=1\bmod3$ in $T$ the local cubic symbol of $J$ is $(r/\mathfrak q)_3^{-p^a}$ because $m$ is a cube. Its three values are all available as $r$ varies over nonzero residues modulo $q$. At most one of them gives $\pi/\bar\pi=-\eta\bmod p\mathcal O_M$: the three roots of unity are already distinct modulo either prime over $p$. Choose any other residue at every such $q$. These moduli are pairwise coprime and different from $p$, so the Chinese remainder theorem and Dirichlet's theorem give infinitely many $r\nmid6m$. The unsigned tests at the only pole hold, and its depth rules out all coefficients other than $p$. A hypothetical actual $p$ must disagree at some numerator contact because $r\equiv-\epsilon\bmod p$. The supersingular contacts fail their quadratic test and all ordinary contacts fail their exact trace test. This proves the claimed full surjectivity. Neither ordinarity at a fixed bounded place nor a nonintegral reference curve is assumed. If the cube-only test is desired in place of the exact trace, one may choose its label nontrivial at every ordinary contact whenever $p=4,7\bmod9$; if $p=1\bmod9$, that weaker test is simply the symbol of $p$, while the exact trace remains adjustable. The conditions may in particular be applied with nonempty and arbitrarily large $T$, outside the support-free implication of R2053.
