# The shell columns at the nonlinear radial zero

On the entire R549 solution rectangle compare the raw Gauss rows of each of the two **unit** moderate log-radius columns, including its prescribed scalar part $dA$, $A=a_3(\theta)$. The first evaluation is at the smooth $m=3$ R540 field for the same shell parameters. The second is at its actual radial solution, including $z$ and $\delta\eta$. Against the normalized full material $H^1$ space the difference is smaller than $1.761602\,10^{-10}$. The two endpoint and two gauge contributions of this compact variation vanish. Consequently the inverse of the fixed-profile solved radial block sends this change to a product vector of norm below $5.041880\,10^{-6}$ per unit shell amplitude. The estimate concerns the change in the *geometric input column*. The change of the inverse on the previously selected response, and any separately parameterized auxiliary profile, have their own terms. [Solved physical rectangle](../results/R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md) · [Complete polar and annular derivative](2026-12-07-e68bc6c3-R549-regular-shooting-graph.md)

Write $p=v_\tau$, $a=v_\theta$, $(X,M,C)=(B_{11},B_{12},B_{22})$, $K=k/w^2$, $J=W^{-3/2}$ and $V=2K+3F/W$. Before angular projection, the variation of $w^2FJ$ in $(dA,d)$ equals $U_2d''+U_1d'+U_0d$, with
$$
\begin{split}
 U_2&=J(W+AC),\\
 U_1&=J[(uA+p)(X-C)+VpA+2M(a-A')],\\
 U_0&=J\{XA''+(2uM+Va)A'-w^2VA+
 w^2[-2(X+C)-4Kv+F(-2-3(2v-W)/W)]\}.
\end{split}
$$
Here primes on $A$ denote physical angular derivatives. The terms involving $U_1-\partial_\tau U_2$ simplify before estimating them. Indeed $W_\tau=-2(pX+aM)$, $W_\theta=-2(pM+aC)$, and $u(X-C)-C_\tau=-M_\theta+Kp$ by the two frame formulas. Using $XC-M^2=F+KW$ gives the exact identity
$$
 U_1-\partial_\tau U_2=-A\partial_\theta(JM)-2JMA'+J(aM-pC).
$$
Integrating once in time and once in the periodic angle, the complete response against $\varphi$ is therefore
$$
 \int d'[-U_2\varphi_\tau+JAM\varphi_\theta+
 J((a-A')M-pC)\varphi]+\int d U_0\varphi .
$$
The material measure is $d\tau\,d\theta/(2\pi)$. Both $d,d'$ vanish near the original cuts, both gauge points and the genuine turning circles. The identity is valid on each smooth piece and the intermediate flux terms cancel because $W,C$ are continuous. It is also valid without angular truncation of the test.

The two supports lie inside $6.2128<\tau<6.2300$, in group 56 of the complete R539 middle estimate. The six actual absolute changes for $z$ there, ordered as value, normalized meridional and angular slopes, and frame Hessians $ss,s\theta,\theta\theta$, are bounded by
$$
 (9.605\,10^{-9},\ 6.655\,10^{-8},\ 9.791\,10^{-9},\ 1.140\,10^{-6},\ 2.563\,10^{-7},\ 6.222\,10^{-8}).
$$
The true $|\delta\eta|<1.879\,10^{-10}$. On 512 closed time intervals the exact radial amplitude oracle gives $|\partial_\eta u|<.565$, $|\partial_\eta k|<5.484$ and, before the moderate additions, $|k|<.025495$. Add $5.435\,10^{-7}$ for the two shells. The whole meridional log column costs $1.235$. The smooth-state support prices are $w>1.5816$, $w<1.594$, $W>1.149$, $|X|<.040$, $|M|<.178$, $|C|<1.096$, $|p|<2.095$, $|a|<.178$, $|v|<1.552$, $|u|<.391$ and $|F|<10^{-5}$. The last bound also follows directly from the R497 residual, the three $1.006\,10^{-9}$ unshelled quintic Hessians, and the additional $|\Gamma''|A/w^2$ on this support. The sharp angle-norm price $\|U_2\|_2<.008768$ comes from the 2048-point full-angle sum; adding the uniform moderate change of $W,C$ if starting the sum at zero shells costs less than $10^{-7}$. The three angular Fourier absolute sums of $A,A',A''$ are below $2.320,.789,3.132$. [Support and all angular coefficients](2026-12-07-e68bc6c3-R540-angular-moment-residual.md) · [Physical middle groups](2026-12-07-e68bc6c3-R539-middle-radial-strong-recovery.md)

The [short interval calculation](2026-12-07-e68bc6c3-R549-solved-shell-columns.mjs) propagates a smooth-state modulus and a difference bound for each factor, retaining the product of the differences. It gives $|\Delta W|<2.000\,10^{-7}$ and $|\Delta X|,|\Delta M|,|\Delta C|<1.141\,10^{-6},2.564\,10^{-7},6.329\,10^{-8}$. In pricing the first gradient coefficient use
$$
 \Delta U_2=J_1(\Delta W+A\Delta C)+(J_1/J_0-1)U_{2,0}.
$$
The angular $L^2$ changes in the two gradient coefficients are below $2.846\,10^{-7}$ and $5.720\,10^{-7}$. The scalar coefficients multiplying $d'$ and $d$ cost $9.315\,10^{-7}$ and $8.703\,10^{-5}$. For $h=1/64$, $\ell=7/32$, the compact normalized primitives satisfy $\|d'\|_2\le\sqrt{4(h\ell)^3/3}<.0002308$, $\|d'\|_1\le2(h\ell)^2$ and $\|d\|_1\le2(h\ell)^3$. The two gradient costs enter in quadrature, and $\sup_\tau\|\varphi(\tau)\|_{L^2_\theta}\le1.000008\|\varphi\|_{H^1}$ bounds the two value tests. These give the stated weak and inverse costs. [Directed receipt](2026-12-07-e68bc6c3-R549-solved-shell-columns-receipt.json)