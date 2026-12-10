# Large positive mean winding near an admissible pole of an oscillating collar

Use the [single-seat negative collar and its translated height estimate](R940-oscillations-away-from-one-swept-seat-change-the-coupled-areas-by-unbounded-amounts-on-an-entire-thin-negative-collar.md). Normalize the material angular field by $Y=JT$ as there. Assume the original planar convex body $C$ has minimum curvature radius $R>r>0$, is contained in a centered disk of radius $B$, and a minimum-radius point can be approached from an unprotected open interval away from the prescribed marks. The last condition holds, for instance, when every protected arc has radius strictly larger than $R$ and the additional marks are finite.

For every sufficiently large integer $n$ one can choose a single pole candidate $P_n=(p_n,H)$ with fixed $H>r$ and vertical normal $e$ such that its projected boundary translation has positive winding at least $c_*n$, for a constant $c_*>0$ independent of $n$. The pole obeys $|P_n|<B$ and the complete pair of rolling support inequalities
$$
 H-e\cdot X>r(1-e\cdot N),\qquad N\cdot(X-P_n)>r(1-e\cdot N)
$$
on the actual terminal circle. The same physical collar passes the translated area-height inequality at $H$ for all bounded feasible origins at once. These are necessary tests for a positive radial filling. The pole candidate asserts no existence of that filling.

## A disk of admissible candidates

Write $n_0=(\cos\alpha,\sin\alpha)$, $T_0=(-\sin\alpha,\cos\alpha)$, and $E_0=X_0-\rho_0 n_0$ for planar vectors. At a minimum-radius point let $p_*=E_0(\alpha_*)$. The disk $p_*+R\overline B_1$ lies in $C$. Indeed $h_0-R$ has nonnegative radius measure $h_0+h_0''-R$, so is the support of the planar convex set traced by its normal support parametrization. Directly, for each fixed $\alpha_*$ the derivative of $((h_0-R)n_0+h_0'T_0)\cdot n_0(\alpha_*)$ is $(\rho_0-R)\sin(\alpha_*-\alpha)$; its global maximum is attained at $\alpha_*$. The candidate $p_*$ lies in this inner set. Thus $|p_*|\le B-R$; choose $H>r$ with $|p_*|^2+H^2<B^2$, which is possible since $B\ge R>r$. Both rolling inequalities at the initial waist have uniform strict room for every $p$ in some open disk $U$ about $p_*$. The terminal positions and normals differ uniformly from the initial ones by $O(n^{-1})$, so the same holds on a smaller fixed disk throughout the sequence. Choose a nonzero smooth envelope $\chi$ supported in a free interval close enough to $\alpha_*$ that $E_0(\alpha)\in U$ there. This retains all the prescribed positions, arclength labels, the protected arc and the strict initial shape bounds.

## The plane curve at the true ending time

Take $x=n\alpha$, $\tau=nv$, and terminate at one fixed small $c>0$, including the decreasing $d$ taper of the collar theorem. Solve the scalar initial value problem
$$
 A'=-B_1,\quad B_1'=d(\tau)^2 A,\qquad A(0)=1,\quad B_1(0)=0 .
$$
Here $B_1$ denotes a scalar, separate from the spatial radius budget $B$. For small positive $c$, $A(c),B_1(c)>0$. In the scaled coordinate the two actual unknowns have the expansions
$$
 \rho=\rho_0(\alpha)-b\chi(\alpha)A(\tau)\cos x+O(n^{-1}),\qquad
 p=-b\chi(\alpha)B_1(\tau)\sin x+O(n^{-1})
$$
in $C^1_x$, uniformly to the parabolic endpoint. To check the error, substitute these two displayed leading terms into the unweighted scaled equations of the collar theorem. Slow $\alpha$ derivatives cost $n^{-1}$; the actual $a=1+O(n^{-2})$ with boundedly many scaled derivatives by its evolution; and $\beta/n=O(n^{-2})$. The two residuals, with two $x$ derivatives, are $O(n^{-1})$. The initial differences obey the same bound. For their $p\pm d\rho$ combinations the characteristic inequalities for up to two derivatives have the dissipative coefficient $d_\tau/(2d)$. The remaining Lipschitz terms and the two residuals give $O(n^{-1})$ by integration uniformly as $d\downarrow0$. Integrating the unweighted $\rho_\tau$ equation for the value and its first derivative then gives the claimed bound for $\rho$. Integrating the actual frame equations gives $X=(X_0,0)+O(n^{-1}),T=(T_0,0)+O(n^{-1}),N=(n_0,0)+O(n^{-1}),V=e+O(n^{-1})$, also in $C^1_x$.

At the final rim $\omega_e=1/\rho+O(n^{-1})$ is positive. The [projected translation formula](R940-the-tangent-plane-translation-loop-at-any-pole-of-a-positive-radial-disk-has-local-degree-at-least-three-without-a-spatial-mirror.md) now gives $E_n(\alpha)=L(\alpha,n\alpha)+O(n^{-1})$ in $C^1_x$, where
$$
 L(\alpha,\theta)=E_0(\alpha)+b\chi(\alpha)\big(A(c)\cos\theta\, n_0(\alpha)
                      +H B_1(c)\sin\theta\,T_0(\alpha)\big).
$$
In particular $\partial_\alpha E_n/n=\partial_\theta L(\alpha,n\alpha)+O(n^{-1})$. Every nondegenerate ellipse is positively oriented since $\det(n_0,T_0)=1$.

## Averaging the actual winding

Choose a smooth nonnegative weight $\psi$ compactly supported in $U$ and strictly positive near the centers on a nonempty open subinterval where $\chi\ne0$. Choose a smooth one-form $\lambda$ on the plane with $d\lambda=\psi\,dp_x\wedge dp_y$, for example $\lambda=(\int_{-\infty}^{p_x}\psi(s,p_y)\,ds)\,dp_y$. The winding form of Green's formula gives
$$
 \int \psi(p)\,\operatorname{wind}(E_n,p)\,dp=\int E_n^*\lambda .
$$
This identity also follows by first testing against weights supported away from the image and then integrating the angular kernel; the image of each smooth curve has planar measure zero, and the singularity $1/|p-E_n(\alpha)|$ is locally integrable in the plane. Divide by $n$ and use the preceding $C^1_x$ estimates. Continuous periodic averaging in $(\alpha,\theta)$ gives
$$
 \lim_{n\to\infty}\frac1n\int\psi(p)\,\operatorname{wind}(E_n,p)\,dp
 =\frac1{2\pi}\int_0^{2\pi}\int_{\mathcal E_\alpha}\psi(p)\,dp\,d\alpha>0 ,
$$
where $\mathcal E_\alpha$ is the filled ellipse of $L$, empty for a degenerate ellipse. The positivity follows from the choice of the centers and the weight. For each large $n$ some $p_n$ off the true rim curve therefore has winding at least this positive limit times $n/(2\int\psi)$. Its distance to the curve is positive for that fixed $n$. It satisfies both geometric inequalities with the original uniform room. Positivity of $\omega_e$ transfers the winding unchanged to the true projected translation at this same pole.

The earlier [finite pole scan](../scripts/r940_test_true_tangent_plane_translation_windings_at_admissible_unknown_poles_of_the_new_oscillating_waist.py) on a different fixed many-window input of order 64 tested 48 direction-height groups. Its largest sampled polygonal winding was 2, with closest chord distance about .0004945 on the selected loop (run 48606736640). That scan sampled candidate centers; it neither computes the average above nor excludes the remaining positions. The present theorem selects the envelope on a high-curvature unprotected interval and takes one sufficiently large fixed frequency. On a collar of thickness $c/n$ a protected round subarc can still survive to the next positive component by finite propagation. An adequate negative propagation length and a compatible entire radial cap remain separate requirements.
