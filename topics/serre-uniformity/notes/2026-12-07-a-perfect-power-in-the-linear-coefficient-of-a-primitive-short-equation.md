# A perfect power in either coefficient of a primitive short equation

For any coprime nonzero integers $A,B$ let $E_{A,B}:\ Y^2=X^3+AX+B$ be nonsingular and non-CM. Let $p>37$ be prime. If some single $C\in\{A,B\}$ satisfies $p\mid v_q(C)$ at every $q\ge5$, then $\bar\rho_{E_{A,B},p}$ is surjective. Both coefficients may have either sign and the constant term may be even or odd. In particular every non-CM member with $A=\pm2^h3^t$ and arbitrary $B$ coprime to $A$ has surjective mod-$p$ representation simultaneously for every $p>37$. This includes the two families $Y^2=X^3\pm X+B$ with unrestricted integral $B$ subject to nonsingularity and the non-CM hypothesis.

We prove the linear-coefficient assertion for odd and even constant terms, including a determinant for partially unrestricted valuations. The final section treats the constant-coefficient alternative.

Let $p>37$ be prime. Take nonzero signed integers $u,B$ with $\gcd(3u,B)=1$ and $B$ odd, and assume that
$$
                    E:\quad Y^2=X^3+3uX+B
$$
is nonsingular and non-CM. If $p\mid v_q(u)$ for every $q\ge5$, then $\bar\rho_{E,p}$ is surjective. This includes $u=\pm2^h3^t y^p$ for arbitrary $h,t\ge0$ and arbitrary signed $y$ prime to six. The odd constant $B$ need only satisfy the indicated coprimality. The same conclusion holds for every quadratic twist.

Here is a simultaneous form when some valuations do not have the indicated divisibility. Let $P_0$ be the squarefree product of any finite nonempty set of actual exceptional primes $p>37$ for this one $E$, and define
$$
 S=\prod_{\substack{q\ge5\\P_0\nmid v_q(u)}} q,\qquad
 m(S)=\dim S_2(\Gamma_0(24S)).
$$
For every $q\ge5$ dividing $u$ with $P_0\mid v_q(u)$, the part of $P_0$ coprime to $q$ divides
$$
    \det\big((q+1)^2-T_q^2\mid S_2(\Gamma_0(24S))\big)
    \quad\text{and hence is at most } (q+1)^{2m(S)}.                  \tag{1}
$$
In particular $5\mid u$ for every such curve. If $P_0\mid v_5(u)$, then $P_0\le36^{m(S)}$. This estimate depends only on the primes where divisibility of the linear coefficient fails. It uses the distinct residual primes once; (1) asserts no congruence of higher depth.

## The original curve at two, three and five

Suppose the mod-$p$ image lies in the nonsplit Cartan normalizer. The original calculation before the perfect-power hypothesis on the constant in [the primitive short-equation note](2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) gives
$$
                  B^2+4u^3=3^j Z^p,\qquad j\in\{0,2\},\qquad
                               \gcd(Z,6uB)=1.                           \tag{2}
$$
Here $Z$ is a nonzero signed integer. Indeed the original model has discriminant $-432(B^2+4u^3)$ and $J=6912u^3/(B^2+4u^3)$. Its minimal discriminant valuation at two is four. Its finite projective inertia contains a three-cycle and embeds both in the original projective dihedral group and in $A_4$, the supersingular geometric automorphism group modulo its signs. The rotation subgroup of order three is unique in the dihedral group and is self-normalizing in $A_4$. This makes the Cartan character unramified at two. Every prime $q\ge5$ dividing the discriminant is a true pole by primitivity. On the Tate model projective inertia is unipotent, hence has trivial image in the original nonsplit normalizer at a pole. The Cartan quotient is unramified at $p$. Its imaginary quadratic field is thus $\mathbf Q(\sqrt{-3})$, ramified at three. By R1318 the two-torsion sign is then ramified at three, so $3+v_3(B^2+4u^3)$ is odd. A positive valuation of $B^2+4u^3$ at three forces $3\nmid u$, and R2 excludes a pole at three, so this valuation is at most three. The other valuations of this odd integer are those of the original reduced denominator and are multiples of $p$. This proves (2). If $3\mid u$, then $j=0$.

At five the original model has good reduction. A bad prime five would be a pole, contrary to R2 for $p>37$. The Frobenius of five lies outside the nonsplit Cartan because five is inert in $\mathbf Q(\sqrt{-3})$. Its trace is zero modulo $p$, hence zero as an integer by the Hasse bound. The Hasse invariant of $Y^2=X^3+3uX+B$ modulo five is the coefficient of $X^4$ in $(X^3+3uX+B)^2$, namely $6u$. Supersingularity forces $5\mid u$ and primitivity yields $5\nmid B$. This original local step applies before any descent on the linear coefficient.

## An auxiliary equation of signature $(p,p,2)$

For a chosen $p\mid P_0$ write $h=v_2u,\ t=v_3u$ and $u=2^h3^t c y^p$, where $c$ is positive, $p$-power-free, supported away from six, and $y$ is a signed integer prime to six. There can be primes common to $c$ and $y$. Set $a_0=2+3h$, $b_0=3t$, and reduce the exponents prime by prime to write
$$
             2^{a_0}3^{b_0}c^3=A_2 w^p,\qquad
             A_1=3^j,\qquad Y=-wy^3 .
$$
Here $A_2>0$ is $p$-power-free and $w>0$. Then (2) gives
$$
                            A_1 Z^p+A_2 Y^p=B^2 .                        \tag{3}
$$
The three entries $A_1Z,A_2Y,B$ are pairwise coprime; this uses (2) and $jt=0$. At primes at least five, $A_2$ is supported on $S$ since $3$ is invertible modulo $p$. An exceptional $p$ that divides $A_2$ is itself a divisor of $S$. At any prime $q\ge5$ dividing $u$ with $P_0\mid v_q(u)$, the even term $A_2Y^p=-4u^3$ is divisible by $q$ while $q\nmid A_2$; in particular $q\mid Y$ and $|ZY|>1$. This last fact supplies the nontriviality condition in level lowering.

If $h=1$, then $v_2J=11$, excluded by the [original dyadic classification](2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md). For $h\ge2$, the whole even term has valuation $2+3h\ge8$. With the sign of $B$ chosen as in Bennett–Skinner, §2(v), the Frey curve has multiplicative reduction at two. For $h=0$, the even coefficient has valuation exactly two; both variables are odd, and the sign of $B$ can be chosen as in §2(iii). Lemma 2.1(b) in that case gives a factor of four or eight at two, including the radical factor. At odd primes Lemma 3.2 leaves only primes dividing $A_1A_2$, each with conductor exponent one. Lemma 3.3 supplies a weight-two newform $g$ of trivial character and level dividing $24S$. If $p\mid A_2$ it restores one factor of $p$ to the prime-to-$p$ conductor, already available in $S$. If $p\nmid A_1A_2$, no restoration is required. The conductor includes only the indicated $p$-power-free coefficients; a prime transferred to $Y$ contributes no new odd factor. [Bennett and Skinner, §§2–4](https://doi.org/10.4153/CJM-2004-002-2)

## A single Hecke operator

At each $q$ in (1) the auxiliary Frey curve has multiplicative reduction by Bennett–Skinner Lemma 2.1(b). For $p\ne q$ its mod-$p$ representation is unramified there and has trace $\pm(q+1)$ modulo $p$ on Frobenius, by the Tate description. By level lowering this is $a_q(g)$ modulo a prime of its coefficient field over $p$. View $g$ as an oldform if necessary in $S_2(\Gamma_0(24S))$. For every such $p$ the integer determinant in (1) therefore vanishes modulo $p$. Integrality follows from the usual integral Hecke lattice. It is positive whenever the space is nonzero, because the eigenvalues of $T_q$ are real and bounded by $2\sqrt q$ in every embedding. Every eigenvalue of $(q+1)^2-T_q^2$ is thus in $[(q-1)^2,(q+1)^2]$, proving the simultaneous estimate. If the space is zero the determinant is one, and the required level-lowered system cannot exist.

Under the theorem's perfect-power hypothesis, apply this with $P_0=p$, $S=1$ and $q=5$; the necessary divisibility $5\mid u$ was proved on the original curve. The space $S_2(\Gamma_0(24))$ has dimension one. Its normalized form is $\eta(2z)\eta(4z)\eta(6z)\eta(12z)$, with fifth coefficient $-2$ by direct expansion. Hence the fixed integer in (1) is $36-4=32$. No prime exceeding $37$ can divide it. Equivalently the genus-one dimension alone gives $p\le36$. R1 concludes surjectivity. [Level 24 newform and eta product](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/24/2/a/a/)

The exponent hypothesis permits the necessary factor five in the original linear coefficient: for instance $u=\pm5^p y^p$ with $\gcd(y,30)=1$ and arbitrary odd $B$ coprime to $3u$ satisfies the theorem while already passing $5\mid u$. Other primes in $y$ may be arbitrarily large or numerous. The auxiliary representation enters through its own local trace and its level-lowered newform; the original representation enters through (2), the dyadic valuation and its Frobenius at five.

Fix any finite set $T$ of primes at least five. An effective consequence for one curve and all residual primes follows from the [denominator-free support bound of R2099](2026-12-07-two-effective-denominator-free-support-bounds-for-all-original-exceptional-levels.md). The radical of $6c_4(E)$ on this integral equation divides $6\prod_{q\in T}q$ whenever all prime factors of $u$ outside six lie in $T$. Thus R2099 gives an effective constant $F_T$ bounding every actual exceptional prime, uniformly in all exponents and in $B$. Let $M_T$ be the product of the primes in $(37,F_T]$, taking the empty product to be one. Every non-CM primitive member with
$$
          u=\pm 2^h3^t\prod_{q\in T}q^{M_T e_q},\qquad h,t,e_q\ge0,
$$
has full mod-$p$ image for all $p>37$, simultaneously. Indeed any exceptional $p$ would divide $M_T$ and all the indicated valuations, contrary to the level-$24$ calculation. This permits arbitrary fixed $T$ containing five, with no bound on the number or size of its primes, and no prime-support restriction on the odd constant term other than primitivity.

## Even primitive constant terms

We prove the assertion at the start for all the remaining primitive short equations. For odd $B$ the original character argument in the [primitive-model classification, (3)](2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) forces $3\mid A$. Indeed otherwise the original model would also be good at three, where its Cartan field has to ramify. Dividing $A$ by three preserves all its valuations at $q\ge5$, so the preceding odd-constant theorem applies.

Assume $B=2v$ is even, hence $A$ odd and $(A,v)=1$. Put $i=v_2(A^3+27v^2)$. The same primitive classification leaves the following possibilities for an actual exception. If $8\mid B$ then $i=0$ and $K=\mathbf Q(\sqrt{-1})$. If $2\parallel B$ then either $i=2$ and $K=\mathbf Q(\sqrt{-3})$, or $i=3$ and $K=\mathbf Q(\sqrt{-1})$. The row $4\parallel B$ is already excluded. In particular an odd $v$ occurs when $i=2,3$, and $4\mid v$ when $i=0$. At any $q\ge5$ with $q\mid\Delta$ this original curve has a true pole by primitivity. Neither five nor seven can be a pole by R2. Thus both give good reduction on this primitive model.

If $3\nmid A$, then $A=y^p$ with $y$ a signed integer prime to six. Indeed $A$ is odd and all exponents in its factorization are divisible by $p$. The third prime does not divide $A^3+27v^2$. Removing its two-part from this integer leaves precisely the signed original denominator by primitivity. Its prime exponents are multiples of $p$ by R2. Hence $A^3+27v^2=2^i Z^p$ and
$$
                       (-y^3)^p+2^i Z^p=3(3v)^2.                      \tag{4}
$$
The power variables and $3v$ are nonzero and pairwise coprime; in the even-coefficient case both power variables are odd. For $i=0$ Bennett–Skinner Theorem 1.1 with $C=3$ excludes (4). Equality of the two power variables would force both to be $1$ or $-1$ by primitivity, which cannot give $27v^2$. For $i=2,3$ their Theorem 1.2 with $C=3$ and $\alpha=i$ excludes $|y^3 Z|>1$. In the remaining unit case $27v^2\le1+2^i\le9$, which is impossible.

Now take $A=3u$. Here $u$ is odd, $3\nmid v$, and R2 gives
$$
                  u^3+v^2=2^i3^j Z^p,\qquad
                  0\le j\le3,\qquad jv_3(u)=0,\qquad
                  \gcd(Z,6uv)=1 .                                     \tag{5}
$$
Indeed $J=1728u^3/(u^3+v^2)$. If $3\mid u$ the denominator on the right of this expression is a unit at three. Otherwise R2 gives the upper bound $j\le3$. All other assertions follow from primitivity and the fact that $27$ is a two-adic unit. Write $t=v_3u$, $u=3^t y^p$ with $(y,6)=1$, $y$ signed. The primitive equation to which Bennett–Skinner applies is
$$
                   2^i3^j Z^p+ 3^{\,3t\bmod p}Y^p=v^2,\qquad
                   Y=-3^{\lfloor3t/p\rfloor}y^3 .                      \tag{6}
$$
Its two coefficient-times-variable products and $v$ are pairwise coprime. The prime $p$ divides neither coefficient.

If $i=2$, then $K=\mathbf Q(\sqrt{-3})$ and the good original Frobenius at five is again supersingular. Its Hasse invariant forces $5\mid u$. Thus the auxiliary curve is multiplicative at five, $5\mid Y$, and the nontriviality $|YZ|>1$ holds. The even coefficient in (6) has valuation exactly two and the power variables are odd. The residual newform therefore again has level dividing $24$ by case (iii), and its trace modulo $p$ at five is $\pm6$. The same determinant $32$ excludes this possibility.

It remains to take $i=0$ or $3$. The field is $\mathbf Q(\sqrt{-1})$, so seven is inert and the trace of the original good Frobenius at seven is congruent to zero modulo $p$. The Hasse bound makes it zero over the integers. The Hasse invariant modulo seven is the coefficient of $X^6$ in $(X^3+AX+B)^3$, which is $3B$. Hence
$$
                         7\mid B,\quad 7\mid v,\quad 7\nmid uZ .       \tag{7}
$$
If three is absent from the $p$-power-free coefficients in (6), apply Bennett–Skinner Theorem 1.1 ($C=1$) for $i=0$, and Theorem 1.2 ($C=1,\alpha=3$) for $i=3$. These exclude the nonunit solutions; primitivity rules out equal power variables in Theorem 1.1 except in the same unit boundary.

If three occurs in the $p$-power-free coefficients and $|YZ|>1$, the exact newform level is $96$. For $i=0$ both coefficient-times-variable entries are odd and $v$ is even, so §2(i) gives the factor $2^5$. For $i=3$ the even coefficient has valuation three, so §2(iv) gives this same factor, including the radical in Lemma 2.1(b). Lemma 3.2 gives a single factor of three, and Lemma 3.3 gives weight two and trivial character. The two level-$96$ newforms have eigenvalues $4$ and $-4$ for $T_7$. This fixed calculation can be reproduced with the two conductor-$96$ curves $y^2=x^3\pm x^2-2x$. Their traces at seven are opposite and of absolute value four, as a sum of seven quadratic characters shows. They exhaust the new space: the genus at level $96$ is nine, the lower new dimensions at levels $24,32,48$ are one each, and their old multiplicities at $96$ are $3,2,2$. This is also tabulated in [the conductor-$96$ table of Cremona](https://johncremona.github.io/book/fulltext/table1.pdf#page=10). On the other hand the actual Frey equation is $y^2=x^3+2c x^2+b_0x$ in case (i), and $y^2=x^3+c x^2+(b_0/4)x$ in case (iv), with $c=\pm v$ and $b_0$ the chosen coefficient-times-power entry. Both entries in (6) are units at seven by (7). The curve therefore has good reduction there and reduces to $y^2=x^3+d x$ with $d\ne0$ in $\mathbf F_7$. Its trace is zero: pairing $x$ and $-x$ interchanges opposite quadratic characters since $-1$ is nonsquare modulo seven. Congruence to either of the two eigenvalues modulo $p>37$ is impossible.

Finally $|YZ|=1$ in these last rows gives $|u|=3^t$, $Z=\pm1$. If $t=0$, (5) requires $v^2=\pm2^i3^j\pm1$ with $0\le j\le3$. Since $7\mid v$ and $v^2\le217$, its square would be $49$ or $196$. Neither is among these integers for $i=0,3$. If $t>0$, then $j=0$ and the positive sign for $u$ gives $v^2\le8$, again impossible. For $u<0$ we have $v^2=3^{3t}\pm2^i$. For $i=0$ the integer $v$ is divisible by four, and reduction modulo eight forces the minus sign and even $t$. Two positive squares would differ by one. For $i=3$ the integer $v$ is odd, and reduction modulo eight forces even $t$. The only positive odd squares differing by eight are $1,9$, whereas $7\mid v$. This completes all rows of the primitive classification.

The effective fixed-support construction using R2099 now applies to $A$ itself for every parity of $B$. With the same definitions of $F_T$ and $M_T$ using a bound for $\operatorname{rad}(6c_4)=\operatorname{rad}(6A)$, every original primitive model with $A=\pm 2^h3^t\prod_{q\in T}q^{M_T e_q}$ has full image at all primes $p>37$, simultaneously.

## A perfect power in the constant coefficient outside six

For the same primitive original curve and every prime $p>37$, it suffices instead that $p\mid v_q(B)$ for every $q\ge5$. The two conditions on $A$ and $B$ are independent alternatives. For odd $B$, any exception gives $3\mid A$ by the original local calculation above. Thus $(B,6)=1$ and $B$ is an actual signed $p$-th power. The [primitive short-equation theorem](2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) excludes it. Its later even-constant result already includes the case $4\mid B,\ 3\nmid A$. We give the other even cases together, preserving the actual powers of two and three in the coefficients.

Suppose $B=2v$, put $h=v_2(B)$, and write $v=2^{h-1}3^s b^p$ with $b$ signed, $(b,6)=1$. Let $i=v_2(A^3+27v^2)$ as above. At five and seven the original primitive short model is good. When $K=\mathbf Q(i_{\rm G})$, $i_{\rm G}^2=-1$, it has trace zero at seven and $7\mid b$ by (7), which used only the Hasse invariant of the original curve. There are two primitive equations of signature $(p,p,3)$, according to whether three divides $A$:
$$
\begin{array}{ll}
  2^i Z^p-2^{2h-2}3^{3+2s}(b^2)^p=A^3, & 3\nmid A,\\
  2^i3^j Z^p-2^{2h-2}(b^2)^p=u^3,\quad A=3u,\ \ 0\le j\le3,
                                                    & 3\mid A .
\end{array}                                                        \tag{8}
$$
The first follows from $A^3+27v^2=2^iZ^p$, the second from (5), where $3\mid A$ forces $s=0$. The signed integer $Z$ is prime to six. Each power term is coprime to the other and to the cube variable. In particular $h=1$ if $i>0$, and $i=0$ if $h\ge3$. Move every integral $p$-th power in the coefficients into its power variable. The resulting coefficients are prime to $p$ and have support in $\{2,3\}$. The variable containing $b^2$ is still divisible by seven.

Use the Frey curve of Bennett, Vatsal and Yazdani for $A_0a^p+B_0b_0^p=c^3$, with their choice of the second summand and simultaneous signs at three. Its model is $y^2+3cxy+B_0b_0^p y=x^3$. Corollary 3.3 gives a single possible factor of two in the level and at most $3^4$, since the cube coefficient is $1$. Lemma 3.4 gives a weight-two newform of trivial character at the resulting divisor of $162$; its exceptional primes $5,7$ are absent and $|ab_0|>1$. The Frey curve is multiplicative at seven, and the coefficient-times-power term divisible by seven has valuation divisible by $p$. Its residual semisimple trace at seven is therefore $\pm8$. [Bennett–Vatsal–Yazdani, Lemmas 2.1 and 3.4, Corollary 3.3 and Proposition 4.2](https://doi.org/10.1112/S0010437X04000983)

The newforms of weight two and trivial character at divisors of $162$ have rational $T_7$ eigenvalues. To verify this finite assertion, the nonempty new levels are $27,54,81,162$, of dimensions $1,2,2,4$. Levels $27,54,162$ consist of rational newforms. At level $81$ the single quadratic orbit has $a_7=2$. The dimensions also follow from the genus formula and oldform multiplicities. Thus each $T_7$ eigenvalue is an integer of absolute value at most $2\sqrt7$, and none is congruent to $\pm8$ modulo $p>37$. This excludes both Gaussian rows in (8). [Level 81, Fourier expansion](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/81/2/a/a/) · [Bugeaud–Mignotte–Siksek, §6, the four rational forms of level 162](https://doi.org/10.4153/CJM-2008-024-9)

The remaining even row is $K=\mathbf Q(\sqrt{-3})$, $i=2$, $h=1$. The original model being good at three if $3\nmid A$ would contradict ramification of $K$ there. Write $A=3u$, hence $v=b^p$ and $3\nmid b$. The sign of the original two-division polynomial ramifies at three by R1318, so $3+j=v_3(\Delta)$ is odd and (5) gives $j=0$ or $2$. The good original Frobenius at five forces $5\mid u$, by the same Hasse invariant as before. Consequently $5\nmid Zb$. The actual equation is now
$$
                      4\cdot3^j Z^p+(-b^2)^p=u^3.                     \tag{9}
$$
For $|Zb|=1$ this gives $|u|^3\le37$, impossible since $5\mid u$. Otherwise the same BVY result applies. Its radical away from three is exactly two. For $j=0$ the factor at three is $3^2$ or $3^3$, and for $j=2$ order two on the divisible summand gives $3^3$. Thus the new level is $18$ or $54$. The first has no weight-two cuspform. The two trivial-character forms at $54$ have $a_5=3,-3$. On the given Frey model $5\mid c$ and $5\nmid B_0b_0$, so its reduction is good with $j=0$ and hence trace zero at five. This excludes (9). [Level 54, the two trivial-character newforms](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/54/)

In particular a primitive short model having **either** coefficient equal to a signed $\{2,3\}$-unit has full mod-$p$ image for every $p>37$. More generally the preceding effective fixed-support construction applies separately to $B$ using R2099 and $\operatorname{rad}(6c_6)=\operatorname{rad}(6B)$. The same conclusion holds for every rational quadratic twist by invariance of the exceptional projective image and of the determinant.

### An intrinsic test on the rational invariant

For any rational non-CM $J$, reduce the signed rational number
$$
                  -\frac{27J}{4(J-1728)}=\frac{m}{n},\qquad n>0,\quad(m,n)=1 .
$$
The twist class admits a primitive integral short model exactly when $m=a^3$ and $n=b^2$ for integers $a,b$. Indeed the left hand side is $A^3/B^2$ on every short model, and the two powers are coprime on a primitive one. Conversely these conditions give the actual primitive curve $y^2=x^3+ax+b$ with invariant $J$. All rational curves with this $J$ are quadratic twists. It follows that every such curve is surjective modulo $p>37$ whenever either all prime-to-six exponents of $m$ are divisible by $3p$, or all prime-to-six exponents of $n$ are divisible by $2p$. The global cube and square requirements on $m,n$ remain present in both alternatives. This gives a test using $J$ alone, including cases where the original equation has nonprimitive coefficients at arbitrarily many places.
