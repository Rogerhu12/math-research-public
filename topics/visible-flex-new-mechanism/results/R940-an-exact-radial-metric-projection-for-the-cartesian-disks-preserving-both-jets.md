# Projection fixing the full radial metric and both endpoints of a Cartesian disk

**Proved.** In a neighborhood of any regular closed solution of the three-mirror Cartesian type, one of the three metric equations can be removed exactly without losing the waist or pole jets or the moving meridian lengths of a nonorthogonal reference. The projected equation has only three real unknowns per longitude and time. The criterion below gives quantitative neighborhoods even when the initial positions are approximate. It applies independently to each position for one and the same target, including a target obtained from a single disk. It supplies a local minimum-change alternative to the [global direction flow](./R940-one-meridian-coefficient-and-both-end-patches-exact-by-an-interior-direction-flow.md).

## Projection and radius of validity

On $0\le r\le L$ take an input closed-disk position $Z(r,\phi)$, with $U=Z_r\ne0$. Suppress time and longitude temporarily. Fix $b=\sqrt{g_{rr}}>0$, and a smooth $\eta\ge0$, positive in the interior and vanishing to second order at each end. Use
$$
 W=U+\eta z,\qquad q=W/|W|,\qquad
 \Phi(z)=\int_0^L(bq-U)\,dr,\qquad
 M(z)=\int_0^L\frac{b\eta}{|W|}(I-qq^t)\,dr.
$$
At a zero of $\Phi$ with $W\ne0$ the position
$$
              Y=Z+\int_0^r (bq-U)\,dv                              \tag{1}
$$
keeps both endpoints and has $|Y_r|^2=g_{rr}$. The matrix $M$ is the derivative of $\Phi$ and is positive definite if $q$ is not confined to one line on the support. In particular this holds at $z=0$ for an upright tangent at the waist and horizontal tangent at the pole, since $U$ is continuous and $\eta$ is positive throughout the interior.

Here is one a posteriori test at any $z_0$ with $M_0=M(z_0)>0$ and $W_0$ nonvanishing. Let
$$
 m=\lambda_{\min}(M_0),\quad \rho>0,\quad
 u_0=|W_0|-\eta\rho>0,\quad
 K=2\int_0^L\frac{b\eta^2}{u_0^2}\,dr .
$$
Require
$$
 K\rho<m,\qquad |M_0^{-1}\Phi(z_0)|+
                    K\rho^2/(2m)<\rho.                              \tag{2}
$$
Indeed the derivative of $(I-qq^t)/|W|$ in direction $h$ has norm at most $2|h|/|W|^2$. The derivative of the denominator contributes at most $|h|/|W|^2$, and that of $qq^t$ is the symmetric off-diagonal block between $q$ and $(I-qq^t)h/|W|$. Thus $M$ is $K$-Lipschitz on the closed ball, and $z\mapsto z-M_0^{-1}\Phi(z)$ is a strict contraction there. Integrating its derivative from $z_0$ gives the second inequality as a strict self-map test. This gives existence, uniqueness in the ball and invertibility of the derivative. Smooth dependence follows by implicit differentiation.

Every regular root with $M>0$ gives the same position, even when found on separate balls. In fact for any competing direction $p$ of unit norm with the same endpoint constraint, the exact global identity is
$$
 \int_0^L \frac{b |U|}{2\eta}
   \left(|p-U/|U||^2-|q-U/|U||^2\right)dr
      =\int_0^L\frac{b|W|}{2\eta}|p-q|^2\,dr .                  \tag{3}
$$
For finite weighted energies expand the left side and replace $U$ by $W$ in the linear difference using $\int b(p-q)=0$. The right side follows by unit norm. The computed $q$ has finite energy since $q-U/|U|=O(\eta)$. Thus the root realizes the unique minimum in direction up to null sets. Two such roots must coincide, since their difference would be parallel to the common direction on the entire interior. Orthogonal symmetries of the data are inherited. At an input satisfying the radial equation already, the root $z=0$ leaves the whole position fixed.

## End regularity and the two remaining entries

For the [scaled Cartesian prescription](./R940-five-scaled-closed-spheres-with-a-single-full-metric-at-116-ppm.md#controls-including-the-metric) let $r=Lv$ with the shared length constant. Any affine combination of the **positions** with coefficients summing to one has $U$ equal to the common scaled vertical unit vector at $r=0$ and to the common scaled inward horizontal vector at $L$. Its $U_r$ is horizontal at the waist and vertical at the pole, so $\partial_r|U|=0$ at both ends. The statements hold also after a common constant scaling. If $b$ comes from the middle position it has the same traces and zero first derivative. More generally only $b-|U|=O(d^2)$ with matching differentiated bounds is needed, where $d$ is distance to either end.

Take $\eta=16v^2(1-v)^2$. On the two end spans $bq-U=O(d^2)$ with first radial derivative $O(d)$ and the same bounds after up to two angular derivatives. This follows directly from the smooth end-span formulas and smooth implicit root. Use the vanishing total integral at the pole. The change in position is $O(d^3)$, with first and second radial derivatives $O(d^2)$ and $O(d)$, including the corresponding angular derivatives. After conversion to polar Cartesian coordinates its second derivatives tend to zero since each angular derivative costs at most one power of $d^{-1}$ in the first derivative operator. Thus the original pole and waist two-jets are retained. For compact smooth data with regular roots the construction is continuous in time in spatial $C^2$. These same conclusions hold on each common time refinement of the position controls.

Let $c=g_{r\phi}/b$, $a=\sqrt{g_{\phi\phi}-c^2}$. In the target orthonormal frame the actual differential has columns $q$ and $S=(Y_\phi-cq)/a$. Put $A=|S|^2-1$, $B=q\cdot S$. The remaining test is
$$
                  |A|+B^2/\epsilon\le \epsilon .                    \tag{4}
$$
This follows by both positive semidefinite tests, including the divided limits at a regular pole. Formula (4) does not require geodesic rays or a common meridian length over different longitudes. In particular this reduction can be applied near an exact solution with frozen $g$. On smooth approximations converging with the mixed derivatives used above and with a common nondegeneracy margin, the projections converge to that same solution by (2) and the differentiated formulas.

## Derivative for a simultaneous fit

Put $D=b(I-qq^t)/|W|$, $C=bq-U$. For variations of the raw data and reference at fixed $\eta$,
$$
 V=(D-I)\delta U+q\,\delta b,\qquad
 \delta z=-M^{-1}\int V,\qquad
 \delta C=V+\eta D\delta z.
$$
For a cost with cotangent $P$ on $C$, the contribution $\int P\cdot\delta C$ equals
$$
       \int\left(P-M^{-1}\int\eta D P\right)\cdot V.
$$
Both statements follow by differentiating the zero integral. Use $Y_{rr}=b_rq+D(U_r+\eta_r z)$ for the second radial derivative. If the objective has independent derivative $h$ with respect to $z$ through this expression, include $h$ inside the action of $M^{-1}$ in the last formula, in addition to the direct partial derivatives. In a quadrature implementation with unweighted array cotangents, the subtracted vector is multiplied by each node's quadrature weight and the inner cotangent sum is unweighted. The shared reference variation for $b=|U_*|$ is $\delta b=U_*\cdot\delta U_*/b$ and $\delta b_r=(\delta b)_r$.

The radial identity and regularity do not bound either angular derivative of the correction using a radial error bound alone. Actual tests of (4), the normal tube, diameter and displacement are still necessary. A finite grid of converged three-dimensional solves does not by itself verify (2) on the whole family.