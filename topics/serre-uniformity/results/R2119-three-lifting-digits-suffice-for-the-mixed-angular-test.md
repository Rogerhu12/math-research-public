# Three digits of the curve suffice for the mixed angular test

**Theorem (proved).** Use the notation of [the two divided derivatives formula](R2119-two-divided-derivatives-for-the-first-full-precision-angular-test.md). The right hand side of (1) there is unchanged under replacement of the good short equation by one congruent coefficientwise modulo $p^3$. The labelling here uses the strict Lubin–Tate coordinates, the same primitive parameter $\pi$ for both, and the same root of unity. This improves the direct series precision bound for the curve in that formula.

## 1. Variation of the strict coordinates

Write $M_E=[p]_E$ in the short parameter, $M(T)=pT-T^q$ in the common Lubin–Tate coordinate, $t=t_E(T)$ and $t'=t_{E'}(T)$. Put $\delta t=t'-t$ and write $w_E(t)dt$ for the invariant differential. Then $M_{E'}-M_E=p^3H$ with $H$ integral and
$$
                  H(t)\equiv h t^p+O(t^{2p})\pmod p .             \tag{1}
$$
In fact $M_E^{\prime}(t)=p w_E(t)/w_E(M_E(t))$, and the two ratios agree modulo $p^3$. Thus the derivative of $H$ vanishes modulo $p$.

We have the coefficientwise bounds
$$
    \delta t\equiv0\pmod{(p^3,T^p)},\qquad
    \delta t\equiv0\pmod{(p^2,T^{pq})},\qquad
    \delta t\equiv0\pmod{(p,T^{pq^2})}.                            \tag{2}
$$
To see the first, the series in (1) starts in degree $p$ on reduction. At each degree $i<p$ in $t_E(M)=M_E(t_E)$ the divisor for the unknown coefficient is $p^i-p$ for $i>1$. The lower coefficients multiply terms divisible by $p$ in the nonlinear recurrence as in the finite precision argument of the formula, and the change of $M_E$ in this range is divisible by $p^4$. This gives the first bound by induction. For the other two use the same induction. Modulo $p$, the only polynomial terms in the recurrence without a factor of $p$ are from the $q$th powers and the substitution $T\mapsto -T^q$. Their indices are $i/q$, so each range uses the extra digit of the preceding one.

In particular
$$
 \begin{split}
    \frac{\delta t}{p^2}&\equiv -h T^p+O(T^{p+4})\pmod p
                                        &&(\text{degrees }<pq),\\
    \frac{\delta t}{p}\,w_E(t)&\equiv h T^{pq}+O(T^{(p+4)q})\pmod p
                                        &&(\text{degrees }<pq^2).
 \end{split}                                                       \tag{3}
$$
For the first comparison take $t'(M)-t(M)$ modulo $p^4$ through degree $p+3$. It vanishes, since $M$ reduces to $-T^q$ and every term in $\delta t$ starts at least in degree two. On the other side use
$$
   M_{E'}(t')-M_E(t)=p^3H(t')+p\frac{w_E(t)}{w_E(M_E(t))}\delta t
                                     +O((\delta t)^2).
$$
The short parameter and the strict coordinate satisfy $t=T+O(T^5)$ and $w_E(t)=1+O(t^4)$ by the short law. This proves the first comparison.

For the second comparison, modulo $p^3$ and through degree $(p+4)q-1$, the nonlinear error in this last display vanishes. Indeed by (2) the change is divisible by $p$, its square by $p^2$, and the coefficient of the square in the multiplication-series Taylor expansion vanishes modulo $p$ since $M_E(t)\equiv-t^q$. Also $\delta t(M)/p^2$ reduces in this range to the substitution of $-T^q$ into the first comparison. For terms of $\delta t$ divisible by $p$ but not by $p^2$, the index is at least $pq$ and the terms of $M^i$ through this degree are divisible by $p^2$: the zero- and one-factor selections of $pT$ have degrees $qi$ and $q(i-1)+1$, both too large. Consequently the reduced right side after dividing by $p^2$ gives the second comparison, using $w_E(M_E(t))=1+O(T^{4q})$ modulo $p$.

## 2. The one reduced denominator term

For $Y(T)$ from the two divided derivatives formula,
$$
          \mathcal R\equiv\gamma T^{-s}+O(1)\pmod p
                        \quad(\gamma\ne0).                         \tag{4}
$$
Indeed, the expansion of $\zeta_p$ in $\lambda=p\pi-\pi^q$, $\lambda^e=p$, starts with one and a nonzero term in degree $p+1$, with all degrees multiples of $p+1$ by norm-one inertia. Reduce $(1+Y_0(\pi))^p=\zeta_p$ with the full series $Y_0$ modulo $p$ in the local ring, isomorphic after reduction to $k[T]/T^{e_2}$. Thus $Y^p$ starts in degree $q(p+1)$ and the next possible degree is $2q(p+1)<e_2$. This gives (4) by the reciprocal formula. The coefficient convention in the truncated root has precision more than sufficient for this comparison.

For every normalized input $F$ from a rational equation,
$$
           [T^{pi}]L_F\equiv[T^i]L_F\pmod p,\qquad
                         [T^2]L_F=0.                               \tag{5}
$$
The first equality follows by Cartier invariance of the logarithmic differential, or directly from the factorization of a principal unit into factors $1-cT^j$. The second follows from the short expansion and $t=T+O(T^5)$.

## 3. The residues

Put $R_F=F'/F$, where the prime on the input series means use of the second equation. By (2) the series agree modulo $p$ through relative degree $K$ since $K+1<pq^2$. Thus $R_F=1+p g_F$ through that degree with $g_F$ integral and
$$
             g_F\equiv h T^{pq-1}L_F(T)+O(T^{(p+4)q-1})\pmod p.    \tag{6}
$$
Indeed the direct change of the short coefficients is divisible by $p^3$. The chain rule gives the first change as $L_F(T)\delta t/(T\,dt/dT)$, and $w_E(t)dt/dT$ is the common Lubin–Tate invariant differential coefficient, congruent to one modulo $p$. The latter assertion follows by differentiating the Lubin–Tate multiplication equation for the differential, which gives $w(T)=(1-pT^{q-1})w(M(T))$ and reduces to $w(T)=w(-T^q)$, $w(0)=1$. This proves (6). For $G$ the same reasoning and the first comparison of (3) give $R_G=1+p^2 u_G$ through relative degree $\lfloor K/q\rfloor<pq-1$, with
$$
                   u_G=-h L_G(0) T^{p-1}+O(T^{p+3})\pmod p .
$$
Consequently
$$
              \delta L_F\equiv p Dg_F\pmod {p^2},\qquad
       \delta M_\alpha\equiv -p u_G(V^p)\pmod {p^2}
$$
through the required degrees. The latter follows directly from the corrected logarithm, since $\delta L_G$ is zero modulo $p^2$ in its range. The divided derivative term $J_\alpha$ is unchanged modulo $p$ by (2) and the formula for its integral derivative.

Only (4) is needed for the variation since every change in the numerator is divisible by $p$ with zero constant term. For $\delta M_\alpha$ the only possible monomial at degree at most $s$ is that at $(p-1)pq$. Its complementary degree is $2pq$, which gives zero in $L_F$ by (5). In $\delta L_F\, M_\alpha$ the term involving $C_G(V)$ vanishes since $s$ and all exponents of $V$ are divisible by $p$ and $Dg_F$ is zero on those indices modulo $p$. The term with $A^2$ has degree greater than $s$. For the term with $A$ we need the degree
$$
                            s-e^2=(p+2)q-1 .
$$
By (6) the possible range left for $L_G(V)$ is at most $2q$. Its only term there is the constant by the short expansion. The remaining coefficient in (6) uses $[T^{2q}]L_F$, again zero by (5). This proves the assertion.
