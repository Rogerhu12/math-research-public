# The unique integral invariant in a moving cubic field with smooth parameter

Fix a finite set $\mathcal S$ of rational primes. Let $t\ge4$ be an integer with prime divisors in $\mathcal S$. Suppose $4t^2-27$ is nonsquare. Let $F_t=\mathbf Q(\theta)$ with $\theta^3+t\theta^2-t=0$. Suppose the cubic field of a nonzero two-torsion point of a non-CM $E/\mathbf Q$ is $F_t$, that $J=j(E)\in\mathbf Z$, and $v_2J\ge8$. This dyadic hypothesis holds for every integral $J$ in the family if $t$ is odd, or if $v_2(t)>0$ is not a multiple of three. Write $H=h(J)$.

There is an effective constant depending only on $\mathcal S$ such that

$$
                 J=256t^2\quad\text{or}\quad
                 H\ll_{\mathcal S} \log\log(10t).                     \tag{1}

$$
The first invariant is indeed integral and occurs in this very cubic field. Consequently, for any product $N=\prod p^{a_p}$ of genuinely attained nonsplit-normalizer levels at primes $p>37$ of this original curve, and the degree $d_T$ of the compositum of their actual quotient quadratic fields,

$$
 \frac N{d_T}\ll_{\mathcal S}
 \begin{cases}
       \log(2t), & J=256t^2,\\
       \log\log(10t), & J\ne256t^2 .
 \end{cases}                                                         \tag{2}

$$
In particular an individual first-layer prime is subject to these bounds even when it does not divide $t$ and has good reduction. For $t=2^n,\ 3\nmid n$, this gives $p\ll n$ on the canonical invariant and $p\ll\log(2n)$ on all other integral invariants. No assertion is made that any of these curves has an exceptional prime.

The stronger effective uniqueness proved at the end says that, once $t>t_0(\mathcal S)$, the only such integral invariant is $J=256t^2$. On the noncanonical branch, $t$, $H$, and the entire attained modulus $N$ are all effectively bounded in terms of $\mathcal S$. Only one parameter needs to be smooth for the resulting field-parameter uniqueness: $F_s\simeq F_t$ implies $s=t$ or an effective bound on both positive parameters.

The finite set here controls the field parameter $t$; neither $J$ nor $J-1728$ on the second branch is assumed to have fixed prime support. The [cubic regulator theorem](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md) gives an effective polynomial bound in the heights of independent units. The identification of the unique large invariant in (1) uses the three different pairs of real embeddings of these particular units. The [coefficient-contact theorem for this family](R2119-the-coefficient-contact-and-all-pole-depths-in-a-moving-two-division-cubic.md) gives separate bounds at primes dividing $t$.

## Three embeddings and the two primitive global marks

The fields in question are totally real non-Galois cubics. The unique-place dyadic criterion and the normalized two-division mark $w$ are as in the preceding family theorem. In particular $w$ is an ordinary unit, with rational norm one and trace three. Its real signs are one positive and two negative, and its cubic equation is

$$
                  w^3-3w^2+(3-J/256)w-1=0.                           \tag{3}

$$
Its content in the free rank-two norm-one unit group $U$ is 1 or 3 by [real trace rigidity, §§1–2](R2119-real-trace-rigidity-for-integral-original-two-division-marks.md). Since the discriminant on the actual two-division field is positive, $J>1728$. Put $M=\sqrt J/16$, so $H=2\log(16M)$. For $M$ larger than an absolute constant the two large roots of (3) have values $M+3/2+O(1/M)$ and $-M+3/2+O(1/M)$, and the third has size $O(M^{-2})$. Indeed insert $w=\pm M+s$ in (3), or apply the convergent implicit expansion at $1/M=0$ after dividing $w$ by $M$. Thus for the pair $i,j$ of large roots,

$$
              |\log|w_i/w_j||=(3/M)(1+O(1/M)).                       \tag{4}

$$

Set $U_+=1+\theta,\ U_-=1-\theta$. These are norm-one ordinary units, by evaluating the defining polynomial at $\pm1$. The second mark

$$
                          w_R=(1-\theta^2)^{-1}

$$
is the canonical unit for $J_R=256t^2$: indeed $(w_R-1)^3=t^2w_R$; its conjugates solve (3) for this $J_R$, its norm is one and it has one positive and two negative conjugates. The construction with two-abscissas $\theta_i^2+(t/3)\theta_i$ in the preceding theorem realizes $J_R$ on an elliptic curve with the prescribed two-division field. The same unit-content theorem applies to $w_R$.

Label the three embeddings $A,B,C$ by the values of $\theta$ near $1,-1,-t$, respectively. As $t\to\infty$,

$$
 \theta_A=1-\frac1{2t}+\frac5{8t^2}+O(t^{-3}),\qquad
 \theta_B=-1-\frac1{2t}-\frac5{8t^2}+O(t^{-3}).

$$
These follow by substitution in $\theta^2-1+\theta^3/t=0$, whose roots $\pm1$ at $1/t=0$ are simple. The third is obtained from their sum. Write $T=\log t,\ l=\log2$. We give the individual expansions to keep the error and the signs in the closest pair explicit. In the table each entry has an additional effective $O(t^{-2})$, uniform for these six entries.

$$
\begin{array}{c|cc}
 &\log|U_+| &\log|U_-|\\ \hline
 A&l-1/(4t)&-T-l-5/(4t)\\
 B&-T-l+5/(4t)&l+1/(4t)\\
 C&T-1/t&T+1/t
\end{array}                                                         \tag{5}

$$
The last row follows also from the two norm-one identities. The estimates follow from Taylor's theorem for the two fixed algebraic functions in $1/t$ on a sufficiently small absolute interval. All finitely many smaller $t$'s can be covered by the effective fixed-field integral bound in the cubic regulator theorem, or by the same linear-forms bound with a basis of their individual unit groups.

## A preliminary bound for the exponents

By (5) the two units are independent for large $t$, and their logarithmic lattice in $U$ has two singular values comparable to $T$, using for example the coordinates $A,B$. Let $I=[U:\langle U_+,U_-\rangle]$. Then $I\ll T^2$, effectively and absolutely. Indeed the covolume of the displayed units is $O(T^2)$, and that of $U$ is bounded below by an absolute positive constant: any nontrivial cubic unit has logarithmic height bounded away from zero in degree three, so disjoint disks around a rank-two unit lattice give the positive lower bound. The height gap is effective by bounded-degree polynomial enumeration below a fixed height threshold. The norm-one group has no nontrivial torsion.
Write

$$
                  w^I=U_+^a U_-^b,\qquad P=|a|+|b|>0.

$$
For $M$ large the three logarithms of $|w|$ have largest absolute value comparable to $H$, by (3), (4) and the norm. Therefore, uniformly,

$$
                             P/I\asymp H/T .                         \tag{6}

$$

We first show $H,I,P\ll(2+T)^C$ with an absolute effective $C$. For the pair in (4), $I\log|w_i/w_j|$ is a nonzero real linear form in the logarithms of the positive algebraic numbers $|U_{+,i}/U_{+,j}|$, $|U_{-,i}/U_{-,j}|$. Their degree is at most six in the normal closure and their heights are $O(T)$, as follows either from the polynomial or from (5). The Baker–Wüstholz bound gives

$$
 H\ll \log(2I)+T^2\log(2+P).

$$
If an argument equals one or a coefficient is zero, remove that term. The nonzero linear form has absolute value $O(I/M)$ by (4). Together with (6) and $I\ll T^2$, this gives $H\ll T^2\log(2+T)$ and in particular the asserted polynomial bound. We use the published linear-forms inequality in the normalization recorded in [the cubic regulator theorem, §2](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md). Its degree, number of arguments and heights will be indicated again in both subsequent applications.

## The three leading relations

For a pair of rows of (5), multiply the difference of the first column by $a$ and that of the second column by $b$. The resulting $I\log|w_i/w_j|$ has a leading term $L$ and next term $C_1/t$, with error $O(P/t^2)$:

$$
\begin{array}{c|cc}
 \{i,j\}&L&C_1\\ \hline
 AB &(a-b)(T+2l)&-3(a+b)/2\\
 AC &-(a+2b)T+(a-b)l&3(a-3b)/4\\
 BC &-(2a+b)T+(-a+b)l&3(3a-b)/4 .
\end{array}                                                        \tag{7}

$$
If $L\ne0$, express $T=\sum_{q\in\mathcal S}v_q(t)\log q$. This is a linear form in logarithms of fixed rational primes from $\mathcal S\cup\{2\}$ with integral coefficients $O(P(1+T))$, after collecting the coefficient of two. All those arguments have fixed heights. Baker–Wüstholz and the preliminary polynomial bound give $|L|\gg_{\mathcal S}(2+T)^{-C_{\mathcal S}}$. On the other hand (4), (7) give $|L|\ll I/M+P/t$. For large $t$, the second term is smaller than half of the lower bound; thus $M\ll_{\mathcal S}(2+T)^{C'_{\mathcal S}}$, as required on the small branch of (1).

Suppose $L=0$ and the closest pair is $AB$. Then $a=b$, so $w$ and $w_R$ lie in the same rational line of the free group $U$. Their two contents are each 1 or 3. Thus the rational multiple relating their exponent vectors is among $\pm1,\pm3,\pm1/3$. A negative multiple makes the $C$-embedding the largest in absolute value for large $t$, since $|w_{R,C}|\asymp t^{-2}$, while both $|w_{R,A}|$ and $|w_{R,B}|$ are comparable to $t$. This conflicts with the chosen pair. A positive multiple three would give $w=w_R^3$, and a positive multiple $1/3$ would give $w^3=w_R$. Newton's identities applied to (3) give

$$
                   \mathrm{Tr}(w^3)=3+9J/256

$$
and likewise for $w_R$ and $J_R>0$. Both cubing possibilities are inconsistent with trace three. Hence $w=w_R$, so $J=256t^2$.

It remains to handle $L=0$ with the $AC$ or $BC$ pair. If $t$ has an odd prime divisor, $\log t,\log2$ are independent over $\mathbf Q$; both coefficients of the corresponding form in (7) must vanish, giving $a=b=0$. Thus $t=2^n$. We prove that these pairs with $L=0$ allow no unbounded $M,t$. Bounded $M$ and bounded $t$ have already been covered.

Consider $AC$. The exact leading relation is $a(1-1/n)=-b(2+1/n)$. For large $n$, $a,b$ have opposite signs, so $|a-3b|\asymp P$. Equations (4), (7) now give

$$
      \frac Mt=R_0(1+O(M^{-1}+t^{-1})),\qquad R_0=\frac{4I}{|a-3b|}.
                                                                         \tag{8}

$$
In particular $MH/(tT)\asymp1$ by (6), which first gives $H\asymp T$ and then $M\asymp t,\ H=2T+O(1)$. For the first assertion one can take logarithms: $\log M+\log H=T+\log T+O(1)$, and $\log M=H/2-\log16$. It follows that $P/I\asymp1$. The individual $A$ and $C$ rows of (5), using $\log|w_A|=\log M+O(1/M)$ and the same for $C$, now give

$$
                 b/I=-1+O(1/T),\qquad a/I=2+O(1/T).

$$
Hence $R_0=4/5+O(1/T)$; in particular, for sufficiently large $t$, it is a positive rational number strictly between $1/2$ and $1$, in an interval separated from both endpoints. Expressing the $A$ row using $T=n\log2$ and comparing with the logarithm of (8) yields

$$
 \left|(a-b-nb-nI)\log2-I\log R_0\right|\ll I/t.                     \tag{9}

$$
The coefficients have magnitude bounded by a fixed power of $T$, and $h(R_0)\ll\log(2+T)$ since its numerator and denominator are $O(I+P)$. If the form is nonzero, Baker–Wüstholz for these two rational positive arguments gives a lower bound $\exp(-C\log^2(2+T))$. This exceeds the right hand side of (9) for all sufficiently large $t$. If the form is zero, then $R_0^I$ is an integral power of two. Unique factorization in $\mathbf Q^\times$ implies that $R_0$ is itself an integral power of two, which the interval excludes. All constants here are effective. For $BC$, interchange $a,b$ in this calculation and use the $B$ row: the leading relation is the same after the swap, the sign of the next coefficient is reversed, and the absolute counterpart of (8) is $R_0=4I/|3a-b|$. The bounds and the final form (9) with the swapped coefficients follow unchanged. This proves (1), including powers of two in the smooth parameter.

Finally [R1838 (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) gives $N/d_T\ll1+H+\log d_T$. Here $d_T\le2^{\omega(N)}\le N^{\log2/\log41}$; thus for large $N$ the term $O(\log d_T)$ is absorbed on the left. This proves (2), with effective constants. For the noncanonical branch, the same argument gives $|\operatorname{disc}k|\ll_{\mathcal S}(\log(2t))^{C_{\mathcal S}}$, where $k=\mathbf Q(\sqrt{4t^2-27})$: its positive odd fundamental discriminant divides the nonzero integer $J-1728$. Thus a field exceeding that threshold admits only the canonical integral invariant under the stated dyadic condition. The parameter and the field may both grow; the constants here depend on the fixed set of primes, and the argument gives no uniform bound for arbitrary moving $\mathcal S$ or nonintegral $J$.

## Effective uniqueness of the integral invariant and of the parameter

Under the hypotheses of (1), there is an effectively computable $t_0(\mathcal S)$ such that

$$
              t>t_0(\mathcal S)\quad\Longrightarrow\quad J=256t^2.     \tag{10}

$$
For $J\ne256t^2$, the three quantities $t,H,N$ are all effectively bounded in terms of $\mathcal S$ alone. In particular this bounds every isolated first-layer prime on the noncanonical branch without requiring it to divide $t$. For $J=256t^2$ the logarithmic level bound of (2) still applies.

Write $T=\log t$, and retain $I,a,b,P$ from (5)–(7). On the noncanonical branch (1) gives $H\ll_{\mathcal S}\log(2+T)$. We can assume $t$ large. We do not require $M$ to tend to infinity. From (3) the absolute logarithms of all three real conjugates of $w$ are $O(1+H)$, since $w$ is an algebraic unit and both (3) and its reversed polynomial have coefficients of size $O(1+|J|)$. The two singular values for rows $A,B$ in (5) are comparable to $T$. Taking logarithms of $w^I=U_+^aU_-^b$ therefore gives $P\ll I(1+H)/T$, including bounded $H$. In particular $I,P\ll_{\mathcal S}(2+T)^C$, using $I\ll T^2$.

This time use one embedding, keeping its actual unit as an argument of the logarithmic form. The $A$ row of (5) gives

$$
 \Lambda=I\log|w_A|-(a-b)\log2+b\log t,\qquad
             |\Lambda|\ll P/t.                                      \tag{11}

$$
If $\Lambda=0$, then $|w_A|^I=2^{a-b}t^{-b}$ is rational. The embedding is real, so $w_A^I$ and therefore $w^I$ are rational. Its rational norm from the cubic is one, hence $w^I=1$. The norm-one unit group is torsion free, and substituting $w=1$ into (3) would give $J=0$. Consequently (11) is a nonzero form.

Expand $\log t=\sum_{r\in\mathcal S}v_r(t)\log r$ and collect repeated rational primes, including 2. The fixed positive rational arguments have heights bounded in terms of $\mathcal S$. The one moving argument $|w_A|$ has degree at most three and $h(|w_A|)\ll1+H\ll_{\mathcal S}\log(2+T)$, by (3) or by the three unit conjugates. All coefficients are integers of size $O_{\mathcal S}((2+T)^C)$, since $v_r(t)\le T/\log2$. Thus the same effective Baker–Wüstholz inequality used above gives

$$
  \log|\Lambda|\ \ge -C_{\mathcal S}\bigl(\log(2+T)\bigr)^2 .

$$
By (11) its upper bound is $-T+O_{\mathcal S}(\log(2+T))$. Comparing the two bounds puts an effective upper bound depending only on $\mathcal S$ on $T$. Equation (1) then bounds $H$ effectively. Finally $N/d_T\ll1+H+\log d_T$ and $d_T\le N^{\log2/\log41}$ bound $N$ effectively as well. This proves (10) and the assertion on the whole exceptional level.

There is a field-parameter consequence with just one smooth parameter. For any positive integer $s$, let $F_s=\mathbf Q(\theta_s)$, $\theta_s^3+s\theta_s^2-s=0$. Suppose $F_s\simeq F_t$ for $t$ as in the first paragraph of this article. Then

$$
   s=t\qquad\text{or}\qquad \max(s,t)\le C_{\mathcal S}

$$
with an effective constant and no condition on the prime divisors of $s$. Indeed $s=1,2$ give negative polynomial discriminant $s^2(4s^2-27)$, and $s=3$ gives square discriminant. None can yield our totally real non-Galois cubic. The polynomials for positive integral $s$ are irreducible: an integral root $r$ would give $s(1-r^2)=r^3$, with $\gcd(r,1-r^2)=1$; neither $r=0,\pm1$ nor $|r|\ge2$ can satisfy it. For $s\ge4$ an isomorphism identifies the integral conjugate of $w_s=(1-\theta_s^2)^{-1}$ with a norm-one unit of $F_t$ having trace three, signs $+,-,-$, and the equation (3) with $J_s=256s^2$. Its content is 1 or 3 by the real trace lemma used above. These algebraic properties of the mark suffice for (1) and (10), independently of any exceptional representation or of a CM hypothesis for the auxiliary canonical curve. If $s\ne t$, (10) bounds $t$ and (1) bounds $2\log(16s)$, since $J_s\ne256t^2$. If one allows a negative parameter, $\theta_{-s}=-\theta_s$ identifies the fields, so the uniqueness statement then concerns the absolute value of the parameter.


## Moving prime support with bounded cardinality

The constants in the preceding argument can also be tracked when the primes dividing $t$ vary. Fix an integer $r\ge1$, assume $\omega(t)\le r$, and put

$$
 T=\log t,\qquad
 Q_t=\prod_{q\mid 2t}\max(1,\log q),\qquad L_t=\log(2+Q_t).

$$
Retain the actual-field, integrality and dyadic hypotheses of the first paragraph, but impose no fixed set of primes on $t$. There are effective constants depending only on $r$ such that, if $J\ne256t^2$,

$$
 T\ll_r Q_t^2L_t^2,\qquad
 H\ll_r Q_t^2L_t^3,\qquad
 \frac N{d_T}\ll_r Q_t^2L_t^3.                                    \tag{12}

$$
In particular $T>C_rQ_t^2L_t^2$ forces the canonical invariant. This allows the prime support to move.

Here and below constants may be increased to cover an absolute bounded interval of $t$, using the effective fixed-field bound already used above. The preliminary estimate $H\ll T^2\log(2+T)$, and hence the polynomial bounds for $I,P$, were absolute and did not use the prime support. If $H$ is bounded absolutely, the strictly nonzero form (11), whose one moving argument now has bounded height, gives $T\ll_r Q_t\log(2+T)$ directly by Baker–Wüstholz. Elementary inversion proves the first bound in (12), and its height bound is immediate. This includes bounded $M$.

Otherwise choose the closest pair as before. The zero leading forms in (7) are already handled: $AB$ gives the canonical invariant, and $AC,BC$ allow only the pure-two case, which was bounded by an absolute effective constant. In the remaining case $L\ne0$. On expanding $\log t$ into rational-prime logarithms, there are at most $r+1$ arguments. Their logarithmic-height product in Baker–Wüstholz is bounded by a constant depending only on $r$ times $Q_t$. The degree is one and the integer coefficients have absolute polynomial size in $2+T$. Thus, uniformly in the primes,

$$
 |L|\ge \exp\{-C_rQ_t\log(2+T)\}.                                  \tag{13}

$$

First consider $T\le A_rQ_t\log(2+T)$, with an effective constant $A_r$ chosen sufficiently large. Elementary inversion gives $T\ll_r Q_tL_t$. The preliminary estimate then gives $H\ll_r Q_t^2L_t^3$, which is the second bound in (12). In this case the first bound in (12) is also immediate.

In the complementary case the choice of $A_r$, and the absolute polynomial bound on $P$, ensure

$$
 P/t\le \tfrac12\exp\{-C_rQ_t\log(2+T)\}.

$$
Comparison of (13) with $|L|\ll I/M+P/t$ gives

$$
                         H\ll_r Q_t\log(2+T).                       \tag{14}

$$
Use the strictly nonzero form $\Lambda$ in (11). It has the same rational-prime arguments, together with $|w_A|$, of degree at most three and height $O(1+H)$. All its coefficients still have absolute polynomial size in $2+T$. Baker–Wüstholz gives

$$
 \log|\Lambda|\ge-C_rQ_t(1+H)\log(2+T)
                  \ge-C'_rQ_t^2\bigl(\log(2+T)\bigr)^2.

$$
Its upper bound from (11) is $-T+O(\log(2+T))$. Therefore

$$
 T\ll_r Q_t^2\bigl(\log(2+T)\bigr)^2
          \quad\Longrightarrow\quad T\ll_r Q_t^2L_t^2.

$$
The implication is the elementary inversion of $x\le A\log^2(2+x)$, namely $x\ll A\log^2(2+A)$ for $A\ge1$. Equation (14) now gives the stronger $H\ll_r Q_tL_t$ in this complementary case. Together with the first case it proves the two height and parameter claims in (12). The bound for $N/d_T$ again follows from R1838, absorbing $\log d_T$ exactly as before.

For a single moving prime $q$, take $t=q^n$. On the noncanonical branch, (12) gives

$$
 n\ll \log(2q)\bigl(\log\log(3q)\bigr)^2,\qquad
 p^{a_p}\ll \bigl(\log(2q)\bigr)^2
                       \bigl(\log\log(3q)\bigr)^3                 \tag{15}

$$
for every actual attained prime-power level of the original curve. Both constants are absolute and effective. Thus, if the original coefficient prime itself is $p=q$, it is absolutely bounded on this noncanonical branch, for every exponent $n$. This assertion does not require $3\nmid n$, nor a positive coefficient contact; for odd $q$ the dyadic premise is automatic.

More generally, for any fixed $r$ and real $B>0$, a noncanonical original exceptional prime $p$ is effectively bounded in terms of $r,B$ if

$$
             \omega(t)\le r,\qquad \max_{q\mid t}q\le p^B.

$$
Indeed $Q_t\ll_{r,B}(\log p)^r$, so (12) with a single level gives
$p\ll_{r,B}(\log p)^{2r}(\log\log(3p))^3$, which bounds $p$. The prime need not divide $t$. These statements leave the canonical invariant $256t^2$, unbounded numbers of prime factors, and nonintegral original invariants untreated.
