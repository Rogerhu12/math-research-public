# R2909 — One nonliftable weight-one class at first-power level gives the original horizontal derivative with exact precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-nonliftable-weight-one-class-at-first-power-level-gives-the-original-horizontal-derivative-with-exact-precision.md)。以下保留全部证明正文。

# One nonliftable weight-one class at first-power level gives the original horizontal derivative with exact precision

Use the original $K=\mathbf Q(\sqrt{-3})$, $A,B,C$ with coefficients $225,2025,25$ and $\psi_B\Omega=\psi_A$, $\psi_B\Omega^{-1}=\psi_C$. Take the normalized weight-one Artin newform $g=\theta(\Omega)$ at its exact old conductor $M$ with character $\chi_K$. Let $p$ be sufficiently large of either CM type, $n=p^a$, $a\ge1$. Take a good regular split auxiliary prime $q\equiv1\bmod n$ with **scalar Artin Frobenius**, i.e. $\Omega(\mathfrak q)=1$. This condition concerns the cubic character. Regularity means $p$ divides none of the three point counts at $q$. Mark $\mathfrak q$ above $q$. Write $\ell$ for a surjection $\mathbf F_q^\times\to\mathbf Z/n$ and $l(\mathfrak a)$ for $\ell$ on the reduction at $\mathfrak q$ of a generator of $\mathfrak a$, well defined when prime to $\mathfrak q$.

There is a primitive cusp form over the study ring modulo $n$, of weight **one**, character $\chi_K$ and level $Mq$:
$$
 D=\sum_{(\mathfrak a,\mathfrak q)=1}
       (\Omega(\mathfrak a)-\Omega^{-1}(\mathfrak a))\,l(\mathfrak a)
                                                 Q^{N\mathfrak a}.       \tag{1}
$$
Omit the old conductor as usual. Its new diamond action is trivial. It has $U_qD=D$, normalized local Fricke sign minus and both traces to the old level zero. Its integral connecting class in $H^1$ of the cuspidal weight-one sheaf has exact order $p^a$. In particular no nonzero reduction of a scalar multiple of (1) lifts in this weight, character and level.

At the old $\mu_B$ test of [the linear bare theta comparison](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md), with the indicated horizontal subgroup of order $q$, write $Z_q(D)$ for its evaluation. With $\nu_a$ denoting valuation truncated at $a$, one has
$$
               \nu_a(Z_q(D))=\nu_a([X]T_q) ,                            \tag{2}
$$
where $T_q$ is the actual downward integer Brandt table projected to order $n$ and $X=\sigma-1$ in the corresponding orientation. In particular this is one horizontal evaluation of an explicit torsion section on a first-power level. Its minimum over the stated auxiliary primes is $\min(a,v)$, attained on a set of positive density, where $v$ is the half-length of the entire usual $p$-primary of $A/\mathbf Q$ or infinity if infinite.

## Descent and the tame Hecke operators

Use the two integral one-sided series
$$
  G_\pm=\sum_{(\mathfrak a,\mathfrak q)=1}
           \Omega^{\pm1}(\mathfrak a)[\sigma^{2l(\mathfrak a)}]
                                                  Q^{N\mathfrak a}
$$
with the conventional group elements written multiplicatively. Their construction in [the one-sided identity](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md) works for either inducing character. Their common augmentation now equals $g_0=g-V_qg$, $V_qg(z)=g(qz)$. Indeed both retain the unmarked root one. They have identical tautological diamond character at $q$. Modulo $(n,X^2)$ their difference is $2XD$, so (1) descends through the diamond torsor, including at the cusps as in [the old-plane calculation](../notes/2026-12-13-two-integral-weight-one-lifts-of-the-old-plane-and-the-single-surviving-cm-period.md). In contrast to the distinct-root case this calculation needs no second degeneracy. Use a fine fixed old cover if needed and descend the old character of the original series. Work over the integers of an unramified extension at $p$ containing the old coefficients.

Both $U_q$ eigenvalues on the families equal $\sigma^{2l(\bar{\mathfrak q})}$, proving the stated $U_q$ action. Away from $Mq$, differencing the two Hecke equations gives
$$
             (T_r-a_r(g))D=c_r g_0,\qquad
 c_r=(\Omega(\mathfrak r)-\Omega^{-1}(\mathfrak r))
              \big(l(\mathfrak r)-l(\bar{\mathfrak r})\big)              \tag{3}
$$
at split $r$, and $c_r=0$ at inert $r$. The coefficient of $Q$ in $D$ is zero and that of $Q^r$ is $c_r$. One can take $c_r$ a unit by prescribing a nonidentity cubic value and a generating difference of the two labels. The ratio map on the ray class group is onto by split Chinese remaindering and class number one, and the cubic extension and this $p$-extension of $K$ are disjoint. Chebotarev applies. This proves primitivity, even relative to the old plane.

## Both traces and the integral obstruction

Take the local involution $W$ normalized by $Wg=\sqrt q\,V_qg$, $W^2=1$, choosing $\sqrt q\equiv1\bmod n$ at the study place. The old character is trivial at $q$. Let $\operatorname{Tr}$ be the unaveraged trace forgetting level $q$. The coset formula is
$$
      \operatorname{Tr}(Wf)=Wf+\sqrt q\,U_q f .
$$
Indeed the identity representative contributes $Wf$ and the other $q$ representatives after the local involution give determinant-normalized translates at $(z+j)/q$, whose sum is $\sqrt q\,U_q f$ in weight one. The prime-to-$q$ action is unchanged, using $\chi_K(q)=1$. The old trace of $g_0$ is $(q+1-2)g=0$ modulo $n$; also $Wg_0=-g_0$ modulo $n$.

Thus $\operatorname{Tr}(WD)$ is an old eigenvector for the eigenvalues of $g$ away from $Mq$ by (3). It belongs to the line of $g$. Here are details concerning uniformity in $q$. At the fixed old level and character, characteristic-zero multiplicity one and the exact conductor of $g$ give that line as common kernel. Two disjoint finite sets of good Hecke primes suffice separately, by finite dimension and strong multiplicity one after omitting any finite set. Keep a set avoiding $q$ and $p$ (exclude all of its fixed primes from $p$). At this fixed old level base change for cusp sections holds away from finitely many primes by coherent cohomology and generic freeness. Invert the finitely many bad primes of a nonzero maximal-rank minor of each joint kernel calculation. The kernel then remains the same line at every depth.

Write $WD=-D+c g$ modulo $n$. Applying $W$ again gives $c(V_qg-g)=0$, so $c=0$ by the first coefficient. Both traces now vanish. This also proves the sign independently of any scalar comparison of epsilon factors.

In characteristic zero the entire cuspidal space of this weight and character is $q$-old. Indeed on its $q$-new part the two traces vanish, and the same trace formula gives $U_q^2=1/q$. For a nonzero algebraic form there this violates bounded denominators of its Fourier expansion at a prime above $q$: a nonzero coefficient at $m$ would give the coefficient $q^{-j}a_m$ at $mq^{2j}$. Bounded denominators here are the ordinary congruence modular form assertion, also obtained by clearing a vertical divisor on a proper integral model and using the Tate cusp. The traces are defined algebraically, so if the new space were nonzero it would contain an algebraic form.

The old lattice inside the space at level $Mq$ is saturated for all sufficiently large $p$ and all sufficiently large $q$. Indeed write an old form as $F+V_q H$. At the fixed level the coefficients up to a fixed bound detect integrality outside finitely many primes by a fixed full-rank minor. Taking $q$ above that bound first detects integrality of $F$, then of $H$ by subtraction. This applies automatically for sufficiently large $p$ since $q>p$. No nonzero scalar multiple of $D$ modulo $n$ belongs to this old lattice modulo $n$: applying $T_r-a_r(g)$ for the unit in (3) would put a nonzero multiple of $g_0$ in its image there. The old joint $g$-factor is a direct Hecke summand over the study ring outside fixed primes by the characteristic-zero old eigenprojection and its fixed denominator. At both degeneracies the indicated operator is zero on that summand and preserves its complement. This is a contradiction. The connecting homomorphism for multiplication by $n$ on the integral cuspidal weight-one sheaf consequently sends $D$ to a class of exact order $n$. The statement can be made on a fine fixed old cover with the old character projector, inverting its fixed group order.

## Exact evaluation with no square

The scalar condition gives an especially simple deletion:
$$
 (1-V_q)D=\sum_{(\mathfrak a,q)=1}
      \Omega(\mathfrak a)\big(l(\mathfrak a)-l(\bar{\mathfrak a})\big)
                                                     Q^{N\mathfrak a}.   \tag{4}
$$
Indeed $U_qD=D$ removes every $q$-multiple in this subtraction and conjugating the ideals in the second term gives the formula. This is precisely the first coefficient of the **bare** series in the linked linear comparison. It holds as a section at level $Mq^2$ by the expansion principle. On the canonical length-two subgroup the first degeneracy evaluates as $Z_q(D)$, and the second as $u Z_q(D)$ where $u$ is the oriented arithmetic root of $B$ divided by $q$. To see the second statement, the quotient by the first horizontal line identifies the remaining line with the same oriented order-$q$ subgroup. The differential and $V_q$ give the CM generator divided by $q$; the old torus variable changes by its finite unit character. Their product is the asserted root divided by $q$, as in the horizontal Euler deletion. The old average is taken before the old translates, so this computation does not require the generator to preserve the individual old markings. Thus $1-u$ is a unit by regularity for $B$.

The linear bare identity gives $(1-u)Z_q(D)$ equal to $[X]T_q$ times a unit: the coefficient field scalar is fixed, the additional arithmetic root above $q$ is a unit at $p$, and translation has no effect at zero augmentation. This proves (2) for both types, retaining every digit. Finally the [first-obstruction attainment with trivial cubic action](../notes/2026-12-13-a-single-fixed-comparison-isogeny-isolates-the-original-first-coefficient-pointwise-on-the-two-one-line-cm-families.md) starts with $-I$ on the elliptic torsion and fixes the cubic field. Its commutator changes preserve this condition. It gives the asserted positive-density minimum. Therefore some nonzero evaluation at some depth detects finiteness at the given study prime. The existence of the torsion class alone does not give that nonzero evaluation.
