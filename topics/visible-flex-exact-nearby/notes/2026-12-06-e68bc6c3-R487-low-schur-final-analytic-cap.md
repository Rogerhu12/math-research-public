# True analytic polar Dirichlet maps and the Green conductivity at the final scalar ports

At both R484 caps determined by the final physical scalar `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, set $\phi=3\theta$ and let $\tau\le0$ be outward conformal time with zero at the scalar cut. For a threefold history write
$$
 \|g\|_b=\sum_j1.01^{|j|}\sup_{\tau\le0}e^{-b\tau}|g_j(\tau)|.
$$
The even cosine and odd sine conventions for real fields give the corresponding two-sided complex Wiener norm. All rows here use the strong order of norm and supremum as displayed. Let $P=v_\tau/w$ in the actual material orientation, $A=v_\theta/w$, $H=(X-O)\cdot N$, $d_0=\langle H\rangle$ at the cut, and $r_Y=\sqrt{2v}$. Then the genuine cap estimates are

| Whole-cap quantity | South | North |
| --- | ---: | ---: |
| $\|H/d_0-1\|_0$ | $<.000424132$ | $<.000043109$ |
| $\|P\|_{.9997}+\|A\|_{.9997}$ | $<.020247335$ | $<.003262427$ |
| $\|r_Y/|d_0|-1\|_0$ | $<.000470532$ | $<.000044312$ |
| $|r_Y|$ on the complete complex strip | $>2.10218586$ | $>2.10317612$ |
| Real $r_Y$ | $(2.10218586,2.10416512)$ | $(2.10317612,2.10336253)$ |
| $\|\mu_{\rm B}\|_{1.9994}$ | $<.000023190671$ | $<.0000006015473$ |
| Conductivity column difference from identity in the same norm | $<.00009276376$ | $<.000002406190$ |
| Complex cap DN error relative to $a_*|D_\theta|$, divided by $a_*$ | $<.003535028$ | $<.000487262$ |
| Absolute complex cap DN error | $<.000797577$ | $<.000069889$ |

Here $\mu_{\rm B}=-[(P+iA)/(r_Y+\sqrt W)]^2$ is the Beltrami coefficient of the physical conductive metric, and the DN bounds are operator norms $H^{1/2}\to H^{-1/2}$ after translating every coefficient to any $|\Im\phi|\le\log1.01$. These estimates use the full true caps, including all frequencies, and include the constant Fourier mode. The scalar trace identity, center and genuine cap radii are the ones in the [final polar energy certificate](2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.md).

**Meridian frame.** Write $Y/d_0=\xi U+\upsilon V+(1+D)N$ in the true outward meridional frame. The R478 radial histories give $\|a\|_0+\|b\|_0\le r_c$ with $r_c=.0025,.00030$ for the two caps. Write $H_0=.998$ or $\sqrt{.835}/W_N$, $t=\rho/(wH_0)$, $c=k/\rho^2$. In the two caps $0<t\le1$, $|1-t|\le d_t=0,.00005$, and $|1-c|\le e=0,.000022$. In physical outward arclength $s$, put $L=(\rho/w)(c+b^2)/(1+a)$ and $M=(\rho/w)b$. The true Gauss--Weingarten meridian equations and $Y_s=U$ give
$$
 \xi_s=1/d_0+L(1+D),\qquad \upsilon_s=M(1+D),\qquad D_s=-L\xi-M\upsilon .
$$
They follow because $U,V$ are parallel for the intrinsic meridian connection. The analytic history norm of $L$ plus that of $M$ is at most $T=H_0(1+e)/(1-r_c)$. Indeed $(1+s^2)/(1-r_c+s)+s\le1/(1-r_c)$ for $s=\|b\|_0\le r_c$. Also
$$
 \|L-H_0\|_0+\|M\|_0\le H_0(d_t+R),\qquad R=(e+r_c+r_c^2)/(1-r_c).
$$
For the latter, the angular terms are bounded by $(e+\|a\|+\|b\|^2+\|b\|(1-\|a\|))/(1-\|a\|)$. These bounds apply to each appropriate scalar component with the coefficient sum outside the radial supremum.

Let $d_b$ and $X_b$ be the cut prices on $D$ and $\xi,\upsilon$ combined. From the earlier R484 chart $d_b=.000343201x$, where $x$ is its curvature input upper bound. The cut $X_b$ is the sum of the absolute mean of $h$, its oscillation price and $\rho\|\phi'_{\rm cut}\|$ in the R484 notation. The signed mean is kept before taking its absolute value. The small integer calculation below obtains $X_b<.009594223,.001548908$. Every inward meridian has length at most $L_b=w_{\rm cut}/c_0$ with $c_0=.9997$. Comparison in the three integral equations now gives
$$
 \|D\|_0\le d_b\cosh(TL_b)+X_b\sinh(TL_b)
 +(1+1/(|d_0|T))[\cosh(TL_b)-1]=:d .
$$
Indeed the absolute inequalities for the tangential sum and $D$ have off-diagonal coefficients $T$, with constant tangential source $1/|d_0|+T$. Iterating the Volterra integrals gives the hyperbolic functions. For the stated strong history norm one can first majorize each Fourier coefficient by convolutions of the radial coefficient suprema; each time simplex contributes at most $L_b^n/n!$. Summing the resulting majorants gives precisely the same scalar comparison.

The axial center and threefold rotation imply that the tangential components of $Y$ vanish at the pole. This is also their Wiener limit: bounded right-hand sides on the finite meridian yield a Banach-space limit, whose Fourier coefficients are fixed by their real pointwise limits. Integrate from the pole using the signed common term $1/d_0+H_0$ in the first equation. The arclength from the pole to $\tau$ is at most $w_{\rm cut}e^{c_0\tau}/c_0$. It follows that
$$
 \|\xi\|_{c_0}+\|\upsilon\|_{c_0}\le X=L_b[|H_0-|d_0|^{-1}|+H_0(d_t+R)+Td].
$$
This also proves the displayed bounds for $P,A$ after multiplication by $|d_0|$, since they are the two tangential components of $Y$. Northern clock reversal changes only a sign.

**Green data.** The scalar identities on these genuine caps give $W=d_0^2(1+D)^2$ and $2v=d_0^2[(1+D)^2+\xi^2+\upsilon^2]$. Let $z=X/(1-d)$. The binomial series in the weighted algebra yields
$$
 \|r_Y/|d_0|-1\|_0\le d+(1+d)(1-\sqrt{1-z^2}),\qquad
 \|\mu_{\rm B}\|_{2c_0}\le {z^2\over(1+\sqrt{1-z^2})^2}.
$$
Indeed factor $1+D$ first, then invert $1+\sqrt{1+(\xi^2+\upsilon^2)/(1+D)^2}$. The two numerator factors each use the outward decay above. If the last bound is $B$, the standard real conductivity matrix from the Beltrami coefficient has maximum column deviation at most $(4B+2B^2)/(1-B^2)$ in the same history norm. Conjugating Fourier coefficients preserves the symmetric weights. This is the original physical cylinder, before a radial isothermal reparameterization.

**All meridional effects in the caps.** Use the positive-sign cap energy divided by $a_*=H_0/d_0^2$ on the outward half-cylinder. Its principal coefficient is $t(1+D)^{-2}$ times the symmetric matrix with diagonal $1+a,(c+b^2)/(1+a)$ and off diagonal $-b$ (with the compatible outward angular orientation). Each matrix row of its deviation from identity has norm at most
$$
 E_A={1+d_t+R\over(1-d)^2}-1 .
$$
This bounds its pointwise matrix norm throughout the full complex strip. The potential amplitude in the same normalized form is bounded by $P_0e^{2c_0\tau}$ with $P_0=2H_0 w_{\rm cut}^2/[|d_0|(1-d)^3]$. These bounds extend continuously to the two strip boundaries from the Wiener series.

Take the flat Poisson extension $Jf=\sum_j f_j e^{3|j|\tau} e^{3ij\theta}$ and its zero-trace Dirichlet-energy complement $Y$. Then $\|\nabla Jf\|\le\|f\|_{H^{1/2}}$, the flat mixed block vanishes, and $\|e^{c_0\tau}J f\|\le\|f\|_{H^{1/2}}/\sqrt{2c_0}$. For $y\in Y$, integrating its radial derivative from the cut gives $\|e^{c_0\tau} y\|\le\|\nabla y\|/(2c_0)$. Consequently the normalized perturbation blocks on $Y,Y$, $J,J$ and $J,Y$ have norms at most
$$
 e_{YY}=E_A+P_0/(4c_0^2),\quad e_{JJ}=E_A+P_0/(2c_0),\quad
 e_{JY}=E_A+P_0/(2c_0\sqrt{2c_0}).
$$
The same bound applies to the other mixed block. Here $e_{YY}<.003444$ on the southern cap and $<.000473$ on the northern cap. The complex zero-trace block is invertible by Neumann series simultaneously on the entire strip. Its exact elimination therefore gives
$$
 \|\Lambda/a_*-|D_\theta|\|\le e_{JJ}+e_{JY}^2/(1-e_{YY}).
$$
Angular translation commutes with the cap trace splitting. On the real circle the translated Schur forms are conjugate by rotation; holomorphic continuation then supplies their Fourier-entry weight on each strip boundary, exactly as for the complete annular radial elimination in R496.

**Addition to the surviving annular nodal form.** The annular zero-nodal subspace vanishes at both cuts. Adding these true cap DN forms only alters the nodal block. On the complete physical $H^1$ cylinder the trace operator to the two endpoint $H^{1/2}$ spaces, taken together, has squared norm below $1.000016$. Indeed the two half-cylinders have length greater than $5.9$; independently minimizing their Dirichlet-plus-mass energy at prescribed outside trace gives at least $\tanh(5.9)$ times the squared endpoint trace norm. The same estimate holds after any fixed number of angular weights. The constant $a_*|D_\theta|$ gives zero cross-frequency block. For $|j|\le46$ entering the unretained block $|k|>n$, the two translated cap errors thus contribute jointly at most
$$
 1.000016\, (.000797577)\,(100/101)^{n+1-46}
 \sqrt{1+(100/101)^{184}} .
$$
For one extra angular derivative multiply by $1+3(n+1)$. At $n=2048$ the two costs are $<1.899\,10^{-12}$ and $<1.168\,10^{-8}$, and at $4096$ they are $<2.681\,10^{-21}$ and $<3.295\,10^{-17}$. These are genuine polar blocks of the self-adjoint energy obtained by attaching the actual caps to the final annular trial. For a boundary equation imposed directly on the annular trial's raw normal derivative, use the separate conormal conversion, which depends on the trial derivative at the cut. The surviving finite and resonant nodal variables remain to be solved.

[Initial genuine Dirichlet charts](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) · [Actual cut and metric data](2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.md) · [Directed scalar audit](2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap-receipt.json) · [True annular radial Schur](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [Raw trial conormal](2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.md)
