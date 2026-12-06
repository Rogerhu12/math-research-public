# The entire coupled Poisson trial and a two-sided smoothing error for the polar form

Use the final physical reference and the R495 genuine whole positive caps with their R484 regular poles. At either true turn put $\mathcal H=L^2(a_0\,d\phi)$ in the even threefold subspace, $s=L_0/q_0^2$ and $L=1/16$. The curvature angle and form convention are precisely those in the [whole-cap comparison](2026-12-06-e68bc6c3-R498-whole-positive-cap-form-in-the-curvature-angle.md). On the collar $0\le t\le L$ put $A=a/a_0$, $D=d/d_0$, and let $q$ be its signed potential in the fixed measure. Denote the true positive $w^2K$ there by $k(t)$. Let $Y_\sigma$ solve $Y_\sigma''=\sigma kY_\sigma$, $Y_\sigma(0)=1$, $Y_\sigma(L)=0$, and let $P h=Y_s(t)h$ on the collar with the zero extension to the far pole. These are one-dimensional *exact* model solutions. For $\sigma=0$ take $Y_0=1-t/L$.

Write $E$ for the original cap form including the actual regular cap at its inner cut. Its Poisson trial has the full boundary form
$$
 \Lambda_P=P^* E P=D_0(s)+\int_0^L\left[
 Y_s' (A-1) Y_s'+
 \frac{k}{q_0^2}(\partial_\phi Y_s)^*(D-1)\partial_\phi Y_s+
 Y_s qY_s\right]dt,\qquad D_0(\sigma)=-Y_\sigma'(0).
$$
Here all products with $A,D,q$ are the actual variable multipliers. The integral retains their complete angular couplings. The adjoint of the angular derivative is taken in $\mathcal H$. The formula is an identity of forms and makes no angular commutation assumption. Equivalently, each matrix entry in the $L_0$ basis is a single radial integral involving the actual angular pairings of the two eigenfunctions, or their derivatives, with the three coefficients.

## Variational error

Use the R498 cellwise directed bounds $A_-\le A\le A_+$, $D_-\le D\le D_+$ and $|q|\le q_*=2k A_+/b_*+10^{-6}$. Let $\alpha>0$ be the zero-entrance derivative reserve before the optional $\epsilon$ conversion in that proof. For every full zero-entrance field $z$,
$$
 E(z,z)\ \ge\ \alpha\int_0^L\|z_t\|^2\,dt+
 \int_0^L\frac{k D_-}{q_0^2}\|\partial_\phi z\|^2\,dt .
$$
The far side is included using its R495 Robin lower bound. The Dirichlet principle subtracts the squared dual norm of $E(Ph,\cdot)$ on the zero-entrance space from $E(Ph,Ph)$. In this functional the constant reference coefficients $1,1$ leave just $\langle Y_s'(L)h,z(L)\rangle$ by the differential equation. Bound the two derivative errors jointly by weighted Cauchy-Schwarz using the two displayed reserve terms. Bound the potential term by $\int\|z\|^2\le (L^2/2)\int\|z_t\|^2$ and the far term by $\|z(L)\|^2\le L\int\|z_t\|^2$. Adding these three bounds and squaring proves the full operator inequalities
$$
 0\preceq \Lambda_P-\widehat\Lambda\preceq d(s),
$$
$$
 d(\sigma)=3\left\{\int_0^L\left[
 \frac{\sup_\phi|A-1|^2}{\alpha}|Y_\sigma'|^2+
 \frac{\sup_\phi|D-1|^2}{D_-}\sigma kY_\sigma^2+
 \frac{L^2q_*^2}{2\alpha}Y_\sigma^2\right]dt+
 \frac{L}{\alpha}|Y_\sigma'(L)|^2\right\}.
$$
Every occurrence of the original angular coefficient is estimated in the same collar and on the same actual field. Only a scalar envelope is removed from the dual norm. Orthogonality of the $L_0$ eigenfunctions and of their gradient pairings diagonalizes that envelope. In particular an untested lower mode cannot remove the cost of a high trace.

## Directed bounds at genuine angular spectral orders

On 32768 cells the positive Riccati impedance with a far Dirichlet endpoint bounds $-Y'/Y$ from both sides. Since $Y$ is positive, decreasing and convex, on each cell $|Y'|$ is at most its near-end bound, and $Y(t+h)\le Y(t)/(1+h[-Y'/Y](t+h))$. At the terminal cell convexity gives $|Y'(L)|\le Y(L-h)/h$. These bounds and the true R498 frequency intervals give the following upper bounds on $d(\ell_j/q_0^2)$ in **raw form units**.

| $j$ | South | North |
|---:|---:|---:|
| 978 | $.00027815$ | $.00134657$ |
| 1120 | $.00021900$ | $.00119195$ |
| 1575 | $.00012144$ | $.00089493$ |
| 1717 | $.00010490$ | $.00083647$ |

At $1120$ division by the actual R508 impedance gives diagonal normalized form bounds $<4.91\,10^{-7}$ and $<3.97\,10^{-6}$. These compare to the *retained* whole $\Lambda_P$. They do not compare to a scalar radial cap reflection. [Integer Riccati and residual calculation](2026-12-06-e68bc6c3-R508-polar-poisson-second-variation.mjs) · [Physical spectral intervals](2026-12-06-e68bc6c3-R498-physical-turning-layer-form-receipt.json) · [Directed form receipt](2026-12-06-e68bc6c3-R508-polar-poisson-receipt.json)

## A common estimate on every higher angular order

For each $j\ge J$ in the following table the true normalized error multiplier $d(\ell_j/q_0^2)/T_j$ is bounded by the listed coefficient times $j^{-4/3}$. These estimates use $T_j\ge(1+\ell_j/q_0^2)^{1/3}$, which also holds at the isolated R508 override $1120$ by its actual frequency enclosure. By R498 min-max and the true $q_0$ bounds, $\sigma=\ell_j/q_0^2\ge 8j^2$ throughout this table.

| $J$ | South | North |
|---:|---:|---:|
| 978 | 103.721 | 177.692 |
| 1120 | 56.745 | 115.327 |
| 1575 | 9.947 | 32.496 |
| 2048 | 2.426 | 9.278 |
| 4096 | .498 | 1.262 |
| 8192 | .252 | 1.090 |
| 16384 | .196 | .898 |
| 65536 | .074 | .727 |
| 262144 | .0230 | .553 |

Here is a proof independent of a finite spectral extrapolation. On an initial interval $[0,a]$ certify $k(t)\ge ct$ and
$$
 |A-1|\le C_A t,\quad |D-1|\le C_D t,\quad D\ge c_D>0,\quad |q|\le q_a.
$$
On $[0,L]$ certify the analogous constants and write $q_L$ for the resulting potential bound. Put $C_a=\max(C_A^2/\alpha,C_D^2/c_D)$ and define $C_L$ by the constants for the whole collar. The code obtains the coefficient bounds from the true R498 exponential enclosures. Within $t<1/20000$ it instead uses the integrals of the first-layer logarithmic rates, whose actual $|B_{11}/B_{22}|$ is below $.220$ south or $.063$ north. In this initial region $k/t$ is bounded by the signed derivative on the interval from the turning point. Elsewhere take the actual curvature floor divided by the right time endpoint, subdividing any uninformative curvature box before division. This treats the shallow southern positive trough. The near-root rate estimates overlap the next cell. All inequalities concern every real time in the collar.

Write $\lambda=(c\sigma)^{1/3}$ and $X=\lambda a$. Choose $a$ for which $X_0=(8cJ^2)^{1/3}a\ge2$. On $[\lambda^{-1},a]$ compare $Y$ with the constant-coefficient solution proportional to $\cosh(\lambda(a-t))$. The entrance value of $Y$ is at most one and its outward derivative at $a$ is nonpositive. The mixed maximum principle gives $Y(t)\le2\exp(1-\lambda t)$ on that interval. The same bound holds before $\lambda^{-1}$ by $Y\le1$. Hence $\lambda\int_0^L Y^2\le N=3+(L-a)E$, where
$$
 E=(30/a)X_0e^{-2X_0},\qquad G=(30/a)X_0e^{-3X_0/2}.
$$
Indeed $4e^2<30$ and the right-hand envelopes for $\lambda Y(a)^2$ and $\lambda Y(a)Y(a/2)$ decrease for $X\ge X_0$. Convexity gives $-Y'(a)\le 2Y(a/2)/a$ and $-Y'(L)\le Y(a)/(L-a)$. Integrating the differential equation by parts yields
$$
 \int_0^L t^2(Y'^2+\sigma kY^2)\,dt=\int_0^L Y^2\,dt,\quad
 \lambda\int_a^L t^2(Y'^2+\sigma kY^2)\,dt
 \le (L+a)E+2aG=:B .
$$
For the second inequality the boundary contributions at $a$ are $-a^2Y(a)Y'(a)+aY(a)^2$. Inserting these bounds in the dual error gives
$$
 d(\sigma)\le \frac{3}{(c\sigma)^{1/3}}
 \left[C_aN+C_LB+
 \frac{L^2}{2\alpha}\{q_a^2N+q_L^2(L-a)E\}
 +\frac{LE}{\alpha(L-a)^2}\right].
$$
Division by $T_j$ and $\sigma^{2/3}\ge4j^{4/3}$ proves the table, using outward cube roots and a positive exponential-series denominator. Each row chooses the best of finitely many checked $a$ values. [Integer all-tail bounds and reproducible entry](2026-12-06-e68bc6c3-R508-polar-poisson-tail.mjs) · [Common all-order constants](2026-12-06-e68bc6c3-R508-polar-poisson-tail-receipt.json)

For arbitrary superpositions the normalized form error is $V K V$, $0\preceq K\preceq I$, $V=(d(s)/T)^{1/2}$. Thus the two angular weights control every coupling of the error, with one weight on each side. A high-to-low block uses the low-side weight. The retained $\Lambda_P$ can itself have a raw order-zero correction, of critical order $-2/3$. Computing its contribution together with central propagation and the two boundary resolvents is a further requirement for a closed inverse.
