# The rational points excluded by the bare two-division period

Let $E/\mathbf Q$ be non-CM, and let $p>37$ be an original nonsplit-normalizer exceptional prime. Write $J=j(E)$, $K$ for its quadratic Cartan quotient, $k=\mathbf Q(\sqrt{J-1728})$, $H=\mathbf Q(E[2])$, and $M=\mathbf Q(\sqrt{-3})$. In the common-field case $K=k$, put $D=|\operatorname{disc}(k)|$. The image on the two-lines is $S_3$. Write $f$ for the actual prime-to-$p$ ring-class conductor of either cubic character of $H/k$, including the factor at $3$, and $S=\sqrt D f$.

**Theorem.** Suppose $K=k$, $2$ is inert in $k$, and $H/k$ is unramified above $2$. For each $\epsilon>0$, every sufficiently large original $p$ satisfies
$$
                         \sqrt D f>p^{3/4-\epsilon}.
$$
This applies to every rational $J$ and imposes no numerator, denominator or archimedean height bound. Locally the hypotheses require $p\equiv2\bmod3$ and either $v_2J=4$ or $v_2J\ge14,\ v_2J\equiv2\bmod3$.

| Original branch | Input already available | Scope of the two-division period |
|---|---|---|
| $K=k$, $2$ inert, $H/k$ unramified above $2$, $J$ nonintegral | The two parity rows of R1947 have respectively the wrong conductor parity. R1318 (AS.1) assumes $K\not\subset k(i)$. | The bare two-division period gives integrality throughout $S\le p^{3/4-\epsilon}$. The integral argument below then excludes the whole window. |
| $K=k$, $J$ integral | R1837 gives $Df\gg_\eta p^{1-\eta}$. R2042 for $K\ne M$ handles noncubes in the entire small-$S$ window. R1837 handles the cubes and $K=M$. | The integral height-only bound $D^{5/4}f>p^{1-\epsilon}$ already follows. |
| $K=k$, $2$ ramified, all rational $J$ | R1947 gives integrality for $D\le c p^2/\log^4p$, since the original negative two-division sign has even conductor and $p$ is inert in $k$. This includes the whole small-$S$ window and the proposed height window. | The period constructs the two genuine tests at ramified $2$. Their original point exclusions follow from R1947 and the integral argument. |
| $k$ imaginary, $K\ne k,\mathbf Q(i)$ | R1318 (AS.1) gives $\sqrt D\gg p/\log^2p$. | This already excludes the one- and two-parity small-$S$ windows. |
| $K=\mathbf Q(i)$, either original inertia index | The active Gaussian numerator gives $S\gg_\eta p^{(4/3)\exp(2/3)-1-\eta}$, including the $U=1$ case via R1332. | This already excludes the original Gaussian windows, also for unbounded denominators. |
| $p\mid D$, $k$ imaginary | The common-field case cannot occur, since $p$ is unramified in $K$. The previous two rows cover the remaining small-$S$ ranges. | The ramified-$p$ point-mass test is a separate spectral construction. |

The integrality input in the first row uses the two original characters of $H/k$ on the full two-marking, together with the original oriented $p$-Cartan point over $H$. For $K=M$, a bound for the cubic conductor of $\sqrt[3]J$ or a product with a rotation character is a bound for a different character until one proves an identification. Equality and cancellation cases have their own sharper results. [Bare two-division period and integrality](2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md), [the other toric tests](2026-12-07-the-bare-two-division-period-without-equality-of-the-two-quadratic-fields.md), [Gaussian comparison at both inertia indices](2026-12-07-the-active-gaussian-numerator-at-every-original-inertia-index.md).

## The integral argument

For integral $J$ set
$$
 A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\2\nmid v_q(J-1728)}}q.
$$
Then $B\mid D$. For each $q\mid A$, $q\ne p$, the curve has potentially good reduction. Its tame semistability defect $12/\gcd(12,v_q\Delta_{\min})$ is divisible by $3$, since $v_qJ=3v_qc_4-v_q\Delta_{\min}$. The true order-three inertia survives on $E[2]$, as the kernel from the integral $2$-adic image to its reduction is pro-$2$. It lies in the alternating group, so its restriction to $G_k$ is still nontrivial. Both conjugate cubic characters therefore have conductor at $q$. This proves $A\mid pf$. In particular the true integer support $R$ of R1837 equals $\operatorname{rad}(AB)\le p Df$. Applying its all-residue-classes inequality (2), with an arbitrarily small exponent loss, yields $Df\gg_\eta p^{1-\eta}$.

If $J$ is a cube, $A=1$ gives $D\gg_\eta p^{2-\eta}$ by the same inequality. This works also for $p\equiv3\bmod4$ and when the original projective three-division Cartan field is $K$. R2004 separately gives $p^2<44d$ for the stated rational cube case $p\equiv1\bmod4$ and $K\ne K_3$. Its alternative with $K=K_3$ is a square condition; the integral argument here does not require that condition.

If $J$ is a noncube and $K=k\ne M$, R2042 (1) gives $DA\gg_\eta p^{8/3-\eta}$. Under $S\le p^{3/4-\epsilon}$ the inequalities $DA\le pDf\le pS^2\le p^{5/2-2\epsilon}$ contradict this, for instance with $\eta<1/6$. For $K=k=M$ use $D=3$ in R1837 to get $p^{2-\eta}\ll R\le 3pf\ll p^{7/4-\epsilon}$; one may take $\eta<1/4$. This proves the theorem once the bare period gives integrality. [R1837 (2)](../results/R1837-original-Rankin-separation-and-all-Cartan-depth-product.md), [R2042 (1)](../results/R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md).

For a nonintegral $J$, R2042 includes in $A$ every denominator prime with $3\nmid v_qJ$. If there are none, the same inequality $A\mid pf$ for the numerator and the same contradiction already suffice when $K=k\ne M$. At a pole $q$ the Cartan quadratic sign is unramified and the Tate unipotent on $E[2]$ is a transposition exactly when $v_qJ$ is odd. Since $K=k$, that valuation is even, and the cubic character of $H/k$ is unramified there. The original $p$-image similarly forces $p\mid v_qJ$. Thus the new comparison concerns, in particular, poles with valuations divisible by $2p$ but not by $3$, which enter R2042 and need not enter $f$. This identifies the distinction in the hypotheses without predicting any such global exceptional point. [R1318](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), [R1947](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md).

## The actual unramified two-marking

Under the hypotheses of the theorem, $H/\mathbf Q$ is unramified at $2$. The local Frobenius is odd on the three two-lines, so the entire two-torsion is defined over the unramified quadratic field $\mathbf Q_4/\mathbf Q_2$. The original local integrality at $2$ gives potentially good reduction. Since $K$ is unramified there, the finite inertia image on prime-to-$2$ torsion is cyclic: its faithful action on $E[p]$ lies in the Cartan. For a cyclic geometric inertia group the possible orders are $1,2,3,4,6$. The $e=4$ row of Freitas–Kraus, Proposition 6, Table 5, gives $v_2\Delta_{\min}=9$ or $15$. Both contradict the even valuation of the discriminant in its unramified square class. If the order is $2$ or $6$, remove its central quadratic part by a quadratic twist. Indeed its projection to $\{\pm1\}$ is conjugation-invariant, and extends to $G_{\mathbf Q_2}$ since the unramified quotient is procyclic and projective. This preserves the entire two-division field and the sign of the $p$-Cartan quotient. [R1272 §2](../results/R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md), [Freitas–Kraus, Table 5](https://arxiv.org/pdf/1607.01218#page=31).

If the twist has good reduction over $\mathbf Q_2$, the sign of arithmetic Frobenius in $\operatorname{Gal}(K/\mathbf Q)$ is nontrivial. Its trace is zero modulo $p$ and hence zero over $\mathbf Z$ by Hasse. The special fiber is supersingular. All of $E[2](\mathbf Q_4)$ would then lie in its formal group. There is no nonzero such element. In the integral formal parameter the linear term of $[2](T)$ is $2T$, the quadratic coefficient is even by supersingularity and all higher terms are integral. For an element of positive integral valuation the linear term has strictly least valuation. This contradiction leaves order-three inertia. It lies in the norm-one Cartan, so $3\mid p+1$.

Over a field where good reduction is obtained with absolute ramification index three, normalize $v(2)=1$. If $v_2J>0$ the special fiber is supersingular, so $v(a_1)>0$ for a good integral Weierstrass equation. The good discriminant is a unit. Using
$$c_4=(a_1^2+4a_2)^2-24(2a_4+a_1a_3)$$
gives $v(J)=4,8,\text{ or }\ge12$ according as $v(a_1)=1/3,2/3,\text{ or }\ge1$. If $v(J)=0$, the good special fiber in characteristic two has only $\{\pm1\}$ as automorphisms, contradicting geometric inertia of order three. Finally the ordered two-lines over $\mathbf Q_4$ give a Legendre parameter $\lambda\in\mathbf Q_4$. No rational square-root normalization of the curve is required in the identity
$$
 J=2^8\frac{(1-\lambda+\lambda^2)^3}{\lambda^2(1-\lambda)^2}.
$$
If $\lambda$ and $1-\lambda$ are units, their residues are the nontrivial elements of $\mathbf F_4^\times$, giving $v_2J=8+3t$ with $t\ge1$. Otherwise the six cross-ratio transforms give one with positive integral valuation $s$, and $v_2J=8-2s$. Intersecting with the preceding possibilities gives exactly the asserted necessary numerical alternatives. In particular there is no rational cube in this local case, irrespective of the size criterion.
