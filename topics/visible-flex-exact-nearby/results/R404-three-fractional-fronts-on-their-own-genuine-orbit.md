# R404. Three prescribed fractional waist fronts on their own genuine three-cycle

Let $\rho_0$ be the smooth frozen seven-angle waist, and let $a_p$, $-.2\le p\le0$, be the actual negative radial metrics of [R401](R401-root-jet-preserving-negative-family-and-common-three-orbit-geometry.md), all with the same positive R395 metric. Put $m=19/4$. Choose any real $k_+,k_-$ with $(k_+,k_-)\ne(0,0)$, and any nonzero real $k_c$.

For every sufficiently small $\epsilon>0$ there is a modified $C^4\cap H^5$ waist and a parameter $-.2<p_\epsilon<0$ with the following properties. The material period, exact original circular arc, two reflections and frozen radial end collars are retained. The three material vertices of the **modified negative solution's own** symmetric three-cycle are $b,\pi/2,\pi-b$. At its positive nonaxis vertex let $\phi_b$ denote the starting normal angle and put $x=\phi-\phi_b$. Relative to $\rho_0$, the waist perturbation there is exactly
$$
             \epsilon\{k_+x_+^m+k_-(-x)_+^m\}
$$
in a neighborhood of $x=0$. At the reflected vertex the coefficients interchange. At $\phi=\pi/2$ the perturbation equals $\epsilon k_c|\phi-\pi/2|^m$ locally. These are three distinct fronts modulo the half-period. They are the only points of failure of $C^5$ of the new radius on that circle. The complete circular arc is contained strictly in $[-b,b]$ and is disjoint from all the modifications. No angle of the new orbit is borrowed from shooting the old field.

## Coordinates, separated parameter box and local corrections

Write $\Theta_0(\phi)=\int_0^\phi\rho_0(z)\,dz$. It is an increasing odd lift, $\Theta_0(\phi+\pi)=\Theta_0(\phi)+\pi$, $\Theta_0(\pi/2)=\pi/2$. For the *unmodified* input let $b^0_0(p)=L_{+,p}(0)$, $b^0_1(p)=\pi-F_p(\pi/2)$, $S^0(p)=b^0_1(p)-b^0_0(p)$. These functions are continuous by [R402](R402-genuine-symmetric-three-cycle-on-the-guarded-negative-family.md). Its opposite endpoint bounds show that the zero set $Z$ of $S^0$ is a nonempty compact subset of $(-.2,0)$. For every $p\in Z$ one has
$$
             \Theta_0(h)< b^0_0(p)<\pi/2 ,
$$
where $h=\psi(\pi/6-.022)$ is the actual full normal-angle halfwidth of the circular radius plateau. The left inequality is R401's strict crossing of its two endpoint rays; the right one follows from strict increase and the three map values.

Choose open neighborhoods $U_0,U_1$ of $Z$ with $\overline U_0\subset U_1$, $\overline U_1\subset(-.2,0)$, and a fixed $\delta>0$ such that for $p\in\overline U_1$, $|\eta|\le\delta$, the three proposed material centers
$$
 x_0=b^0_0(p)+\eta,\qquad x_1=\pi/2,\qquad x_2=\pi-x_0
$$
stay uniformly separated from each other and from the circular arc modulo $\pi$. These choices follow by compactness and the strict inequalities. Choose a continuous $\zeta(p)$ supported in $U_1$, equal to one on $\overline U_0$, with $0\le\zeta\le1$. The true normal-angle centers are $\phi_j=\Theta_0^{-1}(x_j)$ on that neighborhood, using the corresponding lifts. Since $\rho_0$ is positive and bounded, the same separations hold there in normal angle. Fix $d>0$ so small that the three intervals of radius $d$ are pairwise disjoint on the circle and uniformly separated from the full circular plateau, for all active parameters.

Define $f(x)=x_+^m\chi(x)-c_f\omega(x)$ on the line, with a smooth cutoff $\chi=1$ on $[-d/4,d/4]$, zero outside $(-d/2,d/2)$, and a nonnegative smooth $\omega$ of positive integral supported inside $(d/2,3d/4)$. Choose $c_f=\int x_+^m\chi(x)\,dx/\int\omega(x)\,dx$. Thus $f$ is supported in $[0,3d/4]$, has integral zero, and agrees with $x_+^m$ close to zero. At $\phi_0$ insert
$$
             k_+f(\phi-\phi_0)+k_- f(\phi_0-\phi).
$$
Insert its reflection about $\pi/2$ at $\phi_2$, and insert $k_c(f(\phi-\pi/2)+f(\pi/2-\phi))$ at $\phi_1$. Extend with period $\pi$. Multiply the entire sum by $\epsilon\zeta(p)$ to obtain $g_{p,\eta}$. Put $g=0$ outside the active neighborhood. Translations are continuous in $C^1$ and $H^5$ for this fixed profile. Its fifth weak derivative is locally $O(|x|^{-1/4})$, which belongs to $L^2$. The lower four derivatives are continuous. All the stated norms are uniformly $O(\epsilon)$, with constants allowed to depend on the prescribed coefficients and $d$.

Each one-sided addition has integral zero, including on the two sides of the symmetry center separately. Therefore $\int_0^\phi g=0$ everywhere outside the three supports and at each center. For the new material clock
$$
 \Theta_{p,\eta}(\phi)=\int_0^\phi[\rho_0+g_{p,\eta}](z)\,dz
$$
one has $\Theta_{p,\eta}(\phi_j)=x_j$ exactly. The same assertion holds at every point of the hard arc. The radius is positive for sufficiently small $\epsilon$, is even and $\pi$-periodic, and has the same mean. Its planar waist closes since the two half-periods of $\rho(\phi)(\cos\phi,\sin\phi)$ cancel componentwise. Positivity makes this the usual strictly convex plane curve parametrized by its normal angle, after fixing the constant quarter-turn between its tangent and normal conventions.

## A common genuine negative domain and continuity of the two feet

All active supports lie in a compact region strictly outside the *entire* frozen plateau. There $\sup\rho_0<1.15$, by the strictly smaller radius of the smoothed triangle off its closed maximum interval and the increasing frozen angular change. Thus $\max\rho=1.15$ exactly at every parameter. The strict input margins from the [frozen and finite-order waist estimates](../notes/2026-12-05-a95a6ced-finite-order-waist-control-input.md) give
$$
 \min\rho_0>.73395651,\quad 2\|(\rho_0)_\phi\|_\infty<5.99585174,\quad
 \min P_0>.9346468,\ \max P_0<1.0653532,\ P_0(\pi/2)>1.0495769.
$$
The centered support change solves $(1+\partial_\phi^2)\delta P=g$ on the $\pi$-periodic circle. Its Green kernel $\frac12\sin|\phi|$ on $[-\pi/2,\pi/2]$ has absolute integral one, giving $\|\delta P\|_\infty\le\|g\|_\infty$. The initial relative variance is a continuous integral of the positive radius and has the original strict margin below $.0104$. Taking $\epsilon$ sufficiently small keeps $\min\rho>.7339$, $2\|\rho_\phi\|_\infty<6$, $.9346<P<1.0654$, $P(\pi/2)>1.0495$, and the same strict variance bound. The R401 rectangle, angular derivative and radial estimates therefore apply simultaneously to every parameter. In particular every new actual negative solution reaches its unchanged simple root. In material angle the initial $v_0=-\rho\circ\Theta^{-1}$ also belongs uniformly to $H^5$. Its fifth derivative has one possible unbounded term $-(\rho^{(5)}\circ\Theta^{-1})/ (\rho\circ\Theta^{-1})^5$, controlled in $L^2$ by change of variables. The other factors use the first four bounded radius derivatives and the first five bounded clock-inverse derivatives, obtained successively from $(\Theta^{-1})'=1/(\rho\circ\Theta^{-1})$. Angular convolution gives smooth approximations with the same bounds. The cited finite-order calculation for $W=(u,nv-nv_0)$ uses only this uniform $H^5$ input to obtain $D^+\|W\|_{H^4}\le(1/(2s)+C)\|W\|_{H^4}+C$ at the common degenerate waist. The same lifted estimate and passage from smooth approximants apply. On strict negative latitudes the differentiated symmetric energies then preserve $H^4$ for $(u,nv)$, and the GC and frame equations give a spatial immersion at least $C^4$ there.

Here is the uniform approximation used for the degree argument. Compare in the common normalized material coordinate $\theta$. The new initial value of $v$ is $-(\rho_0+g)\circ\Theta_{p,\eta}^{-1}$, while the old one is $-\rho_0\circ\Theta_0^{-1}$, and both initial $u$ vanish. Positivity of the clocks, bounded $\partial_\phi\rho_0$ and $\|g\|_{C^0}=O(\epsilon)$ give a uniform $O(\epsilon)$ difference in both initial R400 early variables. Use the true unmodified solution at the same $p$ as the R400 comparison field. Its physical residual on the new evolution is zero, since the radial metric at fixed $p$ is identical. The early bounded scaled variables and their angular derivatives and the late bounded unscaled diagonal variables and their angular derivatives follow from the two uniform R401 integrations. Explicitly, R391's $E,L$ equal R400's $X,Y$, and $P=E/n$, $Q=L/n$ early. The normalized early rectangle uses $e_0/n=a/\sqrt{1-a_s^2}$, bounded above and away from zero. The R391 differentiated variables are $-2vE_\theta,-2vL_\theta$. Their norms divided by $n$ are bounded near the waist and their norms are bounded late; $|v|$ is separated from zero in both regions. On the compact overlap $n$ stays positive. Thus $\int wH_1$ and the zeroth growth integral in R400 are bounded uniformly in $p$. The possibly singular $n_t/n$ term contributes only its unfavorable sign, which vanishes on the appropriate end collar. R400's scalar estimate at $j=0$, with zero residual, gives a uniform $O(\epsilon)$ bound for the transformed field difference and the single-leg error of both forward and backward actual characteristics. A bounded approximate-flow Lipschitz constant then gives
$$
 \sup_{p,\eta}\big(|b_0(p,\eta)-b^0_0(p)|+
                    |b_1(p,\eta)-b^0_1(p)|\big)=O(\epsilon).
$$
The functions on the left use the *complete modified negative problems*. The same comparison with a fixed base member gives continuity in $(p,\eta)$: the initial data change continuously, and differences in radial coefficients from varying $p$ are supported on the common compact strictly negative collar and tend uniformly to zero there. At both ends the radial jets and the time parametrization are unchanged. The coefficient differences enter as a residual against bounded state and angular derivatives on the compact collar. This proves the required continuous dependence without differentiating a foot in a shape parameter.

## The simultaneous zero and its scope

On $[-.2,0]\times[-\delta,\delta]$ take
$$
 R(p,\eta)= b^0_0(p)+\eta-b_0(p,\eta),\qquad
 S(p,\eta)= b_1(p,\eta)-b_0(p,\eta).
$$
At $\eta=-\delta,+\delta$ the signs of $R$ are strictly negative and positive for sufficiently small $\epsilon$. At $p=-.2,0$ the cutoff is identically zero. Here $S$ equals the original physical quantity; [R402](R402-genuine-symmetric-three-cycle-on-the-guarded-negative-family.md) gives $S(-.2,\eta)>.0041454$ and $S(0,\eta)<-.001952$. These signs are used only where the waist really is the original one. The two-dimensional intermediate value theorem (Poincaré--Miranda, with the coordinate ordering $(-S,R)$) supplies a common zero. On the compact complement of $U_0$ the continuous $|S^0|$ has a positive minimum. Uniform convergence forces every common zero into $U_0$, once $\epsilon$ is sufficiently small. There the multiplier $\zeta$ is exactly one, $b=x_0=b_0(p,\eta)=b_1(p,\eta)$ and the constructed coefficients have their prescribed, nonzero size. The R402 reflection identities give the three advertised orbit points for this same member. Its underlying negative family has the full R401 geometric estimates, and, if it is completely matched, its smoothed positive pole, diameter bound $4.445$, cylinder grip $.900$ and reach bound $.135$ have the same common budgets. Taking $\|g\|_\infty<10^{-5}$ spends at most $.00004$ in the held-distance support calculation, leaving $>.22358$. The four R385 stationary marking germs can be added to a matched body under the unchanged four full seam argument; the three fractional waist fronts are separate geometric data.

The freedom in $k_+,k_-$ is genuine. On the positive Fourier ray the leading symbols of the two normalized one-sided powers are $\Gamma(m+1)e^{-i\pi(m+1)/2}$ and its conjugate, times the common frequency factor $|\xi|^{-m-1}$. One obtains these constants by inserting $e^{-\lambda x}$ in the positive-half-line integral and taking $\lambda\downarrow0$; the smooth cutoff and remote moment corrector preserve its local singular symbol. Their two real coefficients span the complex plane because $\sin(\pi(m+1))\ne0$. At the center the common coefficient gives the nonzero real cosine combination. This states the freedom of the actual initial front. Its transport through both degenerate ends and reflection by the true positive cap, and the full seam equality, require further work.