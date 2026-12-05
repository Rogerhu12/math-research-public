# R45 supplement. The exact ordinary radius jump and the common inert radius of the fixed entire primitives

Use the fixed lemniscatic uniformization $x=\wp(z)$ of $y^2=x^3-x$, with $s=\sigma/U=1/\sqrt{x}=z+O(z^5)$ and $c=ds/dz$, so $c^2=1-s^4$ and $c(0)=1$. For each original $d=137,219$ write $P=P_d$ and let $Y_r=Y_{b,r,d}$ be [R45's fixed entire function](R45-original-annular-measures-and-integral-entire-dilation-primitives.md); put $Y_0=P$. Its Taylor coefficients in the variable $z$ are
$$
 [z^m]Y_r=\frac{P^{(m)}(0)}{m!(b^m-1)^r}\qquad(m\ge1).
$$
All series have constant zero. Radii are measured in the original elliptic parameter $s$ and normalized by $|p|_p=p^{-1}$. Replacing $s$ by $t=-x/y$ preserves all radii below 1, since $t=s/c$ and both changes of parameter are integral at odd primes.

## Ordinary primes

Let $p$ be sufficiently large and split, and suppose the fixed integer $b>1$ topologically generates $\mathbb Z_p^\times$. Write $h=\operatorname{ord}_T M_d$ for the original principal Mellin series of R43 and R45. This is finite by the nonzero original series; the comparison of Iwasawa invariants gives $\mu(M_d)=0$. The radius of $Y_r(z(s))$ is at least 1 when $0\le r\le h$. For every $r>h$ its radius is exactly
$$
                             p^{-1/(p-1)}.                                      \tag{1}
$$

Indeed, R45 gives integrality in the first case. For a lower bound in the second, $P^{(m)}(0)\in\mathbb Z$ and $v_p(b^m-1)=O_{p,b}(\log(2m))$ by lifting the exponent. Thus the radius in $z$ is at least (1). The ordinary integral formal group isomorphism $\iota:\widehat{\mathbb G}_m\longrightarrow\widehat E$ over $W(\overline{\mathbb F}_p)$ sends $z$ to $\Omega_p\log(1+X)$ with $\Omega_p$ a unit. On the open disk (1) logarithm and exponential are inverse isometries. The integral formal parameter changes preserve each disk of radius less than 1. This proves the same lower bound for $s$.

If $Y_r$ converged on a larger disk then so would $Y_{h+1}=\mathscr D_b^{r-h-1}Y_r$, where in the multiplicative parameter $\mathscr D_b f(X)=f((1+X)^b-1)-f(X)$. This substitution preserves disks of radius less than 1. Use $\mathscr D_bY_{h+1}=Y_h$ and sum over $X=\zeta-1$ for all $\zeta^p=1$. The left side sums to zero by permutation. By R45 the integral $Y_h$ corresponds to a bounded measure $\eta_h$ of total mass zero; for $h=0$ this is $\mu_d$. Its mass on the units is the nonzero constant coefficient of
$$
                 \frac{M_d(T)}{((1+T)^{\ell(b)}-1)^h},
$$
where $\ell(b)=\log\langle b\rangle/\log(1+p)$ is a unit. Finite additive Fourier orthogonality therefore gives
$$
 \sum_{\zeta^p=1}\widehat\eta_h(\zeta-1)
       =p\,\eta_h(p\mathbb Z_p)=-p\,\eta_h(\mathbb Z_p^\times)\ne0.
$$
This contradiction proves (1). In particular the radius jump for $r=2$ distinguishes an exact first Mellin zero from an exact double zero. Divisibility of its first derivative by $p$ alone does not produce the jump.

## Inert primes

For every sufficiently large $p\equiv3\bmod4$, both actual curves, every fixed $b>1$ and every $r\ge0$, the exact radius is
$$
                      R_p=p^{-p/(p^2-1)}.                                      \tag{2}
$$
No generating condition at $p$ enters this calculation.

Put $c_k=\binom{2k}{k}4^{-k}$ and $L(s)=\log U(z(s))$. The half-period identity $-(\wp(z+T_0))=1/\wp(z)=s^2$ gives $\partial_z^2\log U=s^2$, with zero first derivative at zero. Since $dz/ds=(1-s^4)^{-1/2}$, for $4\mid m$, $m>0$, this gives
$$
 a_m=[s^m]L=\frac{1}{m}\sum_{4k+3<m}
                 \frac{c_k c_{(m-4k-4)/4}}{4k+3}.
$$
Other coefficients vanish. At $m=p+1$ only $4k+3=p$ contributes a denominator $p$, and $k=(p-3)/4<p/2$ gives $c_k$ a unit. Hence $v_p(a_{p+1})=-1$ and $p a_{p+1}\equiv c_{(p-3)/4}/(p+1)\pmod p$.

For $\lambda=p/(p^2-1)$ the inequality $v_p(a_m)+m\lambda>1/(p-1)$ holds at all positive $m$ except $m=p+1$, where equality holds. Indeed the coefficients below $p+1$ are integral and $m\ge4$. Between $p+1$ and $2p$ their valuation is at least $-1$. For $2p\le m<p^2$ it is at least $-2$, and the first multiple of four in this range is $2p+2$. For $m\ge p^2$ use $v_p(a_m)\ge-2\lfloor\log_p m\rfloor$; the linear term dominates on each interval $[p^j,p^{j+1})$, starting at $j=2$ for $p\ge7$. The lower bound tends to infinity with $m$, and after division by $m$ its margin above $1/(p-1)$ tends to the positive number $\lambda$. Thus one can slightly decrease $\lambda$ while preserving the strict inequalities for the series with its $m=p+1$ term removed. Its exponential and its inverse converge on a disk strictly larger than (2). The separated factor $\exp(d\,a_{p+1}s^{p+1})$ has radius exactly (2) for $p\nmid d$. In the formula $P=U^d A_d(s^4)$, with the additional factor $c$ for $219$, the old factor divided by $s^4$ and its inverse are integral on the open unit disk at all sufficiently large $p$; its constant is $1360$ or $-960$. This proves (2) for $P(z(s))$. For example its first nonintegral coefficient is at $s^{p+5}$, and $p$ times that coefficient reduces to $dA_d'(0)c_{(p-3)/4}/(p+1)$.

To pass to the other $Y_r$, the series $z(s)=\sum_{k\ge0}c_k s^{4k+1}/(4k+1)$ is an isometry with analytic inverse on the strictly larger closed disk of radius $p^{-1/(2p)}$. For a nonlinear term of degree $m=4k+1$, its size relative to $s$ there is strictly less than one: the first possible positive multiple of $p$ of this form is $3p$, all $m<p^2$ have at most one denominator $p$, and for $m\ge p^2$ one has $(m-1)/(2p)>\lfloor\log_p m\rfloor$ for $p\ge7$. The bounds tend to infinity, giving a uniform contraction for the nonlinear part. The radius of $P(z)$ therefore equals (2). Dividing coefficient $m$ by $(b^m-1)^r$ leaves the precise Cauchy–Hadamard upper limit unchanged, since $v_p(b^m-1)=O_{p,b}(\log(2m))$ when $p\nmid b$, and is zero when $p\mid b$. Changing from $z$ back to $s$ proves (2) for the entire family.

These are single-place radii with $p$ fixed before taking the limit in $m$. A uniform global height estimate still has to account for the primes varying with $b^m-1$ and the ordinary generation or tame-character conditions.
