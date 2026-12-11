# One positive mixed density and one phase describe area registrations that bend latitude circles

**Proved.** Keep two actual equal-area disks and allow a material latitude to move in physical radius as a function of longitude. In the class where the physical longitude increases strictly along each material circle, the area equation is equivalent to two linear marginal constraints and positivity on a scalar function. The only remaining choice of angular origin is a phase. One can realize the boundary jets for the mirrored disks without a smallness hypothesis. The remaining full metric test is explicit.

## Mixed coordinates

Write the positive area densities in the regular annuli as $a(v,\phi)$ and $b(r,\theta)$ with respect to their indicated coordinates. Both run from waist zero to pole one. Assume smoothness sufficient for the operations below, for instance $C^3$ densities with smooth one-sided collar expansions. Write
$$
 m(v)=\int_0^{2\pi} a(v,\phi)\,d\phi,\qquad
 p(\theta)=\int_0^1 b(r,\theta)\,dr .
$$
On the cylinder with coordinates $(v,\theta)$ take a strictly positive density $e$ in the interior satisfying
$$
 \int_0^{2\pi}e(v,\theta)\,d\theta=m(v),\qquad
 \int_0^1 e(v,\theta)\,dv=p(\theta).
$$
Choose a lifted angle $\gamma(v)$. Define $\theta=\Theta(v,\phi)$ and $r=R(v,\theta)$ by
$$
 \int_{\gamma(v)}^\theta e(v,u)\,du=\int_0^\phi a(v,u)\,du,\qquad
 \int_0^r b(s,\theta)\,ds=\int_0^v e(s,\theta)\,ds .
$$
The two positive inverses are onto in their respective variables, and commute with full-turn lifts. First holding $v$ and then holding $\theta$ fixed gives a diffeomorphism of annuli. Its determinant is $\Theta_\phi R_v=(a/e)(e/b)=a/b$. Conversely any such oriented area map taking waist to waist and pole to pole, with $\Theta_\phi>0$, has coordinates $(v,\theta)$, and in them the pushed area is $e=a/\Theta_\phi$. The determinant implies $R_v=e/b$. Integration now proves the two constraints and the two formulas with $\gamma(v)=\Theta(v,0)$. This includes [latitude-preserving maps](./R940-cumulative-area-and-mean-angular-connection-give-two-scalar-equations-for-a-mirrored-disk.md) but does not require $R_\theta=0$.

For any particular solution $e_*$ of the two linear constraints, **all** solutions are
$$
 e=e_*+\partial_v f,\qquad f(0,\theta)=f(1,\theta)=0,\quad
 \int_0^{2\pi} f(v,\theta)\,d\theta=0 .
$$
Indeed integrate $e-e_*$ from zero. Positivity is the only additional pointwise area constraint on the open cylinder. Equivalently a mean-free $f$ has a periodic angular primitive. Half-turn invariance of the data can be retained throughout.

## Actual waist and pole

Assume at the waist the material speeds are $L_0,C$ and the physical speeds are $L_1,C s(\theta)$, the positive $s$ having mean one. Both radial vectors are vertical, both tangents horizontal, and the first radial derivatives of the two densities vanish there. Suppose
$$
 e(0,\theta)=L_0 C s(\theta),\quad e_v(0,\theta)=0,\quad \gamma'(0)=0.
$$
Then $\Theta_\phi=1/s$, $\Theta_v=0$ at the waist by differentiating the angular equation. The radial equation gives $R(0,\theta)=0$, $R_v(0,\theta)=L_0/L_1$ and $R_{vv}(0,\theta)=0$. In particular the tensor agrees on the entire waist. Even reflection in the angular coordinate function across the waist and odd reflection in signed radius give a $C^2$ registration of the mirrored charts. Both the mixed derivative of the even function and the second radial derivative of the odd function vanish there.

Use the smooth polar expansions of the [mirrored disk construction](./R940-cumulative-area-and-mean-angular-connection-give-two-scalar-equations-for-a-mirrored-disk.md). With $x=1-v$, assume $a=\ell_0^2 x+O(x^3)$ and $b=\ell_1^2(1-r)+O((1-r)^3)$, the leading constants coming from the horizontal derivatives. Require $e=\ell_0^2 x+O(x^3)$, $\gamma=\gamma(1)+O(x^2)$, with smooth polar coefficients. By the second marginal the radial equation can be integrated from the pole. Taking the positive square root of the tail integrals gives $1-R=(\ell_0/\ell_1)x+O(x^3)$. Dividing the first equation by $x$ gives $\Theta=\phi+\gamma(1)+O(x^2)$. The implicit derivatives in both rescaled equations are nonzero at the pole. In Cartesian polar coordinates the correction to the leading similarity has derivatives of order $j\le2$ bounded by $O(x^{3-j})$. This gives a $C^2$ map preserving the full polar tensor. The same reasoning is uniform for compact continuous families with continuous coefficients and uniform regularity.

Such positive densities always exist. Choose a smooth cutoff $\chi$ equal to one in thin collars of the ends and zero outside slightly larger collars. Take a positive angular weight $w(v,\theta)$ of mean one, equal to $s$ near the waist and one near the pole, using convex interpolation. Set $d=mw/(2\pi)$. Make the collars small enough that $P(\theta)=p(\theta)-\int_0^1\chi d\,dv>0$ uniformly, possible by compactness. Then
$$
 e=\chi d+(1-\chi)m\, P/\int_0^{2\pi}P(\theta)\,d\theta
$$
has both marginals since the denominator equals $\int(1-\chi)m$. It has the specified jets. This existence construction by itself need not supply the identity between two copies of the same disk. To start at the identity in a continuous family with $b_0=a$, $s_0=1$, take instead near time zero
$$
 e_*=a+\eta(v)(s-1)+\beta(v)\left[p-\int_0^1(a+\eta(s-1))\,dv\right]
$$
where $\eta$ equals $L_0 C$ near zero and vanishes near one, and $\beta$ is smooth with compact interior support and integral one. Both constraints hold, the boundary jets are exact and positivity persists near time zero. Join by a convex combination in time to the uniform collar construction and use a continuous prescribed phase starting at zero.

## Full tensor after the two inversions

At the corresponding arguments the remaining derivatives are
$$
 \Theta_v=\frac{\int_0^\phi a_v\,du-\int_\gamma^\theta e_v\,du+e(v,\gamma)\gamma'}{e(v,\theta)},\qquad
 R_\theta=\frac{\int_0^v e_\theta\,ds-\int_0^r b_\theta\,ds}{b(r,\theta)} .
$$
Thus for physical form $G$ in $(r,\theta)$ the pullback is $P=J^T G J$ where
$$
 J=\begin{pmatrix} R_v+R_\theta\Theta_v&R_\theta\Theta_\phi\\
 \Theta_v&\Theta_\phi\end{pmatrix}.
$$
If the initial matrix is $G_0$ with density $a$, the relative determinant is one. Exact equality is equivalent to $\operatorname{tr}(G_0^{-1}P)=2$. For numerical tolerance $\epsilon$ the exact trace bound is $1+\epsilon+(1+\epsilon)^{-1}$ since the larger eigenvalue is at least one and the smaller its reciprocal. Equivalently use the two stable components in the [finite-tolerance test](./R940-cumulative-area-and-mean-angular-connection-give-two-scalar-equations-for-a-mirrored-disk.md#finite-tolerance-form). This construction permits optimization over a single clamped field and a phase, with no area residual and with the entire physical image unchanged. The trace bound in the interior still has to be met.