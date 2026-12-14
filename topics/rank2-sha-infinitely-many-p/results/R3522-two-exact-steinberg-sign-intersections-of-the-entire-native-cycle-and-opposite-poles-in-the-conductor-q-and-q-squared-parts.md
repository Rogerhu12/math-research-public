# R3522 — Two exact Steinberg-sign intersections of the entire native cycle and opposite poles in the conductor q and q-squared parts

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-exact-steinberg-sign-intersections-of-the-entire-native-cycle-and-opposite-poles-in-the-conductor-q-and-q-squared-parts.md)。以下保留全部证明正文。

# Two exact Steinberg-sign intersections of the entire native cycle and opposite poles in the conductor q and q-squared parts

Let $X=X_0(32)$ have form $k$, let $\chi=(\,\cdot\,/41)$, and set $Z=X_0(32q)$ and $Y=X_0(32q^2)$. Use the integral absolute cycle of the [two fixed endpoints](../notes/2026-12-14-the-original-complete-cusp-cycle-on-the-two-line-curve-with-a-fixed-rank-zero-endpoint-and-an-integral-comparison-at-every-good-depth.md),
$$
 A=\sum_{a\bmod 41q}^{*}\chi(a)\widetilde w(a\bmod q)
                 \{\infty,a/(41q)\}\ \in H_1(Y,\mathbf Z).
$$
The star restricts to units. The even integer lifts of $w(v)=\binom{j(v)}2$ sum to zero over $\mathbf F_q^\times$, where $j:\mathbf F_q^\times\twoheadrightarrow\mathbf Z/M$, $M=p^a$, $p$ odd. Write $\alpha,\beta:Y\to Z$ for $z\mapsto z,qz$ and $A_Z=\alpha_*A$. Then $\beta_*A=0$ integrally. The further identity degeneracy $Z\to X$ reads the original second coefficient of $k\otimes\chi$ on $A_Z$, up to the fixed period normalization modulo $M$.

At every depth for every sufficiently large $p$ split in $\mathbf Q(i)$, take $q$ with the original unit two-point Kummer marking on $E_{41}$, $q\equiv1\bmod960$, $\chi(q)=-1$, and all primes $\ell\le820$ having $j(\ell)=0$ except $j(197)=x$, a prescribed unit. Such $q$ have positive marked density. The original torsion condition gives $a_q(k)=-2\bmod M$. The partial Atkin–Lehner at $q$ on $Z$ will be denoted by $W$. There is one fixed finite integral cusp cycle $R$ at level $Z$, new at $q$, with the exact two congruences
$$
                 A_Z\cdot R_+=x^2,\qquad A_Z\cdot R_-=x
                              \quad(\bmod M),\qquad R_\pm=(R\pm WR)/2 . \tag{1}
$$
For the symmetrized quadratic weight $j^2/2$, the two readings become $x^2,0$, with the same native elliptic coordinate. In particular the actual $W=+1$ new sign, whose residual Steinberg trace is compatible with that of $k$ on this branch, has a unit intersection with the full original quadratic cycle. This statement specifies the local sign; it does not assert that the new test is localized at the original system at all good primes.

Place the same fixed cusp cycle directly on $Y$, writing it $R^Y$. Let $\Pi_{\rm old}$ denote orthogonal projection over $\mathbf Q$ onto the sum of the two level-$32q$ degeneracy images, and $\Pi_{\rm new}=1-\Pi_{\rm old}$, i.e. new of conductor exponent two at $q$ with the old level at 2 allowed. The elliptic level-32 part of $R^Y$ is zero. The exact scaled contributions satisfy
$$
 (q-1)(A\cdot\Pi_{\rm old}R^Y)= x^2,\qquad
 (q-1)(A\cdot\Pi_{\rm new}R^Y)=-x^2\quad(\bmod M).                  \tag{2}
$$
Each individual rational intersection has denominator of exact $p$-adic valuation $v_p(q-1)$. The complete intersection $A\cdot R^Y$ is zero modulo $M$. These conclusions concern $A$ itself rather than an unspecified translate or an ambient discriminant. They separate the two new-level contributions left together in the [whole-surface Bernoulli comparison](../notes/2026-12-14-an-independent-unit-intersection-of-the-entire-native-tame-cycle-and-its-exact-elliptic-and-prym-components-on-the-two-line-curve.md).

## The reference belongs to the genuine q-new part

For $\gamma(r)=\{\infty,r\}$ and complex conjugation $\iota$, put
$$
 R=(1-\iota)\left(2\gamma(1/12)+2\gamma(5/12)+
             \sum_{v\in\{1,9,13,17\}}\gamma(v/20)\right).           \tag{3}
$$
This is an integral absolute cycle on $Z$ and on $Y$. All terminal cusps have old denominator gcd four and denominator prime to $q$. At the old cusp of denominator four the invariant for a primitive $(v,4d)$ is $vd\bmod4$. Both twelfth-denominator paths end at parameter three; all four twentieth-denominator paths end at parameter one. Conjugation exchanges these parameters, and each has total mass four. The starts cancel as well.

Both degeneracies $d_0,d_1:Z\to X$ read the same class on (3), since $q=1\bmod60$. This class is zero. For the modular integral $F(u)$ of $k$ from $\infty$ to $u$ the prime-three relation gives
$$
 F(1/12)+F(5/12)=a_3(k)F(1/4)-2F(3/4)=2F(1/4).
$$
Here $a_3(k)=0$ and $F(3/4)=-F(1/4)$ by the half-translation on $X$. At five the four twentieth-denominator terms sum to $(a_5(k)-2)F(1/4)=-4F(1/4)$. Indeed the good Hecke formula sums all five lifts of $1/4$ and one removes the term $5/20$. The coefficient $a_5(k)=-2$ follows also by counting the eight points of $y^2=x^3-x$ over $\mathbf F_5$. Thus the full old elliptic period vanishes. Since $X$ has genus one this detects the absolute class. The conjugation operation in (3) preserves the vanishing. This proves that $R$ is in the common kernel of the two old pushforwards. It lies in the connected $q$-new homology over $\mathbf Z$, since a homology class mapping to zero lifts to the connected kernel of the torus homomorphism.

## The contribution at the common initial cusp

We use the complex orientation and the ordered intersection in (1). At $\infty$ the outgoing ray of $\gamma(r)$ has angle $2\pi r$. For absolute edge sums with no coincident ray the local intersection is minus the native weights times the cumulative test weights, as in the preceding whole-surface calculation. In (3) it is enough to use the odd fixed function
$$
 F_0(r)=\sum_{a\bmod41q}^{*}\chi(a) w(a\bmod q) B_1(a/(41q)-r),
                         \qquad B_1(z)=\{z\}-1/2 .
$$
Indeed cumulative step functions differ from the Bernoulli expressions only by affine terms which cancel using the two zero sums. Oddness in $r$ follows from evenness of the native weights and absence of a common ray. If $m=3$ or 5, $j(m)=0$ and the Bernoulli distribution relation followed by reindexing by $m$ gives
$$
                 \sum_{h=0}^{m-1} F_0((r+h)/m)=\chi(m)F_0(r).
$$
At $r=1/4$ use $\chi(3)=-1$, $\chi(5)=1$. The third twelfth-denominator term is $F_0(3/4)=-F_0(1/4)$, and the omitted fifth term is $F_0(5/20)=F_0(1/4)$. Thus each of the two clusters in (3) has zero initial-cusp contribution modulo $M$. The terminal cusps of the native paths have old gcd one and those of (3) have old gcd four, hence no common terminal cusp. On applying $W$ to (3) there is no common cusp at all: $W$ reverses whether the denominator contains $q$, while preserving the old cusp denominator type. The native initial and terminal cusps both have denominator divisible by $q$.

## All possible interior crossings at level 32q

Fix one test path $\gamma(v/s)$ from (3), with $s=12$ or $20$. The native path is vertical from $\infty$ to $a'/(41q)$, with $0<a'<41q$ a unit modulo $41q$. Consider first its interior intersections with translates of the test by matrices $\left(\begin{smallmatrix}a&b\\32qc&d\end{smallmatrix}\right)$ in $\Gamma_0(32q)$. If $c=0$ the two distinct verticals do not intersect. Taking $c>0$ accounts for simultaneous sign. Set
$$
 m=32c a'-41a,\qquad L=32qc v+d s .
$$
For the $W$-test the matrices form the coset $\left(\begin{smallmatrix}qa&b\\32qc&qd\end{smallmatrix}\right)$ with $qad-32cb=1$; here put
$$
 m=32c a'-41qa,\qquad L=32c v+d s .
$$
In either case a crossing requires
$$
                 -41s<mL<0,\qquad 32c\mid mL+41s,\qquad
                      h=(mL+41s)/(32c)>0.                            \tag{4}
$$
The inequality is exactly the condition that $a'/(41q)$ be strictly between the two endpoints of the translated test on the real line, by the determinant-one or determinant-$q$ formula. The divisibility follows from the respective determinant congruence modulo $32c$. If $L=0$ there is no crossing; the test is vertical and the previously distinguished cusp types exclude coincident arcs. The crossing sign is $-\operatorname{sgn}(L)$: the first tangent points down, while the oriented horizontal component of the second tangent has the sign of its second endpoint minus its first, namely $-\operatorname{sgn}(L)$.

In the ordinary case $a'\equiv h/L\bmod q$, by reducing $ad=1\bmod q$ in (4). In the $W$ case $a'\equiv m/(32c)\bmod q$. All these numerators and denominators have prime factors at most 820 since $c\le25$, $|mL|<820$. Also $41\nmid32c$, so in either case the old label has character $\chi(m/(32c))$. Given $c,m,L,v,s$, determine $d$ by the displayed formula for $L$. An ordinary crossing requires $d$ integral and coprime to $32qc$, and $md+41=0\bmod32c$. These conditions suffice for the cases below: choose the unique inverse $a$ of $d$ modulo $32qc$, then $a'=(41a+m)/(32c)$. In the $W$ case one needs $d$ integral and coprime to $32c$ and the same last congruence. Choose $a$ by $qad=1\bmod32c$ and put $a'=(41qa+m)/(32c)$. There is exactly one $a'$ modulo $41q$ in each case. Its unit conditions follow below from the displayed labels. Integral translations choose the representative in the open interval; they identify the underlying path on the quotient. This counts oriented path intersections with multiplicity, since a geodesic between two rational cusps has trivial orientation-preserving stabilizer in the projective group. On these modular curves there are no elliptic stabilizers.

The marking makes the weight vanish modulo $M$ unless 197 occurs in the new label. Write $L=4l$. For $s=12$, $|ml|<123$, $c\le15$, $h\le15$, so 197 cannot occur. For $s=20$, $|ml|<205$ and $8c\mid ml+205$. In the $W$ case this leaves $|m|=197$, $|l|=1$, $ml=-197$, $c=1$. In the ordinary case it leaves $|l|=197$, $|m|=1$, $ml=-197$, $c=1$. The four test numerators run through the four nonzero classes modulo five. Here are the four candidates; the values for ordinary $d$ are taken modulo 32, using $q=1\bmod20$.

| Test | $m$ | $l$ | $v$ | $d\bmod32$ | $md+41\bmod32$ |
|---|---:|---:|---:|---:|---:|
| $W$ | $-197$ | $1$ | $17$ | $-27$ | $16$ |
| $W$ | $197$ | $-1$ | $13$ | $-21$ | $0$ |
| ordinary | $-1$ | $197$ | $9$ | $25$ | $16$ |
| ordinary | $1$ | $-197$ | $1$ | $-41$ | $0$ |

The surviving ordinary $d$ is also prime to $q$, since $L=-788$ and $q>820$. Each surviving crossing is positive. The ordinary new label is $-1/788$, with $j=-x$, and its old character is $\chi(1/32)=1$. The $W$ new label is $197/32$, with $j=x$, and its old character is $\chi(197/32)=1$ because $197=33=-8\bmod41$ and $\chi(2)=\chi(-1)=1$. Conjugation reverses orientation and fixes $A_Z$, so taking $1-\iota$ doubles the answer. We have proved
$$
                 A_Z\cdot R=2\binom{-x}{2},\qquad
                 A_Z\cdot WR=2\binom{x}{2}\quad(\bmod M).
$$
Adding and subtracting gives (1). Averaging the native cycles for $j$ and $-j$ replaces $w$ by $j^2/2$ and proves its stated variant.

## The two conductor exponents upstairs

Both $\alpha_*R^Y$ and $\beta_*R^Y$ equal $R$ integrally since $q=1\bmod60$. The same cusp computation on $Y$ gives $A\cdot R^Y=0\bmod M$. Indeed the initial-cusp contribution still vanishes and there are no interior crossings: for $\left(\begin{smallmatrix}a&b\\32q^2 c&d\end{smallmatrix}\right)$ put $m=32q c a'-41a$, $L=32q^2 c v+ds$. An interior crossing would require $-41s<mL<0$ with $mL=-41s\bmod q$, impossible for $q>820$.

On the level-$q$ new part of $Z$ the Gram of $\alpha^!,\beta^!$ has diagonal $q$ and off-diagonal $U_q=-W$, which is self-adjoint there. The diagonal follows from the two covering degrees. For the off-diagonal use the standard $q$ upper-translation sheets at this step, giving $U_q$ or its adjoint. The sign identity follows from the level-one-step Hecke decomposition: for $d_0,d_1:Z\to X$, the operators satisfy $U_q+W=d_1^!d_{0,*}$ and $U_q^*+W=d_0^!d_{1,*}$. The $q$ upper-translation sheets of the first correspondence give $U_q$ and the one remaining sheet is the partial Fricke. The $q$-new part is killed by both right-hand compositions. Since the images of $R^Y$ on $Z$ are already $q$-new, its entire rational degeneracy projection is therefore
$$
             \Pi_{\rm old}R^Y=(\alpha^!+\beta^!)
                      \left(\frac{R_+}{q-1}+\frac{R_-}{q+1}\right).
$$
The Gram is nonsingular on these two copies, and the old elliptic images are orthogonal to them. Pairing with $A$, using $\beta_*A=0$ and (1), proves the first identity of (2). Subtracting from the whole-surface pairing proves the second. The scaled numerators are units, which proves the asserted exact denominator, including when $v_p(q-1)>a$. No reduction modulo $M$ is taken after dividing a congruence by $q-1$.

The same one-step identities also determine the $U_q$ action on the *unprojected* $A_Z$. We have $d_{1,*}A_Z=0$ integrally and hence $U_q^*A_Z=-WA_Z$, $U_q W A_Z=-A_Z$. In particular
$$
                (U_q-1)(1-W)A_Z=d_1^!d_{0,*}A_Z .
$$
Thus removing all $W=-1$ new systems by $U_q-1$ leaves precisely the transfer of the native elliptic reading. This uses no vanishing of lower moments in the whole homology.

Finally the bounded markings used here are simultaneous. Outside a fixed finite set of study primes the torsion field at $p$ over $\mathbf Q(i)$ is generated by the two $p$-inertia groups, and its point translation group is a $p$-group; use the original independent rational points. The old fixed cyclotomic conditions have prime-to-$p$ degree. At each rational prime $\ell\le820$, the original fixed curve has potentially good reduction; choose a fixed finite local extension giving good reduction. Its degree is prime to sufficiently large $p$. Over that field the $p^a$-torsion and divisions of the fixed points are unramified, since multiplication by $p^a$ is étale on the good abelian scheme. Thus the added $M$-radical of each such $\ell$ still has independent full tame inertia in its own coordinate, while the other radicals are unramified there over the base containing $\mu_M$. Chebotarev gives the indicated choices simultaneously with $q=1\bmod960$, nonsquare residue at 41, and the original marking. The earlier whole-surface unit involved a separate family of angular prescriptions. Neither family currently supplies a nonzero value of $d_{0,*}A_Z$ for infinitely many study primes.
