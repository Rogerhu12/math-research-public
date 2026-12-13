# The first uncancelled character gives the exact torsion radius and one fixed integer multiplier tests every ordinary study prime

Use the fixed curve $A:y^2=x^3+225$, marked source $G$, Néron variable $t=-x/y$, and the additive difference inverses of the [mixed-source theorem](2026-12-13-differential-independence-of-all-mixed-prime-inverses-and-the-precise-local-pole-filtration-of-the-original-source.md). At a large good ordinary prime $p$, the multipliers $\delta_i$ need only be $p$-adic units of infinite order. They can be chosen once over $K$, independently of all study primes. Write
$$
 \prod_i(\sigma_{\delta_i}-1)^{h_i} Y=P(\sigma_{\delta_i})G,\qquad Y(O)=0,
 \quad H=\sum_i h_i>0,\qquad r_c=p^{-1/\varphi(p^c)}\quad(c\ge1),
$$
where $P$ is integral Laurent at the study place. Multiplication by these units on the formal group is encoded by $\sigma$. All radii below concern the zero-constant power series in $t$. We also allow projection of both sides to a specified set of tame components.

Here is a uniform consequence. In the invariant additive coordinate $z$, write $G=\sum a_nz^n$. Use just the **single global inverse** with coefficients $a_n/(2^n-1)^4$. At each sufficiently large split $p$ take its elementary $(p-1)$-section
$$
        Y_p(z)=\sum_{\substack{n>0\\p-1\mid n}}
                        \frac{a_n}{(2^n-1)^4}z^n,\qquad
        Y_p(\log_A(t))=\sum_{n>0} b_{p,n}t^n.                         \tag{1}
$$
Both series in (1) have coefficients in the fixed original coefficient field. At **every** such $p$, irrespective of the order of $2$ modulo $p^2$ or any higher power,
$$
 \begin{array}{ll}
 d_p(G)<4:&\displaystyle \liminf_n v_p(b_{p,n})/n=-1/(p-1),\\
 d_p(G)\ge4:&\displaystyle \liminf_n v_p(b_{p,n})/n\ge-1/(p(p-1)).
 \end{array}                                                         \tag{2}
$$
Thus for any $t_*^p=p$ the terms $b_{p,n}t_*^n$ have lower valuation slope $-1/(p(p-1))$ in the first case and at least $(p-2)/(p(p-1))$ in the second. Their divergence at this single algebraic radius suffices for finiteness of the entire usual primary on $A/\mathbf Q$. The point in the formal Néron branch with $t=t_*$ has global degree at most $3p$: its $x$-coordinate satisfies $t_*^2x^3-x^2+225t_*^2=0$ and $y=-x/t_*$. Equally one may test at any first connected division point of a genuine unramified depth-one nontorsion point. Such a point has valuation $1/p$ in the Néron parameter. For example take the local formal branch at $t=p$, which is globally algebraic of degree at most three and is nontorsion at all large $p$ by injectivity of the logarithm on this unramified formal disk. No identification of the separate composition values across torsion boundaries is needed: (1) is one Taylor series in $t$.

## The conductor rule

Let $\eta$ range over finite characters of $\mathbf Z_p^\times$ in the retained tame components, and put
$$
                  m(\eta)=\sum_{\eta(\delta_i)=1}h_i .
$$
Only finitely many $\eta$ have $m(\eta)>0$, because each $\delta_i$ generates an open subgroup in $\mathbf Z_p^\times$. Let $v(\eta)$ denote the central order of the Mellin transform of the unit restriction of the numerator $P(\sigma)G$ twisted by $\eta$. Concretely it is the order in $s$ of the integral of $\eta(x)\langle x\rangle^s$ near $s=0$; an identically zero numerator has infinite order. Give every character trivial on $1+p\mathbf Z_p$ the level $c=1$, including the trivial character, and assign level $c$ to a wild character of exact conductor $p^c$.

If $v(\eta)\ge m(\eta)$ for all retained $\eta$, the inverse is integral on the entire open unit disk. Otherwise let $c$ be the smallest level with $v(\eta)<m(\eta)$. Its radius is **exactly $r_c$**. In particular (2) follows without assuming that $2$ generates any of the finite unit groups. Indeed the sum over the $p-1$ tame scalar automorphisms selects precisely the terms with $p-1\mid n$ in additive coordinates. In that branch only the trivial character has level one, with required order four and actual order $d_p(G)$. Every other possible obstruction has level at least two.

## The radius upper bound

Use the integral ordinary coordinate $u$ with multiplicative formal law over completed unramified coefficients. Its Gauss radii up to one are the same as in $t$. The logarithm tests in the [first-torsion proof](2026-12-13-failure-of-the-original-ordinary-inverse-has-exactly-the-first-torsion-radius-and-is-detected-by-second-division-of-any-nontorsion-point.md) extend to $f_{\eta,j}(x)=\mathbf1_{\mathbf Z_p^\times}\eta(x)\log_p^j\langle x\rangle$. At level $c$,
$$
             v_p(\Delta^n f_{\eta,j}(0))
                    \ge n/\varphi(p^c)-O_{p,c,j}(\log(n+2)).          \tag{3}
$$
Indeed expand the logarithm on each unit class $a+p^c\mathbf Z_p$. Its degree-$k$ coefficient has valuation $\ge-O_{p,j}(\log(k+2))$. For $k\le n$ use Fourier averaging over $\zeta^{p^c}=1$ and expand $(Z\,d/dZ-a)^k(Z-1)^n$ at $Z=\zeta$. The factor $(n)_l$ contributes $\ge l/(p-1)-O_p(\log(n+2))$ and the remaining power contributes at least $(n-l)/\varphi(p^c)$, with only $l=n$ surviving at $\zeta=1$. For $k>n$ the power of $x-a$ itself contributes at least $ck$. The Fourier denominator $p^c$ and the fixed character values do not impair (3).

As in the cited proof, if $Y$ converged on a disk larger than $r_c$, pairing its coefficient sequence with these Mahler coefficients would be continuous and would intertwine $\sigma_\delta$ with replacing $x$ by $\delta x$ in the test. The addition of a tame projection uses the same identity and preserves the selected test. On its log-polynomial part a factor $\sigma_\delta-1$ lowers degree whenever $\eta(\delta)=1$ and never increases degree. Thus the numerator would annihilate the tests of degree $j<m(\eta)$, giving $v(\eta)\ge m(\eta)$. This proves the upper bound at each failing character.

## Cancelling the low roots in the integral Iwasawa algebra

The unit restriction $G^\circ=(1-(\pi/p)\sigma_\pi)G$ has an integral additive measure supported on $\mathbf Z_p^\times$ in the original comparison. On every closed disk of radius $r<1$ the operator $1-(\pi/p)\sigma_\pi$ is invertible on zero-constant series. Indeed $\pi/p$ is a unit and $\|(1+u)^\pi-1\|_r\le\max(p^{-1}r,r^p)<r$, by factoring the multiplier as $p$ times a $p$-adic unit automorphism. Substitution is therefore a strict contraction on that space. The same operator and its inverse preserve integral zero-constant series, by triangularity in each finite degree. It commutes with the tame projections and all multipliers. It suffices to prove the lower bound for the unit restriction.

On the tame component $\chi$, set $\gamma=1+p$, $w_i=\log_p\delta_i/\log_p\gamma$. The denominator factor in $\mathcal O[[X]]$ is $\chi(\delta_i)(1+X)^{w_i}-1$. If $\chi(\delta_i)\ne1$ this is a unit. Otherwise it is a unit times $(1+X)^{p^{v_p(w_i)}}-1$, since $w_i/p^{v_p(w_i)}$ is a unit. After adjoining the finitely many roots needed, the denominator is a unit times linear factors $1+X-\xi$. Their multiplicities are precisely $m(\eta)$ with $\eta|_{\mu_{p-1}}=\chi,\ \eta(\gamma)=\xi$. The order $v(\eta)$ is the order of the numerator series at $X=\xi-1$, since changing weight there has a nonzero linear coefficient. If the order is sufficient, the corresponding powers divide integrally, by division at a point in the maximal ideal. In detail the difference quotient of a bounded series at $\alpha$ with $|\alpha|<1$ is bounded, by the geometric formula for $X^n-\alpha^n$; iterate. In the absence of any failing root, the resulting bounded Mellin series gives a bounded measure on each unit component and hence an integral additive solution. Subtract its constant to select the zero-constant solution, which does not change the cleared equation. Uniqueness follows in additive coordinates since each $\delta_i^n-1$ is nonzero for $n>0$.

If the first failure has level $c\ge2$, cancel the inverse of the unit and all denominator factors of levels $<c$ in this integral algebra. The resulting bounded measure has an integral additive transform. To recover the desired solution it is enough to invert the remaining operators $\sigma_\gamma-\xi$ on each closed disk of radius $r<r_c$. Indeed the correspondence for a polynomial in $\sigma_\gamma$ is pushforward of the measure, or equivalently multiplication by the identical polynomial in $1+X$. Any unit series in $X$ acts by its convergent series in $\sigma_\gamma-1$ on these disks: $\|\sigma_\gamma-1\|\le\max(p^{-1},r^{p-1})<1$, by taking the difference of the two substitutions on each monomial and using $\gamma=1+p$. General unit exponents agree by continuity from their nonnegative integral approximants. Consequently the unit factors also commute with the operators on the analytic disks. Constants may again be subtracted after solving, and the unique positive coefficient solution is the specified germ.

## Analytic inversion of every higher root

For $c\ge2$ put $k=c-2$. We claim the spectral radius of $\sigma_{\gamma^{p^k}}-1$ on the Gauss algebra of any fixed radius $r<r_c$ is strictly less than $r_1$. Indeed
$$
                \|\log(1+u)\|_r < p^{c-1}r_1 .
$$
To check this, the terms of degree $n$ in the logarithm have size at most $p^j r^{p^j}$ when $v_p(n)=j$. At $r_c$ these values reach their common maximum for $j=c-1,c$, as follows by taking successive ratios; shrinking $r$ gives the strict inequality. For $|y|$ in a disk of some radius $R>1$, the map
$$
  1+u\longmapsto (1+u)
       \exp\big((\exp(p^k y\log_p\gamma)-1)\log(1+u)\big)
$$
therefore defines the substitutions for $\gamma^{p^k y}$ analytically in $y$, with operator values bounded by one on the radius-$r$ algebra. To check the bound take $R$ sufficiently close to one. When $r\ge r_1$ the outer exponential has argument strictly smaller than $r_1\le r$, since $|p^k\log_p\gamma|=p^{-(c-1)}$. When $r<r_1$ the logarithm has norm $r$ and the argument has norm strictly smaller than $r$. In both cases the image of $u$ has norm at most $r$. For integral $y$ this formula agrees with the usual substitution by formal power series and then analytic convergence.

For any input of norm at most one, its substituted family has $y$-Taylor coefficients of norm at most $R^{-j}$, after reducing $R>1$ slightly if necessary. Taking the $n$th forward difference at $y=0$ bounds the operator norm of $(\sigma_{\gamma^{p^k}}-1)^n$ by $|n!|R^{-n}$, since $\Delta^n y^j(0)=n!\,\left\{\begin{smallmatrix}j\\n\end{smallmatrix}\right\}$ for $j\ge n$ and vanishes for $j<n$. This proves the claimed strict spectral-radius bound. A remaining $\xi$ has order at least $p^{c-1}$; hence $|1-\xi^{p^k}|\ge r_1$. A Neumann series now inverts
$\sigma_{\gamma^{p^k}}-\xi^{p^k}$, and the finite difference-of-powers factorization inverts $\sigma_\gamma-\xi$. Performing these inversions gives the claimed lower radius $r_c$.

For $c=1$ the lower bound $r_1$ follows directly from the additive coefficient series. At every unit $\delta_i$ of infinite order one has $v_p(\delta_i^n-1)\le C_{p,\delta_i}+v_p(n)$ whenever the denominator is not a unit. Dividing by the finite list of powers does not shrink the additive radius. Combining this with (3) completes the conductor rule and (2). The order inequality $d_p(G)\ge 2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$ and evenness of this excess supply the stated finiteness implication. The frequency of the divergent alternative for the single fixed multiplier remains open.
