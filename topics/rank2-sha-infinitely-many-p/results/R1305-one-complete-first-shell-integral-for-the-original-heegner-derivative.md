# R1305. One complete first-shell integral for the original Heegner derivative

**Proved.** The original positive weights have a complete asymptotic first jet along $k=p^h$. Its original denominator is the nonzero logarithm of a fixed algebraic point, and its numerator is a single endpoint integral whose apparent poles cancel on the full tame sum. Its cross-prime nonvanishing remains open.

Let $A=E_{-72}$, $P_0=(6,12)$, and use the original two indefinite Heegner maps and their integral global ratio $F$. In the common frame of the whole-disk and Picard--Fuchs comparisons let $p>7$ be sufficiently large and inert, $d=p+1$, $u$ the strict integral tame coordinate of linear coefficient one in the algebraic parameter $t$, and $\tau=B(t)/A(t)$ the common horizontal period coordinate with $\tau'(0)=1$. As earlier, the notation $A(t)$ designates a period and $A$ without an argument designates the target elliptic curve. Denote by $\alpha_{\rm old}\ne0$ the fixed scalar with $p_E=\alpha_{\rm old}P_0$ in the physical global point space; $p_B=0$. In that space use the chosen $t_0$ representing $\gamma$ and its ratio $b=t_0/\bar t_0$ (or the consistent inverse). The precise local identity is
$$
 \frac{d\log_p(b)\,\alpha_{\rm old}\log_A P_0}{p}\ F'(0)
       =-\int_0^a J_B(z)\,\frac{dZ}{Z}.                                  \tag{1}
$$
Here all three functions and the endpoint are from the original marked disk. Write $X=u^d$, let $\alpha=X_C$ at a first quasi-canonical point of level $p$, put $a=\alpha/p$, and set
$$
 z=X/p,\qquad Z=\tau^d/p,\qquad
 J_i(z)=\frac{\log_A W_i(pz)}{pd}\quad(i=B,E),
$$
where $W_i$ is the full original tame sum of the centered old point-map germ. The endpoint $a$ belongs to the unramified coefficient field and is a unit. The product in (1) is an ordinary overconvergent differential on a disk containing both endpoints; a chosen additive integration constant or a separate regularization at its first-shell zero is unnecessary. In particular the scalar on the left multiplying $F'(0)$ is nonzero for every admissible $p$, even when the reduction of $\log_A(P_0)/p$ vanishes. Nonvanishing of this actual integral for infinitely many distinct $p$ remains open.

## The true binomial boundary and its full analytic unit

Choose $\pi^d=p$ for the proof only. On writing $u=\pi s$ the complete invariant function $u/\tau$ is overconvergent on $|s|\le1$: $u=t+O(t^2)$ and its inverse are integral, hence converge on a larger disk than $|u|\le|\pi|$. The period $B(t)/t$ is a Tate algebra unit on this disk by the uniform coefficient bounds, and remains one on a slightly larger disk. The series $A(t)$ is overconvergent here as well. Because $u/\tau$ is invariant under $\mu_d$, its rescaled series belongs to the overconvergent algebra in $z=s^d$, with coefficients in the unramified field (powers $\pi^{dk}$ give $p^k$). Its reduction is $1+\lambda_p z$. To check it directly in the original algebraic chart, $u/t\equiv1\bmod\pi$ after scaling and $A(\pi s)/(B(\pi s)/(\pi s))\equiv1+\lambda_p s^d\bmod\pi$ by the first exceptional coefficient calculation. For invariant coefficients reduction modulo $\pi$ equals reduction modulo $p$ in the unramified ring.

The first-shell points are a single tame orbit. The true tame-invariant first-shell argument $a=\alpha/p$ is a zero of this function: the Gross--Hopkins period there has a pole, and $\alpha\ne0$. Its degree-one reduction shows a simple zero and excludes any further zero on the closed disk. Put $\lambda=-1/a\in\mathcal O^\times$, so $\bar\lambda=\lambda_p$. Dividing by the factor of this actual zero gives
$$
 u/\tau=(1+\lambda z)V(z),\qquad
 V(0)=1,\quad V\equiv1\bmod p,\quad V,V^{-1}\text{ overconvergent on }|z|\le1 .
$$
Division by the simple linear factor preserves analyticity on a slightly larger disk; reduction in the Tate algebra gives the indicated constant unit. Shrink the overconvergence radius, still keeping it greater than one, so that $\|V-1\|<p^{-1/(p-1)}$. Such a radius exists because its norm at one is at most $p^{-1}$. Hence $\log V$ and the exponential expansions used below converge there uniformly. The Bernstein or finite-degree truncations of the period functions are not used in this factorization.

The integral maps $W_i(X)$ start in $X\mathcal O[[X]]$, so $J_i$ are overconvergent on $|z|\le1$ by the formal logarithm on the smaller $X=pz$ disk. We have $J_i(0)=0$ and
$$ Z=\frac{z}{(1+\lambda z)^d V(z)^d}.                                    \tag{2}$$
The elliptic logarithm here is the full physical quantity. At the endpoint $a$, its numerator $\log_A W_i(\alpha)$ is the sum of the centered logarithms on the entire $d$-neighbor orbit. The uncentered sum is zero in the physical point space by $T_p$ of the actual weight-two parametrization, $a_p(i)=0$. Indeed the orbit consists of all cyclic order-$p$ quotients of the canonical predecessor with transported prime-to-$p$ marking; its center may be a predecessor with the opposite CM orientation. The Hecke equality applies at that predecessor regardless of its value. A fixed cusp change contributes cuspidal torsion and has zero elliptic logarithm. The $d$ subtracted center values are in the original marked target disk. Choose the even return progression of the whole-disk comparison for which its central marking is the fixed canonical one used for the old points $p_i$. This gives the full characteristic-zero values
$$
 J_B(a)=0,\qquad J_E(a)=-\alpha_{\rm old}\log_A(P_0)/p\ne0.               \tag{3}
$$

## Convergent weight jets of the genuine coefficients

For $k\ge1$ let $A_{i,k}=p^{k-1}h_{i,kd}$, keeping the exact fixed algebraic frame. The tame trace contributes its factor $d$ to the logarithmic coefficient, so $A_{i,k}=[Z^k]J_i(z(Z))$. Define
$$
 S_i(k)=\frac{A_{i,k}}{\lambda^k\binom{dk}{k}} .
$$
For positive integer $k$ the denominator is nonzero. Lagrange inversion applied to the exact relation (2) gives the finite formula
$$
 S_i(k)=\sum_{n=1}^{k}\lambda^{-n}
 [z^{n-1}]\bigl(J_i'(z)V(z)^{dk}\bigr)
 \frac{\prod_{j=1}^{n-1}(k-j)}{\prod_{j=1}^{n}(pk+j)} .                  \tag{4}
$$
Indeed, in the coefficient of $z^{k-1}$ before division by $k\lambda^k\binom{dk}{k}$, the term from $(1+\lambda z)^{dk}$ at degree $k-n$ is $\lambda^{k-n}\binom{dk}{k-n}$. Taking this binomial ratio proves (4).

For the asymptotic below take $k=p^h$ with $h\to\infty$. If $1\le n\le k$, then $v_p(k-j)=v_p(j)$ for $j<n$ and $v_p(pk+j)=v_p(j)$ for $j\le n$, including $j=k$. Thus the factorial quotient in (4) has absolute value $|1/n|_p$. Its value and derivative coefficients at zero are
$$
 c_n=\frac{(-1)^{n-1}}n,\qquad
 c_n'=-c_n\bigl(H_{n-1}+pH_n\bigr),
 \qquad H_n=\sum_{j=1}^n j^{-1},\ H_0=0 .
$$
For a uniform bound, divide the quotient by $c_n$. Its numerator factors become $1-k/j$, and the inverse of every denominator factor is $(1+pk/j)^{-1}$. Each $k/j$ in the numerator and $pk/j$ in the denominator is in $p\mathbf Z_p$. The ultrametric product and geometric-series bounds show that the remainder after its linear term has absolute value at most $|k|_p^2 p^{2\lfloor\log_p n\rfloor}$, uniformly in $n\le k$. This estimate remains valid if the crude right side is bigger than one at $n=k$. At the same fixed overconvergence radius $r>1$, $J_i'V^{dk}$ equals $J_i'(1+dk\log V)$ with error of norm $O(|k|_p^2)$. Its coefficients, as well as those of the two displayed terms, are bounded by a constant times $r^{-(n-1)}$ after extracting degree $n-1$, with the corresponding extra $|k|_p^2$ for the remainder. The polynomial growth in $n$ from the factorial bound is absorbed uniformly by this exponential decay. The tails $n>k$ of the two limiting coefficient series are $o(|k|_p^2)$: $k=p^h$ tends to infinity in the real sense while $|k|_p=p^{-h}$. This proves honest first-order asymptotics
$$ S_i(k)=S_i(0)+kS_i'(0)+O(|k|_p^2)$$
in the valuation norm, without asserting that the untruncated rational expression defines one analytic weight disk through all denominator poles. Summing the constant terms yields
$$
 S_i(0)=\sum_{n\ge1}c_n\lambda^{-n}[z^{n-1}]J_i'(z)=-J_i(a).
 \tag{5}
$$
In particular (3) supplies nonzero reference terms along every sufficiently large $k=p^h$, with no non-Wieferich condition. The unit $\binom{dp^h}{p^h}\equiv1\bmod p$ and $\lambda$ are harmless for the valuation. The eventual valuation of $p^{p^h-1}h_{E,dp^h}$ is exactly $v_p(\alpha_{\rm old}\log_A P_0/p)$, even when this is positive.

## Evaluation of the first numerator jet

Put $J=J_B=\sum J_n z^n$, with $J(0)=J(a)=0$. From the linear coefficient in (4) and $(-1)^{n-1}\lambda^{-n}=-a^n$,
$$
 S_B'(0)=-d\int_0^a J'(z)\log V(z)\,dz
            +\sum_{n\ge1}J_n a^n(H_{n-1}+pH_n).                          \tag{6}
$$
Convergence of all terms follows from the preceding common radius. For the harmonic terms use the polynomial primitives of $(1-t^{n-1})/(1-t)$ and $(1-t^n)/(1-t)$ on $[0,1]$ over the coefficient field, which give $H_{n-1}$ and $H_n$. Taking their convergent sums and applying $J(a)=0$ yields
$$
 \sum_n J_n a^n H_{n-1}=-\int_0^1\frac{J(at)}{t(1-t)}\,dt,\qquad
 \sum_n J_n a^n H_n=-\int_0^1\frac{J(at)}{1-t}\,dt .
$$
The quotients regularize at the endpoints because both endpoint values vanish, and overconvergence justifies termwise integration including division by the Taylor indices. Integrating the first term of (6) by parts has no boundary term. After substituting $z=at$, the complete form is
$$
 S_B'(0)=\int_0^a J(z)\left(d\,d\log V(z)-\frac{dz}{z}
                           +d\,d\log(1+\lambda z)\right)
         =-\int_0^a J(z)\,d\log Z(z).
$$
Here $d\,d\log$ means the integer $d=p+1$ times the logarithmic differential. Both apparent poles of $d\log Z$ on this disk, at $0$ and $a$, are removed by the same original numerator $J$; membership in the overconvergent algebra gives an unambiguous endpoint integral.

Finally $S_B(k)=F(b^{dk}-1)S_E(k)$ at every positive integer for which $S_i$ is defined, directly by the whole-disk comparison without dividing by a possibly zero reference coefficient. Along $k=p^h$, $b^{dk}-1=dk\log_p b+O(|k|_p^2)$, $F(0)=0$, and (3),(5) yield (1). The denominator of (1) is the product of an explicit nonzero weight factor and the actual fixed nontorsion elliptic logarithm, rather than a moving nonzero term chosen from a progression. The period ratio, first-shell endpoint and original map $J_B$ remaining in the integral all depend on the study prime. No argument here shows an infinite set of nonzero values of this integral.
