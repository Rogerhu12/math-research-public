# R3237 — A common heat primitive for the supersingular graph polynomials and paired terminal coefficients at both types

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-common-heat-primitive-for-the-supersingular-graph-polynomials-and-paired-terminal-coefficients-at-both-types.md)。以下保留全部证明正文。

# A common heat primitive for the supersingular graph polynomials and paired terminal coefficients at both types

Use the degree-$d=90$ true section $C$ of $E_1$, $u_n=C^{(n)}(0)$, and $c_i=u_{6i}/(6i)!$ as in the [Frobenius graph calculation](../notes/2026-12-13-the-exact-gaussian-correction-along-supersingular-frobenius-translates-and-a-linear-degree-interpolation-of-the-original-first-digit.md). The following three series have rational coefficients independent of every study prime:
$$
 \begin{split}
 H(Y)&=\sum_{i\ge1}\frac{u_{6i}}{4^{3i}(3i)!}Y^{3i},\\
 B(Y)&=\sum_{i\ge1} b_i Y^{3i-3},\qquad
 b_i=\frac{8u_{6i}}{3\cdot4^{3i}(3i)!(6i-1)},\\
 J(Y)&=\sum_{i\ge1} j_iY^{3i-3},\qquad j_i=\frac{b_i}{(6i+1)(6i+2)} .
 \end{split}                                                        \tag{1}
$$
Thus with $\theta=Y\,d/dY$ we have
$$
 (2\theta+5)B=\tfrac83 Y^{-3}H,\qquad
 (2\theta+7)(2\theta+8)J=B .
$$
The time scale is fixed by the Néron differential. No sieve of primes or choice of local generators occurs in any of these functions.

At each sufficiently large prime take $r=(p-\chi_{-3}(p))/6$. The first $2r$ coefficients $j_i$ are all $p$-integral. Both $j_r$ and $j_{2r}$ are units exactly in the original case $t_p=0$ of the [whole usual primary criterion](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md). The very next coefficient $j_{2r+1}$ always has valuation $-1$. Furthermore:

* At inert primes the reciprocal of the actual graph polynomial, up to a scalar and a change of scale, is the degree $3r-3$ truncation of $B$ at **every** such prime. More precisely, with $\gamma=d\kappa$ and $P_p$ from the graph calculation,
$$
      \frac{(3r-3)!}{(-\gamma/2)^{3r-3}}a^{3r-3}P_p(a^{-3})
          =\sum_{i=1}^r b_i (2a/\gamma)^{3i-3}\pmod p .                \tag{2}
$$
This includes the full lower block of the fixed series even if the highest term disappears.
* For both types all coefficients in the open interval $r<i<2r$ are determined modulo $p$ by the first $r-1$ via explicit unit factors. The terminal pair has an explicit common residue up to a unit as well.
* All three series have the same exact complex disk of convergence and its entire circle as natural boundary.

## The two terminal coefficients and the intervening block

The equality $b_i=c_i(5/2)_{3i-3}$ uses the rising factorial and follows by separating even from odd factors. When $6r=p+1$, the falling factorial starting at $3r-3$ has reduction starting at $-5/2$. In the graph formula reversing the coefficients replaces $(3r-3)!/(3r-3i)!$ by $(-1)^{3i-3}(5/2)_{3i-3}$. This proves (2).

Write $e=6r$, $m=e/2$ and $Q(n)=(n-1)(n+1)(n+2)$. At a split prime the only multiples of $p$ in $Q(6i)$ for $1\le i\le 2r$ occur at $6i=e,2e$, giving $p$ and $2p$ as the respective vanishing factors. All factorials $(3i)!$ are units. At an inert prime the only such factor is $6r-1=p$, but $(6r)!=(p+1)!$ in the last denominator has valuation one. Thus precisely at $i=r,2r$ the denominator of the displayed expression for $j_i$ has valuation one, for either type. The inert reference exponents at $e,2e$ are zero, as $v_p((p+1)!)=v_p(p!)$ and $v_p((2p+2)!)=v_p((2p)!)$. The two-type denominator theorem gives
$$
      \min(2,v_p(u_e))=\min(2,v_p(u_{2e}))=1+\min(1,t_p) .
$$
This proves the unit criterion. At $i=2r+1$ the factorial has exactly one $p$ and all three linear factors are units. The [curvature recurrences](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) give
$$
     u_{2e+6}\equiv
     \begin{cases}
         a_H^2 u_6 & (p\ {\rm split}),\\
         8\cdot7\,\gamma^2 u_6 & (p\ {\rm inert}),
     \end{cases}\pmod p
$$
where $a_H$ is the ordinary Hasse invariant. Both are units.

For $1\le h<r$, put $N=6h$. Directly from the same recurrences,
$$
 j_{r+h}\equiv 4^{-m}
       \frac{(3h)!}{(3h+m)!}\frac{Q(N)}{Q(N+e)}\,j_h
              \begin{cases}
                 a_H & (p\ {\rm split}),\\
                 (N+1)\gamma & (p\ {\rm inert})
              \end{cases}\pmod p.                                    \tag{3}
$$
All displayed multipliers are units. At the two ends write $D_i=4^{3i}(3i)!\,Q(6i)/p$ for $i=r,2r$. Then
$$
             D_{2r}j_{2r}\equiv
             \begin{cases}
                2a_H D_r j_r & (p\ {\rm split}),\\
                4\gamma D_r j_r & (p\ {\rm inert})
             \end{cases}\pmod p.                                     \tag{4}
$$
For the split line use the [ordinary unit-ball measure of the true section](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). Its mass is zero, its full moments are $\Omega_p^n u_n$, and deleting the nonunits costs at most a term divisible by $p^n$. On units $(x^{p-1}-1)^2$ is zero modulo $p^2$. Hence $\Omega_p^{2e}u_{2e}\equiv2\Omega_p^e u_e\bmod p^2$. Comparison of the weights $6$ and $6+e$ modulo $p$ gives $\Omega_p^{-e}\equiv a_H$, since $u_6$ is a unit.

For the inert line write $C(z)=\exp(\beta z^e/p)\sum w_i z^i$ as in the [true mixed Newton estimate](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md), undoing the fixed scalar dilation and absorbing its $e$-th power in the unit $\beta$. The bound $v_p(w_i)\ge-\lfloor i/(5(p-1))\rfloor$ makes all terms through $2e$ integral. Since $w_0=0$, one has $w_e=u_e/e!$ and
$$
      u_{2e}\equiv \frac{(2e)!}{p\, e!}\beta u_e\bmod p^2 .
$$
At degree $e+6$, $u_{e+6}\equiv-7\beta u_6\bmod p$ by Wilson. Curvature gives $7\gamma u_6$, so $\beta\equiv-\gamma$. Also $(2e)!/(p\,e!)\equiv-4\bmod p$. This proves (4).

## The complex disk, with no arithmetic modification

Take periods $\Omega,\Omega\tau$ with $\Omega>0$, $\tau$ in the upper half-plane and $\mathcal A=\Omega^2\operatorname{Im}\tau/\pi$. The reduced sigma frame on this equianharmonic lattice has quasi-periods $\bar\lambda/\mathcal A$ by the order-three symmetry and the Legendre relation. Consequently $e^{-dz^2/(2\mathcal A)} C(z)$ is $\Omega$-periodic and its Fourier expansion is
$$
        \sum_{n\in\mathbf Z} h_n e^{\pi i\tau n^2/d}e^{2\pi inz/\Omega},
        \qquad h_{n+d}=h_n,\quad h_{-n}=h_n .
$$
Indeed translation by $\Omega\tau$ gives the multiplier $\exp(-2\pi i dz/\Omega-\pi i d\tau)$, giving the stated recursion. The sequence is nonzero since $c_1=35$.

For small positive $Y$ integrate $C(x)e^{-x^2/Y}/\sqrt{\pi Y}$ over the real line. Its Gaussian moments give $H(Y)$, by termwise integration justified by the exponential type in $|x|^2$ (or Cauchy's bound at a variable radius for the absolute series). Fourier expansion and Gaussian integration give
$$
 H(Y)=\left(1-\frac{dY}{2\mathcal A}\right)^{-1/2}
           \sum_{n\in\mathbf Z}h_n e^{\pi i\tau_Y n^2/d},
 \qquad
 \tau_Y=\tau+\frac{\pi i dY}{\Omega^2(1-dY/(2\mathcal A))}.
$$
The inverse image of the upper half-plane is $|Y|<2\mathcal A/d$. The sum cannot be analytically continued across any rational point of the real $\tau_Y$ axis. At such a rational $v$ the sequence $h_n e^{\pi ivn^2/d}$ is periodic. On $v+it$, its mean gives a nonzero multiple of $t^{-1/2}$ if the mean is nonzero. Otherwise the sum is exponentially small in $1/t$ by Gaussian Poisson summation in each residue class. In the latter case analytic continuation would force every Taylor coefficient to vanish and hence the entire function on the half-plane to vanish. Both alternatives exclude continuation. Density proves the natural boundary claim for $H$, including the inverse image of infinity. The Euler equations give convergence of $B,J$ on the same disk and preclude extension across any arc, since such extension would extend $H$.

The fixed complex boundary and (3) hold independently of the terminal residue. To obtain infinitely many finite usual primaries by the first digit one still has to rule out simultaneous vanishing of the terminal pair at almost every prime.
