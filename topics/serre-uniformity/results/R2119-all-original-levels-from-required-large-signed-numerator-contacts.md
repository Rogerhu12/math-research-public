# A bound for every original level from the required signed numerator contacts

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。global 冻结源 `375c403e84c32b9244bbdcab18435f4e37599776`（13749字符）；root 全文独立复核，并逐字核对 R2053 和 wild-three 母式的原假设。结论给所述子族的全部原始层有效绝对界；主问题的其余曲线仍未处理完。

Use [the local-character contact theorem](R2119-a-common-list-for-all-cm-contacts-with-different-actual-local-characters.md) for the reference of invariant zero. Its estimate (5), for any attained $L=p^a$, bounds the entire mass $\sum_{\chi_{K,q}\ne\chi_{-3,q}} v_q^+(J)\log q$ by $\{(1+1/p)\sqrt2/3+\eta\}H$ above an effective absolute threshold for each fixed $\eta>0$. Here $K$ is the actual Cartan field and $H=h(J)$. No bound on the contact prime or on its valuation is required.

## A discrepancy without specifying the Cartan field

Write $J=A/D$ in lowest terms with $D>0$ and assume $(AD,6)=1$. Either real sign and arbitrary denominator support are allowed. Put

$$
       {\cal T}=\{q\ge5:q\mid A,\ v_q(A)\equiv3\bmod6\},\qquad
       H=\log\max(|A|,D).

$$
For each actual $L=p^a$, $p>37$, the true pole conditions put $D\equiv\eta_D\bmod L$ for a sign $\eta_D$. Whenever $\eta_D\ne (A/3)$, where the latter is the signed quadratic symbol modulo 3, there is $q\in{\cal T}$, $q\ne p$, with $\chi_K(q)\chi_{-3}(q)=-1$. In view of (5), for every $\eta>0$ and every sufficiently large such $L$,

$$
        \min_{q\in{\cal T}} v_q(A)\log q
             \le \{(1+1/p)\sqrt2/3+\eta\}H.                         \tag{7}

$$
One can take the minimum over just the actual disagreements. The threshold is effective and absolute for a fixed $\eta$. This is an upper bound for the size of an individual *required* discrepancy, in addition to the earlier signed-product identity which guarantees that a discrepancy occurs.

Here is the local calculation, a special case of [R2053, the signed numerator product](R2053-a-signed-numerator-product-for-every-original-cartan-field.md). Use $U=J/1728$, $M=\mathbf Q(\sqrt{-3})$, and any rational discriminant representative $d_K$ for $K$. At infinity the Hilbert factor is $\operatorname{sgn}(A)$, since $K$ is imaginary. At 2 and 3 the original residual invariant is an ordinary unit, so these two primes split in $K$. Indeed the potentially good special fibre has only scalar origin-fixing automorphisms; its inertia is projectively trivial and a Frobenius lift has, up to sign, the ordinary trace of a form of this fibre over the prime field. This trace is nonzero and has absolute value at most $2\sqrt3$; hence the actual Frobenius cannot belong to the trace-zero outer coset. These are the small-unit inputs of the cited signed-product theorem.

At a true pole $r$, $K$ is unramified and $v_rU=-v_r D$, giving the factor $\chi_K(r)^{v_rD}$. Moreover $r\equiv\chi_K(r)\bmod L$. Indeed a quadratic twist of the Tate representation has Frobenius eigenvalues $r,1$ up to simultaneous sign and preserves the primitive multiplicative line. A rotational multiplication in the unramified quadratic ring with a primitive rational eigenvector is scalar (the vector is a ring unit). This gives $r=1\bmod L$ in the inner case. In the outer case trace zero gives $r=-1\bmod L$. Thus $\eta_D=\prod_{r\mid D}\chi_K(r)^{v_rD}$, with empty product 1. Away from $6p$ an odd ramified Cartan place can only be a positive $1728$-contact: in potential good reduction the nontrivial projective inertia outside the Cartan has order two, which requires geometric inertia of order four (determinant one); the order-three quotient of inertia at $j=0$ is rotational. At such a $1728$-contact $U\in1+q\mathbf Z_q$ is a square. At $p$ the actual Cartan field is unramified. In particular all $q\mid A$ are unramified in $K$; at all other unramified places outside $6D$ the Hilbert factor of a unit $U$ is 1. Hilbert reciprocity for $(d_K,U)$ now gives

$$
                 \prod_{q\mid A}\chi_K(q)^{v_qA}=\operatorname{sgn}(A)\eta_D.

$$
The corresponding product for $M$ is the nontrivial character modulo three evaluated at $|A|$. Since $(-1/3)=-1$, the product of the discrepancies is exactly $\eta_D(A/3)$. If this is negative, some prime with **odd** $v_q A$ gives opposite signs. If $q\ne p$ and $3\nmid v_q A$, the corresponding tame inertia at $q\ge5$ acts by an actual element of projective order three in the nonsplit rotations. On this cyclic group Frobenius acts by the $q$-power map. Elements of the Cartan centralize it and the outer coset inverts it. Thus $\chi_K(q)=\chi_M(q)$. This argument only tests a generator of order three and works at the first layer. If $q=p\mid A$, the actual potential supersingular reduction has invariant zero, forcing $p\equiv2\bmod3$; $K_p$ and $M_p$ are then both the unramified quadratic field. Consequently when the two signs are opposite at least one discrepancy has $q\ne p$ and valuation $3\bmod6$. It contributes its entire $v_q A\log q$ to (5), which proves (7).

In particular, if **every** $q\in{\cal T}$ carries at least $0.49H$, all sufficiently large attained prime powers on this curve satisfy $D\equiv(A/3)\bmod p^a$; their entire product divides $D-(A/3)$ by the CRT. When $D$ is a square and $A\equiv2\bmod3$, the true pole signs have $\eta_D=1$, and all actual levels have effectively bounded product with an absolute constant. This includes empty ${\cal T}$, when the signed-product condition already rules out an opposite sign at any layer. For nonempty ${\cal T}$ and an opposite sign use $(42/41)\sqrt2/3<0.49$, choose $\eta$ less than the gap and take the lcm of all prime powers up to the resulting bound. More generally any fixed threshold strictly exceeding $(42/41)\sqrt2/3$ works with its corresponding effective constant. No congruence condition on the exceptional coefficient, assumed Cartan field, bound on powers at the poles, or integrality is needed.

For example choose distinct primes $q_1\equiv23\bmod24$ and $q_2\equiv1\bmod24$, with $\min(\log q_1,\log q_2)\ge0.49\log(q_1q_2)$. For a positive odd integer $e$ take

$$
           A=(q_1q_2)^{3e},\qquad D\text{ any positive square},
           \quad (D,6A)=1,\quad 1728D<A .

$$
For example 71 and 73 satisfy the displayed prime and proportion conditions, and any one allowed pair already gives infinitely many invariants by letting the odd integer $e$ grow. The bound is independent of the chosen prime pair. Here $H=\log A$ and the two complete prime powers of $A$ each pay the stated mass. Thus the absolute product bound holds, even though both exponents are multiples of three and the ordinary/nonordinary alternatives for a sign discrepancy can occur at different candidate primes. The same argument works with just one possible mismatch and arbitrarily many other numerator primes: take $A=q^{3e}u^6$, with $q\equiv23\bmod24$, $e$ odd, $(6q,u)=1$, $u^2\le q^e$, and $D$ as above. Then ${\cal T}=\{q\}$ and $v_qA\log q\ge H/2$. One may choose $u^2$ comparable with $q^e$, so an individual dominating contact of nearly the *whole* height is not an assumption of this result.

These are families of source invariants subject to a uniformity theorem, not assertions that any member has an exceptional prime. They also allow genuine large-pole depths: for any trial prime $P>37$, one may choose a prime $r\equiv1\bmod P$ prime to $6A$, take $D=r^{2P}$, and then increase the odd exponent in $A$ until $A>1728D$. The valuation of this original denominator and $r^2-1$ then both pass the elementary divisibility tests for $P$. The effective level conclusion comes from (7); this local observation does not assert simultaneous global realizability. The old single-prime bound at $j=0$ has coefficient $(1+1/p)2\sqrt2/3$, and the old cubic inertia bound concerned depths not divisible by three. Neither quantitative input on its own supplies (7) at these nearly half-height cubic contacts.

The same upper bound on a mandatory discrepancy uses the full dyadic range of R2053: $3\nmid AD$ and $v_2J=0$ or $v_2J>0$ not divisible by three. Its equation (1) is already an equality of integer signs before the displayed residual congruence. Together with the Tate argument above this gives (7) and the conclusions about $D-(A/3)$ with these dyadic hypotheses unchanged. Under the wild-three hypothesis and the same dyadic assumptions $v_2J=0$ or $v_2J>0$ with $3\nmid v_2J$ in [the wild-three sign theorem](R2119-wild-cubic-inertia-at-three-and-the-signs-of-original-poles.md), its equation (1) instead has $\eta_D=(D/3)(\chi_K\chi_M)({\textstyle\prod_{q\in{\cal T}}}q)$. If every $q\in{\cal T}$ has weight at least $0.49H$, (5) gives $\eta_D=(D/3)$ for every sufficiently large actual layer. Hence the same congruences at the odd-order poles as in its (1)–(2) hold for these layers even with nonempty ${\cal T}$. Outside those dyadic rows the more general wild-three formula has an additional dyadic sign, and that sign is not discarded here. The residue tests of its final two sections and the ordinary lower bound $q\ge p^2/4$ in R2053 are local tests at a disagreement. They do not give the upper mass bound (7) without the local-character contact theorem.

## A test on the original numerator for coefficients $p\equiv1\bmod4$

Here $J=A/D$ may have any sign, and $D>0$ need not be square. Set

$$
        T=A-1728D,\qquad \epsilon=-\operatorname{sign}(T).

$$
For an actual $p>37$, $p\equiv1\bmod4$, the actual field has squareclass

$$
                  K=\mathbf Q\big(\sqrt{\kappa\epsilon T}\big),
                 \qquad \kappa\in\{1,2\}.                             \tag{8}

$$
One has $\kappa=1$ if $A$ is odd or $p\equiv5\bmod8$. The choice is a single global value.

We spell out the extension of the $p\equiv1\bmod12$ field calculation in [the three rational CM contacts theorem](R2119-three-rational-cm-contacts-and-original-numerators-of-square-classes-five-and-ten.md). At an odd $q\ne p$ of potentially good reduction, the finite geometric inertia acts through the special fibre automorphisms. Its elements have orders $1,2,3,4,6$, including at residue characteristic three. Indeed at $j=0$ in characteristic three a model $y^2=x^3-x$ has origin-fixing transformations $x\mapsto u^2x+r,\ y\mapsto u^3y$ with $u^4=1,\ r^3=r$; elements with $u^2=-1$ square to $-I$, and the other elements have order dividing 6. At other odd primes these orders follow from the usual automorphisms of a short Weierstrass equation. The action on the Tate modules for auxiliary primes distinct from $q$ has the same geometric orders by good reduction. On $E[p]$ there is also no loss since $p>37$. At this inertia the determinant is one. An outer element of determinant one in the actual nonsplit normalizer squares to $-I$ and has order four. Conversely a geometric element of order four cannot be in the norm-one Cartan since $4\nmid p+1$. On $E[2]$ an element of order four acts by an involution permuting the three nonzero points with sign $-1$: if it acted as $I\bmod2$, its square on the 2-adic lattice would be $I\bmod4$, contrary to its square being $-I$. The elements of orders one and two act trivially there; elements of orders three and six have permutation sign $+1$ since their cubes have trivial action modulo two. Thus on odd potentially good inertia the Cartan sign and the sign of the two-division discriminant agree, including at $q=3$. In particular no assumption $p\equiv1\bmod3$ is needed for (8).

The two-division discriminant has squareclass $J-1728$, and at these integral places $D$ is a unit, so its ramification parity is $v_qT\bmod2$. At any true pole the Cartan field is unramified and $T$ is a unit. At $p$ the original Cartan field is unramified, with potential supersingular reduction. The invariant 1728 is ordinary for $p\equiv1\bmod4$, so $p\nmid T$. This determines the odd support of the quadratic discriminant in (8); its sign follows from $K$ imaginary, and the remaining squareclass choice is multiplication by 2. If $A$ is odd there is no pole at 2 (by the original Tate condition), so $D$ and $T$ are odd. The ordinary unit at 2 makes $K$ unramified there, which excludes $\kappa=2$. To obtain the other specified choice, at $p$ any $\mathbf F_p$-form with the actual supersingular residue invariant has $p+1\equiv2\bmod4$ points. It has precisely one nonzero rational two-point, so $J-1728$ is a nonsquare mod $p$ (here $J-1728$ is nonzero, also when $J=0\bmod p$). Every pole prime is $\pm1\bmod p$ and hence a square modulo $p$. Thus $D$ is a square modulo $p$; both possible rational signs are also squares. Consequently $(\epsilon T/p)=-1$. When $p\equiv5\bmod8$, $(2/p)=-1$ and the second candidate in (8) is split at $p$, whereas $K$ is inert. This proves the choice.

At every $q\ge5$ dividing $A$, (8) and $T\equiv-1728D\bmod q$ give

$$
                     (\chi_K\chi_M)(q)=(\kappa\epsilon D/q).

$$
At $q=2,3$ with $v_qA>v_q(1728)+2v_q(2)$ the same quadratic-character identity holds in its local squareclass sense, since $T/(-1728D)=1-J/1728$ is a square in $\mathbf Q_q$. Discarding the smaller valuations at these two primes costs at most $8\log2+3\log3$. For $h=1,2$ define the integer-weight sum

$$
       W_h=\sum_{\substack{q\mid A\\h\epsilon D\notin\mathbf Q_q^{\times2}}}
                         v_qA\log q .

$$
Then the true $\kappa$ in (8) satisfies, for every sufficiently large $L=p^a$,

$$
              W_\kappa\le \{(1+1/p)\sqrt2/3+\eta\}H+8\log2+3\log3.    \tag{9}

$$
In the undetermined case $\min(W_1,W_2)$ gives a test without advance knowledge of $K$. In the two specified cases in (8) one uses $W_1$ without a minimum. For instance when $J>1728,\ D$ is a square and $A$ is odd, all prime powers $q^{v_q A}$ at $q\equiv3\bmod4$, including 3, contribute to $W_1$. As $H=\log A$ in this example, the prime powers supported on primes $1\bmod4$ must together carry at least $\{1-(1+1/p)\sqrt2/3-\eta\}H-O(1)$ log weight. Here the ordinary and supersingular possibilities at $q$ have both been retained.