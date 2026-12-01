# A fixed transverse derivative of the full Robert unit makes its weight \(2p-1\) critical value a unit at every large supersingular prime

**已证明。** 对固定原曲线 $E_{137}$ 和每个充分大的惰素数 $p$，有
$$
 v_p\big(h_{2p-1}(g)\big)=v_p\big(c^+_{2p-1}(E_{137})\big)=0 .
$$
这是原完整函数 $d\log g/dz$ 的最高临界值。其模 $p$ 值经一次 Cartier 正好读到固定的 $[z]K$，后者由完整权一标记 Eisenstein 和在 CM 模点的真实横向导数计算。固定中央 $L(\bar\psi^3,2)\ne0$ 给出无穷素数上实际的单位，并使相应 $\omega^{2p-1}$ 等型的全局二变量 $H^2$ 消失。通常原 Selmer 的两个特征是 $\omega,\omega^p$；本文没有把这个单位转到其中之一。

### The transverse derivative at the fixed CM point

Let $I=\mathbf Q(i)$, $d=137$, and let $f$ denote the **same** Gaussian conductor generator and $n_0>1$ the original rational smoothing integer as in [the complete mixed critical value](R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md). Write $\Omega=\Omega_d^+$, initially scaling by $\Omega$ to work with lattice $\mathbf Z+i\mathbf Z$. For $\tau$ near $i$ transport every torsion mark written $u+iv$ to $u+v\tau$ in $\mathbf C/(\mathbf Z+\tau\mathbf Z)$ with the same fixed rational pair $(u,v)$. Put $e_T=E_1^*(T)$ in this lattice and $\eta_1=\zeta(z+1)-\zeta(z)$. Write $\operatorname{div}g=\sum n_T[T]$ with the original multiplicities. We differentiate the resulting function $F_D(\tau)=\sum n_Te_T$ of the marked elliptic curve.

Let $\ell(z,\tau)=\partial_z\log\vartheta_1(z,\tau)$ in period-one normalization. At $T=u+v\tau$ one has $e_T=\ell(T,\tau)+2\pi i v$ and $\ell'=-\wp-\eta_1$. Indeed $\ell=\zeta-\eta_1 z$ and adding $2\pi i\,\operatorname{Im}(z)/\operatorname{Im}(\tau)$ gives the periodic completed function. The Jacobi heat equation $4\pi i\partial_\tau\vartheta_1=\partial_z^2\vartheta_1$ follows by differentiating its convergent Fourier series. Differentiation **along the torsion section** now gives
$$
 4\pi i\,\frac{d}{d\tau}e_T
    =\ell''(T)+2e_T\ell'(T)=-\wp'(T)-2e_T(\wp(T)+\eta_1).
                                                               \tag{1}
$$
At the square lattice $F_D(i)=0$ by the original degree-one identity, and $\partial_zE_1^*(z)=-\wp(z)$ in its square period frame. Applying equation (3) of the linked mixed comparison with $k=1$ (its finite Taylor identity, before introducing an absolute lattice sum) yields
$$
 [z]K_{\rm unit\ period}
   =\tfrac12\sum_T n_T\partial_z(\wp-(E_1^*)^2)(-T)
   =-\tfrac12\sum_T n_T(\wp'(T)+2e_T\wp(T))
   =2\pi i F_D'(i).                                           \tag{2}
$$

To evaluate this derivative, let $\alpha$ run through the Gaussian primary generators of ideals prime to $2$, attaching the factor $\gamma_\alpha=(N\alpha/137)$, extended by zero at the excluded ideals. Write $\alpha/f=u_\alpha+i v_\alpha$ and $z_\alpha=u_\alpha+v_\alpha\tau$. For $\operatorname{Re}s>3/2$ put
$$
 F(\tau,s)=\sum_\alpha \gamma_\alpha\,\bar z_\alpha |z_\alpha|^{-2s}.
$$
Breaking the sum into classes modulo $f$ gives precisely the period-one completed first Eisenstein--Kronecker functions at $s=1$. In fact the marked CM image of a primary class $\alpha$ is $\gamma_\alpha\,\alpha/f$ before transport, and the weight-one function is odd. The smoothing division identity $\sum_{S\in E[n_0]}E_1^*(T+S)=n_0 E_1^*(n_0T)$ and $n_0T=T$ hold throughout this marked family. They follow by logarithmically differentiating the division function, or by scaling the continued defining series. The odd quotient doubles the translated divisor, whose marks are at $-T$. Consequently
$$
 F_D(\tau)=-24(n_0^2-n_0)F(\tau,1).                            \tag{3}
$$
Here and in (1) the torsion sections are followed on the same smooth full level curve; there is no variation of the tame character.

For $\operatorname{Re}s>3/2$ the Wirtinger derivative evaluates termwise at $i$. Since $v_\alpha=(z_\alpha-\bar z_\alpha)/(2i)$ there, one obtains
$$
 \partial_\tau F(i,s)=\frac{s}{2i}
   \left(\frac{|f|^{2s+2}}{\bar f^3}L_{\mathfrak f}(\bar\psi^3,s+1)
                      -\frac{|f|^{2s}}{\bar f}L_{\mathfrak f}(\bar\psi,s)\right).
                                                               \tag{4}
$$
The continued identity also holds at $s=1$. For clarity, one can Mellin-transform the Gaussian sums in each fixed residue class. At positive time bounded away from zero they and their $\tau$ derivatives converge locally uniformly. At small time Poisson summation gives the same assertion after removing zero-frequency terms: the Gaussian linear numerator is odd, so its zero-frequency integral is identically zero, also after taking a $\tau$ derivative. All remaining terms decrease exponentially, uniformly for $\tau$ in a compact neighborhood of $i$, with their derivatives. There is no zero lattice vector in the retained primary progressions. This justifies commuting continuation with the derivative in (4); at $s=1$ the torsion-section expression is holomorphic by (1). In particular no claim of absolute convergence of the *central* Hecke value is needed.

The second $L$-value at $s=1$ is zero and $\bar\psi^3$ retains the original conductor. Restoring the physical period multiplies (2) by $\Omega^{-3}$, by homogeneity of $\wp'$ and $e_T\wp(T)$. We have proved the exact endpoint
$$
 [z]K=-24(n_0^2-n_0)\,\frac{f^2}{\bar f}\,
                       \frac{\pi}{\Omega^3}L(\bar\psi^3,2)\ne0 . \tag{5}
$$
For the nonvanishing use the [fixed four-isogeny and Tunnell calculation at 411](R1082-the-first-fixed-gaussian-weight-from-four-actual-three-isogenies-and-tunnells-411-coefficient.md): $\psi^3=\psi_1^3\chi_{137}$ and the conjugate $L$-series has the same value by conjugating the ideals. The left side of (5) is a fixed algebraic number by the original marked expression (2), now in the algebraic period frame. In particular it is a unit at all but finitely many finite primes. Equations (1)--(3) also give a simple zero of the actual weight-one marked section at the smooth full-level CM point. Its cotangent derivative is algebraic in an algebraic frame, since the smoothed section is the invariant logarithmic derivative of an algebraic division function at fixed torsion sections.

### The actual coefficient on the supersingular curve

Use $q=p^2$, $\eta=d\log g$, the original strict coordinate $w$, single-pole primitive $Z$ with principal coefficient $a\ne0$, $A=a^{1/p}$, and the rational differential $b_1\,dz$ of [the first Cartier comparison](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md). In the residue field,
$$
 C(w\eta)=C(Z\eta)+H\,\eta=A b_1\,dz+H\,\eta,\qquad
 H=(w-Z)^{1/p}=-A\,\zeta(z)+O(t^p).
$$
Here the final approximation uses the Laurent series only in the range below $p$ and $\eta/dz=O(z^2)$. Since $K=b_1-\zeta\,\eta/dz$, the coefficient of degree one in this differential in the $w$ coordinate is $A\,\overline{[z]K}$. The same coefficient equals $a_{2p-1}^{1/p}$ if $\eta=\sum_j a_j w^{j-1}dw$: after multiplying by $w$ its input exponent is $2p-1$, which Cartier sends to $1$. The strict logarithm and its inverse have first possible difference from the identity at degree $q$. Thus $a_{2p-1}=h_{2p-1}$ at this degree. We have proved
$$
 \overline{h_{2p-1}}^{\,1/p}= A\,\overline{[z]K}\ne0
                                                               \tag{6}
$$
for every sufficiently large inert $p$. In the complete highest critical formula $h_j=24 f^j(n_0^2-n_0^j)c_j^+$, the smoothing multiplier at $j=2p-1$ reduces to $n_0^2-n_0$ and is a unit outside a fixed finite set. Equation (6) therefore also proves the claimed valuation of $c_{2p-1}^+$. The two universally vanishing **mixed** coefficients $[z^p]K$ and $[z^{2p-1}]K$ do not occur in (6).

### Exact size on all the actual first isogenies

For each of the $p+1$ lines $C\subset E[p]$ in characteristic zero, let $\phi_C:E\to E/C$, and let $g_C=\operatorname{Nm}_{\phi_C}(g)$ be the same full marked odd quotient on the isogenous curve, in the sense of [the actual affine isogeny norm](R1082-the-two-elementary-divisors-of-the-actual-first-supersingular-isogeny-transfer.md). Take any primitive good invariant differential $\omega_C$ on the quotient and put $b_C=d\log(g_C)/\omega_C$. Over $\mathbf C_p$ with $v_p(p)=1$, one has
$
 v_p(b_C(0))=\frac1{p+1}\qquad\text{for every }C.              \tag{7}
$
In fact let $w_C$ be the strict coordinate of an arbitrary nonzero generator of $C$ and $s_C=w_C^{p-1}$. Then $w_C^{p^2-1}=p$, and the other nonzero coordinates on $C$ are $\delta w_C$ for $\delta\in\mu_{p-1}$, since those Teichmüller scalars induce the ordinary $\mathbf F_p^\times$-action on this line. In the full series $b(w)=d\log(g)/dz$ all coefficients are integral; here the invariant frame and its inverse are integral. Its constant is zero and its coefficients in degrees $p-1,2p-2$ are the unprojected $h_p,h_{2p-1}$ since $2p-2<q-1$. Summing over the line gives exactly
$
 \sum_{T\in C}b(T)=(p-1)\big(h_p s_C+h_{2p-1}s_C^2+O(s_C^3)\big),
$
with an integral tail. The [original residual determinant](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md) gives $p^2\mid h_p$. By (6) the sum has valuation exactly $2/(p+1)$. Write $\phi_C^*\omega_C=\lambda_C\,dz$. The isogeny's integral formal power series in primitive parameters reduces to a map of order $p$ at the origin, since the good supersingular special fiber has only connected subgroups of order $p$. Its Weierstrass polynomial therefore has the $p$ points of $C$ as its simple roots in characteristic zero, with unit series factor. The valuation of its linear coefficient is the sum of the valuations of the $p-1$ nonzero roots, giving $v_p(\lambda_C)=1/(p+1)$. Differentiating the actual finite fiber norm gives $\lambda_C b_C(0)=\sum_{T\in C} b(T)$, proving (7).

In fact $\sum_C\lambda_C b_C(0)=\sum_{T\in E[p]}b(T)+p b(0)=0$ by the Coleman norm and $b(0)=0$. Thus the nonzero individual values in (7) already exhibit an exact cancellation over the full set of directions.

### An integral global consequence on the same tame character

Let $\chi=\omega^{2p-1}$ and take the $\chi$-part $C_\chi$ of the original global Iwasawa complex of $\mathbf Z_p(1)$ over $I(E[p^\infty])$. As in [the supersingular determinant construction](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md), neither $\chi$ nor $\chi_{\rm cyc}\chi^{-1}=\omega^{2-p}\bmod p$ is trivial on $p$-inertia. The finite bad inertia at $2,137$ remains nontrivial upon taking this odd power prime to four. The finite tame indices are prime to sufficiently large $p$. The same two-term free global presentation has ranks $G,G-1$, the free local module has rank two, and the actual smoothed global unit equals its signed maximal-minor vector up to a single $\Lambda$-unit by the characterwise main conjecture ([Johnson–Leung–Kings, Theorem 5.2 and Corollary 5.3](https://arxiv.org/pdf/0804.2828)); the arithmetic smoothing factor above is a unit. Theorem 5.2 explicitly includes all primes, and this argument uses its individual prime-to-$p$ character component, not the equivariant assertion requiring the additional $\mu$ hypothesis. Here $\Lambda=\mathcal O[[\Gamma]]$.

The row $h_{2p-1}$ is integral on every physical local norm-coherent column. Indeed $d\log u/dw$ is integral and the logarithm change of variable cannot enter this degree. It transforms by $\psi^{2p-1}$. Lift its two numerical coefficients on a free local basis to a $\Lambda$-row, compose with global localization and append it to the global matrix. Its determinant, after specialization at $\psi^{2p-1}$, is a unit by (6) and the actual minor identity. The determinant is therefore a unit over the local ring $\Lambda$ itself. The original global differential is accordingly surjective; its kernel is free of rank one, generated by the actual unit, whose localization is primitive in the free rank-two local module. In particular $H^2(C_\chi)=0$, including the entire inverse limit of the class groups on this character. This is a full-tower assertion on $\omega^{2p-1}$. The original arithmetic derivative $pM_g''(0)/2$ is on $\omega$ and no comparison identifying its valuation with (6) has been established.