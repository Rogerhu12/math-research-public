# Every rational point has a denominator at each odd original pole on a rank-one width-six twist

Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM $E/\mathbf Q$ with rotation field $\mathbf Q(\sqrt{-3})$. Use one of the four original width-six rows

$$
 (p\bmod9,b)=(2,4p),\ (5,4p^2),\ (8,p),\ (8,p^2),
 \qquad [J]_3=[b]_3,\quad J=j(E).

$$
Put $d=\operatorname{sf}(-3(J-1728))$, $j=v_p b$, $H=h(J)$. Assume that the rational rank of the specific twist $C:y^2=x^3+d^3b^2$ is at most one. Write its rational finite points as

$$
                (x,y)=(dU,d^2V),\qquad dV^2=U^3+b^2 .                        \tag{1}

$$
The original point $R$ has $J=-1728U_R^3/b^2$; its construction and the absolute index bound $|n|\le(1/2+o(1))p$ in the rank-one case are recalled below. Let

$$
 S_{\rm odd}=\{q:v_qJ<0,\ 2\nmid v_qJ\},\qquad
 H_{\rm odd}=\sum_{q\in S_{\rm odd}}(-v_qJ)\log q.

$$
These are exactly the true poles dividing $d$. Every such prime is at least $2p-1$ and prime to $6b$. Assume $S_{\rm odd}\ne\varnothing$.

**All $p>37$.** Every rational solution of (1) has $v_qU<0$ at **every** $q\in S_{\rm odd}$. There is no lower bound on $p$ beyond $37$ in this exclusion. Thus one rational solution with $q$-integral $U$ excludes that pole on this rank-one original input. In particular this applies to any compulsory $q$ specified by the other invariants of the curve. At these primes the rational group is torsion-free of rank one, with generator $G$ and $R=nG$, and $\gcd(n,6)=1$.

**Exact depth.** With any specified generator, write a rational point $Q=mG\ne O$. Then for every $q\in S_{\rm odd}$

$$
             -v_q U(Q)={-v_qJ\over3}-2v_q(n)+2v_q(m).                         \tag{2}

$$
In particular when $|n|<p$ the common minimum of $-v_qU(Q)$ is $-v_qJ/3$ at every odd pole, attained simultaneously by $G$ and by $R$. The coefficient-prime minimum $k=\lfloor v_pJ/3\rfloor$ on the locally translated group is attained by the same points, by the [moving-width local comparison](R2119-the-full-local-image-of-the-rational-group-on-a-moving-width-six-mordell-twist.md). This applies uniformly for all sufficiently large $p$. For an actually attained level $p^{h_p}$, each of these pole minima is at least $p^{h_p}$, since $v_qJ$ is divisible by $3p^{h_p}$.

For sufficiently large $p$ one has, with absolute constants,

$$
        n^2\bigl(H_{\rm odd}-O(1)\bigr)\le H+O(1).
                                                                                \tag{3}

$$
Consequently $|n|\le(1/\sqrt{12}+o(1))\sqrt p$ as soon as there is one odd pole. If $H_{\rm odd}\ge\theta H$ with fixed $\theta>0$, then $\limsup |n|\le1/\sqrt\theta$ along any sequence of such original $p\to\infty$. In particular $H_{\rm odd}\ge(1/25+\epsilon)H$ with fixed $\epsilon>0$ forces $R$ itself to generate the entire rational group up to sign for sufficiently large $p$. The older [bounded-degree primitivity result](R2060-uniform-primitivity-and-the-original-bounded-degree-strict-selmer-class.md) treats integral original invariants. Here a nonempty odd part of an actual denominator supplies the quantitative lower height for the free generator.

## 1. The original point has no rational half

For any rational Weierstrass model of $E$, put $a=c_4,\ z=c_6,\ b_0=z^2-a^3=-1728\Delta$. The invariant curve $Y^2=X^3+b_0$ contains $R_0=(a,z)$. A rational half $P_0$ would give a rational tangent to this cubic through $-R_0$; the tangent is not vertical, since $R_0\ne O$. For its slope $t$, divide the intersection with $Y=t(X-a)-z$ by $X-a$. The remaining factor of the cubic is

$$
             X^2+(a-t^2)X+(a^2+a t^2+2tz).

$$
Tangency at $P_0$ makes its discriminant zero, including the case of a triple intersection. Thus

$$
                     t^4-6a t^2-8zt-3a^2=0.                                  \tag{4}

$$
This is the monic three-division abscissa polynomial of $Y^2=X^3-3aX-2z$. The completed-square short model of the original curve has coefficients $-a/48,-z/864$; its three-line abscissas are exactly $1/12$ times the four roots of (4). A rational root gives a rational cyclic three-isogeny of $E$, impossible for the specified non-CM curve and its actual exceptional $p>37$. [Pedro Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Trans. Amer. Math. Soc. **371** (2019), Theorem 1.1; author version p. 2](https://arxiv.org/pdf/1702.01985#page=2).

The transfer of this statement to $C$ is rational. Write $J=b x_0^3,\ J-1728=D y_0^2,\ -3D=d u^2$ in rational numbers with $D$ squarefree. The identities $c_4^3=J\Delta,\ c_6^2=(J-1728)\Delta$ show that $\Delta/(b^2D^3)$ is simultaneously a rational square and cube, hence is a sixth power. Since $-1728b^2D^3=(2u)^6 d^3b^2$, the equations for $R_0$ and $C$ differ by a rational sixth-power scaling. This sends $R_0$ to the indicated $R$ up to negation: its $U_R$ is the unique rational cube root of $-b^2J/1728$, and the two ordinates are interchanged by negation. Thus $R\notin2C(\mathbf Q)$.

The [rank-one comparison, (1), (3), (10)](R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve.md) gives $R$ nontorsion, $H\le L(p)/2+O(p^2)$, and $R=nG+T_0$ with $0<|n|\le(1/2+o(1))p$; $L(p)=\frac12p(p-1)\log[p(p+1)/(p-1)]$. Its local input at $p$ is $v_pU_R=j+k>j$, $k\ge h_p$; over $\mathbf Q_p$, $d$ is a square and $A_b:y^2=x^3+b^2$ has component quotient of order three, represented by $O,(0,b),(0,-b)$. The reduction of $R$ in that quotient is nonzero. One can see this by choosing the sign $e$ of its ordinate divided by $b$ modulo $p$. Subtracting $(0,eb)$ gives a formal point, while the original point reduces to the cusp. The preceding local comparison gives the full quotient directly and supplies the asserted coefficient-prime minimum.

## 2. All rational multiples at the same ramified prime

For $q\in S_{\rm odd}$, $q\ge2p-1$ by the original Tate congruence. Since $q\ge5$, $v_q(J-1728)=v_qJ$ is odd; conversely a true pole dividing $d$ has odd valuation. The field $L_q=\mathbf Q_q(\sqrt d)$ is ramified quadratic. The prime $q$ divides neither $2$ nor $3b$. The good curve $A_b$ over $\mathbf Z_q$ receives $C$ via $(U,\sqrt d\,V)$ over $L_q$. The nontrivial local involution acts by negation on images of rational points, and acts trivially on the residue field. Therefore **every** rational point reduces to an element of $A_b(\mathbf F_q)[2]$. The formal subgroup of $A_b(L_q)$ is torsion free: with valuation normalized by $v_{L_q}(q)=2$, every positive integral parameter valuation exceeds $2/(q-1)$ and the formal logarithm preserves its valuation. Rational torsion consequently injects into the two-torsion subgroup on reduction. But a rational point of order two in (1) would require the rational cube $U^3=-b^2$, impossible at $p$ because $3\nmid2j$. This proves $C(\mathbf Q)_{\rm tors}=0$, so $R=nG$. Equation (4) now gives $2\nmid n$, and the nonzero component of $R$ at $p$ gives $3\nmid n$.

The identity relating $R$ to $J$ gives $v_qU_R=v_qJ/3<0$, so $R$ reduces to the identity in $A_b(\mathbf F_q)$. The reduction of $G$ is killed by two and by the **odd** integer $n$; hence it is the identity. Every rational multiple reduces to the identity, with negative abscissa valuation when it is nonzero. This proves the all-prime exclusion. No bound for $n$ is needed for this step.

For any such multiple $Q$, the valuation of its nonzero formal parameter $-U/(\sqrt d\,V)$ is exactly $-v_qU(Q)$, since the ramification degree is two and the good abscissa has twice the negative of the parameter valuation. The formal logarithm now gives, simultaneously for all $q\in S_{\rm odd}$,

$$
 -v_qU(mG)=-v_qU(G)+2v_qm,\qquad
 -v_qU(R)=-v_qU(G)+2v_qn .

$$
This proves (2). If $|n|<p$, then $q>p$ makes $v_qn=0$ at every such pole.

## 3. The odd-pole mass and the free generator

Scale from $A_b$ to the fixed curve $A_1:y^2=x^3+1$ by $X_*=U/b^{2/3}$, over a cube-root field. The comparison $|h(X_*)-2\widehat h(Q)|\le C_0$, where $C_0$ is absolute, follows on this one fixed curve; canonical height is invariant under the indicated isomorphisms. At each odd pole $q$, every embedding over $q$ has the same abscissa valuation $v_qU(G)$, since $q\nmid b$. For $|n|<p$ this yields

$$
       2\widehat h(G)\ \ge\ H_{\rm odd}/3-C_0.

$$
The negative valuations at the distinct rational primes have been added once using the local weights in the absolute Weil height. For $R$, $X_{*,R}^3=-J/1728$, giving $2\widehat h(R)=H/3+O(1)$. The equality $\widehat h(R)=n^2\widehat h(G)$ proves (3).

If $q\in S_{\rm odd}$, then each of $p^{h_p}$ and $3$ divides $-v_qJ$, by the original Tate valuation condition and $[J]_3=[b]_3$. Hence $H_{\rm odd}\ge 3p^{h_p}\log(2p-1)$. Together with $H\le(\frac14+o(1))p^2\log p$ this gives the displayed square-root bound (and $H\to\infty$). If $H_{\rm odd}\ge\theta H$, (3) gives the asserted limiting constant. For $\theta>1/25$ the nonzero integer $|n|$ is eventually below $5$, and its coprimality with six leaves only one.

## 4. A first-layer test independent of a coefficient-prime unit

For example, take the original $p=8\bmod9$ rows with $P=p$ or $p^2$. If $d<0$ is even, $3\nmid d$, and $3\nmid h(\mathbf Q(\sqrt d))$, the moving-width computation gives $\dim_{\mathbf F_3}\mathrm{Sel}_3(C/\mathbf Q)=1$. The original rank is therefore one. The [original Eisenstein cubic-inertia theorem](R2119-a-compulsory-cubic-inertia-value-for-the-actual-eisenstein-cartan-field.md) forces $d$ to be a square at 3 on these cube classes. The [dyadic Hilbert-symbol pole test](R2119-an-odd-set-of-original-poles-from-the-local-squareclasses-at-two-and-three.md) accordingly supplies an odd, nonempty set

$$
           B(d)=\{q\ge5:q\mid d,\ (3/q)=-1\}\subset S_{\rm odd};

$$
these primes are specified by $d$. Thus if the elementary equation

$$
                       d s_0^2=1+P r^3

$$
has a rational solution with $v_qr\ge0$ at **even one** of these prescribed primes, its point $U=P r,\ V=P s_0$ contradicts the all-prime theorem. No condition on $v_pr$ is required, and $p>37$ suffices. Equivalently every solution has poles at every one of $B(d)$. The exact local-depth statement applies when $|n|<p$. On all original inputs lacking an explicitly supplied solution the new exclusion can be used in the equivalent form that every rational abscissa of (1) must have these denominator primes. It neither assumes a rational point with a desired reduction nor constructs an exceptional curve with arbitrary prescribed data.

## 5. Recovering the odd poles from the rational group modulo two

Keep the four rows and the rank hypothesis, and now allow $S_{\rm odd}$ to be empty. The no-half argument (4) still applies. There is no rational two-torsion, by $3\nmid 2v_p b$, and multiplication by two is an automorphism on the finite rational torsion group. Since $R$ has infinite order, $C(\mathbf Q)/2C(\mathbf Q)$ has order two and $R$ represents its nonzero element.

Take any finite rational $Q=(dU_Q,d^2V_Q)$ that is not a rational double. Then $Q-R=2Q'$ for a rational $Q'$. At every $q\ge5$ dividing $d$ and prime to $b$, the ramified quadratic involution in §2 shows that the reduction of **every** rational point on the good $A_b$ is killed by two. Thus $Q$ and $R$ have exactly the same reduction. On this good model a finite point reduces to the identity precisely when its abscissa has negative valuation. Since $J=-1728U_R^3/b^2$, this gives the exact test

$$
 q\in S_{\rm odd}\quad\Longleftrightarrow\quad v_q U_Q<0
        \qquad(q\ge5,\ q\mid d,\ q\nmid b).

$$
In the other case $R$ and $Q$ reduce to the very same nonidentity point of order two, and $q$ is a positive odd contact with $1728$ because $q\mid d$ and $J$ is integral there. In the four stated rows $p\nmid d$ by the actual local comparison, and every true pole is prime to $6b$, so this test identifies the whole set $S_{\rm odd}$. Membership in $2C(\mathbf Q)$ can be checked by rational halving, without knowing a free generator. Every prime in the resulting set must meet the full attained Cartan congruences and valuation conditions of §2.

There is also a useful one-sided version for a point of unknown parity. If a finite rational $Q$ is integral in $U_Q$ at even one of these ramified primes, its reduction there is a nonidentity point of order two. All rational doubles reduce to the identity, so $Q$ is automatically in the required nonzero coset. Thus a rational solution integral in $U_Q$ at every $q\mid d,\ q\nmid6b$ forces $S_{\rm odd}=\varnothing$ whenever this test set is nonempty; if it is empty there are already no odd poles. In particular an integral-$U_Q$ solution contradicts a nonempty compulsory set $B(d)$, even when that solution is deep in the formal group after translation at the coefficient prime. This conclusion requires a solution on the specific twist attached to the original curve.
