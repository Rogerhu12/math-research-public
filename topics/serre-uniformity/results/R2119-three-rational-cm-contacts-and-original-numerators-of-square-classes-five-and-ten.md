# Three rational CM contacts and the original numerator square classes five and ten

Let $J=A/H$, $(A,H)=1$, $H>0$, be the non-CM rational invariant of $E/\mathbf Q$. Put $B=|A-1728H|$. Fix an actual nonsplit Cartan coefficient $p>37$ with $p=1\bmod12$ and any actual attained level $p^h$. We use the [original pole-unit theorem](R2119-the-original-pole-unit-at-its-own-cartan-coefficient.md), including its arguments with the Frobenius of the good geometric fibre and the unramified principal-ideal character $\lambda_h^{12}$ over the true quadratic Cartan field $K_p$.

**状态：已证明。最终结论。** 若 $0<J<1728$ 且最简分子 $A=5x^2$，则每个 $p>37$、$p\equiv1\pmod{12}$ 的原表示都满射。若 $A=10x^2$，同样排除所有满足 $3\mid A$ 或 $p\equiv1\pmod{24}$ 的此类系数；其余仅能是 $p\equiv13\pmod{24}$、$3\nmid A$，并满足下文按真实 $J\bmod3$ 指定的两条固定有理数同余之一，保留全部 $p^h$ 深度。这里没有预设商域、分母支撑或另一个异常素数。所有分子为奇数时，还统一得到 $B\equiv7\pmod8$ 的必要条件。证明先给两个接触的中间结论，再以第三个接触闭掉上述余支。

**Theorem.** Each of the following is an exclusion of the original coefficient $p$, with no condition on the size of $p$, its multiplicity, another coefficient, the prime divisors of $H$, or an a priori choice of $K_p$.

1. If $A$ is odd then necessarily $B=7\bmod8$. Thus if $|A|=3$ or $5\bmod8$, every such $p$ is excluded in all three real intervals, with the residue restriction interpreted on $|A|$ and including arbitrary larger numerators in those two classes.
2. In the interval $0<J<1728$, suppose $A=5x^2$ or $10x^2$ with $x$ any positive integer, even or odd. If $3\mid A$, all such $p$ are excluded. If $p=13\bmod24$ and $A=5x^2$, the same conclusion holds for every $x$. In particular the assertion allows an even numerator and applies to actual lone exceptional records with unbounded numerator and denominator.
3. For $0<J<1728$ and $A=5x^2$ or $10x^2$ with $3\nmid A$, every remaining coefficient is a supersingular prime of a fixed explicit finite list of rational non-CM invariants, up to finitely many primes of bad models. Its set has natural density zero even with the original $E$ and $K_p$ both varying. A test on the actual $J\bmod3$ below gives only two rational alternatives at $p^h$ for a given branch. If $A$ is odd in these two numerator families, assertion 1 already excludes the only possible class $|A|=5\bmod8$; the CM comparison gives its additional content at even numerators.

First record the field constraints, also at 2. The odd-prime argument in the original pole-unit theorem shows, without using the parity of $A$, that $K_p$ is ramified at an odd $q$ exactly when $v_qB$ is odd. Indeed at the true poles it is unramified and $B$ is a unit. At its own $p$, both endpoints have ordinary reduction, so $J,J-1728$ and $B$ are units. At every other odd prime with potentially good reduction, geometric inertia has order $1,2$ or $4$: no order three can occur in a determinant-one nonsplit normalizer when $p=1\bmod3$. At $q=3$ this also kills the wild inertia, leaving a cyclic tame group just as at $q\ge5$. A generator of order four squares to $-I$, lies outside the Cartan when $p=1\bmod4$, and induces a nonidentity involution on the three two-points since a matrix $I+2U$ squares to $I\bmod4$. The order one and two cases have trivial sign on both modules. Thus the quadratic character on inertia is exactly that of the two-point cubic discriminant, which has square class $J-1728$. These assertions give

$$
           K_p\in\{\mathbf Q(\sqrt{-B}),\,\mathbf Q(\sqrt{-2B})\}.       \tag{1}

$$
The radical notation throughout ignores rational square factors. For odd $A$, $H$ is odd since 2 cannot be a true pole. The geometric fibre at 2 is ordinary with invariant 1 and all origin-fixing automorphisms equal to $\pm1$. Inertia is scalar so $K_p$ is unramified there. In fact **2 splits** in $K_p$. Otherwise a rational Frobenius lift would be in the exterior of the Cartan and have trace zero modulo $p$, while it realizes an $\mathbf F_2$-form of that good geometric fibre, of ordinary trace $\pm1$. By (1) the only possible unramified field is $\mathbf Q(\sqrt{-B})$, with $B$ odd. Its splitting gives $-B=1\bmod8$, proving the first assertion. In particular the necessary residue is $A=1\bmod8$ when $J<1728$ and $A=7\bmod8$ when $J>1728$.

For arbitrary parity there is a further selection at $p=13\bmod24$. At each true denominator prime $q$, $q=1$ or $-1\bmod p$ by the actual Tate criterion. Both possibilities are squares since $p=1\bmod4$, hence $H$ is a square modulo $p$. On any elliptic curve over $\mathbf F_p$ with the original supersingular reduction invariant, the number of points is $p+1=2\bmod4$. Exactly one of the three nonzero two-points is rational, so the discriminant class satisfies $(J-1728\,|\,p)=-1$; the endpoints themselves were ordinary here. The rational sign of $A-1728H$ and the factor $H$ are both squares modulo $p$. Consequently $(-B\,|\,p)=-1$. When $p=13\bmod24$ also $(2\,|\,p)=-1$, and the other field in (1) is split at $p$. Since the actual $K_p$ is inert at $p$, this gives

$$
                      K_p=\mathbf Q(\sqrt{-B})\qquad(p=13\bmod24).     \tag{2}

$$

## The comparison replacing a pole by an ordinary CM contact

For an integral rational singular modulus $s\ne0,1728$ put

$$
       t_s=2-\frac{s}{432}\frac{J-1728}{J-s},\qquad
       v_s+v_s^{-1}=t_s,\qquad
       F_s=\mathbf Q\bigl(\sqrt{s(s-1728)J(J-1728)}\bigr).             \tag{3}

$$
As $J$ is non-CM, $J\ne s$. Indeed

$$
 t_s-2=-\frac{s}{432}\frac{J-1728}{J-s},\qquad
 t_s+2=-\frac{s-1728}{432}\frac{J}{J-s}.

$$
These identities give the field in (3) whenever the discriminant is nonsquare. In the application we have $F_s=K_p$, so $v_s$ is a norm-one element of the actual field. Let $k$ be the CM field of $s$, and assume $p$ splits in $k$, is prime to its order conductor and $p\nmid s(s-1728)$. The good geometric reduction of a CM model at $p$ is ordinary: after potential good reduction the split algebra $\mathcal O_s\otimes\mathbf Z_p$ acts on the $p$-divisible group; equivalently apply the ordinary/supersingular criterion for CM at a split good prime. In particular the rational $J$ at $p$ cannot equal $s$ residually. The roots of (3) at $p$ are units.

At any rational $q$ such that $s/432$ is $q$-integral, a nonintegral value of $t_s$ requires $v_q(J-s)>0$. If $J$ had a pole, numerator and denominator in its fraction would have equal negative valuations. At such a true positive contact both the given curve and the CM invariant have the same good geometric fibre after extending scalars. Nonintegrality of the trace forces the two places of $F_s$ over $q$ to be split with opposite valuations of $v_s$. The Frobenius lift of the given curve is the Frobenius of a form of the good special fibre over $\mathbf F_q$, as in the original pole-unit theorem (choose the form by the finite descent cocycle corresponding to the selected lift). If $q\ge5$ and this fibre is supersingular, its trace is zero; the eigenvalue ratio is $-1$, with simple roots modulo $p$. At 2,3 a supersingular fibre has the small traces tabulated in the pole-unit theorem and all ratios have twelfth power one. If the fibre is ordinary, its geometric endomorphism algebra is commutative. Specialization of the characteristic-zero CM order embeds it in the geometric endomorphism ring of this fibre; the embedding is retained under any geometric identification and every ordinary Frobenius commutes with that order, including for twists at the special invariants. On $T_p$ the order is split maximal by the hypotheses at $p$. Its two idempotents act with rank one each (a CM generator has its two conjugate eigenvalues, or use faithfulness in the rational Tate space). The actual lift of Frobenius therefore preserves a primitive $p^h$-line. As it belongs to the nonsplit *linear* Cartan over the split $F_s$-place, it is scalar, without needing the two Frobenius roots to be distinct modulo $p$. The product of both conjugate ideal-character contributions with opposite divisor exponents is consequently one in all these cases. This includes collisions with the special invariants at primes dividing $s(s-1728)$; nothing assumes all special fibres at them are ordinary. These applications of CM reduction can also be seen from the specialization injection on endomorphisms of abelian schemes with good reduction; the original CM curve may first be extended to such a field.

In particular, if $s/432$ is integral, principal-ideal reciprocity gives $v_s^{12}=1\bmod p^h$. At $p=1\bmod12$ its norm-one Teichmüller root is $1$ or $-1$. Then (3), at $p\nmid s(s-1728)$, forces respectively $J=1728$ or $0\bmod p$, both ordinary. The same exclusion applies if every denominator prime of $s/432$ has the original supersingular good geometric fibre: only a nonunit $v_s$ there needs to be checked, and its local ratio was killed above regardless of valuation. Thus we have an actual single-coefficient exclusion over the matching field. Next we force this field with (1).

## The two CM orders and the remaining 3-adic row

Use $s_1=54000$ with order discriminant $-12$ and $s_2=-12288000$ with order discriminant $-27$. Both have CM field $\mathbf Q(\sqrt{-3})$, in which every $p=1\bmod12$ splits. Their values and order discriminants are as in [Bilu–Luca–Masser, *Collinear CM-points* (2017), §5, Table 1](https://arxiv.org/pdf/1503.08378). Explicitly,

$$
\begin{array}{c|c|c|c}
s&|s|&|s-1728|&[s(s-1728)]\\ \hline
54000&2^4 3^3 5^3&2^4 3^3 11^2&5\\
-12288000&2^{15}3\,5^3&2^6 3\,11^2 23^2&10 .
\end{array}

$$
In particular the hypotheses on the coefficient prime hold for **every** $p>37$ in this residue class. The first comparison has $s_1/432=125\in\mathbf Z$; the only denominator prime for the second is 3, where $v_3(s_2/432)=-2$.

In the stipulated middle interval, $[J(J-1728)]=[-AB]$. For $A=5x^2$ the fields from $s_1,s_2$ are respectively the two fields as ordered in (1). For $A=10x^2$ the two fields are reversed. Thus one of the two CM comparisons has the actual $K_p$. If $3\mid A$ then the original good fibre at 3 is supersingular since its invariant is zero. Both comparisons are exclusions, irrespective of which field occurs. If $p=13\bmod24$ and $A=5x^2$, then (2) selects the first comparison, whose coefficient is everywhere integral. This proves assertion 2.

For completeness treat the remaining $3\nmid A$ row at full depth. If $s_1$ is matched, it is already excluded. If $s=s_2$ is matched, 3 is the only possible extra prime. At 3, $J,J-1728,J-s$ are units, so $v_3(t_s)=-2$. This prime is thus split in $F_s$. Its good geometric fibre is ordinary. If $J=1\bmod3$ its forms' trace is $\pm1$; if $J=2\bmod3$ it is $\pm2$, as in the original pole-unit theorem. With $\gamma=\pi/\bar\pi$ for the corresponding ordinary root of $X^2-a_3X+3$, the same principal ideal identity gives $v_s=\pm\gamma^{\pm2}\bmod p^h$; the twelfth roots on the norm-one group are just $\pm1$. Thus $t_s$ is one of $\pm7/9$ in the first branch and $\pm14/9$ in the second, since $\gamma+\gamma^{-1}=(a_3^2-6)/3$. Necessarily $p$ is inert in $\mathbf Q(\sqrt{-11})$ or $\mathbf Q(\sqrt{-2})$ respectively, by the distinct ordinary Frobenius roots and the nonsplit Cartan. Solving (3) gives

$$
          J=\frac{432s(t_s+2)}{s+432(t_s-2)}\bmod p^h .

$$
The denominator is a unit at any surviving $p$: if zero modulo $p$ the numerator would have to vanish also, forcing $p\mid s(s-1728)$ since $J$ is integral and $p>37$. For $t_s=7/9,-7/9,14/9,-14/9$ the four reduced rational values are respectively

$$
       \frac{102400000}{85337},\quad\frac{491520}{931},\quad
       \frac{98304000}{64001},\quad\frac{512000}{2667}.

$$
Each is nonintegral and hence non-CM. At $p=1\bmod12$ no endpoint residue is allowed; the fixed curves of these four rational invariants must have supersingular reduction, for all surviving $p$ outside their finitely many bad places. The fixed-curve Chebotarev proof in the pole-unit theorem gives assertion 3.

The odd-input determination (1) combined with the local sign at 2 already handles both exterior intervals in assertion 1. The case of even numerators in the middle interval above uses actual CM Frobenius on the prime divisors of a different rational function of the *same* original $J$. It does not assert the general Serre uniformity statement.

## A third rational comparison removes a supersingular remainder

The preceding comparisons can be imposed on the *same* remaining $J$, at the *same* $p^h$, using both rational singular moduli of positive square class 10. This sharpens the assertions for $0<J<1728$ to the following.

* If $A=5x^2$, every $p>37$ with $p=1\bmod12$ is excluded, for every $x$ and $H$.
* If $A=10x^2$, all those $p$ are excluded when $3\mid A$ or $p=1\bmod24$. Otherwise only $p=13\bmod24$, $3\nmid A$ can remain, with the actual two rational residue possibilities from the previous section indexed by $J\bmod3$, at the full depth $p^h$. The union of these possible primes across all original curves remains of density zero.

These assertions are independent of a prior choice of quadratic field. For odd $A=5x^2$ the first assertion follows already from the test at 2. The other cases include even numerators.

Indeed, consider the remaining $p=1\bmod24$, $3\nmid A$. The comparison at $s_1=54000$ already excluded its field. We may suppose $F_{s_2}=K_p$, $s_2=-12288000$. The third comparison is at $s_3=8000$, of CM discriminant $-8$. Here

$$
    s_3=2^6 5^3,\quad s_3-1728=2^7 7^2,\quad
    [s_3(s_3-1728)]=10,\quad s_3/432=500/27 .

$$
The fields $F_{s_2}$ and $F_{s_3}$ are identical as the *specified actual* quadratic field for this input. The prime $p=1\bmod24$ splits in $\mathbf Q(\sqrt{-2})$ and $\mathbf Q(\sqrt{-3})$, so the ordinary CM comparison holds for each order, at its own supporting primes. The only possible small extra place for either is 3. By the $s_2$ calculation it is split in $K_p$. When $J=2\bmod3$ the actual ordinary Frobenius there has discriminant $-8$, giving distinct split eigenvalues at $p$, impossible in the nonsplit Cartan over this split place. Thus $J=1\bmod3$ and $p$ must be inert in $\mathbf Q(\sqrt{-11})$. The three-adic divisibility of $s_3$ is now exact: $J-8000$ and $J-1728$ are units since $8000=2\bmod3$. It follows that $v_3(t_{s_3})=-3$. The ratio of the ordinary eigenvalues at 3 is a $\gamma$ with $\gamma+\gamma^{-1}=-5/3$, and so

$$
 t_{s_3}=\pm(\gamma^3+\gamma^{-3})=\pm 10/27\bmod p^h.

$$
This does not assume that its orientation agrees with the one for $s_2$; both allowable signs are retained. The corresponding two possible residues of the actual $J$ are $64000/57$ and $88000/109$. At $s_2$ they were $102400000/85337$ and $491520/931$. Denominators of surviving fractions are units by the unit argument after (3) for their respective $s$.

Taking each first-row fraction $a/b$ and each second-row $c/d$ gives the following four integers $ad-bc$:

$$
\begin{array}{r|l}
-375232000&-2^9 5^3\cdot11\cdot13\cdot41\\
31567360& 2^9 5\cdot11\cdot19\cdot59\\
-3651944000&-2^6 5^3\cdot269\cdot1697\\
28352320& 2^6 5\cdot41\cdot2161 .
\end{array}

$$
For reproducibility the following exact computation derives the fractions and the prime support.

~~~python
from fractions import Fraction

def original(s, t):
    return 432*s*(t+2)/(s+432*(t-2))

def factors(n):
    rem, q, out = abs(n), 2, []
    while q*q <= rem:
        while rem % q == 0:
            rem //= q
            out.append(q)
        q += 1
    if rem > 1:
        out.append(rem)
    return out

first = [original(8000, Fraction(t, 27)) for t in (10, -10)]
second = [original(-12288000, Fraction(t, 9)) for t in (7, -7)]
for x in first:
    for y in second:
        d = x.numerator*y.denominator - x.denominator*y.numerator
        print(d, factors(d))
~~~

A simultaneous $J\bmod p^h$ forces $p$ to divide one displayed nonzero integer. Among their prime divisors $>37$ only 2161 equals $1\bmod24$. It is $5\bmod11$, which is a nonzero square, so by quadratic reciprocity $(-11\,|\,2161)=(2161\,|\,11)=+1$. This contradicts the necessary inertness at this actual ordinary 3-probe. Thus even a first residual layer, and hence also the specified $p^h$, is impossible. Together with (2), which previously settled all $p=13\bmod24$ for $A=5x^2$, and the already settled $3\mid A$ cases, this proves the sharpened statements. The finite factorization here is of four fixed determinants attached to three fixed characteristic-zero CM invariants.