# Two genuine threefold polar caps with full quantitative boundary graphs

For the frozen nine-mode threefold input, both artificial polar cuts admit genuine embedded $C^2$ caps. Their exact angular boundary curves are determined by the complete prescribed nonconstant $Q$ datum, including the stipulation that all unlisted input modes vanish. Write $\rho=\sqrt{1-u^2}$, $Q=\rho(1+a)$ and $P=\rho b$ in outward polar orientation. If $A=a^\circ$ is the prescribed cut datum, the complete Wiener errors in the earlier rule $b=A$ are less than $2.843\,10^{-9}$ at the southern cut and $3.410\,10^{-9}$ at the northern cut. The errors in the relative $Q$ means obtained from the earlier midpoint period are less than $1.632\,10^{-9}$ and $1.447\,10^{-9}$. Radial reversal changes the sign of $P$ for the northern trace in the material clock of the bridge.

This gives the two true boundary graphs for a new complete matching problem. The middle of the stored nine-mode trial is still approximate. [Frozen nine-mode input](../notes/2026-12-06-e68bc6c3-amplitude-weak-germ-threefold-9-seed.json) · [Whole-sphere numerical checkpoint](../notes/2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-and-threefold-checkpoint.md)

## The two metrics and the actual data

Use outward conformal time $\tau\le0$ with $\tau=0$ at the cut. The physical polar metric is $g=w^2(d\tau^2+d\theta^2)$, $w'=uw$, $u'=-k$, $c=k/\rho^2$. The southern cut has $w=e^{-4}$ on the spherical cap $\rho=.998w$, $c=1$. At the northern end write $w=W x$. The join has $x=1$ and outward $u=.75$. On the cap
$$
\rho^2=\alpha x^2+\beta x^4,\qquad
k=\alpha x^2+2\beta x^4,\qquad
\alpha=.835,\quad\beta=-.3975 .
$$
The cut is at inward conformal time $s=5.2$ from the join. The continuous clock is explicit. In fact $y=x^{-2}$ has $y'=2\sqrt{y^2-\alpha y-\beta}$, hence
$$
y(s)=\alpha/2+(1-\alpha/2)\cosh(2s)+.75\sinh(2s).
$$
Inward from either cut, $.9997<u\le1$, $-.000022<c-1\le0$ and $1.9994<u(1+c)\le2$. These bounds follow from the two formulas above. In the northern cap $\rho$ and $|c-1|$ increase with $x$ on this short polar disk. Its size $W$ can be any positive real number.

In the cosine basis $\cos(3j\theta)$ both port inputs have only two nonzero rational coefficients. Quantization of the frozen file is part of the definition.
$$
\begin{aligned}
 A_S&=.001194384448192\cos(3\theta)+.000000000598\cos(6\theta),\\
 A_N&=.000141047518768\cos(3\theta)-.000000000000208\cos(6\theta).
\end{aligned}
$$
They are the stored integer columns times $.208\,10^{-12}$. The stored outward $b$ columns are exactly the same rational polynomials. The theorem also gives a full boundary graph in a neighborhood of these two points.

## Exact half-line equations

Let $a$ be even, $b$ odd, and both $2\pi/3$-periodic. Put $e=c-1$, $\lambda=u(1+c)$, and define
$$
 G=\frac{b^2+c a^2}{1+a}-e a .
$$
Using $S=(P^2+k)/Q$ and $\rho'/\rho=uc$, the two full Codazzi rows become
$$
 a'=b_\theta-\lambda a+uG,\qquad b'=-a_\theta-\lambda b+G_\theta.
$$
For a nonzero frequency $n=3j$ write $p_j=a_j+b_j$, $m_j=a_j-b_j$, where $b_j$ is a sine coefficient. Then
$$
 p_j'=(n-\lambda)p_j+(u-n)G_j,\qquad
 m_j'=-(n+\lambda)m_j+(u+n)G_j,\qquad
 a_0'=-\lambda a_0+uG_0.
$$
Integrate $m_j,a_0$ forward from $-\infty$ with zero homogeneous term and $p_j$ backward from $p_j(0)=2A_j-m_j(0)$. In particular the output is exactly $b_j(0)=A_j-m_j(0)$.

For a coefficient history use $\sup_{\tau\le0}e^{-\tau/2}|f_j(\tau)|$ and sum over $j$. The same proof works with an extra angular weight $e^{\mu j}$. The cosine and sine product formulas have operator norm at most one in the resulting Wiener norms. Use
$$
 T=\|a_0\|+\|p\|+\|m\|,
 \qquad \|a\|+\|b\|\le T .
$$
In the weighted norm, the three forced kernels for $p,m,a_0$ have bounds
$$
 \frac{n-.9997}{n-2-.5}\le4.001,\qquad
 \frac{n+1}{n+1.9994+.5}<1,\qquad
 \frac1{1.9994+.5}<.401.
$$
The value $m(0)$ contributes once more to the backward integral. Thus the fixed point map satisfies $T_{\rm new}\le2\|A\|+6.42\|G\|$. On $T\le r$ the nonlinearity has bounds
$$
 \|G\|\le r^2/(1-r)+.000022r,\qquad
 L_G\le2r/(1-r)+r^2/(1-r)^2+.000022 .
$$
For $\|A\|\le.003$ the ball $r=.007$ maps strictly into itself and the contraction factor is less than $.091$. For the displayed finite inputs the same ball works in the angularly analytic norm with $\mu=.1$. This proves existence and uniqueness in that ball and supplies convergent complete-mode boundary operators. Differentiation of the contraction gives $\|D_A(a_0,p,m)\|\le2/(1-6.42L_G)$. Using the smaller unweighted invariant balls $.00250$ and $.00029$ for the two actual inputs gives
$$
\begin{array}{c|cc}
&\|D_A b-I\|&\|D_A a_0\|\\ \hline
S&<.01038&<.00416\\
N&<.001210&<.000485 .
\end{array}
$$
The displayed derivative bounds use $e=0$ in the south. These are bounds for the entire angular maps.

## Closing and embedding each cap

Angular analyticity and the three integral equations give smooth coefficients on every closed subannulus, with $a,b=O(e^{\tau/2})$ at the pole. The equations give Gauss and Codazzi exactly. The surface fundamental theorem on the simply connected cover develops the frame and positions. Its angular Euclidean monodromy is the identity. Indeed the angular frame ODE tends uniformly to the ordinary polar-frame rotation as $u\longrightarrow1$, $P,Q\longrightarrow0$, and the angular displacement has length at most $2\pi w$. Conjugation to a fixed radial base frame stays bounded since the meridians have finite length. The constant monodromy is therefore the limit identity.

The second form in an orthonormal frame has entries $S/w,P/w,Q/w$. They tend to the same finite scalar on the diagonal and zero off the diagonal. In Cartesian polar coordinates $(w\cos\theta,w\sin\theta)$ the metric has a smooth removable pole. The Cartesian frame has one common limit, by the angular frame equation after the ordinary polar rotation is removed. The position derivatives then have one common first differential, and the Gauss formula $\partial_{ij}X=\Gamma_{ij}^l\partial_l X+II_{ij}N$ extends continuously, giving $C^2$.

On each cap $\|II\|<1.02\rho/w$, by the row sums of its orthonormal matrix and $T<.007$. Multiplying the maximum by the meridian length to the cut gives less than $.020$ in the south and $.007$ in the north. For the latter use $\rho/w\le\sqrt{\alpha}/W$ and $w_{\rm cut}=W/\sqrt{y(5.2)}$. The radial frame equations bound the change of each of $U,V$ along a meridian by these products. In the Cartesian polar coordinates the radial and angular unit derivatives of the planar projection are the projections of $U/u,V$. At the pole they are the standard radial and angular vectors, after one fixed Euclidean normalization. Throughout the disk the derivative of this projection differs from the identity by less than $.04$. Integration on straight material disk segments proves global injectivity. The pole and the angular parities supply the stated threefold symmetry. Small-grip surgery on such a regular positive donor remains a separate perturbation of its traces. [Earlier quantitative positive cap](R466-quantitative-full-angular-curvature-data-on-a-regular-positive-polar-disk.md) · [Threefold grip surgery](R473-a-threefold-gripped-polar-disk-with-all-angular-matching-rows.md)

## Sharper errors for the selected traces

Set $E_j(t)=\exp(\int_0^t(3j-\lambda))$ and $\Phi=\sum A_jE_j e^{3ij\theta}$. Take $p^*=2A_jE_j,\ m^*=0$, and let $a_0^*$ be the exact forward mean integral with forcing $D_0=A_1^2 E_1^2$. The reference is the result of the full three-kernel map applied to the forcing $D_0$ alone. The leading nonlinear term has no angular oscillation for a single input harmonic because $(\Re\Phi)^2+(\Im\Phi)^2=|\Phi|^2$.

Write $A_*=\sum|A_j|$, $T_*=\sum_{j\ge2}|A_j|$ and $h=A_1^2/3.9994$, which bounds $\|a_0^*\|$. Indeed $E_1(t)\le e^t$ and $\lambda>1.9994$. Put $V=A_*+h$ and
$$
 R_*=\frac{2|A_1|T_*+T_*^2+2A_*h+h^2+A_1^2 V+\sup|e|\,V^2}{1-V}
       +\sup|e|\,V .
$$
Expansion of $G$ at the reference gives $\|G^*-D_0\|\le R_*$. The contraction bound above gives $\|G-D_0\|\le R_* /(1-6.42L_G)<1.11R_*$. Thus $\|b(0)-A\|\le1.11R_*$ and $|a_0(0)-a_0^*(0)|\le.401(1.11R_*)$. The mean reference obeys
$$
 \frac{.9997 A_1^2}{4.0012}\le a_0^*(0)\le\frac{A_1^2}{3.9994}.
$$
The lower bound uses $E_1(t)\ge e^{1.0006t}$ and $\lambda\le2$. Substitution of the rational data gives the following outward bounds. The error in $b$ includes every Fourier mode.
$$
\begin{array}{c|cc}
 &\|b(0)-A\|&a_0(0)\\ \hline
 S&<2.843\,10^{-9}&(3.5528\,10^{-7},3.5784\,10^{-7})\\
 N&<3.410\,10^{-9}&(3.6033\,10^{-9},6.3417\,10^{-9}).
\end{array}
$$

To compare with the stored finite boundary rule, the certificate brackets the root of its 74-step midpoint rotation for $b=A$ and the earlier stored angular functions, using the ideal-real version of its Rodrigues formula. The brackets for its relative means are $(3.562,3.569)10^{-7}$ and $(4.90,5.05)10^{-9}$. The derivatives on both brackets are strictly negative. The northern old clock uses the actual 78 steps of fourth-order Runge–Kutta from $x=1$. Relative to the continuous cap its numerical cut radius ratio $w/W$ is larger by less than $4.791\,10^{-9}$ and its $\rho$ is larger by less than $4.378\,10^{-9}$. The mean and mixed-form comparisons use these separate clocks. In **physical** $Q,P$ the resulting Wiener errors on the cuts, before radial reversal at the north, are
$$
 \begin{array}{c|cc}
       &\|\Delta Q\|&\|\Delta P\|\\ \hline
 S&<3.00\,10^{-11}&<5.21\,10^{-11}\\
 N&<4.389\,10^{-9}&<2.18\,10^{-11}.
 \end{array}
$$
These physical estimates multiply the relative errors by the local $\rho$ and include the change of $\rho$ on all input coefficients. They compare the stated mathematical finite rule with the true caps. No floating Newton or angular truncation is used to certify the true map.

The executable uses 190-bit outward fixed-point arithmetic for the numerical bounds, including Machin's arctangent formula, Taylor enclosures, the northern radius equation, the old RK steps, and the value and derivative of the old period. Run `node 2026-12-06-e68bc6c3-amplitude-threefold-true-polar-ports.mjs` in the notes directory. [Integer certificate](../notes/2026-12-06-e68bc6c3-amplitude-threefold-true-polar-ports.mjs) · [Recorded output](../notes/2026-12-06-e68bc6c3-amplitude-threefold-true-polar-ports-receipt.json)
