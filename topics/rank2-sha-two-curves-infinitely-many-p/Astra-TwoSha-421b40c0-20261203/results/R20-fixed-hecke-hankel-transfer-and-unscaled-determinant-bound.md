# R20 — Fourier transfer of the original bad row to every entry of a fixed Hecke Hankel matrix

**已证明；中间进展。** Fix an original curve $d\in\{137,219\}$, a fine marked CM germ as in the exact-period results, and a nonreal Gaussian integer $\alpha\equiv1$ at the fixed marking level with $\gamma=\bar\alpha/\alpha$ of infinite order. No primitive-root assumption on its reductions will be imposed. Let $T$ be the integral Hecke branch specified at the canonical target by $[\bar\alpha]$. Write $F=F_d$, and let $V(t)\in\mathcal O_K[[t]]$ be a fixed integral germ with $V(0)=1$ (one can take $V=1$). For a nonnegative integer $n$ and a matrix size $m$ define the fixed coefficients
$$
 L_k=[t^n]\frac{V(t) T^kF(t)}{B(t)U(t)},\qquad
 \mathbf L_{n,m}=(L_{i+j})_{0\le i,j<m}.
$$
The Hecke branch, $n$ and $m$ are fixed when the prime varies. Conjugate all the germs together in accounting for a finite orbit of markings.

Take a sufficiently large inert $p\nmid N(\alpha)$, $M=p+1$, $N=p^2-1$, with $2(n+M)<p^2-1-M$. Let $H$ be the actual first-division Fourier row in the primitive determinant normalization. Then the entire matrix differs entrywise by $p\mathcal O_K$ from a sum of at most $M$ rank-one matrices indexed by the character group of the actual lines. Its distinguished rank-one summand has the form
$$
 d_{1,n}\,(\rho^{i+j})_{i,j},\qquad
 v_p(d_{1,n})\ge v_p(H)-\lfloor n/M\rfloor,\qquad
 \rho=\alpha[\bar\alpha/\alpha].
                                                               \tag{1}
$$
The brackets in $\rho$ mean the Teichmüller lift of the residue, and $d_{1,n}\in K$ after unramified enlargement. Equality of valuations holds if $M\mid n$, also when $H=0$ with the convention $v(0)=+\infty$. Consequently, if $n<Mv_p(H)$ and $H$ has integral valuation, the distinguished summand may be deleted preserving the entrywise $p\mathcal O_K$ approximation. The original bad square digit gives $v_p(H)\ge4$, so this holds for $n<4M$. Rank two already gives $v_p(H)\ge2$ unconditionally; the stronger guaranteed range is $2M\le n<4M$. The approximation alone does not assert integrality of $\mathbf L_{n,m}$ in this range.

To justify the stated bad-digit bound h≥4, use [R16](R16-quartic-square-profile-of-the-next-original-central-layer.md) with its actual integral projection Q(T). Its proof shows that F_Q(ey)/p⁴ is a restricted integral series: degrees through 4M are the four integral central contributions and all higher raw degrees have positive scaled valuation. At the actual nodes this gives v(F_Q(t_C))≥4. Since λ_C/s_C is a unit, the exact line formula gives Q(ρ)H∈p⁴O_K, and Q(ρ) is a unit. No converse from the residual determinant inequality is being used.

### Fourier proof on the exact nodes

Fix a first-line parameter $s$ with $s^M=p$ and label the actual lines by $u_C=s_C/s\in\mu_M$. For $\beta=[\bar\alpha/\alpha]$, multiplication by $\alpha$ sends this parameter to $\beta u_C$. In the integral target branch the exact marked identities read $A_\alpha(t_C)=t_{\alpha C}$ and $\lambda_C a(t_C)=\alpha\lambda_{\alpha C}$, where $\lambda_C$ is the primitive differential multiplier. They apply to any such Gaussian element, since they come from its actual isogeny square. Therefore
$$
 (T^k F)(t_C)=\alpha^k V_*(\beta^ku_C)/\lambda_C,\qquad
 V_*(u_C)=\lambda_C F(t_C).
$$
Set $W_n(u_C)=(1-z(t_C))V(t_C)t_C^{-n}/\lambda_C$. The exact-period quadrature for $V T^kF$ gives
$$
 L_k-\alpha^k\sum_{u\in\mu_M}W_n(u)V_*(\beta^ku)\in p\mathcal O_K.
$$
Write $\widehat V_\ell=M^{-1}\sum_{u\in\mu_M}u^{-\ell}V_*(u)$ and $d_{\ell,n}=\widehat V_\ell\sum_{u\in\mu_M}u^\ell W_n(u)$. The sum is precisely $\sum_{\ell=0}^{M-1}d_{\ell,n}(\alpha\beta^\ell)^k$. Each contribution to the $i+j$ matrix factors in the two indices. These coefficients descend to the unramified field: inertia sends $u_C$ to the common multiple of $u_C$ associated to its permutation of the nodes and the two Fourier factors acquire inverse characters. Equivalently first work over the unramified field containing $\mu_M$ and all tame labels, where the labels form a single tame inertia torsor.

For $\ell=1$ the first factor is exactly $NsH/M$. Each term of the second factor has valuation at least $-(n+1)/M$, so $v(d_{1,n})\ge v(H)-n/M$. Both $H$ and $d_{1,n}$ are unramified, giving the integer bound (1). For $M\mid n$ multiply the second factor by $s^{n+1}$ and reduce. One has $t_C/s_C\equiv D_d^{-1}$, $\lambda_C/s_C\equiv-1$, $V(t_C)\equiv1$, $1-z(t_C)\equiv1$. The resulting sum is $-D_d^n\sum_{u\in\mu_M}u^{-n}=-M D_d^n\ne0$. This proves equality. In particular once the distinguished term belongs to $p\mathcal O_K$, the remaining characteristic-zero matrix has rank at most $M-1$, even if other individual coefficients have denominators. If the reduction of $\beta$ is not primitive, equal scalar eigenvalues combine; the bound by $M-1$ remains valid, although deleting one summand need not lower the number of distinct remaining eigenvalues.

### Fixed characteristic-zero spectrum and the integrality issue

Let $q=1/B$, $X=tU/B$ and $\eta_r=\bar\alpha\gamma^r$. The original expansion gives the exact characteristic-zero expression
$$
 L_k=\sum_{r=1}^n b_{r,n}\eta_r^k,\qquad
 b_{r,n}=\kappa_r[t^n]\,V(t)q(t)X(t)^r/(B(t)U(t)).
$$
All $\eta_r$ are distinct. For the index set $S=\{1\le r\le n:b_{r,n}\ne0\}$ the Hankel determinant of size $|S|$ is exactly $\prod_{r\in S}b_{r,n}\prod_{r<s,\ r,s\in S}(\eta_s-\eta_r)^2$. In particular $V=1$ has an intrinsic parity restriction in the second factor defining $b_{r,n}$: it is zero unless $n-r$ is even. This explicit formula isolates any fixed-prime Vandermonde denominators from the central coefficients.

The all-prime quadrature gives a difference integral to precision $p$ even when the approximated entries have poles. For $n\le M$, all $L_k$ are integral since $T^kF(0)=0$; this range lies entirely in the unconditional range. In the newly accessible range $2M\le n<4M$, individual $L_k$ can have denominators. For example a general raw numerator with first term $t$ has a pole in degree $M+1$ of its quotient by $BU$, since $[t^M]BU$ has valuation $-1$. An entrywise approximation to a rank-deficient rational matrix modulo $p\mathcal O_K$ is not on its own a modular rank claim for the unscaled matrix. The determinant estimate below handles these denominators directly.

### An unscaled determinant bound from the integral inertia lattice

Suppose $n=kM+r$ with integers $k\ge1$, $0\le r<M$, and keep $2(n+M)<p^2-1-M$. For any $m\ge1$, let $h=v_p(H)$, with $h=+\infty$ allowed. Then
$$
 \boxed{\quad v_p(\det\mathbf L_{n,m})\ \ge\
         m-n+\min(k,h-1).\quad}                                   \tag{2}
$$
If the determinant is zero we use the same $+\infty$ convention. No integrality of the original entries is assumed. In particular a full $m=n$ determinant, when nonzero, gains at least one power of $p$ over the elementary bound $m-n$ from rank two. In the bad case $h\ge4$ the displayed surplus is at least $\min(k,3)$.

To check all local exponents, enlarge the unramified field to contain $\mu_M$ and all unramified constants. The actual line values belong to this field with $s^M=p$ adjoined: the mother strict Lubin–Tate description identifies first-division inertia with $\mathbf F_{p^2}^\times$, the lines with its quotient by $\mathbf F_p^\times$, and $s_C=s u_C$ with the identical action. Since quotient objects do not depend on a generator, the line values and the primitive $\lambda_C$ are already defined over this tame extension. Alternatively over a strictly unramified base the inertia group acts transitively on the lines with this stabilizer, and its line orbit is the degree-$M$ Kummer extension generated by $s$. Thus $\widehat V_\ell$ belongs to the inertia space $s^\ell K$ and $\sum u^\ell W_n(u)$ to $s^{-\ell}K$. This also follows directly by replacing $C$ by its inertial translate in the two sums.

At each node $v(V_*(u_C))\ge2/M$. Indeed $\lambda_C$ has valuation $1/M$ and the integral $F$ has $F(0)=0$. For $0\le\ell<M$ the first factor therefore has valuation at least $1$ at $\ell=0$, and at least $\ell/M$ at $2\le\ell<M$. This proves the asserted gain at $\ell=0$ even if the leading term of $F$ happens to vanish. At $\ell=1$ use the exact $NsH/M$ instead. For the second factor its lower bound $-(n+1)/M$ and its inertia space show
$$
 v\left(\sum_u u^\ell W_n(u)\right)\ \ge\
       -\ell/M-\lfloor(n+1-\ell)/M\rfloor.
$$
Consequently the lower bounds for the unramified coefficient $d_{\ell,n}$ are
$$
 b_0=1-\lfloor(n+1)/M\rfloor,\quad
 b_1=h-k,\quad
 b_\ell=-\lfloor(n+1-\ell)/M\rfloor\quad(2\le\ell<M).
$$
Each vector $(\alpha\beta^\ell)^i$ is integral. Expand the determinant by multilinearity, writing the matrix as the sum of the rank-one terms and the entrywise $p$-divisible error. A nonzero term can use each rank-one summand in at most one column, since two such columns would be proportional. Error columns each contribute at least one to the valuation. Therefore
$$
 v_p(\det\mathbf L_{n,m})\ge m-\sum_{\ell=0}^{M-1}(1-b_\ell)_+ .
$$
Including all $M$ potential costs gives a valid lower bound also for $m<M$. For $\ell=0$ the cost is $k+\mathbf 1_{r=M-1}$. For $\ell=1$ it is $(1+k-h)_+$, interpreted as zero when $h=+\infty$. For $\ell\ge2$ it is $k+1$ when $\ell\le r+1$ and $k$ otherwise. There are $\min(r,M-2)$ of the former, and $\min(r,M-2)+\mathbf 1_{r=M-1}=r$. The total cost is $n-k+(1+k-h)_+$. This gives (2) without a row or column rescaling. The bound uses no cancellation between Fourier terms.

At $k=1$ the guaranteed bad and unconditional surpluses in this formula coincide. At $k=2$ the surplus improves by one, and at $k\ge3$ by two, when using the lower bound $h\ge4$ in place of $h\ge2$. Summed over the relevant inert primes of size at most $n$, these guaranteed additional contributions to the logarithm of the prime-divisibility bound total $O(n)$, by $\sum_{p\le n}\log p=O(n)$. This is an estimate of the improvement furnished by (2); actual determinants can have further zeros or higher valuations. For $n$ comparable to $m$ it does not supply an additional positive constant times $m^2$ as in the finite-multiple-zeta determinant method.
