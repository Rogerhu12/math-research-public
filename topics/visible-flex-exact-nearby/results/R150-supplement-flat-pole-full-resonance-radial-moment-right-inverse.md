# An all-resonance radial control inverse for the flat-pole arithmetic sphere

**Proved, for the linear parameter map stated below.** Use [the arithmetic sphere](R150-supplement-closed-flat-pole-sphere-arithmetic-modes-and-open-grip.md) with $\alpha=5/4,\ t=\tanh x$, auxiliary spherical cap weight $dt=\operatorname{sech}^2x\,dx$, and normalized even modes
$$
 m_j=2+8j,\quad \ell_j=2+10j,\quad
 y_j(t)=(1-t^2)^{m_j/2}\frac{\partial_t^{m_j}P_{\ell_j}(t)}
                                     {\partial_t^{m_j}P_{\ell_j}(0)},\quad j\ge0.
$$
There are two symmetric compact control regions, one strictly inside the oscillatory belt and one strictly inside the decaying region, and a closed real subspace $H$ of even $L^2(dt)$ potentials supported there, such that
$$
 {\cal M}:H\longrightarrow\ell^2,\qquad
 ({\cal M}v)_j=\int_{-1}^1 v(t)y_j(t)^2\,dt
$$
is bounded and has a bounded real linear right inverse on the entire sequence space. The single scalar restriction on $H$ below removes the common nonoscillatory leading average. Norm constants need not be small. These are exact waist-normalized moments, before any division by a chosen bending amplitude. The conclusion supplies a linear radial parameter inverse, not a nonlinear solution.

## The oscillatory block

Set $d(x)=\alpha^2\operatorname{sech}^2x-1$. On the positive-$d$ interval introduce $s(x)=8\int_0^x\sqrt{d(\xi)}\,d\xi$. At its right turning point $s=\pi$: putting $u=\sinh x$ gives the integral $8\int_0^{\sqrt{\alpha^2-1}}\sqrt{\alpha^2-1-u^2}/(1+u^2)\,du=4\pi(\alpha-1)$, by the sine substitution. Choose $\pi/2<L<\pi$ and let $A$ be $|s|\le L$. Define $a(x)=(d(0)/d(x))^{1/4}$. On $A$,
$$
 y_j(\tanh x)=a(x)\cos\big((j+1/4)s(x)\big)+O((1+j)^{-1})
$$
uniformly. Indeed $y_{xx}+[m_j^2 d(x)-\operatorname{sech}^2x/4]y=0,\ y(0)=1,y_x(0)=0$. Divide by $a(x)$ and use $s$ as variable. The resulting equation is $u_{ss}+(m_j/8)^2u=E(s)u$ with a bounded smooth coefficient on this compact belt, and initial data $u(0)=1,u_s(0)=0$. Its Volterra sine-kernel integral proves the uniform error by Gronwall. Hence $y_j^2=a^2[1+\cos((2j+1/2)s)]/2+O((1+j)^{-1})$.

The sequence $a^2\cos((2j+1/2)s)/2,\ j\ge1$, is a Riesz sequence on $A$ in real even $L^2(dt)$. Change of variables and the weights are bounded above and below. Ingham's inequality for frequencies $\{\pm(2j+1/2):j\ge1\}$, with gap at least two and interval length $2L>\pi$, gives upper and lower synthesis estimates for finite coefficient sequences. Restricting to equal coefficients of paired exponentials gives the cosine estimates. The $j=0$ mode may be treated separately as a finite-dimensional column. The source is A. E. Ingham, [Some trigonometrical inequalities with applications to the theory of series](https://doi.org/10.1007/BF01180426), Math. Z. 41 (1936), 367–379. The normalization $|I|>2\pi/\gamma$ used here is also stated in [P. Loreti, *Ingham type theorems and gap conditions*, Theorem 1](https://www.dm.unibo.it/convegni/dicop07/pdf/loreti.pdf), May 29, 2007.

## The second block establishes exact injectivity

Write $u=1-t^2$. Since $\ell_j-m_j=2j$ is even,
$$
 y_j^2=u^{m_j}D_j(u),\qquad D_j(0)\ne0 .
$$
For $|u|\le1/2$ the polynomials $D_j$ are bounded by $C^{m_j}$ with a fixed $C$. To check this explicitly, the coefficient of $t^{2k}$ in $\partial^{m_j}P_{\ell_j}(t)/\partial^{m_j}P_{\ell_j}(0)$ has absolute value at most $(2\ell_j)^{2k}/(2k)!$. This follows from Rodrigues' coefficients: after taking the ratio, the additional factor is $[j!/(j-k)!][(\ell_j-j)!/(\ell_j-j+k)!]\le1$. Summing at $|t|\le2$ and squaring gives the claimed bound. Nonvanishing at $t=1$ follows from the ordinary endpoint derivative formula for the Legendre polynomial (or directly from its Rodrigues formula).

Take a small fixed $u_0<\min(1/2,1/(2C))$ and use as second block $D$ the two intervals $u_0/3\le1-t^2\le2u_0/3$. These stay away from the poles and from $A$ after shrinking $u_0$. The second-block $y_j^2$'s have summable squares of their norms. Also for *any* $c\in\ell^2$, $\sum c_j u^{m_j}D_j(u)$ converges locally uniformly as a holomorphic function on $|u|<u_0$. If zero almost everywhere on $D$, analyticity forces the function identically zero there and up to $u=0$. Its first nonzero Taylor coefficient, corresponding to the least $j$ with $c_j\ne0$, would be $c_jD_j(0)$ at order $m_j$. Thus every $c_j$ is zero.

## The full inverse and its metric interpretation

In $Y=L^2_{\rm even}(A\cup D,dt)$ let $H$ be the orthogonal complement of $a^2\mathbf1_A/2$. Extend its elements by zero outside the two blocks. The adjoint moment synthesis $T:\ell^2\to H\subset Y$ has columns $\Pi_H(y_j^2)$. Compared in $Y$ to the oscillatory reference synthesis $S$ with columns $a^2\mathbf1_A\cos((2j+1/2)s)/2$, the difference is compact: the leading common constant profile is killed by $\Pi_H$, the oscillatory errors on $A$ and full second-block columns are square summable in $Y$, and $(I-\Pi_H)S$ is finite rank. The reference synthesis is bounded below on the tail $j\ge1$. If $Tc=0$, restriction to $D$ and the preceding analytic argument give $c=0$. This implies $T$ is bounded below on all of $\ell^2$: a unit sequence with $Tc_n\to0$ has a weakly convergent subsequence whose limit is in $\ker T$, hence zero. Compactness gives $(T-S)c_n\to0$, while the finite first coordinate tends to zero and the reference tail has its lower estimate, a contradiction. Thus $T^*T$ is boundedly invertible. The required right inverse of ${\cal M}=T^*$ is $T(T^*T)^{-1}$.

Finally these are genuine variations of the rotational metric. Keep $q(x)=1-\alpha^2\operatorname{sech}^2x$, change $h_{xx}=(1/4+v(\tanh x))\operatorname{sech}^2x\,h$, and set $\tau_x=h^{-2},P=h^4 q$. The transformed mode equation acquires the additive zonal potential $v(t)$ on the auxiliary sphere. Its pairing with its own $m_j$-mode is precisely the displayed unnormalized moment, with the harmless common longitude integral suppressed. Small compactly supported $L^2$ changes give $h\in H^2_{\rm loc}$, so $P$ remains $C^1$ in the interior. The even geometric $m=1$ solution and the auxiliary $h$ stay positive by continuous dependence on the compact support and by persistence of their strictly positive growth coefficients outside it. The same $C^2$ polar graph estimates as in the baseline continue to apply. A nonlinear application must still prove the required estimates for its actual divided residuals and for the complementary quasilinear solve.
