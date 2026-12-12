# Half-power rank in the actual Cartan field for every exceptional pair

Let $E/\mathbf Q$ be non-CM and $p$ an actual exceptional prime tending to infinity, $K$ the imaginary quadratic field of its nonsplit Cartan sign. Take one profile per distinct $r$ of [the odd scalar gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md). Let $W_r$ be the ratio of the three normalized even marks to their conjugates from [the first-term calculation](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md). Put $H=h(j(E))$.

**Theorem (proved).** The $W_r$ are defined and nonzero for all these profiles for sufficiently large $p$. For every fixed $\nu>0$ and **every** subfamily of $M\ge p^\nu$ of them, their multiplicative rank modulo torsion in $K^\times$ is at least
$$
                               M p^{-o(1)} .                       \tag{1}
$$
There is a matching of at least this size between distinct parameters $r$ and distinct rational primes $q\nmid 2fp$, $q>7$, splitting in $K$, of potentially good reduction, where $W_r$ is a nonunit. Thus on the full family both the rank and the matching size are $p^{1/2+o(1)}$. At each matched prime at least one of the two associated polarized reductions is a product or a smooth hyperelliptic Jacobian.

The result includes integral and nonintegral $j$ of arbitrary height and unrestricted pole sets. In contrast with [the shared-minimum method](R2119-all-height-rank-over-the-cartan-field-from-one-small-split-prime-of-the-polarization-discriminant.md), it requires no split prime hypothesis on the binary discriminant. The functions here use a bounded auxiliary scalar gluing over $K$. The assertion does not identify their values with the rational $2p$-graph ratios.

## 1. The full vertical series at the real place

Suppose $H_\infty=\log^+|j(E)|\ge c_0p$ for any fixed $c_0>0$. Use the real elliptic nome $Q$ and
$$
               T=Q^{1/p}\in\mathbf R,\qquad L=-\log|T|
                              =(H_\infty+O(1))/p .
$$
For negative $T$ take $\log T=-L+\pi\mathrm i$ in all fractional powers and take $\tau_Q=p\log T/(2\pi\mathrm i)$ in the period formula. Thus $|T|\le t_0<1$ uniformly. In the Tate basis $(\zeta_p,T)$ complex conjugation is diagonal with eigenvalues $-1,1$ and negates $u$. Consequently $\alpha=0$. With $\gamma=u_{21}$ write
$$
                         Z_r=\zeta_p^{1/(2f\gamma)} .
$$
The $Z_r$ are all different. All trace-zero rotations lie on one line, and $u^2=c\equiv r^{-1}\bmod p$ in the notation of the gluing. Hence $\gamma^{-2}$ is a common nonzero multiple of $r$ modulo $p$. Distinct $r$ lie between zero and $p$. In particular these points on the circle have spacing $\gg1/p$.

In the notation of (2) of the first-term calculation use $(h,b)=(0,0),(0,1),(1,0)$ for the three marks. Put
$$
 \begin{aligned}
     k_j&=j+h/2,\qquad z_j=fk_j+z_{\rm lift},\qquad j\in\mathbf Z,\\
     A_{h,b}(T)&=\sum_j(-1)^{bj}T^{f k_j^2/2-hf/8},\\
     F_{f,\mu}(T,Z)&=32\sum_{h,b} A_{h,b}(T)^{-1}
       \sum_j(-1)^{bj}
           T^{z_j^2/(2f)+\mu/2-\mu^2/(2f)-hf/8}
                            (Z^{2z_j}-Z^{-2z_j}).
 \end{aligned}                                                     \tag{2}
$$
Here $z_{\rm lift}$ on the right in the definition of $z_j$ denotes the **fixed lift** from the gluing, the even representative of $-\mu\bmod f$ of absolute value less than $f$. The $A_{h,b}$ are bounded above and away from zero for this range. Indeed after restoring the leading powers they are the three even elliptic theta constants of nome determined by $T^f$, nonvanishing by the Jacobi triple product. Their normalized limits at zero are $1,1,2$.

We have uniformly
$$
                 W_r=1+T^{b_r}F_{f,\mu}(T,Z_r)
                              +O_{c_0}(|T|^{2b_r}),                \tag{3}
$$
where $b_r=(r+\mu^2-f\mu)/(2f)$. To verify it, divide each theta series by $T^{hf/8}A_{h,b}$, its full vertical contribution. The opposite binary vectors $(0,\pm1)$ give twice the series at $(0,1)$. In the difference between signs this gives exactly the inner sum in (2), times $2T^{b_r}/A_{h,b}$. Indeed the phase is $Z_r^{\pm 2z_j}$ and the total relative exponent is $(r+z_j^2)/(2f)-hf/8$. Removing $b_r$ leaves the nonnegative exponent in (2), minimized at $-\mu$ for integral $k_j$ and $f/2-\mu$ for half-integral nonintegral $k_j$. For either sign separately this first contribution is $O_{c_0}(|T|^{b_r})$. All other binary costs in $B$ are at least $4r$. The Gaussian sum in the first-term calculation, with half the exponent reserved for convergence, bounds their normalized sum by $O_{c_0}(|T|^{r/f-f/8})$. More precisely one may reserve just one quarter for convergence, gaining $3r/(2f)-f/8\ge2b_r$. This proves individual nonvanishing including when the first difference is small. Expanding the products and quotients to first order now gives (3), including the multiplier $2\cdot16$.

## 2. A frequency with no other contributor

Write $s=|T|^{1/(8f)}$ and keep the sign of $T$ fixed. The functions in (2) are jointly analytic in $s$ and $Z$ on a neighborhood of the compact interval $0\le s\le t_0^{1/(8f)}$ times the unit circle. Indeed the powers in $s$ are nonnegative integers, the negative sign of $T$ only supplies constant phases, and the series converge normally on an annulus there by quadratic growth of exponents. The denominator functions stay nonzero.

The Laurent coefficient of $Z^{f-2\mu}$ in $F_{f,\mu}$ is precisely
$$
                               32/A_{1,0}(T).                      \tag{4}
$$
The integral-$k_j$ groups have only even frequencies. Among the half-integral terms $z_j=f/2-\mu$ occurs once and its negative never occurs, since $f\nmid 2\mu$. Its exponent of $T$ in (2) is zero. Thus no fibre of this analytic family, **including the limiting fibre**, vanishes identically.

We give the uniform consequence of (4). For a fixed real parameter choose a closed annulus around the circle in the domain with zero-free boundaries. There are finitely many zeros in it, counted with multiplicity. On a small parameter neighborhood the number stays fixed by the argument principle and the boundary modulus is bounded below. Divide the function by the monic polynomial of the zeros in the annulus. The quotient is nonvanishing and has a uniform positive boundary lower bound because the polynomial is bounded above there. The minimum modulus principle gives the same lower bound on the whole annulus. A finite cover of the parameter interval proves that there are constants $C_0,M_0>0$ such that at every allowed parameter the modulus on the circle is at least $C_0 p^{-M_0}$ except within distance $1/p$ of at most $M_0$ complex numbers. This holds simultaneously for the finitely many signs and $f,\mu$.

By the grid spacing, only $O_{c_0}(1)$ parameters $r$ need be removed. The upper bound from (2) and the lower bound just proved, together with $b_r\asymp\sqrt p$, imply for all remaining parameters
$$
                \log |W_r-1|=-b_r L+O_{c_0}(\log p).               \tag{5}
$$
In particular the estimate works when $L$ does not tend to infinity.

## 3. Simultaneous separation and rank

We have $H\gg p$ by [the all-height bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md). For an integral invariant $H=H_\infty$, so individual nonvanishing follows from §1. For a nonintegral invariant it follows at any true pole. The first-term theorem therefore supplies $W_r$ of norm one and height $O(H)$ in every case.

If $H_\infty\ge H/2$, discard the bounded exceptional set of (5). In either case take one profile per distinct depth $b_r$ (bounded multiplicity by the first-term theorem), then the most frequent residue of those integer depths modulo $G=\lceil(\log p)^2\rceil$. There are $m\gg M/G$ remaining values with depths separated by at least $G$. Set $B_0=\lfloor\exp(c_1GH/p)\rfloor$ for a sufficiently small absolute $c_1>0$. All products with exponents from $0$ through $B_0-1$ are distinct modulo torsion.

Indeed when $H_\infty\ge H/2$ the magnitudes of the small complex logarithms given by (5) start below $B_0^{-3}$ and decrease by successive factors at most $B_0^{-3}$. In any nontrivial difference the first active term dominates and the total magnitude is too small for nonidentity torsion in a quadratic field. Otherwise let $D_J$ be the positive denominator of the invariant. At every $q\mid D_J$ the factors are principal units of logarithmic valuations $b_r(-v_q(j(E)))/p$ by the first-term theorem. A torsion product must be the identity since $q>7$. Its first nonzero exponent difference $a$ would have
$$
                      v_q(a)\ge G(-v_q(j(E)))/p
$$
at every such prime by the gap of the logarithmic valuations. Thus $|a|\ge D_J^{G/p}>B_0$, a contradiction.

As in §3 of the shared-minimum method, the weighted logarithmic vectors have norm twice the height, and packing by the absolute lower bound for the height of nontorsion quadratic elements gives $B_0^m\le(1+C m B_0 H)^\rho$ for rank $\rho$. Hence $\rho\ge(1-o(1))m$ since $\log(mH)=o(GH/p)$. This proves (1). Conjugation leaves only one independent coordinate over each split rational prime and no nonsplit coordinates. Removing the bounded number of primes excluded in the theorem and taking a nonzero determinant term in a maximal minor gives the matching. True poles are units. All other primes under consideration have potentially good reduction and the zero criterion of the first-term theorem gives the geometric alternatives.
