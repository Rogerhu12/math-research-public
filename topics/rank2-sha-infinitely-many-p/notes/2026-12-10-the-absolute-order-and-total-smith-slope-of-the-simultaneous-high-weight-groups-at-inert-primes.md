# Absolute order and total Smith slope of the simultaneous higher-weight groups at inert primes

**Proved.** Let $p$ be any sufficiently large good inert prime for the original pair $C=E_{225}$, $R=E_{5625}$. Use $n>0$ divisible by the fixed $L$ of the [simultaneous depth theorem](2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md) and by $p+1$, and put $a=1+v_p(n)$. Let $F_0$ denote the physical integral angular quotient of the target by the arithmetic reference. Let $\rho=\langle\psi_W^c/\psi_W\rangle$ on the principal anticyclotomic group $\Gamma$, independent of $W=C,R$. With $\gamma$ a topological generator use $Y=\gamma-1$, $x_n=\rho(\gamma)^{-n}-1$ in the BKO group-ring convention. Invert the coordinate on the other side if the opposite Artin convention is used. Then
$$
  v_p\#B_{C,n,p}=v_p(\mathscr L_C(\rho^{-n}))
                =2v_p(F_0(x_n))=2a+2v_p(\Delta(x_n)).                \tag{1}
$$
Here $\Delta$ is the original signed ideal factor with $(F_0)=(Y\Delta)$. No rank-zero hypothesis at a varying tame conductor is needed; in particular there is no congruence modulo $360$ imposed on $p$.

Write $t=\operatorname{ord}_0 F_0$ and $c=v_p([Y^t]F_0)$, finite by the original nonzero signed series. For every $a>c$, (1) is exactly $2ta+2c$.

In the notation of the [global Smith theorem](2026-12-10-all-elementary-divisors-of-the-higher-weight-groups-from-one-global-matrix-at-either-reduction-type.md),
$$
           \sum_i k_i=t,\qquad
           2\sum_i b_i+\operatorname{length}_{\mathbf Z_p}A=2c.      \tag{2}
$$
In particular, in the finite usual case, writing $d=c-\tfrac12\operatorname{length} A$, one has $d\ge0$ and for all sufficiently large $a$
$$
       B_{C,n,p}\simeq \mathrm{Sha}(C/\mathbf Q)[p^\infty]
                          \ \oplus\ (\mathbf Z/p^{a+d})^2.           \tag{3}
$$
Independently of assuming finiteness, the following strict inequality at **one** eligible weight suffices for it, and such weights exist precisely in that case:
$$
                        \#B_{C,n,p}<p^{4a}.                        \tag{4}
$$

## The arithmetic specialization

Use the [integral determinant and the local quotient at the exchanged character](2026-12-10-the-order-of-the-finite-companion-group-at-the-first-nontorsion-point-of-the-original-signed-ideal.md), equations (2)–(4) there. We give the checks for the new point; it is not an interpolation at a finite-order character. Write $\mathcal O=\mathcal O_{K_p}$ and $\Lambda=\mathcal O[[\Gamma]]$. The inverse regular action at $\rho^{-n}$ gives the coefficient
$$
    T'_W=\mathcal O(\psi_W^c\rho^n)
         =\mathcal O((\psi_W^c)^{2n+1}\chi_{\rm cyc}^{-n}) .
$$
The equality follows because the removed Teichmüller factor has order dividing $p+1$. The induced lattice is the central representation in the simultaneous depth theorem after scalar extension. Its Tate dual is on the conjugate line. Both rational finite Selmer spaces vanish by nonvanishing and Kato there, with Shapiro and conjugation. This holds for $C$ and $R$ separately.

The reduction of the coefficient and of its dual is unchanged. Thus the full two-variable Robert element is on the same finite projector as before. The smoothing $(11)$ is still a unit there (its norm difference is $132$), the old inertia terms are unchanged, and the characterwise determinant theorem is on this very component. In particular one does **not** change from the original weight-one elliptic unit lattice to a differential-period lattice of growing weight. In the notation of [J. Johnson-Leung and G. Kings, *On the equivariant main conjecture for imaginary quadratic fields*, Theorem 5.2(3)](https://arxiv.org/pdf/0804.2828#page=24), the determinant of the cone of the smoothed class is trivial as an integral lattice at the original maximal ideal. The perfect-complex determinant comparison of the exchanged-character proof therefore applies to the substitution $\gamma\mapsto\rho(\gamma)^{-n}$. To see explicitly that this substitution lands in the acyclic locus of the cone, the global $H^2(T'_W)$ is finite by duality and the already proved rational Selmer vanishing; $H^1(T'_W)$ has rank one. Over the localization at the characteristic-zero evaluation prime the global perfect complex reduces to a single free rank-one term in degree one by Nakayama and cancellation of invertible differential entries. In that term the determinant comparison makes the class a generator. Thus its specialization $z'_W$ is nonzero, without a high-weight explicit reciprocity formula.

As in the exchanged-character proof, the specialized determinant equality gives
$\operatorname{length}(H^1(T'_W)/\mathcal O z'_W)=\operatorname{length}H^2(T'_W)$.
The local quotient $Q_W=H^1(K_p,T'_W)/H_f^1(K_p,T'_W)$ is free of rank one over $\mathcal O$ by the two labeled Hodge numbers and absence of residual invariants on both lines. Poitou–Tate gives
$$
 v_p\#B_{W,n,p}
    =\operatorname{length}_{\mathcal O}
            (Q_W/\mathcal O\,\overline{\operatorname{loc}_p z'_W}).
$$

The two original CM lines agree integrally locally because $5$ has a unit cube root at an inert $p$. They are twisted by the very same character at the new point. Thus their signed local modules, their specialized finite conditions, and the image of the signed generator $v_+$ in $Q_W$ agree up to units. In BKO (3.14) the coefficient of this generator is $\mathscr L_W$; local base change is exact by the residual vanishing. The reference has $B_{R,n,p}=0$ by (1) of the simultaneous depth theorem and the fixed original rank-zero result. Applying the length formula to $R$ proves that the specialized generator maps to a basis of the common local quotient. This proves the first equality in (1) for $C$ and calibrates the absolute index even for weights above $p$.

Finally the [integral signed ideal comparison](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) gives the remaining equalities in (1), because $v_p(x_n)=1+v_p(n)=a$ and every power-series unit evaluates to a unit. The hypotheses used from the exchanged-character proof here are the unramified coefficient, original CM line, fixed old conductor and integral determinant comparison; its progression restriction was needed there for the *weight-two* nonvanishing, which has here been replaced by the simultaneous theorem at the fixed levels.

## Slopes and the strict bound

For $a>c$ the term of order $t$ in $F_0(x_n)$ has valuation $ta+c$ and all subsequent terms have strictly larger valuation. Comparing with the orders in the global Smith theorem for unbounded $a$ gives (2). If the usual primary group is finite then $t=1$ by the original full derivative comparison, and the sole growing pair has slope one. The bound $b_1\ge0$ and the asserted structure now give (3). For this case (1) gives (4) at all $a>c$. Conversely if the usual primary group is infinite, the usual corank is at least four by parity, so the comparison through exponent $a$ forces $\#B_{C,n,p}[p^a]\ge p^{4a}$ at every eligible weight. This proves the equivalence, leaving open the existence of such a weight at infinitely many primes.
