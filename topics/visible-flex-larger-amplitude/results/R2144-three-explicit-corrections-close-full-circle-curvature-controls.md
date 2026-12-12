# R2144. Three explicit corrections close arbitrary small full-circle curvature controls on both physical waists

**Proved.** On either R2132 curve, take the complete angular functions $k_n=n/G$ and $\tau=(m-Fn/G)/\sqrt{\det g}$ as independent inputs. Preserve their respective even and odd parity under a half-turn. A single vector $c\in\mathbb R^3$ corrects any sufficiently small change of both functions to the exact shape data of a centrally symmetric closed framed waist. The estimates below give a directly testable convergence condition. They apply to the entire functions, including between angular samples.

Use $T,D,N=T\times D$ on the reference curve, with $D$ the positive material conormal. Put $v=\sqrt G$, $P=TT^{\mathsf T}+DD^{\mathsf T}$ and let $\delta k,\delta\tau$ be the proposed changes from the reference. Use the corrected changes
$$
 \delta k_c=\delta k-D\cdot c,\qquad \delta\tau_c=\delta\tau+T\cdot c .
$$
Only the reference $T,D$ enter these functions. On $0\le q\le\pi$ define
$$
 \omega_0=v(\delta\tau T-\delta kD),\qquad
 A=\int|\omega_0|\,dq,\quad L=\int v\,dq,\quad
 M=\int vP\,dq,\quad \mu=\lambda_{\min}(M).
$$
Here $\mu>.547$ at both clocks. The reference meridian is vertical, so $N$ is horizontal and turns through $\pi$ with the physical heading. The horizontal speed of the R2000 waist exceeds $1/2$. Indeed if $|\sin q|\ge 1/2$ its first coordinate derivative has magnitude at least $(c_0+d)/(2\sqrt{1+b_0^2})>1/2$ with the R2000 constants. Otherwise the second coordinate derivative has magnitude greater than $(\sqrt3/2)(1-3(.332)/4)>1/2$. Speed on R2132 is the same. The R2132 maximum heading rate is below 1.434. For any unit vector $y$, changing variable to the heading therefore gives
$$
 y^{\mathsf T}My=\int v(1-(y\cdot N)^2)\,dq
 >\frac{1}{2(1.434)}\,\frac{\pi}{2}>.547 .
$$
The angular integral bound also holds for nonhorizontal $y$, since its horizontal projection has norm at most one.

Let $H(0)=I$ and solve $H'=H[\omega_0+vPc]_\times$ on the half-period, where $[z]_\times y=z\times y$. This is the exact relative rotation of the perturbed spatial frame against the reference. Indeed the angular Darboux angular velocity in the moving frame is $v(\tau T-k_nD+k_g N)$ in spatial coordinates; conjugating the difference of the two body connections by the reference frame gives the displayed equation. The half-turn reflection of $(T,D,N)$ is $(-T,D,-N)$. An identity endpoint $H(\pi)$ imposes precisely the same reflection on the new frame; uniqueness for the continued Darboux equation and the parity of the coefficients impose it at every angle. Integration of the new $vT$ then closes position automatically.

Define $\Phi(c)=\operatorname{vee}((H(\pi)-H(\pi)^{\mathsf T})/2)$. If the constants and a radius $r>0$ satisfy
$$
 B=A+Lr<\pi/2,\qquad \lambda=LB/\mu<1,\qquad
 A/\mu\le (1-\lambda)r ,
$$
iteration $c\mapsto c-M^{-1}\Phi(c)$ starting at zero converges to the unique closure correction in the closed radius-$r$ ball. To see this, the total rotation length throughout that ball is bounded by $B$, and $\|\Phi(0)\|\le A$. Expand $H(\pi)-I=\int[\omega]_\times+\int(H-I)[\omega]_\times$ with $\omega=\omega_0+vPc$. The derivative of the first term in a direction $e$ is $[Me]_\times$. In the second term use
$\|H(q)-I\|\le\int_0^q|\omega|$ and $\|\partial_eH(q)\|\le |e|\int_0^q v$; the latter follows by the orthogonal variation-of-constants formula. The two triangular double integrals give $\|D\Phi(c)-M\|\le BL$, since antisymmetrization followed by vee has norm at most one from matrix operator norm. This proves the displayed contraction and ball invariance. With rotation length below $\pi/2$, vanishing skew part implies $H(\pi)=I$. For sufficiently small $A$ one may take $r=2A/\mu$; when $A=0$ there is no correction.

For small smooth controls in a uniform norm the corrected $k_n$ remains strictly negative. The Darboux frame fixes all angular compatibility conditions, and the [R2000](R2000-the-entire-balanced-waist-is-strictly-hyperbolic-for-the-two-codazzi-equations.md) Cauchy development produces an isometric collar with this exact incoming data. The construction also permits large controls whenever the closure equation can be solved separately and the required chart maintained. Matching the far end of a finite strip to a polar cap remains a further equation.
