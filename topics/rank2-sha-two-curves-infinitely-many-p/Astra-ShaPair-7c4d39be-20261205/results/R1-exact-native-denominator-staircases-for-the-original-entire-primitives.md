# R1. Exact native denominator staircases and genuine translated minors for the original entire primitives

**Proved intermediate result.** The original second dilation primitive has a universal singular summand at each eligible ordinary prime. We compute its exact leading reductions at all power scales and the exact valuations of actual translation minors. This gives no new infinite supply of nonzero original Mellin coefficients.

## Setup and prior inputs

Use the original two signed Jacobi factors $P_d$, $d=137,219$, and their ordinary measures and entire functions from [053b R45](https://github.com/Rogerhu12/math-research-public/commit/d94391cd740af8ecb66aaa1e94f941bdbd82df8c). Use its complete annular law, unconditional simple Mellin zero, and integral division theorem, together with [053b R43 full autocorrelation](https://github.com/Rogerhu12/math-research-public/commit/45c9339897f801d98086b62e6e8ca5c01c07b03e). These are prior registered inputs; in particular infinitude of the corresponding usual primary implies $\operatorname{ord}_T M_d\ge2$. We do not assume finiteness of the full Tate–Shafarevich group.

Fix a sufficiently large good split study prime $p$ and an integer $b>1$ generating $\mathbb Z_p^\times$ topologically. In the ordinary unramified complete coefficient ring $W$ of R45 put
$$
 A=\varepsilon_d/\bar\pi,\quad u=\pi/\bar\pi,\quad
 \ell_b=\log\langle b\rangle/\log(1+p),\quad Q_b=(b^{p-1}-1)/p .
$$
The first, third and fourth quantities are units and $v_p(u)=1$. All valuations satisfy $v_p(p)=1$. Let $t=-x/y$ be the native parameter on $E_1:y^2=x^3-x$ and $z_E(t)$ its invariant logarithm with linear coefficient 1. The inverse of the ordinary integral multiplicative formal group frame is $X=X(t)\in W[[t]]$, with $X(t)=\kappa t+O(t^2)$, $\kappa=\Omega_p^{-1}\in W^\times$, and $z_E(t)=\Omega_p\log(1+X(t))$. Write
$$
 c=M'_d(0)/\ell_b,\qquad v=v_p(c)\in\mathbb Z_{\ge0}\cup\{\infty\},\qquad
 y(t)=Y_{b,2,d}(z_E(t)).
$$
Here $M_d$ is exactly the principal component of the original restriction to units, and $c=0$ is equivalent to $M'_d(0)=0$. The latter is necessary if the original usual primary is infinite, not asserted sufficient.

## 1. An exact singular summand

Let $\nu^\times=(p-1)^{-1}\sum_{\zeta\in\mu_{p-1}}\delta_\zeta$ be the unit probability measure on the actual Teichmüller subgroup. Extend it to a bounded centered measure on $\mathbb Z_p$ by
$$
 \nu(f)=\sum_{j\ge0} A^j\int(f(u^jx)-f(0))\,d\nu^\times(x).
$$
The terms tend to zero by uniform continuity and $v_p(u)=1$; the ultrametric inequality proves boundedness. The total mass is zero. Its positive moments are precisely
$$
 \nu_m=\frac{\mathbf1_{p-1\mid m}}{1-Au^m},\quad m>0. \tag{1}
$$
This geometric series converges; on its nonzero support $\nu_m\equiv1\bmod p$.

By R45 the integral first primitive is the transform of the centered bounded measure $\eta_1$ obtained by dividing by $[b]_*-1$ on the units and extending with the same original annular law. Its trivial tame component is $M_d(T)/((1+T)^{\ell_b}-1)$; its augmentation is $c$ since $M_d(0)=0$. Thus $\eta_1^\times-c\nu^\times$ has zero trivial tame augmentation. It has another integral divided measure on the units: in each nontrivial tame component division is by a unit, and in the trivial component it is division by $T$ times a unit. Extending this divided measure through zero by the same annular law yields an integral transform $G(X)\in W[[X]]$, of constant term zero.

Define the formal centered inverse of $\nu$ by
$$
 F(X)=\sum_{m\ge1}\frac{\nu_m}{m!(b^m-1)}\log(1+X)^m. \tag{2}
$$
Every coefficient is a finite sum. In characteristic zero substitution $X\mapsto(1+X)^b-1$ multiplies the logarithm by $b$, giving $([b]^*-1)F=\widehat\nu$. All extensions commute with $[b]_*$ and have zero total mass, so $([b]^*-1)G=\widehat\eta_1-c\widehat\nu$ on the whole group. The centered formal inverse is unique: in logarithmic coordinates its positive-degree multipliers are $b^m-1\ne0$. We have the exact identity
$$
 y(t)=\mathcal G(t)+c\mathcal F(t),\quad
 \mathcal G(t)=G(X(t))\in W[[t]],\quad \mathcal F(t)=F(X(t)). \tag{3}
$$
This retains the full original measure, including the nonunit contribution. The auxiliary probability measure describes only the singular summand after division.

## 2. Leading reduction at every power scale

Adjoin $\rho$ satisfying $\rho^{p-1}=-p$ (Eisenstein); write bars for reduction to the residue field. For every integer $e\ge0$ put $B_e=(p-1)p^{e+1}$ and $U=(\bar\kappa Z)^{(p-1)p^e}$. Then through degrees strictly below $B_e$ the coefficients of $p^e\mathcal F(\rho Z)$ are integral, and
$$
 \overline{p^e\mathcal F(\rho Z)}
 =\bar Q_b^{-1}\sum_{j=1}^{p-1} U^j/j\pmod{Z^{B_e}}. \tag{4}
$$
This is a coefficientwise assertion, not boundary convergence.

Indeed $\rho^{-1}\log(1+\rho Z)$ is integral and reduces to $Z-Z^p$. For its coefficient of degree $n$, the valuation is $(n-1)/(p-1)-v_p(n)\ge0$, with equality only at $n=1,p$: use $n\ge p^{v_p(n)}\ge1+(p-1)v_p(n)$, with strict inequality in the latter for $v_p(n)\ge2$. At $n=p$ the scalar is $\rho^{p-1}/p=-1$. Since $\rho^{-1}X(\rho Z)$ reduces to $\bar\kappa Z$, the normalized composed logarithm reduces to $V-V^p$ for $V=\bar\kappa Z$.

The scalar of its $m$th power in the scaled (2) is zero unless $m=(p-1)h>0$. For $m<B_e$ we have $h<p^{e+1}$. Legendre's formula and lifting the exponent give
$$
 v_p\left(\frac{p^e\rho^m\nu_m}{m!(b^m-1)}\right)
 =e+\frac{s_p(m)}{p-1}-1-v_p(h)\ge0, \tag{5}
$$
where $s_p(m)$ denotes the digit sum. A positive multiple of $p-1$ has digit sum at least $p-1$. Equality in (5) holds exactly for $h=jp^e$, $1\le j<p$, whose corresponding $m$ has digits $j-1,p-j$ at places $e+1,e$. For these $m$,
$$
 v_p(m!)=jp^e-1,\quad
 m!/p^{jp^e-1}\equiv-1,\quad
 (b^m-1)/p^{e+1}\equiv jQ_b \pmod p .
$$
The factorial unit part follows by recursively removing factors of $p$: Wilson gives $(-1)^{v_p(m!)}$ times the product of digit factorials, here $(-1)^{j-1}(j-1)!(p-j)!=-1$. The last congruence follows by successive binomial expansions. Since $\rho^m=(-p)^{jp^e}$ and $\nu_m\equiv1$, the surviving scalar is $(-1)^{j+1}/(j\bar Q_b)$.

The full reduction therefore sums all these powers, not just one term. In characteristic $p$,
$$
 (V-V^p)^{(p-1)p^e}=U(1-U)^{p-1}\equiv U/(1-U)\pmod{U^p}.
$$
Hence the alternating sum of powers with coefficients $(-1)^{j+1}/j$ reduces to $\sum_{j=1}^{p-1}U^j/j$ modulo $U^p$: this is the identity $\log(1+U/(1-U))=-\log(1-U)$ truncated below degree $p$, with all denominators units. This proves (4).

## 3. Exact original coefficient valuations

The coefficients of $\mathcal F$ have integral-valued $p$-valuations (they belong to $\operatorname{Frac}(W)$). Formula (4) gives
$$
 v_p([t^n]\mathcal F)\ge-e-\lfloor n/(p-1)\rfloor,\qquad 0\le n<B_e. \tag{6}
$$
At $n=j(p-1)p^e$, $1\le j<p$, equality holds, and
$$
 p^{e+jp^e}[t^n]\mathcal F\equiv
 (-1)^j\bar\kappa^n/(j\bar Q_b)\pmod p . \tag{7}
$$
For other $n$ divisible by $p-1$ in this window the bound (6) improves by one, because their reduced coefficients vanish. The signs in (7) use $\rho^n=(-p)^{jp^e}$.

For finite $v$, (3) gives
$$
 v_p([t^n]y)\ge\min(0,v-e-\lfloor n/(p-1)\rfloor),\qquad n<B_e.
$$
If $e+jp^e>v$ the integral summand cannot cancel the singular one at the corresponding special degree, and
$$
 \boxed{v_p([t^{j(p-1)p^e}]y)=v-e-jp^e.} \tag{8}
$$
The normalized residue is (7) multiplied by $\overline{c/p^v}$. If $c=0$ all coefficients are integral. If $v=e+jp^e-1$, all earlier degrees are integral by (6), while the coefficient at $j(p-1)p^e$ has valuation $-1$. In particular for $0\le v\le p-2$ the first nonintegral native coefficient occurs at $(v+1)(p-1)$. For every finite $v$ some $e$ satisfies $e+p^e>v$, so (8) supplies an explicit finite order detecting nonintegrality, even if the first original Mellin coefficient is divisible by arbitrarily many powers of $p$. This supplements, rather than reproves, the prior R45 ordinary radius jump.

## 4. Genuine translation minors

Use the actual integral native formal group law $F_E(t,T)$, and write $V_a(t)=[T^{2a}]y(F_E(t,T))$. Since $F_E(\rho Z,\rho W)/\rho$ reduces to $Z+W$, (4) applies to the translated singular series with $Z$ replaced by $Z+W$.

For finite $v$, choose $e\ge0$, $1\le j<p$, $m=j(p-1)p^e$ and $\delta=e+jp^e-v>0$. Choose distinct even nonnegative integers $h_i=l_i p^e$, $0\le l_i\le p-j$, for $1\le i\le s$. Set $H=\max h_i$ and require
$$
 H<\min((p-1)p^e,(p-1)\delta). \tag{9}
$$
Consider the actual rational jet submatrix
$$
 C_{i,l}=[t^{m-h_i}T^{h_l}]y(F_E(t,T))=[t^{m-h_i}]V_{h_l/2}(t).
$$
Then
$$
 \boxed{v_p(\det C)=-s\delta.} \tag{10}
$$

Multiply row $i$ by $\rho^{m-h_i}$ and column $l$ by $p^{e-v}\rho^{h_l}$. For the scaled matrix, (3)–(4) give integral singular entries. The integral summand has strictly positive valuation, since its minimum total degree is $m-H$ and the scaling contributes at least $\delta-H/(p-1)>0$. All total degrees are strictly between the neighboring multiples of $(p-1)p^e$ around $m$ and below $B_e$. Thus the reduction of the scaled matrix is diagonal, because only total degree $m$ contributes in (4) and the $h_i$ are distinct. Its diagonal entries are
$$
 \frac{\overline{c/p^v}\,\bar\kappa^m}{j\bar Q_b}\binom{m}{h_i}.
$$
Lucas's theorem makes each binomial a unit: the two digits of $m$ are $j-1,p-j$ at places $e+1,e$, and the only possible nonzero digit of $h_i$ is $l_i\le p-j$ at place $e$. The scaled determinant is a unit. The net valuation shift is $s(e-v)+(\sum_i(m-h_i)+\sum_l h_l)/(p-1)=s\delta$, proving (10).

For $v\le p-3$ take $e=0,j=v+1,\delta=1$, $h_i=0,2,\dots,2(s-1)$ with $2(s-1)\le\min(p-j,p-2)$. In this case every entry has valuation at least $-1$: apply the coefficient bound (6) to the scaled translated series, whose total degrees are strictly below $(j+1)(p-1)$. Together with (10), this shows that $pC$ is integral invertible, and every local Smith exponent of $C$ is $-1$. For $c=0$ every corresponding native jet is integral by (3).

**Remaining gap.** These are exact local valuations of actual selected minors, but the row indices may vary with the prime and $v$. Negative valuations at successful primes are not positive valuations of one fixed nonzero global minor under simultaneous failure. No strict net arithmetic gain against global height and other denominators, and no infinite set with nonzero original $M'_d(0)$, has been proved. This is not either completion standard, nor a repeat of the R46 nongenerating-base codimension bound.
