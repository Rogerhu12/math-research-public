# One divisibility sequence for the simultaneous content at all original poles

Let $E/\mathbf Q$ be non-CM with nonintegral $J=j(E)$ and an actual nonsplit Cartan normalizer prime $p>37$. Write $D_J=\operatorname{den}(J)$, $\mathcal Q=\{q:q\mid D_J\}$, $s=\#\mathcal Q$, $Q=\max\mathcal Q$, and $d_q=-v_q(J)$. Put $g=\gcd_{q\in\mathcal Q}d_q$. We have $p\mid d_q$ and $q\equiv\pm1\bmod p$, in particular $q\ge2p-1$ and $g\ge p$. The integer $g$ uses every common divisor of the actual pole orders without a Galois-image assumption on its other factors. On $C:y^2=x^3-1728\Delta$ keep the nontorsion rational point $R=(c_4,c_6)$. Let $m$ be its positive global content in the free Mordell--Weil group. Define
$$
 m_D=\prod_{q\in\mathcal Q}q^{v_q(m)},\quad
 n_q=\lfloor(d_q-1)/6\rfloor,\quad e_q=\max(0,n_q-v_q(m)),\quad
 B_Q=4(Q+1+2\sqrt Q).
$$
With the same absolute ordinary elliptic primitive-divisor cardinality constant $Z_0$ as in [R2119, ordinary quotients, §2](../results/R2119-ordinary-class-quotients-at-the-largest-original-pole.md), we have simultaneously
$$
  \#\{n:n\mid m_D,\ n>B_Q\}\le Z_0,\qquad
  \tau(m_D)\le 1+Z_0+s,\qquad m_D\le B_Q Q^{Z_0}.                        \tag{1}
$$
For example, at all but at most $\lfloor\log_2(1+Z_0+s)\rfloor$ genuine poles the marked ordinary class extension has its entire uncorrected rank-two depth $e_q=n_q$. For each integer $k\ge1$ the number with $v_q(m)\ge k$ is at most $\lfloor\log(1+Z_0+s)/\log(k+1)\rfloor$. In particular the number with $e_q=0$ is bounded by this last expression with $k=\lfloor(g-1)/6\rfloor$.

Here is the choice of the single point to which the primitive-divisor theorem is applied. Every prime of $m_D$ is at least $2p-1>73$ and hence prime to the order of $C(\mathbf Q)_{\rm tors}$ by the rational torsion theorem. There exists $S\in C(\mathbf Q)$ with $[m_D]S=R$ as an equality of points, including the torsion component: in the free quotient $m_D\mid m$ and multiplication by $m_D$ is an automorphism on the torsion subgroup. The point $S$ is nontorsion. On a fixed global minimal equation of $C$ let $D_n(S)$ denote the denominator square root of the abscissa of $[n]S$. The result of Ingram--Silverman used in the cited formal theorem gives at most $Z_0$ indices $n$ without an ordinary primitive divisor in this one sequence. Only the cardinality is used. A primitive prime $r$ at $n$ means precisely that the image of $S$ in $C(\mathbf Q_r)/C_1(\mathbf Q_r)$ has exact order $n$, where $C_1$ is the formal kernel. This applies even at bad primes when the minimal model is used.

If $n\mid m_D$, every such $r$ divides $D_{m_D}(S)$ because $[m_D]S=R$ is in $C_1(\mathbf Q_r)$. At $r\ge5$, choose once the sixth-power-free integral short model $B_u:y^2=x^3+u$ of $C$. It is minimal at these primes, as $v_r(u)<6$ gives discriminant valuation less than 12. The abscissa $x_R$ in it satisfies $J=-1728x_R^3/u$. Thus $v_r(x_R)<0$ implies $r\in\mathcal Q$. The intrinsic formal-kernel criterion makes this independent of the change between minimal models. At $r=2,3$ no denominator-to-$J$ implication is needed: for every $r$, potential good reduction of $C$ and the Néron filtration give
$$
 \#(C(\mathbf Q_r)/C_1(\mathbf Q_r))\le4(r+1+2\sqrt r).
$$
Indeed the geometric component group for potentially good reduction has order at most four and the smooth identity component over the residue field has at most $r+1+2\sqrt r$ points. If $n>1$ divides $m_D$, then $n\ge2p-1$; at $r=2,3$ this exceeds the displayed local group bound. Every primitive divisor for such an $n$ is therefore a genuine pole $r$, with $r\le Q$ by definition. In particular its exact apparition index satisfies $n\le B_Q$. Furthermore, a single prime has just one first apparition index. Choosing one primitive for each nonexceptional $n>1$ dividing $m_D$ injects this set of divisors into $\mathcal Q$. There are at most $Z_0$ remaining indices, proving the first two assertions of (1). Starting at $m_D$, repeatedly divide by any prime factor until reaching a positive divisor at most $B_Q$. Every preceding distinct divisor exceeded $B_Q$. There are at most $Z_0$ such division steps and each prime removed is at most $Q$. This proves the last assertion. The counting claim follows from $\tau(m_D)=\prod_{q\in\mathcal Q}(1+v_q(m))$.

There is consequently a simultaneous size inequality which does not involve the archimedean height of $J$:
$$
 \prod_{q\in\mathcal Q}q^{2e_q}
   \ \ge\ \frac{D_J^{1/3}}{\operatorname{rad}(D_J)^2 B_Q^2 Q^{2Z_0}}
   \ \gg\ D_J^{\,1/3-(2Z_0+4)/g}.                                      \tag{2}
$$
Indeed $\lfloor(d_q-1)/6\rfloor\ge d_q/6-1$. In the old product the content loss occurs only at primes dividing $D_J$, so its exact possible denominator is $m_D^2$, bounded by (1). We also used $B_Q\ll Q$, $\operatorname{rad}(D_J)\le D_J^{1/g}$ and $Q\le D_J^{1/g}$. The implied constant is absolute. If $D_0=\prod_{q:e_q=0}q^{d_q}$, the same calculation on that subset gives $D_0^{\,1/6-1/g}\le m_D\le B_Q Q^{Z_0}$. These inequalities concern the complete finite denominator, regardless of the size or sign of the rational numerator.

Every nonzero factor on the left of (2) is a rank-two marked unramified class quotient at the indicated level, by the ordinary-class theorem. [Persistence throughout the original division tower](./2026-12-08-ordinary-class-quotients-at-genuine-poles-throughout-the-original-division-tower.md) and [the split and inert two-Hilbert-class-field results](./2026-12-08-all-split-pole-powers-and-the-exact-wild-cost-at-an-inert-pole.md) apply simultaneously at the $e_q$ given here. Each conclusion on a single finite class group retains the torsion field prescribed there; the two-Hilbert-class-field formulation uses the same base $Y$ for all the poles, with the explicitly indicated wild factors when necessary. In particular, on the common finite original division layers after adjoining the relevant CM torsion, the single ordinary class group surjects onto the direct product of these groups. On the fixed-auxiliary two-layer version all split poles support their entire $e_q$ and the inert poles support their first layer; the specified local wild factors supply the higher inert depths if required. Formula (2) supplies a lower bound for these actual quotient orders. An upper bound on the class groups that varies slowly enough with $D_J$ would be an additional input.
