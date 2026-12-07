# Two more complete angular bands at the nonlinear rotation root

On the same R556 four-mode solution and its R561 exact angle, keep the [R566 mixed projection](../results/R566-an-effective-inverse-for-the-complete-high-angular-block.md) and add the frequencies $2^{22}\le j<2^{24}$ satisfying $j\,\mathrm{dist}(j\alpha+b/j,\mathbb Z+1/2)\ge384$. The full compressed matching operator has inverse norm below **53**. The finite boundary now contains $0\le j<2^{22}$ and at most **13,836** additional angular magnitudes below $2^{60}$. Both physical cap lines are compressed before elimination. The northern test uses the adjoint raw graph. Every internal propagation frequency remains in the equation.

## Angular continuation of the material potential

Take the material variable $u=3(x+s)$ of R564 and $\mathcal L=z r_- U$. On $|\Im u|\le.0008$ the material harmonic angle satisfies $|\Im y|<.004$, $|W|>.64$, $|C|>.45$, $|r_-|<3$, $|r_+|>.17$. The background mixed field derivative of radial order $d$ and angular order $a\le4-d$ is a polynomial in $y$ of degree at most $96+a$. The Möbius angular derivative multiplies a $y$ derivative by a trigonometric polynomial of degree one. The real coefficient majorants from R566 therefore increase by at most $e^{100(.004)}<1.6$. The inverse Möbius map obeys $|\partial_y\theta|<1$ on this strip (its real maximum is below $.88$ and its denominator is $1+2a_0\cos y+a_0^2$, $|a_0|<.45$). The low correction has physical angular degree nine and its real derivative majorant increases by at most $e^{9(.004)}<1.05$ by the maximum principle applied to the corresponding algebraic polynomial. This includes the full low third time derivative $<6.655\,10^6$.

Apply the R566 positive mixed-jet operations with these two factors, the stated lower bounds for $|W|,|C|$, and no real-axis upper clamps. This gives $|B|<8.34\,10^9$ and $|H|<10600$. The reproducible option is **--complex-envelope** in the [jet calculation](2026-12-07-e68bc6c3-R566-counterpropagating-prices.mjs). Only $B,H$ enter this estimate. The complex computation uses the already enclosed low third derivative as input.

Write $d=.0008$ and $t$ for the distance to the closer material turn. On $t<d$ use $q\ge2t$, $z<6\sqrt t$, $|q'|<22$, $|q''|<36000$ and $\min(\Re s,S-\Re s)>.014t^{3/2}$. Since $\mathcal L=zP/r_+-zr_-V_0$, the coefficient of $t^{-5/2}$ is at most
$$
 {1\over.17}\left[{36000d\over4\,2^{3/2}}+
 {5(22)^2\over16\,2^{5/2}}+
 {10600(22)d\over4\,2^{3/2}}+
 {8.34\,10^9d^2\over\sqrt2}\right]
 +{18(5/36)(\pi/2)^2\over.014^2}<54000 .
$$
On the rest of the interval use $q>.00175$, $z<1$ and $\min(\Re s,S-\Re s)>.014(.00079999)^{3/2}$. Substitution in the same four terms and the cosecant gives $|\mathcal L|<1.15\,10^{13}$. The bound for the complex cosecant follows from $|\sin(x+iy)|\ge|\sin x|$. Three lines on the angular variable with fraction $\lambda=.00019/.0008$, Hölder on the exterior, and R564's real-axis bounds now give
$$
 \int\|\mathcal L\|_{|\Im u|\le.00019}\,d\tau
 \le {2(5000)^{1-\lambda}54000^\lambda d^{1/2-2\lambda}\over1/2-2\lambda}
 +(2.11\cdot1847.842)^{1-\lambda}(1.56\cdot1.15\,10^{13})^\lambda
 <1.37\,10^6 .
$$
Both endpoint exponents are integrable. The full signed and reflected matrix contour estimate of R564, with its geometric prefactor $30000$, yields integrated outer-edge error $\epsilon<1.1\,10^{-10}$ for $k(j)=\lfloor.31j\rfloor-250000$.

## Ordered propagation on each side

Use $X=1.89^2(1847.842)$, $Y=1.89(9350)$, $L=2^{22}$, $k_1=k(L)=1050234$, $k_2=k(k_1)=75572$, $s_i=1/(3k_i)$. A retained edge multiplies by $s_i$. The integrated prices for zero, one, or two successive outer insertions are
$$
  g=(1,Xs_1,X^2s_1s_2),\qquad e=(0,\epsilon,\epsilon X(1+s_1)).
$$
The last error distinguishes a first failed edge, with the second unrestricted, from a retained first edge with a failed second one. For orders $i=2,\ldots,5$ put $(a,b)=(1,0),(1,1),(2,1),(2,2)$ respectively. Their complete prices are at most
$$
 Xg_ag_b/i!+X(e_a g_b+e_b g_a+e_a e_b).
$$
Ordering gives the factorial only on the fully retained chain. This formula retains every mode on either discarded side. All terms of order six onward factor through the exact R564 retarded response with price at most $130Y^2(g_2/2+e_2)^2$. The factorial $2$ only prices the two ordered retained copies on the corresponding outer side. The sum is $<46.497$ in two-component Sonin norm and $<31.000$ on the matching row after its $(2/3)(1.000001)^2$ normalization. With only one end restricted to $J=2^{60}$, use the two retained edges **at that end**, with margin $2^{21}$ and $\epsilon<10^{-120}$. Orders two and three and the entire remaining exact response together cost
$$
 Xg_1/2+Xe_1+Xg_2/6+Xe_2+130Y^2(g_2/2+e_2)<2.1\,10^{-11}.
$$
The other end and all internal frequencies in the last retarded kernel are unrestricted.

## Schur complement with two thresholds

Let $E$ be the retained exceptional part above $J$, $G_1$ the retained complementary part above $2^{24}$, and $G_2$ the newly retained band. On the full projection the R557 smaller-cut bounds at $L$ give $e_S<1.031446$, $e_N<3.345367$. The mixed wave-cap products and the reference double cap product cost below $.008522$: the two-component Wronskian wave perturbation has norm below $10000$ by the preceding estimate and R564's first variation. In the R566 normalization formula the common normalization charge is below $.003280$. Its inputs include $26.125$ from the integrated nonplane discrepancy at $L$, $1298.605$ from the different-foot planes and $31.000$ from all repeated interactions. The global nondiagonal error is below $1369$.

On $E,E$ the charge is below $.098293$, using the $.05200$ first-wave bound, the one-end repeated estimate, both linear caps at $2^{30}$ with the exceptional factor, and the common mixed and normalization charges. For each cross direction the nondirectional price plus the mean-zero directional tail on $E,G_1$ is below $.70812$, and on $E,G_2$ it is below $5.260$. Indeed the first-wave difference at the other end above $J/4$ costs $.194$. Below $J/4$ the analytic single-insertion leakage costs $<10^{-99}$ for the complete first wave. The linear cap costs at the two thresholds are at most $2(.435)/\sqrt3$ and $2(1.031446+3.345367)/\sqrt3$. The nonzero 75318-mode directional head reaches only modes with diagonal modulus $>8.18\,10^{-5}J$, since $E$ keeps its original threshold 256.

Write $d$ for the absolute diagonal on $G=G_1\oplus G_2$. Its two infima exceed $1608.48,2412.74$. For the full $G$ row $M_G$,
$$
 \|(d-1369)^{1/2}M_G^{-1}(d-1369)^{1/2}\|\le1 .
$$
Indeed first multiply on the left by the diagonal adjoint phase. Conjugation by $(d-1369)^{-1/2}$ gives a bounded operator with real part at least the identity on $G$. It and its adjoint are bounded below, giving its inverse bound. This uses the **whole** $G$ perturbation and permits arbitrary transitions between the two bands. In either cross direction the norm relative to this weight is at most
$$
 t_*={7.800015\over\sqrt{8.18\,10^{-5}J-1369}}
 +\left[{.70812^2\over1608.48-1369}+{5.260^2\over2412.74-1369}\right]^{1/2}
 <.16913 .
$$
The two disjoint input or output sets give the sum of squares. The normalized exceptional inverse costs at most $1/(.1464809701-.098293-t_*^2)$. Both triangular reconstruction factors cost at most $1+t_*/\sqrt{1608.48-1369}$, yielding the joint bound $53$. The integer sieve at threshold 384 for the two added bands retains 532 and 534 possible indices in the border. Adjoining R566's original 12,770 gives the common increasing comma-separated list SHA256 $\,\mathtt{8a3df437c9b08ceca1cc01396329f7d31f384998edd1388ff8c539ae2f0537b2}$. The full feedback on this finite border and the full nonlinear radius still remain.
