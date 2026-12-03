# R28. Every two-column minor of the two true central rows is nonzero and has bounded cancellation

**已证明（中间结果）；主目标尚未证明。**

On the genuine common conductor-800 chart write $f_{d,m}=[X^m]J_d$ for the two original numerator maps and put $M=p+1$ when $p$ is a good inert study prime. Let
\[
 W_{n,m}=f_{137,n}f_{219,m}-f_{137,m}f_{219,n}.
\]
For all sufficiently large distinct $m,n\in4\mathbf Z_{>0}$ one has $W_{n,m}\ne0$. Indeed the common-conductor-800 positive-weight formula together with Greenberg's Theorem 1 and the established positive signs gives nonvanishing of each $f_{d,m}$ in this range (R3 and the common-800 comparison). Write $R_m=f_{137,m}/f_{219,m}$. [R6 supplement (4)](R6-supplement-the-same-fixed-map-at-every-central-weight.md) gives, for a fixed $c$,
\[
           R_m\in c h^m(\mathbf Q^\times\cup i\mathbf Q^\times).
\]
Here $h$ is the quotient of the actual split phases at $137$ and $73$. Its divisor in $\mathbf Q(i)$ has nonzero order at a prime over $137$, since the ratio of a chosen primary Frobenius generator there to its conjugate has nonzero opposite orders at the two primes above $137$ and the factors from $73$ have zero order at both. Consequently $h$ has infinite order. The equality $R_n=R_m$ would put $h^{n-m}$ on a rational real or purely imaginary line. Its complex norm is one, so it would be a fourth root of unity, a contradiction.

More precisely put $n=jM,m=kM$ with positive distinct $j,k$. Define $u=f_{137,n}f_{219,m}$ and $v=f_{137,m}f_{219,n}$. At any study place over a sufficiently large inert $p$ one has the unconditional two-sided bound
\[
  \min(v_pu,v_pv)\ \le v_p(W_{n,m})\ \le
  \min(v_pu,v_pv)+ v_p(h^M-1)+v_p(j-k).                             \tag{1}
\]
If the component terms have unequal valuations, the lower bound is exact. For equal valuations put $\beta=u/v$ and suppose $w=v_p(\beta-1)>0$. The scalar $\beta$ belongs to $h^{(j-k)M}(\mathbf Q^\times\cup i\mathbf Q^\times)\subset\mathbf Q(i)$; all external scalars from the two coefficient fields cancel. At an inert prime complex conjugation is an isometry, hence $\beta/\bar\beta\equiv1\bmod p^{w}$. This quotient equals $h^{2(j-k)M}$ or its negative. The reduction of the norm-one $h$ has order dividing $p+1$, so the negative sign is impossible here. Lifting the exponent at odd $p$ gives $v_p(h^{2(j-k)M}-1)=v_p(h^M-1)+v_p(j-k)$. This proves (1), including the case $w=0$. Thus the maximum possible extra cancellation is determined by the known fixed Gaussian generator, uniformly in the two distinct weights.

## The same two-weight determinant at its first two depths

The following concrete gain concerns the **same nonzero global scalar** $W_{2M,M}$. We use the already registered all-weight formulas of [R24](R24-all-original-weights-and-the-next-secondary-digit.md), rather than register those formulas anew. With its original signed scalar $\lambda$ they give
\[
 f_{d,M}\in pW,\qquad f_{d,2M}\in W,\qquad
 f_{d,2M}\equiv2\lambda f_{d,M}/p\pmod p.
\]
Here $W$ denotes the unramified marking ring, distinguished from the determinant by its lack of subscripts. Put $d_p=[X^{M+1}]t(X)$, for which [R20 supplement](R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md) proves $d_p-\lambda/p\in W$. Then
\[
 f_{d,2M}-2d_p f_{d,M}\in pW.
\]
Subtracting this same multiple of the first column in the two actual rows gives
\[
                         v_p(W_{2M,M})\ge2.                         \tag{2}
\]
Under simultaneous usual infinity, R24 gives instead
\[
 f_{d,M}\in p^2W,\quad f_{d,2M}\in pW,\quad
 f_{d,2M}/p\equiv4\lambda f_{d,M}/p^2\pmod p.
\]
Consequently $f_{d,2M}-4d_p f_{d,M}\in p^2W$, and the identical column operation now yields
\[
                         v_p(W_{2M,M})\ge4.                         \tag{3}
\]
The two depths have different coefficients, $2$ and $4$. The upper bound (1) applies to this very determinant, with $j=2,k=1$; nonzero characteristic-zero value and (1) do not force failure of (3) at infinitely many primes. The raw Wilson/Lucas normalizations of all central weights are already proved in R24. They concern the actual $J_d$ coefficients here and are not an identification with the distinct two-variable Kronecker diagonal $h_{m,m,d}$.
