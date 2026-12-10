# The complete second Cartier image on the rational quotient of the native ordinary residue

Let $p=6k+1$ be a sufficiently large good ordinary prime for the coefficient-$225$ curve, and retain all the old factors of its spherical unary section on $E_1$. Write $r=p-1$, $d=90$, $H=d_k$ and $t=w^6$. We use the ordinary residue $y_p$ of [the two Taylor coefficients, (1)–(3)](2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). We compute the entire Cartier image after two iterations on the rational quotient of [the étale-cover calculation, (6)–(8)](2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md).

Use the coordinate $Y$ on $\mathbf P^1$, so $t=Y^2-1$. Define
$$
 Q_p(t)=\sum_{\substack{0\le i\le3k\\i\ne k}}
             \binom{3k}{i}\frac{t^i}{6i+1},\qquad
 B=Y^{-p}Q_p(t),\qquad J(B)=\sum_{i=1}^k(-1)^{i-1}\frac{(B-1)^i}{i}.
$$
Let $\psi$ denote the original rational Verschiebung division function with divisor $\ker V_E-p[O']$ and let $c$ be its leading normalization from the étale-cover calculation. Define $T_p(X)=\operatorname{Tr}_{V_E}(\psi^{90})$, where $X=x^3$, and
$$
                 T_p^*(t)=c^{90}t^{15r}T_p(1/t).
$$
This is a polynomial by the exact degree $15r$ of $T_p$. The polynomial $P(t)=t^{15}P_{225}(1/t)$ is the fixed original rank-two polynomial of degree fourteen. Consider the following rational differential on the projective line:
$$
 \eta_p=\frac{(1+Y^p)P(t)T_p^*(t)}{6tY^{90p}}
               \left\{B\,t^{-2k}-H J(B)\,t^{-k}\right\}\,dY .       \tag{1}
$$
Write $\mathcal C_p$ for absolute Cartier. Then, over $\mathbf F_p$,
$$
                \mathcal C_p^2\eta_p
                        =\frac{y_p}{6}\,d\log\frac{Y-1}{Y}.         \tag{2}
$$
In particular $y_p=0$ is equivalent to the vanishing of this whole second Cartier image.

Indeed $\eta_p$ pulls back to the trace of the differential (7) in the étale-cover calculation. Substitute $\tau=w/Y$, $dw/w=Y\,dY/(3t)$, and $\operatorname{Tr}_{V_E}(\psi^{90})=T_p(1/t)$ there. All powers of $w$ have disappeared since $w^{90r}=t^{15r}$ and $w^r=t^k$. This is the quotient by the six rotations of the genus-two curve $Y^2=1+w^6$. The quotient is ramified of index six at $w=0,Y=1$. Thus $\operatorname{res}_{Y=1}\eta_p=y_p/6$. At each point with $Y=0$ the quotient is unramified, giving $\operatorname{res}_{Y=0}\eta_p=-y_p/6$ also directly from the single-mark formula.

There are no other poles. At $Y=-1$ the numerator factor $(1+Y)^p$ kills the possible pole in $t$; at $Y=1$ its order is at most $2k+1$. At infinity $Q_p(t)/Y^p$ is regular, and the bound on $\deg T_p^*$, together with the denominator $Y^{90p}$, makes the differential regular even after multiplication by $1+Y^p$. More explicitly $\deg_Y(P T_p^*)\le28+30r$, and this bound is sufficient. At $Y=0$ the pole order is at most $(90+k)p$, which is strictly less than $p^2$ for $p>110$. Under Cartier a polar term survives only when its exponent on the local parameter is $-1\bmod p$. After two applications a pole of order at most $p^2$ can leave at most a simple pole. Cartier preserves residues up to inverse Frobenius, which acts trivially on $y_p\in\mathbf F_p$. The indicated two residues determine the result because the projective line has no holomorphic differentials. This proves (2).

## A smaller representative from the fixed sigma germ

The genuinely traced polynomial in (1) can also be removed from the computation of this entire second image. Work in the original $w$ chart and let
$$
                 A_{p}(t)=\sum_{i=0}^{2k}[t^i]L(t)^{90}\,t^i
                                   \pmod p,\qquad L(t)=\sigma(z)/w.
$$
The coefficients needed for this truncation are integral at $p$ by the differential equation in the two-weight calculation. They come from one rational characteristic-zero power series. Then
$$
 \eta_p^{\,\mathrm{short}}=
       \frac{(1+Y^p)P(t)A_{p}(t)}{6tY^{2p}}
           \left\{B\,t^{-2k}-H J(B)\,t^{-k}\right\}\,dY,\qquad
 \mathcal C_p^2\eta_p^{\,\mathrm{short}}=\mathcal C_p^2\eta_p .
                                                                    \tag{3}
$$
For the residue at $Y=1$, $\operatorname{Tr}_{V_E} C_*=P(t)T_p^*(t)/Y^{90p+1}$ has the same coefficients as $P(t)L(t)^{90}/Y$ through degree $2k$. On the distinguished sheet this is the normalized sigma comparison. On the other sheets the factor $(c\tau^p\psi/w)^{90}$ has order $90p$ in $w$, beyond these coefficients. Also $Y^{90p}\equiv Y^{2p}\equiv1\bmod t^p$ at $Y=1$, so the replacement in (3) preserves the residue. At $Y=-1$ the same cutoff applies, and at zero the pole order is now at most $(2+k)p$. At infinity the polynomial $P A_p$ has degree at most $14+2k$ in $t$. The worse of the two terms has $t^{-k-1}$, with $B,J(B)$ both bounded and $(1+Y^p)/Y^{2p}$ of order $p$ at infinity. Including $dY$, the resulting order is at least $p-26-2k-2$, positive at all the primes in question. The residue theorem and the same Cartier argument now give (3). In particular the denominators of the fixed sigma coefficients above $2k$ are irrelevant to (3).

Both (2) and (3) concern a Cartier calculation on the full rational quotient. The input differentials still depend on $p$ through the ordinary primitive $Q_p$, the polynomial $J$ and either the Verschiebung trace or the truncation of the actual sigma germ. Vanishing of (2) at a collection of primes therefore does not on its own assert vanishing of the $p$-curvature of a fixed connection on a characteristic-zero variety. Its nonzero value is sufficient for finiteness of the usual primary group at the prime in question, by the two-weight criterion.
