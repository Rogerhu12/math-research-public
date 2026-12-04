# R10. The whole centered Gaussian harmonic sum and the original first-division logarithm

**Proved local calculation.** For each of the two original curves, the first error made by replacing the Teichmüller inverse in the full negative moment by the ordinary reciprocal of centered Gaussian representatives has uniformizer valuation exactly $p+4$ for every sufficiently large split $p$. The valuation needed to read the original CLS residue is $4(p-1)+1$. The calculation permits further corrections or a different determinant construction.

Use [R8](R8-original-single-first-division-unit.md), in particular its fixed minimum $R_d$ with the full original marking, the same connected first division generator $T$ of $E_1[\pi]$, and $t=-x/y$. Work at the place over the primary $\pi$ in $p=\pi\bar\pi$. Put $\tau=t(T)$, $m=p-1$ and normalize $v_\tau(\tau)=1$. The ordinary formal isomorphism over the completed unramified extension with linear coefficient a unit shows $v_\tau(p)=m$. All quantities may be compared in its compositum with $\mathbf Q_p(\zeta_p)$. Write $\omega$ for the local Teichmüller character, and let
$$
 B_\pi=\{\alpha\in\mathbf Z[i]:
 |\Re(\alpha/\pi)|<1/2,\ |\Im(\alpha/\pi)|<1/2\}.
$$
There are no boundary points because $p$ is odd and $\bar\pi\alpha$ is a Gaussian integer. This is a full set of $p$ representatives and is stable under multiplication by $i$. Write $B_\pi^\times=B_\pi\setminus\{0\}$, and
$$
 \Delta_{d,\pi}=\sum_{\alpha\in B_\pi^\times}
   \bigl(\omega(\bar\alpha_{\pi})^{-1}-\alpha^{-1}\bigr)
       \log_p R_d([\alpha]T),
$$
where $\bar\alpha_{\pi}$ denotes the residue class of $\alpha\bmod\pi$, not complex conjugation. In the formulas below an overline without this subscript denotes Gaussian conjugation. Set $c=[t^5]\log R_d(t)$. Then
$$
 \frac{\Delta_{d,\pi}}{\pi\tau^5}
       \equiv \frac{7c}{60\bar\pi^3}\pmod{\tau}.                   \tag{1}
$$
In particular $v_\tau(\Delta_{d,\pi})=m+5=p+4$.

## Proof of the full-sum error

The fixed local series $R_d=1+O(t^3)$ follows from $R_d(O)=1$, $R_d(-P)=R_d(P)^{-1}$ and $\partial\log R_d(O)=0$. The invariant logarithm is $z=t+O(t^5)$ because $[i]t=it$ and $[i]z=iz$. Thus $c=\partial^4 f_d(O)/5!$ for $f_d=\partial\log R_d$. Formula (1) in [R6](R6-first-division-moment-formula.md) makes $c$ a fixed nonzero algebraic number since $L(\bar\psi_d^5,5)$ has an absolutely convergent nonzero Euler product. In particular $c$ is a local unit outside a fixed finite set.

The weight difference in $\Delta$ changes by $i^{-1}$ under $\alpha\mapsto i\alpha$. Hence we can replace $\log R_d(Z)$ throughout by $\frac14\sum_{k=0}^3 i^{-k}\log R_d([i^k]Z)$ without changing the full sum. In the variable $t(Z)$ this retains precisely the powers with exponent $1\bmod4$, starting with $ct^5$. This statement can be evaluated at the actual first division points with an error of valuation strictly greater than five. Indeed the numerator in the $j$th term of $\log(1+(R_d-1))$ starts in degree $3j$. For $j<p$ the denominators are units. For $j\ge p$, $3j-mv_p(j)\ge2p+1$; for example $j\ge p^{v_p(j)}$ verifies the inequality when $p\mid j$, and the case $p\nmid j$ is immediate. Thus the logarithmic tail at $v_\tau(t)=1$ cannot supply low-degree terms after evaluation. All $[\alpha]t$ are integral local series with leading term $\alpha t$; every nonzero residue here gives valuation one at $T$. It follows that the replacement is $c\alpha^5\tau^5+O(\tau^6)$ uniformly for the finite sum. All weight differences are divisible by $\pi$.

Define $q_\pi(\alpha)=(\alpha^m-1)/\pi$. The equality $\omega(\bar\alpha_\pi)^{-1}=\alpha^{-1}(1+\pi q_\pi(\alpha))^{1/m}$ with the principal $m$th root gives
$$
 \frac{\Delta_{d,\pi}}{\pi\tau^5}
      \equiv\frac{c}{m}\sum_{\alpha\in B_\pi^\times}\alpha^4q_\pi(\alpha)
      \equiv \frac{c}{4\pi}\sum_{\alpha\in B_\pi}\alpha^4
      \pmod{\tau}.
$$
For the second step expand $\alpha^4=\omega(\bar\alpha_\pi)^4(1+\pi q_\pi(\alpha))^{4/m}$ modulo $\pi^2$ and use $\sum_{\mathbf F_p^\times}\omega^4=0$ for $p>5$.

Write $r+is=\bar\pi\alpha$. Both $r$ and $s$ independently run once through the centered integers of absolute value at most $(p-1)/2$: reduction of each is a nonzero linear functional on the line $\bar\pi\mathbf Z[i]/p\mathbf Z[i]$, and the centered representatives are unique. We have $r-is=\pi\bar\alpha$. Since $r\equiv is\bmod\pi$, expansion about their mean gives $(r+is)^4\equiv8(r^4+(is)^4)\bmod\pi^2$. Consequently
$$
 \sum_{\alpha\in B_\pi}\alpha^4
  \equiv 16\bar\pi^{-4}\sum_{r=-(p-1)/2}^{(p-1)/2}r^4
  =16\bar\pi^{-4}\frac{p(p^2-1)(3p^2-7)}{240}
  \equiv\frac{7p}{15\bar\pi^4}\pmod{\pi^2}.
$$
This proves (1) with the original full sum. In particular rank two's exact first two Mellin zeros do not remove this uncorrected error.

## The next weight digit

The exact weight to precision $\pi^4$ is
$$
 \alpha^{-1}\sum_{\ell=0}^3{1/m\choose\ell}(\pi q_\pi(\alpha))^\ell
 \pmod{\pi^4}.
$$
The leading fifth-degree coefficient for its quadratic correction involves $\sum\alpha^4q_\pi(\alpha)^2=(S_{4+2m}-2S_{4+m}+S_4)/\pi^2$, where $S_k=\sum_{B_\pi}\alpha^k$. Put $H_k=\sum_{|r|\le(p-1)/2}r^k$. For positive $4\mid k$, the exact even binomial expansion of $2^{k-1}(r^k+(is)^k)$ in $r+is$ and $r-is$ yields
$$
 S_k\equiv (2/\bar\pi)^kH_k
   -{k\choose2}(\pi/\bar\pi)^2
           \sum_{B_\pi}\alpha^{k-2}\bar\alpha^2\pmod{\pi^4}.
$$
For $k=4,4+m,4+2m$ the mixed sum reduces to $\sum|\alpha|^4$ modulo $\pi$. The second difference of $\binom{k}{2}$ is $m^2\equiv1\bmod\pi$. Thus the non-Faulhaber term in the indicated second difference, divided by $\pi^2$ and reduced modulo $\pi$, is exactly $-\bar\pi^{-2}\sum|\alpha|^4$. Writing $\pi=a+bi$ and $h=-b/a\bmod p$, the latter is the rational sum
$$
 \sum_{B_\pi}|\alpha|^4
    =\frac{2}{p^2}\left(H_4+\sum_{|r|\le(p-1)/2}r^2\langle hr\rangle^2\right),
$$
where the brackets choose the centered integer. In particular $h^2=-1\bmod p$. The identity keeps the moving slope and all boundary terms. No comparison of this or the remaining precision terms with a fixed small-rank rational matrix is claimed here.

## The cost of eliminating two resonant terms by integral CM dilations

Let $a_j$ be finitely many coefficients in the local integral ring (integers for actual products of units), indexed by Gaussian endomorphisms $j$. Replacing $\log R_d(Z)$ by $\sum_j a_j\log R_d([j]Z)$ multiplies its full Teichmüller logarithmic sum on $E_1[\pi]$ by
$$
 \Lambda=\sum_j a_j\omega(j\bmod\pi),\qquad \omega(0)=0.
$$
A unit $j$ permutes the division points; a nonunit contributes $\log_p R_d(O)=0$. For $1\le K<p$, put
$$
 P_K(Y)=Y\sum_{h=0}^{K-1}{-1-1/m\choose h}(Y-1)^h.
$$
This integral polynomial has degree at most $K$, has no constant term, and agrees with $Y^{-1/m}$ to order $K$ at $1$. Thus $\omega(j)\equiv jP_K(j^m)\bmod\pi^K$ for a local unit $j$. The same congruence holds for nonunits since $jP_K(j^m)$ is divisible by $j^{m+1}$ and $m+1=p\ge K$. Consequently
$$
 \sum_j a_jj^{1+\ell m}=0\quad(1\le\ell\le K)
 \quad\Longrightarrow\quad \Lambda\in\pi^K\mathcal O.
$$
A dilation eliminating all terms of degree $1\bmod4$ below $3m+1$ in the invariant logarithm coordinate of the marked unit eliminates the degrees $p=1+m$ and $2p-1=1+2m$. Both have nonzero coefficients on each original curve by R6 (1) and absolute Euler convergence. Since $[j]$ acts by $jz$ in this coordinate, the two vanishings force $\Lambda\in\pi^2\mathcal O$. The normalized original negative CLS moment already lies in $p^2$ by R8, so the product loses its mod-$p^4$ detection. No assumption on $\sum_ja_jj$ is needed, as the degree-one term is zero originally.

A fixed-order filter below $p$, or a filter preserving either resonant degree, need not meet these hypotheses. Neither this cost nor (1) excludes an elliptic kernel, complete higher corrections, or a different fixed-matrix construction.
