# Decreasing both polar curvatures with vanishing effect on the exterior

**Proved.** Take the smooth planar negative waist hypotheses of the [static variation theorem](./R940-finite-observations-can-be-varied-on-actual-rotational-metric-spheres-near-either-negative-waist.md) with positive polar principal values $\lambda_1,\lambda_2$. There are symmetric static variations on actual closed rotational-metric spheres, fixing both waist intercepts and the pole distance, such that their displacement derivatives tend to zero on every fixed compact set off the poles, while the principal value derivatives at the pole tend to
$$
       -\frac{1}{\sqrt{\lambda_1\lambda_2}}\,
                      \frac{\sqrt{\lambda_i}}
                           {\sqrt{\lambda_1}+\sqrt{\lambda_2}},
                         \qquad i=1,2.                                  \tag{1}
$$
One can fix also the allowed list of finite waist observations in the [waist prescription result](./R940-both-waist-radii-and-arbitrary-finite-planar-waist-data-are-locally-free.md). Convergence of displacement derivatives can be requested through any fixed finite order. These are first-order statements, with no uniform nonlinear parameter interval as the polar radius shrinks. We allow changing the curvature of the intrinsic metric at the pole.

## Linear polar calculation

Use a smooth cutoff $\chi$ supported in $[0,2)$ and equal to one near zero. In the geodesic polar coordinate $r$ prescribe a full metric change
$$
              k_\epsilon=-r^2\chi(r/\epsilon)\,dr^2
$$
with its symmetry copies. It is smooth since $r^2dr^2=(x_1dx_1+x_2dx_2)^2$ in Cartesian geodesic coordinates. Use the local solution of the [height variation proof](./R940-lifting-the-poles-by-an-order-one-amount-in-the-differential-with-vanishing-exterior-cost.md) on a fixed small positive disk. The same elimination, contraction and symmetry averaging give a tangential covector $V$ and normal component $u$ with
$$
       \nabla_i V_j+\nabla_j V_i+2u B_{ij}=(k_\epsilon)_{ij},
        \qquad \|V\|_{H^1}+\|u\|_2=O(\epsilon^3).
$$
In $y=x/\epsilon$ use $V(\epsilon y)/\epsilon^3$ and $u(\epsilon y)/\epsilon^2$. The argument of that proof applies since the rescaled right side is a fixed smooth tensor, including at zero. The tangential oddness removes the undetermined constant on rescaled disks. The normal component tends smoothly on compact subsets to the unique whole-plane $L^2$ solution of
$$
   (\lambda_2\partial_{11}+\lambda_1\partial_{22})u_\infty
           = S(|y|),\qquad S(s)=\chi(s)+(s/2)\chi'(s) .
$$
This is the compatibility operator of the height proof applied with $w(s)=-s^2\chi(s)$. In particular $S(0)=1$, and the source has zero mass and first moments. With $C=\operatorname{diag}(\lambda_2,\lambda_1)$ the solution is convolution with $(2\pi\sqrt{\det C})^{-1}\log|C^{-1/2}y|$.

At the origin take one derivative on the logarithm and the other on $S$. Thus
$$
 (u_\infty)_{ii}(0)=
 \frac{-\int_0^\infty S'(s)\,ds}{2\pi\sqrt{\det C}}
 \int_0^{2\pi}
 \frac{\omega_i^2/C_{ii}}
      {\omega_1^2/C_{11}+\omega_2^2/C_{22}}\,d\theta,
 \qquad \omega=(\cos\theta,\sin\theta).
$$
The first factor in the numerator is one. For $i=1$ the normalized angular integral is
$$
 \frac2\pi\int_0^\infty
      \frac{dt}{(1+t^2)(1+t^2 C_{11}/C_{22})}
    =\frac{\sqrt{\lambda_1}}{\sqrt{\lambda_1}+\sqrt{\lambda_2}},
$$
by partial fractions or continuity at equality. The other integral is its complement and the mixed term vanishes by parity.

At the origin $V=0$, $\nabla V=O(\epsilon^2)$, $u=O(\epsilon^2)$ and the ordinary Hessian of $u$ tends to the one just computed. The variation of $B_{ij}=-N\cdot X_{ij}$ in geodesic coordinates at the origin is $-u_{ij}$ up to terms tending to zero. Indeed $\dot N$ is tangential and $X_{ij}$ is normal there, and differentiating $V^\ell X_\ell+uN$ twice gives only terms involving the first jet of $V$ and the value of $u$ in addition to $u_{ij}$ after projection. The first metric variation vanishes at the origin. This proves (1) locally, since the two eigenlines are fixed by the mirrors.

## Global correction and true variation

Cut the local displacement off across a fixed annulus. As in the height proof the nonradial error on that annulus is now $O(\epsilon^3)$ through every fixed order. The geometric inverse with free pole, all integral gauges and correcting exterior columns but no optical row cancels that error with a displacement and radial correcting strains of the same small order. The resulting global field has optical value $O(\epsilon^3)$ since the initial cut-off field was zero on the belt. If the optical functional is nonzero on belt isometries, correct this value by one fixed field provided by radial approximation with nonzero optical value. Otherwise it is already zero. The global field thus has zero optical value, gives (1) in the limit and tends to zero in the stated norms away from both poles. Its pole height derivative tends to zero as well. The [joint control theorem](./R940-independent-control-of-the-waist-positive-cap-positions-and-polar-height-on-the-same-sphere.md) gives fixed global zero-optical fields on which the desired waist and pole-distance observation map is onto. Correct their values exactly with coefficients tending to zero. The limits (1) are unchanged.

For each fixed $\epsilon$ the new direct metric term can be used as a prescribed real parameter in the actual static solve. Here are details about its support and germ, since the punctured profiles alone do not change the polar curvature. Use the metric with radial coefficient $1-\tau r^2\chi(r/\epsilon)$ on the small disk. Its new geodesic radius is the increasing integral of the square root of this coefficient. Near zero this change is odd analytic with derivative one, and the old angular profile composed with its inverse is again odd analytic with derivative one. In particular the new central Gauss curvature is $K(0)-\tau$, by the cubic Taylor coefficient. If a fixed computational disk is used, take this new radius only on a smaller disk and interpolate the coordinate change back to the old one on an annulus. For small $\tau$ this is an analytic family of changes in any prescribed finite smooth norm. Use a terminal ellipse so small that the analytic center portion includes it and leaves room for the local strain cutoff. The interpolation is made **before** placing the new intrinsic metric in the fixed computational chart, using the exactly analytic radial germ throughout the moving portion and only fixed material coordinates where the prescribed profile is nonanalytic. More explicitly one may interpolate to identity entirely where $\chi=1$ and the old angular profile is analytic. The interpolating cutoff itself is fixed in the computational radius. The punctured annular inputs can be kept exterior to this change by first fixing them and then taking the analytic center portion sufficiently small.

The ordinary elliptic disk solve with real parameters in the [smooth preliminary construction](./R940-smooth-polar-backgrounds-suffice-for-the-large-image-changing-theorem.md) consequently applies. Only a prescribed smooth radial parameter is added. In prescribing free positive pole matrices use their two ordinary coordinates with determinant equal to the current central curvature, equivalently multiply the old fixed-determinant parametrization by $\sqrt{(K(0)-\tau)/K(0)}$. The principal matrix remains positive and the perturbation estimates and inverse at zero are unchanged. There is no such added input on a moving belt chart. On returning to physical coordinates the corrected global field above solves the complete differential with the prescribed strain and gauge inputs. By uniqueness it is the actual derivative. Apply ordinary local inversion in the fixed auxiliary observation directions to keep the waist and pole quantities exactly constant. Their needed compensation has zero derivative on the corrected curve. This proves the result.